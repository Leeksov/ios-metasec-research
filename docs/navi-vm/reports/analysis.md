# Navi `.ccf` — static analysis report

**Target:** Mobile Legends: Bang Bang 2.1.88, arm64 iOS
**Scope:** the `.ccf` containers downloaded after `/game/v1/send`, and their native consumer
**Method:** static only — IDA Hex-Rays decompilation plus offline decoding of 38 captured files
**Date:** 2026-08-06

---

## 1. Result

The `.ccf` format was fully resolved and every layer inside it opened:

```
.ccf container
  └─ chained-XOR obfuscation          (not encryption)
       └─ protobuf message
            └─ ZIP (deflate)
                 └─ voice_plugin.plugin — Navi plugin container
                      └─ program stream
                           └─ a WebAssembly module
```

**Navi is a WebAssembly VM.** `Navi_GetProgramRegistry` is a registry of downloadable wasm
programs; every plugin exports `byteVMMain`. The download pipeline is generic transport —
it never parses the container. Parsing happens later, on demand, when a subsystem asks the
asset manager for a resource by name and *kind*.

38 files decode: 36 plugin packages (kind 6) and 2 device-integrity configs (kind 10).

---

## 2. Container format

The native reader is **offset-driven and does not validate identity**. It never reads the
`0xDEAD0CCF` magic or the version field. It jumps straight to the entry table.

```
0x00  u32  magic 0xDEAD0CCF        never read
0x04  u32  version (1 or 2)        never read
0x08  u32  entry-table offset      = 24; must be non-zero and 4-byte aligned
0x0C  u32  entry count             stride 24
0x10  8 bytes reserved             zero in all 38

entry[i] at table_offset + 24*i:
  +0x00  u32  never read (0 in all 38)
  +0x04  u16  kind                 6 = plugin package, 10 = Navi config
  +0x08  u32  data offset
  +0x0C  u32  data length          authoritative
  +0x10  u32  never read (4)
  +0x14  u32  never read (4)
```

### Proving functions

| address | role | what it proves |
|---|---|---|
| `sub_31402BC` | span guard | requires `size >= 24`; **this is the only check on the file, and it is a length check, not a magic check** |
| `sub_3140FF0` | entry table | reads `u32 @0x08` and `u32 @0x0C`; errors if offset is 0 or `& 3`; requires `size >= off + 24*count` |
| `sub_313A3EC` | entry selector | scans at 24-byte stride for `u16 @entry+0x04 == kind` |
| `sub_313D8F4` | data view | reads `u32 @entry+0x08` and `@entry+0x0C`; single overflow-safe bounds check `off + len <= size`; returns a view, no copy |
| `sub_2FEDD38` | entry-data decoder | 8-byte obfuscated header + chained-XOR body |

`entry+0x10` and `+0x14` are read by no instruction in any of these. File size equals
`align4(0x30 + len)` in all 38 samples and one file (`navi_pbc_1147`) actually carries the
resulting 2 pad bytes — but since the reader ignores both fields, **alignment remains
inference, not proof**.

### The transform

Straight from `sub_2FEDD38`:

```
seed = src[len-1]
header (h bytes, when h > 0):
    hdr[i] = src[i] ^ src[i+h] ^ KEY[i&3]        KEY = AB BC CD DE
    must decode to magic 0xDEADBEEF + version 1
body:
    out[0] = seed ^ src[h]
    out[1] = out[0] ^ src[h+1]
    out[i] = src[h+i-1] ^ src[h+i]               for i >= 2
```

Kind 10 uses `h = 8` (from `g_NaviConfig+8`, set to 8 in `Navi_GetProgramRegistry`).
Kind 6 uses `h = 0` — no magic header at all.

**This is obfuscation, not encryption.** There is no key schedule and no secret beyond a
4-byte constant compiled into the binary. The 7.99 bits/byte entropy comes from the deflate
stream inside, not from any cipher. `KEY = AB BC CD DE` was recovered by solving the header
equation against `igf_406.ccf`; the derived value is self-consistent across both halves of
the 8-byte header, which is what confirms the formula.

---

## 3. Download path

The HTTP side never touches the container:

```
-[BDGPHttpService requestForBinaryWithResponse:...]
  └─ sub_2F38458        issue request
       └─ sub_2F38A78   callback: NSData -> C++ buffer, verbatim
  ↑
sub_2F3B384             request wrapper
  ↑
sub_3128930             build URL, run request, wrap error
  ↑
sub_3124668             cache probe -> download -> SHA-1 verify against manifest hash
  ↑                     [raw bytes still untouched]
sub_3123694             per-job loop, stride 160
  ├─ sub_31244D4        publish -> listener vtbl+32      [INDIRECT — unresolved]
  └─ sub_311C6EC        store in memory map — no disk I/O anywhere on this path
  ↑
sub_312359C             mutex, notify, retry x2
  ↑
sub_2FF4A70             ... then Navi_GetProgramRegistry()
```

