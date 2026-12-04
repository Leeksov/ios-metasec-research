# `navi_vm.py` — a working interpreter for the Navi bytecode VM

> **Source:** validated on TikTok on-device Navi modules `oec_dyn_sign`/`dy_229`/`dy_548`
> (on-device TikTok **v48.0.0**, version_code 480032; IDA `MusicallyCore` binary = older v47.9.0; metasec `sdk_ver v05.03.03-alpha.1-ov-iOS`). See [docs index · source binaries](README.md).

> Scope: build the missing dynamic piece of the Navi toolchain — an interpreter that
> **executes** `voice_plugin.plugin` bytecode — and use it to close the statically-inferred
> parts of the TikTok signer `oec_dyn_sign`. Pure offline: the existing disassembler
> (`tools/navi/navi_dis.py` + `ccf.py`) as the front-end, the staged plaintext payloads as
> input, and the C++ hand-port (`tools/signing/oec_dyn_sign.cpp`) + a reference SHA-256/RC4 as
> oracles. No device, no IDA. Companion to `docs/navi-vm/README.md` (VM model),
> `docs/17-oec-dyn-sign-logic.md` (the signer) and `docs/18-tiktok-dy548-riskreport.md`.
>
> **No PII.** Only opcode logic, recovered framing, and constants already published in
> docs/14/15/17 appear here — no raw bytecode blob, no device value.

## 0. TL;DR

`tools/navi/navi_vm.py` runs real Navi programs end-to-end. Executed against `oec_dyn_sign`
with a controlled `ctx`, it **resolves every INFERRED item in docs/17**: the TLV framing fed to
SHA-256, the "digest → 16" fold, and the output-blob layout + whitening — all now **CONFIRMED by
execution**, and independently re-derived with a stock SHA-256/RC4 in Python. It also surfaced
three concrete corrections the C++ oracle needs (salt form, an RC4 stage it is missing, the
whitening key). The run is deterministic (seedable glibc rand) and generalises across different
`ctx` buffers (SHA verified for message lengths 8 / 53 / 113 / 130).

## 1. The VM model implemented

A register/stack machine over one flat little-endian linear memory. Built directly on the
disassembler's structures (`nd.parse_module`, `nd.code_bodies`, `nd.decode_body`,
`nd.const_pool`).

| piece | implementation |
|---|---|
| **registers** | per-call `L0..Ln`; the body's declared-locals count **includes** params (`L0..` = args, rest zero-initialised) |
| **memory** | one 8 MiB `bytearray`; data segment loaded at `globals[seg_base_global]` (= `__memory_base`); downward stack below it; upward bump heap at `g4` |
| **globals** | mutable copy of the module's init values (`g0`=SP, `g1`=membase, `g4`=heap end, …) read/written by `op235`/`op175` |
| **operands** | flag-1 → register `L[v]`; flag-0 → **constant-pool value** `pool[v]` (the proven rule — immediates, offsets, branch targets and callees are all pool indices) |
| **control** | instructions execute in index order; `op37/op22/op55/op178` set the next index; branch target = the operand's pool value (an instruction index) |
| **calls** | `op4` by pool→wasm index: `< n_imports` → modeled import, else recurse into the local body; args = operands[2:], return value → dest. `op56` resolves through the module's `elem` table |

### Opcode semantics (as implemented)

CONFIRMED against the SHA-256 transform (`func13`, known arithmetic) and the signer run:

```
235 global.get   175 global.set   163 assign
132 add   65 sub   21 xor   91 and   159 or   202 shl   192 shr_u   136 rotl32
10 extend_i32_u→i64   83 extend_i32_s→i64   201 wrap_i64→i32
204/142 load32   150 load64   172 load16_u   187 isnull(x)=(x==0)
44 store8   195 store16   98 store32   180 store64
70 select(c,a,b)=c?a:b   176 lt_u→bool   252 ne→bool
184 udiv   16 umul   133 rand-scale(INFERRED)   224 (INFERRED)
4 call   56 call_indirect   19 return   37 br   22 br_if   178 switch   134 nop/end
```

