# navi_pbc_1147 — module overview

Source: `extracted/plugin/navi_pbc_1147.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 20 local, 18 imported |
| types | 18 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 3368 bytes |

## Imports (the host API surface)

| # | module | name | kind | type |
|---|---|---|---|---|
| 0 | `env` | `testFun56` | func | `(i32, i64, i64, i32, i64, i64, i64) -> i32` |
| 1 | `env` | `testFun98` | func | `() -> i32` |
| 2 | `env` | `testFun7` | func | `(i32, i32, i64, i32) -> void` |
| 3 | `env` | `testFun54` | func | `(i32) -> i64` |
| 4 | `env` | `testFun55` | func | `(i32) -> i64` |
| 5 | `env` | `testFun53` | func | `() -> i32` |
| 6 | `env` | `testFun3` | func | `(i64, i32) -> i32` |
| 7 | `env` | `testFun36` | func | `(i64, i32) -> i32` |
| 8 | `env` | `testFun5` | func | `(i64, i32) -> i32` |
| 9 | `env` | `time` | func | `(i64) -> i64` |
| 10 | `env` | `malloc` | func | `(i64) -> i64` |
| 11 | `env` | `free` | func | `(i64) -> void` |
| 12 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 13 | `env` | `testFun135` | func | `(i64, i64, i64, i64) -> i32` |
| 14 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 15 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 16 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 17 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 29 | `(i64, i64, i64) -> i32  [type 16]` |
| `__wasm_apply_data_relocs` | func | 19 | `() -> void  [type 1]` |
| `_initialize` | func | 37 | `() -> void  [type 1]` |
| `byteVMMain` | func | 21 | `() -> void  [type 1]` |
| `exit` | func | 35 | `(i32) -> void  [type 10]` |
| `sub0` | func | 30 | `() -> i64  [type 17]` |
| `sub1` | func | 31 | `() -> i64  [type 17]` |
| `sub2` | func | 32 | `() -> i64  [type 17]` |
| `sub3` | func | 33 | `() -> i64  [type 17]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 68904` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[18]`

> The offset is an **i64** global against a 32-bit table, which the
> WebAssembly spec forbids — this is the single point where V8 rejects
> the reassembled module.

## Data strings

| offset | string |
|---|---|
| 1 | `/System/Library` |
| 17 | `%s,%s,%x,%x` |
| 29 | `%d,%s,%s` |
| 38 | `UnityFramework.framework/UnityFramework` |
| 78 | `0123456789abcdef` |
| 97 | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` |

> Segment base is `global.get 1`. With memory base 65536 and no observed operand value anywhere near it, **operands are not memory addresses**.

## Functions

| local | wasm | export | signature | bytes | instrs | frame | calls |
|---|---|---|---|---|---|---|---|
| 0 | 18 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 19 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 20 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 21 | `byteVMMain` | `() -> void  [type 1]` | 46,398 | 5487 | 19489 | 92 |
| 4 | 22 |  | `(i64, i64, i32) -> void  [type 13]` | 2,498 | 311 | 1111 | 4 |
| 5 | 23 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 1,218 | 159 | 573 | 0 |
| 6 | 24 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 1,054 | 132 | 434 | 29 |
| 7 | 25 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 762 | 103 | 357 | 0 |
| 8 | 26 |  | `(i64, i64) -> i64  [type 9]` | 540 | 70 | 255 | 0 |
| 9 | 27 |  | `(i64, i64, i64) -> i64  [type 12]` | 557 | 70 | 259 | 2 |
| 10 | 28 |  | `() -> void  [type 1]` | 437 | 58 | 203 | 1 |
| 11 | 29 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 342 | 45 | 154 | 1 |
| 12 | 30 | `sub0` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 13 | 31 | `sub1` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 14 | 32 | `sub2` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 15 | 33 | `sub3` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 16 | 34 |  | `(i32) -> void  [type 10]` | 37 | 2 | 4 | 1 |
| 17 | 35 | `exit` | `(i32) -> void  [type 10]` | 45 | 4 | 10 | 3 |
| 18 | 36 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 19 | 37 | `_initialize` | `() -> void  [type 1]` | 51 | 5 | 14 | 1 |
