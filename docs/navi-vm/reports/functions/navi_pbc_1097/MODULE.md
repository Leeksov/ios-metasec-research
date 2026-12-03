# navi_pbc_1097 — module overview

Source: `extracted/plugin/navi_pbc_1097.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 16 local, 17 imported |
| types | 16 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 1352 bytes |

## Imports (the host API surface)

| # | module | name | kind | type |
|---|---|---|---|---|
| 0 | `env` | `deadFun48` | func | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` |
| 1 | `env` | `testFun7` | func | `(i32, i32, i64, i32) -> void` |
| 2 | `env` | `testFun54` | func | `(i32) -> i64` |
| 3 | `env` | `testFun55` | func | `(i32) -> i64` |
| 4 | `env` | `testFun53` | func | `() -> i32` |
| 5 | `env` | `testFun3` | func | `(i64, i32) -> i32` |
| 6 | `env` | `testFun36` | func | `(i64, i32) -> i32` |
| 7 | `env` | `testFun5` | func | `(i64, i32) -> i32` |
| 8 | `env` | `time` | func | `(i64) -> i64` |
| 9 | `env` | `malloc` | func | `(i64) -> i64` |
| 10 | `env` | `free` | func | `(i64) -> void` |
| 11 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 12 | `env` | `testFun135` | func | `(i64, i64, i64, i64) -> i32` |
| 13 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 14 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 15 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 16 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 24 | `(i64, i64, i64) -> i32  [type 14]` |
| `__wasm_apply_data_relocs` | func | 18 | `() -> void  [type 1]` |
| `_initialize` | func | 32 | `() -> void  [type 1]` |
| `byteVMMain` | func | 20 | `() -> void  [type 1]` |
| `exit` | func | 30 | `(i32) -> void  [type 10]` |
| `sub0` | func | 25 | `() -> i64  [type 15]` |
| `sub1` | func | 26 | `() -> i64  [type 15]` |
| `sub2` | func | 27 | `() -> i64  [type 15]` |
| `sub3` | func | 28 | `() -> i64  [type 15]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 66888` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[17]`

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
| 0 | 17 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 18 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 19 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 20 | `byteVMMain` | `() -> void  [type 1]` | 40,951 | 4866 | 17206 | 67 |
| 4 | 21 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 1,053 | 132 | 434 | 29 |
| 5 | 22 |  | `(i64, i64, i64) -> i64  [type 12]` | 553 | 70 | 259 | 2 |
| 6 | 23 |  | `() -> void  [type 1]` | 436 | 58 | 203 | 1 |
| 7 | 24 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 14]` | 341 | 45 | 154 | 1 |
| 8 | 25 | `sub0` | `() -> i64  [type 15]` | 45 | 3 | 9 | 0 |
| 9 | 26 | `sub1` | `() -> i64  [type 15]` | 45 | 3 | 9 | 0 |
| 10 | 27 | `sub2` | `() -> i64  [type 15]` | 45 | 3 | 9 | 0 |
| 11 | 28 | `sub3` | `() -> i64  [type 15]` | 45 | 3 | 9 | 0 |
| 12 | 29 |  | `(i32) -> void  [type 10]` | 37 | 2 | 4 | 1 |
| 13 | 30 | `exit` | `(i32) -> void  [type 10]` | 45 | 4 | 10 | 3 |
| 14 | 31 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 15 | 32 | `_initialize` | `() -> void  [type 1]` | 51 | 5 | 14 | 1 |
