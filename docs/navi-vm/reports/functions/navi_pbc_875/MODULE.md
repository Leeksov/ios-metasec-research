# navi_pbc_875 — module overview

Source: `extracted/plugin/navi_pbc_875.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 16 local, 23 imported |
| types | 18 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 1568 bytes |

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
| 11 | `env` | `time` | func | `(i64) -> i64` |
| 12 | `env` | `strlen` | func | `(i64) -> i64` |
| 13 | `env` | `rand` | func | `() -> i32` |
| 14 | `env` | `malloc` | func | `(i64) -> i64` |
| 15 | `env` | `free` | func | `(i64) -> void` |
| 16 | `env` | `stat` | func | `(i64, i64) -> i32` |
| 17 | `env` | `srand` | func | `(i32) -> void` |
| 18 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 19 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 20 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 21 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 22 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 30 | `(i64, i64, i64) -> i32  [type 16]` |
| `__wasm_apply_data_relocs` | func | 24 | `() -> void  [type 1]` |
| `_initialize` | func | 38 | `() -> void  [type 1]` |
| `byteVMMain` | func | 26 | `() -> void  [type 1]` |
| `exit` | func | 36 | `(i32) -> void  [type 9]` |
| `sub0` | func | 31 | `() -> i64  [type 17]` |
| `sub1` | func | 32 | `() -> i64  [type 17]` |
| `sub2` | func | 33 | `() -> i64  [type 17]` |
| `sub3` | func | 34 | `() -> i64  [type 17]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 67104` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[23]`

> The offset is an **i64** global against a 32-bit table, which the
> WebAssembly spec forbids — this is the single point where V8 rejects
> the reassembled module.

## Data strings

| offset | string |
|---|---|
| 1 | `/System/Library` |
| 17 | `%s,%s,%x,%x` |
| 29 | `/legends` |
| 38 | `%d,%s,%s` |
| 47 | `hello` |
| 53 | `/Frameworks/UnityFramework.framework/UnityFramework` |
| 105 | `0123456789abcdef` |
| 129 | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` |

> Segment base is `global.get 1`. With memory base 65536 and no observed operand value anywhere near it, **operands are not memory addresses**.

## Functions

| local | wasm | export | signature | bytes | instrs | frame | calls |
|---|---|---|---|---|---|---|---|
| 0 | 23 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 24 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 25 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 26 | `byteVMMain` | `() -> void  [type 1]` | 13,144 | 1574 | 5552 | 71 |
| 4 | 27 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 3,296 | 415 | 1473 | 21 |
| 5 | 28 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 1,177 | 154 | 553 | 0 |
| 6 | 29 |  | `() -> void  [type 1]` | 434 | 58 | 203 | 1 |
| 7 | 30 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 342 | 45 | 154 | 1 |
| 8 | 31 | `sub0` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 9 | 32 | `sub1` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 10 | 33 | `sub2` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 11 | 34 | `sub3` | `() -> i64  [type 17]` | 45 | 3 | 9 | 0 |
| 12 | 35 |  | `(i32) -> void  [type 9]` | 38 | 2 | 4 | 1 |
| 13 | 36 | `exit` | `(i32) -> void  [type 9]` | 45 | 4 | 10 | 3 |
| 14 | 37 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 15 | 38 | `_initialize` | `() -> void  [type 1]` | 51 | 5 | 14 | 1 |
