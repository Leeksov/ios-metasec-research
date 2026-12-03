# navi_pbc_1069 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 23) |
| local functions in module | 18 |
| **reachable from entry** | **5** |
| never reached | 13 |
| host imports used | 18 of 20 |
| call edges | 127 sites, 29 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 33 | 1 fn |
| `env.rand` | `() -> i32` | 16 | 1 fn |
| `env.free` | `(i64) -> void` | 6 | 3 fn |
| `env.malloc` | `(i64) -> i64` | 5 | 3 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 4 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.time` | `(i64) -> i64` | 3 | 1 fn |
| `env.strlen` | `(i64) -> i64` | 3 | 2 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 3 | 2 fn |
| `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.srand` | `(i32) -> void` | 1 | 1 fn |
| `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 27 | `func27` | `(i64, i64, i64) -> i64  [type 12]` | 70 | 2 | 24 | 2 |
| 24 | `func24` | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | 1 | 9 | 29 |
| 25 | `func25` | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | 1 | 2 | 21 |
| 26 | `func26` | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | 1 | 2 | 0 |
| 23 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 2449 | 0 | 0 | 75 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 20 | `func20` | `() -> void  [type 1]` | 1 |
| 21 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 22 | `func22` | `() -> void  [type 1]` | 0 |
| 28 | `func28` | `() -> void  [type 1]` | 58 |
| 29 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 |
| 30 | `sub0` | `() -> i64  [type 17]` | 3 |
| 31 | `sub1` | `() -> i64  [type 17]` | 3 |
| 32 | `sub2` | `() -> i64  [type 17]` | 3 |
| 33 | `sub3` | `() -> i64  [type 17]` | 3 |
| 34 | `func34` | `(i32) -> void  [type 8]` | 2 |
| 35 | `exit` | `(i32) -> void  [type 8]` | 4 |
| 36 | `func36` | `() -> void  [type 1]` | 15 |
| 37 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 23) →
- `env.memset` ×33  _host_
- `func24` ×9  _local_
- `env.testFun7` ×4  _host_
- `env.testFun54` ×3  _host_
- `env.time` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.snprintf` ×2  _host_
- `env.testFun5` ×2  _host_
- `env.deadFun48` ×2  _host_
- `env.strlen` ×2  _host_
- `env.malloc` ×2  _host_
- `func25` ×2  _local_
- `func26` ×2  _local_
- `env.free` ×2  _host_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.srand` ×1  _host_

**`func24`** (wasm 24) →
- `func27` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func25`** (wasm 25) →
- `env.rand` ×16  _host_
- `env.memcpy` ×2  _host_
- `env.strlen` ×1  _host_
- `env.malloc` ×1  _host_
- `env.free` ×1  _host_

**`func27`** (wasm 27) →
- `func27` ×2  _local_
