# TikTok metasec request-signing pipeline (spec skeleton)

> Binary: `MusicallyCore` (TikTok main iOS Mach-O **v47.9.0**, hash `a1577261aa50`), statically-linked
> ByteDance **metasec / mssdk** (Rust core, `__rust` calling convention) + TTNet
> (`TTNetworkManagerChromium`). `__text` = 607 MB → exceeds the 64 MiB snapshot budget, so
> **all analysis below is static** (emulation/concrete execution unavailable). Read-only recon.
>
> Scope note vs the other apps in this repo: the fully-reimplemented X-Gorgon in
> `tools/signing/xgorgon.py` is **MLBB** (native UnityFramework). TikTok's Gorgon/Argus are a
> *different, newer* stack (see §6). This file is a **mechanism map + spec skeleton**, not a
> byte-exact reimplementation claim.

## 1. TL;DR — what is proven vs. what is open

| Header | Mechanism (static evidence) | Byte-exact repro? |
|---|---|---|
| **X-SS-STUB** | `MD5(request_body)` → hex, via `+[TTNetworkUtil md5Hex:]` at the request-build site | **Feasible** (MD5 standard); verify hex-case + empty-body/GET behaviour with 1 capture |
| **X-Khronos** | Registered name only; no dedicated static computation found | Trivial **if** it is `str(unix_ts)` (ByteDance norm, as in MLBB) — needs 1 capture |
| **X-Gorgon** | Registered name only; value produced by TTNet/metasec signer via **dynamic vtable dispatch** | Needs dynamic capture (not a static straight-line routine) |
| **X-Ladon** | Registered name only; native, gated by security settings; AES primitive present | Needs dynamic capture + key recovery |
| **X-Argus** | Framework confirmed: **prost-0.11.8 protobuf** + native security module, gated by settings | Needs dynamic capture + protobuf schema + key/IV |
| **X-Tython** | Registered name only (newest header); derivation unknown statically | Needs dynamic capture |

**Core finding:** in this binary, mssdk (Rust) **registers the 35 metasec header names and the
gating logic**, but the signature **values** for Gorgon/Ladon/Argus/Tython are computed outside
any static straight-line routine — they are reached through a **runtime vtable dispatch** into the
metasec signer (consistent with the earlier conclusion that TikTok's signer is a downloaded Navi
bytecode program `oec_dyn_sign`; see `docs/08-request-signing.md` and `docs/navi-vm/`). Only
**X-SS-STUB (MD5 of the body)** is computed by resident native code we can point at.

## 2. Function-address map (static)

```
BRIDGE (ObjC → Rust)
  -[TTNetworkManagerChromium startOnMainThread]   calls  initMSSdk      (xref @ 0x1ce73084)
  +[AWESecurity startMSManager]                   refs   metaSecLicense
  mssdk_config = sub_1D48F75C

HEADER-NAME REGISTRY (Rust, __rust)
  sub_1D6B7208        registers 35 metasec-managed header names via per-name helper sub_1D686674
                      into ctx a1+976
     caller  sub_1D6B6CF0   <- sub_1D6ACACC
  Registered name string literals (each xref'd ONLY by sub_1D6B7208):
     x-khronos        0x282c9a3a  (reg site 0x1d6b7468)
     x-gorgon         0x282c9a44  (reg site 0x1d6b7478)
     x-ladon          0x282c9a4d  (reg site 0x1d6b7488)
     x-tython         0x282c9a55  (reg site 0x1d6b7498)
     x-argus          0x282c9a5e  (reg site 0x1d6b74a8)
     x-ss-req-ticket  0x282c9a2a  (reg site 0x1d6b7448)
     x-ss-stub        0x282b442a  (reg site 0x1d6b7328)   [also xref'd by sub_151FCFD8]
     x-bd-kmsv        0x282c9991  (reg site 0x1d6b72a8)   [also xref'd by sub_1D6884B4]

INTERCEPTOR / GATE (Rust)
  sub_1D6AD354        decides whether to attach metasec headers
                      (refs x-metasec-bypass-ttnet-features / x-metasec-mssdk-used)
                      - references NO signature header-name strings itself (pure gate)
                      - unresolved indirect call at 0x1d6ad8fc

TTNet REQUEST BUILD + SIGN HAND-OFF (static TTNetworkManagerChromium path)
  sub_1D6581F0        builds the outgoing request:
                        - body = finalFormDataWithHttpRequest:  (v685)
                        - X-SS-STUB ref @ 0x1d659694
                        - MD5:  +[TTNetworkUtil md5Hex:](body)  called @ 0x1d6596c0   (-> 0x1D66537C)
                        - SIGN hand-off: VTABLE CALL at offset +104 on service object
                          v262 = *(v714+40)   -> returns (sig0, sig1) -> collector sub_1C74C90C
  sub_1D6884B4        sets x-bd-kmsv:  sub_1D688228 (get value) + set-header sub_1C69B114(value,"x-bd-kmsv")
  sub_1C74C90C        sign/param collector (2-insn trampoline into Rust impl)
  sub_1C69B114        set-header(value, name)  (2-insn trampoline)

TTNet COMMON-PARAMS / INTERCEPTOR entry points (ObjC)
  -[TTNetworkManagerChromium apiHttpInterceptor:]                      (0x1d0f087c / 0x1d0f08a0)
  -[TTNetworkManagerChromium pickCommonParams:commonParamLevel:]
  -[TTNetworkManagerChromium needCommonParams:requestURL:commonParamLevel:]
  -[TTNetworkManagerChromium generateTTHttpRequest:needCommonParams:]
  (senders pass needCommonParams:1 -> triggers common-params + signature injection)

ARGUS GATING (Swift settings registrar)
  sub_A23C548         registers setting keys -> Bool defaults:
                        enable_security_argus_header          (0x276fdbd0; xref'd by sub_33ED628 + 4)
                        pipo_native_security_argus_settings   (0x27a48480)
```

