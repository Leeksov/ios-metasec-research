# TikTok metasec Navi module `dy_548` — executed in the Navi interpreter

> **Source:** TikTok on-device Navi module `dy_548` (on-device TikTok **v48.0.0** (version_code 480032; IDA `MusicallyCore` binary = older v47.9.0), metasec
> `sdk_ver v05.03.03-alpha.1-ov-iOS`); native refs from `MusicallyCore` (IDA DB `a1577261aa50`).
> See [docs index · source binaries](README.md).

> Scope: full offline reverse of the mssdk `.dy` task **`dy_548`** directly from its staged bytecode,
> now **executed end-to-end in the Navi interpreter** (`navi_vm.py`) rather than only statically
> inferred. Pure offline: interpreter + staged plaintext payload, no IDA, no device. Companion to
> `docs/15-tiktok-navi-modules.md` (decode recipe), `docs/20-navi-vm-interpreter.md` (VM/opcode model),
> `docs/19-tiktok-dy229-whitebox.md` (the sibling digest module) and `docs/13-tiktok-control-plane.md`
> (the `/ri/report` endpoint). **No PII:** the module is *code*; every input used below is a synthetic
> test buffer (`0xA0..`, `0xB0..`), never a device value. No raw bytecode blob is reproduced here.

## 0. TL;DR — the headline correction (now CONFIRMED BY EXECUTION)

Running `dy_548` in the interpreter **refutes the earlier inference that `func15` is a protobuf
`/ri/report` body builder.** The two load-bearing claims of the previous draft are false under
execution:

- **`func15` makes no allocations and emits no protobuf.** `func15` (body10, 11 011 instrs) contains
  **zero calls** — no `op4`, no `op56`, no `malloc`/`memset`/`memcpy`. It reads **eight `u32` words
  (a 32-byte / 256-bit block) at `L0`**, transforms them in place, and writes them back (`idx 387-417`:
  load→mix→store `[L0+0,4,…,28]`; `idx 704-718`: a permuted re-read). Its opcode histogram is the
  **ARX signature** — `op91 and`×1989, `op132 add`×1554, `op21 xor`×1442, `op159 or`×750,
  `op136 rotl`×442, `op192 shr_u`×462, `op202 shl`×449 — i.e. a **custom 256-bit ARX block transform**
  (same *class* as `dy_229`'s ARX-160, `docs/19`), **not** a tag/length serializer.
- **`func15` is never reached from `entry`.** There is no `op4` edge to `wasm15` anywhere in the
  module, and `func9`'s `call_indirect` dispatcher only ever computes table indices **{3, 6, 7, 8}**
  (never **4** = `func15`) across every input tested (buffer lengths 0/1/16/32/64/100/8/256). `func15`
  is **dead on the `entry` path** — it is invoked by native code, not by this module's own control flow.

What the module **actually** does on the `entry` path is produce an **18-byte digest/fold tag** of its
two `(ptr,len)` input buffers — **structurally identical to `dy_229`** (`docs/19`): both read ctx
offsets `+0x10/+0x18` and `+0x70/+0x78`, both `malloc(18)`, both return a two-part folded tag. So the
`dy_548` **Navi module is a digest/transform helper in the `dy_229` family, not the `/ri/report`
protobuf serializer.** The `/ri/report` protobuf is assembled in **native** code; this module supplies
an integrity digest (and carries `func15` as an ARX primitive for native use).

**Consequently there is no protobuf field map to recover from this module, and the previous §5
"~102 candidate (field,wire) / ~69 field numbers" table is withdrawn** (it was constant-frequency
noise, as that section already cautioned). No field numbers are fabricated here.

## 1. Decode — confirmed (unchanged; matches `docs/15`)

Payload `dy_548.payload.bin` (117 026 B) is a plaintext `voice_plugin.plugin`. Fed straight to
`navi_dis.py`; zero tool edits. **22 bodies · const pool 915 · data segment 840 B · 5 libc-only
imports** (`malloc`, `calloc`, `__wasi_proc_exit`, `memset`, `memcpy`) · exports
`entry, sub0..3, exit, _initialize, __cxa_atexit, __wasm_apply_data_relocs`. `entry` = body3
(2-instr trampoline), `func9` = body4 (1019 instrs), `func15` = body10 (11 011 instrs). All verified
by `NaviModule`. Data strings: only `F:7$A`@124 (obfuscated pool). The element segment is
`(tbl=0, op=0x23 global.get, base=globals[3], funcs=[9,12,14,15,5,10,11,13])`; the table type declares
**8 slots** (`('funcref', 8, …)`).

## 2. I/O ABI and the REAL call structure (CONFIRMED BY EXECUTION)

```
entry(L0, L1=ctx, L2=out_ptrA, L3=out_ptrB)         body3   op4 -> func9 (pool[150]=wasm9); returns func9's ptr
  func9 reads ONLY ctx +0x10 ptr/+0x18 u32 len  and  +0x70 ptr/+0x78 u32 len   (load-scan: offsets {16,24,112,120})
  func9 malloc(18) (table idx 6), then dispatches the two buffers through:
      op56 idx 7 -> body6 (wasm11)   and   op56 idx 8 -> body8 (wasm13)
  body6 / body8  --op4-->  body7 (wasm12)         the control-flow-flattened per-field driver
  body7  --op56 idx 3-->  body9 (wasm14) x3       the field encoder (memset 72-byte temp; memcpy value; 01; 8 zero bytes)
  body7 also calls env.memset directly; body9 calls env.memcpy x3
  func9 returns a ptr to the 18-byte malloc'd tag; writes {len=18}->[L2], {1}->[L3]

func15 (body10)   256-bit ARX block transform, 8x u32 in place at L0, secondary input [L1+0].
                  ZERO calls.  NOT on the entry path (never dispatched; no op4 edge).  Native-invoked / dead here.
sub0..3 (body13-16)  3-instr memory-layout accessors (expose VM layout to the host; same idiom as oec/dy_229).
```

Executed call graph (trace, synthetic 2×16-byte ctx):
`entry → func9 → {malloc, body6→body7→(memset, body9×3), body8→body7→(memset, body9×3)}`.
Bodies exercised: **{3,4,5,6,7,8,9}** — **never 10 (`func15`)**. Output buffer = `malloc(18)`; the only
allocation in the whole run.

### The `op56` / `call_indirect` convention — PINNED (this was the step-24 blocker)

The prior run "diverged at step 24" because the repo VM resolves `call_indirect` as
`idx = operand[-1]`, `table = elem[literal_base + i]`. **Both are wrong**, and `oec_dyn_sign` never
actually executes an `op56` at runtime (0 sites hit), so the repo handler was never execution-validated.
The correct convention, pinned from `dy_548`'s own dispatch (and self-consistent across all five
`func9` sites + all `body7`/`body9` sites):

- **`op56` shares the `op4` LABEL_8 shape:** `operand[0] = result` (void when `0xFFFF`),
  **`operand[1] = table index`**, **`operand[2:] = arguments`**.
- **The table is offset by the element segment's `global.get` base**, i.e. `globals[3] = 1`, so slot→func is
  `{1:func9, 2:func12, 3:func14, 4:func15, 5:wasm5, 6:malloc(wasm10), 7:body6, 8:body8}`.

With this, every `func9` site resolves in-range and sensibly: `idx22 → 6 (malloc)`,
`idx751 → 7 (body6)`, `idx757 → 8 (body8)`; `body7 → 3 (body9)`. Under the old
`idx=operand[-1]` the index was the pool constant `18` (out of range) → the step-24 divergence. (The
blocker was the ABI of `call_indirect`, **not** the four arithmetic opcodes.)

## 3. Host-ABI call map — still EMPTY (CONFIRMED, unchanged)