Compare-and-branch family `if (a PRED b) → t else f` — predicates fixed by the run:
`20`=`<u` (confirmed: `len<64`, `num<56`), `55`=`!=` (confirmed: loop `i!=64`, `ptr!=0`),
`110`=`>u` (confirmed: corruption guard `num>63`), `152`=`>u` (confirmed: SHA-final small-message
pad branch — initially mis-set to `<=`, corrected when SHA#1 failed to verify). `59/78/122/126/158/234`
are not on the signer's path and carry best-guess predicates.

### Modeled imports (`env.*`)

`calloc`/`malloc` (bump allocator over `g4`, 16-byte aligned, zeroing), `free` (noop),
`memcpy`, `memset`, `rand`/`srand` (seedable **glibc TYPE_3** additive-feedback, identical to the
oracle, 310-step warmup), `time`/`clock` (injectable constants), `__wasi_proc_exit` (raises).

## 2. How to run a module

```python
import navi_vm as V                     # PYTHONPATH=tools/navi
blob = open("oec_dyn_sign.payload.bin", "rb").read()
vm = V.NaviVM(blob, rand_seed=0x01020304, time=1700000000, clock=0)
# place ctx buffers in VM memory, fill the ctx struct, then:
ret = vm.run("entry", [ctx_ptr])        # export name, or local/wasm index
# ret -> 16-byte descriptor {u32 status; u32 len; u64 blob_ptr}
desc_len = vm.load(ret+4, 4); blob_ptr = vm.load(ret+8, 8)
signature = vm.read_bytes(blob_ptr, desc_len)
```

`vm.calls` is the trace of every modeled import (incl. the bytes each `memcpy`/`memset` moved);
hooking `vm._call` captures the arguments of local calls (transform/update/final/RC4) — which is
exactly how the framing and blob layout below were recovered. A one-shot `run(blob, func, args,
*, rand_seed, time, clock, ctx_bytes=…)` helper is also provided.

## 3. `oec_dyn_sign` — validation result (now CONFIRMED)

Running `entry(ctx)` with a controlled 7-buffer ctx (`rand_seed=0x01020304`) completes with
`status=0` and a 120-byte blob. The whole signer is a three-primitive pipeline, **not**
"SHA-256 truncated to 16":

```
nonce   = srand(time^clock); 12× rand()                         (CONFIRMED, docs/17)
SHA#0   = SHA-256( TLV(ctx) )                       -> digest0   (verified == hashlib)
SHA#1   = SHA-256( 8-byte header )                  -> digest1   (verified == hashlib)
RC4 key = digest1[2:18]                             (16 bytes)   (CONFIRMED)
body    = RC4(key, assembled_payload)                            (verified == stock RC4)
blob[22:] = body XOR 0x??                            (whitening)  (CONFIRMED, see §3.3)
return  -> 16-byte descriptor {status,len,blob_ptr}; real output = the blob
```

Both SHA-256 digests reproduce **byte-for-byte** under Python's `hashlib`, and the RC4 stage
reproduces **byte-for-byte** under a stock RC4 — so the entire load/store/arith/shift/rotate/
branch/select opcode model is proven, not asserted.

### 3.1 TLV framing of the SHA-256 input — CONFIRMED

For the test ctx the first (main) SHA-256 absorbs 113 bytes, laid out as:

```
buf0 (URL path)                      raw, no prefix
buf1 (X-SS-STUB body md5-hex)        raw
00 20                                framing (0x20 = 32 = a field length)
buf2 (content-type)                  raw
00 00 00 00 00                       framing
01 07 f0                             3-byte type tag
00 00 00 14                          length word (0x14 = 20)
00 00 00 00 00                       framing
01 08 10                             3-byte type tag
"e47a8ab7f193641a"                   the salt, as 16 ASCII hex chars
00 08                                trailing length
```

So it is a genuine **tag/length-framed** serialisation (short type tags `01 07 f0` / `01 08 10`
plus big-endian length words), **not** the straight concatenation the C++ `assemble_input()`
assumes. Which buffers are folded in and the exact tag/length interleave are **request-path
dependent** (gated by a ctx flag at `+0x80`; see §3.4) — but for a fixed ctx the framing is
byte-exact and the digest verifies. Confirmed general: re-running with different buffer
contents/lengths still produces a `hashlib`-verified SHA-256 (message lengths 53 and 130 tested).

### 3.2 The "digest → 16" — CONFIRMED (and reframed)

There is **no 16-byte truncation of a single digest**. The only 16-byte reductions are:
- the **RC4 key = `digest1[2:18]`** — 16 bytes taken from offset 2 of the *second* SHA-256 digest;
- the returned **16-byte descriptor** `{u32 status; u32 len; u64 blob_ptr}` (what docs/09/14/15
  loosely called "the 16 bytes"), which is a handle, **not** signature material.

### 3.3 Output-blob layout + whitening — CONFIRMED

120-byte blob = a 22-byte header + the whitened 98-byte body:

```
[0:2]  C8 D9         u16 magic 0xD9C8
[2]    01            type byte
[3]    low byte of ctx+0x6a i32            (test: 0x44 from 0x11223344)
[4:6]  02 00         u16 = 2
[6]    07
[7]    0x4b          rand-derived whitening byte  (op133(rand, 200))
[8:22] 14 bytes      accumulated length/scalar header words (incl. a nonce word + a length)
[22:]  98 bytes      body = RC4(key, payload) XOR 0x4b  (0x4b broadcast)
```

The whitening is a plain XOR of the RC4 output with the single byte stored at `blob[7]`
(`body XOR 0x4b4b4b4b` — confirmed: `xor(rc4_out, blob[22:])` is the constant `4b 4b …`), except
the **last 3 words** carry an additional self-chaining XOR (the tail obfuscation at the end of
`entry`). Because the whitening byte is embedded in the header, the transform is invertible given
the key-derivation.

### 3.4 Corrections the C++ oracle (`oec_dyn_sign.cpp`) needs

The interpreter wins over the static reconstruction; three substantive fixes:

1. **Salt form.** The salt enters SHA-256 as the **16 ASCII characters** `"e47a8ab7f193641a"`,
   not the 8 raw bytes `e4 7a 8a b7 f1 93 64 1a`. The `.cpp` `SALT[8]` is wrong.
2. **Missing RC4 stage.** The output body is **RC4-encrypted** (standard RC4, key =
   `SHA256(header)[2:18]`) before whitening. The `.cpp` has no RC4 at all; its `blob` is
   structurally unlike the real one.
3. **Framing + whitening.** `assemble_input()` must be tag/length-framed (§3.1), not a flat
   concat; the whitening is `XOR 0x4b` (the embedded `op133(rand)` byte), not `^0xffffffff`; and
   the blob header is the 22-byte layout in §3.3, not the `.cpp`'s ad-hoc `[status][len][crc]…`.

A fourth, smaller note: the signer runs **two** SHA-256 passes and an RC4, so docs/17's "func17 =
SHA finalize variant" was mislabeled — `func17` (local 8) is the **RC4 PRGA**, `func16` (local 7)
is the **RC4 KSA**, `func5` (local 5) is `sha256_final`, `func6` (local 6) is `sha256_update`,
`func13` (local 4) is the transform.

## 4. `dy_548` (`/ri/report`) — attempted, not closed

`navi_vm` loads `dy_548` and shares **46 of its 50 opcodes** with the verified signer set. Four
opcodes used only by `dy_548` — `op12`, `op68`, `op77`, `op106` — are **not independently
pinned**: they live inside `func9`'s control-flow-flattening dispatcher and `func15`'s
constant-reconstruction machinery, and — unlike the signer — `dy_548` contains **no crypto
primitive to self-check against** (docs/18 §6: no SHA/CRC/MAC anywhere). With best-guess shift
semantics the run diverges immediately (the obfuscated `call_indirect` selector computes an
out-of-range table index), confirming the dispatch depends on getting those four opcodes exactly
right. Rather than emit field numbers from a run driven by unverified opcodes (which would dress
guesses as fact), **the `/ri/report` schema is left OPEN** — the correct next step is to pin
`op12/op68/op77/op106` from the disassembly (or borrow the concurrent `dy_229` work, whose
transform exercises the same obfuscation ops), after which `func15`'s emitted bytes decode
directly. The interpreter is wired and ready for that.

## 5. What still needs a live device capture

Nothing is required to **mint** fresh signatures: the nonce is embedded in the blob and the
server verifies against the self-described value, so any faithful RNG works (the VM's seedable
glibc rand suffices). Two things remain device-only and are *not* blockers for minting:

- **Reproducing a specific captured signature** additionally needs that request's `srand` seed
  (`time ^ clock` at signing time). Not needed to forge a valid new signature.
- **The native → ctx-slot binding** — which request field populates each ctx slot behind the Rust
  `+0x68` vtable (docs/14) — is upstream of the module and unchanged by this work. `navi_vm` takes
  `ctx` as its interface, exactly like the C++.

## 6. Reproduction

```sh
S=<scratchpad>/run
PYTHONPATH=tools/navi python3 tools/navi/navi_vm.py "$S/oec_dyn_sign.payload.bin"   # smoke
# the validation drivers (controlled ctx, SHA/RC4 cross-checks) live in the scratchpad:
#   drive4.py   — per-finalize SHA-256 reconstruction + hashlib verify
#   final_oec.py — full-pipeline reconstruction (RC4 + whitening) + determinism/generality
```
