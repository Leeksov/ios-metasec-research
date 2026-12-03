# Session log — Navi analysis, MLBB 2.1.88 (arm64 iOS)

What was done, in order, with what was proven, what was inferred, and what turned out
wrong. `analysis.md` is the findings report; this is the account of the work.

**Method:** static only — IDA Hex-Rays plus offline decoding of 38 captured `.ccf` files
and the raw Mach-O.

**Constraint that shaped the whole session:** every pattern/name-based IDA query
(`find_bytes`, `search_text`, `insn_query`, `func_query`, `list_funcs`) was blocked by the
sandbox for the entire session. Only address-directed `decompile` / `xrefs_to` /
`get_bytes` / `entity_query` worked. Bulk work was therefore done against the raw Mach-O
with a purpose-built arm64 scanner (`navi_abi.py`), not through the disassembler.

---

## 1. Starting point

Given three `navi_pbc_*.ccf` files and an IDA database, with a proposed outer layout and
a candidate loader (`sub_2FEDD38`) that "didn't validate". Asked to verify the structure,
identify the native consumer, and trace the success path.

The file count grew during the session to 38 (36 plugin packages, 2 configs).

---

## 2. Container format — resolved

The native reader is **offset-driven and never validates identity**. It does not read the
`0xDEAD0CCF` magic or the version.

```
0x08 u32  entry-table offset (=24, must be non-zero and 4-aligned)   sub_3140FF0
0x0C u32  entry count, stride 24                                     sub_3140FF0
entry+0x04 u16  kind   (6 = plugin package, 10 = Navi config)        sub_313A3EC
entry+0x08 u32  data offset                                          sub_313D8F4
entry+0x0C u32  data length, bounds-checked off+len <= size          sub_313D8F4
```

`sub_31402BC` is the only check on the file itself: `size >= 24`. A length check, not a
magic check.

**Correction to the original brief:** bytes `0x18`–`0x2F` are not header — they are a
24-byte *entry-table record*. The declared length at `0x24` is authoritative, not
`filesize - 0x30`.

## 3. The transform — obfuscation, not encryption

From `sub_2FEDD38`:

```
seed = src[len-1]
header (h bytes, h>0): hdr[i] = src[i] ^ src[i+h] ^ KEY[i&3]     KEY = AB BC CD DE
body: out[0] = seed ^ src[h]; out[1] = out[0] ^ src[h+1];
      out[i] = src[h+i-1] ^ src[h+i]   for i >= 2
```

`KEY = AB BC CD DE` was recovered by solving the header equation against `igf_406.ccf`;
the value is self-consistent across both halves of the 8-byte header. Kind 10 uses `h=8`,
kind 6 uses `h=0`.

No key schedule, no secret beyond a 4-byte constant. The 7.99 bits/byte entropy is the
deflate stream inside.

## 4. Download path — traced, and it writes nothing to disk

```
BDGPHttpService -> sub_2F38458 -> sub_2F38A78 (NSData -> buffer, verbatim)
  -> sub_3128930 -> sub_3124668  (SHA-1 verify against the manifest hash)
  -> sub_3123694 -> sub_31244D4 (publish) / sub_311C6EC (in-memory map)
  -> sub_312359C -> sub_2FF4A70 -> Navi_GetProgramRegistry
```

Parsing happens **pull-side**, on demand: `sub_313A2D0(name, len, kind)`.

## 5. Contents

- **kind 10** (`igf.ccf`, `igf_406.ccf`): device-integrity config naming
  `/Applications/Blackra1n.app`, `/var/stash/Library/Ringtones`, `GamePlayer.app`,
  `GameMaster.app`, `GameMasterPlus.app`, `/tweak`, plus a JSON directive to collect
  `$BUNDLE/Frameworks/UnityFramework.framework/UnityFramework`.
- **kind 6** (36 files, 35 unique builds): `voice_plugin.plugin`, 7.9 KB – 91 KB.

## 6. Plugin container and WebAssembly

Outer records `00 90 67 37`; inner program stream `00 67 f9 f5` with a **per-file XOR key
stored in the clear** one byte ahead of the data. The record `type` byte is a permuted
WebAssembly section id — confirmed twice: by reading each body against the WASM spec, and
independently by `sub_31AF2A8`'s dispatch switch.

**Navi is a WebAssembly VM.** Nine of ten sections are stock; only Code is custom.

## 7. The Code section — fully recovered

**576/576 function bodies decode with every byte consumed.**