No `env.testFunNN` bridge, no `_dyld_*`/`sysctl`/network/syscall. External surface is exactly
`{malloc, calloc, memset, memcpy}` (+ an `__wasi_proc_exit` abort stub). All `call_indirect` targets are
local functions. Device/jailbreak/integrity signals are collected natively and handed in as the two
opaque `(ptr,len)` ctx buffers; this module only reduces them.

## 4. The four dy_548-only opcodes — what was pinned, and what could not be

All four are **`FRAME_32` value-producing ALU ops** (3-operand `dst = a OP b`), the same frame class as
`add/sub/xor/and/or/shl/shr_u` and the bool-compares `op176/op252` — *not* branches. (`op77`/`op106`
do **not** occur in `func9` or `func15`; they live in `body7`/`body9`. `op68` occurs in `body9`×2 and
`func15`×3; `op12` in `func15`×45.)

| opcode | status | semantics | evidence |
|---|---|---|---|
| **`op12`** | **PINNED** | **`shr_s`** (arithmetic, sign-propagating shift right, i32/i64 by operand type) | `op192` is already `shr_u`, so `op12` must be the distinct arithmetic variant. All 45 `func15` uses are the sign-broadcast MBA idiom `op12(x, 31)` → `op91 & C` → `op21 ^` (i.e. `x>>31` = `0` or `0xFFFFFFFF`, used as a conditional mask). |
| **`op126`** | **PINNED** (compare-branch) | **`le_u`** (unsigned `≤`) | `body7`'s CFF dispatcher: `pc109 state=[L3+8]; pc110 L6=state-2; pc112 op126(L6,7)→switch(113):recompute(115)`. The `op178` switch has 8 case targets; the guard is `(state-2) ≤u 7`. With `le_u` `body7` terminates deterministically; the previous `==` guess kept it in the recompute path forever (the observed infinite loop). |
| **`op68`** | **NOT pinnable here** | value op; best guess `shr_u` or `lt_u→bool` | Args `op68(x, 64)`, `op68(x, 4)`, `op68(x, 151)`; result feeds `op70 select` (e.g. `L15 = op68(L19,64) ? 23 : 85`). It only materially drives **`func15`**'s register-CFF — which is never executed in-module — so no reachable output depends on it (all 336 candidate combos below gave byte-identical results). |
| **`op77`** | **NOT pinnable here** | value op; best guess `shl` or `mul` | Appears only in `body7`/`body9` number-format blocks as `op77(x, 3)` after two `op184 udiv`s, then `+const`. For every tested ctx the input to `op77` is `0`, so the 18-byte output is invariant under its identity. |
| **`op106`** | **NOT pinnable here** | value op; best guess `and` (mask) | `body7`/`body9`, feeds `op70 select` (e.g. `op106(L27, 1755)` then `select`). No reachable output depends on it. |

**Oracle sweep:** fixing `op12=shr_s`, `op126=le_u`, and sweeping `op77 × op68 × op106` over
`{shl, shr_u, shr_s, mul, rem_u, div_u} × {shl, shr_u, shr_s, and, or, lt_u, ne, eq} × {and, or, xor,
add, rem_u, div_u}` (336 combos) — **every combo completed with the identical 18-byte output and none
reached `func15`.** So `op68/op77/op106` are genuinely un-pinnable from execution of this module: the
only consumer that would discriminate them (`func15`) is unreachable, and its register-CFF additionally
depends on several still-INFERRED compare-branch predicates (`op55`×45, `op152`×49, `op20`×17,
`op158`×4, `op122`, `op234`) and a native-supplied `(L0 state-block, L1)` input ABI, so it cannot be
driven to termination from inside this module either. **No field numbers are invented to paper over
this** (per the task rule).

## 5. The `/ri/report` schema — resolved: this module emits no protobuf (CONFIRMED)

Executing `entry` on a two-`(ptr,len)`-buffer ctx (synthetic bytes), for buffer sizes 0/1/16/32/64/
100-7/8-53/256, always yields:

- a single `malloc(18)` output buffer, returned by `entry`;
- `[L2] = 18` (length), `[L3] = 1`;
- an **18-byte tag = two 9-byte folds**, one per input buffer. For large inputs the fold carries raw
  bytes drawn from each buffer (e.g. `la=lb=256` → `5e5f606162636465 00 | f23f40414243 4445 00`); for
  small inputs the extracted window runs past the buffer so the field is mostly zero. `body9` builds
  each field in a 72-byte stack temp (`memset 72` → `memcpy value` → `memcpy 01` → `memcpy 8 zero
  bytes`) which `body7` folds — i.e. a **digest/reduce**, not an append-serialize.

There are **no protobuf tag bytes, no length-delimited records, and no growing output buffer** anywhere
on the reachable path. The `/ri/report` **protobuf is therefore assembled in native code**, consistent
with `docs/13`/`docs/15` placing the endpoint there and with `docs/19` showing the sibling `dy_229`
Navi module is likewise a **content-digest producer feeding the signer**, not the serializer itself.

**Honest status:** the *existence* of a `/ri/report` endpoint is from `docs/13`; what execution proves
is that **the `dy_548` Navi module's job is a buffer digest + an (unreached) ARX transform, so the
protobuf field map is not in this module to recover.** The earlier INFERRED ~102-candidate table is
withdrawn, not replaced with a "confirmed" one, because a confirmed protobuf schema does not exist here.

## 6. Serialization & crypto (CORRECTED)

- `func15` **is** a crypto-class primitive: a **custom 256-bit ARX block transform** (add/and/xor/or/
  rotl/shift dominate; 8×`u32` state). The previous "no crypto, only LCG/XOR obfuscation" claim is
  corrected — there is no *standard* crypto (no MD5/SHA/SM3/CRC init words or round constants in the
  pool), but `func15` is a bona-fide custom ARX hash/cipher primitive, the same *class* as `dy_229`'s
  ARX-160. It is simply **not executed by `entry`**.
- The reachable path applies **no signing/encryption**: it folds the two input buffers into an 18-byte
  tag. Transport protection remains native (`oec_dyn_sign` X-Argus/X-Gorgon over the whole request).

## 7. The `navi_vm.py` patch (the scratch copy `navi_vm_d548.py` carries these; the repo copy was NOT edited)

Only three semantic changes are needed to run `dy_548` deterministically (plus the opcode table). As a
unified diff against the repo `tools/navi/navi_vm.py`:

```diff
@@ NaviModule.__init__  (elem table: honor the element segment's global.get base) @@
-        self.elem = {}
-        for tbl, op, base, funcs in self.m["elements"]:
-            for i, w in enumerate(funcs):
-                self.elem[base + i] = w
+        self.elem = {}
+        self.elem_g = {}                       # global.get-resolved base (the correct one)
+        gvals = [t[3] or 0 for t in self.m["globals"]]
+        for tbl, op, base, funcs in self.m["elements"]:
+            gbase = gvals[base] if op == 0x23 else base   # op 0x23 = global.get
+            for i, w in enumerate(funcs):
+                self.elem[base + i] = w
+                self.elem_g[gbase + i] = w

@@ NaviVM._exec  op56 (call_indirect): index = operand[1], args = operand[2:], via elem_g @@
-        if op == 56:                                    # call_indirect
-            idx = v(regs, ops[-1])
-            callee = self.mod.elem.get(idx)
-            if callee is None:
-                raise VMError(f"call_indirect: no elem entry {idx}")
-            args = [v(regs, o) for o in ops[1:-1]]
+        if op == 56:                                    # call_indirect  (LABEL_8 shape, like op4)
+            idx = v(regs, ops[1])                        # operand[1] = TABLE INDEX
+            callee = self.mod.elem_g.get(idx)            # table offset = element seg global.get base
+            if callee is None:
+                raise VMError(f"call_indirect: no elem entry idx={idx}")
+            args = [v(regs, o) for o in ops[2:]]         # operand[2:] = arguments

@@ _BIN  (op12 = arithmetic shift right; distinct from op192 = shr_u) @@
     192: lambda a, b, m: (a >> (b & (63 if m == MASK64 else 31))),      # shr_u
+    12:  _sar,                                                           # shr_s  (PINNED)
-    12:  lambda a, b, m: (a >> (b & (63 if m == MASK64 else 31))),      # shr (guess)  <-- remove
     # op68/op77/op106 remain provisional (see docs/18 §4 -- not pinnable from this module)

@@ _CMPBR  (op126 = unsigned <= ; was == ) @@
-    126: lambda a, b: a == b,    # INFERRED
+    126: lambda a, b: a <= b,    # le_u  (PINNED: body7 dispatcher; makes body7 terminate)
```
where `_sar(a,b,m)` is the sign-propagating right shift (sign-extend `a` to the operand width, shift,
re-mask). `oec_dyn_sign` still reproduces its 120-byte blob byte-for-byte under these changes (its
`op56`/`op126` are off its path), so the patch is non-regressing.

