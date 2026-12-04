# TikTok on-device Navi modules — envelope, decode, and the `oec_dyn_sign` signature input

> **Source:** TikTok **v48.0.0** (version_code 480032) on-device Navi modules (metasec
> `sdk_ver v05.03.03-alpha.1-ov-iOS`); native refs from `MusicallyCore` IDA DB `a1577261aa50`
> (= TikTok **v47.9.0**, older). See [docs index · source binaries](README.md).

> Scope: decode + structurally disassemble the three Navi bytecode modules TikTok caches on
> device — the request signer `oec_dyn_sign` (tts/1) and the two mssdk `.dy` tasks `dy_229`
> and `dy_548` — directly from the staged `.m` payloads. Pure offline file/Python work; no IDA,
> no device. Companion to `docs/navi-vm/README.md` (engine/format) and `docs/14-tiktok-sign-ctx.md`
> (the native→Navi ctx boundary). **No PII:** the modules are *code*; no decoded value here is a
> device identifier.

## 0. TL;DR

- **The on-disk `.m` payload IS a plaintext `voice_plugin.plugin` container** (magic `00 90 67 37`).
  There is **no `.ccf` wrapper and no chained-XOR layer** on the `.dy`/`.tts` delivery channel — the
  prior attempt to run `ccf.decode_auto()` (chained XOR) on it was the wrong layer. Feed the payload
  **straight to `ccf.plugin_parse()` / `navi_dis.py`**. **Zero changes to `ccf.py` or `navi_dis.py`
  were needed** (`navi_dis` already short-circuits on `blob[:4] == PLUGIN_MAGIC`).
- All three modules decode cleanly and match `docs/navi-vm/README.md` exactly. For `oec_dyn_sign`:
  **salt `e47a8ab7f193641a` confirmed** in the data section, **SHA-256 init words confirmed** (packed
  as four i64 constant-pool immediates), 9 imports, 19 bodies, pool 234, exports `entry`+`sub0..3`,
  a **12×`rand()` runtime nonce** seeded by `srand(time()^clock())`.
- `entry` disassembles (1851 instrs). Its **ctx-slot read set, widths and program order are recovered
  from the bytecode** and **confirm** the inferred layout in `docs/14` (upgrading those rows from
  "kind CONFIRMED / source INFERRED" to "read-set CONFIRMED by disassembly").
- **1:1 reproduction is still not fully offline**, for two separable reasons (see §6): the exact
  *byte-concatenation* order into SHA-256 needs a frame-memory model (the referenced `navi_vm.py`
  interpreter **is not present in the repo** — it must be built; no device needed), and the
  *slot→value binding* + the per-request *nonce seed* need **one live capture**.

## 1. The on-disk `.m` envelope (how to get to the bytecode)

```
raw .m  (protobuf, plaintext)
  field 5 (oec/tts)  or field 3 (dy_*)  = payload bytes          <-- the module
  a 32-byte len-delim field             = ASCII-hex MD5(payload)  (integrity, verified)
  small varint fields                   = task ids
        |
        v   (NO transform — the bytes are already the plugin)
payload = voice_plugin.plugin
  +0x00  u32  magic         00 90 67 37   (ccf.PLUGIN_MAGIC)
  +0x04  u32  format_word   0x10000000
  +0x08  outer records: [u8 tag][u32 size][size bytes] repeated
         tags seen: 0xA0 descriptors, 0x90, 0x80, 0x55 constant pool,
                    0xB0 per-fn table (undecoded), 0x41 inner program stream
  inner (tag 0x41) : magic 00 67 f9 f5 (PLUGIN_INNER_MAGIC) + records,
                     each XOR'd by a plaintext key byte -> WASM sections
                     (Navi-remapped ids: 11→Type 10→Import 16→Func 9→Table
                      8→Mem 7→Global 6→Export 4→Elem 3→Code 2→Data)
```

Head of every payload: `00 90 67 37 00 00 00 10 a0 31 00 00 …`. Parse: at offset 8, tag `0xA0`,
size `0x31`=49 (`31 00 00 00` LE) — i.e. a 49-byte `0xA0` record whose body begins with the ASCII-hex
MD5 string. This is a **normal plugin**; the `00 90 67 37 / 00 00 00 10` prefix is the plugin
magic + format word, *not* a new obfuscation header.

### Decode recipe (reproducible, no edits to repo tools)