## 3. Crypto primitives (this binary)

| Primitive | Status | Evidence |
|---|---|---|
| **MD5** | **CONFIRMED** | `+[TTNetworkUtil md5Hex:]` @ `0x1D66537C`: canonical 16-byte-digest → hex loop (`for i != 16`) appending to an `NSMutableString`. Used for X-SS-STUB. (Earlier work also found MD5 as a key-hash in the CapCut mssdk sibling — `docs/06-crypto-risk.md`.) |
| **AES (Rijndael)** | **CONFIRMED present** | Forward S-box (`63 7C 77 7B F2 6B 6F C5 …`) at `0x26855494`, `0x26942F20`, `0x26D46AA0`; referenced by `sub_10E2E9EC`, `sub_121C69D8`/`sub_121C6C24`, `sub_14DF47C4`/`sub_14DF48C0`. General-purpose — **not** statically tied to the Argus/Ladon path. |
| **SM3** | **OPEN** | IV `0x7380166F 0x4914B2B9 …` not found as a plaintext table in the reachable `__const` window (both endiannesses). No genuine `sm3` code labels (string hits are base64 substrings). |
| **SM4** | **OPEN** | S-box `D6 90 E9 FE CC E1 3D B7 …` not found as a plaintext table; `sm4` string hits are base64 substrings. |
| **CRC32 / RC4 / TEA** | **OPEN** | Not located in the request-signing path. (The *cache* cipher — `docs/06`, `docs/07` — was earlier labelled XXTEA; that is now **disproven** (files not ÷4; no delta in the binary) — it is a name-keyed stream cipher, still being reversed. Not request signing either way.) |

**Tooling caveat (important):** `search_signature` hard-caps at 128 MiB scanned, far short of the
607 MB `__text`, so it cannot reach the crypto `__const` tables at all — every signature-scan null
is a tooling limit, not evidence of absence. `find_bytes` (used above) *does* reach the high
`__const` (~`0x2685xxxx`+), which is how the AES S-box was found and SM3/SM4 confirmed-absent **in
the scanned window**. SM3/SM4 may still be computed on the fly, byte-obfuscated, or carried in the
downloaded signer program. ByteDance's Argus is known to use SM3+SM4(/AES) — treat SM3/SM4 as
*expected but unproven here*.

## 4. Request-build + signing flow (what the code actually does)

1. A sender calls TTNet with `needCommonParams:1` (many call sites;
   `-[AWENetworkService …]`, `-[TTNetworkManagerChromium build…]`, etc.).
2. `sub_1D6581F0` assembles the request: it takes `finalFormDataWithHttpRequest:` as the body and
   computes `md5Hex(body)` (→ the X-SS-STUB value, referenced at `0x1d659694`).
3. It then performs a **virtual call at vtable offset +104** on a metasec service object
   (`v262 = *(v714+40)`), passing the body/url/stub; the returned pair feeds collector
   `sub_1C74C90C`. This indirect dispatch is the boundary past which the signature math is **not
   statically resolvable** in this image — the concrete signer target is bound at runtime.
