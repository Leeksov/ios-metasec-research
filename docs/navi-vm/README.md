# Navi — ByteDance's bytecode VM

**Navi** is ByteDance's in-house register VM embedded in the metasec/mssdk core. It runs
**server-pushed programs** so risk/anti-cheat logic can rotate without an app update: the request
signer (`oec_dyn_sign`), risk collectors (`/ri/report`), and the MLBB anti-cheat all ship as Navi
bytecode, not native code. The engine is compiled into every app in the family (identical
`[NaviError] Resolve function %s.%s failed`); programs arrive at runtime.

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

## Known programs

| Program | Role |
|---|---|
| `oec_dyn_sign` | the X-Argus/X-Gorgon **request signer** as rotatable bytecode (SHA-256 init words + nonce + salt in pool) |
| dy_229 | custom transform/cipher over a 204-entry S-box (proprietary) |
| dy_548 | `/ri/report` **risk collector** (biggest live module) |
| MLBB `navi_pbc` | anti-cheat: `byteVMMain` = image/integrity check; `f26` = host RPC with per-byte **toy-RSA on 32-bit moduli** (factored) |
| MLBB `igf` | integrity config: JB path list + a task that **uploads UnityFramework to the server** for tamper comparison |

## Reproduction engine

`tools/navi/` (static) + the interpreter `navi_vm.py` (register machine + flat memory + globals +
data section + modeled libc `calloc/malloc/free/memcpy/memset/rand/srand/time/clock`, deterministic
seedable rand). ABI verified on the live signer: `entry(i64)` takes a pointer to a ctx struct in
`r0`, returns a pointer to a 16-byte result; params = low registers `r0..`. The signer ctx is a
ptr/len descriptor table feeding SHA-256.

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

## Unresolved
- Code-body opcode semantics for a few handlers (native `testFunNN`/`testFun135`); cipher programs
  f24/f28/f29; plugin outer record `0xB0` contents.
- Dreamina 2.2.0 ships the engine but loads **no** Navi program (the 3 entry points are dead
  std::function vtables) — its risk logic is native, not Navi.
