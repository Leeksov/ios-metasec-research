# `oec_dyn_sign` (tts_1) — full module logic + C++ reimplementation

> **Source:** TikTok on-device Navi module `oec_dyn_sign` (dumped from the running TikTok **v48.0.0** (version_code 480032; the IDA `MusicallyCore` binary is the older v47.9.0), metasec
> `sdk_ver v05.03.03-alpha.1-ov-iOS`); native refs are from `MusicallyCore` (IDA DB `a1577261aa50`).
> See [docs index · source binaries](README.md).

> Scope: fully reverse the **logic** of TikTok's metasec Navi request-signer module
> `oec_dyn_sign` and reimplement the whole module in self-contained C++ (`ctx -> signature`).
> Pure offline work: the Navi disassembler (`tools/navi`), the staged plaintext
> `voice_plugin.plugin` payload (magic `00 90 67 37`), and docs/14/15 + `docs/navi-vm/`.
> No device, no IDA. Companion to `docs/15-tiktok-navi-modules.md` (envelope + ctx read-set)
> and `docs/14-tiktok-sign-ctx.md` (the native→ctx boundary).
>
> **No PII.** The module is *code*; nothing decoded here is a device identifier. No raw
> bytecode blob is reproduced — only opcode logic, the algorithm, and constants already
> published in docs/14/15/navi-vm.
>
> **Interface boundary (important):** what is reimplemented is the **module transform**
> `ctx -> signature`. The **ctx-POPULATION** (which request field fills each slot, behind
> the native Rust `+0x68` vtable feed) is the separately-open piece from `docs/14`; the
> C++ takes the `ctx` as its interface and the caller fills it.

## 0. TL;DR — what the module actually is

`oec_dyn_sign` is **not** "SHA-256 over a flat concat, truncated to 16 bytes." It is a
multi-stage builder:

1. seed a nonce: `srand(time() ^ clock())`, then **exactly 12 `rand()`** words;
2. **TLV-serialize** the 7 ctx string buffers + scalars into a working buffer;
3. **SHA-256** over the assembled bytes (standard init words + standard `K[64]`, both
   embedded in the module; big-endian block load confirmed in the transform body);
4. a **CRC-32/IEEE** pass over a handful of header words (the standard CRC table is
   embedded in the data section at `membase+80`);
5. an **XOR-whitening** pass (words `^ 0xffffffff` and `^ key`) while building a
   **variable-length output blob** that embeds the nonce;
6. return a **16-byte descriptor** `{ u32 status; u32 len; u64 blob_ptr }`. The real
   signature material is the blob the pointer targets; the host reads it out of VM linear
   memory via exports `sub0..sub3`.

The salt `e47a8ab7f193641a` (data offset 49) is present and folded into the input.

The C++ (`tools/signing/oec_dyn_sign.{h,cpp}`) implements every **CONFIRMED** primitive
faithfully (SHA-256, CRC-32, seedable rand, salt, ctx read-set) and the **INFERRED**
glue (exact TLV framing, the digest→16 fold, and the blob byte-layout) as the
best-supported reconstruction, flagged at each site.

## 1. Module facts (verified from the bytecode)

| property | value |
|---|---|
| container | plaintext `voice_plugin.plugin`, inner v1, `plugin_parse` error = None |
| imports (9) | `env.calloc, env.free, env.rand, env.srand, env.time, env.clock, wasi…__wasi_proc_exit, env.memcpy, env.memset` |
| bodies | 19 · constant pool 234 · data section 1904 B @ mem base 1 |
| exports (func) | `entry` (wasm12 = local body 3), `sub0..3` (wasm20-23 = local 11-14), plus `exit/_initialize/__cxa_atexit/__wasm_apply_data_relocs` scaffolding |
| `entry` | sig `(i64 ctx_ptr) -> i64 result_ptr`, 1851 instrs, frame 6794 slots |
| globals | g0 = `__stack_pointer` (mut), g1 = `__memory_base` (65536), g4 = heap end (67440), g2 = 1 |

### Opcode semantics recovered (beyond docs/15's NAMED set)

Anchored on the SHA-256 transform (func13) byteswap idiom and the CRC/finalize blocks:

```
op235 global.get      op175 global.set       op163 assign/move
op65  i64.sub          op132 add              op21  xor
op91  and              op159 or               op202 i32.shl      op192 i32.shr_u
op204 i32.load         op142 i32.load (u32)   op150 i64.load     op172 i32.load16_u
op187 ptr load + null-test   op44 i32.store8   op98 i32.store    op180 i64.store   op195 i32.store16
op4   call             op56  call_indirect    op19  return       op22 br_if   op37 br
op70/op252/op201/op133/op83/op10/op20/op55/op110/op126  = length / select / widen /
   scale helpers used by the serializer + output builder (shapes known; a few exact
   widths are INFERRED)
```

### SHA-256 — CONFIRMED standard

- init words stored inline in `entry` as four i64 immediates (`op180`, instr 1592-1600):
  `6a09e667 bb67ae85 3c6ef372 a54ff53a 510e527f 9b05688c 1f83d9ab 5be0cd19`.
- round constants `K[64]` are in the **data section at offset 1104**, little-endian
  (`982f8a42 91443771 cffbc0b5 a5dbb5e9 …` = `0x428a2f98, 0x71374491, 0x b5c0fbcf, …`).
- the transform body (func13 / wasm13) begins with the classic big-endian 32-bit block
  load (`<<24 | (&0xff00)<<8 | (>>8 &0xff00) | >>24`) into the message schedule.

### CRC-32 / IEEE — CONFIRMED standard

The data section at mem `membase+80` holds `00000000 77073096 ee0e612c 990951ba …` =
the standard CRC-32 table (poly `0xEDB88320`). The finalize block (instr 1615-1686) is
an unrolled `crc = table[(crc ^ byte) & 0xff] ^ (crc >> 8)` with `crc_init = crc_xor =
0xffffffff`, run over a short sequence of header words.

## 2. ctx read-set (CONFIRMED — recovered from load sites, `addr = L0`)

| ctx offset | opcode | width | role (docs/14 inferred source) |
|---|---|---|---|
| `+0x00` | op187→op150 | ptr | buffer #0 (URL path+query) |
| `+0x08` | op142 | u32 | len #0 |
| `+0x10` | op150 | ptr | buffer #1 (X-SS-STUB = `md5Hex(body)`) |
| `+0x18` | op142 | u32 | len #1 |
| `+0x20` | op150 | ptr | buffer #2 (content-type) |
| `+0x28` | op142 | u32 | len #2 |
| `+0x30` | op150 | ptr | buffer #3 (method) |
| `+0x38` | op142 | u32 | len #3 |
| `+0x50` | op150 | ptr | buffer #4 (device/common-param) |
| `+0x58` | op142 | u32 | len #4 |
| `+0x60` | op150 | ptr | buffer #5 (length = u16 @ +0x68) |
| `+0x68` | op172 | u16 | small scalar / also buffer-5 length |
| `+0x6a` | op204 | i32 | small scalar — read **late** (instr 1800), embedded into the output header |
| `+0x70` | op150 | ptr | buffer #6 (sec-device-id / license-derived) |
| `+0x78` | op142 | u32 | len #6 |
| `+0x80` | op150 | i64 | **unix timestamp (seconds)** |
| `+0x88` | op142 | u32 | **aid / app-id (or flags)** |

`+0x40`/`+0x48` are never read. First-touch program order matches docs/15 §3.

## 3. Per-body logic

| body (local/wasm) | instrs | role |
|---|---|---|
| **entry** (3 / 12) | 1851 | the signer: prologue + nonce seed, TLV serialize, SHA/CRC passes, blob build, descriptor return |
| func13 (4 / 13) | 339 | **`sha256_transform(ctx, block)`** — 64-round compression (no calls; BE block load) |
| func14 (5 / 14) | 178 | SHA update/pad variant — calls `memset` + func13 (final/pad path) |
| func15 (6 / 15) | 54 | **`sha256_update(ctx, data, len)`** — calls `memcpy` + func13 (3-arg, len-driven) |
| func16 (7 / 16) | 49 | SHA init/setup (ctx) — invoked after `memset(ctx,0,264)` |
| func17 (8 / 17) | 43 | SHA finalize variant `(ctx, len, ptr, ptr)` |
| sub0..3 (11-14 / 20-23) | 3 each | return globals **0 / 1 / 4 / 2** (SP, memory base, heap end, size) so the **host maps VM memory** and reads the blob — carry **no** signature content |
| exit/init/relocs | small | WASI/C scaffolding — not signature logic |

### entry — control-flow skeleton (program order; branch-threaded)

