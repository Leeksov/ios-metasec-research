# Navi — ByteDance's bytecode VM

**Navi** is ByteDance's in-house register VM embedded in the metasec/mssdk core. It runs
**server-pushed programs** so risk/anti-cheat logic can rotate without an app update: the request
signer (`oec_dyn_sign`), risk collectors (`/ri/report`), and the MLBB anti-cheat all ship as Navi
bytecode, not native code. The engine is compiled into every app in the family (identical
`[NaviError] Resolve function %s.%s failed`); programs arrive at runtime.

> **Source binaries (addresses are build-specific).** The engine addresses below (parser/loader
> `0x109…`, host bridge `0x10E…`, etc.) are from **Dreamina** (`DreaminaOversea` v2.2.1, IDA DB
> `ea54f4589cb3`, base `0x104000000`). The program/module corpus is cross-app: **TikTok** v47.9.0
> on-device `oec_dyn_sign`/`dy_229`/`dy_548` (DB `a1577261aa50`), **MLBB** `navi_pbc`/`igf` (reversed
> 2.1.61 & 2.2.16, `__BD_TEXT`). See [docs index · source binaries](../README.md).

Two delivery channels observed:
- **mssdk `.dy` tasks** — `Library/.iphonems/mssdk/ov/.dy/tasks/<id>/` (`.t` descriptor + `.m` module). Seen live in TikTok (signer, risk VM).
- **CCF containers** — MLBB downloads `.ccf` after `/game/v1/send`; `navi_pbc` (anti-cheat) + `igf` (integrity config). Documents/navi_pbc.ccf on device == our fully-devirtualized `navi_pbc_1185`.

## Delivery chain

```mermaid
flowchart LR
  srv["ByteDance server"] -->|download| ccf[".ccf container<br/>magic 0xDEAD0CCF"]
  ccf -->|chained XOR<br/>seed = last byte| pb["protobuf entry"]
  pb -->|kind 6| zip["ZIP"]
  zip --> plg["voice_plugin.plugin<br/>magic 00 90 67 37"]
  plg -->|inner records| wasm["WebAssembly<br/>(remapped section ids)"]
  wasm --> vm["Navi VM<br/>byteVMMain"]
  ccf -->|kind 10| cfg["integrity config (igf)<br/>JB paths + tamper-upload task"]
```

The native reader never checks the `0xDEAD0CCF` magic or version — it jumps to the entry table at
`+0x08` and selects by **kind**: `6` = plugin package, `10` = Navi config. Entry data is
*obfuscated, not encrypted*: a chained XOR seeded with the buffer's last byte, plus a 4-byte
constant `AB BC CD DE` on the optional 8-byte header; high entropy is the deflate stream inside.
Inner plugin records carry their XOR key as a plaintext byte beside the data. The record `type`
byte is a **permuted WASM section id**.

## Container / module layout

```mermaid
flowchart TB
  subgraph ccf[".ccf file"]
    hdr["+0x00 magic 0xDEAD0CCF (ignored)<br/>+0x08 entry table"]
    e["entry: kind, offset, len<br/>(+0x10/+0x14 = 4, ignored)"]
  end
  subgraph plugin["voice_plugin.plugin"]
    r55["record 0x55 = constant pool"]
    rb0["record 0xB0 = (located, not decoded)"]
    secs["WASM sections (remapped ids):<br/>11=type 16=func 10=import 7=global<br/>6=export 4=elem 3=code 2=data"]
  end
  hdr --> e --> plugin
```

WASM caveat: reassembled modules are byte-exact except import/export descriptors (normalised from
Navi's `0xF0 | kind` back to stock `kind`) and the Code section (stock size-prefixed framing, but
an 8-byte prologue instead of a locals vector). They do not instantiate in V8 (element segment
offset is an i64 global while the table is 32-bit) — the Code body needs the VM interpreter.

## Execution engine (two-stage direct-threaded)

Not a switch loop. (DreaminaOversea addresses: parser `0x109CE9EF8`, lowering `0x109CF41E8`,
loader `0x109CF66C0`.)

```mermaid
flowchart LR
  code["code section body"] -->|parse| ir["0x30-byte IR records<br/>parser 0x109CE9EF8"]
  ir -->|lower| hs["native handler-pointer stream<br/>lowering 0x109CF41E8<br/>offset table 0x0B2E77E8 250 x u16<br/>case base 0x109CF4258"]
  hs -->|thread| run["ldr x4,[x0,#0x20]! ; br x4"]
```

- **Constant pool** (outer record `0x55`): every immediate operand — including branch targets and
  callees — is a **pool index**.
- **Opcode encoding**: an instruction's first ULEB is a *record slot*; the opcode = `dict[slot]`.
  Records are shuffled; a ULEB ≥ count is junk padding.
- **Runtime record** (0x30 bytes): `+0` handler, `+8` srcA, `+0x10` srcB, `+0x18` dest, `+0x20`
  next. Registers: `x0` = cursor, `x1` = slot base. Handlers thread via `ldr x4,[x0,#0x20]!; br x4`.