`sub_3124668` computes a 20-byte digest (`sub_3149D28`), hex-encodes it, and compares
against the expected hash carried in the job struct at `+72`/`+80`. A mismatch produces an
error object and the download is discarded. This is what the SHA-1s in the capture match.

**Nothing is written to disk.** `sub_311C6EC` is an in-memory map insert.

### The consumer is pull-side

```
sub_313A2D0(name, namelen, kind, out)          the resource-fetch API
  ├─ sub_3123E3C          look up the downloaded package by name
  └─ sub_313A3EC          parse container, select entry by kind, return a view
```

`Navi_GetProgramRegistry` reaches the same store via
`sub_2FEE370 → sub_313C398 → sub_313A2D0(name, len, kind=10)`.

---

## 4. Contents

### Kind 10 — device-integrity config (`igf.ccf`, `igf_406.ccf`)

Version 2. Decodes to numbered check groups, each with a path list:

| group | probes |
|---|---|
| 0 | `/Applications/Blackra1n.app`, `/var/stash/Library/Ringtones` |
| 3 | `/Applications/GamePlayer.app`, `GameMaster.app`, `GameMasterPlus.app` |
| 5 | `/tweak` |
| 17 *(igf.ccf only)* | JSON directives; one scans `$BUNDLE/Frameworks/UnityFramework.framework/UnityFramework` with `uploadType: 2, maxFileCount: 10, maxFileSize: 1 GiB, maxDepth: 100` |
| tail | `{1:360, 2:110, 3:2, 4:2, 9:60, 10:10, 11:10}` — timing/limit knobs |

Groups 1–16 are enabled (`3: 1`) but carry no local paths. `igf.ccf` is a newer, larger
build than `igf_406.ccf` — a superset, not a duplicate.

### Kind 6 — plugin package (36 files)

Version 1. Decodes to:

```
1 { 1: 66056        build id (66053 on older files)
    2: 1
    3: "voice_plugin.plugin"
    4: <deflate zip, one member> }
2: 286379389   3: 278811137   4: 3499666957   5: 131073     newer builds only
```

All 36 carry the same `voice_plugin.plugin`, at 35 distinct builds — 7.9 KB to 91 KB
uncompressed. `navi_pbc.ccf` is byte-identical to `navi_pbc_1185.ccf`.

---

## 5. The plugin container

Verified against all 35 unique blobs; outer records tile the file exactly in every one.

```
00 90 67 37 | u32 0x10000000 | records: [u8 tag][u32 size][data]
  0xA0   49 B    "beb9bee0f64256164093878cc3a5d1d9b7a2c9137" + u64 1
                 byte-identical in all 35 -> program identity, not a content hash
  0x90   20 B    constant
  0x80   16 B    constant 0,1,2,4
  0x55   varies  the constant pool — [varint count][count varints] (see 6c)
  0xB0   28-51 B per-function table, 3 entries — NOT DECODED
  0x41   varies  the program stream

00 67 f9 f5 | u32 version 1 | records: [u8 type][u8 xor key][varint size][data ^ key]
```

The XOR key is **stored in the clear, one byte, immediately before the data it protects**.
It is per file rather than per record — all 10 records in a build share it, and it varies
across builds (`0x92`, `0x63`, `0x3F`, `0xA0`, …).

### The `type` byte is a permuted WebAssembly section id

Derived by reading each body against the WASM binary spec, then confirmed by content
across all 35 builds:

| type | 11 | 10 | 16 | 9 | 8 | 7 | 6 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|
| section | 1 Type | 2 Import | 3 Function | 4 Table | 5 Memory | 6 Global | 7 Export | 9 Element | 10 Code | 11 Data |

No arithmetic rule fits all ten points — it is a lookup table. Records are stored in
ascending section order. Section 8 (Start) and custom sections are absent.

**A strict stock-WASM reader consumes 9 of the 10 sections byte-exactly, 35/35.**

---

## 6. The WebAssembly modules

Memory64: memory flags `0x04`, all 8 globals are `i64`. Position-independent, in the shape
of an Emscripten side module (globals used as base pointers, `__wasm_apply_data_relocs`).

### Three deviations from stock WASM

