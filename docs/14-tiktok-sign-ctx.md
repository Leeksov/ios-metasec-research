# TikTok request-sign CTX builder — the native→Navi input boundary

> Binary: `MusicallyCore` (TikTok iOS **v47.9.0**, hash `a1577261aa50`), statically-linked ByteDance
> metasec/mssdk (Rust core, `__rust`) + TTNet. `__text` = 607 MB → **static only, read-only,
> no emulation**. This file pins the exact native boundary that feeds the downloaded Navi signer
> `oec_dyn_sign` (see `docs/17-oec-dyn-sign-logic.md`, `docs/20-navi-vm-interpreter.md`),
> enumerates the inputs the native side supplies, and binds them to the VM-side SHA-256 ctx layout
> using the now-recovered signer internals + TLV type tags as a cross-check.
>
> No PII: every entry below names a *field*, never a value. No raw bytecode / proprietary bytes.
>
> **Update history.** §§0–5 are the original native-boundary recovery. §§6–9 are the
> **binding pass** (this revision): deeper trace of `sub_1D6581F0`, the accumulator-object
> constructor, the full native input set, and the slot→source binding table reconciled against the
> TLV tags recovered by `navi_vm.py` (docs/20).

## 0. TL;DR verdict

- The request-signing hand-off in `sub_1D6581F0` is **not** a single "sign()" call. It is an
  **incremental accumulator feed** into a C++ metasec/TTNet net-request object through several
  **virtual-call setter slots**, after which a later finalize path (Rust metasec) assembles the
  Navi SHA-256 ctx and invokes `entry(ctx)`.
- **CONFIRMED** the accumulator object is the net-request object held at base offset **+0x28 (=40)**,
  **constructed from the parsed request URL** (`sub_1D65A574 → sub_1D65A628 → sub_1D65A690`, seeded
  with the `sub_1D0FF3E0`-parsed scheme/host/path/query struct). Its vtable setter slots used here:
  - **+0x68 (104)** `feed(this, std::string& name, std::string& value)` — every HTTP header
    (name→value, skip `x-bd-content-encoding`) **and** `"X-SS-STUB"`→`md5Hex(body)` (byte-for-byte
    proven, §2);
  - **+0x10 (16)** `(this, std::string& name, std::string& value=HTTPBody)` — the request **body**
    (raw bytes) setter;
  - **+0x50 (80)** `(this, std::string& value)` — the **Referer** header (keys `"Referer"`/`"referer"`);
  - **+0x88 (136)** `(this, bool)` — followRedirect flag; **+0xB0 (176)** no-arg; plus the config
    slots (`+0x188` protectTimeout, `+0x210` delayTimeMills). Returns discarded (pure accumulation).
- **CONFIRMED (this pass):** `sub_1D6581F0` contains **no stores into a ctx struct** (no ptr/len
  writes at `+0x00..+0x78`, no `i64 @+0x80`, no `u32 @+0x88`) and **no call to the Navi `entry`**.
  It only *parses the URL*, builds std::strings for **body / host / path+query / content-type /
  md5Hex(body) / Referer / method / timestamp**, and *feeds the accumulator*. Therefore the ctx
  ptr/len+scalar table is assembled **inside the metasec Rust service**, downstream.
- **The ctx-assembly + `entry(ctx)` invocation are NOT statically resolvable in this image.** They
  live behind the runtime-bound accumulator vtable and inside the (LCG-obfuscated) Navi host that
  copies the accumulated fields into VM linear memory. Engine strings (`oec_dyn_sign`, `byteVMMain`,
  `NaviError`) = **0 hits**. This confirms the prior conclusion and refines *where* the gap is: the
  **map→ctx-slot write into VM memory**, not the transform.
- **Net result WITHOUT a device:** the native **input set + per-input transforms are closed**
  (§§3,7); the **slot→source binding** is pinned to CONFIRMED/INFERRED/OPEN (§8) using the module
  read-order (docs/15/17) + TLV tags (docs/20); the **only residual gap** is the request-independent
  fed-field→slot assignment + which device/app params the Rust layer injects — one `entry` ctx dump
  closes it permanently (§9).

## 1. Corrections to docs/09 (unchanged, verified)

