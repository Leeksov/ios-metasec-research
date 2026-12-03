# navi_pbc_1105 — module overview

Source: `extracted/plugin/navi_pbc_1105.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 18 local, 19 imported |
| types | 19 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 3320 bytes |

## Imports (the host API surface)

| # | module | name | kind | type |
|---|---|---|---|---|
| 0 | `env` | `testFun56` | func | `(i32, i64, i64, i32, i64, i64, i64) -> i32` |
| 1 | `env` | `testFun98` | func | `() -> i32` |
| 2 | `env` | `deadFun48` | func | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` |
| 3 | `env` | `testFun7` | func | `(i32, i32, i64, i32) -> void` |
| 4 | `env` | `testFun54` | func | `(i32) -> i64` |
| 5 | `env` | `testFun55` | func | `(i32) -> i64` |
| 6 | `env` | `testFun53` | func | `() -> i32` |
| 7 | `env` | `testFun3` | func | `(i64, i32) -> i32` |
| 8 | `env` | `testFun36` | func | `(i64, i32) -> i32` |
| 9 | `env` | `testFun5` | func | `(i64, i32) -> i32` |
| 10 | `env` | `time` | func | `(i64) -> i64` |
| 11 | `env` | `malloc` | func | `(i64) -> i64` |
| 12 | `env` | `free` | func | `(i64) -> void` |
| 13 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 14 | `env` | `testFun135` | func | `(i64, i64, i64, i64) -> i32` |
| 15 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 16 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 17 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 18 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 28 | `(i64, i64, i64) -> i32  [type 17]` |
| `__wasm_apply_data_relocs` | func | 20 | `() -> void  [type 1]` |
| `_initialize` | func | 36 | `() -> void  [type 1]` |
| `byteVMMain` | func | 22 | `() -> void  [type 1]` |
| `exit` | func | 34 | `(i32) -> void  [type 11]` |
| `sub0` | func | 29 | `() -> i64  [type 18]` |
| `sub1` | func | 30 | `() -> i64  [type 18]` |
| `sub2` | func | 31 | `() -> i64  [type 18]` |
| `sub3` | func | 32 | `() -> i64  [type 18]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 68856` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[19]`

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
| 0 | 19 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 20 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 21 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 22 | `byteVMMain` | `() -> void  [type 1]` | 28,426 | 3384 | 11873 | 70 |
| 4 | 23 |  | `(i64, i64, i32) -> void  [type 14]` | 3,314 | 410 | 1451 | 3 |
| 5 | 24 |  | `(i64, i32, i64) -> void  [type 15]` | 1,133 | 148 | 533 | 0 |
| 6 | 25 |  | `(i32, i64, i64, i64, i64) -> void  [type 16]` | 1,053 | 132 | 434 | 29 |
| 7 | 26 |  | `(i64, i64, i64) -> i64  [type 13]` | 553 | 70 | 259 | 2 |
| 8 | 27 |  | `() -> void  [type 1]` | 436 | 58 | 203 | 1 |
| 9 | 28 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 342 | 45 | 154 | 1 |
| 10 | 29 | `sub0` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 11 | 30 | `sub1` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 12 | 31 | `sub2` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 13 | 32 | `sub3` | `() -> i64  [type 18]` | 45 | 3 | 9 | 0 |
| 14 | 33 |  | `(i32) -> void  [type 11]` | 37 | 2 | 4 | 1 |
| 15 | 34 | `exit` | `(i32) -> void  [type 11]` | 45 | 4 | 10 | 3 |
| 16 | 35 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 17 | 36 | `_initialize` | `() -> void  [type 1]` | 51 | 5 | 14 | 1 |
