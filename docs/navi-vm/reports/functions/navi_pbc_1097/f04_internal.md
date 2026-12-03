# navi_pbc_1097 · func 4 · (internal)

| | |
|---|---|
| build | `navi_pbc_1097` |
| local index | 4 |
| wasm function index | 21  (after 17 imported funcs) |
| export name | — not exported |
| signature | `(i32, i64, i64, i64, i64) -> void  [type 13]` |
| body size | 1,053 bytes |
| record XOR key | 0x5C (shared by all sections) |

## Frame and locals

- locals: 26 in 4 groups — 12×i32, 0×i64, 14×i32, 0×i64
- frame: **434 slots** (3472 bytes), from replaying `sub_31AC164`
- instructions: **132**
- index-stream entries: 136  (of which **4 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 21

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 46 | 34.8% | 24 | assign |
| `op4` | 29 | 22.0% | 24 | call |
| `op22` | 13 | 9.8% | 32 | br_if |
| `op132` | 10 | 7.6% | 32 | add |
| `op37` | 8 | 6.1% | 16 | br |
| `op202` | 4 | 3.0% | 32 |  |
| `op98` | 3 | 2.3% | 32 |  |
| `op91` | 3 | 2.3% | 32 |  |
| `op19` | 2 | 1.5% | 16 | return |
| `op187` | 2 | 1.5% | 24 |  |
| `op152` | 2 | 1.5% | 40 |  |
| `op106` | 1 | 0.8% | 32 |  |
| `op150` | 1 | 0.8% | 32 |  |
| `op204` | 1 | 0.8% | 32 | load |
| `op12` | 1 | 0.8% | 32 |  |
| `op133` | 1 | 0.8% | 32 |  |
| `op192` | 1 | 0.8% | 32 |  |
| `op55` | 1 | 0.8% | 40 |  |
| `op68` | 1 | 0.8% | 32 |  |
| `op180` | 1 | 0.8% | 32 |  |
| `op44` | 1 | 0.8% | 32 | store |

## Calls

29 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 6 | s21 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 12 |
| 16 | s54 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 5 |
| 21 | s67 | `op4` | void | `env.free` | `(i64) -> void` | 8 |
| 26 | s82 | `op4` | void | `env.free` | `(i64) -> void` | 6 |
| 41 | s132 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 12, 1, 2 |
| 44 | s140 | `op4` | void | `env.free` | `(i64) -> void` | 8 |
| 49 | s156 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 1, 12, 25 |
| 50 | s159 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 1, 1, 25 |
| 51 | s162 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 52 | s165 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 53 | s168 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 54 | s171 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 55 | s174 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 56 | s177 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 57 | s180 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 58 | s183 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 59 | s186 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 60 | s189 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 61 | s192 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 62 | s195 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 63 | s198 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 64 | s201 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 65 | s204 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 66 | s207 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 68 | s213 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 12, 13, 25 |
| 70 | s219 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 13, 13, 25 |
| 84 | s269 | `op4` | i32 | `env.testFun135` | `(i64, i64, i64, i64) -> i32` | 8, 7, 6, 5 |
| 114 | s372 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 1, 1, 142 |
| 121 | s395 | `op4` | i64 | `func22` | `(i64, i64, i64) -> i64` | 11, 1, 142 |

Callees, by frequency: `func22`×22, `env.free`×3, `env.malloc`×2, `env.memcpy`×1, `env.testFun135`×1

## Returns

`op19` (return) at instruction(s): [19, 22]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op202                i64:L12  i64:L4  i64:K10=3
        1  s4     op163 assign         i64:L5  i64:L12
        2  s7     op163 assign         i64:L6  i64:K0=0
        3  s10    op202                i64:L12  i64:L2  i64:K10=3
        4  s14    op132 add            i64:L12  i64:L12  i64:K290=120
        5  s18    op163 assign         i64:L7  i64:L12
        6  s21    op4   call           i64:L12  i32:K106=9  i64:L12
        7  s24    op163 assign         i64:L8  i64:L12
        8  s27    op187                i32:L12  i64:L3
        9  s30    op163 assign         i32:L9  i32:L12
       10  s33    op22  br_if          i32:L12  i32:K29=11  i32:K19=14
       11  s37    op187                i32:L12  i64:L8
       12  s40    op163 assign         i32:L10  i32:L12
       13  s43    op22  br_if          i32:L12  i32:K45=28  i32:K62=30
       14  s47    op163 assign         i64:L12  i64:L4
       15  s50    op22  br_if          i64:L4  i32:K15=16  i32:K29=11
       16  s54    op4   call           i64:L12  i32:K106=9  i64:L5
       17  s57    op163 assign         i64:L6  i64:L12
       18  s60    op37  br             i32:K29=11
       19  s62    op19  return         void:-
       20  s64    op163 assign         i64:L12  i64:L8
       21  s67    op4   call           void:-  i32:K64=10  i64:L8
       22  s70    op19  return         void:-
       23  s72    op163 assign         i32:L12  i32:L10
       24  s75    op22  br_if          i32:L10  i32:K111=19  i32:K74=20
       25  s79    op163 assign         i64:L12  i64:L6
       26  s82    op4   call           void:-  i32:K64=10  i64:L6
       27  s85    op37  br             i32:K75=23
       28  s87    op163 assign         i64:L12  i64:L6
       29  s90    op22  br_if          i64:L6  i32:K84=25  i32:K75=23
       30  s94    op98                 i64:L2  i64:L8  i64:K21=8
       31  s98    op163 assign         i32:L13  i32:L0
       32  s101   op98                 i32:L0  i64:L8  i64:K6=4
       33  s105   op98                 i32:K1085=1213093449  i64:L8  i64:K0=0
       34  s109   op163 assign         i64:L12  i64:L1
       35  s112   op22  br_if          i64:L1  i32:K114=39  i32:K67=36
       36  s116   op132 add            i64:L12  i64:L2  i64:K19=14
       37  s120   op163 assign         i64:L2  i64:L12
       38  s123   op37  br             i32:K50=46
       39  s125   op132 add            i64:L12  i64:L8  i64:K55=12
       40  s129   op163 assign         i64:L13  i64:L1
       41  s132   op4   call           i64:L12  i32:K15=16  i64:L12  i64:L1  i64:L2
       42  s135   op37  br             i32:K67=36
       43  s137   op163 assign         i64:L12  i64:L8
       44  s140   op4   call           void:-  i32:K64=10  i64:L8
       45  s143   op37  br             i32:K45=28
       46  s145   op132 add            i64:L12  i64:L8  i64:L2
       47  s149   op204 load           i64:L12  i64:L12  i64:K0=0
       48  s153   op163 assign         i64:L1  i64:L12
       49  s156   op4   call           i64:L12  i32:K17=22  i64:K1=1  i64:L12  i64:K25=286379389
       50  s159   op4   call           i64:L13  i32:K17=22  i64:L1  i64:L1  i64:K25=286379389
       51  s162   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       52  s165   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       53  s168   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       54  s171   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       55  s174   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       56  s177   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       57  s180   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       58  s183   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       59  s186   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       60  s189   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       61  s192   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       62  s195   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       63  s198   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       64  s201   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       65  s204   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       66  s207   op4   call           i64:L13  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       67  s210   op163 assign         i64:L1  i64:L13
       68  s213   op4   call           i64:L12  i32:K17=22  i64:L12  i64:L13  i64:K25=286379389
       69  s216   op163 assign         i64:L11  i64:L12
       70  s219   op4   call           i64:L12  i32:K17=22  i64:L13  i64:L13  i64:K25=286379389
       71  s222   op163 assign         i64:L12  i64:L11
       72  s225   op152                i64:L11  i64:K60=18446744073709551615  i32*:K117=43  i32*:K1087=73
       73  s230   op202                i64:L13  i64:L2  i64:K10=3
       74  s234   op132 add            i64:L12  i64:L8  i64:L13
       75  s238   op163 assign         i64:L13  i64:L11
       76  s241   op180                i64:L11  i64:L12  i64:K0=0
       77  s245   op68                 i32:L12  i64:L2  i64:K1=1
       78  s249   op163 assign         i32:L0  i32:L12
       79  s252   op132 add            i64:L12  i64:L2  i64:K60=18446744073709551615
       80  s256   op163 assign         i64:L2  i64:L12
       81  s259   op163 assign         i32:L12  i32:L0
       82  s262   op22  br_if          i32:L0  i32:K1088=83  i32:K50=46
       83  s266   op163 assign         i64:L13  i64:L7
       84  s269   op4   call           i32:L12  i32:K55=12  i64:L8  i64:L7  i64:L6  i64:L5
       85  s272   op22  br_if          i32:L12  i32:K45=28  i32:K1089=86
       86  s276   op163 assign         i64:L12  i64:L6
       87  s279   op22  br_if          i64:L6  i32:K480=88  i32:K74=20
       88  s283   op163 assign         i32:L12  i32:L9
       89  s286   op22  br_if          i32:L9  i32:K84=25  i32:K1090=90
       90  s290   op163 assign         i64:L12  i64:L4
       91  s293   op22  br_if          i64:L4  i32:K1091=92  i32:K84=25
       92  s297   op91                 i64:L12  i64:L4  i64:K1092=2305843009213693951
       93  s301   op163 assign         i64:L5  i64:L12
       94  s304   op163 assign         i64:L4  i64:K0=0
       95  s307   op37  br             i32:K91=96
       96  s309   op202                i64:L13  i64:L4  i64:K10=3
       97  s313   op132 add            i64:L12  i64:L6  i64:L13
       98  s317   op150                i64:L12  i64:L12  i64:K0=0
       99  s321   op133                i64:L12  i64:L12  i64:K142=3499666957
      100  s325   op163 assign         i64:L2  i64:L12
      101  s328   op12                 i64:L12  i64:L12  i64:K146=63
      102  s332   op91                 i64:L12  i64:L12  i64:K142=3499666957
      103  s336   op163 assign         i64:L13  i64:L2
      104  s339   op132 add            i64:L12  i64:L12  i64:L2
      105  s343   op163 assign         i64:L1  i64:L12
      106  s346   op163 assign         i64:L2  i64:K1094=3371431937
      107  s349   op163 assign         i64:L11  i64:K1=1
      108  s352   op37  br             i32:K48=109
      109  s354   op91                 i64:L12  i64:L2  i64:K1=1
      110  s358   op22  br_if          i64:L12  i32:K290=120  i32:K47=111
      111  s362   op106                i32:L12  i64:L2  i64:K1=1
      112  s366   op163 assign         i32:L0  i32:L12
      113  s369   op163 assign         i64:L13  i64:L1
      114  s372   op4   call           i64:L12  i32:K17=22  i64:L1  i64:L1  i64:K142=3499666957
      115  s375   op163 assign         i64:L1  i64:L12
      116  s378   op192                i64:L12  i64:L2  i64:K1=1
      117  s382   op163 assign         i64:L2  i64:L12
      118  s385   op163 assign         i32:L12  i32:L0
      119  s388   op22  br_if          i32:L0  i32:K48=109  i32:K14=124
      120  s392   op163 assign         i64:L13  i64:L1
      121  s395   op4   call           i64:L12  i32:K17=22  i64:L11  i64:L1  i64:K142=3499666957
      122  s398   op163 assign         i64:L11  i64:L12
      123  s401   op37  br             i32:K47=111
      124  s403   op163 assign         i64:L12  i64:L11
      125  s406   op152                i64:L11  i64:K60=18446744073709551615  i32*:K45=28  i32*:K1095=126
      126  s411   op132 add            i64:L12  i64:L3  i64:L4
      127  s415   op44  store          i64:L11  i64:L12  i64:K0=0
      128  s419   op132 add            i64:L12  i64:L4  i64:K1=1
      129  s423   op163 assign         i64:L4  i64:L12
      130  s426   op163 assign         i64:L13  i64:L5
      131  s429   op55                 i64:L12  i64:L5  i32*:K91=96  i32*:K45=28
```