1. **Import/export descriptor byte is `0xF0 | kind`** rather than `0x00 | kind`. Only
   `0xF0` (func) and `0xF3` (global) occur. Every other field in those two sections is
   stock. `ccf.py` normalises this when emitting `.wasm`.

2. **Code body encoding** — fully recovered, see §6b. Framing is stock; the body is a
   Navi-specific encoding over a slot-based IR.

3. **Element segment offset is an i64 global against a 32-bit table** — forbidden by the
   spec. V8 rejects all 36 emitted modules at this one point and nowhere else; patch that
   single expression and it proceeds into the Code section. The VM therefore has its own
   validator, or none.

### Host API surface — 27 distinct imports

Deliberately anonymised as `testFunNN`:

| frequency | imports |
|---|---|
| 35/35 | `testFun7 · 54 · 55 · 53 · 3 · 36`, `snprintf`, `calloc`, `memset`, `__wasi_proc_exit` |
| 34/35 | `testFun5`, `time`, `malloc`, `free`, `memcpy` |
| 30/35 | `rand`, `srand` |
| fewer | `strlen` (28), `testFun37` (25), `testFun13` (24), `testFun56` (22), `testFun98` (22), `stat` (17), `testFun135` (11), `deadFun48` (7), `opendir`/`closedir` (2) |

`stat`, `opendir` and `closedir` are filesystem probes — the same job the `igf` path lists
describe, but executed as downloadable code rather than read as config.

**Exports** are identical in every build: `byteVMMain`, `sub0`–`sub3`, `_initialize`,
`exit`, `__cxa_atexit`, `__wasm_apply_data_relocs`, and `_` (global 4).

### Data strings — 13 distinct across all builds

```
'/System/Library'                                       34/35
'/Frameworks/UnityFramework.framework/UnityFramework'   27/35
'/legends'                                              27/35
'0123456789abcdef'  'ABC…xyz0123456789+/'               34/35   hex + base64 alphabets
'%s,%s,%x,%x'  '%d,%s,%s'  '%02x'                               report formats
'hello' (26/35)  ';=*h' (2/35)
```

The `UnityFramework` path is the same target named in `igf.ccf`'s group 17 JSON — the
config declares what to scan, the wasm program does the scanning.

---

## 6b. The Code section encoding

Recovered and verified: **576/576 function bodies across all 35 builds decode with every
byte consumed and every instruction slot filled** (`navi_dis.py`).

### Loader chain

| address | role |
|---|---|
| `sub_31AF2A8` | section dispatcher; `switch` cases are the record `type` bytes — an independent native-side confirmation of the section-id table in §5 |
| `sub_31B0100` | Code section parser; per function records code ptr `+0x18`, end `+0x20`, len `+0x28` |
| `sub_31B3580` | builds the 304-byte function records from those body records |
| `sub_31A1030` | the bridge — reads `body+0x18` / `body+0x28` into the reader at `func+0xE0` |
| `sub_31A1D90` | reads the opcode-table header |
| `sub_31A1ED8` | **the decode loop** — varint index → opcode table → `sub_31A13D4` |
| `sub_31A13D4` | opcode dispatch; emits a 48-byte instruction record |
| `sub_31A11A0` | nibble-packed operand descriptors |
| `sub_31A113C` / `sub_31A10E0` | immediate / typed operand — **both consume one varint** |
| `sub_31AC164` | frame sizing; `switch` on `opcode - 3` gives every opcode its result width |

### Body layout

```
<locals vec>                 stock WASM shape, valtypes renumbered 0..3 (0xFFFF = void)
u8      key
varint  n1                   total obfuscated span (skipped by sub_31A1D90)
u32     instr_count  ^ key
u8[instr_count]      ^ key   opcode table, hoisted out of the stream
u8      key2
varint  n2                   bytes to de-obfuscate
u32     stream_count ^ key2  (the cursor skips these 4)
u8[...]              ^ key2  index stream
repeat until end of body:
    varint idx               idx >= instr_count -> discarded (decoy)
    op = table[idx]
    varint k                 operand count
    ceil(k/2) bytes          nibble descriptors, two per byte
    varints                  count is opcode-class dependent
```

A body that ends immediately after the locals vector is an empty function (70 of 576).

Three things defeat a stock reader, none of them cryptographic:

1. **Opcodes are hoisted out of line.** The stream carries an instruction *index*; the
   opcode comes from a separate table. Two keys, each stored in the clear one byte ahead
   of what it protects.
2. **Decoy indices.** Any index >= `instr_count` is read and discarded.
3. **Nibble-packed operand descriptors** rather than inline immediates.

