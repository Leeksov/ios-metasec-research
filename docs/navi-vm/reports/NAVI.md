# Navi — complete analysis

**Target:** Mobile Legends: Bang Bang 2.1.88, arm64 iOS (`MLBB2.1.88`, 166 MB)
**Subject:** the Navi subsystem — its `.ccf` container format, its WebAssembly VM, its
host-ABI bridge, and what the downloaded programs observe and report
**Method:** static only. IDA Hex-Rays decompilation plus offline decoding of 38 captured
`.ccf` files and the raw Mach-O.

This is the consolidated document. `analysis.md` is the findings report, `SESSION.md` the
work log, `HOSTABI.md` the full bridge table, `functions/` the per-function reports.

---

## 0. Executive summary

Navi is a **WebAssembly virtual machine** embedded in the game client. It downloads signed
WASM programs and JSON-ish configs at runtime, runs them in-process, and gives them a
bridge of 168 host functions — including the full dyld image list, mach VM inspection,
filesystem access and the Objective-C runtime.

The security-relevant conclusion is a split:

| | where it lives | what it does |
|---|---|---|
| **Named targets** | the `igf` config (kind 10) | jailbreak tools, cheat apps, `/tweak` — by name, server-delivered |
| **Observation** | the WASM program (kind 6) | enumerates *every* loaded image, inspects memory regions |
| **Decision** | not found in either | no local predicate, no blocklist comparison |
| **Reporting** | native `0x02FA16CC` | buffers a protobuf record with a category and check id |

So the downloaded WASM module analysed here (`navi_pbc_1185`) **collects and reports; it
does not decide.** It ships the whole loaded-image list every run. Whatever classifies an
image as a tweak, an injected dylib or a third-party library happens downstream — most
plausibly server-side.

Everything below is labelled **proven**, **inferred** or **unproven**. Several earlier
conclusions in this analysis were wrong and were corrected; §9 lists them.

---

## 1. What was resolved, and how far

```
.ccf container            ── decoded, 38/38 files
  └─ chained-XOR          ── obfuscation, not encryption; key recovered
       └─ protobuf        ── decoded
            └─ ZIP        ── decoded
                 └─ Navi plugin container   ── decoded, 35/35 builds
                      └─ program stream     ── decoded
                           └─ WebAssembly   ── 9/10 sections stock
                                └─ Code     ── custom encoding, 576/576 bodies decode
                                     └─ IR  ── operand model proven, ~11 opcodes named
```

Tooling constraint that shaped the whole effort: **every pattern/name-based IDA query was
blocked by the sandbox for the entire session** (`find_bytes`, `search_text`, `insn_query`,
`func_query`, `list_funcs`). Only address-directed `decompile` / `xrefs_to` / `get_bytes` /
`entity_query` worked. Bulk work therefore ran against the raw Mach-O with a purpose-built
arm64 scanner rather than through the disassembler.

---

# PART I — Transport and container

## 2. The `.ccf` container

**Proven.** The native reader is offset-driven and **never validates identity**. It does
not read the magic or the version.

```
0x00  u32  magic 0xDEAD0CCF          never read by any function in the consumer path
0x04  u32  version (1 or 2)          never read
0x08  u32  entry-table offset = 24   must be non-zero and 4-byte aligned
0x0C  u32  entry count               stride 24
0x10  8 bytes reserved               zero in all 38 files

entry[i] at table_offset + 24*i:
  +0x00  u32  never read (0 in all 38)
  +0x04  u16  kind    6 = plugin package, 10 = Navi config
  +0x08  u32  data offset
  +0x0C  u32  data length            authoritative
  +0x10  u32  never read (4)
  +0x14  u32  never read (4)
```

| function | role | what it establishes |
|---|---|---|
| `sub_31402BC` | span guard | the *only* check on the file: `size >= 24`. A length check, not a magic check |
| `sub_3140FF0` | entry table | reads `u32 @0x08` and `@0x0C`; errors if the offset is 0 or `& 3`; requires `size >= off + 24*count` |
| `sub_313A3EC` | entry selector | scans at 24-byte stride for `u16 @entry+0x04 == kind` |
| `sub_313D8F4` | data view | reads offset and length from the entry; one overflow-safe bounds check `off + len <= size`; returns a view, no copy |

