# navi_pbc_1097 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 20) |
| local functions in module | 16 |
| **reachable from entry** | **3** |
| never reached | 13 |
| host imports used | 15 of 17 |
| call edges | 98 sites, 19 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 37 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 3 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.free` | `(i64) -> void` | 3 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 3 | 2 fn |
| `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.malloc` | `(i64) -> i64` | 2 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.time` | `(i64) -> i64` | 1 | 1 fn |
| `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 22 | `func22` | `(i64, i64, i64) -> i64  [type 12]` | 70 | 2 | 24 | 2 |
| 21 | `func21` | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | 1 | 10 | 29 |
| 20 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 4866 | 0 | 0 | 67 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 17 | `func17` | `() -> void  [type 1]` | 1 |
| 18 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 19 | `func19` | `() -> void  [type 1]` | 0 |
| 23 | `func23` | `() -> void  [type 1]` | 58 |
| 24 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 14]` | 45 |
| 25 | `sub0` | `() -> i64  [type 15]` | 3 |
| 26 | `sub1` | `() -> i64  [type 15]` | 3 |
| 27 | `sub2` | `() -> i64  [type 15]` | 3 |
| 28 | `sub3` | `() -> i64  [type 15]` | 3 |
| 29 | `func29` | `(i32) -> void  [type 10]` | 2 |
| 30 | `exit` | `(i32) -> void  [type 10]` | 4 |
| 31 | `func31` | `() -> void  [type 1]` | 15 |
| 32 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 20) →
- `env.memset` ×37  _host_
- `func21` ×10  _local_
- `env.testFun54` ×3  _host_
- `env.testFun7` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.snprintf` ×2  _host_
- `env.deadFun48` ×2  _host_
- `env.memcpy` ×2  _host_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.testFun5` ×1  _host_
- `env.time` ×1  _host_

**`func21`** (wasm 21) →
- `func22` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func22`** (wasm 22) →
- `func22` ×2  _local_