### Operand descriptors — `sub_31A11A0`

One nibble per operand, two per byte. `bit0` selects the reader; bits 1-3 permute to
`sel = 4*b1 + 2*b2 + b3`, indexing `word_945C0` = `0000 0001 0002 0003 … FFFF`. Mask
`0x8F` admits only `sel in {0,1,2,3,7}`; anything else aborts. Nibbles 2,3,6,7,10,11 are
therefore invalid by construction.

### Operand counts — `sub_31A13D4`

| class | opcodes | varints consumed |
|---|---|---|
| LABEL_8 | 4, 56 | `(desc[0].type == 0xFFFF ? 0 : 1) + (k-1)` |
| block | 19 | `desc[0].type == 0xFFFF ? 0 : 1`; trailing descriptors parsed but unused |
| LABEL_35 | 20, 55, 59, 78, 110, 122, 126, 152, 158, 234 | 4 — `desc[0]`, `desc[1]`, then two operands forced to type 0 |
| — | 22 | 3 |
| — | 37 | 1 |
| rejected | 32 | error 43 |
| default | 178 and all others | `k` |

### It is a slot machine, not a stack machine

`sub_31AC164` assigns every instruction a frame slot (`instr[40] = offset >> 3`) and grows
the frame by a fixed per-opcode amount (0/8/16/24/32/40 bytes), writing the total back as
the function's frame size. Operands carry explicit indices. Navi lowers WASM's stack
machine into a slot-based IR at load time — which is precisely why the Code section could
not stay stock while the other nine sections did.

### Opcodes

54 distinct, 121,435 instructions across all builds. Arity is known for all 54 from the
frame table. Names carried by evidence:

| opcode | name | evidence |
|---|---|---|
| 4 | `call` | `sub_31AC164` case 1 reads `operand[1].value`, bounds-checks it, maps it through a module table, and sizes the frame from the **callee's** result field; `operand[0]` is the result type (`0xFFFF` = void), exactly the LABEL_8 shape |
| 19 | `return` | frame size keyed off the **current** function's result field; consumes operand 0 only, skipped when `0xFFFF` |
| 56 | `call_indirect?` | shares LABEL_8 with op4; sizes from an operand-shape test |
| 37 | `func_ref?` | bounds-checks `operand[0]` against the same module table as op4 |
| 32 | unimplemented | error 58 in `sub_31AC164`, error 43 in `sub_31A13D4` |

Frequency is dominated by `op163` (38,051 — 2 operands) and `op132` (24,955 — 3
operands), together 52% of all code. Their shapes are consistent with move and binary-op
respectively, but that is **inference from arity, not evidence**, so they stay unnamed.

---

## 6c. The callee table — call graph resolved

`op4`'s operand 1 is not a wasm function index. `sub_31AC164` case 1 bounds-checks it
against a module field at `+0x44` and maps it through a table at `+0x38`. That table is
built by **`sub_31B32C4`** — the first pass in `sub_31B2AE0`, and the only one I had not
opened. It reads a `[varint count][count varints]` array out of the parse context and
fills the module table one entry at a time.

The source buffer is the plugin container's **`0x55` outer record** (§5), previously
listed as "metadata table — NOT DECODED".

```
0x55 record:  [varint count][count varints]   ->  a CONSTANT POOL
op4  operand 1 = pool index; the entry is a wasm function index
op37 operand 0 = pool index; the entry is some other constant
```

