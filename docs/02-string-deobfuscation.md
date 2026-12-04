# metasec string obfuscation

metasec hides its constant strings differently in each build. **The scheme is per-build
(compiler-codegen-specific), not one algorithm.** Three builds reversed:

| | **Dreamina** v2.2.1 `ea54f4589cb3` | **Hypic** v10.3.0 `547da731befa` | **CapCut** v20.4.0 `25379402046a` |
|---|---|---|---|
| Idea | XOR ciphertext in `__const` → `__bss` | per-string one-time-pad in `__const` | **nothing stored** — strings built from instruction immediates |
| Key | fixed immediate `0xDEADBEEF` | per-string random key buffer | n/a (no cipher) |
| Cipher | per-dword `XOR 0xDEADBEEF` + {ROR#23 \| prev-chain \| LCG} | plain byte `XOR` of two pads | n/a |
| Decoder | ~377 inline stubs | 2 shared fns `sub_1064A8910`/`sub_105CB190C` | none (inline `movz`/`movk`) |
| Pointer hide | relative `base+delta` | three absolute `ADRL` | immediates are the data |
| Recovered | 2179 | 437 | 46,360 distinct (195k sites) |

Note: CapCut's **0xDEADBEEF** cluster (decoders `0x14589e04`/`ebc`/`f74`) is the **Pangle Ad SDK**,
not metasec — same 3-variant algorithm as Dreamina (cross-SDK reuse of that obfuscator). CapCut's
metasec *leaf* identifiers (`.iphonems`, `InitMSRiskDetectModule`, `secdeviceid`, `byteVMMain`, …)
are **not static** — the C++ metasec core builds them at runtime, so they need a dynamic/on-device
dump (0 static hits in every representation tested).

---

## Dreamina scheme

metasec constant strings are stored **XOR-encrypted** in `__TEXT:__const` / `__DATA_CONST:__const`
and decrypted lazily on first use into `__bss`, guarded by an atomic "once" flag. Each string has a
tiny inline decrypt stub keyed on the immediate **`0xDEADBEEF`** (`MOV W,#0xBEEF ; MOVK W,#0xDEAD,lsl16`,
bytes `?? DD 97 52 ?? D5 BB 72`).

## Three cipher variants (`tools/deobfuscator/ciph.py`)
All operate per little-endian dword, XOR with key `0xDEADBEEF`; tail (<4) bytes XOR the low key byte:
- **cA** `sub_104F39884`: `ror((w ^ K), 23)`
- **cB** `sub_104F39944`: `prev_dword ^ w ^ K` (chained)
- **cC** `sub_104F39A04`: LCG keystream `v = v*134775813 + 1` (seed 0xDEADBEEF), `w ^ v`

## Relative-pointer hiding
Pointers to the string data/decoder are hidden with an offset computed from a function address:
`delta = ((f & 0x10400040400 | 0xA06…) | 0x1010104) ^ 0xFF5F9EBBF41987DC`, then `target = *slot + delta`.

## Harvesting
`tools/deobfuscator/refsweep.py` sweeps every `adrp/add` ref from the metasec code region, applies the
3 ciphers, and keeps printable results → **2179 strings** recovered. Inventory +
string→using-code map in `data/decoded-strings/`.

## Hypic scheme (`tools/deobfuscator/hypic_strings.py`)

Per-string **one-time-pad XOR**. Each obfuscated string is two independent high-entropy buffers in
`__TEXT:__const` — a `cipher` and a NUL-terminated `key` (placed separately). Decoder (both fns
identical): `while key[i]: dst[i] = cipher[i] ^ key[i]`; key length sets output length. The DEADBEEF
immediate also appears in Hypic (2292 sites) but as a **struct sentinel**, not a string key.

Call-site idiom (callers = metasec classes `MSSenManager`/`MSModelCaBaseHandler`/`MSModelCaToHelper`,
also `+[BDPSSecTool decryptData:]`):
```
ADRL X0,<cipher>(__const) ; ADRL X1,<dst> ; ADRL X2,<key>(__const) ; BL sub_1064A8910
```
Harvest = statically resolve the `ADRL X0`/`ADRL X2` pair before each `BL` to the two decoders →
**437 strings** (`data/decoded-strings/hypic_metasec_strings.txt`, `hypic_decoded.json`). Includes a
~700-char embedded base64 blob (candidate RSA key/cert) and the `/ri/report` request fields
(`sdkver`/`appver`/`deviceplatform`/`did`). Set `METASEC_BIN` to the Hypic Mach-O to re-run.

## CapCut scheme (`tools/deobfuscator/capcut_strings.py`)

No stored strings and no cipher: each string is **materialised at its use site** as a `movz`/`movk`
immediate chain — the plaintext bytes *are* the little-endian immediates. The "obfuscation" is that
nothing ever lands in `__cstring`, so string scanners find nothing. Inline SSO layout (16 bytes, cap 15):
`bytes[0..14] = data`, `bytes[15] = 0xE0 | length`. Example: `0x898f5b4` builds `"captcha"`, tag
`0xE7` (`0xE0|7`). Harvest = reconstruct the immediate chains → **46,360 distinct** strings
(`FullFaceDetect`, `captcha`, `deviceID`, `encrypt_key`, `app_secret`, `JSBRiskControl`, `HDR-Sign`, …).
Strings >15 chars are assembled at runtime from parts, so long metasec leaf names don't appear
statically. Set `METASEC_BIN` to the CapCut Mach-O to re-run.

**Runtime recovery (frida, on-device)** — the long leaf names that aren't static were dumped live
with `tools/dynamic/frida_metasec_dump.py` (native `Memory.scanSync` of the running process over a
metasec needle set): `.iphonems`, `.msp_`/`.mss_`/`.msf3_`, `InitMSRiskDetectModule`,
`DoReportRiskInfo`, `secdeviceid`, `dyn_seed`/`dyn_deviceid`, `msmodel_captcha.*`,
`process_dylds_check.auto_click`, `safetyNet`, `module_check: reqInter;1;sandbox;x-metasec-mssdk-used`,
and live endpoints `mssdk-sg.byteoversea.com`→`mssdk-sg.capcutapi.com` `/ri/report`, `/ms/dyn/check`,
`/ri/report_ext` (SDK `v05.01.08-alpha.17-ov-iOS`, aid 3006, region_type=ov). Redacted dump:
`data/decoded-strings/capcut_runtime_strings.txt` (device ids stripped). This confirms CapCut's
metasec core builds its string table at runtime.

## Portability (important)
NOT plug-and-play — each build re-implements the hide: Dreamina = fixed-key dword XOR + relative
pointers; Hypic = per-string OTP + absolute ADRL; CapCut = inline-immediate SSO (no cipher) + a
separate Pangle 0xDEADBEEF path. Only the *goal* (no plaintext in the string table) is shared; the
mechanism must be re-identified per build. On-device dumping is the only route to CapCut's
runtime-built metasec leaf identifiers.
