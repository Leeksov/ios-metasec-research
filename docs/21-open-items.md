# Open items — what is NOT yet done / not yet known

Snapshot as of the TikTok pass — IDA `MusicallyCore` **v47.9.0** (static addresses) + on-device
runtime **v48.0.0** (`version_code 480032`; live tap + dumped Navi modules), iOS 17.2. This is the
single source of truth for remaining work; each item says exactly what would close it.

## Done (for context)
- **Module delivery source** — live-confirmed on device (see `docs/13` §5): hosts
  `mssdk-va.tiktokv.com` / `mssdk-ru.tiktokv.com`, endpoints `/ms/get_seed`, `/ms/dyn/task`,
  `/ri/report`, full query-param set, `sdk_ver=v05.03.03-alpha.1-ov-iOS`.
- **Navi VM in TikTok** — confirmed at runtime (static search missed it: engine is LCG-obfuscated,
  no literals). Three bytecode modules dumped from device and decoded (`docs/15`): `oec_dyn_sign`
  (signer, header `X-TTS-CSID`), `dy_229` (ARX-160 digest), `dy_548` (digest helper).
- **Signer `oec_dyn_sign`** — fully reversed + **byte-exact** C++ reimpl validated against the
  interpreter (`tools/signing/oec_dyn_sign.{cpp,h}`, `docs/17`): SHA-256(TLV input) ×2 → RC4
  (key = `SHA256(header)[2:18]`) → XOR-whitening → 120-byte blob.
- **`dy_229`** — byte-exact C++ reimpl (`tools/signing/dy_229.{cpp,h}`, `docs/19`); custom
  160-bit ARX content hash (not a whitebox/S-box).
- **`navi_vm.py`** — working Navi interpreter (`tools/navi/navi_vm.py`, `docs/20`); runs the modules.
- **`.msfs_` sensor cache** — decrypted off-device (AES-256-ECB, key = MD5hex("SaveSensorData")).
- **Strings / detection / fingerprint** — TikTok: no obfuscation on the integration layer
  (`docs/10`); detection surface is 3rd-party (PayPal `PPRiskMagnes` + App-Store receipt), metasec's
  own checks are in the encrypted blobs (`docs/11`); collection via the TSPK pipeline (`docs/12`).

## Open

### 1. Live signed headers (X-Argus / X-Gorgon / X-Ladon / X-Khronos / X-TTS-CSID)  — NOT captured
The on-device tweak captured the request **URL + params** via `-[TTNetworkManagerChromium apiHttpInterceptor:]`,
but the request object at that stage exposes `URL` and **not** the signed headers via KVC
(`allHTTPHeaderFields`/`headerField`/… return nil) → the signature headers are attached later in the
TTNet/cronet pipeline. **Close it:** swizzle a later-stage method (or reflect the real `TTHttpRequest`
header accessor / hook the header-set path), or hook the cronet send boundary. Pure ObjC where possible.

### 2. Native → signer-ctx binding  — partially OPEN  (`docs/14`)
The signer algorithm is byte-exact, but *which request field fills each ctx slot* is only partly
recovered (the ctx is assembled Rust-side into VM linear memory behind a runtime vtable). CONFIRMED-ish:
`+0x80`=unix timestamp, `+0x88`=aid, body→`md5Hex` path. OPEN: buf3–buf6 slot→field, the Rust-injected
device params (device_id/install_id/sec-device-id/cdid), whether `dy_229`'s ARX-160 feeds `+0x70`, and
the `+0x68`/`+0x6a` scalars. **Close it:** one dynamic dump of `r0` (ctx ptr) at the Navi `entry` call.

### 3. Actually downloading a module (replay)  — NOT done
We have the exact `GET https://mssdk-va.tiktokv.com/ms/dyn/task?<params>`; replaying it needs the signed
headers (item 1) or self-minting them (signer is byte-exact, but needs item 2 + live device params).
Also **no `.m` write was observed** during capture windows (cache fresh; `/ms/dyn/task` returned no new
module) — a real delivery must be triggered/awaited to watch the `.m`/`.t` land.

### 4. Cache `.mss_/.msp_/.msf3_` keystream generator  — UNRECOVERED  (`docs/07`, `tools/cache/mss_stream.py`)
Proven: nonce-less, deterministic, length-preserving stream; key = `MD5(logical_name)`; inner plaintext
`[u32 rawlen][zlib]`. Exhaustively **ruled out** XXTEA/RC4/XOR/hash-chains/CTR/LCG/AES-stream/SM4/ChaCha
vs a known-plaintext oracle. Only unknown = the `PRNG(16-byte MD5) → keystream` expansion; static-blocked
(runtime-built names, Rust core, no emulation). **Close it:** dump `key + ciphertext + plaintext` from the
in-memory reader (native hook — not reachable via ObjC swizzling), feed to `mss_stream.test_generator`.

### 5. oecsec `.css_ / .ooo_` + `.msf3_`  — names unresolved, blocked on item 4  (`docs/16`)
Logical names are runtime-built (27k-candidate brute = no match); encrypted with the same name-keyed
stream cipher as `.mss/.msp`. `.css_1f14…` = plaintext `'0'` (flag/counter). Closes with item 4.

### 6. `dy_548` / `/ri/report` protobuf schema  — OPEN, native-side  (`docs/18`)
The `dy_548` Navi module turned out to be a **digest helper**, not the report builder — the `/ri/report`
protobuf body is assembled in **native** code (not in the module). So the exact field schema is NOT
recovered. Opcodes `op68/op77/op106` in its CFG-flattened dispatcher are unreachable/unpinned (do not
affect output). **Close it:** reverse the native report assembler, or capture an `/ri/report` body live.

### 7. Residuals in the byte-exact reimpls (cosmetic, not correctness)
- `oec_dyn_sign`: the `buf32` field (RC4-payload[12:44]) is a CRC-32-table diffusion of `digest0`; the
  blob is byte-exact but `buf32` is supplied rather than re-derived purely from ctx (`docs/17`).
- `dy_229`: byte-exact via 1:1 bytecode transpile; no compact algebraic round description (`docs/19`).

### 8. Tooling / packaging notes
- The capture **tweak lives outside this repo** (`../metasec-tweak/`, per policy) and is not committed.
  Working build on this device = roothide scheme, arm64e, installed via `dpkg` after a clean ElleKit.
  (A mixed rootless-force + roothide install sequence once tripped ElleKit's integrity self-check —
  "Ellekit files are corrupted"; resolved by reinstalling the ellekit package.)
- Static addresses of the Rust task-fetch / download / cache-reader / stream-cipher functions in the
  TikTok image were not located (no-emulation bound; >64 MiB snapshot).

## Not applicable / decided
- iOS forbids downloaded native code, so metasec "modules" are **Navi bytecode + data/config**, never
  native dylibs. (Confirmed: the delivered `.m` are plaintext `voice_plugin.plugin` bytecode.)
