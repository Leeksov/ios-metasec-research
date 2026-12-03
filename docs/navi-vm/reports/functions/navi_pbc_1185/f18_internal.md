# navi_pbc_1185 · func 18 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 18 |
| wasm function index | 38  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i32) -> void  [type 8]` |
| body size | 37 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#18 |

## Frame and locals

- locals: 2 in 4 groups — 1×i32, 0×i64, 1×i32, 0×i64
- frame: **4 slots** (32 bytes), from replaying `sub_31AC164`
- instructions: **2**
- index-stream entries: 8  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 2

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op134` | 1 | 50.0% | 8 |  |
| `op4` | 1 | 50.0% | 24 | call |

## Calls

1 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 0 | s0 | `op4` | void | `wasi_snapshot_preview1.__wasi_proc_exit` | `(i32) -> void` | 0 |

Callees, by frequency: `wasi_snapshot_preview1.__wasi_proc_exit`×1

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
        0  s0     op4   call           void:-  i32:K70=17  i32:L0
        1  s3     op134                
```