```sh
# payload is already a plugin; give it a .plugin name and point PYTHONPATH at the tools
cp oec_dyn_sign.payload.bin oec_dyn_sign.plugin
PYTHONPATH=tools/navi python3 tools/navi/navi_dis.py oec_dyn_sign.plugin --stats
PYTHONPATH=tools/navi python3 tools/navi/navi_dis.py oec_dyn_sign.plugin --func 3   # entry
```

```python
# or in-process
import ccf, navi_dis as nd
blob = open("oec_dyn_sign.payload.bin","rb").read()
assert blob[:4] == ccf.PLUGIN_MAGIC            # 00 90 67 37  -> no ccf/XOR needed
rec = ccf.plugin_parse(blob)                   # outer+inner records
m   = nd.parse_module(blob)                    # stock WASM sections
pool= nd.const_pool(blob)                      # 0x55 constant pool
bodies = nd.code_bodies(blob)                  # one Code body per function
```

> Why the prior run stalled: `ccf.decode_auto(payload)` returned `(0, None, body)` because it applied
> the `.ccf` *entry-data* chained-XOR to bytes that are **not** `.ccf` entry data. The `.ccf` magic
> `0xDEAD0CCF` and inner `0xDEADBEEF` never appear because this channel ships the plugin **already
> de-obfuscated** inside the protobuf — the XOR/`.ccf` stage only exists for the MLBB `.ccf` download
> path.

## 2. `oec_dyn_sign` (tts/1) — decode result

| property | value | evidence |
|---|---|---|
| container | plugin, inner v1, `plugin_parse` error = None | §1 |
| imports (9) | `env.calloc, env.free, env.rand, env.srand, env.time, env.clock, wasi…__wasi_proc_exit, env.memcpy, env.memset` | Import section |
| bodies | 19 | Code section tiles exactly |
| constant pool | 234 entries | `0x55` record |
| exports | `entry`, `sub0..3`, `exit`, `_initialize`, `__cxa_atexit`, `__wasm_apply_data_relocs`, `_` (global) | Export section |
| `entry` | wasm func 12 = **body 3**, sig `(i64) → i64`, **1851 instrs**, frame 6794 slots | §3 |
| salt | **`e47a8ab7f193641a`** at data-section offset 55 (string literal @49) | Data section |
| SHA-256 init words | **present**, as four i64 pool immediates: `0xbb67ae85_6a09e667`, `0xa54ff53a_3c6ef372`, `0x9b05688c_510e527f`, `0x5be0cd19_1f83d9ab` = the 8 standard words, LE-paired | const pool |
| nonce | `env.time` → `env.clock` → `env.srand` (instrs 17/18/21), then **exactly 12 `env.rand()`** | call trace |
| SHA round constants `K[64]` | **not** found as plain LE/BE or immediates (computed in the compression body or stored XOR-obfuscated in the 1904-byte data blob) | OPEN, minor |

`sub0..3` are 3-instruction accessors (`global.get` + load) returning VM memory-layout globals
(stack pointer / memory base) — they let the **host translate the result pointer** `entry` returns
into VM linear memory; they carry no signature content. Hash helpers are the mid-size bodies
`func13 (339)`, `func14 (178)`, `func15 (54)`, `func16 (49)`, `func17 (43)` (SHA state/compression +
finalize), invoked from `entry`.

## 3. `entry` — recovered signature input (ctx reads)

`entry(r0 = ctx*)`; local **L0 = the ctx pointer** and every ctx field is read **directly off L0**
(no spill), via the load-family opcodes (operand shape `(addr, offset)`; result type is the
descriptor type, which the disassembler proves 100%):

- **op150 → i64** = pointer / i64 slot load
- **op142 → i32** = u32 (length / scalar) load
- **op172 → i32** = narrow (u16) load   ·   **op204 → i32** = i32 load   ·   **op187** = the initial zero/NULL test on ctx+0

**Ctx-slot read set recovered from the bytecode** (confirms `docs/14` §4):

