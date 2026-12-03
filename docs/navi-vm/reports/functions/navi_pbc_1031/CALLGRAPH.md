# navi_pbc_1031 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 24) |
| local functions in module | 18 |
| **reachable from entry** | **5** |
| never reached | 13 |
| host imports used | 19 of 21 |
| call edges | 121 sites, 30 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 28 | 1 fn |
| `env.rand` | `() -> i32` | 16 | 1 fn |
| `env.free` | `(i64) -> void` | 6 | 3 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 5 | 1 fn |
| `env.malloc` | `(i64) -> i64` | 5 | 3 fn |
| `env.testFun54` | `(i32) -> i64` | 3 | 1 fn |
| `env.time` | `(i64) -> i64` | 3 | 1 fn |
| `env.strlen` | `(i64) -> i64` | 3 | 2 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 3 | 2 fn |
| `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 2 | 1 fn |
| `env.testFun53` | `() -> i32` | 2 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 2 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun37` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.srand` | `(i32) -> void` | 1 | 1 fn |
| `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 28 | `func28` | `(i64, i64, i64) -> i64  [type 12]` | 70 | 2 | 24 | 2 |
| 25 | `func25` | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | 1 | 6 | 29 |
| 26 | `func26` | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | 1 | 2 | 21 |
| 27 | `func27` | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | 1 | 2 | 0 |
| 24 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 1610 | 0 | 0 | 69 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 21 | `func21` | `() -> void  [type 1]` | 1 |
| 22 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 23 | `func23` | `() -> void  [type 1]` | 0 |
| 29 | `func29` | `() -> void  [type 1]` | 58 |
| 30 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 |
| 31 | `sub0` | `() -> i64  [type 17]` | 3 |
| 32 | `sub1` | `() -> i64  [type 17]` | 3 |
| 33 | `sub2` | `() -> i64  [type 17]` | 3 |
| 34 | `sub3` | `() -> i64  [type 17]` | 3 |
| 35 | `func35` | `(i32) -> void  [type 8]` | 2 |
| 36 | `exit` | `(i32) -> void  [type 8]` | 4 |
| 37 | `func37` | `() -> void  [type 1]` | 15 |
| 38 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 24) →
- `env.memset` ×28  _host_
- `func25` ×6  _local_
- `env.testFun7` ×5  _host_
- `env.testFun54` ×3  _host_
- `env.time` ×3  _host_
- `env.testFun53` ×2  _host_
- `env.testFun55` ×2  _host_
- `env.snprintf` ×2  _host_
- `env.testFun5` ×2  _host_
- `env.deadFun48` ×2  _host_
- `env.strlen` ×2  _host_
- `env.malloc` ×2  _host_
- `func26` ×2  _local_
- `func27` ×2  _local_
- `env.free` ×2  _host_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.testFun37` ×1  _host_
- `env.srand` ×1  _host_

**`func25`** (wasm 25) →
- `func28` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func26`** (wasm 26) →
- `env.rand` ×16  _host_
- `env.memcpy` ×2  _host_
- `env.strlen` ×1  _host_
- `env.malloc` ×1  _host_
- `env.free` ×1  _host_

**`func28`** (wasm 28) →
- `func28` ×2  _local_
