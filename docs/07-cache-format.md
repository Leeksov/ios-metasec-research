# metasec on-disk cache format (`Library/.iphonems/mssdk/ov/`)

Filename = `<prefix>` + **SHA1(logical_name)** (`sub_104F3D15C`). Logical names: `SaveSensorData`,
`mssdk_setting`, `sdi_v2`, `def`, `seeds`, `setting`, … Per-install content differs (resource-id based,
not content hash). Reader `sub_104FD8B50`; decrypt `sub_104F40818`; key = MD5(scheme name)
(raw 16-byte MD5 for `.mss`/`.msp`; 32-byte MD5**hex** for `.msfs`).

## `.msfs_` — DONE (decryptable off-device, `tools/cache/msfs_decrypt.py`)
Layout `[u64 payload_len][u64 ts_ms][ciphertext]`. ciphertext = **AES-256-ECB**, key =
ASCII of **MD5hex(logical_name)** (32 bytes), PKCS7 → `[u32 rawlen][zlib]`.
Verified: `tt_msfs_eaf8` (sha1("3_ss")) with key MD5hex("SaveSensorData") → accelerometer stream
`0.713,-0.013,0.036|…`. **No device/keychain secret** — fully off-device.

## `.msp_` / `.mss_` / `.msf3_` — cipher SOLVED = **XXTEA**; samples anomalous
Mechanism (fully reverse-engineered + proven by Unicorn emulation of the real reader; validated code
`tools/cache/mss_xxtea.py`). The earlier "additive stream cipher / keystream monolith `sub_105F1F4A8`" was
WRONG — a red herring. The obf vtable `off_10DC8A440` stores decoy pointers (0x105f1f74c…) but the driver
`sub_10501B1E4` adds a runtime opaque-predicate delta that redirects every call to the real cipher at 0x10501Bxxx.
- **Cipher = standard XXTEA (Corrected Block TEA), DECRYPT** over the whole file as little-endian 32-bit words.
  DELTA=`0x9E3779B9`, rounds=`6 + 52//n`. `sub_10501B918` is CFF junk (adds X0 to LR to skip bytes).
  - new `sub_10501B42C`: calloc(ceil(len/4)·4), memcpy (zero-pad to word), *out=wordcount.
  - update `sub_10501B798`→`sub_10501B7B4`: XXTEA decrypt (`v[p] -= MX`). sum schedule obfuscated:
    `sum_init=(52//n)*DELTA+0xB54CDA56` (==rounds·DELTA, 0xB54CDA56==6·DELTA); `sum-=DELTA` written as
    `sum=(sum^0x61C88646)+(0xC3910C8C&(sum<<1))+1`.
  - final `sub_10501B53C`: the **authenticator** = last decrypted 32-bit word is the plaintext length L,
    valid iff `4n-7 ≤ L ≤ 4n-4`; copies L bytes out, else returns NULL. (So a valid file = XXTEA-encrypt of
    `plaintext ‖ 0-pad ‖ u32_le(L)`, length always a multiple of 4.)
- **Key = raw `MD5(logical_name)`, 16 bytes** = 4 LE words (NOT MD5(scheme)). Reader `sub_104FD8B50`:
  `key = sub_104F3CF7C(logical_name, 0)` (flag 0 = 16-byte raw MD5, flag 1 = 32-byte hex). `sub_104F3CF7C`
  just MD5s the name (`sub_104EB929C`) — no salt/global folded in. Names (SHA1→filename confirmed):
  dr_mss="mssdk_setting", dr_msp="sdi_v2", hy_msp="def", dr_msf3="mssdk".
  NOTE: the public API `sub_104F2AF24` ("SettingsEncrypt", MD5=`3c6af4b9…`) is a DIFFERENT entry that
  HEX-DECODES its input first and uses flag 1 — it is NOT the on-disk cache path.
- Call chain: `sub_104F40818(ctObj, keyObj, X8=out)` passes ct.ptr=[+0x10]/ct.len=[+0xC] straight to
  `sub_10501B128`→`sub_10501B1E4` (driver) → the 0x10501Bxxx XXTEA. (The `BR X5` is dead / `sub_104F446D8`
  skip-trampoline, as before.)
- **Proven**: a synthetic file `encrypt('{"enable":true,…}', "mssdk_setting")` decrypts back to the exact JSON
  through the real reader emulation (final_ret non-null). `tools/cache/mss_xxtea.py` self-test round-trips.
- **But the captured sample blobs do NOT decrypt.** On the authentic reader path `final()` returns NULL for
  all four, with the correct key and whole-file ct. dr_mss=138 B and dr_msp=223 B are **not multiples of 4**,
  so they cannot be raw XXTEA ciphertext — they carry extra framing. Exhaustive (name×offset×trim×endian)
  sweeps with the length-authenticator find nothing. Cross-app `.msp` sharing bytes[2:6]=`7a 64 22 60` under
  the SAME MD5("sdi_v2") rules OUT per-install keying. Single remaining unknown = the outer framing /
  provenance of these specific captured bytes (likely a newer on-disk container the analyzed binary's reader
  does not parse, or a capture artifact) — NOT a crypto gap. See `samples/runtime_dumps/mss_cipher_progress.md`.

## Equivalent policy content (already clear)
MLBB ships the same class of integrity config in plaintext `igf.ccf` (see `tools/navi/`): JB path list
+ a task that uploads the UnityFramework binary to the server for tamper comparison.
