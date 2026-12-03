# navi_pbc_1185 · func 11 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 11 |
| wasm function index | 31  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i64) -> i64  [type 12]` |
| body size | 558 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#11 |

## Frame and locals

- locals: 15 in 4 groups — 7×i32, 0×i64, 8×i32, 0×i64
- frame: **259 slots** (2072 bytes), from replaying `sub_31AC164`
- instructions: **70**
- index-stream entries: 72  (of which **2 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 22

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 20 | 28.6% | 24 | assign |
| `op78` | 5 | 7.1% | 40 |  |
| `op133` | 5 | 7.1% | 32 |  |
| `op22` | 4 | 5.7% | 32 | br_if |
| `op158` | 4 | 5.7% | 40 |  |
| `op19` | 4 | 5.7% | 16 | return |
| `op202` | 3 | 4.3% | 32 |  |
| `op27` | 3 | 4.3% | 32 |  |
| `op91` | 3 | 4.3% | 32 |  |
| `op4` | 2 | 2.9% | 24 | call |
| `op37` | 2 | 2.9% | 16 | br |
| `op110` | 2 | 2.9% | 40 |  |
| `op132` | 2 | 2.9% | 32 | add |
| `op65` | 2 | 2.9% | 32 |  |
| `op122` | 2 | 2.9% | 40 |  |
| `op12` | 1 | 1.4% | 32 |  |
| `op187` | 1 | 1.4% | 24 |  |
| `op173` | 1 | 1.4% | 32 |  |
| `op184` | 1 | 1.4% | 32 |  |
| `op176` | 1 | 1.4% | 32 |  |
| `op20` | 1 | 1.4% | 40 |  |
| `op192` | 1 | 1.4% | 32 |  |

## Calls

2 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 36 | s140 | `op4` | i64 | `func31` | `(i64, i64, i64) -> i64` | 3, 1, 2 |
| 41 | s158 | `op4` | i64 | `func31` | `(i64, i64, i64) -> i64` | 3, 1, 2 |

Callees, by frequency: `func31`×2

## Returns

`op19` (return) at instruction(s): [4, 6, 49, 54]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op187                i32:L7  i64:L0
        1  s3     op22  br_if          i32:L7  i32:K4=4  i32:K2=2
        2  s7     op163 assign         i64:L7  i64:L0
        3  s10    op78                 i64:L0  i64:K1=1  i32*:K25=14  i32*:K11=16
        4  s15    op19  return         i64:K0=0
        5  s17    op133                i64:L7  i64:L3  i64:L2
        6  s21    op19  return         i64:L7
        7  s23    op12                 i64:L7  i64:L0  i64:K1=1
        8  s27    op163 assign         i64:L3  i64:L7
        9  s30    op91                 i64:L7  i64:L0  i64:K1=1
       10  s34    op22  br_if          i64:L7  i32:K160=41  i32:K79=36
       11  s38    op184                i64:L7  i64:L1  i64:L0
       12  s42    op163 assign         i64:L3  i64:L7
       13  s45    op37  br             i32:K8=5
       14  s47    op91                 i64:L7  i64:L1  i64:L0
       15  s51    op158                i64:L7  i64:K37=18446744073709551615  i32*:K54=20  i32*:K117=22
       16  s56    op163 assign         i64:L7  i64:L1
       17  s59    op78                 i64:L1  i64:K1=1  i32*:K25=14  i32*:K10=18
       18  s64    op27                 i64:L7  i64:K289=9223372036854775807  i64:L0
       19  s68    op20                 i64:L7  i64:L1  i32*:K13=7  i32*:K43=11
       20  s73    op163 assign         i64:L7  i64:L0
       21  s76    op158                i64:L0  i64:K37=18446744073709551615  i32*:K15=24  i32*:K38=26
       22  s81    op173                i64:L7  i64:K289=9223372036854775807  i64:L0
       23  s85    op122                i64:L7  i64:L1  i32*:K43=11  i32*:K13=7
       24  s90    op163 assign         i64:L7  i64:L0
       25  s93    op78                 i64:L0  i64:K1=1  i32*:K43=11  i32*:K12=31
       26  s98    op163 assign         i64:L7  i64:L1
       27  s101   op78                 i64:L1  i64:K1=1  i32*:K15=24  i32*:K59=28
       28  s106   op27                 i64:L7  i64:K288=9223372036854775808  i64:L1
       29  s110   op65                 i64:L7  i64:K0=0  i64:L7
       30  s114   op110                i64:L7  i64:L0  i32*:K13=7  i32*:K43=11
       31  s119   op163 assign         i64:L7  i64:L1
       32  s122   op158                i64:L1  i64:K37=18446744073709551615  i32*:K43=11  i32*:K140=33
       33  s127   op27                 i64:L7  i64:K288=9223372036854775808  i64:L0
       34  s131   op65                 i64:L7  i64:K0=0  i64:L7
       35  s135   op110                i64:L7  i64:L1  i32*:K13=7  i32*:K43=11
       36  s140   op4   call           i64:L7  i32:K12=31  i64:L3  i64:L1  i64:L2
       37  s143   op163 assign         i64:L4  i64:L7
       38  s146   op202                i64:L7  i64:L7  i64:K1=1
       39  s150   op163 assign         i64:L3  i64:L7
       40  s153   op158                i64:L7  i64:L4  i32*:K8=5  i32*:K158=50
       41  s158   op4   call           i64:L7  i32:K12=31  i64:L3  i64:L1  i64:L2
       42  s161   op163 assign         i64:L4  i64:L7
       43  s164   op202                i64:L7  i64:L7  i64:K1=1
       44  s168   op163 assign         i64:L5  i64:L7
       45  s171   op122                i64:L7  i64:L4  i32*:K79=36  i32*:K81=46
       46  s176   op133                i64:L7  i64:L5  i64:L2
       47  s180   op132 add            i64:L7  i64:L7  i64:L1
       48  s184   op133                i64:L7  i64:L7  i64:L2
       49  s188   op19  return         i64:L7
       50  s190   op163 assign         i64:L3  i64:K0=0
       51  s193   op163 assign         i64:L7  i64:L1
       52  s196   op78                 i64:L1  i64:K1=1  i32*:K171=53  i32*:K175=55
       53  s201   op163 assign         i64:L7  i64:L3
       54  s204   op19  return         i64:L3
       55  s206   op91                 i64:L7  i64:L1  i64:K1=1
       56  s210   op22  br_if          i64:L7  i32:K1691=66  i32:K165=57
       57  s214   op202                i64:L7  i64:L0  i64:K1=1
       58  s218   op133                i64:L7  i64:L7  i64:L2
       59  s222   op163 assign         i64:L0  i64:L7
       60  s225   op176                i32:L7  i64:L1  i64:K2=2
       61  s229   op163 assign         i32:L6  i32:L7
       62  s232   op192                i64:L7  i64:L1  i64:K1=1
       63  s236   op163 assign         i64:L1  i64:L7
       64  s239   op163 assign         i32:L7  i32:L6
       65  s242   op22  br_if          i32:L6  i32:K171=53  i32:K175=55
       66  s246   op132 add            i64:L7  i64:L3  i64:L0
       67  s250   op133                i64:L7  i64:L7  i64:L2
       68  s254   op163 assign         i64:L3  i64:L7
       69  s257   op37  br             i32:K165=57
```