| docs/09 claim | Reality |
|---|---|
| `sub_1C74C90C` = "sign/param collector" | `ADD X0,SP,#0x1A0 ; B std::string::~string()` (dtor). The ~50-arg "collector(...)" is a Hex-Rays artifact (flattened stack-local string dtor). Carries no inputs. |
| "vtable +104 … returns (sig0,sig1)" | +104 returns X0:X1 **discarded**; it is an **input accumulator**, not the signature producer. |
| `sub_1C69B114` = set-header | 2-insn trampoline `ADD X0,SP,#8 ; B sub_151F9A84`; sets `x-bd-kmsv`/`x-bd-client-key` via `sub_1D6884B4` (config path), not the ctx. |
| `invalid_dynamic_signature` markers pin the signer | Those strings are xref'd only by `+[TTKCreationMotivationDynamicContent…]` — a different feature. Signer is pinned only at the accumulator boundary below. |

## 2. The native boundary — addresses (CONFIRMED)

```
sub_1D6581F0            0x1D6581F0   TTNet net-thread request build + sign-input feed (2151 insns)
  base v5             = sub_1C675430( sub_1C67606C() )           ; TTNet net-thread request wrapper
  accumulator object  = *(base + 0x28)                            ; C++ object w/ vtable, held at +40
                        CONSTRUCTED by sub_1D65A574(&obj, urlStruct)  (line ~1000)
                          -> sub_1D65A628 -> sub_1D65A690(..., urlStruct)   (0x1D65A690)
                          urlStruct = sub_1D0FF3E0(request.urlString)   ; scheme/host/path/query split
                          i.e. the URL is bound into the object at construction, then stored at *(base+40)

  accumulator setter slots used (all dispatch *(*obj + N)):
    +0x10 (16)  (obj, &name, &value=HTTPBody)                 ; request BODY setter          (line 1788)
    +0x50 (80)  (obj, &value=Referer)                          ; Referer header               (line 1245)
    +0x68 (104) feed(obj, &name, &value)                       ; headers + "X-SS-STUB"        (1083/1431)
    +0x88 (136) (obj, followRedirect^1)                        ; follow-redirect flag         (line 1209)
    +0xB0 (176) (obj)                                          ; no-arg setter                (line 1208)

  Body-stub feed site (ground-truth disasm, CONFIRMED byte-for-byte):
    0x1d659694  ADRL X1, "X-SS-STUB"
    0x1d6596a0  BL   sub_182AC39C               ; name  = std::string("X-SS-STUB")
    0x1d6596c0  BL   +[TTNetworkUtil md5Hex:]   ; md5Hex(body)              (0x1D66537C)
    0x1d659700  BL   sub_1CE8329C               ; value = std::string(md5Hex(body))
    0x1d659704  LDR  X8, [X22]                  ; X22 = accumulator obj ; X8 = vtable
    0x1d659708  LDR  X8, [X8, #0x68]            ; slot +104
    0x1d659718  BLR  X8                          ; feed("X-SS-STUB", md5Hex(body))

  Per-header feed (loop, line ~1083): countByEnumeratingWithState over request HTTP header dict;
  for each key (skipping "x-bd-content-encoding") feeds (header name, header value) via slot +0x68.

helpers (NSString/bytes -> std::string::__init converters, CONFIRMED):
  sub_182AC39C / sub_1CE8329C / sub_1C7594EC   -> std::string::__init(dst, UTF8bytes, len)
  +[TTNetworkUtil md5Hex:]  0x1D66537C         -> MD5 16-byte digest -> 32-char hex (case %02x/%02X = OPEN)
  Referer keys: CFString stru_2F5B8BD0 = "Referer", stru_2F46B030 = "referer"
```

**Key structural fact (this pass):** the vtable offsets `+0x10 / +0x50 / +0x68` above are
**accumulator-object setter slots** and are a **separate namespace** from the Navi **ctx struct**
offsets `+0x00 / +0x10 / +0x50 / +0x68` in §4. They must not be conflated — the hex coincidence is
why earlier notes were ambiguous. The setters push into the object's internal map; the ctx table is
built later from that map.

## 3. What the native side supplies (CONFIRMED enumerated inputs)