1. **prologue** (instr 0-10): `SP = g0 - 416`; `L1 = frame base`; `L2 = calloc(1,16)` = the
   **16-byte result descriptor**; on alloc failure, return the (null) descriptor.
2. **nonce seed** (17-21): `srand(time() ^ clock())` (`op21` = xor).
3. **ctx reads** (26-260): load the 7 ptr/len pairs + scalars (table §2), spilling into frame locals.
4. **TLV serialize** (≈60-420): compute a total length from the per-field lengths (with
   per-field overhead), `calloc` a working buffer, and `memcpy` the field bytes at a
   running write cursor `L7`. Seven `memcpy` sites (177, 184, 308, 332, 389, 1697, 1825)
   interleave with the SHA-update helpers.
5. **SHA passes**: `func15`/`func14`/`func13` absorb the serialized bytes; the state is
   initialized from the inline init words (1592-1600); finalize via `func16`/`func17`.
6. **CRC-32 finalize** (1615-1686): a CRC-32 over a short sequence of header words → `L51`.
7. **output blob build** (1787-1847): `calloc(payload_len + 27)`; write a metadata header
   (a 2-byte type `0xD9C8`, a type byte `1` @+2, the i32 `ctx+0x6a` @+3, a `rand()`-derived
   word @+7 via `op133`, and several accumulated length/scalar bytes @+8..+21);
   `memcpy(blob+22, payload, len)`; then an **XOR-whitening** pass over the trailing 32-bit
   words (`word ^ key ^ 0xffffffff`).
8. **descriptor return** (420-425 → 7-10): store `{ status @+0, len/aux @+4, blob_ptr @+8 }`
   into `L2` and return `L2`. Error paths write status words `2000/2001/2002` instead.

## 4. Input-assembly recipe (what enters SHA-256)

**CONFIRMED order** (ascending ctx offset, matching the read + absorb sequence):

```
buf@+0x00, buf@+0x10, buf@+0x20, buf@+0x30, buf@+0x50, buf@+0x60, buf@+0x70,
then the scalars  u16@+0x68, i32@+0x6a, i64 ts@+0x80, u32 aid@+0x88,
then the 12-word rand() nonce,
then the 8-byte salt  e4 7a 8a b7 f1 93 64 1a.
```

**INFERRED** (the one part not byte-recoverable statically): the exact **framing** — i.e.
whether each field carries a length prefix / separator and the precise interleave of
(field, nonce, salt) as the TLV serializer lays them down. The serializer spills pointers
through the stack frame before the `memcpy` concatenation, so pinning the byte-exact
interleave requires executing the body (a built `navi_vm.py`) or one live `entry(ctx)`
dump. The C++ `assemble_input()` implements the confirmed order with a straight
concatenation and the scalars/nonce little-endian; this is flagged INFERRED in-code.

## 5. RNG (`rand`/`srand`)

`env.rand` / `env.srand` are **imports**, so the Navi host resolves them to its own libc.
There is **no `rand` body in the module** to match, so the exact generator is the host
runtime's choice and is **OPEN** from the bytecode alone.

- It does **not** affect the validity of a freshly-minted signature: the 12 nonce words
  are embedded in the output blob (instr 1805-1821), so the server verifies against the
  self-described nonce. Minting works with any faithful rand.
- It **does** matter to reproduce a captured signature, which also needs the captured seed.

The C++ implements **glibc's TYPE_3** additive-feedback generator (`DEG=31, SEP=3`,
Schrage seeding, 310-step warmup, `result = (state_sum >> 1) & 0x7fffffff`) — the common
libc reference — behind a single swappable function, and is **seedable**: pass a captured
seed to reproduce a specific signature; the default (`OEC_SEED_AUTO`) mints a fresh nonce
from `time() ^ clock()`.

## 6. Output extraction

- `entry` returns a pointer to a **16-byte descriptor** `{ u32 status; u32 len; u64 blob_ptr }`
  (CONFIRMED: `calloc(1,16)` at instr 4; stores at 420-424; return at 10). `status = 0` on
  success; `2000/2001/2002` are error codes.
- The **actual signature** is the variable-length **blob** at `blob_ptr` (length ≈
  `payload_len + 27`), which embeds the nonce and the whitened payload. The host translates
  `blob_ptr` into VM linear memory using `sub0..3` (which return globals 0/1/4/2) and reads
  `len` bytes, then formats them into **X-Gorgon / X-Argus**.