- **Handler tables**: variant tables `0x10D10A8A0..0x10D10C650` (indexed by arity × type × mode);
  descriptor-kind table `0x10B2EB600`.
- **Host env bridge**: `0x10E1C1FA0`, 353×24 `{name, fn, sig}`, binary-searched in the loader —
  the `env.testFunNN` imports resolve here (168-entry bridge resolved in `navi_hostabi.py`).

## Loaded-program logic (what each downloaded module actually does)

Five real programs recovered + reversed (live device pulls + the friend MLBB corpus). All decode with
`navi_dis.py`; the three mssdk `.dy`/`.tts` ones came from TikTok's on-device cache.

### `oec_dyn_sign` (tts_1) — the request signer
The **X-Argus / X-Gorgon** signer shipped as rotatable bytecode (so ByteDance can rotate the signing
algo server-side without an app update; errors `invalid_dynamic_signature`, `native_dynamic_apply_exception`).
pool234, 9 imports (`calloc/free/rand/srand/time/clock/memcpy/memset`), 19 bodies, exports `entry`+`sub0..3`.
The pool holds the **SHA-256 init words** (`6a09e667 bb67ae85 3c6ef372 a54ff53a 510e527f 9b05688c 1f83d9ab
5be0cd19`), a `rand`×12 **nonce**, and a data **salt** `e47a8ab7f193641a`. `entry` = 1851 insns building the
signature blob. **ABI:** `entry(i64)` takes a pointer to a ctx struct in `r0`, returns a pointer to a 16-byte
result; ctx = ptr/len pairs fed to SHA-256 (`+0x00 ptr,+0x08 u32,+0x10 ptr,+0x18 len,…,+0x68 u16,+0x70 ptr,
+0x78 len,+0x80 i64,+0x88 u32`). Byte-identical to the baseline copy embedded in TikTok's MusicallyCore.

### `dy_229` — custom 160-bit ARX content hash
`entry`→`f8` (8798 insns) is a **custom, unkeyed 160-bit ARX hash** (SHA-1/RIPEMD-160 class: custom IV
`F9436C19 AD11F245 9412DF88 8459B1C0 2E4EAD43` + ~102 round constants; 64-byte blocks, 20-byte BE output).
pool208, 4 imports, 15 bodies, 78,886 B. ⚠ **Not** an S-box/whitebox — the "204-entry 32-bit S-box/table"
earlier wording is wrong (the 536-byte data blob is all-zeros; the 120 pool constants are ARX round
constants). It digests a request component and the host feeds the tag into the signer's ctx. Byte-exact
reimpl: `tools/signing/dy_229.{cpp,h}`; full analysis in `docs/19-tiktok-dy229-whitebox.md`.

### `dy_548` — `/ri/report` risk collector (largest live module)
`entry`→`f15` (11,011 insns), pool915 (912 field tags), 5 imports, 113,907 B. Gathers device/risk signals
and **builds + posts the risk report** to `/ri/report`. This is the VM-side of the detection→report path.

### MLBB `navi_pbc` — anti-cheat
`byteVMMain` = **image/integrity check** (hashes mapped images, walks loaded modules via the host bridge's
`_dyld_*` calls). `f26` = a **host RPC** that applies **per-byte RSA on 32-bit moduli** (small enough to be
**factored** — so the RPC channel is decryptable). The device's `Documents/navi_pbc.ccf` is byte-identical to
the fully-devirtualized corpus build `navi_pbc_1185`, and the XOR-fold integrity hash is confirmed — i.e.
production == our reverse.

### MLBB `igf` — integrity config (ccf kind 10, not bytecode)
A plaintext config the anti-cheat consumes: a **jailbreak path list**
(`/Applications/{Blackra1n,GamePlayer,GameMaster,GameMasterPlus}.app`, `/var/stash/Library/Ringtones`,
`/tweak`) plus two tasks — `{"n":228364336,"tp":1}` and `{"n":2239350453,…,"payloads":[{"uploadType":2,
"maxFileSize":1073741824,"filePath":["$BUNDLE/Frameworks/UnityFramework.framework/UnityFramework"]}]}` =
**uploads the UnityFramework binary itself to the server** for tamper/integrity comparison.

> Note: these are the *programs* run on the VM. Dreamina ships the engine but downloads none (native risk
> logic); TikTok caches `oec_dyn_sign`/`dy_229`/`dy_548`; MLBB downloads `navi_pbc`+`igf`.

## Reproduction engine

`tools/navi/` (static) + the interpreter `navi_vm.py` (register machine + flat memory + globals +
data section + modeled libc `calloc/malloc/free/memcpy/memset/rand/srand/time/clock`, deterministic
seedable rand). ABI verified on the live signer: `entry(i64)` takes a pointer to a ctx struct in
`r0` and returns a pointer to a 16-byte `{status,len,blob_ptr}` **descriptor** — the real signature is
the variable-length **blob** at `blob_ptr` (~120 B). The ctx feeds a **TLV-framed** SHA-256 input and the
signer runs **SHA-256 ×2 → RC4 (key = `SHA256(header)[2:18]`) → XOR-whitening** (not a bare SHA-256
truncation to 16 bytes). Full confirmed recipe: `docs/17` + `docs/20`.

