# navi_pbc_1185 — call graph from `byteVMMain`

Built on `op4` = call, with the callee operand resolved through the plugin's
`0x55` record — the varint table `sub_31B32C4` loads into the module at `+0x38`
and `sub_31AC164` case 1 indexes. Validation: **every** call site in this module
resolves, and the argument count matches the callee's parameter count at every
one of them.

| | |
|---|---|
| entry | `byteVMMain` (wasm 23) |
| local functions in module | 22 |
| **reachable from entry** | **9** |
| never reached | 13 |
| host imports used | 18 of 20 |
| call edges | 231 sites, 35 distinct |
| unresolved call sites | 0 |

## Host API actually used

The imports reachable from the entry point — this is what the plugin can do to
the device.

| import | signature | call sites | called by |
|---|---|---|---|
| `env.memset` | `(i64, i32, i64) -> i64` | 59 | 4 fn |
| `env.rand` | `() -> i32` | 45 | 1 fn |
| `env.testFun54` | `(i32) -> i64` | 8 | 1 fn |
| `env.testFun55` | `(i32) -> i64` | 8 | 1 fn |
| `env.memcpy` | `(i64, i64, i64) -> i64` | 7 | 4 fn |
| `env.testFun53` | `() -> i32` | 5 | 1 fn |
| `env.time` | `(i64) -> i64` | 4 | 2 fn |
| `env.testFun7` | `(i32, i32, i64, i32) -> void` | 3 | 1 fn |
| `env.free` | `(i64) -> void` | 3 | 1 fn |
| `env.srand` | `(i32) -> void` | 3 | 1 fn |
| `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun98` | `() -> i32` | 2 | 1 fn |
| `env.malloc` | `(i64) -> i64` | 2 | 1 fn |
| `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 2 | 1 fn |
| `env.testFun3` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun36` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun5` | `(i64, i32) -> i32` | 1 | 1 fn |
| `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 1 | 1 fn |

Imported but never called from this entry point: `env.calloc`, `wasi_snapshot_preview1.__wasi_proc_exit`


## Local functions, ranked by call sites

| wasm | name | signature | instrs | called from | call sites | calls out |
|---|---|---|---|---|---|---|
| 31 | `func31` | `(i64, i64, i64) -> i64  [type 12]` | 70 | 2 | 24 | 2 |
| 26 | `func26` | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | 1 | 18 | 29 |
| 30 | `func30` | `(i64, i64, i64) -> void  [type 17]` | 360 | 1 | 18 | 3 |
| 25 | `func25` | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | 1 | 5 | 0 |
| 24 | `func24` | `(i64, i64, i32) -> void  [type 13]` | 311 | 1 | 3 | 4 |
| 27 | `func27` | `(i64, i64, i64, i32) -> void  [type 16]` | 775 | 1 | 2 | 74 |
| 28 | `func28` | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | 2 | 2 | 0 |
| 29 | `func29` | `(i64, i64) -> i64  [type 10]` | 70 | 1 | 2 | 0 |
| 23 | `byteVMMain` ⟵ entry | `() -> void  [type 1]` | 7282 | 0 | 0 | 119 |

## Not reachable from the entry point

These are in the module but nothing on the `byteVMMain` path calls
them — other exports (`sub0`–`sub3`, `_initialize`, `exit`) are separate
entry points.

| wasm | name | signature | instrs |
|---|---|---|---|
| 20 | `func20` | `() -> void  [type 1]` | 1 |
| 21 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 |
| 22 | `func22` | `() -> void  [type 1]` | 0 |
| 32 | `func32` | `() -> void  [type 1]` | 58 |
| 33 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 18]` | 45 |
| 34 | `sub0` | `() -> i64  [type 19]` | 3 |
| 35 | `sub1` | `() -> i64  [type 19]` | 3 |
| 36 | `sub2` | `() -> i64  [type 19]` | 3 |
| 37 | `sub3` | `() -> i64  [type 19]` | 3 |
| 38 | `func38` | `(i32) -> void  [type 8]` | 2 |
| 39 | `exit` | `(i32) -> void  [type 8]` | 4 |
| 40 | `func40` | `() -> void  [type 1]` | 15 |
| 41 | `_initialize` | `() -> void  [type 1]` | 5 |

## Edges

Each caller with what it calls and how many times.

**`byteVMMain`** (wasm 23) →
- `env.memset` ×54  _host_
- `func26` ×18  _local_
- `env.testFun54` ×8  _host_
- `env.testFun55` ×8  _host_
- `env.testFun53` ×5  _host_
- `func25` ×5  _local_
- `env.testFun7` ×3  _host_
- `func24` ×3  _local_
- `env.snprintf` ×2  _host_
- `func27` ×2  _local_
- `env.testFun98` ×2  _host_
- `env.testFun56` ×2  _host_
- `func29` ×2  _local_
- `env.testFun36` ×1  _host_
- `env.testFun3` ×1  _host_
- `env.testFun5` ×1  _host_
- `env.time` ×1  _host_
- `func28` ×1  _local_

**`func27`** (wasm 27) →
- `env.rand` ×45  _host_
- `func30` ×18  _local_
- `env.time` ×3  _host_
- `env.srand` ×3  _host_
- `env.memcpy` ×3  _host_
- `env.memset` ×2  _host_

**`func26`** (wasm 26) →
- `func31` ×22  _local_
- `env.free` ×3  _host_
- `env.malloc` ×2  _host_
- `env.memcpy` ×1  _host_
- `env.testFun135` ×1  _host_

**`func24`** (wasm 24) →
- `env.memcpy` ×2  _host_
- `func28` ×1  _local_
- `env.memset` ×1  _host_

**`func30`** (wasm 30) →
- `env.memset` ×2  _host_
- `env.memcpy` ×1  _host_

**`func31`** (wasm 31) →
- `func31` ×2  _local_
