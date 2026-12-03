# navi_pbc_1185 · func 12 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 12 |
| wasm function index | 32  (after 20 imported funcs) |
| export name | — not exported |
| signature | `() -> void  [type 1]` |
| body size | 441 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#12 |

## Frame and locals

- locals: 10 in 4 groups — 4×i32, 0×i64, 6×i32, 0×i64
- frame: **203 slots** (1624 bytes), from replaying `sub_31AC164`
- instructions: **58**
- index-stream entries: 64  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 16

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 16 | 27.6% | 24 | assign |
| `op132` | 13 | 22.4% | 32 | add |
| `op235` | 6 | 10.3% | 24 | global.get |
| `op150` | 6 | 10.3% | 32 |  |
| `op98` | 3 | 5.2% | 32 |  |
| `op19` | 2 | 3.4% | 16 | return |
| `op37` | 2 | 3.4% | 16 | br |
| `op142` | 2 | 3.4% | 32 |  |
| `op56` | 1 | 1.7% | 24 | call_indirect? |
| `op22` | 1 | 1.7% | 32 | br_if |
| `op78` | 1 | 1.7% | 40 |  |
| `op180` | 1 | 1.7% | 32 |  |
| `op158` | 1 | 1.7% | 40 |  |
| `op10` | 1 | 1.7% | 24 |  |
| `op55` | 1 | 1.7% | 40 |  |
| `op202` | 1 | 1.7% | 32 |  |

## Calls

1 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 42 | s149 | `op56` | void | `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 4 |

Callees, by frequency: `env.testFun135`×1

## Returns

`op19` (return) at instruction(s): [5, 57]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L4  i32:K1=1
        1  s3     op132 add            i64:L4  i64:L4  i64:K119=7592
        2  s7     op150                i64:L4  i64:L4  i64:K0=0
        3  s11    op163 assign         i64:L0  i64:L4
        4  s14    op22  br_if          i64:L4  i32:K17=6  i32:K8=5
        5  s18    op19  return         void:-
        6  s20    op235 global.get     i64:L4  i32:K1=1
        7  s23    op132 add            i64:L4  i64:L4  i64:K138=7600
        8  s27    op142                i32:L4  i64:L4  i64:K0=0
        9  s31    op163 assign         i32:L1  i32:L4
       10  s34    op37  br             i32:K43=11
       11  s36    op235 global.get     i64:L4  i32:K1=1
       12  s39    op132 add            i64:L4  i64:L4  i64:K138=7600
       13  s43    op132 add            i32:L5  i32:L1  i32:K31=4294967295
       14  s47    op163 assign         i32:L2  i32:L5
       15  s50    op98                 i32:L5  i64:L4  i64:K0=0
       16  s54    op163 assign         i32:L4  i32:L1
       17  s57    op78                 i32:L1  i32:K1=1  i32*:K10=18  i32*:K26=30
       18  s62    op235 global.get     i64:L4  i32:K1=1
       19  s65    op163 assign         i64:L3  i64:L4
       20  s68    op150                i64:L4  i64:L0  i64:K0=0
       21  s72    op163 assign         i64:L0  i64:L4
       22  s75    op163 assign         i32:L1  i32:K23=32
       23  s78    op132 add            i64:L4  i64:L3  i64:K138=7600
       24  s82    op98                 i32:K23=32  i64:L4  i64:K0=0
       25  s86    op132 add            i64:L4  i64:L3  i64:K119=7592
       26  s90    op163 assign         i64:L5  i64:L0
       27  s93    op180                i64:L0  i64:L4  i64:K0=0
       28  s97    op163 assign         i64:L4  i64:L0
       29  s100   op55                 i64:L0  i64:K0=0  i32*:K43=11  i32*:K165=57
       30  s105   op235 global.get     i64:L4  i32:K1=1
       31  s108   op163 assign         i64:L0  i64:L4
       32  s111   op132 add            i64:L4  i64:L4  i64:K119=7592
       33  s115   op150                i64:L4  i64:L4  i64:K0=0
       34  s119   op10                 i64:L5  i32:L2
       35  s122   op202                i64:L5  i64:L5  i64:K6=3
       36  s126   op132 add            i64:L4  i64:L4  i64:L5
       37  s130   op163 assign         i64:L3  i64:L4
       38  s133   op132 add            i64:L4  i64:L4  i64:K285=264
       39  s137   op150                i64:L4  i64:L4  i64:K0=0
       40  s141   op132 add            i64:L5  i64:L3  i64:K9=8
       41  s145   op150                i64:L5  i64:L5  i64:K0=0
       42  s149   op56  call_indirect? void:-  i64:L5  i64:L4
       43  s152   op132 add            i64:L4  i64:L0  i64:K138=7600
       44  s156   op163 assign         i64:L0  i64:L4
       45  s159   op142                i32:L5  i64:L4  i64:K0=0
       46  s163   op163 assign         i32:L1  i32:L5
       47  s166   op132 add            i32:L5  i32:L5  i32:K31=4294967295
       48  s170   op163 assign         i32:L2  i32:L5
       49  s173   op98                 i32:L5  i64:L4  i64:K0=0
       50  s177   op163 assign         i32:L4  i32:L1
       51  s180   op158                i32:L1  i32:K0=0  i32*:K26=30  i32*:K142=52
       52  s185   op235 global.get     i64:L4  i32:K1=1
       53  s188   op132 add            i64:L4  i64:L4  i64:K119=7592
       54  s192   op150                i64:L4  i64:L4  i64:K0=0
       55  s196   op163 assign         i64:L0  i64:L4
       56  s199   op37  br             i32:K10=18
       57  s201   op19  return         void:-
```
