# navi_pbc_1105 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 22) |
| local functions in module | 18 |
| **reachable from entry** | **5** |
| never reached | 13 |
| host imports used | 17 of 19 |
| call edges | 104 sites, 24 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 30 | 2 fn |
| `env.testFun54` | `(i32) -> i64` | 6 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 4 | 1 fn |
| `env.testFun53` | `() -> i32` | 4 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 3 | 1 fn |
| `env.free` | `(i64) -> void` | 3 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 3 | 2 fn |
| `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.malloc` | `(i64) -> i64` | 2 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 1 | 1 fn |
| `env.testFun98` | `() -> i32` | 1 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.time` | `(i64) -> i64` | 1 | 1 fn |
| `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 26 | `func26` | `(i64, i64, i64) -> i64  [type 13]` | 70 | 2 | 24 | 2 |
| 25 | `func25` | `(i32, i64, i64, i64, i64) -> void  [type 16]` | 132 | 1 | 10 | 29 |
| 23 | `func23` | `(i64, i64, i32) -> void  [type 14]` | 410 | 1 | 2 | 3 |
| 24 | `func24` | `(i64, i32, i64) -> void  [type 15]` | 148 | 1 | 2 | 0 |
| 22 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 3384 | 0 | 0 | 70 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 19 | `func19` | `() -> void  [type 1]` | 1 |
| 20 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 21 | `func21` | `() -> void  [type 1]` | 0 |
| 27 | `func27` | `() -> void  [type 1]` | 58 |
| 28 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 45 |
| 29 | `sub0` | `() -> i64  [type 18]` | 3 |
| 30 | `sub1` | `() -> i64  [type 18]` | 3 |
| 31 | `sub2` | `() -> i64  [type 18]` | 3 |
| 32 | `sub3` | `() -> i64  [type 18]` | 3 |
| 33 | `func33` | `(i32) -> void  [type 11]` | 2 |
| 34 | `exit` | `(i32) -> void  [type 11]` | 4 |
| 35 | `func35` | `() -> void  [type 1]` | 15 |
| 36 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 22) →
- `env.memset` ×29  _host_
- `func25` ×10  _local_
- `env.testFun54` ×6  _host_
- `env.testFun53` ×4  _host_
- `env.testFun55` ×4  _host_
- `env.testFun7` ×3  _host_
- `env.snprintf` ×2  _host_
- `func23` ×2  _local_
- `func24` ×2  _local_
- `env.deadFun48` ×2  _host_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.testFun5` ×1  _host_
- `env.time` ×1  _host_
- `env.testFun98` ×1  _host_
- `env.testFun56` ×1  _host_

**`func25`** (wasm 25) →
- `func26` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func23`** (wasm 23) →
- `env.memcpy` ×2  _host_
- `env.memset` ×1  _host_

**`func26`** (wasm 26) →
- `func26` ×2  _local_