| ctx offset | opcode | width | `docs/14` role |
|---|---|---|---|
| `+0x00` (0) | op187 then op150 | ptr | buffer #0 base (URL path+query, inferred) |
| `+0x08` (8) | op142 | u32 | len #0 |
| `+0x10` (16) | op150 | ptr | buffer #1 (body-stub `md5Hex(body)`, inferred) |
| `+0x18` (24) | op142 | u32 | len #1 |
| `+0x20` (32) | op150 | ptr | buffer #2 |
| `+0x28` (40) | op142 | u32 | len #2 |
| `+0x30` (48) | op150 | ptr | buffer #3 |
| `+0x38` (56) | op142 | u32 | len #3 |
| `+0x50` (80) | op150 | ptr | buffer #4 |
| `+0x58` (88) | op142 | u32 | len #4 |
| `+0x60` (96) | op150 | ptr | buffer #5 (length taken from the u16 @`+0x68`) |
| `+0x68` (104) | op172 | u16 | small scalar (param-count/version) |
| `+0x6A` (106) | op204 | i32 | small scalar |
| `+0x70` (112) | op150 | ptr | buffer #6 |
| `+0x78` (120) | op142 | u32 | len #6 |
| `+0x80` (128) | op150 | i64 | **unix timestamp (seconds)** |
| `+0x88` (136) | op142 | u32 | **aid / app-id (or flags)** |

Offsets `+0x40` (64) and `+0x48` (72) are **never read** — a declared-but-unused slot (or a pair
this program does not hash). So `entry` consumes **7 ptr/len string buffers** (`0x00, 0x10, 0x20,
0x30, 0x50, 0x60, 0x70`), **two small scalars** (`0x68` u16, `0x6A` i32), a **timestamp** i64
(`0x80`) and a **u32** (`0x88`).

**Ctx-read program order** (first touch of each slot, by instruction index):

```
0x00(ptr) → 0x80(ts) → 0x10(ptr) → 0x08(len) → 0x20(ptr) → 0x18(len) → 0x30(ptr)
→ 0x38(len) → 0x68(u16) → 0x78(len) → 0x70(ptr) → [re-reads 0x18,0x28,0x08] → 0x88(aid)
→ 0x50(ptr) → 0x58(len) → 0x60(ptr) → … → 0x6A(i32)
```

**Algorithm skeleton recovered** (`entry` body + helper calls, program order):

1. prologue: allocate frame; **seed the nonce** — `srand(time() ^ clock())`.
2. `calloc` working buffers; read the ctx ptr/len slots above.
3. assemble the hash input by **`memcpy`-concatenating ctx buffers** into a calloc'd buffer
   (7 `memcpy` sites: instrs 177, 184, 308, 332, 389, 1697, 1825) interleaved with the helper
   calls `func13`/`func14` (SHA state/absorb) and the **12 `rand()`** that build the embedded nonce.
4. `func15`/`func16`/`func17` finalize; `entry` returns a pointer to the **16-byte** result
   (the first 128 bits of the SHA-256 digest; `sub0..3` expose the memory layout so the host reads it).

The input bytes hashed are therefore: **the concatenation of the ctx ptr/len buffers (in the order
step 3 memcpys them) + the 12-word runtime nonce + the embedded salt `e47a8ab7f193641a`**, run
through SHA-256.

## 4. `dy_229` — whitebox transform (decode result)

| property | value |
|---|---|
| container | plugin, inner v1, decodes clean |
| imports (4) | `env.malloc, env.calloc, wasi…__wasi_proc_exit, env.memcpy` |
| bodies | 15 · constant pool **208** · data blob 536 B |
| exports | `entry` (wasm 7 = body 3, `(i64,i64,i64,i64)→i64`, 86 instrs — a trampoline) → **body 4 (wasm 8), 8798 instrs** = the real transform |
| table | **120 distinct 32-bit constants** in the pool (`0x594f6f57, 0xe17f3d8b, …`) — ⚠ these are **ARX round constants**, not an S-box; the 536-byte data blob is **all-zeros** (BSS scratch). No AES/SHA/MD5/SM3 structure. |

⚠ **Corrected by [`docs/19`](19-tiktok-dy229-whitebox.md).** `dy_229` is **not** a whitebox / S-box / 204-entry table
— it is a **custom, unkeyed 160-bit ARX content hash** (SHA-1/RIPEMD-160 class, custom IV + ~102 round
constants), byte-exact reimplemented in `tools/signing/dy_229.{cpp,h}`. The "S-box/204-table" wording here
is the early (wrong) guess; see docs/19 for the real transform.

## 5. `dy_548` — digest helper (⚠ NOT the `/ri/report` builder — decode result)