Two corrections to the original brief: bytes `0x18`–`0x2F` are **not header**, they are a
24-byte entry record; and the declared length at `0x24` is authoritative, not
`filesize - 0x30` (one file carries 2 bytes of slack past it).

`entry+0x10` / `+0x14` (both `4`) are read by no instruction. File size equals
`align4(0x30 + len)` in all 38 samples — but since the reader ignores both fields,
alignment is **inferred**, not proven.

## 3. The obfuscation

**Proven**, from `sub_2FEDD38`:

```
seed = src[len-1]

header (h bytes, only when h > 0):
    hdr[i] = src[i] ^ src[i+h] ^ KEY[i&3]        KEY = AB BC CD DE
    must decode to magic 0xDEADBEEF + version 1

body (chained XOR over src[h:]):
    out[0] = seed ^ src[h]
    out[1] = out[0] ^ src[h+1]
    out[i] = src[h+i-1] ^ src[h+i]               for i >= 2
```

Kind 10 uses `h = 8` (from `g_NaviConfig+8`, set to 8 in `Navi_GetProgramRegistry`);
kind 6 uses `h = 0` — no magic header at all.

`KEY = AB BC CD DE` was recovered by solving the header equation against `igf_406.ccf`;
the derived value is self-consistent across both halves of the 8-byte header, which is
what confirms the formula.

**This is obfuscation, not encryption.** There is no key schedule and no secret beyond a
4-byte constant compiled into the binary. The 7.99 bits/byte entropy comes from the
deflate stream inside, not from any cipher — a point worth making because high entropy is
routinely misread as encryption.

The seed folds into the first two output bytes only. Ignoring it still yields readable
output from byte 2 onward, which is exactly why a naive running XOR *looks* correct and
why this cost an early error (§9).

## 4. How the files arrive, and what touches them

**Proven.** The HTTP side never parses the container:

```
-[BDGPHttpService requestForBinaryWithResponse:...]
  └─ sub_2F38458        issue request
       └─ sub_2F38A78   callback: NSData -> C++ buffer, verbatim
  ↑
sub_2F3B384             request wrapper
  ↑
sub_3128930             build URL, run request, wrap error
  ↑
sub_3124668             cache probe -> download -> SHA-1 verify
  ↑
sub_3123694             per-job loop, stride 160
  ├─ sub_31244D4        publish -> listener vtbl+32     [INDIRECT — unresolved]
  └─ sub_311C6EC        store in an in-memory map
  ↑
sub_312359C             mutex, notify, retry x2
  ↑
sub_2FF4A70             ... then Navi_GetProgramRegistry()
```

`sub_3124668` computes a 20-byte digest (`sub_3149D28`), hex-encodes it, and compares
against the expected hash carried in the job struct at `+72`/`+80`. A mismatch produces an
error object and the download is discarded — this is what the capture's SHA-1s match.

**Nothing is written to disk.** `sub_311C6EC` is an in-memory map insert. Parsing happens
**pull-side**, on demand, when a subsystem asks for a resource by name and kind:

```
sub_313A2D0(name, namelen, kind, out)
  ├─ sub_3123E3C          look up the downloaded package by name
  └─ sub_313A3EC          parse container, select entry by kind, return a view
```

`Navi_GetProgramRegistry` reaches the same store via
`sub_2FEE370 → sub_313C398 → sub_313A2D0(name, len, kind=10)`.

---

# PART II — The payload

## 5. Kind 6 — the plugin package

**Proven.** Entry data decodes to a protobuf:

```
1 { 1: 66056        build id (66053 on older files)
    2: 1
    3: "voice_plugin.plugin"
    4: <deflate ZIP, one member> }
2: 286379389   3: 278811137   4: 3499666957   5: 131073      newer builds only
```

All 36 kind-6 files carry the same `voice_plugin.plugin` at 35 distinct builds, 7.9 KB to
91 KB uncompressed. `navi_pbc.ccf` is byte-identical to `navi_pbc_1185.ccf`.

## 6. The Navi plugin container

**Proven**, verified against all 35 unique blobs — outer records tile the file exactly in
every one:

```
00 90 67 37 | u32 0x10000000 | records: [u8 tag][u32 size][data]
  0xA0   49 B    "beb9bee0f64256164093878cc3a5d1d9b7a2c9137" + u64 1
                 byte-identical in all 35 -> a program identity, not a content hash
  0x90   20 B    constant
  0x80   16 B    constant 0,1,2,4
  0x55   varies  the CONSTANT POOL — [varint count][count varints]   (see §8)
  0xB0   28-51 B per-function table, 3 entries — NOT DECODED
  0x41   varies  the program stream

00 67 f9 f5 | u32 version 1 | records: [u8 type][u8 xor key][varint size][data ^ key]
```