It is a **general constant pool**, not a function table — a distinction worth keeping.
A sample module's pool holds `[0, 1, 2, 1120, 4, 15, 21, 864, 2144, 8, 6, 3, 7, 16, 512,
13, 32, 5, 48, 256, 608, 352, 192, -1, …]`: only 36 of its 349 entries are function
indices; the rest are larger values (sizes or offsets) plus `-1` sentinels. `op4` happens
to index the function-valued entries.

Verified three ways:

- the record tiles **exactly** in all 35 builds, declared count matching parsed count
  (174 entries in the smallest build, 1,698 in the largest)
- **every one of the 3,775 call sites** resolves to a function whose parameter count
  equals the call's argument count — **100%**, zero out-of-range
- **every one of the 6,305 `op37` operands** is within pool bounds — 100%, which is
  exactly what the native check in `sub_31AC164` case 34 requires

That last check is what pins it: before resolution, testing each operand position against
callee arity fitted at chance (25.9 / 15.3 / 13.2 / 6.3%). After, it is exact.

Every call site in `reports/functions/` now carries a resolved callee name and signature,
and each build has a `CALLGRAPH.md`.

### What the graph shows — `navi_pbc_1185`, from `byteVMMain`

| | |
|---|---|
| local functions in module | 22 |
| **reachable from `byteVMMain`** | **9** |
| host imports used | 18 of 20 |
| call sites | 231 |

Nine functions, not 598. The 13 unreachable ones hang off other exports (`sub0`–`sub3`,
`_initialize`, `exit`, `__cxa_atexit`) or are empty stubs.

Structure:

```
byteVMMain (7282 instrs) -> memset ×54, testFun54 ×8, testFun55 ×8, testFun53 ×5,
                            testFun7 ×3, snprintf ×2, testFun98 ×2, testFun56 ×2,
                            testFun36, testFun3, testFun5, time
                         -> func26 ×18, func25 ×5, func24 ×3, func27 ×2, func29 ×2, func28
  func27 (775)  -> rand ×45, srand ×3, time ×3, memcpy ×3, memset ×2, func30 ×18
  func26 (132)  -> func31 ×22, free ×3, malloc ×2, memcpy, testFun135
  func24 (311)  -> memcpy ×2, memset, func28
  func30 (360)  -> memset ×2, memcpy
```

`func27` is the RNG-heavy routine (45 `rand` calls, seeded from `time`). `func26` is the
allocator-facing one. `byteVMMain` itself is dominated by `memset` and the anonymised
`testFunNN` host calls. `calloc` and `__wasi_proc_exit` are imported but never called on
this path.

---

## 6d. The instruction semantics, anchored on host calls

Using the resolved host calls as semantic anchors — `memset(i64,i32,i64)->i64`,
`snprintf(i64,i64,i64,i64)->i32`, `rand()->i32`, `time(i64)->i64` — and matching operand
shape against the callee's declared signature settles the operand model outright.

### Proven

| fact | evidence |
|---|---|
| **`t0..t3` = `i32 i64 f32 f64`** — Navi's renumbering is just the stock WASM order | argument types match the callee's declared params at **3,775 / 3,775** call sites; result type matches the declared return (void → `0xFFFF`) at **3,775 / 3,775** |
| **flag 1 = local index, flag 0 = immediate constant** | the callee operand is flag 0 in **3,775 / 3,775** sites (an index can only be a constant); the destination is flag 1 in **3,775 / 3,775** |
| **flag-1 operand values are local indices** | **199,787 / 199,787** flag-1 operands across all 471 non-empty functions fall inside that function's `locals + params`; no function ever exceeds its own local space |
| **operand 0 is the destination local** for value-producing opcodes | as above, plus every source local has a prior definition or is a parameter (**104,209 / 104,209**) |

So Navi's IR is a **three-address register machine over WASM locals**: `Ldst = op(src, …)`
where each source is either a local or an inline constant. That is a full lowering away
from WASM's stack machine, done at load time.

Worked anchor, `navi_pbc_1185` / `byteVMMain`:

```
 96  op132  i64:L21  i64:L0  i64:#3          L21 = L0 ⊕ 3
 97  op4    i64:L21  i32:#10  i64:L21  i32:#0  i64:#39     -> env.memset
                                                 memset(L21, 0, 39) -> L21
119  op4    i32:L21  i32:#25  i64:L21  i64:#48  i64:L22  i64:L23  -> env.snprintf
                                                 snprintf(L21, 48, L22, L23) -> i32
