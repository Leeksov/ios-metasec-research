# navi_pbc_1185 · func 19 · exit

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 19 |
| wasm function index | 39  (after 20 imported funcs) |
| export name | `exit` |
| signature | `(i32) -> void  [type 8]` |
| body size | 45 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#19 |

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
| 0 | s0 | `op4` | void | `func32` | `() -> void` | — |
| 1 | s3 | `op4` | void | `func40` | `() -> void` | — |
| 2 | s6 | `op4` | void | `func38` | `(i32) -> void` | 0 |

Callees, by frequency: `func32`×1, `func40`×1, `func38`×1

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
        0  s0     op4   call           void:-  i32:K23=32
        1  s3     op4   call           void:-  i32:K62=40
        2  s6     op4   call           void:-  i32:K93=38  i32:L0
        3  s9     op134                
```
