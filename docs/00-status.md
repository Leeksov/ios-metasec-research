# Status — what is cracked vs open

Snapshot of the metasec/mssdk reversing across the ByteDance iOS family (Dreamina, Hypic, CapCut, TikTok, MLBB).

| Area | Status | Notes |
|---|---|---|
| **Navi VM** (engine, format, delivery, disasm) | ✅ fully reversed | 576/576 code bodies, 38/38 containers; `navi_vm.py` runs programs. [navi-vm](navi-vm/README.md) |
| Navi loaded programs | ✅ logic reversed | `oec_dyn_sign` (signer), `dy_229` (S-box transform), `dy_548` (/ri/report), `navi_pbc` (anti-cheat), `igf` (integrity config) |
| **String obfuscation** | ✅ 3 schemes | Dreamina dword-XOR 0xDEADBEEF (2179); Hypic one-time-pad (437); CapCut inline-immediate SSO (46k). [02](02-string-deobfuscation.md) |
| **Jailbreak / anti-debug** | ✅ mapped | 6 checks → OR → risk report; rootless-aware; dyld-notifier integrity. [03](03-jailbreak-antidebug.md) |
| **Fingerprint / captcha** | ✅ mapped | two ObjC collectors; `secdeviceid`/`sdi_v2` = KV store; sensor→`.msfs_`. [04](04-sensor-fingerprint.md) |
| **Control-plane / network** | ✅ mapped | seed(1h)/task(12h)/settings(2h) pull; hosts `i.isnssdk.com`/`mon.byteoversea.com`; `/ms/dyn/check`. [05](05-control-plane-signing.md) |
| **Request signing** | ✅ reproduced | X-Gorgon/X-Khronos/X-SS-STUB, runnable `tools/signing/xgorgon.py`, validated vs device + prod-accepted. [08](08-request-signing.md) |
| **Cache `.msfs_`** | ✅ decrypted off-device | AES-256-ECB, key=MD5hex(name). `tools/cache/msfs_decrypt.py`. [07](07-cache-format.md) |
| **Cache `.mss_`/`.msp_`/`.msf3_`** | ✅ cipher solved (XXTEA) · ◑ samples anomalous | XXTEA decrypt, key=raw MD5(name), length-word authenticator; `tools/cache/mss_xxtea.py` round-trips synthetic through the real reader. Captured blobs (not ÷4) carry unparsed outer framing → NULL on this reader. [07](07-cache-format.md) |
| **Hypic `/ri/report` key** | ✅ extracted | RSA-2048 pubkey (AES-wrapped), encrypts outgoing report. [06](06-crypto-risk.md) |
| CapCut runtime leaf names | ◑ dynamic-only | built at runtime; dumped via frida (`tools/ondevice`), not static |

Legend: ✅ done · ◑ partial/open.