```

`memset`'s fill byte is the constant `0` and its length `39`; `snprintf`'s size argument
is the constant `48`, matching the `memset` of 48 bytes into the same local a few
instructions earlier. Types line up exactly with both declared signatures.

### Inferred, validated structurally across all 35 builds but not proven

| opcode | n | shape | reading |
|---|---|---|---|
| `op163` | 34,989 | 2 operands, dst always a local, src and dst always the same type | **assignment** — `x = y` or `x = const` |
| `op132` | 23,177 | 3 operands, dst always a local, all three the same type | **type-preserving binary op**. It builds the pointer handed to `memset` / `snprintf` / `testFunNN` from local 0 plus a small constant, which reads as `add` — but the operator itself is not proven |
| `op204`, `op142` | 7,268 | `i32 <- i64, i64` | **unresolved** — a comparison and a memory load have identical shape here; see §6e |
| `op235`, `op10` | 4,759 | `i64 <- i32` | **i32→i64 conversion** |
| `op55` and the rest of `CLASS_2PLUS2` | — | `dst <- src` plus two forced-`i32` operands | **memory access with a memarg** (offset + alignment) |
| `op37` | 6,305 | one operand, always a constant pool index, never a destination | reads a **non-function pool constant**; result goes to the instruction's own frame slot |

Opcodes whose operand 0 is *not* always a local — `op44`, `op98`, `op180`, `op19`,
`op37` — consume rather than produce in that position, which is what a store, a branch or
a return looks like. `op19` (return) is confirmed; the others are not.

### A correction

An earlier pass reported "max immediate 707" and "correlation with local count r = 0.10",
concluding operands were not local indices. That was wrong, and it was my bug: operand
*values* were misattributed by one position whenever operand 0 was the inline empty
result. With the shift fixed the relationship is exact — 100%, not 10%.

### Build evolution

Code section grows 6.3 KB → 78.7 KB; function count 14 → 22; imports 12 → ~18. The Memory,
Global, Export, Table and Element sections are **byte-identical across every build**
(3/47/109/4/7 bytes). Only Type, Import, Function, Code and Data change. The runtime shape
was fixed early; only the logic and its host calls grew.

---

## 6e. The `env.testFunNN` host bridge — partial

`navi_abi.py` works on the raw Mach-O. Address mapping: `__TEXT` is file-identity;
`__BD_TEXT`, where all Navi/BD code lives, is `file = vaddr - 0x2B0000`.

### Resolution path — proven

```
Navi_ImportResolver  0x31B270C
    module "env"                    -> bsearch(g_NaviHostABITable @0x2176968,
                                               356 records x 24 bytes)
                                       record = { const char *name; callback[16] }
                                       miss -> per-instance fallback sub_31B24A8
    module "wasi_snapshot_preview1" -> Navi_ResolveWasiImport
    miss -> "[NaviError] Resolve function %s.%s failed"