## 8. CONFIRMED / INFERRED / OPEN (post-execution)

**CONFIRMED (by execution, this module):**
- Decode (pool 915, 22 bodies, 840-B data, 5 libc-only imports) — unchanged.
- `op56` convention: `operand[1]` = table index, `operand[2:]` = args, table offset = element-segment
  `global.get` base (`globals[3]=1`) → `func15` = slot 4, `memcpy`=slot 3, `malloc`=slot 6.
- Executed call graph `entry→func9→{malloc, body6/body8→body7→(memset, body9×3)}`; output = one
  `malloc(18)` 18-byte fold tag of the two input buffers; `func15` **never reached** for any tested
  input.
- `func15` = a **256-bit ARX block transform, zero calls, in-place on 8×u32 at L0** — a crypto
  primitive, **not** a protobuf builder; **unreachable from `entry`** (native-invoked/dead here).
- `op12 = shr_s`, `op126 = le_u` pinned.
- No host queries; external surface `{malloc,calloc,memset,memcpy}` only.

**INFERRED:**
- `dy_548` Navi module = a **buffer-digest helper in the `dy_229` family** (same ctx offsets, same
  `malloc(18)` two-part fold), feeding a native stage; the `/ri/report` protobuf is built natively.
- `op68 / op77 / op106` identities (best guesses: `op68`≈`shr_u`/`lt_u`, `op77`≈`shl`/`mul`,
  `op106`≈`and`) — un-pinnable because no reachable output depends on them.

**OPEN (needs native code or one capture — not recoverable from this module alone):**
- The actual `/ri/report` protobuf field map (lives in native mssdk code, not in this Navi module).
- `func15`'s exact ARX wiring and its `(L0,L1)` native input ABI, and byte-pinning `op68/op77/op106`
  — all require driving `func15` from the native caller that this module never exercises.
- Decoding the 840-B obfuscated string pool (in-VM keystream).

## 9. Reproduction (interpreter run, scratch copy)

```sh
S=<scratchpad>
# navi_vm_d548.py = a COPY of tools/navi/navi_vm.py with the §7 patch (repo copy untouched)
PYTHONPATH=tools/navi:$S python3 - <<'PY'
import navi_vm_d548 as V
blob=open("$S/run/dy_548.payload.bin","rb").read()
vm=V.NaviVM(blob, rand_seed=0x01020304, time=1700000000, clock=0)
pa=vm._alloc(16); vm.mem[pa:pa+16]=bytes(0xA0+(i&0xF) for i in range(16))
pb=vm._alloc(16); vm.mem[pb:pb+16]=bytes(0xB0+(i&0xF) for i in range(16))
ctx=vm._alloc(512)
vm.store(ctx+0x10,8,pa); vm.store(ctx+0x18,4,16)
vm.store(ctx+0x70,8,pb); vm.store(ctx+0x78,4,16)
o2=vm._alloc(64); o3=vm._alloc(64)
ret=vm.run("entry",[0,ctx,o2,o3])
print("ret",hex(ret),"len",vm.load(o2,4),"tag",vm.read_bytes(ret,18).hex())
print("func15 reached:", vm._body_hits.get(10,0))   # -> 0
PY
```