All fields `sub_1D6581F0` collects and pushes into the accumulator object (via the §2 setters or
bound at construction). Each `value` is the UTF-8 of the field unless noted.

| input (name / role) | value source | transform | via | status |
|---|---|---|---|---|
| request **URL** (scheme/host/path/query) | `request.urlString` → `sub_1D0FF3E0` split | parsed struct | object ctor (`sub_1D65A690`) | CONFIRMED |
| **host** | `url host` → `UTF8String` → `std::string` v750 | none | built (consumer = ctor/finalize) | CONFIRMED built |
| **path+query** | `sub_1D65A574` from parsed URL struct | path/query extract | object ctor | CONFIRMED |
| HTTP **method** | `request.HTTPMethod` (POST/PUT/DELETE/HEAD/PATCH/OPTIONS branch) | uppercase | branch flags | CONFIRMED |
| **content-type** | `[form getContentType]` | none | built | CONFIRMED |
| request **body** | `request.HTTPBody` → `std::string` v742 (raw bytes) | none (raw) | setter +0x10 | CONFIRMED |
| **X-SS-STUB** | body = `[form finalFormDataWithHttpRequest:]` | **`md5Hex(body)`** (MD5→32-hex) | feed +0x68 | CONFIRMED |
| **Referer** | `[request valueForKey:"Referer"/"referer"]` | none | setter +0x50 | CONFIRMED |
| *(each HTTP header)* | header dict, key-by-key (`valueForKey:`) | none; skip `x-bd-content-encoding` | feed +0x68 | CONFIRMED |
| **timestamp** | `[NSDate … timeIntervalSince1970]` (fetched line 1495) | → integer seconds | (consumed by finalize) | CONFIRMED fetched |
| followRedirect | `[request followRedirect]` | bool | setter +0x88 | CONFIRMED |

**NOT present in `sub_1D6581F0`** (re-verified this pass — no selectors/strings for them):
`device_id`, `install_id`, `sec-device-id`, `aid`, `app version`, `cdid`, `openudid`. These common
params are **injected by the metasec Rust service** from the mssdk config (the same layer that sets
`x-bd-kmsv`/`x-bd-client-key` in `sub_1D6884B4`), and enter the ctx **Rust-side**, not through this
ObjC collector. (INFERRED, strongly supported: ByteDance Gorgon/Argus always fold did/iid/aid, and
they are demonstrably absent here.)

## 4. Navi ctx layout (CONFIRMED read-set, from the bytecode)

From `oec_dyn_sign.entry(r0=ctx*)` load sites (docs/15 §3, docs/17 §2; `addr = L0`):

| ctx off | kind | module read | role class (docs/20 TLV cross-check) |
|---|---|---|---|
| `+0x00` | ptr+len(`+0x08` u32) | op187→op150 / op142 | buffer #0 (URL path) — raw, no TLV prefix |
| `+0x10` | ptr+len(`+0x18`) | op150 / op142 | buffer #1 (X-SS-STUB = md5Hex(body)) — raw |
| `+0x20` | ptr+len(`+0x28`) | op150 / op142 | buffer #2 (content-type) — raw |
| `+0x30` | ptr+len(`+0x38`) | op150 / op142 | buffer #3 |
| `+0x50` | ptr+len(`+0x58`) | op150 / op142 | buffer #4 |
| `+0x60` | ptr (len = u16@`+0x68`) | op150 | buffer #5 |
| `+0x68` | u16 | op172 | scalar (also buf5 length) |
| `+0x6a` | i32 | op204 | scalar — late read, becomes blob header byte[3] |
| `+0x70` | ptr+len(`+0x78`) | op150 / op142 | buffer #6 — **TLV-tagged `01 07 f0`, len 20 in test** |
| `+0x80` | i64 | op150 | **unix timestamp (seconds)** — gates TLV field selection |
| `+0x88` | u32 | op142 | **aid / app-id (or flags)** |

