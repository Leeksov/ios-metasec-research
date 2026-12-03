# navi_pbc_1014 · func 15 · _initialize

| | |
|---|---|
| build | `navi_pbc_1014` |
| local index | 15 |
| wasm function index | 40  (after 25 imported funcs) |
| export name | `_initialize` |
| signature | `() -> void  [type 1]` |
| body size | 52 bytes |
| record XOR key | 0xA4 (shared by all sections) |

## Frame and locals

- locals: 1 in 4 groups — 0×i32, 0×i64, 1×i32, 0×i64
- frame: **14 slots** (112 bytes), from replaying `sub_31AC164`
- instructions: **5**
- index-stream entries: 8  (of which **3 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 4

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op19` | 2 | 40.0% | 16 | return |
| `op4` | 1 | 20.0% | 24 | call |
| `op235` | 1 | 20.0% | 24 | global.get |
| `op22` | 1 | 20.0% | 32 | br_if |

## Calls

1 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 3 | s9 | `op4` | void | `func25` | `() -> void` | — |

Callees, by frequency: `func25`×1

## Returns

`op19` (return) at instruction(s): [2, 4]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L0  i32:K11=7
        1  s3     op22  br_if          i64:L0  i32:K13=3  i32:K2=2
        2  s7     op19  return         void:-
        3  s9     op4   call           void:-  i32:K206=25
        4  s12    op19  return         void:-
```
