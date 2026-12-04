# metasec on-disk cache format (`Library/.iphonems/mssdk/ov/`)

Filename = `<prefix>` + **SHA1(logical_name)** (`sub_104F3D15C`, Dreamina). Logical names: `SaveSensorData`,
`mssdk_setting`, `sdi_v2`, `def`, `seeds`, `setting`, … Per-install content differs. Key = MD5(logical_name),
name-only (no device/app secret — proven by the byte-identical cross-app `.mss_`). `.msfs_` = AES-256-ECB,
key = 32-byte MD5**hex**; `.mss_`/`.msp_`/`.msf3_` = a length-preserving **stream cipher** whose exact
keystream (and raw-16 vs hex-32 key) is still OPEN — see below. (The addresses `sub_104FD8B50` /
`sub_104F40818` are Dreamina; the earlier XXTEA interpretation of that chain is disproven.)

## `.msfs_` — DONE (decryptable off-device, `tools/cache/msfs_decrypt.py`)
Layout `[u64 payload_len][u64 ts_ms][ciphertext]`. ciphertext = **AES-256-ECB**, key =
ASCII of **MD5hex(logical_name)** (32 bytes), PKCS7 → `[u32 rawlen][zlib]`.
Verified: `tt_msfs_eaf8` (sha1("3_ss")) with key MD5hex("SaveSensorData") → accelerometer stream
`0.713,-0.013,0.036|…`. **No device/keychain secret** — fully off-device.

## `.msp_` / `.mss_` / `.msf3_` — cipher ◑ OPEN. Prior "SOLVED = XXTEA" is **DISPROVEN**

### The XXTEA model was a reader-emulation artifact, NOT the on-disk format
An earlier session concluded the cipher was standard **XXTEA** (key = raw MD5(name), last-word length
authenticator; code in `tools/cache/mss_xxtea.py`), "proven" by Unicorn-emulating a Dreamina reader and
by a synthetic round-trip. **That model does not describe the real on-disk files and is wrong for them:**

- **Decisive disproof (length):** XXTEA operates on 32-bit words, so any XXTEA ciphertext length is a
  **multiple of 4** (the model itself requires `file = xxtea(plaintext ‖ pad ‖ u32_le(L))`, always ÷4).
  Real dumped files are **not** ÷4: `.mss_`(mssdk_setting)=**138 B**, `.msp_`(def)=**330 B / 328 B**,
  `.msp_`(sdi_v2)=**858 B / 219 B**. A real XXTEA writer **could not have produced these bytes**. The
  earlier note even observed "223 B … not multiples of 4 … cannot be raw XXTEA ct" and then wrongly
  rationalised it as "extra framing / capture artifact." There is no framing gap — the files are normal;
  XXTEA is simply not the algorithm.
- **`mss_xxtea.decrypt(blob,name)` returns `None` on every real file**, for both apps, incl. the
  4-aligned Dreamina `def` (328 B) — consistent with XXTEA being the wrong cipher, not with a framing quirk.
- **Confirmation in the TikTok core (`MusicallyCore`, `a1577261aa50`):** the XXTEA delta `0x9E3779B9`
  **does not occur anywhere in the binary** (byte scan, 0 hits). This binary contains no XXTEA. The
  Dreamina "opaque-predicate delta redirects the decoy vtable `off_10DC8A440`/`sub_105F1F4A8` into XXTEA
  at `0x10501Bxxx`" story was a mis-followed control-flow-flattening path; the **dismissed "additive
  stream-cipher monolith `sub_105F1F4A8`" is the real cipher class**, not a decoy.

### What the on-disk format actually is (characterised off-device, both apps)
- **Length-preserving, deterministic, byte-granular stream cipher.** Ciphertext length == plaintext
  length (arbitrary, not block-aligned) → not a block cipher / not XXTEA / not ECB+padding. Identical
  plaintext yields identical ciphertext at the **same byte offset**, so it is a keystream XOR/add, not a
  block mode (a block mode would diverge at block granularity, not per-byte).