The XOR key is **stored in the clear, one byte, immediately before the data it protects**.
It is per file rather than per record — all 10 records in a build share it, and it varies
across builds (`0x92`, `0x63`, `0x3F`, `0xA0`, …).

### The record `type` byte is a permuted WebAssembly section id

| type | 11 | 10 | 16 | 9 | 8 | 7 | 6 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|
| section | 1 Type | 2 Import | 3 Function | 4 Table | 5 Memory | 6 Global | 7 Export | 9 Element | 10 Code | 11 Data |

Derived by reading each body against the WASM binary spec, then **independently confirmed**
by `sub_31AF2A8`'s dispatch switch, whose case values are exactly these type bytes. There
is no arithmetic rule — it is a lookup table.

**Navi is a WebAssembly VM.** A strict stock-WASM reader consumes 9 of the 10 sections
byte-exactly, 35/35. Only Code is custom.

### The modules

Memory64 (memory flags `0x04`, all 8 globals `i64`), position-independent, in the shape of
an Emscripten side module. Exports are identical in every build: `byteVMMain`,
`sub0`–`sub3`, `_initialize`, `exit`, `__cxa_atexit`, `__wasm_apply_data_relocs`, `_`.

## 7. The Code section — fully recovered

**Proven. 576/576 function bodies across all 35 builds decode with every byte consumed
and every instruction slot filled.**

