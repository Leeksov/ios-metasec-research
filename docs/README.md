# Documentation index

## Source binaries & versions (address provenance)

Addresses are **build-specific**. Every doc that cites `sub_…` / `0x…` names its **source binary**;
resolve it here. The **IDA DB hash is the authoritative build id**; the version column is the current
device install.

| IDA binary | App | Version | IDA DB hash | Image base | Address fingerprint | Used in |
|---|---|---|---|---|---|---|
| `MusicallyCore` (IDA, static) | **TikTok** | **47.9.0** ¹ | `a1577261aa50` | `0x100000000` | `sub_1C/1D/1E…`; data `0x26–0x2B…` | docs 09–16 static refs |
| on-device runtime (live tap + Navi modules) | **TikTok** | **48.0.0** ¹ (`version_code=480032`) | — (runtime) | — | dumped modules + `/ms/dyn/task` capture | docs 13 §5, 15, 17–20 |
| `DreaminaOversea` | **Dreamina** | 2.2.1 | `ea54f4589cb3` | `0x104000000` | `sub_104/105/109/10A/10D/10E…` | docs 01, 03–07; navi-vm engine |
| Hypic main | **Hypic / Pippit** | 10.3.0 | `547da731befa` | — | `sub_105C…/106…` | docs 02; 06 (`/ri/report` RSA key) |
| CapCut main | **CapCut** | 20.4.0 | `25379402046a` | — | — | docs 02; runtime strings in 05/13 |
| `UnityFramework` | **MLBB** | reversed 2.1.61 & 2.2.16 · device 2.2.23.1235.1 | (native) | `__BD_TEXT 0x2124000` | `sub_2DA…`; `0x212…`; CRC `0x0d4326d9` | docs 08; navi-vm `navi_pbc`/`igf` |

¹ **Two TikTok versions are in play.** The **IDA-analyzed `MusicallyCore` binary is v47.9.0** (older —
the source of every static `sub_…`/`0x…` address in docs 09–16). The **running device app is v48.0.0**
(`version_code=480032` — the source of the live `/ms/dyn/task` capture in docs 13 §5 and the on-device
Navi modules decoded in docs 15/17–20). metasec SDK `sdk_ver=v05.03.03-alpha.1-ov-iOS` (`sdk_ver_code=84083489`).

---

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

### TikTok (`MusicallyCore`) — static + on-device
10. [09 — Signing pipeline](09-tiktok-signing.md) — header set, crypto, dynamic-dispatch signer
11. [10 — Strings](10-tiktok-strings.md) — no integration-layer obfuscation; runtime-built core names
12. [11 — Detection](11-tiktok-detection.md) — 3rd-party JB (PPRiskMagnes) + receipt; metasec checks encrypted
13. [12 — Fingerprint](12-tiktok-fingerprint.md) — TSPK collection pipeline, identifiers, BDTuring
14. [13 — Control-plane & module delivery](13-tiktok-control-plane.md) — **§5 = live-confirmed hosts/endpoints**
15. [14 — Signer ctx binding](14-tiktok-sign-ctx.md) — native→ctx slot map (partly open)
16. [15 — Navi modules](15-tiktok-navi-modules.md) — on-disk `.m` envelope + decode of the 3 modules
17. [16 — oecsec cache](16-tiktok-oecsec-cache.md) — `.css_/.ooo_` + `.msf3_`
18. [17 — oec_dyn_sign logic](17-oec-dyn-sign-logic.md) — full signer logic + **byte-exact C++** reimpl
19. [18 — dy_548 /ri/report](18-tiktok-dy548-riskreport.md) — digest helper (report assembled natively)
20. [19 — dy_229 whitebox](19-tiktok-dy229-whitebox.md) — ARX-160 hash + **byte-exact C++** reimpl
21. [20 — Navi interpreter](20-navi-vm-interpreter.md) — `navi_vm.py` build + validation
22. [21 — Open items](21-open-items.md) — **what is NOT yet done / not yet known**
