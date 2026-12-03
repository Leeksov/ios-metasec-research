# navi_pbc_834 — module overview

Source: `extracted/plugin/navi_pbc_834.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 14 local, 20 imported |
| types | 14 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 1048 bytes |

## Imports (the host API surface)

| # | module | name | kind | type |
|---|---|---|---|---|
| 0 | `env` | `testFun7` | func | `(i32, i32, i64, i32) -> void` |
| 1 | `env` | `testFun54` | func | `(i32) -> i64` |
| 2 | `env` | `testFun55` | func | `(i32) -> i64` |
| 3 | `env` | `testFun53` | func | `() -> i32` |
| 4 | `env` | `testFun37` | func | `(i64, i32) -> i32` |
| 5 | `env` | `testFun3` | func | `(i64, i32) -> i32` |
| 6 | `env` | `testFun36` | func | `(i64, i32) -> i32` |
| 7 | `env` | `testFun13` | func | `(i64) -> i64` |
| 8 | `env` | `testFun5` | func | `(i64, i32) -> i32` |
| 9 | `env` | `time` | func | `(i64) -> i64` |
| 10 | `env` | `strlen` | func | `(i64) -> i64` |
| 11 | `env` | `rand` | func | `() -> i32` |
| 12 | `env` | `malloc` | func | `(i64) -> i64` |
| 13 | `env` | `free` | func | `(i64) -> void` |
| 14 | `env` | `srand` | func | `(i32) -> void` |
| 15 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 16 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 17 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 18 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 19 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 25 | `(i64, i64, i64) -> i32  [type 12]` |
| `__wasm_apply_data_relocs` | func | 21 | `() -> void  [type 1]` |
| `_initialize` | func | 33 | `() -> void  [type 1]` |
| `byteVMMain` | func | 23 | `() -> void  [type 1]` |
| `exit` | func | 31 | `(i32) -> void  [type 7]` |
| `sub0` | func | 26 | `() -> i64  [type 13]` |
| `sub1` | func | 27 | `() -> i64  [type 13]` |
| `sub2` | func | 28 | `() -> i64  [type 13]` |
| `sub3` | func | 29 | `() -> i64  [type 13]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 66584` |
| 5 | i64 | var | `i64.const 0` |
| 6 | i64 | var | `i64.const 0` |
| 7 | i64 | var | `i64.const 1` |

> `sub_31B33C4` requires every global to be `i64` with an `i64.const`
> initialiser and copies the constants into the instance.

## Element segments

- table 0, offset `global.get 3`, funcs `[20]`

> The offset is an **i64** global against a 32-bit table, which the
> WebAssembly spec forbids — this is the single point where V8 rejects
> the reassembled module.

## Data strings

| offset | string |
|---|---|
| 1 | `/System/Library` |
| 17 | `%02x` |
| 22 | `%s,%s,%x,%x` |
| 34 | `/legends` |
| 43 | `%d,%s,%s` |
| 52 | `hello` |
| 58 | `/Frameworks/UnityFramework.framework/UnityFramework` |
| 110 | `0123456789abcdef` |
| 129 | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` |

> Segment base is `global.get 1`. With memory base 65536 and no observed operand value anywhere near it, **operands are not memory addresses**.

## Functions

| local | wasm | export | signature | bytes | instrs | frame | calls |
|---|---|---|---|---|---|---|---|
| 0 | 20 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 21 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 22 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 23 | `byteVMMain` | `() -> void  [type 1]` | 13,860 | 1668 | 5928 | 70 |
| 4 | 24 |  | `() -> void  [type 1]` | 436 | 58 | 203 | 1 |
| 5 | 25 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 342 | 45 | 154 | 1 |
| 6 | 26 | `sub0` | `() -> i64  [type 13]` | 45 | 3 | 9 | 0 |
| 7 | 27 | `sub1` | `() -> i64  [type 13]` | 45 | 3 | 9 | 0 |
| 8 | 28 | `sub2` | `() -> i64  [type 13]` | 45 | 3 | 9 | 0 |
| 9 | 29 | `sub3` | `() -> i64  [type 13]` | 45 | 3 | 9 | 0 |
| 10 | 30 |  | `(i32) -> void  [type 7]` | 37 | 2 | 4 | 1 |
| 11 | 31 | `exit` | `(i32) -> void  [type 7]` | 45 | 4 | 10 | 3 |
| 12 | 32 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 13 | 33 | `_initialize` | `() -> void  [type 1]` | 52 | 5 | 14 | 1 |