```
<locals vec>                 stock WASM shape, valtypes renumbered 0..3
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

A body that ends right after the locals vector is an empty function — 70 of 576.

Three obfuscations, **none cryptographic**:

1. **Opcodes hoisted out of line.** The stream carries an instruction *index*; the opcode
   comes from a separate XOR'd table. Two keys, each stored in the clear one byte ahead of
   what it protects.
2. **Decoy indices.** Any index `>= instr_count` is read and discarded. In `navi_pbc_751`
   fn0, seven junk varints precede the one real instruction.
3. **Nibble-packed operand descriptors** rather than inline immediates.

### Loader chain

| address | role |
|---|---|
| `sub_31AF2A8` | section dispatcher — switch on the record type byte |
| `sub_31B0100` | Code section parser; per function records code ptr `+0x18`, end `+0x20`, len `+0x28` |
| `sub_31B3580` | builds the 304-byte function records |
| `sub_31A1030` | the bridge — reads `body+0x18`/`+0x28` into the reader at `func+0xE0` |
| `sub_31A1D90` | reads the opcode-table header |
| `sub_31A1ED8` | **the decode loop** — varint index → opcode table → `sub_31A13D4` |
| `sub_31A13D4` | opcode dispatch; emits a 48-byte instruction record |
| `sub_31A11A0` | nibble-packed operand descriptors |
| `sub_31A113C` / `sub_31A10E0` | the two operand readers — **both consume one varint** |
| `sub_31AC164` | frame sizing; switch on `opcode - 3` gives every opcode its result width |

### Operand descriptors

One nibble per operand, two per byte. `bit0` selects the reader; bits 1–3 permute to
`sel = 4·b1 + 2·b2 + b3`, indexing `word_945C0` = `0000 0001 0002 0003 … FFFF`. Mask
`0x8F` admits only `sel ∈ {0,1,2,3,7}` — nibbles 2, 3, 6, 7, 10, 11 are invalid by
construction and abort.

### Operand counts are opcode-class dependent

| class | opcodes | varints consumed |
|---|---|---|
| LABEL_8 | 4, 56 | `(desc[0].type == 0xFFFF ? 0 : 1) + (k-1)` |
| block | 19 | `desc[0].type == 0xFFFF ? 0 : 1` |
| LABEL_35 | 20, 55, 59, 78, 110, 122, 126, 152, 158, 234 | 4 — `desc[0]`, `desc[1]`, then two forced to type 0 |
| — | 22 | 3 |
| — | 37 | 1 |
| rejected | 32 | error 43 |
| default | 178 and all others | `k` |

## 8. The IR — a slot machine, not a stack machine

`sub_31AC164` assigns every instruction a frame slot (`instr[40] = offset >> 3`) and grows
the frame by a fixed per-opcode amount (0/8/16/24/32/40 bytes). **Navi lowers WASM's stack
machine into a slot-based three-address IR at load time** — which is precisely why the Code
section could not stay stock while the other nine sections did.

### The operand model — proven

| fact | evidence |
|---|---|
| `t0..t3` = `i32 i64 f32 f64` (the stock WASM order) | argument types match the callee's declared params at **3,775/3,775** call sites; result type matches the return (void → `0xFFFF`) at **3,775/3,775** |
| flag 1 = local index, flag 0 = **constant-pool index** | the callee operand is flag 0 in **3,775/3,775** (an index can only be a constant); the destination is flag 1 in **3,775/3,775** |
| flag-1 values are local indices | **199,787/199,787** across all 471 non-empty functions fall inside `locals + params`; no function exceeds its own local space |
| operand 0 is the destination local | as above, plus every source local has a prior definition (**104,209/104,209**) |

`Ldst = op(src, …)`, each source a local or a constant-pool reference.

### The constant pool — the `0x55` record

`op4`'s operand 1 is not a wasm function index. `sub_31AC164` case 1 bounds-checks it
against a module field and maps it through a table at `+0x38`, built by **`sub_31B32C4`**
from the plugin's `0x55` outer record.

It is a **general constant pool**, not a function table. A sample pool holds
`[0, 1, 2, 1120, 4, 15, 21, 864, 2144, 8, 6, 3, 7, 16, 512, 13, 32, 5, 48, 256, …, -1]`:
only 36 of its 349 entries are function indices; the rest are sizes, offsets and data
addresses. `op4` indexes the function-valued entries; `op37` indexes others.

Verified three ways: the record tiles exactly in all 35 builds; **every one of the 3,775
call sites** resolves to a function whose parameter count equals the call's argument count
(100%); and **every one of the 6,305 `op37` operands** is within pool bounds (100%), which
is what the native check requires.

### Opcodes named

Anchoring on `env.snprintf` — whose `fmt` argument *must* point at a data-segment string —
settled the core set. In `byteVMMain`: `op235 L21, K1` → `op163 L1, L21` →
`op132 L22, L1, K11`, and `L22` is snprintf's `fmt`. `global[1]` = 65536 =
`__memory_base`, and `pool[11] = 16` — exactly the offset of `'%s,%s,%x,%x'`. The second
call resolves identically with `pool[59] = 28` = `'%d,%s,%s'`.

| opcode | meaning | basis |
|---|---|---|
| `op4` | **call** | operand 0 = destination (void → `0xFFFF`), operand 1 = pool index → callee, rest = args |
| `op19` | **return** | frame size keyed off the current function's result field |
| `op132` | **add** | `__memory_base + pool[11]` lands exactly on the format string |
| `op235` | **global.get** | operand is a global index; `global[1]` = `__memory_base` |
| `op163` | **assign** | `x = y` / `x = K` |
| `op204` | **load** (dst, addr, off) | |
| `op44` | **store** (val, addr, off) | `op44 K28=44, L10, K0` stores `','` |
| `op22` / `op37` | **br_if / br** | pool entries resolve to nearby instruction indices, e.g. `K434 → 6575`, a back-edge |
| `op56` | call_indirect? | shares LABEL_8 with `op4` — *inferred* |
| `op32` | unimplemented | error 43 in the decoder, error 58 in the sizer |

Arity is known for **all 54** opcodes from the frame table. The remaining ~43 have shape
but no confirmed operator.

---

# PART III — The host bridge

## 9. How imports resolve

**Proven.**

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
`g_NaviHostABITable` lives in `__bss` — zero on disk, built at run time.

## 10. The names are not in the binary

**Proven.** There is **no plaintext `testFunNN` string anywhere** in the 166 MB image.
Each is XOR'd with an LCG keystream and materialised into a `__bss` scratch buffer at init:

```
k = 134775813 * k + 1                 (mod 2^32)   -- Borland/Turbo Pascal LCG
out_word[j] = blob_word[j] ^ k        -- k advanced BEFORE each word
trailing bytes use successive bytes of the final k
```

Verified byte-exact: blob `0x8CBD2`, seed `0x5DD9481F`, length 9 → `testFun1`. The
obfuscated arithmetic in the initializer
(`(k*0x8088405 ^ 0xFFFFFFFE) + ((k*0x1011080A) | 2) + 1`) is exactly this LCG.

## 11. The registry — 168 entries

`InitFunc_64_0` @`0x31BC994` (`0x1A33C` bytes) builds **168** stack records
`{ void *callback; std::string name }` (32 bytes each). **`sub_2FB4DC0`** — a vector
copy-constructor over 32-byte elements, `+0x00` the callback quadword and `+0x08` a
24-byte `std::string` — copies them into the per-instance fallback registry.

`0x2FBDDE4` is **not** a registrar: it is `__noreturn`, takes no arguments, and guards a
one-time init before a throw — the libc++ `__throw_length_error` shape. Its 168 call sites
are the length-error path of 168 vector/string operations, which is why the count matched
1:1 with entries and briefly looked like per-entry registration.

Entries are segmented by their **store sites**, never by a call: entry *i*'s name blob and
LCG seed both live in `(store[i-1], store[i]]`. 56 names decode directly from seeds in
their own segment; the registry is then **densely ordered by name number** (entry 0 =
`testFun1`, 7 = `testFun8`, 9 = `testFun10`), so wherever the entry count between two
decoded anchors equals the gap in their numbers the intervening names are **forced, not
guessed** — 81 more.

**137 of 168 named. 91 native `__BD_TEXT` handlers, 77 dyld-bound system symbols.**

Two entries (105, 110) genuinely bind the same GOT slot, `object_getClass` — deriving the
record table straight from the binary reproduces the repeat exactly, so it is real
aliasing.

## 12. The capability surface

This is the security-relevant part: **what a downloaded WASM program is allowed to see.**

| range | surface |
|---|---|
| `testFun48–55` | `syscall`, **`_dyld_image_count`**, **`_dyld_get_image_header`**, **`_dyld_get_image_name`**, `_dyld_get_image_vmaddr_slide` |
| `testFun56–67` | mach VM — `vm_region_64`, `vm_read`, `vm_write`, `vm_protect`, `vm_copy`, `vm_remap`, `vm_region_recurse_64`, `mprotect`, `mmap`, `mincore`, `sysctl` |
| `testFun68–95` | filesystem — `open`, `openat`, `read`, `close`, `opendir`, `readdir`, `closedir`, `stat`, `readlink`, `readlinkat`, `symlink`, `symlinkat`, `faccessat`, `fchownat`, `linkat`, `unlinkat`, `fsctl`, `ffsctl`, `creat`, `fcntl`, plus `socket`, `bind`, `getenv`, `getpgid`, `getsid` |
| `testFun96–114` | `mach_host_self`, `mach_thread_self`, `vm_allocate`, `task_info`, `mach_make_memory_entry_64` |
| `testFun115–131` | Objective-C runtime — `objc_getClass`, `objc_getClassList`, `class_getName`, `sel_registerName`, `objc_msgSend`, `class_getInstanceMethod`, `class_getClassMethod`, `class_getMethodImplementation`, `method_getImplementation`, `method_getName`, `class_getSuperclass`, `object_getClass`, `object_isClass` |

Read as a toolkit, this is a complete **runtime-integrity observation surface**:

- **Loaded-image enumeration** — the canonical way to see an injected dylib or any
  third-party library linked into the process.
- **Memory region inspection** — `vm_region_64` with `VM_REGION_BASIC_INFO_64` reveals
  page protections; `vm_read`/`vm_write`/`mprotect` allow reading and modifying process
  memory.
- **Filesystem probing** — `stat`/`faccessat`/`opendir`/`readdir`/`readlink` is exactly
  what a jailbreak-path check needs.
- **Objective-C reflection** — `objc_getClassList` + `class_getName` +
  `method_getImplementation` is how you enumerate loaded classes and detect **method
  swizzling**, the standard tweak mechanism.

**Notably absent: any code-signing API.** No `SecTaskCopyValueForEntitlement`, no
`SecCodeCheckValidity`, no `MISValidate`, nothing entitlement-related. `syscall` is
exposed, so `csops` is reachable indirectly, but there is no evidence of it.

---

# PART IV — Detection

## 13. The named targets live in the config, not the code

**Proven.** `igf.ccf` / `igf_406.ccf` are kind 10, version 2, and decode to numbered check
groups with path lists:

| group | targets |
|---|---|
| 0 | `/Applications/Blackra1n.app`, `/var/stash/Library/Ringtones` |
| 3 | `/Applications/GamePlayer.app`, `GameMaster.app`, `GameMasterPlus.app` |
| 5 | **`/tweak`** |
| 17 *(igf.ccf only)* | JSON directives; one scans `$BUNDLE/Frameworks/UnityFramework.framework/UnityFramework` with `uploadType: 2`, `maxFileCount: 10`, `maxFileSize: 1 GiB`, `maxDepth: 100`, `fileTag: 3` |
| tail | `{1:360, 2:110, 3:2, 4:2, 9:60, 10:10, 11:10}` — timing/limit knobs |

Groups 1–16 are enabled (`3: 1`) but carry no local paths — they are switched on with
their targets supplied elsewhere or server-side.

What this tells us:

- **Jailbreak detection** — Blackra1n is a jailbreak tool; `/var/stash/Library/Ringtones`
  is the classic jailbroken filesystem layout.
- **Tweak detection** — `/tweak` is a tweak directory.
- **Cheat-tool detection** — GamePlayer / GameMaster / GameMasterPlus are well-known
  iOS game cheat apps.
- **App-integrity collection** — group 17 does not *check* the Unity binary, it directs
  the client to **collect and upload** it (`uploadType: 2`, 1 GiB cap). That is how a
  patched or repackaged game binary gets caught, and the judgement is made off-device.

These paths are **server-delivered and changeable without an app update**. That is the
single most important structural fact about this system: the detection target list is
data, not code.

## 14. What the WASM program actually does

**Proven.** `navi_pbc_1185`, from `byteVMMain`: **9 of 22 local functions reachable, 18 of
20 host imports used, 231 call sites, 0 unresolved.**

```
byteVMMain (7282 instrs)
  -> _dyld_image_count()          x5      testFun53
  -> _dyld_get_image_name(i)      x8      testFun55
  -> _dyld_get_image_header(i)    x8      testFun54
  -> vm_region_64(...)            x2      testFun56, flavor 9 = VM_REGION_BASIC_INFO_64
  -> memset x54, snprintf x2, testFun7 x3
  -> func26 x18, func25 x5, func24 x3, func27 x2, func29 x2, func28
     func27 (775)  -> rand x45, srand x3, time x3, memcpy x3, func30 x18
     func26 (132)  -> func31 x22, malloc, free, memcpy
