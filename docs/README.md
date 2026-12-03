# Documentation index

Read in order:

0. [00 — Status](00-status.md) — cracked vs open, at a glance

1. [01 — Architecture](01-architecture.md) — system overview + diagrams
2. [02 — String deobfuscation](02-string-deobfuscation.md) — the `0xDEADBEEF` inline-XOR scheme
3. [03 — Jailbreak & anti-debug](03-jailbreak-antidebug.md) — detection checks → risk report
4. [04 — Device fingerprint & sensors](04-sensor-fingerprint.md) — fingerprint + behavioral captcha
5. [05 — Control-plane & request signing](05-control-plane-signing.md) — seeds/tasks/settings pull, X-Gorgon delegation
6. [06 — Crypto & risk engine](06-crypto-risk.md) — MD5 keygen, AES, risk orchestration
7. [07 — Cache format](07-cache-format.md) — `.msfs_/.msp_/.mss_/.msf3_` on-disk blobs
8. [Navi VM](navi-vm/README.md) — the bytecode VM that runs server-pushed programs (full spec + diagrams)
9. [08 — Request signing](08-request-signing.md) — X-Gorgon/X-Khronos/X-SS-STUB, runnable signer