`+0x40`/`+0x48` never read. **TLV framing (docs/20 §3.1, CONFIRMED by `navi_vm.py`):** buffers
0/1/2 enter raw; a 20-byte field carries type tag **`01 07 f0`** + BE length; the embedded salt
carries **`01 08 10`** and enters as the 16 ASCII chars `"e47a8ab7f193641a"`. Field inclusion is
**request-path dependent, gated by ctx `+0x80`.** The tags are **module-assigned per field class**;
the per-field *lengths* in docs/20 are from a synthetic test ctx, so a length (e.g. 32 for buf1) is
not proof of the real field's size — only the **tag class** is a reliable cross-check.

## 5. End-to-end assembly (prose)

1. TTNet net-thread calls `sub_1D6581F0`; it parses `request.urlString` (`sub_1D0FF3E0`) and
   **constructs the accumulator object from the URL** (`sub_1D65A574…sub_1D65A690`), stored at `*(base+40)`.
2. It builds std::strings for body / host / content-type / method and computes `md5Hex(body)`.
3. It **feeds** the object: body (setter +0x10), Referer (+0x50), every HTTP header + `X-SS-STUB`→
   `md5Hex(body)` (feed +0x68), plus flags. Returns discarded (accumulation only). Timestamp fetched.
4. The metasec **Rust service** holds the accumulated map, **adds device/app common-params from the
   mssdk config** (did/iid/sec-did/aid/app-version — absent from the ObjC collector), assembles the
   **Navi ctx** (ptr/len+scalar table of §4) **in VM linear memory**, and invokes `entry(ctx)`.
5. `entry` TLV-serialises the selected ctx fields + salt → SHA-256 → (second SHA + RC4 + whitening,
   docs/20) → blob; the Rust service formats X-Gorgon / X-Argus and attaches them.

## 6. Where the ctx is (and is not) built — static reachability (this pass)

- **Confirmed NOT in `sub_1D6581F0`:** full decompile (2481 lines) shows only URL-parse + string
  builds + accumulator setters + timestamp fetch. No ptr/len struct stores at the ctx offsets, no
  `STR Xt,[*,#0x80]` / `STR Wt,[*,#0x88]` pair, no VM `entry` call. (Matches docs/15/17/20: the
  module takes `ctx` as its interface; the host fills it.)
- **The fill site is Rust-side + inside the Navi host.** The accumulator object's finalize method is
  reached through a runtime-bound vtable; the ctx bytes are written into the VM's flat linear memory
  by the (string-obfuscated) interpreter host. Neither the concrete finalize fn-ptr nor the VM
  memory-write is reachable from a static operand in this image. This is the hard static ceiling.
- Consequence: the fed-field → ctx-slot **assignment** cannot be read off an instruction. It is
  bound below by **(module read-order) × (TLV tag class) × (native input semantics)** as INFERRED,
  and left OPEN where only the Rust injection would decide it.

## 7. Native input set ↔ Navi ctx — reconciliation

Buffers the module consumes: 7 strings (`0x00,0x10,0x20,0x30,0x50,0x60,0x70`) + u16`0x68` +
i32`0x6a` + i64`0x80` + u32`0x88`. The native input pool that can fill the *string* buffers is
exactly §3 (URL path, md5Hex(body), content-type, method, host, body, Referer, headers) **plus**
the Rust-injected device/app params (did/iid/sec-did/aid/app-version). SHA-256 msg lengths observed
in `navi_vm` (8/53/113/130) are consistent with a *subset* of these being folded per request path
(the `+0x80` gate), not all 7 every time.

## 8. Slot → source binding table

CONFIRMED = native store proves it · INFERRED = module read-order + TLV tag + native semantics agree
· OPEN = decided by the Rust injection / finalize behind the vtable.

