# navi_pbc_1147 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 21) |
| local functions in module | 20 |
| **reachable from entry** | **7** |
| never reached | 13 |
| host imports used | 16 of 18 |
| call edges | 127 sites, 26 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 43 | 2 fn |
| `env.testFun54` | `(i32) -> i64` | 6 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 4 | 1 fn |
| `env.testFun53` | `() -> i32` | 4 | 1 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 3 | 1 fn |
| `env.free` | `(i64) -> void` | 3 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 3 | 2 fn |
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
| 27 | `func27` | `(i64, i64, i64) -> i64  [type 12]` | 70 | 2 | 24 | 2 |
| 24 | `func24` | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | 1 | 16 | 29 |
| 22 | `func22` | `(i64, i64, i32) -> void  [type 13]` | 311 | 1 | 3 | 4 |
| 23 | `func23` | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | 1 | 3 | 0 |
| 25 | `func25` | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | 2 | 2 | 0 |
| 26 | `func26` | `(i64, i64) -> i64  [type 9]` | 70 | 1 | 2 | 0 |
| 21 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 5487 | 0 | 0 | 92 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 18 | `func18` | `() -> void  [type 1]` | 1 |
| 19 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 20 | `func20` | `() -> void  [type 1]` | 0 |
| 28 | `func28` | `() -> void  [type 1]` | 58 |
| 29 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 |
| 30 | `sub0` | `() -> i64  [type 17]` | 3 |
| 31 | `sub1` | `() -> i64  [type 17]` | 3 |
| 32 | `sub2` | `() -> i64  [type 17]` | 3 |
| 33 | `sub3` | `() -> i64  [type 17]` | 3 |
| 34 | `func34` | `(i32) -> void  [type 10]` | 2 |
| 35 | `exit` | `(i32) -> void  [type 10]` | 4 |
| 36 | `func36` | `() -> void  [type 1]` | 15 |
| 37 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 21) →
- `env.memset` ×42  _host_
- `func24` ×16  _local_
- `env.testFun54` ×6  _host_
- `env.testFun53` ×4  _host_
- `env.testFun55` ×4  _host_
- `env.testFun7` ×3  _host_
- `func22` ×3  _local_
- `func23` ×3  _local_
- `env.snprintf` ×2  _host_
- `func26` ×2  _local_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.testFun5` ×1  _host_
- `env.time` ×1  _host_
- `env.testFun98` ×1  _host_
- `env.testFun56` ×1  _host_
- `func25` ×1  _local_

**`func24`** (wasm 24) →
- `func27` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func22`** (wasm 22) →
- `env.memcpy` ×2  _host_
- `func25` ×1  _local_
- `env.memset` ×1  _host_

**`func27`** (wasm 27) →
- `func27` ×2  _local_