```

The dyld loop, with branches resolved:

```
6579  L21 = _dyld_get_image_name(L16)
6580  L10 = L21                      ; the name pointer
6595  L21 = L10 + 1
6596  L10 = L21                      ; p++
6616  L21 = load(L10, 0)             ; *p
6617  br_if L21 -> 6626 / 6621       ; loop while *p != 0
6584  store 44 (',') at [L10]        ; separator   (pool[28] = 44)
```

It is a **byte-wise string walk**, building a comma-separated record — which is exactly
what the format strings `'%s,%s,%x,%x'` and `'%d,%s,%s'` consume.

**No comparison against any blocklist string appears anywhere in the recovered chain.** No
data-segment string offset other than the two format strings is referenced from it. There
is no predicate. The module carries `/System/Library` and
`UnityFramework.framework/UnityFramework` in its data segment, but I could not show either
is referenced from the image-name def-use chain.

## 15. The report path

**Proven.**

```
walk each image name -> comma-separated record
  -> snprintf(buf, 512, "%s,%s,%x,%x", varargs)
  -> testFun7(category, check_id, buf, len)   -> native 0x02FA16CC
```

Three submission sites, each a distinct check:

| at | category | check id |
|---|---|---|
| 146 | 2001 | 2501030 |
| 177 | 2002 | 2501150 |
| 1329 | 2003 | 2501020 |

The sink:

```c
sub_2FA16CC(category, check_id, payload, len)
{
  if (!payload || len < 1) return;
  <lock>
  if (once != 6) { once = 6; obj = sub_30AC520(0); }   // lazily-created singleton
  *(u32*)(obj + 24) = category;
  *(u32*)(obj + 28) = check_id;
  std::string tmp(payload, len);
  sub_2EAF8DC(obj + 16, &qword_21C3D98, &tmp);         // protobuf string-field setter
  <unlock>
}
```

**It buffers; it does not send.** The record becomes a protobuf message in a locked
singleton.

`sub_2EAF8DC` with descriptor `qword_21C3D98` is the same setter used by
`-[CgpaCheckSdkClient createMsgInfo:withMsgData:]` and `createCommCheckInfo:` — the CGPA
check SDK client, which also has `procMsgHelloRes:` / `procMsgAuthRes:` / `procCheckInfo:`
and shares the protobuf reader `sub_2ED1288`. That is the plausible consumer, but
`sub_2EAF8DC` has ~40 callers and is generic, so **the link is inferred, not traced.**

The module also carries a hex alphabet (`0123456789abcdef`) and a base64 alphabet — payload
encoders, consistent with a collector that serialises records for transmission.

## 16. Assessment — what it actually detects

Separating capability from behaviour, and evidence from inference:

### Injected dylibs — capability proven, decision not local

The dyld image list *is* how you see an injected dylib, and the WASM enumerates it in full
(name + header + slide available). But it ships the whole list rather than matching it.
Accurate statement: **it collects the evidence that reveals injection; the classification
happens downstream.**

### Tweaks — well supported

`/tweak` is named in the config. The bridge exposes the filesystem calls a tweak-path check
needs, and the Objective-C reflection set (`objc_getClassList`, `class_getName`,
`method_getImplementation`) is precisely what detects **method swizzling** — the mechanism
tweaks use. Whether that reflection is exercised by this particular module is **not
established**; it was not reached from `byteVMMain`.

### Jailbreak — well supported

Named artifacts in the config (Blackra1n, `/var/stash/…`), and the matching syscall surface.

### Third-party libraries — implicitly, yes

There is no distinction in the mechanism between "injected dylib" and "any third-party
library". Enumerating every loaded image captures **all** of them — legitimate SDKs,
injected tweaks, debug tooling — and reports the lot. The image name plus header address
is enough to identify any library present in the process.

### Sideloading — weakest of the hypotheses

Two things argue against it being a primary target here: the complete 168-entry bridge
contains **no code-signing API**, and a re-signed IPA is normally caught by exactly those.
Two things leave it open: `syscall` is exposed so `csops` is reachable indirectly, and the
group-17 UnityFramework collection would catch a *patched* binary, which overlaps with
repackaged-IPA sideloading. **Unevidenced, not excluded.**

### The overall design

The shape is: **a scriptable, server-updatable observation engine.** Detection logic is not
compiled into the app. Targets arrive as config; observation programs arrive as WASM; both
are swappable without shipping an app update. The client collects, tags each record with a
category and check id, and buffers it for a protobuf channel. Classification lives
server-side, where it can be changed without the client ever knowing what it is looking
for — which is also why no blocklist appears in the module.

---

# PART V — Confidence, corrections, and gaps

## 17. Evidence table

| claim | status | basis |
|---|---|---|
| CCF layout, field semantics | **proven** | four decompiled reader functions |
| Reader ignores magic and version | **proven** | no instruction reads `0x00`–`0x07` in the consumer path |
| Chained-XOR transform, `KEY = AB BC CD DE` | **proven** | `sub_2FEDD38`; self-consistent across both header halves |
| No disk write on the download path | **proven** | `sub_311C6EC` is a map insert |
| Section-id permutation | **proven** | content + `sub_31AF2A8` dispatch, independently |
| Code-section encoding | **proven** | 576/576 bodies, every byte consumed |
| Arity of all 54 opcodes | **proven** | `sub_31AC164` frame table |
| Type system `t0..t3` | **proven** | 3,775/3,775 call-site type matches |
| flag 1 = local, flag 0 = pool index | **proven** | 199,787/199,787 + 3,775/3,775 |
| Constant pool = `0x55` record | **proven** | tiles 35/35; 3,775/3,775 arity; 6,305/6,305 in bounds |
| Call graph from `byteVMMain` | **proven** | 231 sites, 0 unresolved |
| `op4/19/132/235/163/204/44/22/37` | **proven** | snprintf format-pointer anchor |
| 168-entry bridge, LCG names | **proven** | byte-exact decode; derived table matches transcript 168/168 |
| 137 of 168 names | **56 proven, 81 forced** | forced = entry-count equals number-gap between anchors |
| `testFun53/54/55/56` bindings | **proven** | GOT slots named from the IDA symbol table |
| WASM enumerates all loaded images | **proven** | call graph + def-use |
| WASM contains no local predicate | **proven (negative)** | no blocklist reference in the recovered chain |
| Report path to `0x02FA16CC` | **proven** | decompiled; buffers a protobuf record |
| Records reach `CgpaCheckSdkClient` | **inferred** | shared generic setter, ~40 callers |
| `op56` = call_indirect | **inferred** | shares the LABEL_8 handler |
| `entry+0x10/+0x14` = alignment | **inferred** | holds 38/38 but the reader ignores both |
| `2001…` = category, `2501030…` = check id | **inferred** | positional only |
| Sideloading is a target | **unproven** | no code-signing API in the bridge |
| Navi calls `sub_3160224` | **no evidence** | appears in no traced path |

## 18. Corrections made during the analysis

Recorded because several changed conclusions, and most were mine.

| # | what | how it was caught |
|---|---|---|
| 1 | Chained XOR modelled without the seed — `out[0]`/`out[1]` wrong | an "unidentified 4-byte prefix" wouldn't resolve |
| 2 | That prefix reported as an open question; it is just `0A <varint>` = protobuf field 1 | 35/35 once the seed bug was fixed |
| 3 | `sub_2FEDD38` written off as a red herring; it is the real kind-10 loader | `g_NaviConfig+8` = 8 pins its header length |
| 4 | Operand values misattributed by one when operand 0 is the inline empty result | produced impossible local indices (max 707) |
| 5 | "Operands are not local indices, r = 0.10" — an artefact of #4 | after the fix, 199,787/199,787 |
| 6 | **Constants read as literals; they are constant-pool indices** | snprintf's format pointer didn't land on a string |
| 7 | `op204` called an i64 comparison on shape; it is a **load** | a load and a compare have identical signatures here |
| 8 | `0x2FBDDE4` called "the registrar" | corrected externally, then verified: `__noreturn`, libc++ throw shape |
| 9 | ADRP/ADD scanner fix over-corrected and dropped legitimate references | proper fix is `if rdd == rn: pop(rn) else: pop(rdd)` |
| 10 | Claimed the 105/110 GOT duplicate was a transcription error | deriving from the binary reproduced it — genuine aliasing |
| 11 | "The standard way to detect an injected dylib" overstated a decision never shown | only enumeration was proven |
| 12 | A branch test on `op22` was **non-discriminating** (~97% for every opcode) and discarded | instruction counts large, constants small |

## 19. Open questions

- **What drains the singleton**, and whether it reaches the network. The
  `CgpaCheckSdkClient` link is inferred from a generic setter.
- **`testFun98`** (2 sites in `byteVMMain`) — name not recovered; 31 of 168 entries remain
  unnamed because their decode blocks use variants the scanner does not model.
- **The native handlers** `0x02F9FC04`, `0x02F9FEDC`, `0x02FA0348` (`0x02FA16CC` analysed).
- **Whether any other Navi module carries a local predicate** — only 1185 was traced, and
  35 distinct builds exist.
- **Whether the Objective-C reflection surface is used** by any module — it is exposed but
  unexercised in the traced path.
- **`csops` via raw `syscall`** — would settle the sideloading question.
- Plugin outer record `0xB0`; `.ccf` entry fields `+0x10`/`+0x14`; the download listener
  vtable slot 32.
- **No evidence Navi calls `sub_3160224`** (the `/Library/MobileSubstrate/DynamicLibraries/`
  scan). It appears in no traced path, and the WASM's image walk is a different mechanism.

## 20. Reproducing this

```
ccf.py              container reader, HTML report generator, selfcheck
navi_dis.py         code-section disassembler, call graphs, per-function reports
navi_abi.py         Mach-O reader, arm64 scanner, LCG decoder, callback recovery
navi_abi_records.py transcribed callback records (cross-checked against the derived table)
navi_hostabi.py     resolves the 168-entry bridge
```

```sh
python3 ccf.py                                              # selfcheck
python3 ccf.py 'containers/*.ccf' --html reports/ccf_report.html --extract extracted
python3 navi_dis.py 'extracted/plugin/*.plugin' --stats     # opcode/arity table
python3 navi_dis.py 'extracted/plugin/*.plugin' --report reports/functions
python3 navi_dis.py 'extracted/plugin/navi_pbc_1185.*' --callgraph byteVMMain
python3 navi_hostabi.py                                     # the 168-entry bridge
```

Address mapping for the raw Mach-O: `__TEXT` is file-identity; `__BD_TEXT`, where all
Navi/BD code lives, is `file = vaddr - 0x2B0000`.

Every tool carries a runnable selfcheck; all pass.