```
u8 key; varint n1; u32 instr_count ^ key; u8[instr_count] ^ key   (opcode table)
u8 key2; varint n2; u32 stream_count ^ key2; u8[...] ^ key2       (index stream)
repeat: varint idx (>= count -> decoy, discarded); varint k;
        ceil(k/2) nibble descriptors; varints (count is opcode-class dependent)
```

Three obfuscations, none cryptographic: opcodes hoisted out of line, decoy indices, and
nibble-packed operand descriptors.

`sub_31AC164`'s frame table gives **arity for all 54 opcodes**. It also shows Navi lowers
WASM's stack machine into a **slot-based three-address IR** at load time — which is why
the Code section could not stay stock while the other nine did.

## 8. The constant pool and the call graph

`op4`'s callee operand indexes the plugin's **`0x55` outer record** — a constant pool
loaded by `sub_31B32C4`. Previously listed as "metadata table — NOT DECODED".

Validation: the record tiles exactly in all 35 builds, and **3,775 / 3,775 call sites**
resolve to a function whose parameter count equals the call's argument count. Before
resolution the same test fitted at chance (25.9 / 15.3 / 13.2 / 6.3% across operand
positions).

**Call graph from `byteVMMain` (navi_pbc_1185): 9 of 22 local functions reachable, 18 of
20 host imports used, 231 call sites, 0 unresolved.** That reduced the problem from 598
function bodies to nine routines.

## 9. The operand model — proven by anchoring on host-call signatures

| fact | evidence |
|---|---|
| `t0..t3` = `i32 i64 f32 f64` (stock WASM order) | arg types match callee params 3,775/3,775; result type matches 3,775/3,775 |
| flag 1 = local index, flag 0 = constant-pool index | callee operand flag 0 in 3,775/3,775; destination flag 1 in 3,775/3,775 |
| flag-1 values are local indices | 199,787/199,787 fall inside `locals + params`, across all 471 non-empty functions |
| operand 0 is the destination local | as above, plus every source local has a prior def (104,209/104,209) |

## 10. The host ABI bridge — 168 entries

`Navi_ImportResolver` resolves `env.*` by bsearch over `g_NaviHostABITable`
(356 × 24 bytes), with a per-instance fallback. The `testFunNN` names exist **nowhere in
plaintext** — each is XOR'd with an LCG keystream (`k = 134775813·k + 1`) and
materialised at init. Verified byte-exact: blob `0x8CBD2`, seed `0x5DD9481F`, len 9 →
`testFun1`.

`InitFunc_64_0` builds 168 records `{ void *callback; std::string name }` (32 bytes);
`sub_2FB4DC0` copies them. Segmenting by *store site* gave exact boundaries; 56 names
decoded directly, and because the registry is densely ordered by name number, 81 more are
**forced** rather than guessed. **137 of 168 named; 91 native handlers, 77 system symbols.**

The system half is an ordered run: dyld image APIs → mach VM → filesystem → objc runtime.

## 11. What `byteVMMain` does

```
testFun53 = _dyld_image_count()
testFun55 = _dyld_get_image_name(i)      x8 call sites
testFun54 = _dyld_get_image_header(i)    x8 call sites
testFun56 = vm_region_64(..., flavor 9 = VM_REGION_BASIC_INFO_64)
```

Anchoring on `env.snprintf` (whose `fmt` must point at a data string) resolved the
remaining opcodes and the control flow:

| opcode | meaning |
|---|---|
| `op132` | add — `__memory_base + pool[11]` lands exactly on `'%s,%s,%x,%x'` |
| `op235` | global.get |
| `op204` | load |
| `op44` | store |
| `op22` / `op37` | br_if / br (pool entries resolve to instruction indices) |

The loop is a **byte-wise string walk**, not a comparison: `p++`, `load(*p)`,
`br_if (*p != 0)`, writing `','` separators (`pool[28] = 44`).

## 12. The report path

```
walk image names -> comma-separated record
  -> snprintf(buf, 512, "%s,%s,%x,%x", varargs)
  -> testFun7(category, check_id, buf, len)   -> native 0x02FA16CC
```

Three sites: `(2001, 2501030)`, `(2002, 2501150)`, `(2003, 2501020)`.

`0x02FA16CC` **enqueues, it does not send**: it validates non-empty input, creates a
40-byte event, writes the two integer arguments at `+24` and `+28`, and deep-copies the
payload. `sub_301626C` timestamps/wraps that event; `sub_3017AE8` pushes it into one or
two bounded, mutex-protected queues and schedules work. `sub_3003484` drains, batches,
and serializes those events; two virtual transport callbacks then take over. A captured
`NSURLSession` stack ties that exact sequence to **`/game/v1/report`**. The captured
`/risk_ctl/report` stack is different, so it is a separate pipeline. No local detection
decision appears in the traced chain.

