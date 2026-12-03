# `.mss_` / `.msp_` cipher — confirmed parts + emulator keystream oracle

The cache cipher for `.mss_`/`.msp_`/`.msf3_` is a **custom additive stream cipher with an appended
authenticator** (AEAD-style). Verified by disassembly + IDA emulation on DreaminaOversea
(`ea54f4589cb3`). The keystream generator (`sub_105F1F4A8`, ~29KB flattened) is not yet reimplemented;
the **plaintext is not yet recovered** (see `docs/07-cache-format.md` for the two open hypotheses).

## Confirmed
```python
import hashlib
def mss_key(scheme_name: str) -> bytes:
    # raw MD5 of the ASCII scheme name, NO trailing NUL, 16 bytes (AES-128-size key buffer)
    return hashlib.md5(scheme_name.encode()).digest()

def decrypt(ciphertext: bytes, keystream: bytes) -> bytes:
    # additive stream cipher: plaintext = ciphertext XOR keystream(key)
    return bytes(c ^ keystream[i] for i, c in enumerate(ciphertext))
```
Scheme names (de-obfuscated from 16-byte consts via `sub_104F2B620`): `.mss` = "SettingsEncrypt",
`.msp` = "PBStringEncrypt". `MD5("SettingsEncrypt")` = `3c6af4b9bc873e0a4b068341ada8c9b9`.

## Keystream oracle via the IDA emulator (mechanically correct)
Run the real worker on an all-zero "ciphertext" of length N → the in-place buffer at `0x10501b3ac`
(just before free) is `keystream[0:N]` for that key; then XOR with the real blob.

1. build arg0 = Rust slice {ptr→zeroed N bytes, len=N}, arg1 = {ptr→MD5(scheme), len=16}
2. call `sub_104F40818(arg0, arg1, X8=out)`; break at `0x10501b3ac`; read N bytes = keystream
3. `decrypt(blob, keystream)`

CAVEAT: with the documented scheme names this currently yields garbage and the worker returns NULL
(auth fail) — consistent with a global/lazy-static cipher state not populated in isolated emulation,
or extra key material. Resolve by emulating the full loader `sub_104F2AF24` (module ctors first), or
reversing `sub_105F1F4A8` setkey, or a frida hook on-device.

## Call chain
`sub_104F40818(ct, key, X8=out)` → `sub_10501B128` (Q0=key[:16], NUL-scan, zero-pad 16) →
`sub_10501B1E4` (driver; obf vtable `off_10DC8A440` = {new 0x105f1f74c, 0x105f1f940, final 0x105f1f85c,
update 0x105f1fab8} — all into `sub_105F1F4A8`). `sub_104F446D8` = skip-16-bytes trampoline (the `BR X5`
at 0x104f40858 is dead). NOT AES/RC4/ChaCha20/Salsa20.