## Tooling (`tools/navi/`)

| File | Purpose |
|---|---|
| `ccf.py` | container reader + HTML report + selfcheck |
| `navi_dis.py` | Navi code-section disassembler (576/576 bodies decode) |
| `navi_abi.py` | Mach-O reader + arm64 scanner + LCG string decoder |
| `navi_hostabi.py` | resolves the env host bridge (needs the raw Mach-O) |
| `navi_abi_records.py` | IR record helpers |
| `gsdk_strings.py` | decodes the GSDK endpoint string pool |

```sh
python3 ccf.py                                   # selfcheck
python3 ccf.py 'samples/navi_ccf_containers/*.ccf' --html report.html
python3 ccf.py 'samples/..../*.ccf' --extract out/
python3 navi_dis.py 'out/plugin/*.plugin' --stats
```

Detailed auto-generated per-function reports (598 bodies, one MODULE.md per build, call graphs) are
in [`reports/`](reports/) — `reports/NAVI.md` is the consolidated single-file document.

## VM internals (reference)

**Outer plugin record kinds** (counts from a real `navi_pbc` build): `0x41` ≈ 21,470 = instruction
records; `0x55` ≈ 699 = **constant pool**; `0xA0` = 49 = descriptors; `0x90` = 20; `0x80` = 16;
`0xB0` = 41 = a 28–51-byte per-function table (3 entries). All decoded except `0xB0`.

**WASM section-id remap** (Navi id → stock): `11`→type, `16`→func, `10`→import, `7`→global,
`6`→export, `4`→elem, `3`→code, `2`→data. Import/export descriptors use `0xF0 | kind`.

**Opcode encoding**: an instruction's first ULEB = a *record slot*; opcode = `dict[slot]`. Records are
shuffled; a ULEB ≥ count is junk padding. Every immediate operand (incl. branch targets and callees) is
a **constant-pool index** (record `0x55`).

**Dispatch** (DreaminaOversea): parse `0x109CE9EF8` → 0x30-byte IR records → lower `0x109CF41E8` via
offset table `0x0B2E77E8` (250×u16) + case base `0x109CF4258` → native handler-pointer stream; handlers
thread `ldr x4,[x0,#0x20]! ; br x4`. Runtime record: `+0` handler, `+8` srcA, `+0x10` srcB, `+0x18` dest,
`+0x20` next; `x0`=cursor, `x1`=slot base. Handler variant tables `0x10D10A8A0..0x10D10C650` (indexed by
arity × type × mode); descriptor-kind table `0x10B2EB600`.

**Host env bridge**: `{name, fn, sig}` table at `0x10E1C1FA0` (353 entries in Dreamina), binary-searched
in the loader; the MLBB plugin's **168-entry `testFunNN` bridge is name-resolved** (`navi_hostabi.py`).
Resolved system calls: `testFun54`→`_dyld_get_image_header`, `testFun55`→`_dyld_get_image_name`,
`testFun53`→`_dyld_image_count`, `testFun56`→`vm_region_64` — i.e. the Navi program walks loaded images /
scans memory for integrity/anti-tamper. `testFun7` is reached by a formatted predicate/blocklist compare.

**Container obfuscation**: `.ccf` entry data = chained XOR seeded by the buffer's last byte, +4-byte const
`AB BC CD DE` on the optional 8-byte header, over a deflate stream (not a cipher). Inner plugin records
carry their XOR key as a plaintext byte beside the data.

## Completeness — what is fully reversed
Engine, format, delivery chain and disassembler are **fully reversed**: `.ccf` 38/38 decoded, plugin
35/35 builds, Code section **576/576 bodies decode**, pool/opcode/dispatch model proven against the
parser/lowering/loader. The reproduction interpreter (`navi_vm.py`) runs real programs end-to-end.

## Residual unknowns (narrow leaf items — not the VM itself)
- **Plugin outer record `0xB0`** (the 28–51-byte per-function metadata table) — located & sized,
  **not decoded** (`reports/NAVI.md`). Not opcode-related; everything executable is decoded.
- **A few *native* `testFunNN` host functions** — the whole bridge is name-resolved and the system-call
  ones are mapped; the behaviour of some native handlers (their app-binary implementations, e.g.
  `testFun135`@`0x02fa3524`) isn't fully written up, and `testFun98`'s name wasn't recovered. This is
  host-side semantics, **not** VM opcode semantics.
- **Specific downloaded programs' internal crypto** on the Dreamina opcode-map thread (`f24/f28/f29`) —
  the exact transform of those particular functions.
- **Dreamina 2.2.0 ships the engine but loads no Navi program** (the 3 entry points are dead
  `std::function` vtables) — its risk logic is native, not Navi. (Confirmed, not a gap.)
