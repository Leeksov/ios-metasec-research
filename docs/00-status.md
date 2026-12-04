# Status — what is cracked vs open

Snapshot of the metasec/mssdk reversing across the ByteDance iOS family (Dreamina, Hypic, CapCut, TikTok, MLBB).
Full remaining-work list: **[21 — open items](21-open-items.md)**.

| Area | Status | Notes |
|---|---|---|
| **Navi VM** (engine, format, delivery, disasm) | ✅ fully reversed | 576/576 code bodies; `tools/navi/navi_vm.py` runs programs. **TikTok runtime-confirmed**: 3 modules dumped on-device. [navi-vm](navi-vm/README.md) · [15](15-tiktok-navi-modules.md) |
| Navi programs | ✅ reversed · signer+dy_229 byte-exact | `oec_dyn_sign` (signer → **byte-exact C++**), `dy_229` (**ARX-160 hash**, byte-exact C++), `dy_548` (digest helper; `/ri/report` assembled natively), `navi_pbc`, `igf`. [17](17-oec-dyn-sign-logic.md) [18](18-tiktok-dy548-riskreport.md) [19](19-tiktok-dy229-whitebox.md) [20](20-navi-vm-interpreter.md) |
| **Module delivery source** (TikTok) | ✅ live-confirmed | hosts `mssdk-{va,ru}.tiktokv.com`; `/ms/get_seed` + `/ms/dyn/task` + `/ri/report`; `sdk_ver=v05.03.03-alpha.1-ov-iOS`. [13 §5](13-tiktok-control-plane.md) |
| **String obfuscation** | ✅ 4 builds | Dreamina dword-XOR `0xDEADBEEF`; Hypic one-time-pad; CapCut inline-SSO; **TikTok = none on integration layer** (core names runtime-built). [02](02-string-deobfuscation.md) [10](10-tiktok-strings.md) |
| **Jailbreak / anti-debug / detection** | ✅ mapped | Dreamina: 6 checks → OR → report. TikTok: visible surface is 3rd-party (`PPRiskMagnes` + receipt); metasec's own checks are in the encrypted cache. [03](03-jailbreak-antidebug.md) [11](11-tiktok-detection.md) |
| **Fingerprint / captcha** | ✅ mapped | ObjC collectors + `.msfs_` sensor stream; TikTok via the **TSPK** pipeline; `BDTuring` captcha. [04](04-sensor-fingerprint.md) [12](12-tiktok-fingerprint.md) |
| **Control-plane / network** | ✅ mapped | seed/task/settings pull; TikTok hosts+endpoints live-confirmed. [05](05-control-plane-signing.md) [13](13-tiktok-control-plane.md) |
| **Request signing (MLBB)** | ✅ reproduced | X-Gorgon/X-Khronos/X-SS-STUB, `tools/signing/xgorgon.py`, validated vs device + prod-accepted. [08](08-request-signing.md) |
| **Request signing (TikTok)** | ✅ algo byte-exact · ◑ live headers open | `oec_dyn_sign` reimplemented byte-exact (SHA-256 ×2 → RC4 → whitening). OPEN: the native→ctx field binding ([14](14-tiktok-sign-ctx.md)) + live capture of the X-Argus/Gorgon header values ([21](21-open-items.md)). [09](09-tiktok-signing.md) [17](17-oec-dyn-sign-logic.md) |
| **Cache `.msfs_`** | ✅ decrypted off-device | AES-256-ECB, key=MD5hex(name). `tools/cache/msfs_decrypt.py`. [07](07-cache-format.md) |
| **Cache `.mss_/.msp_/.msf3_/.css_/.ooo_`** | ◑ cipher OPEN · XXTEA DISPROVEN | Length-preserving, **nonce-less** name-keyed stream (keystream=`PRNG(MD5(name))`, inner `[u32 rawlen][zlib]`). All stock ciphers ruled out vs a 96-bit oracle. Only unknown = the PRNG expansion → needs a dynamic keystream dump. `tools/cache/mss_stream.py`. [07](07-cache-format.md) [16](16-tiktok-oecsec-cache.md) |
| **Hypic `/ri/report` key** | ✅ extracted | RSA-2048 pubkey (AES-wrapped). [06](06-crypto-risk.md) |
| **Module download (replay)** | ◑ open | exact `/ms/dyn/task` URL+params known; needs signed headers (live) or self-mint. [21](21-open-items.md) |

Legend: ✅ done · ◑ partial/open.