- **No outer header; ciphertext spans the whole file from offset 0.** `.mss_`(mssdk_setting) is
  **byte-for-byte identical across TikTok and Dreamina** (all 138 B) — so there is no per-file timestamp
  or length header (those would differ), and the key folds in **no device/app/install secret** (the
  keystream is identical across installs). Key is a function of the **logical name only**.
- **Keystream is name-keyed via MD5.** MD5 is the only keyed hash on this path (`mss`/`msp` key =
  `MD5(logical_name)`); raw-16 vs hex-32 and the exact keystream expansion are the open unknowns.
- **Inner plaintext (after decrypt) = `[u32 rawlen_LE][zlib stream]`** — the *same* inner layout as
  `.msfs_` (which is `[u32 rawlen][zlib]` after AES). zlib/inflate (miniz) is statically linked in the
  core (code-length-order table present ×10). This matches the cross-app invariants exactly:
  - `sdi_v2`: ct[0:2] differ across apps (= `rawlen` low bytes, 858 vs 219), ct[2:4] identical
    (= `rawlen` high bytes `00 00`, both < 65536), ct[4:6] identical (= zlib header `78 9c`), ct[6:] differ
    (= deflate payload). I.e. `ks[2]=0x7a, ks[3]=0x64, ks[4]=0x22^0x78=0x5a, ks[5]=0x60^0x9c=0xfc`.
  - `def`: only ct[0] differs across apps (= `rawlen` low byte), ct[1:8] identical — consistent with two
    near-same-size configs sharing `rawlen` bytes 1..3 and the zlib header.
  - The `7a 64 (22 60)` that earlier notes called a "structural marker at offset 2 of `.msp`" is **not** a
    container magic — `def` has `d8 2f` at offset 2. It is just invariant keystream⊕invariant-plaintext
    bytes of `sdi_v2` (keystream bytes `0x7a 0x64` over the zeroed `rawlen` high bytes).

### Known-plaintext oracle (recovered keystream) — `tools/cache/mss_stream.py`
The inner `[u32 rawlen_LE][zlib]` gives plaintext bytes 2,3 == `00` (rawlen high, all samples < 65536)
and 4,5 == `78 9c` (zlib header), hence **keystream bytes at offsets 2,3,4,5 per name**, under both the
XOR and additive combine models:

| name | MD5(name) | ks[2..5] (XOR) | ks[2..5] (ADD) |
|---|---|---|---|
| `mssdk_setting` | `3c5e4835c86e9aa9401a455ce11d454d` | `62 27 7a d5` | `62 27 8a ad` |
| `sdi_v2` | `90ace2c8315e035ac75cd3fa892fea12` | `7a 64 5a fc` | `7a 64 aa c4` |
| `def` | `4ed9407630eb1000c0f6b63842defa7d` | `d8 2f fd 03` | `d8 2f 0d 03` |

Offsets 0,1 (rawlen low) and 6+ (deflate payload) cannot be recovered without inflating, which needs the
keystream — so **no further known-plaintext is extractable offline**. `tools/cache/mss_stream.py` stores
this oracle and exposes `test_generator(fn, model)`: any candidate generator (from a dynamic dump or
further RE) is confirmed/refuted in ms against all three keys = a **96-bit check** (false-positive ≈ 2⁻⁹⁶).
`decrypt(blob, name, fn)` + `inflate_inner()` become a full decryptor the moment a generator passes.

### Decisive new structural fact: the cipher is NONCE-LESS
The keystream for a given name is byte-identical across **both apps and across months of dumps** — e.g.
`sdi_v2` is 858 B in TikTok and 219 B in Dreamina yet both reproduce keystream `… 7a 64 5a fc …`. So
**keystream = PRNG(MD5(name)) with no IV / nonce / per-file seed** (a true two-time-pad reuse). Any
construction needing a per-file nonce is therefore excluded, and the *entire* keystream is a pure function
of the 16-byte MD5 key.