```

The resolver copies the 16 bytes at `record+8` into the import slot at `import+144`.
`g_NaviHostABITable` is in `__bss` — zero on disk, built at run time.

### The names are not in the binary

There is **no plaintext `testFunNN` string anywhere** in the 166 MB image. Each name is
XOR'd with an LCG keystream and materialised into a `__bss` scratch buffer at init:

```
k = 134775813 * k + 1                 (mod 2^32)   -- Borland/Turbo Pascal LCG
out_word[j] = blob_word[j] ^ k        -- k advanced BEFORE each word
trailing bytes use successive bytes of the final k
```

Verified byte-exact: blob `0x8CBD2`, seed `0x5DD9481F`, length 9 → `testFun1`. The
obfuscated arithmetic in the initializer (`(k*0x8088405 ^ 0xFFFFFFFE) + ((k*0x1011080A)
| 2) + 1`) is exactly this LCG — confirmed identical for every probe value.

### The registry is bounded at 168 — proven

`InitFunc_64_0` @`0x31BC994` (`0x1A33C` bytes) builds **168** stack records, each
`{ callback, std::string name }` (32 bytes), and **`sub_2FB4DC0`** — called once —
copies them into the per-instance fallback registry. The callback is the first word of
each record.

Four helpers each appear exactly **168 times**: `strlen`, `operator new`, `memcpy`, and
`0x2FBDDE4`. That is what bounds the count.

Both attributions are confirmed by decompilation. `sub_2FB4DC0(dest, src, count)` is a
vector copy-constructor over **32-byte** elements — `+0x00` a raw quadword (the callback)
and `+0x08` a 24-byte `std::string` whose long-form flag is the sign bit of `+0x1F`,
taking either the SSO fast path or `sub_2FBDE8C`. So the record is literally
`{ void *callback; std::string name; }`.

**`0x2FBDDE4` is not a registrar**: it is `__noreturn`, takes no arguments, and guards a
one-time init before a throw — the libc++ `__throw_length_error` shape. Its 168 call
sites are the length-error path of 168 vector/string operations, which is exactly why the
count matched and an earlier draft of this report misidentified it.

It references exactly **168 name blobs** in `__TEXT.__const` `0x8CBD2`–`0x8D275` (~1.7 KB),
and its data references end at **`0x21C4790`**.

**51 names recovered** with their seeds — `testFun1, 8, 9, 10, 12, 17, 24, 25, 26, 27,
29, 30, 33, 35, 37, 38, 41, 43, 45, 48, 53, 58, 59, 60, 63, 69, 71, 76, 77, 79, 85, 90,
97, 101, 112, 113, 116, 118, 119, 127, 132, 134, 135` and `deadFun57, 58, 63, 64, 69, 86,
87, 88, 89, 94, 97, 98, 132`. The remaining ~117 use decoder variants the scanner does
not model (fixed-key XOR and rotate forms appear elsewhere in Navi).

### Resolved: the registry and its targets

`InitFunc_64_0` runs in two phases — phase 1 decodes each name, phase 2 is 168
back-to-back registration calls. **Store site *i* bounds entry *i***, so each name blob
and its LCG seed live in `(store[i-1], store[i]]`. That segmentation is exact.

56 names decode directly from seeds in their own segment. The registry is then **densely
ordered by name number** (entry 0 = `testFun1`, 7 = `testFun8`, 9 = `testFun10`), so
wherever the entry count between two decoded anchors equals the gap in their numbers the
intervening names are *forced*, not guessed — 81 more. **137 of 168 named.**

Callbacks split **91 native `__BD_TEXT` handlers / 77 dyld-bound system symbols**. The
system half is a coherent, ordered run:

| range | surface |
|---|---|
| `testFun48–55` | `syscall`, `_dyld_image_count`, `_dyld_get_image_header`, `_dyld_get_image_name`, `_dyld_get_image_vmaddr_slide` |
| `testFun56–67` | mach VM — `vm_region_64`, `vm_read`, `vm_write`, `vm_protect`, `vm_copy`, `vm_remap`, `mprotect`, `mmap`, `mincore`, `sysctl` |
| `testFun68–95` | filesystem — `open`, `read`, `opendir`, `readdir`, `stat`, `readlink`, `symlink`, `faccessat`, `fsctl`, plus `socket`/`bind`/`getenv` |
| `testFun96–114` | `mach_host_self`, `mach_thread_self`, `vm_allocate`, `task_info` |
| `testFun115–131` | Objective-C runtime — `objc_getClass`, `objc_getClassList`, `class_getName`, `sel_registerName`, `objc_msgSend`, `method_getImplementation` |

Full table in `reports/HOSTABI.md`; regenerate with `navi_hostabi.py`.

### What byteVMMain actually does

For `navi_pbc_1185`, resolving the ten `env` imports against the registry:

| import | call sites | target |
|---|---|---|
| `testFun54` | 8 | `_dyld_get_image_header()` |
| `testFun55` | 8 | `_dyld_get_image_name()` |
| `testFun53` | 5 | `_dyld_image_count()` |
| `testFun7` | 3 | native `0x02FA16CC` |
| `testFun56` | 2 | `vm_region_64()` |
| `testFun98` | 2 | name not recovered |
| `testFun3` | 1 | native `0x02F9FC04` |
| `testFun5` | 1 | native `0x02F9FEDC` |
| `testFun36` | 1 | native `0x02FA0348` |
| `testFun135` | 1 | native `0x02FA3524` |

`_dyld_image_count` + `_dyld_get_image_name` + `_dyld_get_image_header` is the canonical
loaded-image enumeration on iOS. **The downloaded WASM program performs that walk
itself**, through the host bridge — count 5×, name and header 8× each.

**This proves the mechanism, not a detection.** The WASM has no recovered local predicate
or blocklist comparison. Its three formatted records reach `testFun7`; native
`0x02FA16CC` constructs an event and downstream code pushes it into bounded,
mutex-protected consumer queues. The scheduled worker serializes and batches those events,
then crosses virtual transport callbacks. Captured request stacks tie that exact native
chain (`sub_3003484` → `sub_3010ABC` → `sub_300D8D0`) to **`/game/v1/report`**. A
captured `/risk_ctl/report` request has a different stack, so it is a separate risk
pipeline. This is a reporting path, not a detection decision; `vm_region_64`'s purpose
remains untraced.

### Still open

- `testFun98` (2 call sites in `byteVMMain`) — name not recovered; 31 of 168 entries
  remain unnamed because their decode blocks use variants the scanner does not model.
- Three native handlers used by 1185 (`0x02F9FC04`, `0x02F9FEDC`, `0x02FA0348`) are
  located but not analysed.
- **`0x02FA16CC`** — the `testFun7` native event producer. It validates non-empty input,
  stores the two integer arguments at event offsets `+0x18`/`+0x1C`, deep-copies the
  payload, then reaches `sub_3017AE8`, which enqueues a wrapped event under a mutex.
- **Queue worker resolved:** `sub_3003484` drains that queue, batches events, and calls
  virtual `+0x20` → `sub_3010ABC`; that routine serializes each event through
  `sub_306CF00`, queues the batch, and `sub_300D8D0` coalesces it into bytes before a
  second virtual transport callback. The captured `NSURLSession` stack for
  **`/game/v1/report`** contains this exact sequence, establishing it as the current Navi
  batch destination. `/risk_ctl/report` has a different caller stack.
- Whether any *other* Navi module carries a local predicate; only 1185 was traced.
- The meaning of the `testFun7` constants (2001/2002/2003 category, 2501030/2501150/
  2501020 check id) — inferred from position, not confirmed.
- Records 105 and 110 both bind `GOT[0x00de5f08]` (`object_getClass`). Deriving the
  record table straight from `InitFunc_64_0`'s stores reproduces all 168 entries with
  **zero mismatches** against the hand-transcribed table, so this repeat is **genuine
  aliasing**, not a transcription slip — an earlier note in this report guessed the
  opposite.

### Explicitly still unproven

**There is no evidence that Navi calls `sub_3160224`** (the
`/Library/MobileSubstrate/DynamicLibraries/` enumerator). It appears in no traced path.
The image walk `byteVMMain` performs is its own, via `_dyld_*` through the bridge — which
is a *different mechanism* from that native directory scan, so the caution against
conflating nearby anti-tamper code with Navi is now supported by evidence, not just
prudence.

---

## 7. Corrections made during the work

Three earlier conclusions were wrong and were fixed:

1. **A 2-byte decode bug.** The transform was first modelled as a plain running XOR. It is
   not — `sub_2FEDD38` seeds from the buffer's *last* byte, which folds into `out[0]` and
   `out[1]` only. Everything from byte 2 on was already correct, which is why the ZIP came
   out fine and the error hid.

2. **An "unidentified 4-byte prefix"** was reported as an open question. With the seed
   applied it is simply `0A <varint(len)>` — protobuf field 1, wiretype 2. Confirmed 35/35.
   The bug in (1) was what made it look unexplainable.

3. **`sub_2FEDD38` was classified as a red herring.** It is the real loader — for kind 10.
   The original samples never satisfied its check because it was being applied to the whole
   `.ccf` file rather than to the extracted entry data at `+0x30`.

---

## 8. Unresolved

| item | why |
|---|---|
| **Opcode operators** (~50 of 54) | shape, arity and operand roles are now proven (§6d); the concrete operator behind each type-preserving binary op still needs the executor that walks the 48-byte records at call time |
| ~~The callee table~~ | **Resolved** — see §6c |
| ~~What operand values index~~ | **Resolved** — flag 1 = local index, flag 0 = constant; see §6d |
| `sub_31244D4` listener dispatch (`vtbl+32`) | indirect call; implementors not enumerable |
| Plugin outer record `0xB0` | located and sized, contents not decoded (`0x55` is now decoded — §6c) |
| `testFunNN` host bindings | not mapped |
| `.ccf` entry `+0x10` / `+0x14` | never read by the reader; alignment is inference |
| Whether any code path checks `0xDEAD0CCF` | see tooling note below |

**Tooling limitation.** For this entire session the sandbox classifier blocked every
pattern- and name-based IDA query (`find_bytes`, `search_text`, `insn_query`, `func_query`,
`list_funcs`, `get_bytes`). Only address-directed `decompile` / `xrefs_to` / `callees`
worked. So "no function checks the magic" means *no function in the traced call chain reads
offsets 0x00–0x07* — a binary-wide scan for the constant was never possible. A single
`MOVK Wn, #0xDEAD, LSL#16` search would close that question.

