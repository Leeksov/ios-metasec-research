# navi_pbc_1185 — module overview

Source: `extracted/plugin/navi_pbc_1185.e0.voice_plugin.plugin`

| | |
|---|---|
| functions | 22 local, 20 imported |
| types | 20 |
| memory | min 1 pages, flags 0x04 (memory64) |
| table | ('funcref', 1, None, 0) |
| globals | 8 |
| data | 8128 bytes |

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
| 12 | `env` | `rand` | func | `() -> i32` |
| 13 | `env` | `srand` | func | `(i32) -> void` |
| 14 | `env` | `snprintf` | func | `(i64, i64, i64, i64) -> i32` |
| 15 | `env` | `testFun135` | func | `(i64, i64, i64, i64) -> i32` |
| 16 | `env` | `calloc` | func | `(i64, i64) -> i64` |
| 17 | `wasi_snapshot_preview1` | `__wasi_proc_exit` | func | `(i32) -> void` |
| 18 | `env` | `memset` | func | `(i64, i32, i64) -> i64` |
| 19 | `env` | `memcpy` | func | `(i64, i64, i64) -> i64` |

## Exports

| name | kind | index | signature |
|---|---|---|---|
| `__cxa_atexit` | func | 33 | `(i64, i64, i64) -> i32  [type 18]` |
| `__wasm_apply_data_relocs` | func | 21 | `() -> void  [type 1]` |
| `_initialize` | func | 41 | `() -> void  [type 1]` |
| `byteVMMain` | func | 23 | `() -> void  [type 1]` |
| `exit` | func | 39 | `(i32) -> void  [type 8]` |
| `sub0` | func | 34 | `() -> i64  [type 19]` |
| `sub1` | func | 35 | `() -> i64  [type 19]` |
| `sub2` | func | 36 | `() -> i64  [type 19]` |
| `sub3` | func | 37 | `() -> i64  [type 19]` |
| `_` | global | 4 | `` |

## Globals

| # | type | mut | init |
|---|---|---|---|
| 0 | i64 | var | `i64.const 65535` |
| 1 | i64 | const | `i64.const 65536` |
| 2 | i64 | const | `i64.const 1` |
| 3 | i64 | const | `i64.const 1` |
| 4 | i64 | var | `i64.const 73664` |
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
| 17 | `%s,%s,%x,%x` |
| 29 | `%d,%s,%s` |
| 38 | `UnityFramework.framework/UnityFramework` |
| 78 | `0123456789abcdef` |
| 97 | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` |
| 239 | `;=*h` |

> Segment base is `global.get 1`. With memory base 65536 and no observed operand value anywhere near it, **operands are not memory addresses**.

## Functions

| local | wasm | export | signature | bytes | instrs | frame | calls |
|---|---|---|---|---|---|---|---|
| 0 | 20 |  | `() -> void  [type 1]` | 32 | 1 | 2 | 0 |
| 1 | 21 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 2 | 22 |  | `() -> void  [type 1]` | 9 | 0 | 0 | 0 |
| 3 | 23 | `byteVMMain` | `() -> void  [type 1]` | 61,281 | 7282 | 25666 | 119 |
| 4 | 24 |  | `(i64, i64, i32) -> void  [type 13]` | 2,502 | 311 | 1111 | 4 |
| 5 | 25 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 1,217 | 159 | 573 | 0 |
| 6 | 26 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 1,054 | 132 | 434 | 29 |
| 7 | 27 |  | `(i64, i64, i64, i32) -> void  [type 16]` | 6,539 | 775 | 2813 | 74 |
| 8 | 28 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 765 | 103 | 357 | 0 |
| 9 | 29 |  | `(i64, i64) -> i64  [type 10]` | 541 | 70 | 255 | 0 |
| 10 | 30 |  | `(i64, i64, i64) -> void  [type 17]` | 2,974 | 360 | 1330 | 3 |
| 11 | 31 |  | `(i64, i64, i64) -> i64  [type 12]` | 558 | 70 | 259 | 2 |
| 12 | 32 |  | `() -> void  [type 1]` | 441 | 58 | 203 | 1 |
| 13 | 33 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 18]` | 344 | 45 | 154 | 1 |
| 14 | 34 | `sub0` | `() -> i64  [type 19]` | 45 | 3 | 9 | 0 |
| 15 | 35 | `sub1` | `() -> i64  [type 19]` | 45 | 3 | 9 | 0 |
| 16 | 36 | `sub2` | `() -> i64  [type 19]` | 45 | 3 | 9 | 0 |
| 17 | 37 | `sub3` | `() -> i64  [type 19]` | 45 | 3 | 9 | 0 |
| 18 | 38 |  | `(i32) -> void  [type 8]` | 37 | 2 | 4 | 1 |
| 19 | 39 | `exit` | `(i32) -> void  [type 8]` | 45 | 4 | 10 | 3 |
| 20 | 40 |  | `() -> void  [type 1]` | 118 | 15 | 49 | 1 |
| 21 | 41 | `_initialize` | `() -> void  [type 1]` | 51 | 5 | 14 | 1 |