4. Header names were pre-registered by `sub_1D6B7208`; the gate `sub_1D6AD354` decides whether the
   metasec header set is attached (markers `x-metasec-mssdk-used` / `x-metasec-bypass-ttnet-features`).
5. `x-bd-kmsv` (KMS key version) is set separately by `sub_1D6884B4` via `sub_1C69B114(value,name)`.

## 5. Per-header detail

- **X-SS-STUB — CONFIRMED mechanism.** `MD5(body)` as a hex string via `+[TTNetworkUtil md5Hex:]`,
  computed at the request-build site right beside the `X-SS-STUB` reference. OPEN: hex case
  (upper vs lower — MLBB uses UPPER; ByteDance `md5Hex` is conventionally lower — the `%02x/%02X`
  format byte is inside the per-byte formatter, unresolved), and GET / empty-body handling
  (expected 16 zero-bytes / omitted). Repro feasible statically modulo these two details.

- **X-Khronos — OPEN.** Only the registered name exists; no dedicated static derivation was found.
  ByteDance convention (and the MLBB build) = decimal Unix timestamp in seconds; almost certainly
  `str(unix_ts)` here too. Confirm with one capture.

- **X-Gorgon — OPEN (produced by the dynamic signer).** The name is registered but the value is
  produced through the vtable dispatch of §4 — there is no resident straight-line Gorgon routine in
  this binary. Modern TikTok Gorgon is the Argus-era variant (typically `0404…`-prefixed), produced
  by the mssdk security stack, **not** the MLBB native broken-RC4 core (see §6).

- **X-Ladon — OPEN.** Name registered only; native, gated by the `…security…` settings. ByteDance
  Ladon is AES over `khronos ‖ seq ‖ license-derived key` then base64 — plausible given AES is
  present (§3) — but no specific function is statically pinned. Needs dynamic capture + key recovery.

- **X-Argus — OPEN, framework CONFIRMED.** prost-0.11.8 (protobuf) is linked → the Argus payload is
  a **protobuf-encoded signed struct**, then encrypted and base64'd (ByteDance: protobuf → SM3/SM4
  or AES → base64). It is gated by `enable_security_argus_header` / `pipo_native_security_argus_settings`
  (registered by `sub_A23C548`). Not recovered statically: the prost message schema/fields, the
  final cipher choice (AES present; SM3/SM4 unconfirmed), and the key/IV source. Needs dynamic
  capture + schema recovery.

- **X-Tython — OPEN.** Newest header; only the registered name (`x-tython` @ `0x282c9a55`) is
  present. No static derivation found.

## 6. Comparison vs the reversed MLBB X-Gorgon

| | MLBB (reversed, `tools/signing/xgorgon.py`) | TikTok (this binary) |
|---|---|---|
| Signer location | **Native, statically linked** (UnityFramework `__BD_TEXT`) | **Dynamic dispatch** (vtable +104) → metasec/Navi program |
| X-Gorgon core | broken-RC4 + CRC32 self-hash key, 26-byte→hex output | Argus-era; produced by mssdk stack; **not** the RC4 core |
| X-SS-STUB | `MD5(body).hexdigest().upper()` | `MD5(body)` via `md5Hex` — **same family** (case OPEN) |
| X-Khronos | `str(unix_ts)` | likely same (OPEN) |
| Reproducible offline? | **Yes** (validated byte-for-byte; server accepted self-minted sig) | **No** statically — needs dynamic capture |

**Verdict:** X-SS-STUB is the **same family** (MD5-of-body) across both apps. TikTok's **X-Gorgon is
newer/different** — an Argus-era, dynamically-dispatched, protobuf/AES-backed signer, **not** the
MLBB native broken-RC4 routine. The MLBB algorithm does **not** reproduce TikTok's Gorgon/Argus.

## 7. Open items / next steps

1. Recover the metasec service object type to resolve the §4 vtable+104 target (the actual signer entry).
2. Recover the X-Argus prost message schema (search `__swift5`/`__const` for prost descriptors).
3. Pin the Argus/Ladon cipher: confirm/deny SM3/SM4 by scanning the full `__const` with `find_bytes`
   across the whole high-address range (signature-scan cannot reach it); check whether SM3/SM4 is
   carried in the downloaded `oec_dyn_sign` Navi program instead of the static image.
4. Dynamic capture (frida) of a signed request to (a) verify X-SS-STUB hex-case, (b) confirm
   X-Khronos = unix seconds, (c) obtain live Gorgon/Ladon/Argus/Tython for schema/key recovery.