## 9. Suggested next steps

1. **Find the executor.** It is the function that reads `func_record+0xA0` (the 48-byte
   instruction array) and `+0xD8` (the frame slot count) at *call* time, rather than at
   load time as `sub_31AC164` does. Its opcode dispatch gives the semantics for the
   remaining 52 opcodes. Do not chase `byteVMMain` — that string lives inside the
   downloaded module, not in the native binary.
2. Resolve `testFunNN` bindings from the host-side import table installed by
   `Navi_ImportResolver` (`0x31B270C`).
3. Search the binary for `MOVK #0xDEAD` to settle whether anything validates the magic.
4. Enumerate implementors of the download-listener vtable slot 32.

---

## Artefacts

```
ccf.py                  container reader, HTML report generator, selfcheck (stdlib only)
navi_dis.py             Navi code-section disassembler + selfcheck
                        576/576 function bodies decode, every byte consumed
containers/             38 .ccf inputs, unmodified
reports/ccf_report.html per-container viewer: byte map, header/entry tables,
                        protobuf tree, plugin records, wasm interface, hex
extracted/body/    38   de-obfuscated entry data
         zip/      36
         plugin/   36   voice_plugin.plugin
         wasm/     36   reassembled modules (descriptor bytes normalised;
                        will not instantiate — see §6.3)
```