## 13. The headline finding

**`navi_pbc_1185` collects and queues; it does not decide locally.** There is no
comparison against any blocklist, no path predicate, and nothing that classifies an image
as suspicious. It enumerates every loaded image, formats name + address, and enqueues the
record. Any judgement must be in an untraced queue consumer or server-side code.

The **`igf` config** separately contains named jailbreak artifacts and cheat-app paths,
delivered from the server and changeable without an app update. No traced path yet links
those config entries to `navi_pbc_1185`'s image walk.

On sideloading specifically: the complete 168-entry bridge contains **no code-signing
API** — no `SecTaskCopyValueForEntitlement`, `SecCodeCheckValidity` or `MISValidate`.
`syscall` is exposed so `csops` is reachable indirectly, but there is no evidence of it.
Unevidenced, not excluded.

---

## Corrections made during the session

Recorded because several were mine and they changed conclusions.

| # | what | how it was caught |
|---|---|---|
| 1 | Chained XOR modelled without the seed — `out[0]` and `out[1]` were wrong | the "unidentified 4-byte prefix" wouldn't resolve |
| 2 | That prefix was reported as an open question; it is just `0A <varint>` = protobuf field 1 | 35/35 once the seed bug was fixed |
| 3 | `sub_2FEDD38` written off as a red herring; it is the real kind-10 loader | `g_NaviConfig+8` = 8 pins its header length |
| 4 | Operand values misattributed by one whenever operand 0 was the inline empty result | produced impossible local indices (max 707) |
| 5 | "Operands are not local indices, r = 0.10" — wrong, an artefact of #4 | after the fix: 199,787/199,787 |
| 6 | **Constants read as literals; they are constant-pool indices** | snprintf's format pointer didn't land on a string |
| 7 | `op204` called an i64 comparison on shape; it is a **load** | a load and a compare have identical signatures here |
| 8 | `0x2FBDDE4` called "the registrar" | user correction, then verified: `__noreturn`, no args, libc++ throw shape |
| 9 | ADRP/ADD scanner "fix" over-corrected and dropped legitimate references | user correction; proper fix is `if rdd == rn: pop(rn) else: pop(rdd)` |
| 10 | Claimed the records 105/110 GOT duplicate was a transcription error | deriving the table from the binary reproduced it — genuine aliasing |
| 11 | "The standard way to detect an injected dylib" overstated a decision never shown | only enumeration was proven |
| 12 | A branch test on `op22` was **non-discriminating** (~97% for every opcode) and discarded | instruction counts are large, constants small |

## Still open

- `testFun98` (2 sites in `byteVMMain`) — name not recovered; 31 of 168 entries unnamed.
- The three native handlers 1185 uses (`0x02F9FC04`, `0x02F9FEDC`, `0x02FA0348`) that
  remain unanalysed.
- Any downstream processing after the established `/game/v1/report` submission. The queue
  worker (`sub_3003484`) and serializer/batcher (`sub_3010ABC` → `sub_306CF00` →
  `sub_300D8D0`) are traced. `sub_2EAF8DC` is shared with
  `-[CgpaCheckSdkClient createMsgInfo:withMsgData:]`, but it has ~40 callers and is
  generic, so that link is **inferred, not traced**.
- Whether any *other* Navi module carries a local predicate; only 1185 was traced.
- The meaning of the `2001/2002/2003` and `2501030/2501150/2501020` constants — read as
  category and check id from position, not confirmed.
- Plugin outer record `0xB0`; `.ccf` entry fields `+0x10`/`+0x14`.
- **No evidence Navi calls `sub_3160224`** (the MobileSubstrate directory scan). It
  appears in no traced path, and the image walk is a different mechanism.

## Artefacts

```
ccf.py             container reader, HTML report generator, selfcheck
navi_dis.py        code-section disassembler, call graphs, per-function reports
navi_abi.py        Mach-O reader, arm64 scanner, LCG decoder, callback recovery
navi_abi_records.py transcribed records (cross-checked against the derived table)
navi_hostabi.py    resolves the 168-entry bridge
containers/        38 .ccf inputs, unmodified
extracted/         body/ zip/ plugin/ wasm/
reports/           analysis.md, HOSTABI.md, SESSION.md, functions/ (671 files),
                   ccf_report.html
```

Every tool carries a runnable selfcheck; all pass.