- The `result16` convenience value in the C++ (the "16 bytes" the callers in docs/09/14/15
  refer to) is a **fold of the SHA-256 digest**; the exact fold (first-16 vs. digest XOR
  with the CRC/whitening key) is **INFERRED** — the C++ uses the first 16 digest bytes and
  documents the alternative.

## 7. CONFIRMED / INFERRED / OPEN

> **Update (navi_vm.py).** The INFERRED items below were **closed by execution**: the
> interpreter (`tools/navi/navi_vm.py`) runs `entry(ctx)` end-to-end, deterministically, and both
> SHA-256 passes verify byte-for-byte against `hashlib` while the output stage verifies against a
> stock RC4. See `docs/20-navi-vm-interpreter.md` for the full result; the now-CONFIRMED recipe
> and the resulting C++ corrections are summarised here.

**CONFIRMED (static, from the bytecode):**
- ctx read-set: offsets, widths, order (§2).
- nonce structure: `srand(time()^clock())` + exactly 12 `rand()`.
- SHA-256: standard init words (inline) + standard `K[64]` (data off 1104) + BE block load.
- CRC-32/IEEE: standard table at `membase+80`, standard finalize.
- output is a 16-byte descriptor `{status,len,blob_ptr}`; the real output is the blob;
  `sub0..3` export the VM memory map (globals 0/1/4/2).
- opcode semantics for the whole arithmetic/load/store/branch/call set used (§1).

**CONFIRMED (dynamic, via `navi_vm.py` — were INFERRED):**
- **TLV framing of the SHA-256 input** — tag/length-framed (short type tags `01 07 f0` /
  `01 08 10` + big-endian length words), **not** a flat concat. Byte-exact; the digest verifies
  under `hashlib` for every ctx tried (msg lengths 8/53/113/130). Field selection is
  request-path dependent (gated by ctx `+0x80`). Layout in `docs/20 §3.1`.
- **the "digest → 16"** — there is no single-digest truncation. The 16-byte reduction is the
  **RC4 key = `SHA256(header)[2:18]`**; the "16 bytes" callers refer to is the returned
  descriptor handle, not signature material (`docs/20 §3.2`).
- **output-blob layout + whitening** — 22-byte header (`u16 0xD9C8`, type, `ctx+0x6a` byte,
  a rand-derived whitening byte at `[7]`, 14 length/scalar bytes) + a 98-byte body =
  `RC4(key, payload) XOR <blob[7]>` (plus a 3-word self-chained tail). `docs/20 §3.3`.
- **the pipeline is SHA-256 ×2 + RC4**, not "SHA then XOR-whiten". `func16`/`func17` (local
  7/8) are the **RC4 KSA/PRGA** (docs/17 §3 had `func17` mislabeled as a SHA finalize);
  `func5` = `sha256_final`, `func6` = `sha256_update`, `func13` = transform.
- RNG: the glibc TYPE_3 generator reproduces the run deterministically (host-dependent, but
  irrelevant to validity — see OPEN).

**CORRECTIONS the C++ (`oec_dyn_sign.cpp`) needed — now APPLIED + VALIDATED byte-exact:**
All four are fixed in `tools/signing/oec_dyn_sign.{cpp,h}` and the self-test reproduces the
navi_vm.py blob **byte-for-byte** (`c++ -std=c++17 -O2 -Wall -DOEC_SELFTEST_MAIN …` → `PASS`):
- the salt enters SHA-256 as the **ASCII string** `"e47a8ab7f193641a"` (16 bytes), not the
  8 raw bytes — `SALT_ASCII[16]`;
- the **RC4 stage** is present (standard RC4, key = `SHA256(header)[2:18]`);
- `assemble_tlv_input()` is tag/length-framed (§4); the whitening is `XOR <rand byte>` where
  the byte = `(nonce[11]*200)>>32` (op133), plus a 3-byte **tail self-chain** `body[n-4..n-2] ^=
  body[n-1]`; the blob is the 22-byte header above + whitened body;
- func labels corrected (`func16`=RC4 KSA, `func17`=RC4 PRGA, `func5`=sha256_final,
  `func6`=sha256_update, `func13`=transform).

