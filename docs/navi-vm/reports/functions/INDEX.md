# Navi function index

- **36 modules**, **598 function bodies**, **508 distinct** bodies (many are byte-identical across builds)
- **121,435 instructions**, 54 distinct opcodes, 4,084 call sites
- **72 empty bodies** — locals vector only, no instruction stream

Every body decodes with all bytes consumed. Each function file lists the
other builds carrying a byte-identical body, so most of these are the same
function at different versions rather than 600 distinct routines.

## Reading these

Opcodes are a Navi-internal enum, **not** WebAssembly opcode bytes. Arity is
known for all of them (from `sub_31AC164`'s frame table); semantics are known
for `op4` (call) and `op19` (return) only. Signatures, export names, imports,
globals and data come from the stock WASM sections and are exact.

## navi_pbc

[module overview](navi_pbc/MODULE.md) · [call graph from byteVMMain](navi_pbc/CALLGRAPH.md) — 22 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 7282 | [f03_byteVMMain.md](navi_pbc/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 13]` | 311 | [f04_internal.md](navi_pbc/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | [f05_internal.md](navi_pbc/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | [f06_internal.md](navi_pbc/f06_internal.md) |
| 7 |  | `(i64, i64, i64, i32) -> void  [type 16]` | 775 | [f07_internal.md](navi_pbc/f07_internal.md) |
| 8 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | [f08_internal.md](navi_pbc/f08_internal.md) |
| 9 |  | `(i64, i64) -> i64  [type 10]` | 70 | [f09_internal.md](navi_pbc/f09_internal.md) |
| 10 |  | `(i64, i64, i64) -> void  [type 17]` | 360 | [f10_internal.md](navi_pbc/f10_internal.md) |
| 11 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f11_internal.md](navi_pbc/f11_internal.md) |
| 12 |  | `() -> void  [type 1]` | 58 | [f12_internal.md](navi_pbc/f12_internal.md) |
| 13 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 18]` | 45 | [f13___cxa_atexit.md](navi_pbc/f13___cxa_atexit.md) |
| 14 | `sub0` | `() -> i64  [type 19]` | 3 | [f14_sub0.md](navi_pbc/f14_sub0.md) |
| 15 | `sub1` | `() -> i64  [type 19]` | 3 | [f15_sub1.md](navi_pbc/f15_sub1.md) |
| 16 | `sub2` | `() -> i64  [type 19]` | 3 | [f16_sub2.md](navi_pbc/f16_sub2.md) |
| 17 | `sub3` | `() -> i64  [type 19]` | 3 | [f17_sub3.md](navi_pbc/f17_sub3.md) |
| 18 |  | `(i32) -> void  [type 8]` | 2 | [f18_internal.md](navi_pbc/f18_internal.md) |
| 19 | `exit` | `(i32) -> void  [type 8]` | 4 | [f19_exit.md](navi_pbc/f19_exit.md) |
| 20 |  | `() -> void  [type 1]` | 15 | [f20_internal.md](navi_pbc/f20_internal.md) |
| 21 | `_initialize` | `() -> void  [type 1]` | 5 | [f21__initialize.md](navi_pbc/f21__initialize.md) |

## navi_pbc_1013

[module overview](navi_pbc_1013/MODULE.md) · [call graph from byteVMMain](navi_pbc_1013/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1013/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1013/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1013/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1602 | [f03_byteVMMain.md](navi_pbc_1013/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 15]` | 415 | [f04_internal.md](navi_pbc_1013/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 16]` | 154 | [f05_internal.md](navi_pbc_1013/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_1013/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 45 | [f07___cxa_atexit.md](navi_pbc_1013/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 18]` | 3 | [f08_sub0.md](navi_pbc_1013/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 18]` | 3 | [f09_sub1.md](navi_pbc_1013/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 18]` | 3 | [f10_sub2.md](navi_pbc_1013/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 18]` | 3 | [f11_sub3.md](navi_pbc_1013/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 10]` | 2 | [f12_internal.md](navi_pbc_1013/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 10]` | 4 | [f13_exit.md](navi_pbc_1013/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_1013/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_1013/f15__initialize.md) |

## navi_pbc_1014

[module overview](navi_pbc_1014/MODULE.md) · [call graph from byteVMMain](navi_pbc_1014/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1014/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1014/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1014/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1585 | [f03_byteVMMain.md](navi_pbc_1014/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 15]` | 415 | [f04_internal.md](navi_pbc_1014/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 16]` | 154 | [f05_internal.md](navi_pbc_1014/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_1014/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 45 | [f07___cxa_atexit.md](navi_pbc_1014/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 18]` | 3 | [f08_sub0.md](navi_pbc_1014/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 18]` | 3 | [f09_sub1.md](navi_pbc_1014/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 18]` | 3 | [f10_sub2.md](navi_pbc_1014/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 18]` | 3 | [f11_sub3.md](navi_pbc_1014/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 10]` | 2 | [f12_internal.md](navi_pbc_1014/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 10]` | 4 | [f13_exit.md](navi_pbc_1014/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_1014/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_1014/f15__initialize.md) |

## navi_pbc_1031

[module overview](navi_pbc_1031/MODULE.md) · [call graph from byteVMMain](navi_pbc_1031/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1031/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1031/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1031/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1610 | [f03_byteVMMain.md](navi_pbc_1031/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1031/f04_internal.md) |
| 5 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f05_internal.md](navi_pbc_1031/f05_internal.md) |
| 6 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f06_internal.md](navi_pbc_1031/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1031/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1031/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1031/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1031/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1031/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1031/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1031/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 8]` | 2 | [f14_internal.md](navi_pbc_1031/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 8]` | 4 | [f15_exit.md](navi_pbc_1031/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1031/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1031/f17__initialize.md) |

## navi_pbc_1044

[module overview](navi_pbc_1044/MODULE.md) · [call graph from byteVMMain](navi_pbc_1044/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1044/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1044/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1044/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1648 | [f03_byteVMMain.md](navi_pbc_1044/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1044/f04_internal.md) |
| 5 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f05_internal.md](navi_pbc_1044/f05_internal.md) |
| 6 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f06_internal.md](navi_pbc_1044/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1044/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1044/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1044/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1044/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1044/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1044/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1044/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 8]` | 2 | [f14_internal.md](navi_pbc_1044/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 8]` | 4 | [f15_exit.md](navi_pbc_1044/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1044/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1044/f17__initialize.md) |

## navi_pbc_1069

[module overview](navi_pbc_1069/MODULE.md) · [call graph from byteVMMain](navi_pbc_1069/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1069/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1069/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1069/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 2449 | [f03_byteVMMain.md](navi_pbc_1069/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1069/f04_internal.md) |
| 5 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f05_internal.md](navi_pbc_1069/f05_internal.md) |
| 6 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f06_internal.md](navi_pbc_1069/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1069/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1069/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1069/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1069/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1069/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1069/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1069/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 8]` | 2 | [f14_internal.md](navi_pbc_1069/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 8]` | 4 | [f15_exit.md](navi_pbc_1069/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1069/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1069/f17__initialize.md) |

## navi_pbc_1078

[module overview](navi_pbc_1078/MODULE.md) · [call graph from byteVMMain](navi_pbc_1078/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1078/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1078/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1078/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 6629 | [f03_byteVMMain.md](navi_pbc_1078/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1078/f04_internal.md) |
| 5 |  | `(i32, i64) -> void  [type 14]` | 104 | [f05_internal.md](navi_pbc_1078/f05_internal.md) |
| 6 |  | `(i64, i32, i64) -> void  [type 15]` | 148 | [f06_internal.md](navi_pbc_1078/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1078/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1078/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1078/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1078/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1078/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1078/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1078/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 8]` | 2 | [f14_internal.md](navi_pbc_1078/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 8]` | 4 | [f15_exit.md](navi_pbc_1078/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1078/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1078/f17__initialize.md) |

## navi_pbc_1090

[module overview](navi_pbc_1090/MODULE.md) · [call graph from byteVMMain](navi_pbc_1090/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1090/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1090/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1090/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 6596 | [f03_byteVMMain.md](navi_pbc_1090/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1090/f04_internal.md) |
| 5 |  | `(i32, i64) -> void  [type 14]` | 104 | [f05_internal.md](navi_pbc_1090/f05_internal.md) |
| 6 |  | `(i64, i32, i64) -> void  [type 15]` | 148 | [f06_internal.md](navi_pbc_1090/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1090/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1090/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1090/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1090/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1090/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1090/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1090/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 8]` | 2 | [f14_internal.md](navi_pbc_1090/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 8]` | 4 | [f15_exit.md](navi_pbc_1090/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1090/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1090/f17__initialize.md) |

## navi_pbc_1097

[module overview](navi_pbc_1097/MODULE.md) · [call graph from byteVMMain](navi_pbc_1097/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1097/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1097/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1097/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 4866 | [f03_byteVMMain.md](navi_pbc_1097/f03_byteVMMain.md) |
| 4 |  | `(i32, i64, i64, i64, i64) -> void  [type 13]` | 132 | [f04_internal.md](navi_pbc_1097/f04_internal.md) |
| 5 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f05_internal.md](navi_pbc_1097/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_1097/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 14]` | 45 | [f07___cxa_atexit.md](navi_pbc_1097/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 15]` | 3 | [f08_sub0.md](navi_pbc_1097/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 15]` | 3 | [f09_sub1.md](navi_pbc_1097/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 15]` | 3 | [f10_sub2.md](navi_pbc_1097/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 15]` | 3 | [f11_sub3.md](navi_pbc_1097/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 10]` | 2 | [f12_internal.md](navi_pbc_1097/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 10]` | 4 | [f13_exit.md](navi_pbc_1097/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_1097/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_1097/f15__initialize.md) |

## navi_pbc_1105

[module overview](navi_pbc_1105/MODULE.md) · [call graph from byteVMMain](navi_pbc_1105/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1105/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1105/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1105/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 3384 | [f03_byteVMMain.md](navi_pbc_1105/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 14]` | 410 | [f04_internal.md](navi_pbc_1105/f04_internal.md) |
| 5 |  | `(i64, i32, i64) -> void  [type 15]` | 148 | [f05_internal.md](navi_pbc_1105/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 16]` | 132 | [f06_internal.md](navi_pbc_1105/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 13]` | 70 | [f07_internal.md](navi_pbc_1105/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1105/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 17]` | 45 | [f09___cxa_atexit.md](navi_pbc_1105/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 18]` | 3 | [f10_sub0.md](navi_pbc_1105/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 18]` | 3 | [f11_sub1.md](navi_pbc_1105/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 18]` | 3 | [f12_sub2.md](navi_pbc_1105/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 18]` | 3 | [f13_sub3.md](navi_pbc_1105/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 11]` | 2 | [f14_internal.md](navi_pbc_1105/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 11]` | 4 | [f15_exit.md](navi_pbc_1105/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1105/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1105/f17__initialize.md) |

## navi_pbc_1120

[module overview](navi_pbc_1120/MODULE.md) · [call graph from byteVMMain](navi_pbc_1120/CALLGRAPH.md) — 18 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1120/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1120/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1120/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 4604 | [f03_byteVMMain.md](navi_pbc_1120/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 13]` | 410 | [f04_internal.md](navi_pbc_1120/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 151 | [f05_internal.md](navi_pbc_1120/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | [f06_internal.md](navi_pbc_1120/f06_internal.md) |
| 7 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f07_internal.md](navi_pbc_1120/f07_internal.md) |
| 8 |  | `() -> void  [type 1]` | 58 | [f08_internal.md](navi_pbc_1120/f08_internal.md) |
| 9 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f09___cxa_atexit.md](navi_pbc_1120/f09___cxa_atexit.md) |
| 10 | `sub0` | `() -> i64  [type 17]` | 3 | [f10_sub0.md](navi_pbc_1120/f10_sub0.md) |
| 11 | `sub1` | `() -> i64  [type 17]` | 3 | [f11_sub1.md](navi_pbc_1120/f11_sub1.md) |
| 12 | `sub2` | `() -> i64  [type 17]` | 3 | [f12_sub2.md](navi_pbc_1120/f12_sub2.md) |
| 13 | `sub3` | `() -> i64  [type 17]` | 3 | [f13_sub3.md](navi_pbc_1120/f13_sub3.md) |
| 14 |  | `(i32) -> void  [type 10]` | 2 | [f14_internal.md](navi_pbc_1120/f14_internal.md) |
| 15 | `exit` | `(i32) -> void  [type 10]` | 4 | [f15_exit.md](navi_pbc_1120/f15_exit.md) |
| 16 |  | `() -> void  [type 1]` | 15 | [f16_internal.md](navi_pbc_1120/f16_internal.md) |
| 17 | `_initialize` | `() -> void  [type 1]` | 5 | [f17__initialize.md](navi_pbc_1120/f17__initialize.md) |

## navi_pbc_1147

[module overview](navi_pbc_1147/MODULE.md) · [call graph from byteVMMain](navi_pbc_1147/CALLGRAPH.md) — 20 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1147/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1147/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1147/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 5487 | [f03_byteVMMain.md](navi_pbc_1147/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 13]` | 311 | [f04_internal.md](navi_pbc_1147/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | [f05_internal.md](navi_pbc_1147/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | [f06_internal.md](navi_pbc_1147/f06_internal.md) |
| 7 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | [f07_internal.md](navi_pbc_1147/f07_internal.md) |
| 8 |  | `(i64, i64) -> i64  [type 9]` | 70 | [f08_internal.md](navi_pbc_1147/f08_internal.md) |
| 9 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f09_internal.md](navi_pbc_1147/f09_internal.md) |
| 10 |  | `() -> void  [type 1]` | 58 | [f10_internal.md](navi_pbc_1147/f10_internal.md) |
| 11 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f11___cxa_atexit.md](navi_pbc_1147/f11___cxa_atexit.md) |
| 12 | `sub0` | `() -> i64  [type 17]` | 3 | [f12_sub0.md](navi_pbc_1147/f12_sub0.md) |
| 13 | `sub1` | `() -> i64  [type 17]` | 3 | [f13_sub1.md](navi_pbc_1147/f13_sub1.md) |
| 14 | `sub2` | `() -> i64  [type 17]` | 3 | [f14_sub2.md](navi_pbc_1147/f14_sub2.md) |
| 15 | `sub3` | `() -> i64  [type 17]` | 3 | [f15_sub3.md](navi_pbc_1147/f15_sub3.md) |
| 16 |  | `(i32) -> void  [type 10]` | 2 | [f16_internal.md](navi_pbc_1147/f16_internal.md) |
| 17 | `exit` | `(i32) -> void  [type 10]` | 4 | [f17_exit.md](navi_pbc_1147/f17_exit.md) |
| 18 |  | `() -> void  [type 1]` | 15 | [f18_internal.md](navi_pbc_1147/f18_internal.md) |
| 19 | `_initialize` | `() -> void  [type 1]` | 5 | [f19__initialize.md](navi_pbc_1147/f19__initialize.md) |

## navi_pbc_1171

[module overview](navi_pbc_1171/MODULE.md) · [call graph from byteVMMain](navi_pbc_1171/CALLGRAPH.md) — 22 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1171/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1171/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1171/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 5669 | [f03_byteVMMain.md](navi_pbc_1171/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 13]` | 311 | [f04_internal.md](navi_pbc_1171/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | [f05_internal.md](navi_pbc_1171/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | [f06_internal.md](navi_pbc_1171/f06_internal.md) |
| 7 |  | `(i64, i64, i64, i32) -> void  [type 16]` | 769 | [f07_internal.md](navi_pbc_1171/f07_internal.md) |
| 8 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | [f08_internal.md](navi_pbc_1171/f08_internal.md) |
| 9 |  | `(i64, i64) -> i64  [type 10]` | 70 | [f09_internal.md](navi_pbc_1171/f09_internal.md) |
| 10 |  | `(i64, i64, i64) -> void  [type 17]` | 360 | [f10_internal.md](navi_pbc_1171/f10_internal.md) |
| 11 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f11_internal.md](navi_pbc_1171/f11_internal.md) |
| 12 |  | `() -> void  [type 1]` | 58 | [f12_internal.md](navi_pbc_1171/f12_internal.md) |
| 13 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 18]` | 45 | [f13___cxa_atexit.md](navi_pbc_1171/f13___cxa_atexit.md) |
| 14 | `sub0` | `() -> i64  [type 19]` | 3 | [f14_sub0.md](navi_pbc_1171/f14_sub0.md) |
| 15 | `sub1` | `() -> i64  [type 19]` | 3 | [f15_sub1.md](navi_pbc_1171/f15_sub1.md) |
| 16 | `sub2` | `() -> i64  [type 19]` | 3 | [f16_sub2.md](navi_pbc_1171/f16_sub2.md) |
| 17 | `sub3` | `() -> i64  [type 19]` | 3 | [f17_sub3.md](navi_pbc_1171/f17_sub3.md) |
| 18 |  | `(i32) -> void  [type 8]` | 2 | [f18_internal.md](navi_pbc_1171/f18_internal.md) |
| 19 | `exit` | `(i32) -> void  [type 8]` | 4 | [f19_exit.md](navi_pbc_1171/f19_exit.md) |
| 20 |  | `() -> void  [type 1]` | 15 | [f20_internal.md](navi_pbc_1171/f20_internal.md) |
| 21 | `_initialize` | `() -> void  [type 1]` | 5 | [f21__initialize.md](navi_pbc_1171/f21__initialize.md) |

## navi_pbc_1185

[module overview](navi_pbc_1185/MODULE.md) · [call graph from byteVMMain](navi_pbc_1185/CALLGRAPH.md) — 22 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_1185/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_1185/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_1185/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 7282 | [f03_byteVMMain.md](navi_pbc_1185/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i32) -> void  [type 13]` | 311 | [f04_internal.md](navi_pbc_1185/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 159 | [f05_internal.md](navi_pbc_1185/f05_internal.md) |
| 6 |  | `(i32, i64, i64, i64, i64) -> void  [type 15]` | 132 | [f06_internal.md](navi_pbc_1185/f06_internal.md) |
| 7 |  | `(i64, i64, i64, i32) -> void  [type 16]` | 775 | [f07_internal.md](navi_pbc_1185/f07_internal.md) |
| 8 |  | `(i64, i32, i64, i32) -> void  [type 14]` | 103 | [f08_internal.md](navi_pbc_1185/f08_internal.md) |
| 9 |  | `(i64, i64) -> i64  [type 10]` | 70 | [f09_internal.md](navi_pbc_1185/f09_internal.md) |
| 10 |  | `(i64, i64, i64) -> void  [type 17]` | 360 | [f10_internal.md](navi_pbc_1185/f10_internal.md) |
| 11 |  | `(i64, i64, i64) -> i64  [type 12]` | 70 | [f11_internal.md](navi_pbc_1185/f11_internal.md) |
| 12 |  | `() -> void  [type 1]` | 58 | [f12_internal.md](navi_pbc_1185/f12_internal.md) |
| 13 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 18]` | 45 | [f13___cxa_atexit.md](navi_pbc_1185/f13___cxa_atexit.md) |
| 14 | `sub0` | `() -> i64  [type 19]` | 3 | [f14_sub0.md](navi_pbc_1185/f14_sub0.md) |
| 15 | `sub1` | `() -> i64  [type 19]` | 3 | [f15_sub1.md](navi_pbc_1185/f15_sub1.md) |
| 16 | `sub2` | `() -> i64  [type 19]` | 3 | [f16_sub2.md](navi_pbc_1185/f16_sub2.md) |
| 17 | `sub3` | `() -> i64  [type 19]` | 3 | [f17_sub3.md](navi_pbc_1185/f17_sub3.md) |
| 18 |  | `(i32) -> void  [type 8]` | 2 | [f18_internal.md](navi_pbc_1185/f18_internal.md) |
| 19 | `exit` | `(i32) -> void  [type 8]` | 4 | [f19_exit.md](navi_pbc_1185/f19_exit.md) |
| 20 |  | `() -> void  [type 1]` | 15 | [f20_internal.md](navi_pbc_1185/f20_internal.md) |
| 21 | `_initialize` | `() -> void  [type 1]` | 5 | [f21__initialize.md](navi_pbc_1185/f21__initialize.md) |

## navi_pbc_751

[module overview](navi_pbc_751/MODULE.md) · [call graph from byteVMMain](navi_pbc_751/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_751/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_751/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_751/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 614 | [f03_byteVMMain.md](navi_pbc_751/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_751/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 11]` | 45 | [f05___cxa_atexit.md](navi_pbc_751/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 12]` | 3 | [f06_sub0.md](navi_pbc_751/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 12]` | 3 | [f07_sub1.md](navi_pbc_751/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 12]` | 3 | [f08_sub2.md](navi_pbc_751/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 12]` | 3 | [f09_sub3.md](navi_pbc_751/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 9]` | 2 | [f10_internal.md](navi_pbc_751/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 9]` | 4 | [f11_exit.md](navi_pbc_751/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_751/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_751/f13__initialize.md) |

## navi_pbc_822

[module overview](navi_pbc_822/MODULE.md) · [call graph from byteVMMain](navi_pbc_822/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_822/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_822/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_822/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_822/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_822/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_822/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_822/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_822/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_822/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_822/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_822/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_822/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_822/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_822/f13__initialize.md) |

## navi_pbc_830

[module overview](navi_pbc_830/MODULE.md) · [call graph from byteVMMain](navi_pbc_830/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_830/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_830/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_830/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_830/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_830/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_830/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_830/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_830/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_830/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_830/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_830/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_830/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_830/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_830/f13__initialize.md) |

## navi_pbc_831

[module overview](navi_pbc_831/MODULE.md) · [call graph from byteVMMain](navi_pbc_831/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_831/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_831/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_831/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_831/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_831/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_831/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_831/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_831/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_831/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_831/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_831/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_831/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_831/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_831/f13__initialize.md) |

## navi_pbc_832

[module overview](navi_pbc_832/MODULE.md) · [call graph from byteVMMain](navi_pbc_832/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_832/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_832/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_832/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_832/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_832/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_832/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_832/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_832/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_832/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_832/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_832/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_832/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_832/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_832/f13__initialize.md) |

## navi_pbc_833

[module overview](navi_pbc_833/MODULE.md) · [call graph from byteVMMain](navi_pbc_833/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_833/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_833/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_833/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_833/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_833/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_833/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_833/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_833/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_833/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_833/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_833/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_833/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_833/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_833/f13__initialize.md) |

## navi_pbc_834

[module overview](navi_pbc_834/MODULE.md) · [call graph from byteVMMain](navi_pbc_834/CALLGRAPH.md) — 14 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_834/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_834/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_834/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1668 | [f03_byteVMMain.md](navi_pbc_834/f03_byteVMMain.md) |
| 4 |  | `() -> void  [type 1]` | 58 | [f04_internal.md](navi_pbc_834/f04_internal.md) |
| 5 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 12]` | 45 | [f05___cxa_atexit.md](navi_pbc_834/f05___cxa_atexit.md) |
| 6 | `sub0` | `() -> i64  [type 13]` | 3 | [f06_sub0.md](navi_pbc_834/f06_sub0.md) |
| 7 | `sub1` | `() -> i64  [type 13]` | 3 | [f07_sub1.md](navi_pbc_834/f07_sub1.md) |
| 8 | `sub2` | `() -> i64  [type 13]` | 3 | [f08_sub2.md](navi_pbc_834/f08_sub2.md) |
| 9 | `sub3` | `() -> i64  [type 13]` | 3 | [f09_sub3.md](navi_pbc_834/f09_sub3.md) |
| 10 |  | `(i32) -> void  [type 7]` | 2 | [f10_internal.md](navi_pbc_834/f10_internal.md) |
| 11 | `exit` | `(i32) -> void  [type 7]` | 4 | [f11_exit.md](navi_pbc_834/f11_exit.md) |
| 12 |  | `() -> void  [type 1]` | 15 | [f12_internal.md](navi_pbc_834/f12_internal.md) |
| 13 | `_initialize` | `() -> void  [type 1]` | 5 | [f13__initialize.md](navi_pbc_834/f13__initialize.md) |

## navi_pbc_847

[module overview](navi_pbc_847/MODULE.md) · [call graph from byteVMMain](navi_pbc_847/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_847/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_847/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_847/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_847/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_847/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_847/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_847/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_847/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_847/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_847/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_847/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_847/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_847/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_847/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_847/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_847/f15__initialize.md) |

## navi_pbc_850

[module overview](navi_pbc_850/MODULE.md) · [call graph from byteVMMain](navi_pbc_850/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_850/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_850/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_850/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_850/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_850/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_850/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_850/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_850/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_850/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_850/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_850/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_850/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_850/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_850/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_850/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_850/f15__initialize.md) |

## navi_pbc_851

[module overview](navi_pbc_851/MODULE.md) · [call graph from byteVMMain](navi_pbc_851/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_851/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_851/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_851/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_851/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_851/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_851/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_851/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_851/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_851/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_851/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_851/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_851/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_851/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_851/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_851/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_851/f15__initialize.md) |

## navi_pbc_853

[module overview](navi_pbc_853/MODULE.md) · [call graph from byteVMMain](navi_pbc_853/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_853/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_853/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_853/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_853/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_853/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_853/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_853/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_853/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_853/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_853/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_853/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_853/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_853/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_853/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_853/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_853/f15__initialize.md) |

## navi_pbc_855

[module overview](navi_pbc_855/MODULE.md) · [call graph from byteVMMain](navi_pbc_855/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_855/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_855/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_855/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_855/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_855/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_855/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_855/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_855/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_855/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_855/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_855/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_855/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_855/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_855/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_855/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_855/f15__initialize.md) |

## navi_pbc_856

[module overview](navi_pbc_856/MODULE.md) · [call graph from byteVMMain](navi_pbc_856/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_856/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_856/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_856/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_856/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_856/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_856/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_856/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_856/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_856/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_856/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_856/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_856/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_856/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_856/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_856/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_856/f15__initialize.md) |

## navi_pbc_863

[module overview](navi_pbc_863/MODULE.md) · [call graph from byteVMMain](navi_pbc_863/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_863/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_863/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_863/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_863/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_863/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_863/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_863/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_863/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_863/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_863/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_863/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_863/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_863/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_863/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_863/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_863/f15__initialize.md) |

## navi_pbc_864

[module overview](navi_pbc_864/MODULE.md) · [call graph from byteVMMain](navi_pbc_864/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_864/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_864/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_864/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_864/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_864/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_864/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_864/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_864/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_864/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_864/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_864/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_864/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_864/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_864/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_864/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_864/f15__initialize.md) |

## navi_pbc_869

[module overview](navi_pbc_869/MODULE.md) · [call graph from byteVMMain](navi_pbc_869/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_869/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_869/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_869/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_869/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_869/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_869/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_869/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_869/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_869/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_869/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_869/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_869/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_869/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_869/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_869/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_869/f15__initialize.md) |

## navi_pbc_870

[module overview](navi_pbc_870/MODULE.md) · [call graph from byteVMMain](navi_pbc_870/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_870/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_870/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_870/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_870/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_870/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_870/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_870/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_870/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_870/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_870/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_870/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_870/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_870/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_870/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_870/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_870/f15__initialize.md) |

## navi_pbc_871

[module overview](navi_pbc_871/MODULE.md) · [call graph from byteVMMain](navi_pbc_871/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_871/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_871/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_871/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_871/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_871/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_871/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_871/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_871/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_871/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_871/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_871/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_871/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_871/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_871/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_871/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_871/f15__initialize.md) |

## navi_pbc_872

[module overview](navi_pbc_872/MODULE.md) · [call graph from byteVMMain](navi_pbc_872/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_872/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_872/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_872/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_872/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_872/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_872/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_872/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_872/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_872/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_872/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_872/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_872/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_872/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_872/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_872/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_872/f15__initialize.md) |

## navi_pbc_875

[module overview](navi_pbc_875/MODULE.md) · [call graph from byteVMMain](navi_pbc_875/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_875/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_875/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_875/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_875/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_875/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_875/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_875/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_875/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_875/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_875/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_875/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_875/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_875/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_875/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_875/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_875/f15__initialize.md) |

## navi_pbc_889

[module overview](navi_pbc_889/MODULE.md) · [call graph from byteVMMain](navi_pbc_889/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_889/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_889/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_889/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_889/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_889/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_889/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_889/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_889/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_889/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_889/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_889/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_889/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_889/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_889/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_889/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_889/f15__initialize.md) |

## navi_pbc_892

[module overview](navi_pbc_892/MODULE.md) · [call graph from byteVMMain](navi_pbc_892/CALLGRAPH.md) — 16 functions

| local | export | signature | instrs | file |
|---|---|---|---|---|
| 0 |  | `() -> void  [type 1]` | 1 | [f00_internal.md](navi_pbc_892/f00_internal.md) |
| 1 | `__wasm_apply_data_relocs` | `() -> void  [type 1]` | 0 | [f01___wasm_apply_data_relocs.md](navi_pbc_892/f01___wasm_apply_data_relocs.md) |
| 2 |  | `() -> void  [type 1]` | 0 | [f02_internal.md](navi_pbc_892/f02_internal.md) |
| 3 | `byteVMMain` | `() -> void  [type 1]` | 1574 | [f03_byteVMMain.md](navi_pbc_892/f03_byteVMMain.md) |
| 4 |  | `(i64, i64, i64, i32) -> void  [type 14]` | 415 | [f04_internal.md](navi_pbc_892/f04_internal.md) |
| 5 |  | `(i64, i32, i64, i32) -> i32  [type 15]` | 154 | [f05_internal.md](navi_pbc_892/f05_internal.md) |
| 6 |  | `() -> void  [type 1]` | 58 | [f06_internal.md](navi_pbc_892/f06_internal.md) |
| 7 | `__cxa_atexit` | `(i64, i64, i64) -> i32  [type 16]` | 45 | [f07___cxa_atexit.md](navi_pbc_892/f07___cxa_atexit.md) |
| 8 | `sub0` | `() -> i64  [type 17]` | 3 | [f08_sub0.md](navi_pbc_892/f08_sub0.md) |
| 9 | `sub1` | `() -> i64  [type 17]` | 3 | [f09_sub1.md](navi_pbc_892/f09_sub1.md) |
| 10 | `sub2` | `() -> i64  [type 17]` | 3 | [f10_sub2.md](navi_pbc_892/f10_sub2.md) |
| 11 | `sub3` | `() -> i64  [type 17]` | 3 | [f11_sub3.md](navi_pbc_892/f11_sub3.md) |
| 12 |  | `(i32) -> void  [type 9]` | 2 | [f12_internal.md](navi_pbc_892/f12_internal.md) |
| 13 | `exit` | `(i32) -> void  [type 9]` | 4 | [f13_exit.md](navi_pbc_892/f13_exit.md) |
| 14 |  | `() -> void  [type 1]` | 15 | [f14_internal.md](navi_pbc_892/f14_internal.md) |
| 15 | `_initialize` | `() -> void  [type 1]` | 5 | [f15__initialize.md](navi_pbc_892/f15__initialize.md) |
