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

## `.msp_` / `.mss_` / `.msf3_` — mechanism mapped, plaintext not yet recovered
Mechanism (verified by disassembly + IDA emulation):
- **Key = raw `MD5(scheme_name)`, 16 bytes** (128-bit; the `calloc(4,4)` key buffer confirms it). Scheme
  name is a 16-byte obfuscated const de-obfuscated at load: `sub_104F2AF24` passes
  `BC DB D9 AA 3A 0B 13 07 90 DB DD AB 06 15 04 75` → `sub_104F2B620` → ASCII **"SettingsEncrypt"** (15 chars,
  NO trailing NUL). `.msp` analogously "PBStringEncrypt". `sub_104F3CF7C`→`sub_104EB929C` = MD5 (emulated:
  `MD5("SettingsEncrypt")` = `3c6af4b9bc873e0a4b068341ada8c9b9`).
- **Cipher = custom additive stream cipher with AEAD auth.** `decrypt(ct)=ct XOR keystream(key)`, keystream
  fixed per key, **no external IV/nonce** (proven: two same-scheme `.msp` blobs share bytes `[2:6]`=`7a 64 22 60`
  byte-for-byte while other bytes differ → per-byte XOR). Wrong key ⇒ worker returns NULL ⇒ empty output
  (appended authenticator).
- **Call chain** (the `BR X5` in `sub_104F40818` is dead code / a skip-trampoline via `sub_104F446D8`):
  `sub_104F40818(ct, key, X8=out)` → `sub_10501B128` (zero-pads key16) → `sub_10501B1E4` (driver; obf vtable
  `off_10DC8A440`) → monolith **`sub_105F1F4A8`** (0x105f1f4a8, ~29KB flattened) = the keystream generator.
  NOT AES/RC4/ChaCha20/Salsa20 (no ARMv8 AES/SHA insns; extracted keystream matches none).
- **Why not solved yet**: emulating the worker in isolation with `key=MD5(scheme)` yields high-entropy garbage
  + NULL for every scheme name. Two live hypotheses: (1) the generator reads a process/module **global / lazy-static**
  (baked master key or ctor-initialised table) not populated in isolated emulation; (2) extra key material
  (salt/device component) or an unstripped header is mixed in. Captured keystream (zero-pt run, key=MD5("mssdk_setting"),
  32B): `96426412a70a64a4778fe218bba69274c14437ba5ecf56cdc7bd7e1f0905b9e3`.
- **Finish by**: (a) emulate the full loader `sub_104F2AF24` end-to-end (run module ctors first) so any global
  cipher state is populated — tests hyp (1); (b) reverse the generator `sub_105F1F4A8` `setkey` to see if it folds
  a second global key; (c) frida hook `sub_104F40818` on-device (in=ct, out=plaintext) — definitive, on-device.
- Confirmed-reusable code + the emulator keystream-oracle: `tools/cache/mss_keystream.md`.

## Equivalent policy content (already clear)
MLBB ships the same class of integrity config in plaintext `igf.ccf` (see `tools/navi/`): JB path list
+ a task that uploads the UnityFramework binary to the server for tamper comparison.