**Known-good test vector (synthetic ctx; `time=1700000000, clock=0` → `srand(0x6553f100)`):**
```
buf0="/service/2/abtest_config/"  buf1="d41d8cd98f00b204e9800998ecf8427e"
buf2="application/json"  buf3="POST"  buf4="device_id=0123456789"
buf5="aid=1233"  buf6="0123456789abcdef0123456789abcdef"  ctx+0x6a=0x11223344  aid=1233
nonce[10]=7e1e96f6  nonce[11]=60f0a30c  whiten=0x4b
digest0 = d369d605bb731577f3de8107341625096b2646e26562c1aa7d26fc97f5631a69
digest1 = a0296cd5c8f17f127c8eccbdc530bba307809dd3c14463d2a72055bc47f314a8   key=digest1[2:18]
blob(120) = c8d901440200074b00087e1e96f60000001400000062e40008b469693fd70008ad612e787271
            019c56ac093ebb449a982bde3892c7dc862186fefc17c11b265c9c61757140a66d7889fbca44
            c8696892068e3117b36527dd087fe847c4ffcdfbc4533938269cb04433d974671ff91486e6df
            5296a470741b
```
The SHA-256 **TLV input** and the **22-byte header** are reconstructed from the ctx in the C++
(`assemble_tlv_input`, `oec_dyn_sign_full`) and verified; `digest0` recomputes from the
ctx-reconstructed TLV.  The RC4 payload is likewise reconstructed from ctx + nonce except the
three **residual** values below.

**RESIDUAL (request-path-specific serializer field VALUES — mechanism recovered, not
reimplemented; passed in via `OecResidual`):**
- `buf32` (RC4-payload[12:44], 32 B): a **CRC-32-table-driven diffusion of `digest0`** — for each
  output byte, an unaligned 32-bit read of `digest0` XOR a per-8-byte-group CRC mask (the CRC
  table lives at `membase+0x50`) XOR a whitening constant (`0xffffffff`, final byte `^ ctx+0x6a`),
  low byte stored.  Confirmed from the `entry` store/arith trace (instr ≈10166-10274).
- `front_word` (RC4-payload[0:8]) and `derived_word` (RC4-payload[76:80]): small path/nonce-
  derived scalars.  The self-test supplies the captured values; everything else is ctx-derived.

**OPEN (needs one live capture — unchanged by the interpreter):**
- the native→ctx-slot **binding** (which request field fills each slot, and any per-slot
  transform) behind the Rust `+0x68` vtable — the separately-open piece from `docs/14`.
  The C++/`navi_vm` both take `ctx` as the interface; the caller fills it.
- reproducing a **specific captured** signature additionally needs that request's `srand` seed
  (`time ^ clock` at signing). **Minting a fresh valid signature does not** — the nonce is
  embedded in the blob and the server verifies against the self-described value.
- whether `dy_229` (the whitebox transform, docs/15 §4) output is one of the ctx buffers.
  No static evidence here that it feeds this ctx; if it does, that buffer (likely `buf1`
  or `buf6`) must be produced by `dy_229` first — a **dependency** to note. OPEN.

## 8. C++ reimplementation (byte-exact vs navi_vm.py)

`tools/signing/oec_dyn_sign.{h,cpp}` — self-contained, no external deps. Compiles clean with
`-Wall`; the self-test reproduces the interpreter's 120-byte blob **byte-for-byte** (`PASS`).

```sh
c++ -std=c++17 -O2 -Wall -DOEC_SELFTEST_MAIN tools/signing/oec_dyn_sign.cpp -o /tmp/oec && /tmp/oec
```

Public API:

```cpp
oec::SignResult oec::oec_dyn_sign_full(const SignCtx& ctx, const OecResidual& residual = {});
std::vector<uint8_t> oec::oec_dyn_sign(const SignCtx& ctx, const OecResidual& residual = {});
```

`SignCtx` mirrors the ctx slots (§2) plus `rng_time`/`rng_clock` (the module seeds
`srand(time ^ clock)` — the nonce is a function of these, **not** of any external seed).
`SignResult` returns the two SHA-256 digests, the RC4 key, the 12-word nonce, the whitening
byte, the TLV input, the RC4 payload, the status word and the output blob.  The pipeline
(nonce → SHA#0(TLV) → SHA#1(header) → RC4(key=digest1[2:18]) → whiten+tail → 22-byte header)
is implemented and verified; the request-path-specific serializer field values are supplied
via `OecResidual` (see §7 "RESIDUAL"). The self-test KAT-checks the bundled `sha256("")`,
confirms `digest0` recomputes from the ctx-reconstructed TLV input, and asserts the full blob
equals the captured navi_vm.py vector.
