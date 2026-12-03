# navi_pbc_1185 · func 14 · sub0

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 14 |
| wasm function index | 34  (after 20 imported funcs) |
| export name | `sub0` |
| signature | `() -> i64  [type 19]` |
| body size | 45 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#14 |

## Frame and locals

- locals: 1 in 4 groups — 0×i32, 0×i64, 1×i32, 0×i64
- frame: **9 slots** (72 bytes), from replaying `sub_31AC164`
- instructions: **3**
- index-stream entries: 8  (of which **5 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 3

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op19` | 1 | 33.3% | 16 | return |
| `op235` | 1 | 33.3% | 24 | global.get |
| `op150` | 1 | 33.3% | 32 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [2]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L0  i32:K0=0
        1  s3     op150                i64:L0  i64:L0  i64:K0=0
        2  s7     op19  return         i64:L0
```
