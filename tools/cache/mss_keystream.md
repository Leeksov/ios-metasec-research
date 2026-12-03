# `.mss_` / `.msp_` / `.msf3_` cipher — SOLVED: **XXTEA** (not a stream cipher)

Superseded framing: this file previously described a "custom additive stream cipher + keystream monolith
`sub_105F1F4A8`". That was WRONG. The real cipher is **standard XXTEA**, fully reversed and validated.
Use **`tools/cache/mss_xxtea.py`** (decrypt/encrypt, self-test round-trips). Verified by disassembly +
Unicorn emulation of the real reader on DreaminaOversea (`ea54f4589cb3`).

## What it is
```python
# key = raw MD5(logical_name), 16 bytes = 4 little-endian words
# decrypt = XXTEA-decrypt(whole_file_as_LE_words, key); then last word = plaintext length (authenticator)
from tools.cache.mss_xxtea import decrypt, encrypt
decrypt(blob, "mssdk_setting")   # -> plaintext bytes, or None if the length-word check fails
```
- Standard XXTEA: `DELTA=0x9E3779B9`, `rounds = 6 + 52//nwords`, `v[p] -= MX` (decrypt).
- The binary obfuscates the sum schedule: `sum_init=(52//n)*DELTA+0xB54CDA56` (==rounds·DELTA), and
  `sum -= DELTA` as `sum=(sum^0x61C88646)+(0xC3910C8C&(sum<<1))+1`. Reimpl is byte-exact vs. the worker.

## Real functions (the obf vtable `off_10DC8A440` decoys into these at runtime)
- new   `sub_10501B42C` — pack bytes into ceil(len/4) zero-padded LE words.
- update `sub_10501B798`→`sub_10501B7B4` — XXTEA decrypt the word array.
- final `sub_10501B53C` — last decrypted word = plaintext length L (valid iff 4n-7≤L≤4n-4); copy L bytes, else NULL.
- `sub_10501B918` = control-flow-flattening junk (adds X0 to LR to skip the following `SUB SP` bytes).

## Key schedule
Reader `sub_104FD8B50` → `key = sub_104F3CF7C(logical_name, 0)` = raw MD5(name), no salt/global.
Logical names (SHA1 → filename confirmed): `mssdk_setting`(.mss), `sdi_v2`/`def`(.msp), `mssdk`(.msf3).
The public API `sub_104F2AF24` ("SettingsEncrypt", MD5 3c6af4b9…) is a separate HEX-string entry, not the cache path.

## Samples caveat
`mss_xxtea.decrypt()` returns None on the captured sample blobs — the REAL SDK reader also returns NULL on
them (emulated end-to-end). dr_mss=138 B / dr_msp=223 B aren't multiples of 4, so they are not raw XXTEA ct;
they carry extra framing of unknown provenance. The algorithm is proven correct via synthetic round-trip
through the real reader. See `samples/runtime_dumps/mss_cipher_progress.md`.
