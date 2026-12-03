# navi_pbc_1013 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_1013` |
| local index | 3 |
| wasm function index | 28  (after 25 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,395 bytes |
| record XOR key | 0x7A (shared by all sections) |

## Frame and locals

- locals: 42 in 4 groups — 18×i32, 0×i64, 24×i32, 0×i64
- frame: **5649 slots** (45192 bytes), from replaying `sub_31AC164`
- instructions: **1602**
- index-stream entries: 1608  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 36

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 509 | 31.8% | 24 | assign |
| `op132` | 384 | 24.0% | 32 | add |
| `op204` | 94 | 5.9% | 32 | load |
| `op22` | 83 | 5.2% | 32 | br_if |
| `op37` | 76 | 4.7% | 16 | br |
| `op4` | 75 | 4.7% | 24 | call |
| `op235` | 46 | 2.9% | 24 | global.get |
| `op55` | 39 | 2.4% | 40 |  |
| `op44` | 36 | 2.2% | 32 | store |
| `op180` | 35 | 2.2% | 32 |  |
| `op142` | 31 | 1.9% | 32 |  |
| `op91` | 27 | 1.7% | 32 |  |
| `op10` | 26 | 1.6% | 24 |  |
| `op98` | 20 | 1.2% | 32 |  |
| `op192` | 20 | 1.2% | 32 |  |
| `op150` | 19 | 1.2% | 32 |  |
| `op65` | 11 | 0.7% | 32 |  |
| `op195` | 9 | 0.6% | 32 |  |
| `op21` | 8 | 0.5% | 32 |  |
| `op202` | 7 | 0.4% | 32 |  |
| `op152` | 6 | 0.4% | 40 |  |
| `op16` | 5 | 0.3% | 32 |  |
| `op110` | 5 | 0.3% | 40 |  |
| `op106` | 5 | 0.3% | 32 |  |
| `op70` | 5 | 0.3% | 40 |  |
| `op201` | 4 | 0.2% | 24 |  |
| `op78` | 3 | 0.2% | 40 |  |
| `op158` | 2 | 0.1% | 40 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op83` | 2 | 0.1% | 24 |  |
| `op172` | 2 | 0.1% | 32 |  |
| `op187` | 2 | 0.1% | 24 |  |
| `op20` | 1 | 0.1% | 40 |  |
| `op159` | 1 | 0.1% | 32 |  |
| `op252` | 1 | 0.1% | 32 |  |
| `op19` | 1 | 0.1% | 16 | return |

## Calls

75 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 35 | s119 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 37 | s125 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 97 | s342 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 99 | s349 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 29 |
| 101 | s356 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 103 | s363 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 29 |
| 105 | s370 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 20 |
| 119 | s423 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 20, 19, 20 |
| 146 | s522 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 252, 254, 18, 7 |
| 166 | s590 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 20 |
| 169 | s600 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 29 |
| 171 | s606 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 176 | s623 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 269, 272, 18, 3 |
| 178 | s630 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 180 | s637 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 29 |
| 187 | s657 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 411 | s1467 | `op4` | i64 | `env.opendir` | `(i64) -> i64` | 18 |
| 419 | s1493 | `op4` | i32 | `env.closedir` | `(i64) -> i32` | 1 |
| 431 | s1533 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 434 | s1543 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 437 | s1554 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 439 | s1561 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 468 | s1667 | `op4` | i32 | `env.testFun98` | `() -> i32` | — |
| 474 | s1690 | `op4` | i32 | `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 18, 19, 20, 43, 21, 22, 23 |
| 521 | s1856 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 17, 19 |
| 676 | s2385 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 20 |
| 688 | s2430 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 20, 19, 20 |
| 742 | s2619 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 222, 199, 18, 3 |
| 762 | s2687 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 764 | s2694 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 29 |
| 766 | s2701 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 797 | s2811 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 848 | s3001 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 32 |
| 850 | s3008 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 32 |
| 853 | s3019 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 857 | s3033 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 869 | s3076 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 871 | s3083 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 29 |
| 873 | s3090 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 875 | s3097 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 29 |
| 877 | s3104 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 879 | s3111 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 29 |
| 881 | s3118 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 917 | s3245 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 969 | s3438 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 972 | s3448 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 976 | s3461 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 20 |
| 988 | s3507 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 20, 19, 0 |
| 993 | s3525 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 227, 199, 18, 3 |
| 1015 | s3597 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 1017 | s3604 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 29 |
| 1023 | s3626 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1061 | s3759 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 17, 19 |
| 1146 | s4055 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 18 |
| 1152 | s4074 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1156 | s4087 | `op4` | void | `func29` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 11 |
| 1159 | s4097 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 55 |
| 1162 | s4107 | `op4` | i32 | `func30` | `(i64, i32, i64, i32) -> i32` | 10, 3, 20, 55 |
| 1164 | s4115 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1193 | s4221 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 255, 11, 19, 3 |
| 1239 | s4382 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 17, 19 |
| 1330 | s4703 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 17, 19 |
| 1421 | s5024 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 17, 19 |
| 1460 | s5163 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 1559 | s5508 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1561 | s5514 | `op4` | void | `env.srand` | `(i32) -> void` | 18 |
| 1566 | s5531 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 19 |
| 1572 | s5550 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1576 | s5563 | `op4` | void | `func29` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 7 |
| 1579 | s5573 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 20 |
| 1582 | s5583 | `op4` | i32 | `func30` | `(i64, i32, i64, i32) -> i32` | 10, 2, 20, 20 |
| 1587 | s5601 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 300, 7, 19, 3 |
| 1589 | s5607 | `op4` | void | `env.free` | `(i64) -> void` | 10 |

Callees, by frequency: `env.memset`×28, `env.testFun7`×6, `env.testFun54`×3, `env.snprintf`×3, `env.testFun37`×3, `env.time`×3, `env.testFun53`×2, `env.testFun55`×2, `env.testFun36`×2, `env.testFun3`×2, `env.testFun5`×2, `env.stat`×2, `env.testFun13`×2, `env.strlen`×2, `env.malloc`×2, `func29`×2, `func30`×2, `env.free`×2, `env.opendir`×1, `env.closedir`×1, `env.testFun98`×1, `env.testFun56`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [1012]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L18  i32:K0=0
        1  s3     op65                 i64:L18  i64:L18  i64:K79=2400
        2  s7     op163 assign         i64:L0  i64:L18
        3  s10    op175                i32:K0=0  i64:L18
        4  s13    op235 global.get     i64:L18  i32:K1=1
        5  s16    op132 add            i64:L18  i64:L18  i64:K42=224
        6  s20    op163 assign         i64:L1  i64:L18
        7  s23    op142                i32:L19  i64:L18  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L19
        9  s30    op132 add            i32:L19  i32:L19  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L19
       11  s37    op98                 i32:L19  i64:L18  i64:K0=0
       12  s41    op163 assign         i32:L18  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K31=14  i32:K12=16
       14  s48    op163 assign         i32:L18  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K80=163  i32*:K84=165
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L18  i32:K13=3  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L18
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L18  i32:K16=5
       22  s74    op163 assign         i32:L7  i32:L18
       23  s77    op22  br_if          i32:L18  i32:K100=35  i32:K21=24
       24  s81    op235 global.get     i64:L18  i32:K1=1
       25  s84    op163 assign         i64:L1  i64:L18
       26  s87    op132 add            i64:L18  i64:L18  i64:K101=248
       27  s91    op180                i64:L6  i64:L18  i64:K0=0
       28  s95    op132 add            i64:L18  i64:L1  i64:K309=240
       29  s99    op163 assign         i64:L19  i64:L5
       30  s102   op180                i64:L5  i64:L18  i64:K0=0
       31  s106   op163 assign         i32:L3  i32:K0=0
       32  s109   op163 assign         i32:L2  i32:K0=0
       33  s112   op163 assign         i64:L18  i64:L5
       34  s115   op22  br_if          i64:L5  i32:K286=74  i32:K60=72
       35  s119   op4   call           i64:L18  i32:K13=3  i32:L2
       36  s122   op163 assign         i64:L6  i64:L18
       37  s125   op4   call           i64:L18  i32:K5=4  i32:L2
       38  s128   op163 assign         i64:L8  i64:L18
       39  s131   op22  br_if          i64:L18  i32:K38=44  i32:K24=40
       40  s135   op132 add            i32:L18  i32:L2  i32:K1=1
       41  s139   op163 assign         i32:L2  i32:L18
       42  s142   op163 assign         i32:L19  i32:L7
       43  s145   op55                 i32:L18  i32:L7  i32*:K100=35  i32*:K250=70
       44  s150   op204 load           i32:L18  i64:L8  i64:K0=0
       45  s154   op163 assign         i32:L3  i32:L18
       46  s157   op22  br_if          i32:L18  i32:K36=47  i32:K24=40
       47  s161   op235 global.get     i64:L18  i32:K1=1
       48  s164   op132 add            i64:L18  i64:L18  i64:K71=76
       49  s168   op132 add            i64:L18  i64:L18  i64:K1=1
       50  s172   op163 assign         i64:L1  i64:L18
       51  s175   op163 assign         i64:L9  i64:K247=38
       52  s178   op132 add            i64:L18  i64:L8  i64:K1=1
       53  s182   op163 assign         i64:L8  i64:L18
       54  s185   op163 assign         i64:L10  i64:L18
       55  s188   op163 assign         i32:L18  i32:L3
       56  s191   op55                 i32:L3  i32:K25=85  i32*:K38=44  i32*:K67=57
       57  s196   op204 load           i32:L18  i64:L10  i64:K0=0
       58  s200   op163 assign         i32:L3  i32:L18
       59  s203   op204 load           i32:L19  i64:L1  i64:K0=0
       60  s207   op55                 i32:L18  i32:L19  i32*:K38=44  i32*:K66=61
       61  s212   op163 assign         i32:L18  i32:L3
       62  s215   op22  br_if          i32:L3  i32:K170=63  i32:K21=24
       63  s219   op132 add            i64:L18  i64:L10  i64:K1=1
       64  s223   op163 assign         i64:L10  i64:L18
       65  s226   op132 add            i64:L18  i64:L1  i64:K1=1
       66  s230   op163 assign         i64:L1  i64:L18
       67  s233   op132 add            i64:L18  i64:L9  i64:K65=18446744073709551615
       68  s237   op163 assign         i64:L9  i64:L18
       69  s240   op55                 i64:L18  i64:K0=0  i32*:K67=57  i32*:K21=24
       70  s245   op163 assign         i64:L6  i64:K0=0
       71  s248   op37  br             i32:K21=24
       72  s250   op163 assign         i64:L18  i64:L6
       73  s253   op22  br_if          i64:L6  i32:K221=122  i32:K62=95
       74  s257   op163 assign         i32:L2  i32:K74=2646960009
       75  s260   op37  br             i32:K71=76
       76  s262   op202                i64:L19  i64:L4  i64:K2=2
       77  s266   op132 add            i64:L18  i64:L5  i64:L19
       78  s270   op163 assign         i64:L1  i64:L18
       79  s273   op132 add            i64:L18  i64:L18  i64:K41=12
       80  s277   op142                i32:L18  i64:L18  i64:K0=0
       81  s281   op132 add            i64:L19  i64:L1  i64:K7=8
       82  s285   op142                i32:L19  i64:L19  i64:K0=0
       83  s289   op132 add            i64:L20  i64:L1  i64:K5=4
       84  s293   op142                i32:L20  i64:L20  i64:K0=0
       85  s297   op142                i32:L21  i64:L1  i64:K0=0
       86  s301   op163 assign         i32:L22  i32:L2
       87  s304   op21                 i32:L21  i32:L21  i32:L2
       88  s308   op21                 i32:L20  i32:L20  i32:L21
       89  s312   op21                 i32:L19  i32:L19  i32:L20
       90  s316   op21                 i32:L18  i32:L18  i32:L19
       91  s320   op163 assign         i32:L2  i32:L18
       92  s323   op132 add            i64:L18  i64:L4  i64:K5=4
       93  s327   op163 assign         i64:L4  i64:L18
       94  s330   op55                 i64:L18  i64:K55=1024  i32*:K71=76  i32*:K60=72
       95  s335   op163 assign         i32:L7  i32:K0=0
       96  s338   op132 add            i64:L18  i64:L0  i64:K9=2144
       97  s342   op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
       98  s345   op132 add            i64:L18  i64:L0  i64:K9=2144
       99  s349   op4   call           i32:L18  i32:K7=8  i64:L18  i32:K29=200
      100  s352   op132 add            i64:L18  i64:L0  i64:K8=864
      101  s356   op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      102  s359   op132 add            i64:L18  i64:L0  i64:K8=864
      103  s363   op4   call           i32:L18  i32:K11=7  i64:L18  i32:K29=200
      104  s366   op132 add            i64:L18  i64:L0  i64:K3=1120
      105  s370   op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K20=512
      106  s373   op132 add            i64:L18  i64:L0  i64:K45=84
      107  s377   op98                 i32:L3  i64:L18  i64:K0=0
      108  s381   op132 add            i64:L18  i64:L0  i64:K214=80
      109  s385   op98                 i32:L2  i64:L18  i64:K0=0
      110  s389   op235 global.get     i64:L18  i32:K1=1
      111  s392   op163 assign         i64:L1  i64:L18
      112  s395   op132 add            i64:L19  i64:L0  i64:K8=864
      113  s399   op180                i64:L19  i64:L0  i64:K60=72
      114  s403   op132 add            i64:L19  i64:L0  i64:K9=2144
      115  s407   op180                i64:L19  i64:L0  i64:K52=64
      116  s411   op132 add            i64:L18  i64:L0  i64:K3=1120
      117  s415   op132 add            i64:L19  i64:L1  i64:K12=16
      118  s419   op132 add            i64:L20  i64:L0  i64:K52=64
      119  s423   op4   call           i32:L18  i32:K51=20  i64:L18  i64:K20=512  i64:L19  i64:L20
      120  s426   op204 load           i32:L18  i64:L0  i64:K3=1120
      121  s430   op22  br_if          i32:L18  i32:K238=152  i32:K32=144
      122  s434   op163 assign         i32:L3  i32:K74=2646960009
      123  s437   op163 assign         i64:L10  i64:K0=0
      124  s440   op37  br             i32:K166=125
      125  s442   op202                i64:L19  i64:L10  i64:K2=2
      126  s446   op132 add            i64:L18  i64:L6  i64:L19
      127  s450   op163 assign         i64:L1  i64:L18
      128  s453   op132 add            i64:L18  i64:L18  i64:K41=12
      129  s457   op142                i32:L18  i64:L18  i64:K0=0
      130  s461   op132 add            i64:L19  i64:L1  i64:K7=8
      131  s465   op142                i32:L19  i64:L19  i64:K0=0
      132  s469   op132 add            i64:L20  i64:L1  i64:K5=4
      133  s473   op142                i32:L20  i64:L20  i64:K0=0
      134  s477   op142                i32:L21  i64:L1  i64:K0=0
      135  s481   op163 assign         i32:L22  i32:L3
      136  s484   op21                 i32:L21  i32:L21  i32:L3
      137  s488   op21                 i32:L20  i32:L20  i32:L21
      138  s492   op21                 i32:L19  i32:L19  i32:L20
      139  s496   op21                 i32:L18  i32:L18  i32:L19
      140  s500   op163 assign         i32:L3  i32:L18
      141  s503   op132 add            i64:L18  i64:L10  i64:K5=4
      142  s507   op163 assign         i64:L10  i64:L18
      143  s510   op55                 i64:L18  i64:K55=1024  i32*:K166=125  i32*:K62=95
      144  s515   op132 add            i64:L18  i64:L0  i64:K3=1120
      145  s519   op163 assign         i32:L19  i32:L7
      146  s522   op4   call           void:-  i32:K2=2  i32:K252=2001  i32:K254=2501030  i64:L18  i32:L7
      147  s525   op235 global.get     i64:L18  i32:K1=1
      148  s528   op132 add            i64:L18  i64:L18  i64:K42=224
      149  s532   op142                i32:L18  i64:L18  i64:K0=0
      150  s536   op163 assign         i32:L3  i32:L18
      151  s539   op37  br             i32:K31=14
      152  s541   op132 add            i64:L18  i64:L0  i64:K3=1120
      153  s545   op163 assign         i64:L1  i64:L18
      154  s548   op37  br             i32:K162=155
      155  s550   op132 add            i32:L18  i32:L7  i32:K1=1
      156  s554   op163 assign         i32:L7  i32:L18
      157  s557   op204 load           i32:L18  i64:L1  i64:K1=1
      158  s561   op163 assign         i32:L3  i32:L18
      159  s564   op132 add            i64:L18  i64:L1  i64:K1=1
      160  s568   op163 assign         i64:L1  i64:L18
      161  s571   op163 assign         i32:L18  i32:L3
      162  s574   op22  br_if          i32:L3  i32:K162=155  i32:K32=144
      163  s578   op163 assign         i32:L18  i32:L3
      164  s581   op55                 i32:L3  i32:K13=3  i32*:K159=421  i32*:K264=423
      165  s586   op132 add            i64:L18  i64:L0  i64:K3=1120
      166  s590   op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K20=512
      167  s593   op235 global.get     i64:L18  i32:K1=1
      168  s596   op132 add            i64:L18  i64:L18  i64:K15=256
      169  s600   op4   call           i32:L18  i32:K44=10  i64:L18  i32:K29=200
      170  s603   op163 assign         i32:L3  i32:K0=0
      171  s606   op4   call           i32:L18  i32:K16=5
      172  s609   op163 assign         i32:L11  i32:L18
      173  s612   op22  br_if          i32:L18  i32:K265=184  i32:K59=174
      174  s616   op132 add            i64:L18  i64:L0  i64:K3=1120
      175  s620   op163 assign         i32:L19  i32:L3
      176  s623   op4   call           void:-  i32:K2=2  i32:K269=2002  i32:K272=2501150  i64:L18  i32:L3
      177  s626   op132 add            i64:L18  i64:L0  i64:K3=1120
      178  s630   op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      179  s633   op132 add            i64:L18  i64:L0  i64:K3=1120
      180  s637   op4   call           i32:L18  i32:K10=6  i64:L18  i32:K29=200
      181  s640   op132 add            i64:L18  i64:L0  i64:K3=1120
      182  s644   op163 assign         i64:L10  i64:L18
      183  s647   op37  br             i32:K147=396
      184  s649   op163 assign         i32:L12  i32:K0=0
      185  s652   op163 assign         i32:L2  i32:K0=0
      186  s655   op37  br             i32:K63=187
      187  s657   op4   call           i64:L18  i32:K5=4  i32:L2
      188  s660   op163 assign         i64:L6  i64:L18
      189  s663   op163 assign         i64:L1  i64:L18
      190  s666   op22  br_if          i64:L18  i32:K28=195  i32:K34=191
      191  s670   op132 add            i32:L18  i32:L2  i32:K1=1
      192  s674   op163 assign         i32:L2  i32:L18
      193  s677   op163 assign         i32:L19  i32:L11
      194  s680   op55                 i32:L18  i32:L11  i32*:K63=187  i32*:K276=382
      195  s685   op163 assign         i64:L10  i64:L1
      196  s688   op204 load           i32:L18  i64:L1  i64:K0=0
      197  s692   op163 assign         i32:L3  i32:L18
      198  s695   op22  br_if          i32:L18  i32:K282=199  i32:K283=203
      199  s699   op132 add            i64:L18  i64:L10  i64:K1=1
      200  s703   op163 assign         i64:L1  i64:L18
      201  s706   op163 assign         i32:L18  i32:L3
      202  s709   op55                 i32:L3  i32:K36=47  i32*:K28=195  i32*:K291=368
      203  s714   op163 assign         i64:L18  i64:L6
      204  s717   op163 assign         i64:L9  i64:L6
      205  s720   op37  br             i32:K69=217
      206  s722   op163 assign         i64:L18  i64:L1
      207  s725   op195                i32:K120=124  i64:L1  i64:K0=0
      208  s729   op37  br             i32:K34=191
      209  s731   op163 assign         i32:L3  i32:K0=0
      210  s734   op163 assign         i64:L1  i64:L6
      211  s737   op204 load           i32:L18  i64:L6  i64:K0=0
      212  s741   op22  br_if          i32:L18  i32:K91=338  i32:K77=331
      213  s745   op163 assign         i64:L19  i64:L1
      214  s748   op132 add            i64:L18  i64:L6  i64:L1
      215  s752   op163 assign         i64:L1  i64:L18
      216  s755   op37  br             i32:K208=288
      217  s757   op204 load           i32:L18  i64:L9  i64:K0=0
      218  s761   op163 assign         i32:L3  i32:L18
      219  s764   op22  br_if          i32:L18  i32:K211=220  i32:K355=230
      220  s768   op235 global.get     i64:L18  i32:K1=1
      221  s771   op132 add            i64:L18  i64:L18  i64:K0=0
      222  s775   op132 add            i64:L18  i64:L18  i64:K1=1
      223  s779   op163 assign         i64:L1  i64:L18
      224  s782   op163 assign         i64:L4  i64:K31=14
      225  s785   op132 add            i64:L18  i64:L9  i64:K1=1
      226  s789   op163 assign         i64:L9  i64:L18
      227  s792   op163 assign         i64:L10  i64:L18
      228  s795   op163 assign         i32:L18  i32:L3
      229  s798   op55                 i32:L3  i32:K36=47  i32*:K69=217  i32*:K76=263
      230  s803   op163 assign         i64:L18  i64:L6
      231  s806   op163 assign         i64:L1  i64:L6
      232  s809   op37  br             i32:K26=233
      233  s811   op163 assign         i64:L10  i64:L1
      234  s814   op204 load           i32:L18  i64:L1  i64:K0=0
      235  s818   op163 assign         i32:L3  i32:L18
      236  s821   op22  br_if          i32:L18  i32:K351=237  i32:K350=209
      237  s825   op132 add            i64:L18  i64:L10  i64:K1=1
      238  s829   op163 assign         i64:L1  i64:L18
      239  s832   op163 assign         i32:L18  i32:L3
      240  s835   op55                 i32:L3  i32:K36=47  i32*:K26=233  i32*:K349=241
      241  s840   op204 load           i32:L18  i64:L1  i64:K0=0
      242  s844   op55                 i32:L18  i32:K348=112  i32*:K26=233  i32*:K347=243
      243  s849   op204 load           i32:L18  i64:L10  i64:K2=2
      244  s853   op55                 i32:L18  i32:K83=114  i32*:K26=233  i32*:K346=245
      245  s858   op204 load           i32:L18  i64:L10  i64:K13=3
      246  s862   op55                 i32:L18  i32:K85=105  i32*:K26=233  i32*:K345=247
      247  s867   op204 load           i32:L18  i64:L10  i64:K5=4
      248  s871   op55                 i32:L18  i32:K344=118  i32*:K26=233  i32*:K341=249
      249  s876   op204 load           i32:L18  i64:L10  i64:K16=5
      250  s880   op55                 i32:L18  i32:K338=97  i32*:K26=233  i32*:K90=251
      251  s885   op204 load           i32:L18  i64:L10  i64:K10=6
      252  s889   op55                 i32:L18  i32:K22=116  i32*:K26=233  i32*:K337=253
      253  s894   op204 load           i32:L18  i64:L10  i64:K11=7
      254  s898   op55                 i32:L18  i32:K336=101  i32*:K26=233  i32*:K331=255
      255  s903   op204 load           i32:L18  i64:L10  i64:K7=8
      256  s907   op55                 i32:L18  i32:K36=47  i32*:K26=233  i32*:K330=257
      257  s912   op163 assign         i32:L3  i32:K0=0
      258  s915   op163 assign         i64:L1  i64:L6
      259  s918   op204 load           i32:L18  i64:L6  i64:K0=0
      260  s922   op22  br_if          i32:L18  i32:K96=277  i32:K329=261
      261  s926   op163 assign         i64:L1  i64:K0=0
      262  s929   op37  br             i32:K98=213
      263  s931   op204 load           i32:L18  i64:L10  i64:K0=0
      264  s935   op163 assign         i32:L3  i32:L18
      265  s938   op204 load           i32:L19  i64:L1  i64:K0=0
      266  s942   op55                 i32:L18  i32:L19  i32*:K69=217  i32*:K328=267
      267  s947   op163 assign         i32:L18  i32:L3
      268  s950   op22  br_if          i32:L3  i32:K325=269  i32:K34=191
      269  s954   op132 add            i64:L18  i64:L10  i64:K1=1
      270  s958   op163 assign         i64:L10  i64:L18
      271  s961   op132 add            i64:L18  i64:L1  i64:K1=1
      272  s965   op163 assign         i64:L1  i64:L18
      273  s968   op132 add            i64:L18  i64:L4  i64:K65=18446744073709551615
      274  s972   op163 assign         i64:L4  i64:L18
      275  s975   op187                i32:L18  i64:L18
      276  s978   op22  br_if          i32:L18  i32:K34=191  i32:K76=263
      277  s982   op132 add            i32:L18  i32:L3  i32:K1=1
      278  s986   op163 assign         i32:L3  i32:L18
      279  s989   op204 load           i32:L18  i64:L1  i64:K1=1
      280  s993   op163 assign         i32:L7  i32:L18
      281  s996   op132 add            i64:L18  i64:L1  i64:K1=1
      282  s1000  op163 assign         i64:L1  i64:L18
      283  s1003  op163 assign         i32:L18  i32:L7
      284  s1006  op22  br_if          i32:L7  i32:K96=277  i32:K324=285
      285  s1010  op10                 i64:L18  i32:L3
      286  s1013  op163 assign         i64:L1  i64:L18
      287  s1016  op37  br             i32:K98=213
      288  s1018  op163 assign         i64:L10  i64:L1
      289  s1021  op132 add            i64:L18  i64:L1  i64:K65=18446744073709551615
      290  s1025  op163 assign         i64:L1  i64:L18
      291  s1028  op204 load           i32:L18  i64:L18  i64:K0=0
      292  s1032  op55                 i32:L18  i32:K36=47  i32*:K208=288  i32*:K322=293
      293  s1037  op163 assign         i32:L3  i32:K0=0
      294  s1040  op37  br             i32:K103=295
      295  s1042  op132 add            i32:L18  i32:L3  i32:K1=1
      296  s1046  op163 assign         i32:L3  i32:L18
      297  s1049  op204 load           i32:L18  i64:L1  i64:K1=1
      298  s1053  op163 assign         i32:L7  i32:L18
      299  s1056  op132 add            i64:L18  i64:L1  i64:K1=1
      300  s1060  op163 assign         i64:L1  i64:L18
      301  s1063  op163 assign         i32:L18  i32:L7
      302  s1066  op22  br_if          i32:L7  i32:K103=295  i32:K321=303
      303  s1070  op132 add            i64:L18  i64:L0  i64:K3=1120
      304  s1074  op163 assign         i64:L4  i64:L18
      305  s1077  op163 assign         i32:L19  i32:L12
      306  s1080  op132 add            i32:L18  i32:L3  i32:L12
      307  s1084  op163 assign         i32:L12  i32:L18
      308  s1087  op158                i32:L18  i32:K105=499  i32*:K34=191  i32*:K106=309
      309  s1092  op163 assign         i64:L1  i64:L4
      310  s1095  op132 add            i64:L18  i64:L4  i64:K1=1
      311  s1099  op163 assign         i64:L4  i64:L18
      312  s1102  op204 load           i32:L18  i64:L1  i64:K0=0
      313  s1106  op22  br_if          i32:L18  i32:K106=309  i32:K107=314
      314  s1110  op204 load           i32:L19  i64:L10  i64:K0=0
      315  s1114  op163 assign         i32:L3  i32:L19
      316  s1117  op44  store          i32:L19  i64:L1  i64:K0=0
      317  s1121  op132 add            i64:L18  i64:L1  i64:K1=1
      318  s1125  op163 assign         i64:L1  i64:L18
      319  s1128  op132 add            i64:L18  i64:L10  i64:K1=1
      320  s1132  op163 assign         i64:L10  i64:L18
      321  s1135  op163 assign         i32:L18  i32:L19
      322  s1138  op22  br_if          i32:L19  i32:K107=314  i32:K320=323
      323  s1142  op132 add            i64:L18  i64:L0  i64:K3=1120
      324  s1146  op163 assign         i64:L10  i64:L18
      325  s1149  op37  br             i32:K109=326
      326  s1151  op163 assign         i64:L1  i64:L10
      327  s1154  op132 add            i64:L18  i64:L10  i64:K1=1
      328  s1158  op163 assign         i64:L10  i64:L18
      329  s1161  op204 load           i32:L18  i64:L1  i64:K0=0
      330  s1165  op22  br_if          i32:L18  i32:K109=326  i32:K110=206
      331  s1169  op132 add            i64:L18  i64:L0  i64:K3=1120
      332  s1173  op163 assign         i64:L10  i64:L18
      333  s1176  op163 assign         i32:L19  i32:L3
      334  s1179  op132 add            i32:L18  i32:L12  i32:L3
      335  s1183  op132 add            i32:L18  i32:L18  i32:K1=1
      336  s1187  op163 assign         i32:L12  i32:L18
      337  s1190  op158                i32:L18  i32:K105=499  i32*:K34=191  i32*:K111=346
      338  s1195  op132 add            i32:L18  i32:L3  i32:K1=1
      339  s1199  op163 assign         i32:L3  i32:L18
      340  s1202  op204 load           i32:L18  i64:L1  i64:K1=1
      341  s1206  op163 assign         i32:L7  i32:L18
      342  s1209  op132 add            i64:L18  i64:L1  i64:K1=1
      343  s1213  op163 assign         i64:L1  i64:L18
      344  s1216  op163 assign         i32:L18  i32:L7
      345  s1219  op22  br_if          i32:L7  i32:K91=338  i32:K77=331
      346  s1223  op163 assign         i64:L1  i64:L10
      347  s1226  op132 add            i64:L18  i64:L10  i64:K1=1
      348  s1230  op163 assign         i64:L10  i64:L18
      349  s1233  op204 load           i32:L18  i64:L1  i64:K0=0
      350  s1237  op22  br_if          i32:L18  i32:K111=346  i32:K112=351
      351  s1241  op204 load           i32:L19  i64:L6  i64:K0=0
      352  s1245  op163 assign         i32:L3  i32:L19
      353  s1248  op44  store          i32:L19  i64:L1  i64:K0=0
      354  s1252  op132 add            i64:L18  i64:L1  i64:K1=1
      355  s1256  op163 assign         i64:L1  i64:L18
      356  s1259  op132 add            i64:L18  i64:L6  i64:K1=1
      357  s1263  op163 assign         i64:L6  i64:L18
      358  s1266  op163 assign         i32:L18  i32:L19
      359  s1269  op22  br_if          i32:L19  i32:K112=351  i32:K113=360
      360  s1273  op132 add            i64:L18  i64:L0  i64:K3=1120
      361  s1277  op163 assign         i64:L10  i64:L18
      362  s1280  op37  br             i32:K114=363
      363  s1282  op163 assign         i64:L1  i64:L10
      364  s1285  op132 add            i64:L18  i64:L10  i64:K1=1
      365  s1289  op163 assign         i64:L10  i64:L18
      366  s1292  op204 load           i32:L18  i64:L1  i64:K0=0
      367  s1296  op22  br_if          i32:L18  i32:K114=363  i32:K110=206
      368  s1300  op204 load           i32:L18  i64:L1  i64:K0=0
      369  s1304  op55                 i32:L18  i32:K319=117  i32*:K28=195  i32*:K317=370
      370  s1309  op204 load           i32:L18  i64:L10  i64:K2=2
      371  s1313  op55                 i32:L18  i32:K308=115  i32*:K28=195  i32*:K306=372
      372  s1318  op204 load           i32:L18  i64:L10  i64:K13=3
      373  s1322  op55                 i32:L18  i32:K83=114  i32*:K28=195  i32*:K305=374
      374  s1327  op204 load           i32:L18  i64:L10  i64:K5=4
      375  s1331  op55                 i32:L18  i32:K36=47  i32*:K28=195  i32*:K70=376
      376  s1336  op204 load           i32:L18  i64:L10  i64:K16=5
      377  s1340  op55                 i32:L18  i32:K304=108  i32*:K28=195  i32*:K303=378
      378  s1345  op204 load           i32:L18  i64:L10  i64:K10=6
      379  s1349  op55                 i32:L18  i32:K85=105  i32*:K28=195  i32*:K302=380
      380  s1354  op204 load           i32:L18  i64:L10  i64:K11=7
      381  s1358  op55                 i32:L18  i32:K301=98  i32*:K28=195  i32*:K34=191
      382  s1363  op163 assign         i32:L3  i32:K0=0
      383  s1366  op204 load           i32:L18  i64:L0  i64:K3=1120
      384  s1370  op22  br_if          i32:L18  i32:K299=385  i32:K59=174
      385  s1374  op132 add            i64:L18  i64:L0  i64:K3=1120
      386  s1378  op163 assign         i64:L1  i64:L18
      387  s1381  op37  br             i32:K126=388
      388  s1383  op132 add            i32:L18  i32:L3  i32:K1=1
      389  s1387  op163 assign         i32:L3  i32:L18
      390  s1390  op204 load           i32:L18  i64:L1  i64:K1=1
      391  s1394  op163 assign         i32:L2  i32:L18
      392  s1397  op132 add            i64:L18  i64:L1  i64:K1=1
      393  s1401  op163 assign         i64:L1  i64:L18
      394  s1404  op163 assign         i32:L18  i32:L2
      395  s1407  op22  br_if          i32:L2  i32:K126=388  i32:K59=174
      396  s1411  op163 assign         i64:L1  i64:L10
      397  s1414  op132 add            i64:L18  i64:L10  i64:K1=1
      398  s1418  op163 assign         i64:L10  i64:L18
      399  s1421  op204 load           i32:L18  i64:L1  i64:K0=0
      400  s1425  op22  br_if          i32:L18  i32:K147=396  i32:K295=401
      401  s1429  op235 global.get     i64:L19  i32:K1=1
      402  s1432  op132 add            i64:L19  i64:L19  i64:K293=28
      403  s1436  op163 assign         i64:L10  i64:L19
      404  s1439  op150                i64:L19  i64:L19  i64:K0=0
      405  s1443  op180                i64:L19  i64:L1  i64:K0=0
      406  s1447  op132 add            i64:L18  i64:L1  i64:K7=8
      407  s1451  op132 add            i64:L19  i64:L10  i64:K7=8
      408  s1455  op142                i32:L19  i64:L19  i64:K0=0
      409  s1459  op98                 i32:L19  i64:L18  i64:K0=0
      410  s1463  op132 add            i64:L18  i64:L0  i64:K3=1120
      411  s1467  op4   call           i64:L18  i32:K56=11  i64:L18
      412  s1470  op163 assign         i64:L1  i64:L18
      413  s1473  op22  br_if          i64:L18  i32:K289=419  i32:K131=414
      414  s1477  op235 global.get     i64:L18  i32:K1=1
      415  s1480  op132 add            i64:L18  i64:L18  i64:K42=224
      416  s1484  op142                i32:L18  i64:L18  i64:K0=0
      417  s1488  op163 assign         i32:L3  i32:L18
      418  s1491  op37  br             i32:K80=163
      419  s1493  op4   call           i32:L18  i32:K41=12  i64:L1
      420  s1496  op37  br             i32:K131=414
      421  s1498  op163 assign         i32:L18  i32:L3
      422  s1501  op55                 i32:L3  i32:K5=4  i32*:K132=759  i32*:K287=761
      423  s1506  op235 global.get     i64:L18  i32:K1=1
      424  s1509  op132 add            i64:L18  i64:L18  i64:K101=248
      425  s1513  op150                i64:L18  i64:L18  i64:K0=0
      426  s1517  op163 assign         i64:L6  i64:L18
      427  s1520  op22  br_if          i64:L18  i32:K284=443  i32:K68=428
      428  s1524  op235 global.get     i64:L18  i32:K1=1
      429  s1527  op163 assign         i64:L10  i64:L18
      430  s1530  op163 assign         i32:L3  i32:K0=0
      431  s1533  op4   call           i64:L18  i32:K13=3  i32:K0=0
      432  s1536  op163 assign         i64:L1  i64:L18
      433  s1539  op132 add            i64:L18  i64:L10  i64:K136=232
      434  s1543  op4   call           i64:L19  i32:K48=13  i64:K0=0
      435  s1546  op180                i64:L19  i64:L18  i64:K0=0
      436  s1550  op132 add            i64:L18  i64:L0  i64:K9=2144
      437  s1554  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      438  s1557  op132 add            i64:L18  i64:L0  i64:K8=864
      439  s1561  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      440  s1564  op142                i32:L18  i64:L1  i64:K12=16
      441  s1568  op163 assign         i32:L11  i32:L18
      442  s1571  op22  br_if          i32:L18  i32:K281=691  i32:K139=674
      443  s1575  op142                i32:L18  i64:L6  i64:K12=16
      444  s1579  op163 assign         i32:L3  i32:L18
      445  s1582  op22  br_if          i32:L18  i32:K278=446  i32:K68=428
      446  s1586  op132 add            i64:L18  i64:L6  i64:K14=32
      447  s1590  op163 assign         i64:L9  i64:L18
      448  s1593  op132 add            i64:L18  i64:L0  i64:K3=1120
      449  s1597  op159                i64:L18  i64:L18  i64:K1=1
      450  s1601  op163 assign         i64:L8  i64:L18
      451  s1604  op132 add            i64:L18  i64:L0  i64:K274=1136
      452  s1608  op163 assign         i64:L5  i64:L18
      453  s1611  op163 assign         i32:L13  i32:K0=0
      454  s1614  op37  br             i32:K143=455
      455  s1616  op142                i32:L18  i64:L9  i64:K0=0
      456  s1620  op55                 i32:L18  i32:K144=25  i32*:K145=457  i32*:K273=464
      457  s1625  op142                i64:L19  i64:L9  i64:K5=4
      458  s1629  op132 add            i64:L18  i64:L9  i64:L19
      459  s1633  op163 assign         i64:L9  i64:L18
      460  s1636  op132 add            i32:L18  i32:L13  i32:K1=1
      461  s1640  op163 assign         i32:L13  i32:L18
      462  s1643  op163 assign         i32:L19  i32:L3
      463  s1646  op20                 i32:L18  i32:L3  i32*:K143=455  i32*:K68=428
      464  s1651  op150                i64:L19  i64:L9  i64:K21=24
      465  s1655  op132 add            i64:L19  i64:L19  i64:L6
      466  s1659  op180                i64:L19  i64:L0  i64:K9=2144
      467  s1663  op98                 i32:K43=9  i64:L0  i64:K18=352
      468  s1667  op4   call           i32:L18  i32:K1=1
      469  s1670  op132 add            i64:L19  i64:L0  i64:K9=2144
      470  s1674  op132 add            i64:L20  i64:L0  i64:K8=864
      471  s1678  op132 add            i64:L21  i64:L0  i64:K3=1120
      472  s1682  op132 add            i64:L22  i64:L0  i64:K18=352
      473  s1686  op132 add            i64:L23  i64:L0  i64:K19=608
      474  s1690  op4   call           i32:L18  i32:K0=0  i32:L18  i64:L19  i64:L20  i32:K43=9  i64:L21  i64:L22  i64:L23
      475  s1693  op163 assign         i32:L14  i32:L18
      476  s1696  op142                i32:L18  i64:L0  i64:K3=1120
      477  s1700  op163 assign         i32:L2  i32:K0=0
      478  s1703  op98                 i32:K0=0  i64:L5  i64:K0=0
      479  s1707  op180                i64:K0=0  i64:L0  i64:K267=1128
      480  s1711  op180                i64:K0=0  i64:L0  i64:K3=1120
      481  s1715  op91                 i32:L18  i32:L18  i32:K5=4
      482  s1719  op163 assign         i32:L15  i32:L18
      483  s1722  op163 assign         i32:L7  i32:K10=6
      484  s1725  op142                i32:L18  i64:L9  i64:K21=24
      485  s1729  op163 assign         i32:L16  i32:L18
      486  s1732  op163 assign         i32:L3  i32:L18
      487  s1735  op37  br             i32:K151=488
      488  s1737  op163 assign         i32:L17  i32:L7
      489  s1740  op132 add            i32:L18  i32:L7  i32:K23=4294967295
      490  s1744  op163 assign         i32:L7  i32:L18
      491  s1747  op163 assign         i32:L12  i32:L2
      492  s1750  op132 add            i32:L18  i32:L2  i32:K1=1
      493  s1754  op163 assign         i32:L2  i32:L18
      494  s1757  op106                i32:L18  i32:L3  i32:K4=15
      495  s1761  op163 assign         i32:L11  i32:L18
      496  s1764  op192                i32:L18  i32:L3  i32:K5=4
      497  s1768  op163 assign         i32:L3  i32:L18
      498  s1771  op163 assign         i32:L18  i32:L11
      499  s1774  op22  br_if          i32:L11  i32:K151=488  i32:K263=500
      500  s1778  op65                 i32:L18  i32:K11=7  i32:L12
      501  s1782  op163 assign         i32:L3  i32:L18
      502  s1785  op16                 i32:L19  i32:L18  i32:K0=0
      503  s1789  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      504  s1794  op163 assign         i32:L7  i32:L18
      505  s1797  op132 add            i64:L18  i64:L0  i64:K3=1120
      506  s1801  op163 assign         i64:L1  i64:L18
      507  s1804  op163 assign         i32:L18  i32:L12
      508  s1807  op110                i32:L12  i32:K10=6  i32*:K155=509  i32*:K260=519
      509  s1812  op132 add            i32:L18  i32:L7  i32:L2
      510  s1816  op163 assign         i32:L2  i32:L18
      511  s1819  op91                 i32:L18  i32:L18  i32:K1=1
      512  s1823  op163 assign         i32:L11  i32:L18
      513  s1826  op132 add            i32:L18  i32:L7  i32:L12
      514  s1830  op202                i32:L18  i32:L18  i32:K2=2
      515  s1834  op163 assign         i32:L3  i32:L18
      516  s1837  op163 assign         i32:L18  i32:L7
      517  s1840  op65                 i32:L19  i32:K0=0  i32:L12
      518  s1844  op152                i32:L7  i32:L19  i32*:K157=526  i32*:K258=532
      519  s1849  op132 add            i64:L18  i64:L0  i64:K3=1120
      520  s1853  op10                 i64:L19  i32:L3
      521  s1856  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K17=48  i64:L19
      522  s1859  op10                 i64:L19  i32:L17
      523  s1862  op132 add            i64:L18  i64:L8  i64:L19
      524  s1866  op163 assign         i64:L1  i64:L18
      525  s1869  op37  br             i32:K155=509
      526  s1871  op252                i32:L18  i32:L15  i32:K0=0
      527  s1875  op163 assign         i32:L2  i32:L18
      528  s1878  op187                i32:L18  i32:L14
      529  s1881  op163 assign         i32:L7  i32:L18
      530  s1884  op163 assign         i32:L18  i32:L11
      531  s1887  op22  br_if          i32:L11  i32:K256=568  i32:K161=560
      532  s1891  op91                 i32:L18  i32:L2  i32:K46=2147483646
      533  s1895  op163 assign         i32:L7  i32:L18
      534  s1898  op163 assign         i32:L2  i32:K0=0
      535  s1901  op37  br             i32:K163=536
      536  s1903  op235 global.get     i64:L19  i32:K1=1
      537  s1906  op132 add            i64:L19  i64:L19  i64:K22=116
      538  s1910  op163 assign         i64:L10  i64:L19
      539  s1913  op192                i32:L20  i32:L16  i32:L3
      540  s1917  op10                 i64:L20  i32:L20
      541  s1920  op91                 i64:L20  i64:L20  i64:K4=15
      542  s1924  op132 add            i64:L19  i64:L19  i64:L20
      543  s1928  op204 load           i32:L19  i64:L19  i64:K0=0
      544  s1932  op44  store          i32:L19  i64:L1  i64:K0=0
      545  s1936  op132 add            i32:L21  i32:L3  i32:K47=4294967292
      546  s1940  op192                i32:L20  i32:L16  i32:L21
      547  s1944  op10                 i64:L20  i32:L20
      548  s1947  op91                 i64:L20  i64:L20  i64:K4=15
      549  s1951  op132 add            i64:L19  i64:L10  i64:L20
      550  s1955  op204 load           i32:L19  i64:L19  i64:K0=0
      551  s1959  op44  store          i32:L19  i64:L1  i64:K1=1
      552  s1963  op132 add            i32:L18  i32:L3  i32:K49=4294967288
      553  s1967  op163 assign         i32:L3  i32:L18
      554  s1970  op132 add            i64:L18  i64:L1  i64:K2=2
      555  s1974  op163 assign         i64:L1  i64:L18
      556  s1977  op132 add            i32:L18  i32:L2  i32:K2=2
      557  s1981  op163 assign         i32:L2  i32:L18
      558  s1984  op163 assign         i32:L19  i32:L7
      559  s1987  op55                 i32:L18  i32:L7  i32*:K163=536  i32*:K157=526
      560  s1992  op163 assign         i32:L19  i32:L2
      561  s1995  op91                 i32:L18  i32:L7  i32:L2
      562  s1999  op163 assign         i32:L2  i32:L18
      563  s2002  op44  store          i32:K0=0  i64:L1  i64:K0=0
      564  s2006  op235 global.get     i64:L18  i32:K1=1
      565  s2009  op132 add            i64:L18  i64:L18  i64:K30=528
      566  s2013  op163 assign         i64:L10  i64:L18
      567  s2016  op37  br             i32:K167=580
      568  s2018  op235 global.get     i64:L19  i32:K1=1
      569  s2021  op132 add            i64:L19  i64:L19  i64:K22=116
      570  s2025  op163 assign         i32:L21  i32:L3
      571  s2028  op192                i32:L20  i32:L16  i32:L3
      572  s2032  op10                 i64:L20  i32:L20
      573  s2035  op91                 i64:L20  i64:L20  i64:K4=15
      574  s2039  op132 add            i64:L19  i64:L19  i64:L20
      575  s2043  op204 load           i32:L19  i64:L19  i64:K0=0
      576  s2047  op44  store          i32:L19  i64:L1  i64:K0=0
      577  s2051  op132 add            i64:L18  i64:L1  i64:K1=1
      578  s2055  op163 assign         i64:L1  i64:L18
      579  s2058  op37  br             i32:K161=560
      580  s2060  op163 assign         i64:L1  i64:L10
      581  s2063  op132 add            i64:L18  i64:L10  i64:K1=1
      582  s2067  op163 assign         i64:L10  i64:L18
      583  s2070  op204 load           i32:L18  i64:L1  i64:K0=0
      584  s2074  op22  br_if          i32:L18  i32:K167=580  i32:K248=585
      585  s2078  op132 add            i64:L18  i64:L9  i64:K7=8
      586  s2082  op163 assign         i64:L10  i64:L18
      587  s2085  op37  br             i32:K169=588
      588  s2087  op204 load           i32:L19  i64:L10  i64:K0=0
      589  s2091  op163 assign         i32:L3  i32:L19
      590  s2094  op44  store          i32:L19  i64:L1  i64:K0=0
      591  s2098  op235 global.get     i64:L18  i32:K1=1
      592  s2101  op163 assign         i64:L4  i64:L18
      593  s2104  op132 add            i64:L18  i64:L1  i64:K1=1
      594  s2108  op163 assign         i64:L1  i64:L18
      595  s2111  op132 add            i64:L18  i64:L10  i64:K1=1
      596  s2115  op163 assign         i64:L10  i64:L18
      597  s2118  op163 assign         i32:L18  i32:L19
      598  s2121  op22  br_if          i32:L19  i32:K169=588  i32:K246=599
      599  s2125  op132 add            i64:L18  i64:L4  i64:K30=528
      600  s2129  op163 assign         i64:L1  i64:L18
      601  s2132  op37  br             i32:K171=602
      602  s2134  op163 assign         i64:L10  i64:L1
      603  s2137  op132 add            i64:L18  i64:L1  i64:K1=1
      604  s2141  op163 assign         i64:L1  i64:L18
      605  s2144  op204 load           i32:L18  i64:L10  i64:K0=0
      606  s2148  op22  br_if          i32:L18  i32:K171=602  i32:K244=607
      607  s2152  op195                i32:K38=44  i64:L10  i64:K0=0
      608  s2156  op235 global.get     i64:L18  i32:K1=1
      609  s2159  op132 add            i64:L18  i64:L18  i64:K30=528
      610  s2163  op163 assign         i64:L10  i64:L18
      611  s2166  op37  br             i32:K173=612
      612  s2168  op163 assign         i64:L1  i64:L10
      613  s2171  op132 add            i64:L18  i64:L10  i64:K1=1
      614  s2175  op163 assign         i64:L10  i64:L18
      615  s2178  op204 load           i32:L18  i64:L1  i64:K0=0
      616  s2182  op22  br_if          i32:L18  i32:K173=612  i32:K242=617
      617  s2186  op132 add            i64:L18  i64:L0  i64:K3=1120
      618  s2190  op163 assign         i64:L10  i64:L18
      619  s2193  op37  br             i32:K175=620
      620  s2195  op204 load           i32:L19  i64:L10  i64:K0=0
      621  s2199  op163 assign         i32:L3  i32:L19
      622  s2202  op44  store          i32:L19  i64:L1  i64:K0=0
      623  s2206  op235 global.get     i64:L18  i32:K1=1
      624  s2209  op163 assign         i64:L4  i64:L18
      625  s2212  op132 add            i64:L18  i64:L1  i64:K1=1
      626  s2216  op163 assign         i64:L1  i64:L18
      627  s2219  op132 add            i64:L18  i64:L10  i64:K1=1
      628  s2223  op163 assign         i64:L10  i64:L18
      629  s2226  op163 assign         i32:L18  i32:L19
      630  s2229  op22  br_if          i32:L19  i32:K175=620  i32:K239=631
      631  s2233  op132 add            i64:L18  i64:L4  i64:K30=528
      632  s2237  op163 assign         i64:L1  i64:L18
      633  s2240  op37  br             i32:K177=634
      634  s2242  op163 assign         i64:L10  i64:L1
      635  s2245  op132 add            i64:L18  i64:L1  i64:K1=1
      636  s2249  op163 assign         i64:L1  i64:L18
      637  s2252  op204 load           i32:L18  i64:L10  i64:K0=0
      638  s2256  op22  br_if          i32:L18  i32:K177=634  i32:K237=639
      639  s2260  op195                i32:K38=44  i64:L10  i64:K0=0
      640  s2264  op235 global.get     i64:L18  i32:K1=1
      641  s2267  op132 add            i64:L18  i64:L18  i64:K30=528
      642  s2271  op163 assign         i64:L1  i64:L18
      643  s2274  op163 assign         i32:L18  i32:L2
      644  s2277  op22  br_if          i32:L2  i32:K178=649  i32:K72=657
      645  s2281  op235 global.get     i64:L18  i32:K1=1
      646  s2284  op132 add            i64:L18  i64:L18  i64:K30=528
      647  s2288  op163 assign         i64:L1  i64:L18
      648  s2291  op37  br             i32:K181=665
      649  s2293  op163 assign         i64:L10  i64:L1
      650  s2296  op132 add            i64:L18  i64:L1  i64:K1=1
      651  s2300  op163 assign         i64:L1  i64:L18
      652  s2303  op204 load           i32:L18  i64:L10  i64:K0=0
      653  s2307  op22  br_if          i32:L18  i32:K178=649  i32:K234=654
      654  s2311  op163 assign         i64:L18  i64:L10
      655  s2314  op195                i32:K183=49  i64:L10  i64:K0=0
      656  s2318  op37  br             i32:K184=645
      657  s2320  op163 assign         i64:L10  i64:L1
      658  s2323  op132 add            i64:L18  i64:L1  i64:K1=1
      659  s2327  op163 assign         i64:L1  i64:L18
      660  s2330  op204 load           i32:L18  i64:L10  i64:K0=0
      661  s2334  op22  br_if          i32:L18  i32:K72=657  i32:K232=662
      662  s2338  op163 assign         i64:L18  i64:L10
      663  s2341  op195                i32:K17=48  i64:L10  i64:K0=0
      664  s2345  op37  br             i32:K184=645
      665  s2347  op163 assign         i64:L10  i64:L1
      666  s2350  op132 add            i64:L18  i64:L1  i64:K1=1
      667  s2354  op163 assign         i64:L1  i64:L18
      668  s2357  op204 load           i32:L18  i64:L10  i64:K0=0
      669  s2361  op22  br_if          i32:L18  i32:K181=665  i32:K231=670
      670  s2365  op195                i32:K120=124  i64:L10  i64:K0=0
      671  s2369  op142                i32:L18  i64:L6  i64:K12=16
      672  s2373  op163 assign         i32:L3  i32:L18
      673  s2376  op37  br             i32:K145=457
      674  s2378  op163 assign         i32:L3  i32:K0=0
      675  s2381  op132 add            i64:L18  i64:L0  i64:K3=1120
      676  s2385  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K20=512
      677  s2388  op132 add            i64:L18  i64:L0  i64:K17=48
      678  s2392  op132 add            i64:L19  i64:L0  i64:K8=864
      679  s2396  op180                i64:L19  i64:L18  i64:K0=0
      680  s2400  op98                 i32:L11  i64:L0  i64:K14=32
      681  s2404  op235 global.get     i64:L18  i32:K1=1
      682  s2407  op163 assign         i64:L1  i64:L18
      683  s2410  op132 add            i64:L19  i64:L0  i64:K9=2144
      684  s2414  op180                i64:L19  i64:L0  i64:K24=40
      685  s2418  op132 add            i64:L18  i64:L0  i64:K3=1120
      686  s2422  op132 add            i64:L19  i64:L1  i64:K183=49
      687  s2426  op132 add            i64:L20  i64:L0  i64:K14=32
      688  s2430  op4   call           i32:L18  i32:K51=20  i64:L18  i64:K20=512  i64:L19  i64:L20
      689  s2433  op204 load           i32:L18  i64:L0  i64:K3=1120
      690  s2437  op22  br_if          i32:L18  i32:K230=748  i32:K188=740
      691  s2441  op132 add            i64:L18  i64:L1  i64:K14=32
      692  s2445  op163 assign         i64:L4  i64:L18
      693  s2448  op163 assign         i32:L2  i32:K0=0
      694  s2451  op37  br             i32:K189=695
      695  s2453  op142                i32:L18  i64:L4  i64:K0=0
      696  s2457  op163 assign         i32:L7  i32:L18
      697  s2460  op152                i32:L18  i32:K41=12  i32*:K190=705  i32*:K228=714
      698  s2465  op142                i64:L19  i64:L4  i64:K5=4
      699  s2469  op132 add            i64:L18  i64:L4  i64:L19
      700  s2473  op163 assign         i64:L4  i64:L18
      701  s2476  op132 add            i32:L18  i32:L2  i32:K1=1
      702  s2480  op163 assign         i32:L2  i32:L18
      703  s2483  op163 assign         i32:L19  i32:L11
      704  s2486  op55                 i32:L18  i32:L11  i32*:K189=695  i32*:K139=674
      705  s2491  op132 add            i32:L18  i32:L3  i32:K1=1
      706  s2495  op163 assign         i32:L7  i32:L18
      707  s2498  op142                i64:L19  i64:L4  i64:K7=8
      708  s2502  op132 add            i64:L18  i64:L4  i64:L19
      709  s2506  op163 assign         i64:L1  i64:L18
      710  s2509  op132 add            i64:L18  i64:L0  i64:K8=864
      711  s2513  op163 assign         i64:L10  i64:L18
      712  s2516  op163 assign         i32:L18  i32:L3
      713  s2519  op22  br_if          i32:L3  i32:K192=731  i32:K226=719
      714  s2523  op163 assign         i32:L18  i32:L7
      715  s2526  op55                 i32:L7  i32:K223=2147483672  i32*:K195=698  i32*:K190=705
      716  s2531  op163 assign         i32:L18  i32:L7
      717  s2534  op163 assign         i32:L3  i32:L7
      718  s2537  op37  br             i32:K195=698
      719  s2539  op132 add            i64:L18  i64:L0  i64:K9=2144
      720  s2543  op163 assign         i64:L10  i64:L18
      721  s2546  op37  br             i32:K196=722
      722  s2548  op204 load           i32:L19  i64:L1  i64:K0=0
      723  s2552  op163 assign         i32:L3  i32:L19
      724  s2555  op44  store          i32:L19  i64:L10  i64:K0=0
      725  s2559  op132 add            i64:L18  i64:L10  i64:K1=1
      726  s2563  op163 assign         i64:L10  i64:L18
      727  s2566  op132 add            i64:L18  i64:L1  i64:K1=1
      728  s2570  op163 assign         i64:L1  i64:L18
      729  s2573  op163 assign         i32:L18  i32:L19
      730  s2576  op22  br_if          i32:L19  i32:K196=722  i32:K197=716
      731  s2580  op204 load           i32:L19  i64:L1  i64:K0=0
      732  s2584  op163 assign         i32:L3  i32:L19
      733  s2587  op44  store          i32:L19  i64:L10  i64:K0=0
      734  s2591  op132 add            i64:L18  i64:L10  i64:K1=1
      735  s2595  op163 assign         i64:L10  i64:L18
      736  s2598  op132 add            i64:L18  i64:L1  i64:K1=1
      737  s2602  op163 assign         i64:L1  i64:L18
      738  s2605  op163 assign         i32:L18  i32:L19
      739  s2608  op22  br_if          i32:L19  i32:K192=731  i32:K197=716
      740  s2612  op132 add            i64:L18  i64:L0  i64:K3=1120
      741  s2616  op163 assign         i32:L19  i32:L3
      742  s2619  op4   call           void:-  i32:K2=2  i32:K222=2003  i32:K199=2501020  i64:L18  i32:L3
      743  s2622  op235 global.get     i64:L18  i32:K1=1
      744  s2625  op132 add            i64:L18  i64:L18  i64:K42=224
      745  s2629  op142                i32:L18  i64:L18  i64:K0=0
      746  s2633  op163 assign         i32:L3  i32:L18
      747  s2636  op37  br             i32:K159=421
      748  s2638  op132 add            i64:L18  i64:L0  i64:K3=1120
      749  s2642  op163 assign         i64:L1  i64:L18
      750  s2645  op37  br             i32:K200=751
      751  s2647  op132 add            i32:L18  i32:L3  i32:K1=1
      752  s2651  op163 assign         i32:L3  i32:L18
      753  s2654  op204 load           i32:L18  i64:L1  i64:K1=1
      754  s2658  op163 assign         i32:L2  i32:L18
      755  s2661  op132 add            i64:L18  i64:L1  i64:K1=1
      756  s2665  op163 assign         i64:L1  i64:L18
      757  s2668  op163 assign         i32:L18  i32:L2
      758  s2671  op22  br_if          i32:L2  i32:K200=751  i32:K188=740
      759  s2675  op163 assign         i32:L18  i32:L3
      760  s2678  op55                 i32:L3  i32:K16=5  i32*:K201=1010  i32*:K219=1013
      761  s2683  op132 add            i64:L18  i64:L0  i64:K3=1120
      762  s2687  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      763  s2690  op132 add            i64:L18  i64:L0  i64:K3=1120
      764  s2694  op4   call           i32:L18  i32:K10=6  i64:L18  i32:K29=200
      765  s2697  op132 add            i64:L18  i64:L0  i64:K9=2144
      766  s2701  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      767  s2704  op132 add            i64:L18  i64:L0  i64:K3=1120
      768  s2708  op163 assign         i64:L1  i64:L18
      769  s2711  op132 add            i64:L18  i64:L0  i64:K9=2144
      770  s2715  op163 assign         i64:L4  i64:L18
      771  s2718  op163 assign         i64:L10  i64:L18
      772  s2721  op37  br             i32:K203=773
      773  s2723  op204 load           i32:L19  i64:L1  i64:K0=0
      774  s2727  op163 assign         i32:L3  i32:L19
      775  s2730  op44  store          i32:L19  i64:L10  i64:K0=0
      776  s2734  op132 add            i64:L18  i64:L10  i64:K1=1
      777  s2738  op163 assign         i64:L10  i64:L18
      778  s2741  op132 add            i64:L18  i64:L1  i64:K1=1
      779  s2745  op163 assign         i64:L1  i64:L18
      780  s2748  op163 assign         i32:L18  i32:L19
      781  s2751  op22  br_if          i32:L19  i32:K203=773  i32:K204=782
      782  s2755  op163 assign         i64:L1  i64:L4
      783  s2758  op132 add            i64:L18  i64:L4  i64:K1=1
      784  s2762  op163 assign         i64:L4  i64:L18
      785  s2765  op204 load           i32:L18  i64:L1  i64:K0=0
      786  s2769  op22  br_if          i32:L18  i32:K204=782  i32:K217=787
      787  s2773  op235 global.get     i64:L19  i32:K1=1
      788  s2776  op132 add            i64:L19  i64:L19  i64:K24=40
      789  s2780  op163 assign         i64:L10  i64:L19
      790  s2783  op150                i64:L19  i64:L19  i64:K0=0
      791  s2787  op180                i64:L19  i64:L1  i64:K0=0
      792  s2791  op132 add            i64:L18  i64:L1  i64:K7=8
      793  s2795  op132 add            i64:L19  i64:L10  i64:K7=8
      794  s2799  op204 load           i32:L19  i64:L19  i64:K0=0
      795  s2803  op44  store          i32:L19  i64:L18  i64:K0=0
      796  s2807  op132 add            i64:L18  i64:L0  i64:K8=864
      797  s2811  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      798  s2814  op132 add            i64:L18  i64:L0  i64:K3=1120
      799  s2818  op163 assign         i64:L1  i64:L18
      800  s2821  op132 add            i64:L18  i64:L0  i64:K8=864
      801  s2825  op163 assign         i64:L4  i64:L18
      802  s2828  op163 assign         i64:L10  i64:L18
      803  s2831  op37  br             i32:K206=804
      804  s2833  op204 load           i32:L19  i64:L1  i64:K0=0
      805  s2837  op163 assign         i32:L3  i32:L19
      806  s2840  op44  store          i32:L19  i64:L10  i64:K0=0
      807  s2844  op132 add            i64:L18  i64:L10  i64:K1=1
      808  s2848  op163 assign         i64:L10  i64:L18
      809  s2851  op132 add            i64:L18  i64:L1  i64:K1=1
      810  s2855  op163 assign         i64:L1  i64:L18
      811  s2858  op163 assign         i32:L18  i32:L19
      812  s2861  op22  br_if          i32:L19  i32:K206=804  i32:K207=813
      813  s2865  op163 assign         i64:L1  i64:L4
      814  s2868  op132 add            i64:L18  i64:L4  i64:K1=1
      815  s2872  op163 assign         i64:L4  i64:L18
      816  s2875  op204 load           i32:L18  i64:L1  i64:K0=0
      817  s2879  op22  br_if          i32:L18  i32:K207=813  i32:K215=818
      818  s2883  op235 global.get     i64:L19  i32:K1=1
      819  s2886  op132 add            i64:L19  i64:L19  i64:K52=64
      820  s2890  op163 assign         i64:L10  i64:L19
      821  s2893  op150                i64:L19  i64:L19  i64:K0=0
      822  s2897  op180                i64:L19  i64:L1  i64:K0=0
      823  s2901  op132 add            i64:L18  i64:L1  i64:K17=48
      824  s2905  op132 add            i64:L19  i64:L10  i64:K17=48
      825  s2909  op142                i32:L19  i64:L19  i64:K0=0
      826  s2913  op98                 i32:L19  i64:L18  i64:K0=0
      827  s2917  op132 add            i64:L18  i64:L1  i64:K24=40
      828  s2921  op132 add            i64:L19  i64:L10  i64:K24=40
      829  s2925  op150                i64:L19  i64:L19  i64:K0=0
      830  s2929  op180                i64:L19  i64:L18  i64:K0=0
      831  s2933  op132 add            i64:L18  i64:L1  i64:K14=32
      832  s2937  op132 add            i64:L19  i64:L10  i64:K14=32
      833  s2941  op150                i64:L19  i64:L19  i64:K0=0
      834  s2945  op180                i64:L19  i64:L18  i64:K0=0
      835  s2949  op132 add            i64:L18  i64:L1  i64:K21=24
      836  s2953  op132 add            i64:L19  i64:L10  i64:K21=24
      837  s2957  op150                i64:L19  i64:L19  i64:K0=0
      838  s2961  op180                i64:L19  i64:L18  i64:K0=0
      839  s2965  op132 add            i64:L18  i64:L1  i64:K12=16
      840  s2969  op132 add            i64:L19  i64:L10  i64:K12=16
      841  s2973  op150                i64:L19  i64:L19  i64:K0=0
      842  s2977  op180                i64:L19  i64:L18  i64:K0=0
      843  s2981  op132 add            i64:L18  i64:L1  i64:K7=8
      844  s2985  op132 add            i64:L19  i64:L10  i64:K7=8
      845  s2989  op150                i64:L19  i64:L19  i64:K0=0
      846  s2993  op180                i64:L19  i64:L18  i64:K0=0
      847  s2997  op132 add            i64:L18  i64:L0  i64:K19=608
      848  s3001  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K32=144
      849  s3004  op132 add            i64:L18  i64:L0  i64:K18=352
      850  s3008  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K32=144
      851  s3011  op132 add            i64:L18  i64:L0  i64:K9=2144
      852  s3015  op132 add            i64:L19  i64:L0  i64:K19=608
      853  s3019  op4   call           i32:L18  i32:K33=18  i64:L18  i64:L19
      854  s3022  op163 assign         i32:L3  i32:L18
      855  s3025  op132 add            i64:L18  i64:L0  i64:K8=864
      856  s3029  op132 add            i64:L19  i64:L0  i64:K18=352
      857  s3033  op4   call           i32:L18  i32:K33=18  i64:L18  i64:L19
      858  s3036  op163 assign         i32:L2  i32:L18
      859  s3039  op163 assign         i32:L18  i32:L3
      860  s3042  op78                 i32:L3  i32:K0=0  i32*:K73=861  i32*:K285=863
      861  s3047  op163 assign         i32:L18  i32:L2
      862  s3050  op78                 i32:L2  i32:K0=0  i32*:K142=868  i32*:K213=888
      863  s3055  op235 global.get     i64:L18  i32:K1=1
      864  s3058  op132 add            i64:L18  i64:L18  i64:K61=1040
      865  s3062  op150                i64:L19  i64:L0  i64:K216=704
      866  s3066  op98                 i64:L19  i64:L18  i64:K0=0
      867  s3070  op37  br             i32:K73=861
      868  s3072  op132 add            i64:L18  i64:L0  i64:K9=2144
      869  s3076  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      870  s3079  op132 add            i64:L18  i64:L0  i64:K9=2144
      871  s3083  op4   call           i32:L18  i32:K7=8  i64:L18  i32:K29=200
      872  s3086  op132 add            i64:L18  i64:L0  i64:K8=864
      873  s3090  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      874  s3093  op132 add            i64:L18  i64:L0  i64:K8=864
      875  s3097  op4   call           i32:L18  i32:K11=7  i64:L18  i32:K29=200
      876  s3100  op132 add            i64:L18  i64:L0  i64:K19=608
      877  s3104  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      878  s3107  op132 add            i64:L18  i64:L0  i64:K19=608
      879  s3111  op4   call           i32:L18  i32:K10=6  i64:L18  i32:K29=200
      880  s3114  op132 add            i64:L18  i64:L0  i64:K18=352
      881  s3118  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      882  s3121  op132 add            i64:L18  i64:L0  i64:K19=608
      883  s3125  op163 assign         i64:L1  i64:L18
      884  s3128  op132 add            i64:L18  i64:L0  i64:K18=352
      885  s3132  op163 assign         i64:L4  i64:L18
      886  s3135  op163 assign         i64:L10  i64:L18
      887  s3138  op37  br             i32:K75=893
      888  s3140  op235 global.get     i64:L18  i32:K1=1
      889  s3143  op132 add            i64:L18  i64:L18  i64:K205=1044
      890  s3147  op150                i64:L19  i64:L0  i64:K218=448
      891  s3151  op98                 i64:L19  i64:L18  i64:K0=0
      892  s3155  op37  br             i32:K142=868
      893  s3157  op204 load           i32:L19  i64:L1  i64:K0=0
      894  s3161  op163 assign         i32:L3  i32:L19
      895  s3164  op44  store          i32:L19  i64:L10  i64:K0=0
      896  s3168  op132 add            i64:L18  i64:L10  i64:K1=1
      897  s3172  op163 assign         i64:L10  i64:L18
      898  s3175  op132 add            i64:L18  i64:L1  i64:K1=1
      899  s3179  op163 assign         i64:L1  i64:L18
      900  s3182  op163 assign         i32:L18  i32:L19
      901  s3185  op22  br_if          i32:L19  i32:K75=893  i32:K202=902
      902  s3189  op163 assign         i64:L1  i64:L4
      903  s3192  op132 add            i64:L18  i64:L4  i64:K1=1
      904  s3196  op163 assign         i64:L4  i64:L18
      905  s3199  op204 load           i32:L18  i64:L1  i64:K0=0
      906  s3203  op22  br_if          i32:L18  i32:K202=902  i32:K220=907
      907  s3207  op235 global.get     i64:L19  i32:K1=1
      908  s3210  op132 add            i64:L19  i64:L19  i64:K24=40
      909  s3214  op163 assign         i64:L10  i64:L19
      910  s3217  op150                i64:L19  i64:L19  i64:K0=0
      911  s3221  op180                i64:L19  i64:L1  i64:K0=0
      912  s3225  op132 add            i64:L18  i64:L1  i64:K7=8
      913  s3229  op132 add            i64:L19  i64:L10  i64:K7=8
      914  s3233  op204 load           i32:L19  i64:L19  i64:K0=0
      915  s3237  op44  store          i32:L19  i64:L18  i64:K0=0
      916  s3241  op132 add            i64:L18  i64:L0  i64:K64=96
      917  s3245  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
      918  s3248  op132 add            i64:L18  i64:L0  i64:K19=608
      919  s3252  op163 assign         i64:L1  i64:L18
      920  s3255  op132 add            i64:L18  i64:L0  i64:K64=96
      921  s3259  op163 assign         i64:L4  i64:L18
      922  s3262  op163 assign         i64:L10  i64:L18
      923  s3265  op37  br             i32:K198=924
      924  s3267  op204 load           i32:L19  i64:L1  i64:K0=0
      925  s3271  op163 assign         i32:L3  i32:L19
      926  s3274  op44  store          i32:L19  i64:L10  i64:K0=0
      927  s3278  op132 add            i64:L18  i64:L10  i64:K1=1
      928  s3282  op163 assign         i64:L10  i64:L18
      929  s3285  op132 add            i64:L18  i64:L1  i64:K1=1
      930  s3289  op163 assign         i64:L1  i64:L18
      931  s3292  op163 assign         i32:L18  i32:L19
      932  s3295  op22  br_if          i32:L19  i32:K198=924  i32:K194=933
      933  s3299  op163 assign         i64:L1  i64:L4
      934  s3302  op132 add            i64:L18  i64:L4  i64:K1=1
      935  s3306  op163 assign         i64:L4  i64:L18
      936  s3309  op204 load           i32:L18  i64:L1  i64:K0=0
      937  s3313  op22  br_if          i32:L18  i32:K194=933  i32:K224=938
      938  s3317  op235 global.get     i64:L19  i32:K1=1
      939  s3320  op163 assign         i64:L4  i64:L19
      940  s3323  op132 add            i64:L19  i64:L19  i64:K52=64
      941  s3327  op163 assign         i64:L10  i64:L19
      942  s3330  op150                i64:L19  i64:L19  i64:K0=0
      943  s3334  op180                i64:L19  i64:L1  i64:K0=0
      944  s3338  op132 add            i64:L18  i64:L1  i64:K17=48
      945  s3342  op132 add            i64:L19  i64:L10  i64:K17=48
      946  s3346  op142                i32:L19  i64:L19  i64:K0=0
      947  s3350  op98                 i32:L19  i64:L18  i64:K0=0
      948  s3354  op132 add            i64:L18  i64:L1  i64:K24=40
      949  s3358  op132 add            i64:L19  i64:L10  i64:K24=40
      950  s3362  op150                i64:L19  i64:L19  i64:K0=0
      951  s3366  op180                i64:L19  i64:L18  i64:K0=0
      952  s3370  op132 add            i64:L18  i64:L1  i64:K14=32
      953  s3374  op132 add            i64:L19  i64:L10  i64:K14=32
      954  s3378  op150                i64:L19  i64:L19  i64:K0=0
      955  s3382  op180                i64:L19  i64:L18  i64:K0=0
      956  s3386  op132 add            i64:L18  i64:L1  i64:K21=24
      957  s3390  op132 add            i64:L19  i64:L10  i64:K21=24
      958  s3394  op150                i64:L19  i64:L19  i64:K0=0
      959  s3398  op180                i64:L19  i64:L18  i64:K0=0
      960  s3402  op132 add            i64:L18  i64:L1  i64:K12=16
      961  s3406  op132 add            i64:L19  i64:L10  i64:K12=16
      962  s3410  op150                i64:L19  i64:L19  i64:K0=0
      963  s3414  op180                i64:L19  i64:L18  i64:K0=0
      964  s3418  op132 add            i64:L18  i64:L1  i64:K7=8
      965  s3422  op132 add            i64:L19  i64:L10  i64:K7=8
      966  s3426  op150                i64:L19  i64:L19  i64:K0=0
      967  s3430  op180                i64:L19  i64:L18  i64:K0=0
      968  s3434  op132 add            i64:L18  i64:L0  i64:K18=352
      969  s3438  op4   call           i64:L18  i32:K43=9  i64:L18
      970  s3441  op163 assign         i64:L1  i64:L18
      971  s3444  op132 add            i64:L18  i64:L0  i64:K64=96
      972  s3448  op4   call           i64:L18  i32:K43=9  i64:L18
      973  s3451  op163 assign         i64:L10  i64:L18
      974  s3454  op163 assign         i32:L3  i32:K0=0
      975  s3457  op132 add            i64:L18  i64:L0  i64:K3=1120
      976  s3461  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K20=512
      977  s3464  op132 add            i64:L18  i64:L0  i64:K51=20
      978  s3468  op98                 i64:L10  i64:L18  i64:K0=0
      979  s3472  op132 add            i64:L18  i64:L0  i64:K12=16
      980  s3476  op98                 i64:L1  i64:L18  i64:K0=0
      981  s3480  op132 add            i64:L19  i64:L0  i64:K8=864
      982  s3484  op180                i64:L19  i64:L0  i64:K7=8
      983  s3488  op132 add            i64:L19  i64:L0  i64:K9=2144
      984  s3492  op180                i64:L19  i64:L0  i64:K0=0
      985  s3496  op132 add            i64:L18  i64:L0  i64:K3=1120
      986  s3500  op132 add            i64:L19  i64:L4  i64:K12=16
      987  s3504  op163 assign         i64:L20  i64:L0
      988  s3507  op4   call           i32:L18  i32:K51=20  i64:L18  i64:K20=512  i64:L19  i64:L0
      989  s3510  op204 load           i32:L18  i64:L0  i64:K3=1120
      990  s3514  op22  br_if          i32:L18  i32:K225=999  i32:K193=991
      991  s3518  op132 add            i64:L18  i64:L0  i64:K3=1120
      992  s3522  op163 assign         i32:L19  i32:L3
      993  s3525  op4   call           void:-  i32:K2=2  i32:K227=2004  i32:K199=2501020  i64:L18  i32:L3
      994  s3528  op235 global.get     i64:L18  i32:K1=1
      995  s3531  op132 add            i64:L18  i64:L18  i64:K42=224
      996  s3535  op142                i32:L18  i64:L18  i64:K0=0
      997  s3539  op163 assign         i32:L3  i32:L18
      998  s3542  op37  br             i32:K132=759
      999  s3544  op132 add            i64:L18  i64:L0  i64:K3=1120
     1000  s3548  op163 assign         i64:L1  i64:L18
     1001  s3551  op37  br             i32:K191=1002
     1002  s3553  op132 add            i32:L18  i32:L3  i32:K1=1
     1003  s3557  op163 assign         i32:L3  i32:L18
     1004  s3560  op204 load           i32:L18  i64:L1  i64:K1=1
     1005  s3564  op163 assign         i32:L2  i32:L18
     1006  s3567  op132 add            i64:L18  i64:L1  i64:K1=1
     1007  s3571  op163 assign         i64:L1  i64:L18
     1008  s3574  op163 assign         i32:L18  i32:L2
     1009  s3577  op22  br_if          i32:L2  i32:K191=1002  i32:K193=991
     1010  s3581  op132 add            i64:L18  i64:L0  i64:K79=2400
     1011  s3585  op175                i32:K0=0  i64:L18
     1012  s3588  op19  return         void:-
     1013  s3590  op163 assign         i32:L2  i32:K0=0
     1014  s3593  op132 add            i64:L18  i64:L0  i64:K9=2144
     1015  s3597  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
     1016  s3600  op132 add            i64:L18  i64:L0  i64:K9=2144
     1017  s3604  op4   call           i32:L18  i32:K44=10  i64:L18  i32:K29=200
     1018  s3607  op132 add            i64:L18  i64:L0  i64:K229=880
     1019  s3611  op98                 i32:K0=0  i64:L18  i64:K0=0
     1020  s3615  op180                i64:K0=0  i64:L0  i64:K187=872
     1021  s3619  op180                i64:K0=0  i64:L0  i64:K8=864
     1022  s3623  op163 assign         i32:L7  i32:K10=6
     1023  s3626  op4   call           i64:L18  i32:K48=13  i64:K0=0
     1024  s3629  op201                i32:L18  i64:L18
     1025  s3632  op163 assign         i32:L16  i32:L18
     1026  s3635  op163 assign         i32:L3  i32:L18
     1027  s3638  op37  br             i32:K186=1028
     1028  s3640  op163 assign         i32:L17  i32:L7
     1029  s3643  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1030  s3647  op163 assign         i32:L7  i32:L18
     1031  s3650  op163 assign         i32:L12  i32:L2
     1032  s3653  op132 add            i32:L18  i32:L2  i32:K1=1
     1033  s3657  op163 assign         i32:L2  i32:L18
     1034  s3660  op106                i32:L18  i32:L3  i32:K4=15
     1035  s3664  op163 assign         i32:L11  i32:L18
     1036  s3667  op192                i32:L18  i32:L3  i32:K5=4
     1037  s3671  op163 assign         i32:L3  i32:L18
     1038  s3674  op163 assign         i32:L18  i32:L11
     1039  s3677  op22  br_if          i32:L11  i32:K186=1028  i32:K61=1040
     1040  s3681  op65                 i32:L18  i32:K11=7  i32:L12
     1041  s3685  op163 assign         i32:L3  i32:L18
     1042  s3688  op16                 i32:L19  i32:L18  i32:K0=0
     1043  s3692  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1044  s3697  op163 assign         i32:L7  i32:L18
     1045  s3700  op132 add            i64:L18  i64:L0  i64:K8=864
     1046  s3704  op163 assign         i64:L1  i64:L18
     1047  s3707  op163 assign         i32:L18  i32:L12
     1048  s3710  op110                i32:L12  i32:K10=6  i32*:K185=1049  i32*:K233=1059
     1049  s3715  op132 add            i32:L18  i32:L7  i32:L2
     1050  s3719  op163 assign         i32:L2  i32:L18
     1051  s3722  op91                 i32:L18  i32:L18  i32:K1=1
     1052  s3726  op163 assign         i32:L11  i32:L18
     1053  s3729  op132 add            i32:L18  i32:L7  i32:L12
     1054  s3733  op202                i32:L18  i32:L18  i32:K2=2
     1055  s3737  op163 assign         i32:L3  i32:L18
     1056  s3740  op163 assign         i32:L18  i32:L7
     1057  s3743  op65                 i32:L19  i32:K0=0  i32:L12
     1058  s3747  op152                i32:L7  i32:L19  i32*:K182=1068  i32*:K235=1070
     1059  s3752  op132 add            i64:L18  i64:L0  i64:K8=864
     1060  s3756  op10                 i64:L19  i32:L3
     1061  s3759  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K17=48  i64:L19
     1062  s3762  op132 add            i64:L18  i64:L0  i64:K8=864
     1063  s3766  op10                 i64:L19  i32:L17
     1064  s3769  op132 add            i64:L18  i64:L18  i64:L19
     1065  s3773  op132 add            i64:L18  i64:L18  i64:K1=1
     1066  s3777  op163 assign         i64:L1  i64:L18
     1067  s3780  op37  br             i32:K185=1049
     1068  s3782  op163 assign         i32:L18  i32:L11
     1069  s3785  op22  br_if          i32:L11  i32:K236=1103  i32:K180=1098
     1070  s3789  op91                 i32:L18  i32:L2  i32:K46=2147483646
     1071  s3793  op163 assign         i32:L7  i32:L18
     1072  s3796  op163 assign         i32:L2  i32:K0=0
     1073  s3799  op37  br             i32:K179=1074
     1074  s3801  op235 global.get     i64:L19  i32:K1=1
     1075  s3804  op132 add            i64:L19  i64:L19  i64:K22=116
     1076  s3808  op163 assign         i64:L10  i64:L19
     1077  s3811  op192                i32:L20  i32:L16  i32:L3
     1078  s3815  op10                 i64:L20  i32:L20
     1079  s3818  op91                 i64:L20  i64:L20  i64:K4=15
     1080  s3822  op132 add            i64:L19  i64:L19  i64:L20
     1081  s3826  op204 load           i32:L19  i64:L19  i64:K0=0
     1082  s3830  op44  store          i32:L19  i64:L1  i64:K0=0
     1083  s3834  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1084  s3838  op192                i32:L20  i32:L16  i32:L21
     1085  s3842  op10                 i64:L20  i32:L20
     1086  s3845  op91                 i64:L20  i64:L20  i64:K4=15
     1087  s3849  op132 add            i64:L19  i64:L10  i64:L20
     1088  s3853  op204 load           i32:L19  i64:L19  i64:K0=0
     1089  s3857  op44  store          i32:L19  i64:L1  i64:K1=1
     1090  s3861  op132 add            i32:L18  i32:L3  i32:K49=4294967288
     1091  s3865  op163 assign         i32:L3  i32:L18
     1092  s3868  op132 add            i64:L18  i64:L1  i64:K2=2
     1093  s3872  op163 assign         i64:L1  i64:L18
     1094  s3875  op132 add            i32:L18  i32:L2  i32:K2=2
     1095  s3879  op163 assign         i32:L2  i32:L18
     1096  s3882  op163 assign         i32:L19  i32:L7
     1097  s3885  op55                 i32:L18  i32:L7  i32*:K179=1074  i32*:K182=1068
     1098  s3890  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1099  s3894  op235 global.get     i64:L18  i32:K1=1
     1100  s3897  op132 add            i64:L18  i64:L18  i64:K30=528
     1101  s3901  op163 assign         i64:L10  i64:L18
     1102  s3904  op37  br             i32:K176=1115
     1103  s3906  op235 global.get     i64:L19  i32:K1=1
     1104  s3909  op132 add            i64:L19  i64:L19  i64:K22=116
     1105  s3913  op163 assign         i32:L21  i32:L3
     1106  s3916  op192                i32:L20  i32:L16  i32:L3
     1107  s3920  op10                 i64:L20  i32:L20
     1108  s3923  op91                 i64:L20  i64:L20  i64:K4=15
     1109  s3927  op132 add            i64:L19  i64:L19  i64:L20
     1110  s3931  op204 load           i32:L19  i64:L19  i64:K0=0
     1111  s3935  op44  store          i32:L19  i64:L1  i64:K0=0
     1112  s3939  op132 add            i64:L18  i64:L1  i64:K1=1
     1113  s3943  op163 assign         i64:L1  i64:L18
     1114  s3946  op37  br             i32:K180=1098
     1115  s3948  op163 assign         i64:L1  i64:L10
     1116  s3951  op132 add            i64:L18  i64:L10  i64:K1=1
     1117  s3955  op163 assign         i64:L10  i64:L18
     1118  s3958  op204 load           i32:L18  i64:L1  i64:K0=0
     1119  s3962  op22  br_if          i32:L18  i32:K176=1115  i32:K3=1120
     1120  s3966  op195                i32:K240=111  i64:L1  i64:K5=4
     1121  s3970  op98                 i32:K241=1819043176  i64:L1  i64:K0=0
     1122  s3974  op235 global.get     i64:L18  i32:K1=1
     1123  s3977  op132 add            i64:L18  i64:L18  i64:K30=528
     1124  s3981  op163 assign         i64:L10  i64:L18
     1125  s3984  op37  br             i32:K174=1126
     1126  s3986  op163 assign         i64:L1  i64:L10
     1127  s3989  op132 add            i64:L18  i64:L10  i64:K1=1
     1128  s3993  op163 assign         i64:L10  i64:L18
     1129  s3996  op204 load           i32:L18  i64:L1  i64:K0=0
     1130  s4000  op22  br_if          i32:L18  i32:K174=1126  i32:K243=1131
     1131  s4004  op132 add            i64:L18  i64:L0  i64:K8=864
     1132  s4008  op163 assign         i64:L10  i64:L18
     1133  s4011  op37  br             i32:K172=1134
     1134  s4013  op204 load           i32:L19  i64:L10  i64:K0=0
     1135  s4017  op163 assign         i32:L3  i32:L19
     1136  s4020  op44  store          i32:L19  i64:L1  i64:K0=0
     1137  s4024  op132 add            i64:L18  i64:L1  i64:K1=1
     1138  s4028  op163 assign         i64:L1  i64:L18
     1139  s4031  op132 add            i64:L18  i64:L10  i64:K1=1
     1140  s4035  op163 assign         i64:L10  i64:L18
     1141  s4038  op163 assign         i32:L18  i32:L19
     1142  s4041  op22  br_if          i32:L19  i32:K172=1134  i32:K245=1143
     1143  s4045  op235 global.get     i64:L18  i32:K1=1
     1144  s4048  op132 add            i64:L18  i64:L18  i64:K30=528
     1145  s4052  op163 assign         i64:L1  i64:L18
     1146  s4055  op4   call           i64:L19  i32:K31=14  i64:L18
     1147  s4058  op201                i32:L19  i64:L19
     1148  s4061  op163 assign         i32:L11  i32:L19
     1149  s4064  op132 add            i32:L19  i32:L19  i32:K12=16
     1150  s4068  op163 assign         i32:L3  i32:L19
     1151  s4071  op83                 i64:L19  i32:L19
     1152  s4074  op4   call           i64:L19  i32:K12=16  i64:L19
     1153  s4077  op163 assign         i64:L10  i64:L19
     1154  s4080  op132 add            i64:L20  i64:L0  i64:K9=2144
     1155  s4084  op163 assign         i32:L21  i32:L11
     1156  s4087  op4   call           void:-  i32:K39=29  i64:L18  i64:L19  i64:L20  i32:L11
     1157  s4090  op163 assign         i32:L2  i32:K0=0
     1158  s4093  op132 add            i64:L18  i64:L0  i64:K3=1120
     1159  s4097  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K55=1024
     1160  s4100  op163 assign         i32:L19  i32:L3
     1161  s4103  op132 add            i64:L20  i64:L0  i64:K3=1120
     1162  s4107  op4   call           i32:L18  i32:K27=30  i64:L10  i32:L3  i64:L20  i32:K55=1024
     1163  s4110  op78                 i32:L18  i32:K1=1  i32*:K168=1164  i32*:K249=1187
     1164  s4115  op4   call           void:-  i32:K37=17  i64:L10
     1165  s4118  op132 add            i64:L18  i64:L0  i64:K8=864
     1166  s4122  op132 add            i64:L18  i64:L18  i64:K12=16
     1167  s4126  op98                 i32:K0=0  i64:L18  i64:K0=0
     1168  s4130  op180                i64:K0=0  i64:L0  i64:K187=872
     1169  s4134  op180                i64:K0=0  i64:L0  i64:K8=864
     1170  s4138  op132 add            i64:L18  i64:L0  i64:K19=608
     1171  s4142  op132 add            i64:L18  i64:L18  i64:K12=16
     1172  s4146  op98                 i32:K0=0  i64:L18  i64:K0=0
     1173  s4150  op180                i64:K0=0  i64:L0  i64:K251=616
     1174  s4154  op180                i64:K0=0  i64:L0  i64:K19=608
     1175  s4158  op132 add            i64:L18  i64:L0  i64:K18=352
     1176  s4162  op132 add            i64:L18  i64:L18  i64:K12=16
     1177  s4166  op98                 i32:K0=0  i64:L18  i64:K0=0
     1178  s4170  op180                i64:K0=0  i64:L0  i64:K113=360
     1179  s4174  op180                i64:K0=0  i64:L0  i64:K18=352
     1180  s4178  op163 assign         i32:L7  i32:K10=6
     1181  s4181  op235 global.get     i64:L18  i32:K1=1
     1182  s4184  op132 add            i64:L18  i64:L18  i64:K61=1040
     1183  s4188  op142                i32:L18  i64:L18  i64:K0=0
     1184  s4192  op163 assign         i32:L16  i32:L18
     1185  s4195  op163 assign         i32:L3  i32:L18
     1186  s4198  op37  br             i32:K165=1206
     1187  s4200  op163 assign         i32:L3  i32:K0=0
     1188  s4203  op204 load           i32:L18  i64:L0  i64:K3=1120
     1189  s4207  op22  br_if          i32:L18  i32:K253=1195  i32:K164=1190
     1190  s4211  op163 assign         i32:L18  i32:L11
     1191  s4214  op132 add            i64:L19  i64:L0  i64:K3=1120
     1192  s4218  op163 assign         i32:L20  i32:L3
     1193  s4221  op4   call           void:-  i32:K2=2  i32:K255=2998  i32:L11  i64:L19  i32:L3
     1194  s4224  op37  br             i32:K168=1164
     1195  s4226  op132 add            i64:L18  i64:L0  i64:K3=1120
     1196  s4230  op163 assign         i64:L1  i64:L18
     1197  s4233  op37  br             i32:K160=1198
     1198  s4235  op132 add            i32:L18  i32:L3  i32:K1=1
     1199  s4239  op163 assign         i32:L3  i32:L18
     1200  s4242  op204 load           i32:L18  i64:L1  i64:K1=1
     1201  s4246  op163 assign         i32:L7  i32:L18
     1202  s4249  op132 add            i64:L18  i64:L1  i64:K1=1
     1203  s4253  op163 assign         i64:L1  i64:L18
     1204  s4256  op163 assign         i32:L18  i32:L7
     1205  s4259  op22  br_if          i32:L7  i32:K160=1198  i32:K164=1190
     1206  s4263  op163 assign         i32:L17  i32:L7
     1207  s4266  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1208  s4270  op163 assign         i32:L7  i32:L18
     1209  s4273  op163 assign         i32:L12  i32:L2
     1210  s4276  op132 add            i32:L18  i32:L2  i32:K1=1
     1211  s4280  op163 assign         i32:L2  i32:L18
     1212  s4283  op106                i32:L18  i32:L3  i32:K4=15
     1213  s4287  op163 assign         i32:L11  i32:L18
     1214  s4290  op192                i32:L18  i32:L3  i32:K5=4
     1215  s4294  op163 assign         i32:L3  i32:L18
     1216  s4297  op163 assign         i32:L18  i32:L11
     1217  s4300  op22  br_if          i32:L11  i32:K165=1206  i32:K257=1218
     1218  s4304  op65                 i32:L18  i32:K11=7  i32:L12
     1219  s4308  op163 assign         i32:L3  i32:L18
     1220  s4311  op16                 i32:L19  i32:L18  i32:K0=0
     1221  s4315  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1222  s4320  op163 assign         i32:L7  i32:L18
     1223  s4323  op132 add            i64:L18  i64:L0  i64:K8=864
     1224  s4327  op163 assign         i64:L1  i64:L18
     1225  s4330  op163 assign         i32:L18  i32:L12
     1226  s4333  op110                i32:L12  i32:K10=6  i32*:K158=1227  i32*:K259=1237
     1227  s4338  op132 add            i32:L18  i32:L7  i32:L2
     1228  s4342  op163 assign         i32:L2  i32:L18
     1229  s4345  op91                 i32:L18  i32:L18  i32:K1=1
     1230  s4349  op163 assign         i32:L11  i32:L18
     1231  s4352  op132 add            i32:L18  i32:L7  i32:L12
     1232  s4356  op202                i32:L18  i32:L18  i32:K2=2
     1233  s4360  op163 assign         i32:L3  i32:L18
     1234  s4363  op163 assign         i32:L18  i32:L7
     1235  s4366  op65                 i32:L19  i32:K0=0  i32:L12
     1236  s4370  op152                i32:L7  i32:L19  i32*:K156=1246  i32*:K261=1248
     1237  s4375  op132 add            i64:L18  i64:L0  i64:K8=864
     1238  s4379  op10                 i64:L19  i32:L3
     1239  s4382  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K17=48  i64:L19
     1240  s4385  op132 add            i64:L18  i64:L0  i64:K8=864
     1241  s4389  op10                 i64:L19  i32:L17
     1242  s4392  op132 add            i64:L18  i64:L18  i64:L19
     1243  s4396  op132 add            i64:L18  i64:L18  i64:K1=1
     1244  s4400  op163 assign         i64:L1  i64:L18
     1245  s4403  op37  br             i32:K158=1227
     1246  s4405  op163 assign         i32:L18  i32:L11
     1247  s4408  op22  br_if          i32:L11  i32:K262=1285  i32:K154=1276
     1248  s4412  op91                 i32:L18  i32:L2  i32:K46=2147483646
     1249  s4416  op163 assign         i32:L7  i32:L18
     1250  s4419  op163 assign         i32:L2  i32:K0=0
     1251  s4422  op37  br             i32:K153=1252
     1252  s4424  op235 global.get     i64:L19  i32:K1=1
     1253  s4427  op132 add            i64:L19  i64:L19  i64:K22=116
     1254  s4431  op163 assign         i64:L10  i64:L19
     1255  s4434  op192                i32:L20  i32:L16  i32:L3
     1256  s4438  op10                 i64:L20  i32:L20
     1257  s4441  op91                 i64:L20  i64:L20  i64:K4=15
     1258  s4445  op132 add            i64:L19  i64:L19  i64:L20
     1259  s4449  op204 load           i32:L19  i64:L19  i64:K0=0
     1260  s4453  op44  store          i32:L19  i64:L1  i64:K0=0
     1261  s4457  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1262  s4461  op192                i32:L20  i32:L16  i32:L21
     1263  s4465  op10                 i64:L20  i32:L20
     1264  s4468  op91                 i64:L20  i64:L20  i64:K4=15
     1265  s4472  op132 add            i64:L19  i64:L10  i64:L20
     1266  s4476  op204 load           i32:L19  i64:L19  i64:K0=0
     1267  s4480  op44  store          i32:L19  i64:L1  i64:K1=1
     1268  s4484  op132 add            i32:L18  i32:L3  i32:K49=4294967288
     1269  s4488  op163 assign         i32:L3  i32:L18
     1270  s4491  op132 add            i64:L18  i64:L1  i64:K2=2
     1271  s4495  op163 assign         i64:L1  i64:L18
     1272  s4498  op132 add            i32:L18  i32:L2  i32:K2=2
     1273  s4502  op163 assign         i32:L2  i32:L18
     1274  s4505  op163 assign         i32:L19  i32:L7
     1275  s4508  op55                 i32:L18  i32:L7  i32*:K153=1252  i32*:K156=1246
     1276  s4513  op163 assign         i32:L2  i32:K0=0
     1277  s4516  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1278  s4520  op163 assign         i32:L7  i32:K10=6
     1279  s4523  op235 global.get     i64:L18  i32:K1=1
     1280  s4526  op132 add            i64:L18  i64:L18  i64:K205=1044
     1281  s4530  op142                i32:L18  i64:L18  i64:K0=0
     1282  s4534  op163 assign         i32:L16  i32:L18
     1283  s4537  op163 assign         i32:L3  i32:L18
     1284  s4540  op37  br             i32:K152=1297
     1285  s4542  op235 global.get     i64:L19  i32:K1=1
     1286  s4545  op132 add            i64:L19  i64:L19  i64:K22=116
     1287  s4549  op163 assign         i32:L21  i32:L3
     1288  s4552  op192                i32:L20  i32:L16  i32:L3
     1289  s4556  op10                 i64:L20  i32:L20
     1290  s4559  op91                 i64:L20  i64:L20  i64:K4=15
     1291  s4563  op132 add            i64:L19  i64:L19  i64:L20
     1292  s4567  op204 load           i32:L19  i64:L19  i64:K0=0
     1293  s4571  op44  store          i32:L19  i64:L1  i64:K0=0
     1294  s4575  op132 add            i64:L18  i64:L1  i64:K1=1
     1295  s4579  op163 assign         i64:L1  i64:L18
     1296  s4582  op37  br             i32:K154=1276
     1297  s4584  op163 assign         i32:L17  i32:L7
     1298  s4587  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1299  s4591  op163 assign         i32:L7  i32:L18
     1300  s4594  op163 assign         i32:L12  i32:L2
     1301  s4597  op132 add            i32:L18  i32:L2  i32:K1=1
     1302  s4601  op163 assign         i32:L2  i32:L18
     1303  s4604  op106                i32:L18  i32:L3  i32:K4=15
     1304  s4608  op163 assign         i32:L11  i32:L18
     1305  s4611  op192                i32:L18  i32:L3  i32:K5=4
     1306  s4615  op163 assign         i32:L3  i32:L18
     1307  s4618  op163 assign         i32:L18  i32:L11
     1308  s4621  op22  br_if          i32:L11  i32:K152=1297  i32:K266=1309
     1309  s4625  op65                 i32:L18  i32:K11=7  i32:L12
     1310  s4629  op163 assign         i32:L3  i32:L18
     1311  s4632  op16                 i32:L19  i32:L18  i32:K0=0
     1312  s4636  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1313  s4641  op163 assign         i32:L7  i32:L18
     1314  s4644  op132 add            i64:L18  i64:L0  i64:K19=608
     1315  s4648  op163 assign         i64:L1  i64:L18
     1316  s4651  op163 assign         i32:L18  i32:L12
     1317  s4654  op110                i32:L12  i32:K10=6  i32*:K150=1318  i32*:K268=1328
     1318  s4659  op132 add            i32:L18  i32:L7  i32:L2
     1319  s4663  op163 assign         i32:L2  i32:L18
     1320  s4666  op91                 i32:L18  i32:L18  i32:K1=1
     1321  s4670  op163 assign         i32:L11  i32:L18
     1322  s4673  op132 add            i32:L18  i32:L7  i32:L12
     1323  s4677  op202                i32:L18  i32:L18  i32:K2=2
     1324  s4681  op163 assign         i32:L3  i32:L18
     1325  s4684  op163 assign         i32:L18  i32:L7
     1326  s4687  op65                 i32:L19  i32:K0=0  i32:L12
     1327  s4691  op152                i32:L7  i32:L19  i32*:K149=1337  i32*:K270=1339
     1328  s4696  op132 add            i64:L18  i64:L0  i64:K19=608
     1329  s4700  op10                 i64:L19  i32:L3
     1330  s4703  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K17=48  i64:L19
     1331  s4706  op132 add            i64:L18  i64:L0  i64:K19=608
     1332  s4710  op10                 i64:L19  i32:L17
     1333  s4713  op132 add            i64:L18  i64:L18  i64:L19
     1334  s4717  op132 add            i64:L18  i64:L18  i64:K1=1
     1335  s4721  op163 assign         i64:L1  i64:L18
     1336  s4724  op37  br             i32:K150=1318
     1337  s4726  op163 assign         i32:L18  i32:L11
     1338  s4729  op22  br_if          i32:L11  i32:K271=1376  i32:K148=1367
     1339  s4733  op91                 i32:L18  i32:L2  i32:K46=2147483646
     1340  s4737  op163 assign         i32:L7  i32:L18
     1341  s4740  op163 assign         i32:L2  i32:K0=0
     1342  s4743  op37  br             i32:K146=1343
     1343  s4745  op235 global.get     i64:L19  i32:K1=1
     1344  s4748  op132 add            i64:L19  i64:L19  i64:K22=116
     1345  s4752  op163 assign         i64:L10  i64:L19
     1346  s4755  op192                i32:L20  i32:L16  i32:L3
     1347  s4759  op10                 i64:L20  i32:L20
     1348  s4762  op91                 i64:L20  i64:L20  i64:K4=15
     1349  s4766  op132 add            i64:L19  i64:L19  i64:L20
     1350  s4770  op204 load           i32:L19  i64:L19  i64:K0=0
     1351  s4774  op44  store          i32:L19  i64:L1  i64:K0=0
     1352  s4778  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1353  s4782  op192                i32:L20  i32:L16  i32:L21
     1354  s4786  op10                 i64:L20  i32:L20
     1355  s4789  op91                 i64:L20  i64:L20  i64:K4=15
     1356  s4793  op132 add            i64:L19  i64:L10  i64:L20
     1357  s4797  op204 load           i32:L19  i64:L19  i64:K0=0
     1358  s4801  op44  store          i32:L19  i64:L1  i64:K1=1
     1359  s4805  op132 add            i32:L18  i32:L3  i32:K49=4294967288
     1360  s4809  op163 assign         i32:L3  i32:L18
     1361  s4812  op132 add            i64:L18  i64:L1  i64:K2=2
     1362  s4816  op163 assign         i64:L1  i64:L18
     1363  s4819  op132 add            i32:L18  i32:L2  i32:K2=2
     1364  s4823  op163 assign         i32:L2  i32:L18
     1365  s4826  op163 assign         i32:L19  i32:L7
     1366  s4829  op55                 i32:L18  i32:L7  i32*:K146=1343  i32*:K149=1337
     1367  s4834  op163 assign         i32:L2  i32:K0=0
     1368  s4837  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1369  s4841  op163 assign         i32:L7  i32:K10=6
     1370  s4844  op235 global.get     i64:L18  i32:K1=1
     1371  s4847  op132 add            i64:L18  i64:L18  i64:K136=232
     1372  s4851  op142                i32:L18  i64:L18  i64:K0=0
     1373  s4855  op163 assign         i32:L16  i32:L18
     1374  s4858  op163 assign         i32:L3  i32:L18
     1375  s4861  op37  br             i32:K210=1388
     1376  s4863  op235 global.get     i64:L19  i32:K1=1
     1377  s4866  op132 add            i64:L19  i64:L19  i64:K22=116
     1378  s4870  op163 assign         i32:L21  i32:L3
     1379  s4873  op192                i32:L20  i32:L16  i32:L3
     1380  s4877  op10                 i64:L20  i32:L20
     1381  s4880  op91                 i64:L20  i64:L20  i64:K4=15
     1382  s4884  op132 add            i64:L19  i64:L19  i64:L20
     1383  s4888  op204 load           i32:L19  i64:L19  i64:K0=0
     1384  s4892  op44  store          i32:L19  i64:L1  i64:K0=0
     1385  s4896  op132 add            i64:L18  i64:L1  i64:K1=1
     1386  s4900  op163 assign         i64:L1  i64:L18
     1387  s4903  op37  br             i32:K148=1367
     1388  s4905  op163 assign         i32:L17  i32:L7
     1389  s4908  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1390  s4912  op163 assign         i32:L7  i32:L18
     1391  s4915  op163 assign         i32:L12  i32:L2
     1392  s4918  op132 add            i32:L18  i32:L2  i32:K1=1
     1393  s4922  op163 assign         i32:L2  i32:L18
     1394  s4925  op106                i32:L18  i32:L3  i32:K4=15
     1395  s4929  op163 assign         i32:L11  i32:L18
     1396  s4932  op192                i32:L18  i32:L3  i32:K5=4
     1397  s4936  op163 assign         i32:L3  i32:L18
     1398  s4939  op163 assign         i32:L18  i32:L11
     1399  s4942  op22  br_if          i32:L11  i32:K210=1388  i32:K275=1400
     1400  s4946  op65                 i32:L18  i32:K11=7  i32:L12
     1401  s4950  op163 assign         i32:L3  i32:L18
     1402  s4953  op16                 i32:L19  i32:L18  i32:K0=0
     1403  s4957  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1404  s4962  op163 assign         i32:L7  i32:L18
     1405  s4965  op132 add            i64:L18  i64:L0  i64:K18=352
     1406  s4969  op163 assign         i64:L1  i64:L18
     1407  s4972  op163 assign         i32:L18  i32:L12
     1408  s4975  op110                i32:L12  i32:K10=6  i32*:K141=1409  i32*:K277=1419
     1409  s4980  op132 add            i32:L18  i32:L7  i32:L2
     1410  s4984  op163 assign         i32:L2  i32:L18
     1411  s4987  op91                 i32:L18  i32:L18  i32:K1=1
     1412  s4991  op163 assign         i32:L11  i32:L18
     1413  s4994  op132 add            i32:L18  i32:L7  i32:L12
     1414  s4998  op202                i32:L18  i32:L18  i32:K2=2
     1415  s5002  op163 assign         i32:L3  i32:L18
     1416  s5005  op163 assign         i32:L18  i32:L7
     1417  s5008  op65                 i32:L19  i32:K0=0  i32:L12
     1418  s5012  op152                i32:L7  i32:L19  i32*:K140=1428  i32*:K279=1430
     1419  s5017  op132 add            i64:L18  i64:L0  i64:K18=352
     1420  s5021  op10                 i64:L19  i32:L3
     1421  s5024  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K17=48  i64:L19
     1422  s5027  op132 add            i64:L18  i64:L0  i64:K18=352
     1423  s5031  op10                 i64:L19  i32:L17
     1424  s5034  op132 add            i64:L18  i64:L18  i64:L19
     1425  s5038  op132 add            i64:L18  i64:L18  i64:K1=1
     1426  s5042  op163 assign         i64:L1  i64:L18
     1427  s5045  op37  br             i32:K141=1409
     1428  s5047  op163 assign         i32:L18  i32:L11
     1429  s5050  op22  br_if          i32:L11  i32:K280=1467  i32:K138=1458
     1430  s5054  op91                 i32:L18  i32:L2  i32:K46=2147483646
     1431  s5058  op163 assign         i32:L7  i32:L18
     1432  s5061  op163 assign         i32:L2  i32:K0=0
     1433  s5064  op37  br             i32:K137=1434
     1434  s5066  op235 global.get     i64:L19  i32:K1=1
     1435  s5069  op132 add            i64:L19  i64:L19  i64:K22=116
     1436  s5073  op163 assign         i64:L10  i64:L19
     1437  s5076  op192                i32:L20  i32:L16  i32:L3
     1438  s5080  op10                 i64:L20  i32:L20
     1439  s5083  op91                 i64:L20  i64:L20  i64:K4=15
     1440  s5087  op132 add            i64:L19  i64:L19  i64:L20
     1441  s5091  op204 load           i32:L19  i64:L19  i64:K0=0
     1442  s5095  op44  store          i32:L19  i64:L1  i64:K0=0
     1443  s5099  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1444  s5103  op192                i32:L20  i32:L16  i32:L21
     1445  s5107  op10                 i64:L20  i32:L20
     1446  s5110  op91                 i64:L20  i64:L20  i64:K4=15
     1447  s5114  op132 add            i64:L19  i64:L10  i64:L20
     1448  s5118  op204 load           i32:L19  i64:L19  i64:K0=0
     1449  s5122  op44  store          i32:L19  i64:L1  i64:K1=1
     1450  s5126  op132 add            i32:L18  i32:L3  i32:K49=4294967288
     1451  s5130  op163 assign         i32:L3  i32:L18
     1452  s5133  op132 add            i64:L18  i64:L1  i64:K2=2
     1453  s5137  op163 assign         i64:L1  i64:L18
     1454  s5140  op132 add            i32:L18  i32:L2  i32:K2=2
     1455  s5144  op163 assign         i32:L2  i32:L18
     1456  s5147  op163 assign         i32:L19  i32:L7
     1457  s5150  op55                 i32:L18  i32:L7  i32*:K137=1434  i32*:K140=1428
     1458  s5155  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1459  s5159  op132 add            i64:L18  i64:L0  i64:K9=2144
     1460  s5163  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K15=256
     1461  s5166  op132 add            i64:L18  i64:L0  i64:K8=864
     1462  s5170  op163 assign         i64:L1  i64:L18
     1463  s5173  op132 add            i64:L18  i64:L0  i64:K9=2144
     1464  s5177  op163 assign         i64:L4  i64:L18
     1465  s5180  op163 assign         i64:L10  i64:L18
     1466  s5183  op37  br             i32:K135=1479
     1467  s5185  op235 global.get     i64:L19  i32:K1=1
     1468  s5188  op132 add            i64:L19  i64:L19  i64:K22=116
     1469  s5192  op163 assign         i32:L21  i32:L3
     1470  s5195  op192                i32:L20  i32:L16  i32:L3
     1471  s5199  op10                 i64:L20  i32:L20
     1472  s5202  op91                 i64:L20  i64:L20  i64:K4=15
     1473  s5206  op132 add            i64:L19  i64:L19  i64:L20
     1474  s5210  op204 load           i32:L19  i64:L19  i64:K0=0
     1475  s5214  op44  store          i32:L19  i64:L1  i64:K0=0
     1476  s5218  op132 add            i64:L18  i64:L1  i64:K1=1
     1477  s5222  op163 assign         i64:L1  i64:L18
     1478  s5225  op37  br             i32:K138=1458
     1479  s5227  op204 load           i32:L19  i64:L1  i64:K0=0
     1480  s5231  op163 assign         i32:L3  i32:L19
     1481  s5234  op44  store          i32:L19  i64:L10  i64:K0=0
     1482  s5238  op132 add            i64:L18  i64:L10  i64:K1=1
     1483  s5242  op163 assign         i64:L10  i64:L18
     1484  s5245  op132 add            i64:L18  i64:L1  i64:K1=1
     1485  s5249  op163 assign         i64:L1  i64:L18
     1486  s5252  op163 assign         i32:L18  i32:L19
     1487  s5255  op22  br_if          i32:L19  i32:K135=1479  i32:K134=1488
     1488  s5259  op163 assign         i64:L1  i64:L4
     1489  s5262  op132 add            i64:L18  i64:L4  i64:K1=1
     1490  s5266  op163 assign         i64:L4  i64:L18
     1491  s5269  op204 load           i32:L18  i64:L1  i64:K0=0
     1492  s5273  op22  br_if          i32:L18  i32:K134=1488  i32:K357=1493
     1493  s5277  op235 global.get     i64:L19  i32:K1=1
     1494  s5280  op132 add            i64:L19  i64:L19  i64:K54=58
     1495  s5284  op163 assign         i64:L10  i64:L19
     1496  s5287  op142                i32:L19  i64:L19  i64:K0=0
     1497  s5291  op98                 i32:L19  i64:L1  i64:K0=0
     1498  s5295  op132 add            i64:L18  i64:L1  i64:K5=4
     1499  s5299  op132 add            i64:L19  i64:L10  i64:K5=4
     1500  s5303  op172                i32:L19  i64:L19  i64:K0=0
     1501  s5307  op195                i32:L19  i64:L18  i64:K0=0
     1502  s5311  op132 add            i64:L18  i64:L0  i64:K9=2144
     1503  s5315  op163 assign         i64:L10  i64:L18
     1504  s5318  op37  br             i32:K133=1505
     1505  s5320  op163 assign         i64:L1  i64:L10
     1506  s5323  op132 add            i64:L18  i64:L10  i64:K1=1
     1507  s5327  op163 assign         i64:L10  i64:L18
     1508  s5330  op204 load           i32:L18  i64:L1  i64:K0=0
     1509  s5334  op22  br_if          i32:L18  i32:K133=1505  i32:K288=1510
     1510  s5338  op132 add            i64:L18  i64:L0  i64:K19=608
     1511  s5342  op163 assign         i64:L10  i64:L18
     1512  s5345  op37  br             i32:K130=1513
     1513  s5347  op204 load           i32:L19  i64:L10  i64:K0=0
     1514  s5351  op163 assign         i32:L3  i32:L19
     1515  s5354  op44  store          i32:L19  i64:L1  i64:K0=0
     1516  s5358  op132 add            i64:L18  i64:L1  i64:K1=1
     1517  s5362  op163 assign         i64:L1  i64:L18
     1518  s5365  op132 add            i64:L18  i64:L10  i64:K1=1
     1519  s5369  op163 assign         i64:L10  i64:L18
     1520  s5372  op163 assign         i32:L18  i32:L19
     1521  s5375  op22  br_if          i32:L19  i32:K130=1513  i32:K290=1522
     1522  s5379  op132 add            i64:L18  i64:L0  i64:K9=2144
     1523  s5383  op163 assign         i64:L10  i64:L18
     1524  s5386  op37  br             i32:K129=1525
     1525  s5388  op163 assign         i64:L1  i64:L10
     1526  s5391  op132 add            i64:L18  i64:L10  i64:K1=1
     1527  s5395  op163 assign         i64:L10  i64:L18
     1528  s5398  op204 load           i32:L18  i64:L1  i64:K0=0
     1529  s5402  op22  br_if          i32:L18  i32:K129=1525  i32:K292=1530
     1530  s5406  op235 global.get     i64:L19  i32:K1=1
     1531  s5409  op132 add            i64:L19  i64:L19  i64:K54=58
     1532  s5413  op163 assign         i64:L10  i64:L19
     1533  s5416  op142                i32:L19  i64:L19  i64:K0=0
     1534  s5420  op98                 i32:L19  i64:L1  i64:K0=0
     1535  s5424  op132 add            i64:L18  i64:L1  i64:K5=4
     1536  s5428  op132 add            i64:L19  i64:L10  i64:K5=4
     1537  s5432  op172                i32:L19  i64:L19  i64:K0=0
     1538  s5436  op195                i32:L19  i64:L18  i64:K0=0
     1539  s5440  op132 add            i64:L18  i64:L0  i64:K9=2144
     1540  s5444  op163 assign         i64:L10  i64:L18
     1541  s5447  op37  br             i32:K128=1542
     1542  s5449  op163 assign         i64:L1  i64:L10
     1543  s5452  op132 add            i64:L18  i64:L10  i64:K1=1
     1544  s5456  op163 assign         i64:L10  i64:L18
     1545  s5459  op204 load           i32:L18  i64:L1  i64:K0=0
     1546  s5463  op22  br_if          i32:L18  i32:K128=1542  i32:K294=1547
     1547  s5467  op132 add            i64:L18  i64:L0  i64:K18=352
     1548  s5471  op163 assign         i64:L10  i64:L18
     1549  s5474  op37  br             i32:K127=1550
     1550  s5476  op204 load           i32:L19  i64:L10  i64:K0=0
     1551  s5480  op163 assign         i32:L3  i32:L19
     1552  s5483  op44  store          i32:L19  i64:L1  i64:K0=0
     1553  s5487  op132 add            i64:L18  i64:L1  i64:K1=1
     1554  s5491  op163 assign         i64:L1  i64:L18
     1555  s5494  op132 add            i64:L18  i64:L10  i64:K1=1
     1556  s5498  op163 assign         i64:L10  i64:L18
     1557  s5501  op163 assign         i32:L18  i32:L19
     1558  s5504  op22  br_if          i32:L19  i32:K127=1550  i32:K296=1559
     1559  s5508  op4   call           i64:L18  i32:K48=13  i64:K0=0
     1560  s5511  op201                i32:L18  i64:L18
     1561  s5514  op4   call           void:-  i32:K297=19  i32:L18
     1562  s5517  op235 global.get     i64:L18  i32:K1=1
     1563  s5520  op163 assign         i64:L1  i64:L18
     1564  s5523  op132 add            i64:L18  i64:L0  i64:K9=2144
     1565  s5527  op132 add            i64:L19  i64:L0  i64:K9=2144
     1566  s5531  op4   call           i64:L19  i32:K31=14  i64:L19
     1567  s5534  op201                i32:L19  i64:L19
     1568  s5537  op163 assign         i32:L7  i32:L19
     1569  s5540  op132 add            i32:L19  i32:L19  i32:K12=16
     1570  s5544  op163 assign         i32:L2  i32:L19
     1571  s5547  op83                 i64:L19  i32:L19
     1572  s5550  op4   call           i64:L19  i32:K12=16  i64:L19
     1573  s5553  op163 assign         i64:L10  i64:L19
     1574  s5556  op132 add            i64:L20  i64:L1  i64:K15=256
     1575  s5560  op163 assign         i32:L21  i32:L7
     1576  s5563  op4   call           void:-  i32:K39=29  i64:L18  i64:L19  i64:L20  i32:L7
     1577  s5566  op163 assign         i32:L3  i32:K0=0
     1578  s5569  op132 add            i64:L18  i64:L0  i64:K3=1120
     1579  s5573  op4   call           i64:L18  i32:K6=23  i64:L18  i32:K0=0  i64:K20=512
     1580  s5576  op163 assign         i32:L19  i32:L2
     1581  s5579  op132 add            i64:L20  i64:L0  i64:K3=1120
     1582  s5583  op4   call           i32:L18  i32:K27=30  i64:L10  i32:L2  i64:L20  i32:K20=512
     1583  s5586  op204 load           i32:L18  i64:L0  i64:K3=1120
     1584  s5590  op22  br_if          i32:L18  i32:K298=1591  i32:K125=1585
     1585  s5594  op132 add            i64:L19  i64:L0  i64:K3=1120
     1586  s5598  op163 assign         i32:L20  i32:L3
     1587  s5601  op4   call           void:-  i32:K2=2  i32:K300=2999  i32:L7  i64:L19  i32:L3
     1588  s5604  op163 assign         i64:L18  i64:L10
     1589  s5607  op4   call           void:-  i32:K37=17  i64:L10
     1590  s5610  op37  br             i32:K201=1010
     1591  s5612  op132 add            i64:L18  i64:L0  i64:K3=1120
     1592  s5616  op163 assign         i64:L1  i64:L18
     1593  s5619  op37  br             i32:K124=1594
     1594  s5621  op132 add            i32:L18  i32:L3  i32:K1=1
     1595  s5625  op163 assign         i32:L3  i32:L18
     1596  s5628  op204 load           i32:L18  i64:L1  i64:K1=1
     1597  s5632  op163 assign         i32:L2  i32:L18
     1598  s5635  op132 add            i64:L18  i64:L1  i64:K1=1
     1599  s5639  op163 assign         i64:L1  i64:L18
     1600  s5642  op163 assign         i32:L18  i32:L2
     1601  s5645  op22  br_if          i32:L2  i32:K124=1594  i32:K125=1585
```
