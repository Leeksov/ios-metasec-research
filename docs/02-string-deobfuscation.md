# metasec string obfuscation

metasec hides its constant strings in `__const`, decrypted lazily into `__data`/`__bss` on first use
under an atomic once-flag. **The scheme is per-build (compiler-codegen-specific), not one algorithm.**
So far two fully reversed (Dreamina, Hypic); CapCut pending.

| | **Dreamina** `ea54f4589cb3` | **Hypic** `547da731befa` |
|---|---|---|
| Key | fixed immediate `0xDEADBEEF` | **per-string random key buffer** in `__const` |
| Cipher | per-dword `XOR 0xDEADBEEF` + {ROR#23 \| prev-chain \| LCG} (3 variants) | plain byte `XOR` of two pads (one-time-pad) |
| Data | ciphertext in `__const` → `__bss` | cipher **and** key both in `__const` (key NUL-terminated → length) |
| Pointer hide | relative `base+delta` | three absolute `ADRL` (X0=cipher, X1=dst, X2=key) |
| Decoder | ~377 inline stubs | 2 shared fns `sub_1064A8910` (348) / `sub_105CB190C` (89) |
| Guard | atomic once-flag | atomic once-flag (`LDAR`/`STLR`) |
| Recovered | 2179 | 437 |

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

## Portability (important)
NOT plug-and-play across the family — each build re-implements the hide. Dreamina = fixed-key dword
XOR + relative pointers; Hypic = per-string OTP + absolute ADRL. Only the *idea* (once-guarded decode
of `__const` data) is shared; the decoder, key source, cipher and pointer encoding must be
re-identified per build. CapCut (119 DEADBEEF sites, likely a third profile) — agent in progress.