> ⚠ **Corrected by [`docs/18`](18-tiktok-dy548-riskreport.md).** Executing `dy_548` showed it is a
> **digest helper** (dy_229 family), not a protobuf builder — the `/ri/report` body is assembled in
> **native** mssdk code. The "risk-report builder" label below is the early guess.

| property | value |
|---|---|
| container | plugin, inner v1, decodes clean |
| imports (5) | `env.malloc, env.calloc, wasi…__wasi_proc_exit, env.memset, env.memcpy` |
| bodies | 22 · constant pool **915** · data blob 840 B |
| exports | `entry` (wasm 8 = body 3, `(i64,i64,i64,i64)→i64`, 2-instr trampoline) → **body 10 (wasm 15), 11011 instrs** = the collector/builder |
| field tags | **468 small ints `<4096`** in the pool (protobuf field numbers) — consistent with the README's "912 field tags" / `pool915`; strings are LCG/obfuscated (only `'F:7$A'` survives as printable) |

Matches README: gathers device/risk signals and builds+posts the `/ri/report` payload — the VM side
of the detection→report path. (Identity cross-checked against the `.t` descriptor: dy/548 →
`/ri/report`.)

## 6. What remains for byte-exact (1:1) reproduction

**Now known from the bytecode alone (no device, no capture):**

- the full de-obfuscation/decode path (§1) — fully offline and reproducible;
- the signer **algorithm**: SHA-256 (init words + salt confirmed), 16-byte output, 12-word
  `rand`/`srand(time^clock)` nonce, helper-function decomposition;
- the **ctx-slot schema** `entry` reads: exact offsets, widths and read order (§3).

**Still required for a 1:1 signature — two separable gaps:**

> ⚠ **Updated — item 1 is now CLOSED.** `navi_vm.py` now exists (`tools/navi/navi_vm.py`, docs/20) and
> running the module **confirmed** the real recipe: the SHA-256 input is **TLV-framed** (not a flat
> concat), and the signer does **SHA-256 ×2 → RC4 (key = `SHA256(header)[2:18]`) → XOR-whitening → a
> 120-byte blob** (the returned "16 bytes" is a `{status,len,blob_ptr}` descriptor, not the signature).
> Signer + `dy_229` are byte-exact reimplemented in `tools/signing/`. See docs/17 + docs/20.

1. ~~Exact byte-concatenation order into SHA-256~~ — **CLOSED** (static, no device): recovered by
   executing `navi_vm.py` on the module.
2. **Slot→value binding + per-request nonce (needs ONE live capture).**
   - **Values**: the native→ctx-slot binding (which request field lands at which offset, and any
     per-slot transform) lives behind the Rust `+0x68` vtable feed documented in `docs/14` §2 and is
     not statically resolvable in `MusicallyCore`. One dump of `r0` (the ctx struct) at `entry` for a
     single signed request fixes this request-independent binding permanently.
   - **Nonce**: the 12-word nonce is `srand(time()^clock())`-seeded, so the 16-byte output is
     **non-deterministic per call**. To *reproduce a captured* signature you must also capture that
     request's seed (or the nonce bytes the header carries); to *mint new* valid signatures you simply
     let `rand` run (the server verifies against the embedded nonce).

**One capture closes it:** hook the `*(svc+0x28)->vtable[+0x68]` feed (log name→value) **and** dump
`r0` at the Navi `entry` for one signed request (per `docs/14` §6). With that binding + a built
`navi_vm.py` (now present), the signer reproduces fully offline; validate by re-signing the captured
request and byte-comparing the **120-byte output blob**.

## 7. Verification commands (all run clean, repo tools unmodified)

```sh
# container / sections / imports / exports / salt / SHA init words
PYTHONPATH=tools/navi python3 -c "import ccf,navi_dis as nd; \
b=open('oec_dyn_sign.payload.bin','rb').read(); print(ccf.plugin_parse(b)['error']); \
print([f'{a}.{x}' for a,x,k,t in nd.parse_module(b)['imports']])"
PYTHONPATH=tools/navi python3 tools/navi/navi_dis.py oec_dyn_sign.plugin --func 3 | head   # entry
PYTHONPATH=tools/navi python3 tools/navi/navi_dis.py dy_229.plugin   --stats
PYTHONPATH=tools/navi python3 tools/navi/navi_dis.py dy_548.plugin   --stats
```
