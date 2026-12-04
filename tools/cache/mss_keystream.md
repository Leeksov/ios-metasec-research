# `.mss_` / `.msp_` / `.msf3_` cipher — status: ◑ OPEN. Prior "XXTEA" is **DISPROVEN**

## Verdict
The on-disk `.mss_`/`.msp_`/`.msf3_` blobs are **not XXTEA**. The XXTEA model (see
`tools/cache/mss_xxtea.py`, "proven" by Unicorn-emulating a Dreamina reader) describes a
reader-emulation artifact, not the real files:

- **XXTEA ciphertext is always a multiple of 4 bytes.** Real dumped files are not: `.mss_`(mssdk_setting)
  = 138 B, `.msp_`(def) = 330 B (TikTok) / 328 B (Dreamina), `.msp_`(sdi_v2) = 858 B / 219 B. A real XXTEA
  writer could not have produced them. `mss_xxtea.decrypt()` returns `None` on all of them.
- The TikTok core `MusicallyCore` (`a1577261aa50`) contains **no** XXTEA delta `0x9E3779B9` (0 byte-scan hits).
- The Dreamina "monolith `sub_105F1F4A8`" earlier dismissed as a decoy is the **real** cipher class; the
  `0x10501Bxxx` XXTEA was a mis-followed control-flow-flattening path.

## What the format actually is (characterised off-device, TikTok + Dreamina)
- **Length-preserving, deterministic, byte-granular stream cipher.** `len(ciphertext) == len(plaintext)`,
  arbitrary (not block-aligned). Identical plaintext → identical ciphertext at the same offset ⇒ keystream
  XOR/add, not a block mode.
- **Whole file is ciphertext from offset 0; no header.** `.mss_`(mssdk_setting) is byte-identical across
  both apps (138 B) ⇒ no timestamp/length header and **no device/app/install secret** in the key.
- **Key = `MD5(logical_name)`, name-only.** raw-16 vs hex-32 still to confirm dynamically.
- **Inner plaintext = `[u32 rawlen_LE][zlib]`** (same inner layout as `.msfs_`; miniz inflate is linked in
  the core). Cross-app invariants confirm it, e.g. `sdi_v2`: ct[0:2] vary (rawlen low), ct[2:4] = `rawlen`
  high `00 00`, ct[4:6] = zlib `78 9c`, ct[6:] vary. (The `7a 64` some notes called a "marker at offset 2"
  is just keystream over the zeroed rawlen-high bytes — `def` has `d8 2f` there, so it is not a magic.)

## Ruled out offline (as the keystream generator), via a 48-bit known-plaintext oracle on `78 9c`
XXTEA, RC4, repeating-XOR, MD5/SHA hash-chains, MD5-CTR `md5(name‖i)` (all endians / orders),
LCGs (glibc/MSVC/NR/Knuth, incl. seed `0xDEADBEEF`), and **AES-CTR/CFB/OFB** keyed by
`MD5raw / MD5hex / SHA1 / SHA256(name)` with IV ∈ {0, MD5, MD5hex16, SHA1, name}. None match. The AES
S-box is present (×3) so AES is this binary's symmetric primitive, but the cache does not use a stock AES
stream mode with a stock name→key/IV derivation.

## Next step — dynamic (static is blocked: runtime-built names/path, shared MD5, 607 MB Rust, no emulation)
See `samples/runtime_dumps/mss_cipher_progress.md` for the exact Frida hook: capture `(name → key)` at the
MD5 update, then `MemoryAccessMonitor` the key buffer so the first reader of the key bytes is the stream
cipher; dump its I/O to read the keystream expansion directly.
