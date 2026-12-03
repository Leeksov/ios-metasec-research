# navi_pbc_1013 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 28) |
| local functions in module | 16 |
| **reachable from entry** | **3** |
| never reached | 13 |
| host imports used | 23 of 25 |
| call edges | 96 sites, 28 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 28 | 1 fn |
| `env.rand` | `() -> i32` | 16 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 6 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.testFun37` | `(i64, i32) -> i32` | 3 | 1 fn |
| `env.time` | `(i64) -> i64` | 3 | 1 fn |
| `env.strlen` | `(i64) -> i64` | 3 | 2 fn |
| `env.malloc` | `(i64) -> i64` | 3 | 2 fn |
| `env.free` | `(i64) -> void` | 3 | 2 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 3 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.testFun13` | `(i64) -> i64` | 2 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.stat` | `(i64, i64) -> i32` | 2 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 2 | 1 fn |
| `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 1 | 1 fn |
| `env.testFun98` | `() -> i32` | 1 | 1 fn |
| `env.opendir` | `(i64) -> i64` | 1 | 1 fn |
| `env.closedir` | `(i64) -> i32` | 1 | 1 fn |
| `env.srand` | `(i32) -> void` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 29 | `func29` | `(i64, i64, i64, i32) -> void  [type 15]` | 415 | 1 | 2 | 21 |
| 30 | `func30` | `(i64, i32, i64, i32) -> i32  [type 16]` | 154 | 1 | 2 | 0 |
| 28 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 1602 | 0 | 0 | 75 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 25 | `func25` | `() -> void  [type 1]` | 1 |
| 26 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 27 | `func27` | `() -> void  [type 1]` | 0 |
| 31 | `func31` | `() -> void  [type 1]` | 58 |
| 32 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 45 |
| 33 | `sub0` | `() -> i64  [type 18]` | 3 |
| 34 | `sub1` | `() -> i64  [type 18]` | 3 |
| 35 | `sub2` | `() -> i64  [type 18]` | 3 |
| 36 | `sub3` | `() -> i64  [type 18]` | 3 |
| 37 | `func37` | `(i32) -> void  [type 10]` | 2 |
| 38 | `exit` | `(i32) -> void  [type 10]` | 4 |
| 39 | `func39` | `() -> void  [type 1]` | 15 |
| 40 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 28) →
- `env.memset` ×28  _host_
- `env.testFun7` ×6  _host_
- `env.testFun54` ×3  _host_
- `env.snprintf` ×3  _host_
- `env.testFun37` ×3  _host_
- `env.time` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.testFun36` ×2  _host_
- `env.testFun3` ×2  _host_
- `env.testFun5` ×2  _host_
- `env.stat` ×2  _host_
- `env.testFun13` ×2  _host_
- `env.strlen` ×2  _host_
- `env.malloc` ×2  _host_
- `func29` ×2  _local_
- `func30` ×2  _local_
- `env.free` ×2  _host_
- `env.opendir` ×1  _host_
- `env.closedir` ×1  _host_
- `env.testFun98` ×1  _host_
- `env.testFun56` ×1  _host_
- `env.srand` ×1  _host_

**`func29`** (wasm 29) →
- `env.rand` ×16  _host_
- `env.memcpy` ×2  _host_
- `env.strlen` ×1  _host_
- `env.malloc` ×1  _host_
- `env.free` ×1  _host_
