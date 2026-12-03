# navi_pbc_1185 · func 0 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 0 |
| wasm function index | 20  (after 20 imported funcs) |
| export name | — not exported |
| signature | `() -> void  [type 1]` |
| body size | 32 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#0 |

## Frame and locals

- locals: 0 in 4 groups — 0×i32, 0×i64, 0×i32, 0×i64
- frame: **2 slots** (16 bytes), from replaying `sub_31AC164`
- instructions: **1**
- index-stream entries: 8  (of which **7 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 1

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op19` | 1 | 100.0% | 16 | return |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [0]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op19  return         void:-
```
