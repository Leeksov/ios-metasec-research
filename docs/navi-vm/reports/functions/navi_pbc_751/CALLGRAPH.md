# navi_pbc_751 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 15) |
| local functions in module | 14 |
| **reachable from entry** | **1** |
| never reached | 13 |
| host imports used | 10 of 12 |
| call edges | 34 sites, 10 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 13 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 4 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 3 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun13` | `(i64) -> i64` | 2 | 1 fn |
| `env.testFun37` | `(i64, i32) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 15 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 614 | 0 | 0 | 34 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 12 | `func12` | `() -> void  [type 1]` | 1 |
| 13 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 14 | `func14` | `() -> void  [type 1]` | 0 |
| 16 | `func16` | `() -> void  [type 1]` | 58 |
| 17 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 11]` | 45 |
| 18 | `sub0` | `() -> i64  [type 12]` | 3 |
| 19 | `sub1` | `() -> i64  [type 12]` | 3 |
| 20 | `sub2` | `() -> i64  [type 12]` | 3 |
| 21 | `sub3` | `() -> i64  [type 12]` | 3 |
| 22 | `func22` | `(i32) -> void  [type 9]` | 2 |
| 23 | `exit` | `(i32) -> void  [type 9]` | 4 |
| 24 | `func24` | `() -> void  [type 1]` | 15 |
| 25 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 15) →
- `env.memset` ×13  _host_
- `env.testFun7` ×4  _host_
- `env.testFun54` ×3  _host_
- `env.snprintf` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.testFun36` ×2  _host_
- `env.testFun3` ×2  _host_
- `env.testFun13` ×2  _host_
- `env.testFun37` ×1  _host_
