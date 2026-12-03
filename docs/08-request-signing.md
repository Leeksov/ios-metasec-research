# Request signing (X-Gorgon / X-Khronos / X-SS-STUB)

ByteDance signs protected TTNet requests with **X-Gorgon + X-Khronos + X-SS-STUB**. Two realisations
in this family:
- **TikTok / mssdk**: the signer is a **downloaded Navi program** `oec_dyn_sign` (rotatable bytecode —
  see [Navi VM](navi-vm/README.md)); mssdk itself delegates to TTNet (`needCommonParams:1`, see
  [05 — control-plane & signing](05-control-plane-signing.md)).
- **MLBB**: the signer is **native**, statically linked into `UnityFramework` (segment `__BD_TEXT`,
  vmaddr base `0x2124000`). Two builds reversed and confirmed identical algorithm: 2.1.61 (plaintext)
  and 2.2.16 (OLLVM + MBA + encrypted strings, all mapped 1:1). This is the one fully reimplemented in
  `tools/signing/xgorgon.py`.

## Recipe (MLBB, validated byte-for-byte vs a live device)
- **X-Khronos** = `str(unix_ts)` (uint32 `timeIntervalSince1970`).
- **X-SS-STUB** = `MD5(request_body).hexdigest().upper()` on POST; absent on GET (→ 16 zero bytes). It is
  an *input* to X-Gorgon.
- **X-Gorgon** = `sign(url, cookie, x_ss_stub|body, khronos, flags=0)`:
  - 20-byte input = `md5(query)[0:4] ‖ stub[0:4] ‖ md5(cookie)[0:4] ‖ md5(session_id)[0:4] ‖ khronos_BE`,
    where `query` = the `?…#` part of the URL, `stub` = hex-decoded X-SS-STUB (else zeros),
    `session_id` = the cookie's `session_id=` value.
  - core `sub_2DA6C58` = **RC4-like with a deliberately BROKEN swap** (KSA/PRGA do `S[i]=S[j]` but never
    write `S[j]` — so stock RC4 won't match), key = `[0xD9, flags_hi, r>>8, 0, r>>16, r>>24, flags_lo, 0]`
    where `r` = a CRC32 (poly `0x04C11DB7`) self-hash of the first 28 bytes of the signer's own code
    (`0x0d4326d9` for 2.1.61; per-build).
  - final per-byte transform: `n ^ ~revbits(nibble_swap(d[k]) ^ d[k+1])`.
  - output = 6-byte header `[0x83,0,0,0,flags_hi,flags_lo]` + 20 transformed bytes = 26 bytes → lower-hex
    (52 chars).

## Validation
Reproduced the device's X-Gorgon **byte-for-byte** for `GET /game/v1/send` and 3 live POSTs
(`/game/v1/report`, `/risk_ctl/report`, device flags=0, r=`0x0d4326d9`). Then **self-minted a fresh
X-Gorgon offline (no device) and the production server accepted it** — `gpsdk-sg.bytegsdk.com/game/v1/send`
returned the module manifest, and all 37 `.ccf` modules were pulled from the BytePlus TOS CDN. So MLBB's
request signing is fully reproduced for GET and POST; no device secret is involved.

Usage: `from tools.signing.xgorgon import sign; sign(url, cookie, x_ss_stub=None, body=..., khronos=None, flags=0)`.
Test vectors in the module's `__main__`.
