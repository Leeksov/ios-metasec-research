# navi_pbc_833 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 23) |
| local functions in module | 14 |
| **reachable from entry** | **1** |
| never reached | 13 |
| host imports used | 18 of 20 |
| call edges | 70 sites, 18 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 19 | 1 fn |
| `env.rand` | `() -> i32` | 16 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 5 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 4 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun13` | `(i64) -> i64` | 2 | 1 fn |
| `env.time` | `(i64) -> i64` | 2 | 1 fn |
| `env.strlen` | `(i64) -> i64` | 2 | 1 fn |
| `env.malloc` | `(i64) -> i64` | 2 | 1 fn |
| `env.free` | `(i64) -> void` | 2 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 2 | 1 fn |
| `env.testFun37` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.srand` | `(i32) -> void` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 23 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 1668 | 0 | 0 | 70 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 20 | `func20` | `() -> void  [type 1]` | 1 |
| 21 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 22 | `func22` | `() -> void  [type 1]` | 0 |
| 24 | `func24` | `() -> void  [type 1]` | 58 |
| 25 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 |
| 26 | `sub0` | `() -> i64  [type 13]` | 3 |
| 27 | `sub1` | `() -> i64  [type 13]` | 3 |
| 28 | `sub2` | `() -> i64  [type 13]` | 3 |
| 29 | `sub3` | `() -> i64  [type 13]` | 3 |
| 30 | `func30` | `(i32) -> void  [type 7]` | 2 |
| 31 | `exit` | `(i32) -> void  [type 7]` | 4 |
| 32 | `func32` | `() -> void  [type 1]` | 15 |
| 33 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 23) →
- `env.memset` ×19  _host_
- `env.rand` ×16  _host_
- `env.testFun7` ×5  _host_
- `env.snprintf` ×4  _host_
- `env.testFun54` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.testFun36` ×2  _host_
- `env.testFun3` ×2  _host_
- `env.time` ×2  _host_
- `env.testFun13` ×2  _host_
- `env.strlen` ×2  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×2  _host_
- `env.free` ×2  _host_
- `env.testFun5` ×1  _host_
- `env.testFun37` ×1  _host_
- `env.srand` ×1  _host_