### Exhaustively ruled out offline (as the generator) — all negative vs the 96-bit oracle
XXTEA; RC4 (keys MD5raw/MD5hex 16·lower·upper·32 / SHA1 / SHA256, drops 0/256/512/768/1024/3072);
repeating-XOR; MD5/SHA-1/SHA-256 hash-chains and hash-CTR (`h(key‖ctr)` / `h(ctr‖key)` / `h(key‖ctr‖key)`,
counter as byte · LE4 · BE4 · ASCII-decimal); MD5-OFB variants (`md5(h)`, `md5(key‖h)`, `md5(h‖key)`,
`md5(key⊕h)`); LCGs (glibc/MSVC/NR/Knuth/Java, every MD5 word seed and output byte); xorshift32;
**SM4** (block cipher — S-box and `FK` constants both absent from the binary, cryptanalysis negative);
**ChaCha20 / Salsa20** (keys MD5hex / SHA256 / MD5×2, nonces 0 / MD5 / SHA1 / name); and
**AES-128 & AES-256 in every additive mode (CTR/OFB/CFB share block-0 = `AES_ECB(key, IV)`)** —
key ∈ {MD5raw, MD5hex lower/upper 16·32, SHA1₁₆, SHA256₁₆·₃₂, name}, IV/counter ∈ {0, 1..7 BE·LE,
MD5, MD5-wordswap, MD5-rev, SHA1, name}, both cipher directions, both combine models, and output
word-byte-swap. No hit anywhere. The AES routines that exist reference the **stock** S-box (standard
forward S-box ×3 at `0x26855494`/`0x26942f20`/`0x26d46aa0`, inverse ×6, Te0 T-tables ×5, used by the
helpers `sub_10E2E9EC`, `sub_121C69D8`/`…6C24`, `sub_14DF47C4`/`…48C0`) and the **SM4 S-box is absent**
(0 hits). So the leading explanation if AES/a block cipher is involved is a **runtime-built key/counter
derivation** (not any stock name→material mapping) rather than a modified round function; a fully custom
PRNG remains possible. (A byte-scan for an *arbitrary* non-standard 256-byte permutation table was not
run — it is not reliably pattern-matchable — so a modified-S-box variant is not formally excluded.)

### Minimal remaining unknown + why static is blocked
What is left is exactly: **the expansion `PRNG(16-byte MD5(name)) → byte keystream`**, which is *not* any
stock cipher under any stock name→material mapping. Pinning it needs the worker's bytes. Static anchoring
is blocked in `MusicallyCore`: the logical names, the `.mss_`/`.msp_`/`.msfs_` prefixes and the
`…/.iphonems/mssdk/ov/` path are all **runtime-built (0 literal string hits — reconfirmed)**; the binary
carries **11 zlib/inflate copies and 3 AES copies**, so "find inflate / find AES, walk back to the key
reader" is ambiguous; MD5 (`sub_10AAAAF0` update / `sub_10AAABE0` compress) is a shared crate used
binary-wide; the image is 607 MB obfuscated Rust; emulation is unavailable (>64 MB snapshot). The next
step is **dynamic** — see [`samples/runtime_dumps/mss_cipher_progress.md`](../samples/runtime_dumps/mss_cipher_progress.md):
hook MD5-update to capture `(name → key)`, then put a `MemoryAccessMonitor` on the key buffer so the
**first function that reads the 16 key bytes is the real stream cipher**; dump its I/O and feed the
observed keystream to `mss_stream.test_generator` to lock the construction. (Also re-examine the Dreamina
self-contained AES `sub_10584B470`/S-box `0x10a8fee58` and the `sub_105F1F4A8` additive-monolith in the
Dreamina IDB, not loadable here.)

## Equivalent policy content (already clear)
MLBB ships the same class of integrity config in plaintext `igf.ccf` (see `tools/navi/`): JB path list
+ a task that uploads the UnityFramework binary to the server for tamper comparison.
