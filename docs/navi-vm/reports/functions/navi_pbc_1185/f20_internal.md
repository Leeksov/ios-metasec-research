# navi_pbc_1185 · func 20 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 20 |
| wasm function index | 40  (after 20 imported funcs) |
| export name | — not exported |
| signature | `() -> void  [type 1]` |
| body size | 118 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#20 |

## Frame and locals

- locals: 6 in 4 groups — 2×i32, 0×i64, 4×i32, 0×i64
- frame: **49 slots** (392 bytes), from replaying `sub_31AC164`
- instructions: **15**
- index-stream entries: 16  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 8

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 5 | 33.3% | 24 | assign |
| `op235` | 3 | 20.0% | 24 | global.get |
| `op19` | 2 | 13.3% | 16 | return |
| `op126` | 1 | 6.7% | 40 |  |
| `op132` | 1 | 6.7% | 32 | add |
| `op150` | 1 | 6.7% | 32 |  |
| `op56` | 1 | 6.7% | 24 | call_indirect? |
| `op110` | 1 | 6.7% | 40 |  |

## Calls

1 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 10 | s33 | `op56` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | — |

Callees, by frequency: `env.testFun7`×1

## Returns

`op19` (return) at instruction(s): [6, 14]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L2  i32:K8=5
        1  s3     op163 assign         i64:L0  i64:L2
        2  s6     op235 global.get     i64:L2  i32:K17=6
        3  s9     op163 assign         i64:L1  i64:L2
        4  s12    op163 assign         i64:L3  i64:L0
        5  s15    op126                i64:L2  i64:L0  i32*:K17=6  i32*:K13=7
        6  s20    op19  return         void:-
        7  s22    op132 add            i64:L2  i64:L1  i64:K776=18446744073709551608
        8  s26    op163 assign         i64:L1  i64:L2
        9  s29    op150                i64:L2  i64:L2  i64:K0=0
       10  s33    op56  call_indirect? void:-  i64:L2
       11  s36    op163 assign         i64:L2  i64:L1
       12  s39    op235 global.get     i64:L3  i32:K8=5
       13  s42    op110                i64:L1  i64:L3  i32*:K13=7  i32*:K25=14
       14  s47    op19  return         void:-
```
