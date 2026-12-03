# navi_pbc_1013 · func 13 · exit

| | |
|---|---|
| build | `navi_pbc_1013` |
| local index | 13 |
| wasm function index | 38  (after 25 imported funcs) |
| export name | `exit` |
| signature | `(i32) -> void  [type 10]` |
| body size | 47 bytes |
| record XOR key | 0x7A (shared by all sections) |

## Frame and locals

- locals: 2 in 4 groups — 1×i32, 0×i64, 1×i32, 0×i64
- frame: **10 slots** (80 bytes), from replaying `sub_31AC164`
- instructions: **4**
- index-stream entries: 8  (of which **4 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 2

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op4` | 3 | 75.0% | 24 | call |
| `op134` | 1 | 25.0% | 8 |  |

## Calls

3 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 0 | s0 | `op4` | void | `func31` | `() -> void` | — |
| 1 | s3 | `op4` | void | `func39` | `() -> void` | — |
| 2 | s6 | `op4` | void | `func37` | `(i32) -> void` | 0 |

Callees, by frequency: `func31`×1, `func39`×1, `func37`×1

## Returns

No `op19`. Control leaves this body some other way.

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op4   call           void:-  i32:K50=31
        1  s3     op4   call           void:-  i32:K356=39
        2  s6     op4   call           void:-  i32:K209=37  i32:L0
        3  s9     op134                
```
