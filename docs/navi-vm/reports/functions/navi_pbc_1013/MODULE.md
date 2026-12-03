# navi_pbc_1013 — module overview

Source: `extracted/plugin/navi_pbc_1013.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 16 local, 25 imported |
| types | 19 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 1584 bytes |

## Imports (the host API surface)

| # | module | name | kind | type |
|---|---|---|---|---|
| 0 | `env` | `testFun56` | func | `(i32, i64, i64, i32, i64, i64, i64) -> i32` |
| 1 | `env` | `testFun98` | func | `() -> i32` |
| 2 | `env` | `testFun7` | func | `(i32, i32, i64, i32) -> void` |
| 3 | `env` | `testFun54` | func | `(i32) -> i64` |
| 4 | `env` | `testFun55` | func | `(i32) -> i64` |
| 5 | `env` | `testFun53` | func | `() -> i32` |
| 6 | `env` | `testFun37` | func | `(i64, i32) -> i32` |
| 7 | `env` | `testFun3` | func | `(i64, i32) -> i32` |
| 8 | `env` | `testFun36` | func | `(i64, i32) -> i32` |
| 9 | `env` | `testFun13` | func | `(i64) -> i64` |
| 10 | `env` | `testFun5` | func | `(i64, i32) -> i32` |
| 11 | `env` | `opendir` | func | `(i64) -> i64` |
| 12 | `env` | `closedir` | func | `(i64) -> i32` |
| 13 | `env` | `time` | func | `(i64) -> i64` |
| 14 | `env` | `strlen` | func | `(i64) -> i64` |
| 15 | `env` | `rand` | func | `() -> i32` |
| 16 | `env` | `malloc` | func | `(i64) -> i64` |
| 17 | `env` | `free` | func | `(i64) -> void` |
| 18 | `env` | `stat` | func | `(i64, i64) -> i32` |
| 19 | `env` | `srand` | func | `(i32) -> void` |
| 20 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 21 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 22 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 23 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 24 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 32 | `(i64, i64, i64) -> i32  [type 17]` |
| `__wasm_apply_data_relocs` | func | 26 | `() -> void  [type 1]` |
| `_initialize` | func | 40 | `() -> void  [type 1]` |
| `byteVMMain` | func | 28 | `() -> void  [type 1]` |
| `exit` | func | 38 | `(i32) -> void  [type 10]` |
| `sub0` | func | 33 | `() -> i64  [type 18]` |
| `sub1` | func | 34 | `() -> i64  [type 18]` |
| `sub2` | func | 35 | `() -> i64  [type 18]` |
| `sub3` | func | 36 | `() -> i64  [type 18]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 67120` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[25]`

> The offset is an **i64** global against a 32-bit table, which the
> WebAssembly spec forbids — this is the single point where V8 rejects
> the reassembled module.

## Data strings

| offset | string |
|---|---|
| 1 | `/System/Library` |
| 17 | `%s,%s,%x,%x` |
| 29 | `/Frameworks` |
| 41 | `/legends` |
| 50 | `%d,%s,%s` |
| 59 | `hello` |
| 65 | `/Frameworks/UnityFramework.framework/UnityFramework` |
| 117 | `0123456789abcdef` |
| 145 | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` |

> Segment base is `global.get 1`. With memory base 65536 and no observed operand value anywhere near it, **operands are not memory addresses**.

## Functions

| local | wasm | export | signature | bytes | instrs | frame | calls |
|---|---|---|---|---|---|---|---|
| 0 | 25 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 26 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 27 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 28 | `byteVMMain` | `() -> void  [type 1]` | 13,395 | 1602 | 5649 | 75 |
| 4 | 29 |  | `(i64, i64, i64, i32) -> void  [type 15]` | 3,297 | 415 | 1473 | 21 |
| 5 | 30 |  | `(i64, i32, i64, i32) -> i32  [type 16]` | 1,179 | 154 | 553 | 0 |
| 6 | 31 |  | `() -> void  [type 1]` | 434 | 58 | 203 | 1 |
| 7 | 32 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 343 | 45 | 154 | 1 |
| 8 | 33 | `sub0` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 9 | 34 | `sub1` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 10 | 35 | `sub2` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 11 | 36 | `sub3` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 12 | 37 |  | `(i32) -> void  [type 10]` | 37 | 2 | 4 | 1 |
| 13 | 38 | `exit` | `(i32) -> void  [type 10]` | 47 | 4 | 10 | 3 |
| 14 | 39 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 15 | 40 | `_initialize` | `() -> void  [type 1]` | 52 | 5 | 14 | 1 |