| ctx slot | bound source | basis | status |
|---|---|---|---|
| `+0x00` buf0 | **URL path (+query)** | native URL parse+ctor (§2); docs/20 buf0 label; first in read-order | **INFERRED (strong)** |
| `+0x10` buf1 | **`md5Hex(body)`** (MD5 → 32 hex) | native X-SS-STUB feed = md5Hex(body) **CONFIRMED**; docs/20 buf1 label | **INFERRED (strong)** |
| `+0x20` buf2 | **content-type** | native getContentType feed; docs/20 buf2 label | INFERRED |
| `+0x30` buf3 | HTTP **method** *or* a composed header/param blob | native method captured; read-order; no tag seen | INFERRED (weak) |
| `+0x50` buf4 | device/common-param (did / iid) | Rust-injected (absent from ObjC); read-order | **OPEN** (Rust-injected) |
| `+0x60` buf5 | device/common-param (len = u16`+0x68`) | Rust-injected | **OPEN** |
| `+0x68` u16 | param-count / version (also buf5 len) | module-internal scalar | OPEN |
| `+0x6a` i32 | type/flags (→ blob header byte[3]) | module-internal scalar | OPEN |
| `+0x70` buf6 | sec-device-id **or** a 20-byte content digest | Rust-injected; **TLV tag `01 07 f0`, 20-byte field** ⇒ digest-class | **OPEN** (candidate dy_229, §8.1) |
| `+0x80` i64 | **unix timestamp == X-Khronos** | module reads i64 + gates on it; native ts fetched | **INFERRED (strong)** |
| `+0x88` u32 | **aid / app-id** | module reads u32; only app scalar left; Rust config | **INFERRED (strong)** |

### 8.1 Direct answers to the three target questions

- **dy_229 → `+0x10`? → DENY (as stated in docs/19).** The native side proves `+0x10`/buf1 is
  **`md5Hex(body)`** (MD5, 32-hex) — fed byte-for-byte as `X-SS-STUB` (§2), and there is **no call
  to `dy_229` anywhere on the `sub_1D6581F0` sign path** (`dy_229` is a separate mssdk `.dy` task).
  If dy_229's ARX-160 digest enters the ctx at all, the **better candidate is `+0x70`/buf6**, which
  the TLV cross-check shows as a **20-byte, tag-`01 07 f0` digest-class field** — matching ARX-160's
  20-byte output, not the 32-hex `+0x10`. So: dy_229→`+0x10` = **denied**; dy_229→`+0x70` =
  **OPEN (plausible, tag-consistent)**.
- **`+0x80` == unix timestamp (X-Khronos)? → INFERRED (strong), not CONFIRMED.** The module reads an
  i64 at `+0x80` and uses it to gate field selection; the native side fetches `timeIntervalSince1970`
  for the request; X-Khronos is unix-seconds. The actual `double→i64 seconds` store is the Rust
  finalize (not statically visible), so it stays INFERRED.
- **`+0x88` == aid? → INFERRED (strong), not CONFIRMED.** A u32 app-scalar read by the module; aid is
  the canonical ByteDance u32 app-id and is Rust-config-injected (absent from the ObjC collector).
  No native store to `+0x88` is visible, so INFERRED.

## 9. What remains statically blocked (needs exactly one capture)

Still unrecoverable from static analysis of `MusicallyCore`:

1. **The fed-field → ctx-slot assignment** for buf3/buf4/buf5/buf6 and the exact per-slot transform
   — the Rust finalize map→ctx write **into VM linear memory**, behind the accumulator vtable + the
   obfuscated Navi host.
2. **Which device/app params the Rust mssdk injects** (did / iid / sec-device-id / aid / app-version /
   cdid) and into which of buf4/buf5/buf6 and `+0x88`.
3. **Whether `dy_229` (ARX-160) feeds the ctx** (candidate `+0x70`) — no native call on this path;
   tag-consistent but unproven.
4. `u16 +0x68` / `i32 +0x6a` exact semantics (module-internal scalars).
5. X-SS-STUB hex-case (`%02x` vs `%02X`) and GET/empty-body handling.

Everything else is closed: the native input set + transforms (§3), the accumulator mechanism and the
URL-at-construction binding (§2), the ctx read-set/order/TLV classes (§4), and the three target
verdicts (§8.1).

**The one capture that closes 1–4:** hook the accumulator feeds (`*(obj+0x10/0x50/0x68)`) to log
every `(name,value)` **and** dump `r0` (the ctx struct in VM memory) at `entry` for one signed
request. That request-independent snapshot fixes the slot→source binding permanently; thereafter
`navi_vm.py` / `oec_dyn_sign.cpp` reproduce the signature fully offline. Validate by re-signing the
captured request and byte-comparing (note: reproducing a *captured* signature also needs that
request's `srand` seed; *minting* a fresh valid one does not — the nonce is self-described in the blob).
