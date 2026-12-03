# navi_pbc_1185 · func 9 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 9 |
| wasm function index | 29  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64) -> i64  [type 10]` |
| body size | 541 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#9 |

## Frame and locals

- locals: 19 in 4 groups — 8×i32, 0×i64, 11×i32, 0×i64
- frame: **255 slots** (2040 bytes), from replaying `sub_31AC164`
- instructions: **70**
- index-stream entries: 72  (of which **2 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 15

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 19 | 27.1% | 32 | add |
| `op163` | 19 | 27.1% | 24 | assign |
| `op204` | 10 | 14.3% | 32 | load |
| `op44` | 6 | 8.6% | 32 | store |
| `op180` | 4 | 5.7% | 32 |  |
| `op22` | 2 | 2.9% | 32 | br_if |
| `op37` | 2 | 2.9% | 16 | br |
| `op77` | 1 | 1.4% | 32 |  |
| `op235` | 1 | 1.4% | 24 | global.get |
| `op10` | 1 | 1.4% | 24 |  |
| `op19` | 1 | 1.4% | 16 | return |
| `op65` | 1 | 1.4% | 32 |  |
| `op110` | 1 | 1.4% | 40 |  |
| `op136` | 1 | 1.4% | 32 |  |
| `op55` | 1 | 1.4% | 40 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [6]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L8  i32:K0=0
        1  s3     op65                 i64:L8  i64:L8  i64:K23=32
        2  s7     op163 assign         i64:L2  i64:L8
        3  s10    op163 assign         i64:L8  i64:L0
        4  s13    op22  br_if          i64:L0  i32:K13=7  i32:K8=5
        5  s17    op163 assign         i64:L8  i64:L0
        6  s20    op19  return         i64:L0
        7  s22    op163 assign         i64:L8  i64:L1
        8  s25    op22  br_if          i64:L1  i32:K61=9  i32:K8=5
        9  s29    op132 add            i64:L8  i64:L2  i64:K15=24
       10  s33    op180                i64:K1673=2242261671028070680  i64:L8  i64:K0=0
       11  s37    op132 add            i64:L8  i64:L2  i64:K11=16
       12  s41    op180                i64:K1674=1663540288323457296  i64:L8  i64:K0=0
       13  s45    op180                i64:K1675=1084818905618843912  i64:L2  i64:K9=8
       14  s49    op163 assign         i64:L8  i64:L2
       15  s52    op180                i64:K1676=506097522914230528  i64:L2  i64:K0=0
       16  s56    op163 assign         i64:L3  i64:K23=32
       17  s59    op163 assign         i32:L4  i32:K147=2654435769
       18  s62    op37  br             i32:K63=19
       19  s64    op136                i32:L9  i32:L4  i32:K8=5
       20  s68    op132 add            i32:L9  i32:L9  i32:K300=1779033703
       21  s72    op163 assign         i32:L4  i32:L9
       22  s75    op10                 i64:L9  i32:L9
       23  s78    op77                 i64:L9  i64:L9  i64:L3
       24  s82    op132 add            i64:L8  i64:L2  i64:L9
       25  s86    op163 assign         i64:L5  i64:L8
       26  s89    op204 load           i32:L8  i64:L8  i64:K0=0
       27  s93    op132 add            i64:L10  i64:L3  i64:K37=18446744073709551615
       28  s97    op163 assign         i64:L3  i64:L10
       29  s100   op132 add            i64:L9  i64:L2  i64:L10
       30  s104   op163 assign         i64:L7  i64:L9
       31  s107   op204 load           i32:L9  i64:L9  i64:K0=0
       32  s111   op44  store          i32:L9  i64:L5  i64:K0=0
       33  s115   op163 assign         i32:L9  i32:L8
       34  s118   op44  store          i32:L8  i64:L7  i64:K0=0
       35  s122   op163 assign         i64:L8  i64:L10
       36  s125   op110                i64:L10  i64:K1=1  i32*:K63=19  i32*:K88=37
       37  s130   op163 assign         i64:L5  i64:K0=0
       38  s133   op37  br             i32:K107=39
       39  s135   op132 add            i64:L9  i64:L2  i64:L5
       40  s139   op163 assign         i64:L3  i64:L9
       41  s142   op204 load           i64:L9  i64:L9  i64:K0=0
       42  s146   op132 add            i64:L8  i64:L0  i64:L9
       43  s150   op132 add            i64:L9  i64:L1  i64:L9
       44  s154   op204 load           i32:L9  i64:L9  i64:K0=0
       45  s158   op44  store          i32:L9  i64:L8  i64:K0=0
       46  s162   op132 add            i64:L9  i64:L3  i64:K1=1
       47  s166   op204 load           i64:L9  i64:L9  i64:K0=0
       48  s170   op132 add            i64:L8  i64:L0  i64:L9
       49  s174   op132 add            i64:L9  i64:L1  i64:L9
       50  s178   op204 load           i32:L9  i64:L9  i64:K0=0
       51  s182   op44  store          i32:L9  i64:L8  i64:K0=0
       52  s186   op132 add            i64:L9  i64:L3  i64:K2=2
       53  s190   op204 load           i64:L9  i64:L9  i64:K0=0
       54  s194   op163 assign         i64:L7  i64:L9
       55  s197   op132 add            i64:L8  i64:L0  i64:L9
       56  s201   op132 add            i64:L9  i64:L1  i64:L9
       57  s205   op204 load           i32:L9  i64:L9  i64:K0=0
       58  s209   op44  store          i32:L9  i64:L8  i64:K0=0
       59  s213   op132 add            i64:L9  i64:L3  i64:K6=3
       60  s217   op204 load           i64:L9  i64:L9  i64:K0=0
       61  s221   op163 assign         i64:L3  i64:L9
       62  s224   op132 add            i64:L8  i64:L0  i64:L9
       63  s228   op163 assign         i64:L10  i64:L9
       64  s231   op132 add            i64:L9  i64:L1  i64:L9
       65  s235   op204 load           i32:L9  i64:L9  i64:K0=0
       66  s239   op44  store          i32:L9  i64:L8  i64:K0=0
       67  s243   op132 add            i64:L8  i64:L5  i64:K4=4
       68  s247   op163 assign         i64:L5  i64:L8
       69  s250   op55                 i64:L8  i64:K23=32  i32*:K107=39  i32*:K8=5
```
