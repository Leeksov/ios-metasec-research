# navi_pbc_1014 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_1014` |
| local index | 3 |
| wasm function index | 28  (after 25 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,251 bytes |
| record XOR key | 0xA4 (shared by all sections) |

## Frame and locals

- locals: 42 in 4 groups — 18×i32, 0×i64, 24×i32, 0×i64
- frame: **5588 slots** (44704 bytes), from replaying `sub_31AC164`
- instructions: **1585**
- index-stream entries: 1592  (of which **7 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 36

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 505 | 31.9% | 24 | assign |
| `op132` | 379 | 23.9% | 32 | add |
| `op204` | 93 | 5.9% | 32 | load |
| `op22` | 82 | 5.2% | 32 | br_if |
| `op37` | 75 | 4.7% | 16 | br |
| `op4` | 75 | 4.7% | 24 | call |
| `op235` | 45 | 2.8% | 24 | global.get |
| `op55` | 39 | 2.5% | 40 |  |
| `op44` | 36 | 2.3% | 32 | store |
| `op180` | 34 | 2.1% | 32 |  |
| `op142` | 30 | 1.9% | 32 |  |
| `op91` | 27 | 1.7% | 32 |  |
| `op10` | 26 | 1.6% | 24 |  |
| `op192` | 20 | 1.3% | 32 |  |
| `op98` | 19 | 1.2% | 32 |  |
| `op150` | 18 | 1.1% | 32 |  |
| `op65` | 11 | 0.7% | 32 |  |
| `op195` | 9 | 0.6% | 32 |  |
| `op21` | 8 | 0.5% | 32 |  |
| `op202` | 7 | 0.4% | 32 |  |
| `op152` | 6 | 0.4% | 40 |  |
| `op106` | 5 | 0.3% | 32 |  |
| `op110` | 5 | 0.3% | 40 |  |
| `op70` | 5 | 0.3% | 40 |  |
| `op16` | 5 | 0.3% | 32 |  |
| `op201` | 4 | 0.3% | 24 |  |
| `op78` | 3 | 0.2% | 40 |  |
| `op158` | 2 | 0.1% | 40 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op187` | 2 | 0.1% | 24 |  |
| `op172` | 2 | 0.1% | 32 |  |
| `op83` | 2 | 0.1% | 24 |  |
| `op159` | 1 | 0.1% | 32 |  |
| `op19` | 1 | 0.1% | 16 | return |
| `op252` | 1 | 0.1% | 32 |  |
| `op20` | 1 | 0.1% | 40 |  |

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
| 97 | s342 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 99 | s349 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 25 |
| 101 | s356 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 103 | s363 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 25 |
| 105 | s370 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 119 | s423 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 20 |
| 146 | s522 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 254, 256, 18, 7 |
| 166 | s590 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 169 | s600 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 25 |
| 171 | s606 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 176 | s623 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 272, 276, 18, 3 |
| 178 | s630 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 180 | s637 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 25 |
| 182 | s644 | `op4` | i64 | `env.opendir` | `(i64) -> i64` | 18 |
| 188 | s662 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 402 | s1432 | `op4` | i32 | `env.closedir` | `(i64) -> i32` | 1 |
| 414 | s1472 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 417 | s1482 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 420 | s1493 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 422 | s1500 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 451 | s1606 | `op4` | i32 | `env.testFun98` | `() -> i32` | — |
| 457 | s1629 | `op4` | i32 | `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 18, 19, 20, 45, 21, 22, 23 |
| 504 | s1795 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 659 | s2324 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 671 | s2369 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 20 |
| 725 | s2558 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 213, 195, 18, 3 |
| 745 | s2626 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 747 | s2633 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 25 |
| 749 | s2640 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 780 | s2750 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 831 | s2940 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 50 |
| 833 | s2947 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 50 |
| 836 | s2958 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 840 | s2972 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 852 | s3015 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 854 | s3022 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 25 |
| 856 | s3029 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 858 | s3036 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 25 |
| 860 | s3043 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 862 | s3050 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 25 |
| 864 | s3057 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 900 | s3184 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 952 | s3377 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 955 | s3387 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 959 | s3400 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 971 | s3446 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 0 |
| 976 | s3464 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 224, 195, 18, 3 |
| 998 | s3536 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 1000 | s3543 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 25 |
| 1006 | s3565 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1044 | s3698 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 1129 | s3994 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 18 |
| 1135 | s4013 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1139 | s4026 | `op4` | void | `func29` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 11 |
| 1142 | s4036 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 35 |
| 1145 | s4046 | `op4` | i32 | `func30` | `(i64, i32, i64, i32) -> i32` | 10, 3, 20, 35 |
| 1147 | s4054 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1176 | s4160 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 255, 11, 19, 3 |
| 1222 | s4321 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 1313 | s4642 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 1404 | s4963 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 1443 | s5102 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 16 |
| 1542 | s5447 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1544 | s5453 | `op4` | void | `env.srand` | `(i32) -> void` | 18 |
| 1549 | s5470 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 19 |
| 1555 | s5489 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1559 | s5502 | `op4` | void | `func29` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 7 |
| 1562 | s5512 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 1565 | s5522 | `op4` | i32 | `func30` | `(i64, i32, i64, i32) -> i32` | 10, 2, 20, 14 |
| 1570 | s5540 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 300, 7, 19, 3 |
| 1572 | s5546 | `op4` | void | `env.free` | `(i64) -> void` | 10 |

Callees, by frequency: `env.memset`×28, `env.testFun7`×6, `env.testFun54`×3, `env.snprintf`×3, `env.testFun37`×3, `env.time`×3, `env.testFun53`×2, `env.testFun55`×2, `env.testFun36`×2, `env.testFun3`×2, `env.testFun5`×2, `env.stat`×2, `env.testFun13`×2, `env.strlen`×2, `env.malloc`×2, `func29`×2, `func30`×2, `env.free`×2, `env.opendir`×1, `env.closedir`×1, `env.testFun98`×1, `env.testFun56`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [995]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L18  i32:K0=0
        1  s3     op65                 i64:L18  i64:L18  i64:K77=2400
        2  s7     op163 assign         i64:L0  i64:L18
        3  s10    op175                i32:K0=0  i64:L18
        4  s13    op235 global.get     i64:L18  i32:K1=1
        5  s16    op132 add            i64:L18  i64:L18  i64:K42=208
        6  s20    op163 assign         i64:L1  i64:L18
        7  s23    op142                i32:L19  i64:L18  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L19
        9  s30    op132 add            i32:L19  i32:L19  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L19
       11  s37    op98                 i32:L19  i64:L18  i64:K0=0
       12  s41    op163 assign         i32:L18  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K32=14  i32:K12=16
       14  s48    op163 assign         i32:L18  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K84=163  i32*:K94=165
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L18  i32:K13=3  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L18
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L18  i32:K18=5
       22  s74    op163 assign         i32:L7  i32:L18
       23  s77    op22  br_if          i32:L18  i32:K103=35  i32:K21=24
       24  s81    op235 global.get     i64:L18  i32:K1=1
       25  s84    op163 assign         i64:L1  i64:L18
       26  s87    op132 add            i64:L18  i64:L18  i64:K105=232
       27  s91    op180                i64:L6  i64:L18  i64:K0=0
       28  s95    op132 add            i64:L18  i64:L1  i64:K286=224
       29  s99    op163 assign         i64:L19  i64:L5
       30  s102   op180                i64:L5  i64:L18  i64:K0=0
       31  s106   op163 assign         i32:L3  i32:K0=0
       32  s109   op163 assign         i32:L2  i32:K0=0
       33  s112   op163 assign         i64:L18  i64:L5
       34  s115   op22  br_if          i64:L5  i32:K249=74  i32:K62=72
       35  s119   op4   call           i64:L18  i32:K13=3  i32:L2
       36  s122   op163 assign         i64:L6  i64:L18
       37  s125   op4   call           i64:L18  i32:K6=4  i32:L2
       38  s128   op163 assign         i64:L8  i64:L18
       39  s131   op22  br_if          i64:L18  i32:K39=44  i32:K31=40
       40  s135   op132 add            i32:L18  i32:L2  i32:K1=1
       41  s139   op163 assign         i32:L2  i32:L18
       42  s142   op163 assign         i32:L19  i32:L7
       43  s145   op55                 i32:L18  i32:L7  i32*:K103=35  i32*:K246=70
       44  s150   op204 load           i32:L18  i64:L8  i64:K0=0
       45  s154   op163 assign         i32:L3  i32:L18
       46  s157   op22  br_if          i32:L18  i32:K33=47  i32:K31=40
       47  s161   op235 global.get     i64:L18  i32:K1=1
       48  s164   op132 add            i64:L18  i64:L18  i64:K61=64
       49  s168   op132 add            i64:L18  i64:L18  i64:K1=1
       50  s172   op163 assign         i64:L1  i64:L18
       51  s175   op163 assign         i64:L9  i64:K245=38
       52  s178   op132 add            i64:L18  i64:L8  i64:K1=1
       53  s182   op163 assign         i64:L8  i64:L18
       54  s185   op163 assign         i64:L10  i64:L18
       55  s188   op163 assign         i32:L18  i32:L3
       56  s191   op55                 i32:L3  i32:K24=85  i32*:K39=44  i32*:K69=57
       57  s196   op204 load           i32:L18  i64:L10  i64:K0=0
       58  s200   op163 assign         i32:L3  i32:L18
       59  s203   op204 load           i32:L19  i64:L1  i64:K0=0
       60  s207   op55                 i32:L18  i32:L19  i32*:K39=44  i32*:K72=61
       61  s212   op163 assign         i32:L18  i32:L3
       62  s215   op22  br_if          i32:L3  i32:K178=63  i32:K21=24
       63  s219   op132 add            i64:L18  i64:L10  i64:K1=1
       64  s223   op163 assign         i64:L10  i64:L18
       65  s226   op132 add            i64:L18  i64:L1  i64:K1=1
       66  s230   op163 assign         i64:L1  i64:L18
       67  s233   op132 add            i64:L18  i64:L9  i64:K67=18446744073709551615
       68  s237   op163 assign         i64:L9  i64:L18
       69  s240   op55                 i64:L18  i64:K0=0  i32*:K69=57  i32*:K21=24
       70  s245   op163 assign         i64:L6  i64:K0=0
       71  s248   op37  br             i32:K21=24
       72  s250   op163 assign         i64:L18  i64:L6
       73  s253   op22  br_if          i64:L6  i32:K218=122  i32:K63=95
       74  s257   op163 assign         i32:L2  i32:K140=2646960009
       75  s260   op37  br             i32:K74=76
       76  s262   op202                i64:L19  i64:L4  i64:K2=2
       77  s266   op132 add            i64:L18  i64:L5  i64:L19
       78  s270   op163 assign         i64:L1  i64:L18
       79  s273   op132 add            i64:L18  i64:L18  i64:K40=12
       80  s277   op142                i32:L18  i64:L18  i64:K0=0
       81  s281   op132 add            i64:L19  i64:L1  i64:K10=8
       82  s285   op142                i32:L19  i64:L19  i64:K0=0
       83  s289   op132 add            i64:L20  i64:L1  i64:K6=4
       84  s293   op142                i32:L20  i64:L20  i64:K0=0
       85  s297   op142                i32:L21  i64:L1  i64:K0=0
       86  s301   op163 assign         i32:L22  i32:L2
       87  s304   op21                 i32:L21  i32:L21  i32:L2
       88  s308   op21                 i32:L20  i32:L20  i32:L21
       89  s312   op21                 i32:L19  i32:L19  i32:L20
       90  s316   op21                 i32:L18  i32:L18  i32:L19
       91  s320   op163 assign         i32:L2  i32:L18
       92  s323   op132 add            i64:L18  i64:L4  i64:K6=4
       93  s327   op163 assign         i64:L4  i64:L18
       94  s330   op55                 i64:L18  i64:K35=1024  i32*:K74=76  i32*:K62=72
       95  s335   op163 assign         i32:L7  i32:K0=0
       96  s338   op132 add            i64:L18  i64:L0  i64:K7=2144
       97  s342   op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
       98  s345   op132 add            i64:L18  i64:L0  i64:K7=2144
       99  s349   op4   call           i32:L18  i32:K10=8  i64:L18  i32:K25=200
      100  s352   op132 add            i64:L18  i64:L0  i64:K8=864
      101  s356   op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      102  s359   op132 add            i64:L18  i64:L0  i64:K8=864
      103  s363   op4   call           i32:L18  i32:K11=7  i64:L18  i32:K25=200
      104  s366   op132 add            i64:L18  i64:L0  i64:K3=1120
      105  s370   op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K14=512
      106  s373   op132 add            i64:L18  i64:L0  i64:K44=84
      107  s377   op98                 i32:L3  i64:L18  i64:K0=0
      108  s381   op132 add            i64:L18  i64:L0  i64:K225=80
      109  s385   op98                 i32:L2  i64:L18  i64:K0=0
      110  s389   op235 global.get     i64:L18  i32:K1=1
      111  s392   op163 assign         i64:L1  i64:L18
      112  s395   op132 add            i64:L19  i64:L0  i64:K8=864
      113  s399   op180                i64:L19  i64:L0  i64:K62=72
      114  s403   op132 add            i64:L19  i64:L0  i64:K7=2144
      115  s407   op180                i64:L19  i64:L0  i64:K61=64
      116  s411   op132 add            i64:L18  i64:L0  i64:K3=1120
      117  s415   op132 add            i64:L19  i64:L1  i64:K12=16
      118  s419   op132 add            i64:L20  i64:L0  i64:K61=64
      119  s423   op4   call           i32:L18  i32:K51=20  i64:L18  i64:K14=512  i64:L19  i64:L20
      120  s426   op204 load           i32:L18  i64:L0  i64:K3=1120
      121  s430   op22  br_if          i32:L18  i32:K235=152  i32:K50=144
      122  s434   op163 assign         i32:L3  i32:K140=2646960009
      123  s437   op163 assign         i64:L10  i64:K0=0
      124  s440   op37  br             i32:K161=125
      125  s442   op202                i64:L19  i64:L10  i64:K2=2
      126  s446   op132 add            i64:L18  i64:L6  i64:L19
      127  s450   op163 assign         i64:L1  i64:L18
      128  s453   op132 add            i64:L18  i64:L18  i64:K40=12
      129  s457   op142                i32:L18  i64:L18  i64:K0=0
      130  s461   op132 add            i64:L19  i64:L1  i64:K10=8
      131  s465   op142                i32:L19  i64:L19  i64:K0=0
      132  s469   op132 add            i64:L20  i64:L1  i64:K6=4
      133  s473   op142                i32:L20  i64:L20  i64:K0=0
      134  s477   op142                i32:L21  i64:L1  i64:K0=0
      135  s481   op163 assign         i32:L22  i32:L3
      136  s484   op21                 i32:L21  i32:L21  i32:L3
      137  s488   op21                 i32:L20  i32:L20  i32:L21
      138  s492   op21                 i32:L19  i32:L19  i32:L20
      139  s496   op21                 i32:L18  i32:L18  i32:L19
      140  s500   op163 assign         i32:L3  i32:L18
      141  s503   op132 add            i64:L18  i64:L10  i64:K6=4
      142  s507   op163 assign         i64:L10  i64:L18
      143  s510   op55                 i64:L18  i64:K35=1024  i32*:K161=125  i32*:K63=95
      144  s515   op132 add            i64:L18  i64:L0  i64:K3=1120
      145  s519   op163 assign         i32:L19  i32:L7
      146  s522   op4   call           void:-  i32:K2=2  i32:K254=2001  i32:K256=2501030  i64:L18  i32:L7
      147  s525   op235 global.get     i64:L18  i32:K1=1
      148  s528   op132 add            i64:L18  i64:L18  i64:K42=208
      149  s532   op142                i32:L18  i64:L18  i64:K0=0
      150  s536   op163 assign         i32:L3  i32:L18
      151  s539   op37  br             i32:K32=14
      152  s541   op132 add            i64:L18  i64:L0  i64:K3=1120
      153  s545   op163 assign         i64:L1  i64:L18
      154  s548   op37  br             i32:K157=155
      155  s550   op132 add            i32:L18  i32:L7  i32:K1=1
      156  s554   op163 assign         i32:L7  i32:L18
      157  s557   op204 load           i32:L18  i64:L1  i64:K1=1
      158  s561   op163 assign         i32:L3  i32:L18
      159  s564   op132 add            i64:L18  i64:L1  i64:K1=1
      160  s568   op163 assign         i64:L1  i64:L18
      161  s571   op163 assign         i32:L18  i32:L3
      162  s574   op22  br_if          i32:L3  i32:K157=155  i32:K50=144
      163  s578   op163 assign         i32:L18  i32:L3
      164  s581   op55                 i32:L3  i32:K13=3  i32*:K154=404  i32*:K265=406
      165  s586   op132 add            i64:L18  i64:L0  i64:K3=1120
      166  s590   op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K14=512
      167  s593   op235 global.get     i64:L18  i32:K1=1
      168  s596   op132 add            i64:L18  i64:L18  i64:K147=240
      169  s600   op4   call           i32:L18  i32:K46=10  i64:L18  i32:K25=200
      170  s603   op163 assign         i32:L3  i32:K0=0
      171  s606   op4   call           i32:L18  i32:K18=5
      172  s609   op163 assign         i32:L11  i32:L18
      173  s612   op22  br_if          i32:L18  i32:K269=185  i32:K65=174
      174  s616   op132 add            i64:L18  i64:L0  i64:K3=1120
      175  s620   op163 assign         i32:L19  i32:L3
      176  s623   op4   call           void:-  i32:K2=2  i32:K272=2002  i32:K276=2501150  i64:L18  i32:L3
      177  s626   op132 add            i64:L18  i64:L0  i64:K3=1120
      178  s630   op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      179  s633   op132 add            i64:L18  i64:L0  i64:K3=1120
      180  s637   op4   call           i32:L18  i32:K9=6  i64:L18  i32:K25=200
      181  s640   op132 add            i64:L18  i64:L0  i64:K3=1120
      182  s644   op4   call           i64:L18  i32:K55=11  i64:L18
      183  s647   op163 assign         i64:L1  i64:L18
      184  s650   op22  br_if          i64:L18  i32:K282=402  i32:K131=397
      185  s654   op163 assign         i32:L12  i32:K0=0
      186  s657   op163 assign         i32:L2  i32:K0=0
      187  s660   op37  br             i32:K127=188
      188  s662   op4   call           i64:L18  i32:K6=4  i32:L2
      189  s665   op163 assign         i64:L6  i64:L18
      190  s668   op163 assign         i64:L1  i64:L18
      191  s671   op22  br_if          i64:L18  i32:K30=196  i32:K26=192
      192  s675   op132 add            i32:L18  i32:L2  i32:K1=1
      193  s679   op163 assign         i32:L2  i32:L18
      194  s682   op163 assign         i32:L19  i32:L11
      195  s685   op55                 i32:L18  i32:L11  i32*:K127=188  i32*:K113=383
      196  s690   op163 assign         i64:L10  i64:L1
      197  s693   op204 load           i32:L18  i64:L1  i64:K0=0
      198  s697   op163 assign         i32:L3  i32:L18
      199  s700   op22  br_if          i32:L18  i32:K25=200  i32:K316=204
      200  s704   op132 add            i64:L18  i64:L10  i64:K1=1
      201  s708   op163 assign         i64:L1  i64:L18
      202  s711   op163 assign         i32:L18  i32:L3
      203  s714   op55                 i32:L3  i32:K33=47  i32*:K30=196  i32*:K329=369
      204  s719   op163 assign         i64:L18  i64:L6
      205  s722   op163 assign         i64:L9  i64:L6
      206  s725   op37  br             i32:K71=218
      207  s727   op163 assign         i64:L18  i64:L1
      208  s730   op195                i32:K79=124  i64:L1  i64:K0=0
      209  s734   op37  br             i32:K26=192
      210  s736   op163 assign         i32:L3  i32:K0=0
      211  s739   op163 assign         i64:L1  i64:L6
      212  s742   op204 load           i32:L18  i64:L6  i64:K0=0
      213  s746   op22  br_if          i32:L18  i32:K78=339  i32:K194=332
      214  s750   op163 assign         i64:L19  i64:L1
      215  s753   op132 add            i64:L18  i64:L6  i64:L1
      216  s757   op163 assign         i64:L1  i64:L18
      217  s760   op37  br             i32:K75=289
      218  s762   op204 load           i32:L18  i64:L9  i64:K0=0
      219  s766   op163 assign         i32:L3  i32:L18
      220  s769   op22  br_if          i32:L18  i32:K214=221  i32:K346=231
      221  s773   op235 global.get     i64:L18  i32:K1=1
      222  s776   op132 add            i64:L18  i64:L18  i64:K0=0
      223  s780   op132 add            i64:L18  i64:L18  i64:K1=1
      224  s784   op163 assign         i64:L1  i64:L18
      225  s787   op163 assign         i64:L4  i64:K32=14
      226  s790   op132 add            i64:L18  i64:L9  i64:K1=1
      227  s794   op163 assign         i64:L9  i64:L18
      228  s797   op163 assign         i64:L10  i64:L18
      229  s800   op163 assign         i32:L18  i32:L3
      230  s803   op55                 i32:L3  i32:K33=47  i32*:K71=218  i32*:K49=264
      231  s808   op163 assign         i64:L18  i64:L6
      232  s811   op163 assign         i64:L1  i64:L6
      233  s814   op37  br             i32:K27=234
      234  s816   op163 assign         i64:L10  i64:L1
      235  s819   op204 load           i32:L18  i64:L1  i64:K0=0
      236  s823   op163 assign         i32:L3  i32:L18
      237  s826   op22  br_if          i32:L18  i32:K345=238  i32:K344=210
      238  s830   op132 add            i64:L18  i64:L10  i64:K1=1
      239  s834   op163 assign         i64:L1  i64:L18
      240  s837   op163 assign         i32:L18  i32:L3
      241  s840   op55                 i32:L3  i32:K33=47  i32*:K27=234  i32*:K343=242
      242  s845   op204 load           i32:L18  i64:L1  i64:K0=0
      243  s849   op55                 i32:L18  i32:K342=112  i32*:K27=234  i32*:K340=244
      244  s854   op204 load           i32:L18  i64:L10  i64:K2=2
      245  s858   op55                 i32:L18  i32:K85=114  i32*:K27=234  i32*:K339=246
      246  s863   op204 load           i32:L18  i64:L10  i64:K13=3
      247  s867   op55                 i32:L18  i32:K87=105  i32*:K27=234  i32*:K337=248
      248  s872   op204 load           i32:L18  i64:L10  i64:K6=4
      249  s876   op55                 i32:L18  i32:K336=118  i32*:K27=234  i32*:K335=250
      250  s881   op204 load           i32:L18  i64:L10  i64:K18=5
      251  s885   op55                 i32:L18  i32:K330=97  i32*:K27=234  i32*:K59=252
      252  s890   op204 load           i32:L18  i64:L10  i64:K9=6
      253  s894   op55                 i32:L18  i32:K328=116  i32*:K27=234  i32*:K325=254
      254  s899   op204 load           i32:L18  i64:L10  i64:K11=7
      255  s903   op55                 i32:L18  i32:K323=101  i32*:K27=234  i32*:K16=256
      256  s908   op204 load           i32:L18  i64:L10  i64:K10=8
      257  s912   op55                 i32:L18  i32:K33=47  i32*:K27=234  i32*:K322=258
      258  s917   op163 assign         i32:L3  i32:K0=0
      259  s920   op163 assign         i64:L1  i64:L6
      260  s923   op204 load           i32:L18  i64:L6  i64:K0=0
      261  s927   op22  br_if          i32:L18  i32:K97=278  i32:K98=262
      262  s931   op163 assign         i64:L1  i64:K0=0
      263  s934   op37  br             i32:K99=214
      264  s936   op204 load           i32:L18  i64:L10  i64:K0=0
      265  s940   op163 assign         i32:L3  i32:L18
      266  s943   op204 load           i32:L19  i64:L1  i64:K0=0
      267  s947   op55                 i32:L18  i32:L19  i32*:K71=218  i32*:K321=268
      268  s952   op163 assign         i32:L18  i32:L3
      269  s955   op22  br_if          i32:L3  i32:K320=270  i32:K26=192
      270  s959   op132 add            i64:L18  i64:L10  i64:K1=1
      271  s963   op163 assign         i64:L10  i64:L18
      272  s966   op132 add            i64:L18  i64:L1  i64:K1=1
      273  s970   op163 assign         i64:L1  i64:L18
      274  s973   op132 add            i64:L18  i64:L4  i64:K67=18446744073709551615
      275  s977   op163 assign         i64:L4  i64:L18
      276  s980   op187                i32:L18  i64:L18
      277  s983   op22  br_if          i32:L18  i32:K26=192  i32:K49=264
      278  s987   op132 add            i32:L18  i32:L3  i32:K1=1
      279  s991   op163 assign         i32:L3  i32:L18
      280  s994   op204 load           i32:L18  i64:L1  i64:K1=1
      281  s998   op163 assign         i32:L7  i32:L18
      282  s1001  op132 add            i64:L18  i64:L1  i64:K1=1
      283  s1005  op163 assign         i64:L1  i64:L18
      284  s1008  op163 assign         i32:L18  i32:L7
      285  s1011  op22  br_if          i32:L7  i32:K97=278  i32:K317=286
      286  s1015  op10                 i64:L18  i32:L3
      287  s1018  op163 assign         i64:L1  i64:L18
      288  s1021  op37  br             i32:K99=214
      289  s1023  op163 assign         i64:L10  i64:L1
      290  s1026  op132 add            i64:L18  i64:L1  i64:K67=18446744073709551615
      291  s1030  op163 assign         i64:L1  i64:L18
      292  s1033  op204 load           i32:L18  i64:L18  i64:K0=0
      293  s1037  op55                 i32:L18  i32:K33=47  i32*:K75=289  i32*:K70=294
      294  s1042  op163 assign         i32:L3  i32:K0=0
      295  s1045  op37  br             i32:K104=296
      296  s1047  op132 add            i32:L18  i32:L3  i32:K1=1
      297  s1051  op163 assign         i32:L3  i32:L18
      298  s1054  op204 load           i32:L18  i64:L1  i64:K1=1
      299  s1058  op163 assign         i32:L7  i32:L18
      300  s1061  op132 add            i64:L18  i64:L1  i64:K1=1
      301  s1065  op163 assign         i64:L1  i64:L18
      302  s1068  op163 assign         i32:L18  i32:L7
      303  s1071  op22  br_if          i32:L7  i32:K104=296  i32:K308=304
      304  s1075  op132 add            i64:L18  i64:L0  i64:K3=1120
      305  s1079  op163 assign         i64:L4  i64:L18
      306  s1082  op163 assign         i32:L19  i32:L12
      307  s1085  op132 add            i32:L18  i32:L3  i32:L12
      308  s1089  op163 assign         i32:L12  i32:L18
      309  s1092  op158                i32:L18  i32:K106=499  i32*:K26=192  i32*:K107=310
      310  s1097  op163 assign         i64:L1  i64:L4
      311  s1100  op132 add            i64:L18  i64:L4  i64:K1=1
      312  s1104  op163 assign         i64:L4  i64:L18
      313  s1107  op204 load           i32:L18  i64:L1  i64:K0=0
      314  s1111  op22  br_if          i32:L18  i32:K107=310  i32:K108=315
      315  s1115  op204 load           i32:L19  i64:L10  i64:K0=0
      316  s1119  op163 assign         i32:L3  i32:L19
      317  s1122  op44  store          i32:L19  i64:L1  i64:K0=0
      318  s1126  op132 add            i64:L18  i64:L1  i64:K1=1
      319  s1130  op163 assign         i64:L1  i64:L18
      320  s1133  op132 add            i64:L18  i64:L10  i64:K1=1
      321  s1137  op163 assign         i64:L10  i64:L18
      322  s1140  op163 assign         i32:L18  i32:L19
      323  s1143  op22  br_if          i32:L19  i32:K108=315  i32:K307=324
      324  s1147  op132 add            i64:L18  i64:L0  i64:K3=1120
      325  s1151  op163 assign         i64:L10  i64:L18
      326  s1154  op37  br             i32:K110=327
      327  s1156  op163 assign         i64:L1  i64:L10
      328  s1159  op132 add            i64:L18  i64:L10  i64:K1=1
      329  s1163  op163 assign         i64:L10  i64:L18
      330  s1166  op204 load           i32:L18  i64:L1  i64:K0=0
      331  s1170  op22  br_if          i32:L18  i32:K110=327  i32:K111=207
      332  s1174  op132 add            i64:L18  i64:L0  i64:K3=1120
      333  s1178  op163 assign         i64:L10  i64:L18
      334  s1181  op163 assign         i32:L19  i32:L3
      335  s1184  op132 add            i32:L18  i32:L12  i32:L3
      336  s1188  op132 add            i32:L18  i32:L18  i32:K1=1
      337  s1192  op163 assign         i32:L12  i32:L18
      338  s1195  op158                i32:L18  i32:K106=499  i32*:K26=192  i32*:K112=347
      339  s1200  op132 add            i32:L18  i32:L3  i32:K1=1
      340  s1204  op163 assign         i32:L3  i32:L18
      341  s1207  op204 load           i32:L18  i64:L1  i64:K1=1
      342  s1211  op163 assign         i32:L7  i32:L18
      343  s1214  op132 add            i64:L18  i64:L1  i64:K1=1
      344  s1218  op163 assign         i64:L1  i64:L18
      345  s1221  op163 assign         i32:L18  i32:L7
      346  s1224  op22  br_if          i32:L7  i32:K78=339  i32:K194=332
      347  s1228  op163 assign         i64:L1  i64:L10
      348  s1231  op132 add            i64:L18  i64:L10  i64:K1=1
      349  s1235  op163 assign         i64:L10  i64:L18
      350  s1238  op204 load           i32:L18  i64:L1  i64:K0=0
      351  s1242  op22  br_if          i32:L18  i32:K112=347  i32:K17=352
      352  s1246  op204 load           i32:L19  i64:L6  i64:K0=0
      353  s1250  op163 assign         i32:L3  i32:L19
      354  s1253  op44  store          i32:L19  i64:L1  i64:K0=0
      355  s1257  op132 add            i64:L18  i64:L1  i64:K1=1
      356  s1261  op163 assign         i64:L1  i64:L18
      357  s1264  op132 add            i64:L18  i64:L6  i64:K1=1
      358  s1268  op163 assign         i64:L6  i64:L18
      359  s1271  op163 assign         i32:L18  i32:L19
      360  s1274  op22  br_if          i32:L19  i32:K17=352  i32:K306=361
      361  s1278  op132 add            i64:L18  i64:L0  i64:K3=1120
      362  s1282  op163 assign         i64:L10  i64:L18
      363  s1285  op37  br             i32:K115=364
      364  s1287  op163 assign         i64:L1  i64:L10
      365  s1290  op132 add            i64:L18  i64:L10  i64:K1=1
      366  s1294  op163 assign         i64:L10  i64:L18
      367  s1297  op204 load           i32:L18  i64:L1  i64:K0=0
      368  s1301  op22  br_if          i32:L18  i32:K115=364  i32:K111=207
      369  s1305  op204 load           i32:L18  i64:L1  i64:K0=0
      370  s1309  op55                 i32:L18  i32:K305=117  i32*:K30=196  i32*:K304=371
      371  s1314  op204 load           i32:L18  i64:L10  i64:K2=2
      372  s1318  op55                 i32:L18  i32:K303=115  i32*:K30=196  i32*:K302=373
      373  s1323  op204 load           i32:L18  i64:L10  i64:K13=3
      374  s1327  op55                 i32:L18  i32:K85=114  i32*:K30=196  i32*:K301=375
      375  s1332  op204 load           i32:L18  i64:L10  i64:K6=4
      376  s1336  op55                 i32:L18  i32:K33=47  i32*:K30=196  i32*:K299=377
      377  s1341  op204 load           i32:L18  i64:L10  i64:K18=5
      378  s1345  op55                 i32:L18  i32:K295=108  i32*:K30=196  i32*:K293=379
      379  s1350  op204 load           i32:L18  i64:L10  i64:K9=6
      380  s1354  op55                 i32:L18  i32:K87=105  i32*:K30=196  i32*:K291=381
      381  s1359  op204 load           i32:L18  i64:L10  i64:K11=7
      382  s1363  op55                 i32:L18  i32:K289=98  i32*:K30=196  i32*:K26=192
      383  s1368  op163 assign         i32:L3  i32:K0=0
      384  s1371  op204 load           i32:L18  i64:L0  i64:K3=1120
      385  s1375  op22  br_if          i32:L18  i32:K287=386  i32:K65=174
      386  s1379  op132 add            i64:L18  i64:L0  i64:K3=1120
      387  s1383  op163 assign         i64:L1  i64:L18
      388  s1386  op37  br             i32:K56=389
      389  s1388  op132 add            i32:L18  i32:L3  i32:K1=1
      390  s1392  op163 assign         i32:L3  i32:L18
      391  s1395  op204 load           i32:L18  i64:L1  i64:K1=1
      392  s1399  op163 assign         i32:L2  i32:L18
      393  s1402  op132 add            i64:L18  i64:L1  i64:K1=1
      394  s1406  op163 assign         i64:L1  i64:L18
      395  s1409  op163 assign         i32:L18  i32:L2
      396  s1412  op22  br_if          i32:L2  i32:K56=389  i32:K65=174
      397  s1416  op235 global.get     i64:L18  i32:K1=1
      398  s1419  op132 add            i64:L18  i64:L18  i64:K42=208
      399  s1423  op142                i32:L18  i64:L18  i64:K0=0
      400  s1427  op163 assign         i32:L3  i32:L18
      401  s1430  op37  br             i32:K84=163
      402  s1432  op4   call           i32:L18  i32:K40=12  i64:L1
      403  s1435  op37  br             i32:K131=397
      404  s1437  op163 assign         i32:L18  i32:L3
      405  s1440  op55                 i32:L3  i32:K6=4  i32*:K128=742  i32*:K284=744
      406  s1445  op235 global.get     i64:L18  i32:K1=1
      407  s1448  op132 add            i64:L18  i64:L18  i64:K105=232
      408  s1452  op150                i64:L18  i64:L18  i64:K0=0
      409  s1456  op163 assign         i64:L6  i64:L18
      410  s1459  op22  br_if          i64:L18  i32:K283=426  i32:K68=411
      411  s1463  op235 global.get     i64:L18  i32:K1=1
      412  s1466  op163 assign         i64:L10  i64:L18
      413  s1469  op163 assign         i32:L3  i32:K0=0
      414  s1472  op4   call           i64:L18  i32:K13=3  i32:K0=0
      415  s1475  op163 assign         i64:L1  i64:L18
      416  s1478  op132 add            i64:L18  i64:L10  i64:K132=216
      417  s1482  op4   call           i64:L19  i32:K43=13  i64:K0=0
      418  s1485  op180                i64:L19  i64:L18  i64:K0=0
      419  s1489  op132 add            i64:L18  i64:L0  i64:K7=2144
      420  s1493  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      421  s1496  op132 add            i64:L18  i64:L0  i64:K8=864
      422  s1500  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      423  s1503  op142                i32:L18  i64:L1  i64:K12=16
      424  s1507  op163 assign         i32:L11  i32:L18
      425  s1510  op22  br_if          i32:L18  i32:K281=674  i32:K135=657
      426  s1514  op142                i32:L18  i64:L6  i64:K12=16
      427  s1518  op163 assign         i32:L3  i32:L18
      428  s1521  op22  br_if          i32:L18  i32:K278=429  i32:K68=411
      429  s1525  op132 add            i64:L18  i64:L6  i64:K15=32
      430  s1529  op163 assign         i64:L9  i64:L18
      431  s1532  op132 add            i64:L18  i64:L0  i64:K3=1120
      432  s1536  op159                i64:L18  i64:L18  i64:K1=1
      433  s1540  op163 assign         i64:L8  i64:L18
      434  s1543  op132 add            i64:L18  i64:L0  i64:K274=1136
      435  s1547  op163 assign         i64:L5  i64:L18
      436  s1550  op163 assign         i32:L13  i32:K0=0
      437  s1553  op37  br             i32:K139=438
      438  s1555  op142                i32:L18  i64:L9  i64:K0=0
      439  s1559  op55                 i32:L18  i32:K206=25  i32*:K141=440  i32*:K273=447
      440  s1564  op142                i64:L19  i64:L9  i64:K6=4
      441  s1568  op132 add            i64:L18  i64:L9  i64:L19
      442  s1572  op163 assign         i64:L9  i64:L18
      443  s1575  op132 add            i32:L18  i32:L13  i32:K1=1
      444  s1579  op163 assign         i32:L13  i32:L18
      445  s1582  op163 assign         i32:L19  i32:L3
      446  s1585  op20                 i32:L18  i32:L3  i32*:K139=438  i32*:K68=411
      447  s1590  op150                i64:L19  i64:L9  i64:K21=24
      448  s1594  op132 add            i64:L19  i64:L19  i64:L6
      449  s1598  op180                i64:L19  i64:L0  i64:K7=2144
      450  s1602  op98                 i32:K45=9  i64:L0  i64:K17=352
      451  s1606  op4   call           i32:L18  i32:K1=1
      452  s1609  op132 add            i64:L19  i64:L0  i64:K7=2144
      453  s1613  op132 add            i64:L20  i64:L0  i64:K8=864
      454  s1617  op132 add            i64:L21  i64:L0  i64:K3=1120
      455  s1621  op132 add            i64:L22  i64:L0  i64:K17=352
      456  s1625  op132 add            i64:L23  i64:L0  i64:K20=608
      457  s1629  op4   call           i32:L18  i32:K0=0  i32:L18  i64:L19  i64:L20  i32:K45=9  i64:L21  i64:L22  i64:L23
      458  s1632  op163 assign         i32:L14  i32:L18
      459  s1635  op142                i32:L18  i64:L0  i64:K3=1120
      460  s1639  op163 assign         i32:L2  i32:K0=0
      461  s1642  op98                 i32:K0=0  i64:L5  i64:K0=0
      462  s1646  op180                i64:K0=0  i64:L0  i64:K267=1128
      463  s1650  op180                i64:K0=0  i64:L0  i64:K3=1120
      464  s1654  op91                 i32:L18  i32:L18  i32:K6=4
      465  s1658  op163 assign         i32:L15  i32:L18
      466  s1661  op163 assign         i32:L7  i32:K9=6
      467  s1664  op142                i32:L18  i64:L9  i64:K21=24
      468  s1668  op163 assign         i32:L16  i32:L18
      469  s1671  op163 assign         i32:L3  i32:L18
      470  s1674  op37  br             i32:K146=471
      471  s1676  op163 assign         i32:L17  i32:L7
      472  s1679  op132 add            i32:L18  i32:L7  i32:K22=4294967295
      473  s1683  op163 assign         i32:L7  i32:L18
      474  s1686  op163 assign         i32:L12  i32:L2
      475  s1689  op132 add            i32:L18  i32:L2  i32:K1=1
      476  s1693  op163 assign         i32:L2  i32:L18
      477  s1696  op106                i32:L18  i32:L3  i32:K4=15
      478  s1700  op163 assign         i32:L11  i32:L18
      479  s1703  op192                i32:L18  i32:L3  i32:K6=4
      480  s1707  op163 assign         i32:L3  i32:L18
      481  s1710  op163 assign         i32:L18  i32:L11
      482  s1713  op22  br_if          i32:L11  i32:K146=471  i32:K264=483
      483  s1717  op65                 i32:L18  i32:K11=7  i32:L12
      484  s1721  op163 assign         i32:L3  i32:L18
      485  s1724  op16                 i32:L19  i32:L18  i32:K0=0
      486  s1728  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      487  s1733  op163 assign         i32:L7  i32:L18
      488  s1736  op132 add            i64:L18  i64:L0  i64:K3=1120
      489  s1740  op163 assign         i64:L1  i64:L18
      490  s1743  op163 assign         i32:L18  i32:L12
      491  s1746  op110                i32:L12  i32:K9=6  i32*:K150=492  i32*:K263=502
      492  s1751  op132 add            i32:L18  i32:L7  i32:L2
      493  s1755  op163 assign         i32:L2  i32:L18
      494  s1758  op91                 i32:L18  i32:L18  i32:K1=1
      495  s1762  op163 assign         i32:L11  i32:L18
      496  s1765  op132 add            i32:L18  i32:L7  i32:L12
      497  s1769  op202                i32:L18  i32:L18  i32:K2=2
      498  s1773  op163 assign         i32:L3  i32:L18
      499  s1776  op163 assign         i32:L18  i32:L7
      500  s1779  op65                 i32:L19  i32:K0=0  i32:L12
      501  s1783  op152                i32:L7  i32:L19  i32*:K152=509  i32*:K260=515
      502  s1788  op132 add            i64:L18  i64:L0  i64:K3=1120
      503  s1792  op10                 i64:L19  i32:L3
      504  s1795  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K19=48  i64:L19
      505  s1798  op10                 i64:L19  i32:L17
      506  s1801  op132 add            i64:L18  i64:L8  i64:L19
      507  s1805  op163 assign         i64:L1  i64:L18
      508  s1808  op37  br             i32:K150=492
      509  s1810  op252                i32:L18  i32:L15  i32:K0=0
      510  s1814  op163 assign         i32:L2  i32:L18
      511  s1817  op187                i32:L18  i32:L14
      512  s1820  op163 assign         i32:L7  i32:L18
      513  s1823  op163 assign         i32:L18  i32:L11
      514  s1826  op22  br_if          i32:L11  i32:K258=551  i32:K156=543
      515  s1830  op91                 i32:L18  i32:L2  i32:K47=2147483646
      516  s1834  op163 assign         i32:L7  i32:L18
      517  s1837  op163 assign         i32:L2  i32:K0=0
      518  s1840  op37  br             i32:K158=519
      519  s1842  op235 global.get     i64:L19  i32:K1=1
      520  s1845  op132 add            i64:L19  i64:L19  i64:K23=104
      521  s1849  op163 assign         i64:L10  i64:L19
      522  s1852  op192                i32:L20  i32:L16  i32:L3
      523  s1856  op10                 i64:L20  i32:L20
      524  s1859  op91                 i64:L20  i64:L20  i64:K4=15
      525  s1863  op132 add            i64:L19  i64:L19  i64:L20
      526  s1867  op204 load           i32:L19  i64:L19  i64:K0=0
      527  s1871  op44  store          i32:L19  i64:L1  i64:K0=0
      528  s1875  op132 add            i32:L21  i32:L3  i32:K48=4294967292
      529  s1879  op192                i32:L20  i32:L16  i32:L21
      530  s1883  op10                 i64:L20  i32:L20
      531  s1886  op91                 i64:L20  i64:L20  i64:K4=15
      532  s1890  op132 add            i64:L19  i64:L10  i64:L20
      533  s1894  op204 load           i32:L19  i64:L19  i64:K0=0
      534  s1898  op44  store          i32:L19  i64:L1  i64:K1=1
      535  s1902  op132 add            i32:L18  i32:L3  i32:K41=4294967288
      536  s1906  op163 assign         i32:L3  i32:L18
      537  s1909  op132 add            i64:L18  i64:L1  i64:K2=2
      538  s1913  op163 assign         i64:L1  i64:L18
      539  s1916  op132 add            i32:L18  i32:L2  i32:K2=2
      540  s1920  op163 assign         i32:L2  i32:L18
      541  s1923  op163 assign         i32:L19  i32:L7
      542  s1926  op55                 i32:L18  i32:L7  i32*:K158=519  i32*:K152=509
      543  s1931  op163 assign         i32:L19  i32:L2
      544  s1934  op91                 i32:L18  i32:L7  i32:L2
      545  s1938  op163 assign         i32:L2  i32:L18
      546  s1941  op44  store          i32:K0=0  i64:L1  i64:K0=0
      547  s1945  op235 global.get     i64:L18  i32:K1=1
      548  s1948  op132 add            i64:L18  i64:L18  i64:K14=512
      549  s1952  op163 assign         i64:L10  i64:L18
      550  s1955  op37  br             i32:K162=563
      551  s1957  op235 global.get     i64:L19  i32:K1=1
      552  s1960  op132 add            i64:L19  i64:L19  i64:K23=104
      553  s1964  op163 assign         i32:L21  i32:L3
      554  s1967  op192                i32:L20  i32:L16  i32:L3
      555  s1971  op10                 i64:L20  i32:L20
      556  s1974  op91                 i64:L20  i64:L20  i64:K4=15
      557  s1978  op132 add            i64:L19  i64:L19  i64:L20
      558  s1982  op204 load           i32:L19  i64:L19  i64:K0=0
      559  s1986  op44  store          i32:L19  i64:L1  i64:K0=0
      560  s1990  op132 add            i64:L18  i64:L1  i64:K1=1
      561  s1994  op163 assign         i64:L1  i64:L18
      562  s1997  op37  br             i32:K156=543
      563  s1999  op163 assign         i64:L1  i64:L10
      564  s2002  op132 add            i64:L18  i64:L10  i64:K1=1
      565  s2006  op163 assign         i64:L10  i64:L18
      566  s2009  op204 load           i32:L18  i64:L1  i64:K0=0
      567  s2013  op22  br_if          i32:L18  i32:K162=563  i32:K252=568
      568  s2017  op132 add            i64:L18  i64:L9  i64:K10=8
      569  s2021  op163 assign         i64:L10  i64:L18
      570  s2024  op37  br             i32:K164=571
      571  s2026  op204 load           i32:L19  i64:L10  i64:K0=0
      572  s2030  op163 assign         i32:L3  i32:L19
      573  s2033  op44  store          i32:L19  i64:L1  i64:K0=0
      574  s2037  op235 global.get     i64:L18  i32:K1=1
      575  s2040  op163 assign         i64:L4  i64:L18
      576  s2043  op132 add            i64:L18  i64:L1  i64:K1=1
      577  s2047  op163 assign         i64:L1  i64:L18
      578  s2050  op132 add            i64:L18  i64:L10  i64:K1=1
      579  s2054  op163 assign         i64:L10  i64:L18
      580  s2057  op163 assign         i32:L18  i32:L19
      581  s2060  op22  br_if          i32:L19  i32:K164=571  i32:K247=582
      582  s2064  op132 add            i64:L18  i64:L4  i64:K14=512
      583  s2068  op163 assign         i64:L1  i64:L18
      584  s2071  op37  br             i32:K166=585
      585  s2073  op163 assign         i64:L10  i64:L1
      586  s2076  op132 add            i64:L18  i64:L1  i64:K1=1
      587  s2080  op163 assign         i64:L1  i64:L18
      588  s2083  op204 load           i32:L18  i64:L10  i64:K0=0
      589  s2087  op22  br_if          i32:L18  i32:K166=585  i32:K243=590
      590  s2091  op195                i32:K39=44  i64:L10  i64:K0=0
      591  s2095  op235 global.get     i64:L18  i32:K1=1
      592  s2098  op132 add            i64:L18  i64:L18  i64:K14=512
      593  s2102  op163 assign         i64:L10  i64:L18
      594  s2105  op37  br             i32:K168=595
      595  s2107  op163 assign         i64:L1  i64:L10
      596  s2110  op132 add            i64:L18  i64:L10  i64:K1=1
      597  s2114  op163 assign         i64:L10  i64:L18
      598  s2117  op204 load           i32:L18  i64:L1  i64:K0=0
      599  s2121  op22  br_if          i32:L18  i32:K168=595  i32:K241=600
      600  s2125  op132 add            i64:L18  i64:L0  i64:K3=1120
      601  s2129  op163 assign         i64:L10  i64:L18
      602  s2132  op37  br             i32:K170=603
      603  s2134  op204 load           i32:L19  i64:L10  i64:K0=0
      604  s2138  op163 assign         i32:L3  i32:L19
      605  s2141  op44  store          i32:L19  i64:L1  i64:K0=0
      606  s2145  op235 global.get     i64:L18  i32:K1=1
      607  s2148  op163 assign         i64:L4  i64:L18
      608  s2151  op132 add            i64:L18  i64:L1  i64:K1=1
      609  s2155  op163 assign         i64:L1  i64:L18
      610  s2158  op132 add            i64:L18  i64:L10  i64:K1=1
      611  s2162  op163 assign         i64:L10  i64:L18
      612  s2165  op163 assign         i32:L18  i32:L19
      613  s2168  op22  br_if          i32:L19  i32:K170=603  i32:K237=614
      614  s2172  op132 add            i64:L18  i64:L4  i64:K14=512
      615  s2176  op163 assign         i64:L1  i64:L18
      616  s2179  op37  br             i32:K172=617
      617  s2181  op163 assign         i64:L10  i64:L1
      618  s2184  op132 add            i64:L18  i64:L1  i64:K1=1
      619  s2188  op163 assign         i64:L1  i64:L18
      620  s2191  op204 load           i32:L18  i64:L10  i64:K0=0
      621  s2195  op22  br_if          i32:L18  i32:K172=617  i32:K236=622
      622  s2199  op195                i32:K39=44  i64:L10  i64:K0=0
      623  s2203  op235 global.get     i64:L18  i32:K1=1
      624  s2206  op132 add            i64:L18  i64:L18  i64:K14=512
      625  s2210  op163 assign         i64:L1  i64:L18
      626  s2213  op163 assign         i32:L18  i32:L2
      627  s2216  op22  br_if          i32:L2  i32:K174=632  i32:K175=640
      628  s2220  op235 global.get     i64:L18  i32:K1=1
      629  s2223  op132 add            i64:L18  i64:L18  i64:K14=512
      630  s2227  op163 assign         i64:L1  i64:L18
      631  s2230  op37  br             i32:K73=648
      632  s2232  op163 assign         i64:L10  i64:L1
      633  s2235  op132 add            i64:L18  i64:L1  i64:K1=1
      634  s2239  op163 assign         i64:L1  i64:L18
      635  s2242  op204 load           i32:L18  i64:L10  i64:K0=0
      636  s2246  op22  br_if          i32:L18  i32:K174=632  i32:K232=637
      637  s2250  op163 assign         i64:L18  i64:L10
      638  s2253  op195                i32:K230=49  i64:L10  i64:K0=0
      639  s2257  op37  br             i32:K179=628
      640  s2259  op163 assign         i64:L10  i64:L1
      641  s2262  op132 add            i64:L18  i64:L1  i64:K1=1
      642  s2266  op163 assign         i64:L1  i64:L18
      643  s2269  op204 load           i32:L18  i64:L10  i64:K0=0
      644  s2273  op22  br_if          i32:L18  i32:K175=640  i32:K228=645
      645  s2277  op163 assign         i64:L18  i64:L10
      646  s2280  op195                i32:K19=48  i64:L10  i64:K0=0
      647  s2284  op37  br             i32:K179=628
      648  s2286  op163 assign         i64:L10  i64:L1
      649  s2289  op132 add            i64:L18  i64:L1  i64:K1=1
      650  s2293  op163 assign         i64:L1  i64:L18
      651  s2296  op204 load           i32:L18  i64:L10  i64:K0=0
      652  s2300  op22  br_if          i32:L18  i32:K73=648  i32:K227=653
      653  s2304  op195                i32:K79=124  i64:L10  i64:K0=0
      654  s2308  op142                i32:L18  i64:L6  i64:K12=16
      655  s2312  op163 assign         i32:L3  i32:L18
      656  s2315  op37  br             i32:K141=440
      657  s2317  op163 assign         i32:L3  i32:K0=0
      658  s2320  op132 add            i64:L18  i64:L0  i64:K3=1120
      659  s2324  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K14=512
      660  s2327  op132 add            i64:L18  i64:L0  i64:K19=48
      661  s2331  op132 add            i64:L19  i64:L0  i64:K8=864
      662  s2335  op180                i64:L19  i64:L18  i64:K0=0
      663  s2339  op98                 i32:L11  i64:L0  i64:K15=32
      664  s2343  op235 global.get     i64:L18  i32:K1=1
      665  s2346  op163 assign         i64:L1  i64:L18
      666  s2349  op132 add            i64:L19  i64:L0  i64:K7=2144
      667  s2353  op180                i64:L19  i64:L0  i64:K31=40
      668  s2357  op132 add            i64:L18  i64:L0  i64:K3=1120
      669  s2361  op132 add            i64:L19  i64:L1  i64:K66=37
      670  s2365  op132 add            i64:L20  i64:L0  i64:K15=32
      671  s2369  op4   call           i32:L18  i32:K51=20  i64:L18  i64:K14=512  i64:L19  i64:L20
      672  s2372  op204 load           i32:L18  i64:L0  i64:K3=1120
      673  s2376  op22  br_if          i32:L18  i32:K223=731  i32:K184=723
      674  s2380  op132 add            i64:L18  i64:L1  i64:K15=32
      675  s2384  op163 assign         i64:L4  i64:L18
      676  s2387  op163 assign         i32:L2  i32:K0=0
      677  s2390  op37  br             i32:K185=678
      678  s2392  op142                i32:L18  i64:L4  i64:K0=0
      679  s2396  op163 assign         i32:L7  i32:L18
      680  s2399  op152                i32:L18  i32:K40=12  i32*:K186=688  i32*:K220=697
      681  s2404  op142                i64:L19  i64:L4  i64:K6=4
      682  s2408  op132 add            i64:L18  i64:L4  i64:L19
      683  s2412  op163 assign         i64:L4  i64:L18
      684  s2415  op132 add            i32:L18  i32:L2  i32:K1=1
      685  s2419  op163 assign         i32:L2  i32:L18
      686  s2422  op163 assign         i32:L19  i32:L11
      687  s2425  op55                 i32:L18  i32:L11  i32*:K185=678  i32*:K135=657
      688  s2430  op132 add            i32:L18  i32:L3  i32:K1=1
      689  s2434  op163 assign         i32:L7  i32:L18
      690  s2437  op142                i64:L19  i64:L4  i64:K10=8
      691  s2441  op132 add            i64:L18  i64:L4  i64:L19
      692  s2445  op163 assign         i64:L1  i64:L18
      693  s2448  op132 add            i64:L18  i64:L0  i64:K8=864
      694  s2452  op163 assign         i64:L10  i64:L18
      695  s2455  op163 assign         i32:L18  i32:L3
      696  s2458  op22  br_if          i32:L3  i32:K188=714  i32:K219=702
      697  s2462  op163 assign         i32:L18  i32:L7
      698  s2465  op55                 i32:L7  i32:K216=2147483672  i32*:K191=681  i32*:K186=688
      699  s2470  op163 assign         i32:L18  i32:L7
      700  s2473  op163 assign         i32:L3  i32:L7
      701  s2476  op37  br             i32:K191=681
      702  s2478  op132 add            i64:L18  i64:L0  i64:K7=2144
      703  s2482  op163 assign         i64:L10  i64:L18
      704  s2485  op37  br             i32:K192=705
      705  s2487  op204 load           i32:L19  i64:L1  i64:K0=0
      706  s2491  op163 assign         i32:L3  i32:L19
      707  s2494  op44  store          i32:L19  i64:L10  i64:K0=0
      708  s2498  op132 add            i64:L18  i64:L10  i64:K1=1
      709  s2502  op163 assign         i64:L10  i64:L18
      710  s2505  op132 add            i64:L18  i64:L1  i64:K1=1
      711  s2509  op163 assign         i64:L1  i64:L18
      712  s2512  op163 assign         i32:L18  i32:L19
      713  s2515  op22  br_if          i32:L19  i32:K192=705  i32:K193=699
      714  s2519  op204 load           i32:L19  i64:L1  i64:K0=0
      715  s2523  op163 assign         i32:L3  i32:L19
      716  s2526  op44  store          i32:L19  i64:L10  i64:K0=0
      717  s2530  op132 add            i64:L18  i64:L10  i64:K1=1
      718  s2534  op163 assign         i64:L10  i64:L18
      719  s2537  op132 add            i64:L18  i64:L1  i64:K1=1
      720  s2541  op163 assign         i64:L1  i64:L18
      721  s2544  op163 assign         i32:L18  i32:L19
      722  s2547  op22  br_if          i32:L19  i32:K188=714  i32:K193=699
      723  s2551  op132 add            i64:L18  i64:L0  i64:K3=1120
      724  s2555  op163 assign         i32:L19  i32:L3
      725  s2558  op4   call           void:-  i32:K2=2  i32:K213=2003  i32:K195=2501020  i64:L18  i32:L3
      726  s2561  op235 global.get     i64:L18  i32:K1=1
      727  s2564  op132 add            i64:L18  i64:L18  i64:K42=208
      728  s2568  op142                i32:L18  i64:L18  i64:K0=0
      729  s2572  op163 assign         i32:L3  i32:L18
      730  s2575  op37  br             i32:K154=404
      731  s2577  op132 add            i64:L18  i64:L0  i64:K3=1120
      732  s2581  op163 assign         i64:L1  i64:L18
      733  s2584  op37  br             i32:K196=734
      734  s2586  op132 add            i32:L18  i32:L3  i32:K1=1
      735  s2590  op163 assign         i32:L3  i32:L18
      736  s2593  op204 load           i32:L18  i64:L1  i64:K1=1
      737  s2597  op163 assign         i32:L2  i32:L18
      738  s2600  op132 add            i64:L18  i64:L1  i64:K1=1
      739  s2604  op163 assign         i64:L1  i64:L18
      740  s2607  op163 assign         i32:L18  i32:L2
      741  s2610  op22  br_if          i32:L2  i32:K196=734  i32:K184=723
      742  s2614  op163 assign         i32:L18  i32:L3
      743  s2617  op55                 i32:L3  i32:K18=5  i32*:K197=993  i32*:K212=996
      744  s2622  op132 add            i64:L18  i64:L0  i64:K3=1120
      745  s2626  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      746  s2629  op132 add            i64:L18  i64:L0  i64:K3=1120
      747  s2633  op4   call           i32:L18  i32:K9=6  i64:L18  i32:K25=200
      748  s2636  op132 add            i64:L18  i64:L0  i64:K7=2144
      749  s2640  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      750  s2643  op132 add            i64:L18  i64:L0  i64:K3=1120
      751  s2647  op163 assign         i64:L1  i64:L18
      752  s2650  op132 add            i64:L18  i64:L0  i64:K7=2144
      753  s2654  op163 assign         i64:L4  i64:L18
      754  s2657  op163 assign         i64:L10  i64:L18
      755  s2660  op37  br             i32:K199=756
      756  s2662  op204 load           i32:L19  i64:L1  i64:K0=0
      757  s2666  op163 assign         i32:L3  i32:L19
      758  s2669  op44  store          i32:L19  i64:L10  i64:K0=0
      759  s2673  op132 add            i64:L18  i64:L10  i64:K1=1
      760  s2677  op163 assign         i64:L10  i64:L18
      761  s2680  op132 add            i64:L18  i64:L1  i64:K1=1
      762  s2684  op163 assign         i64:L1  i64:L18
      763  s2687  op163 assign         i32:L18  i32:L19
      764  s2690  op22  br_if          i32:L19  i32:K199=756  i32:K200=765
      765  s2694  op163 assign         i64:L1  i64:L4
      766  s2697  op132 add            i64:L18  i64:L4  i64:K1=1
      767  s2701  op163 assign         i64:L4  i64:L18
      768  s2704  op204 load           i32:L18  i64:L1  i64:K0=0
      769  s2708  op22  br_if          i32:L18  i32:K200=765  i32:K210=770
      770  s2712  op235 global.get     i64:L19  i32:K1=1
      771  s2715  op132 add            i64:L19  i64:L19  i64:K202=28
      772  s2719  op163 assign         i64:L10  i64:L19
      773  s2722  op150                i64:L19  i64:L19  i64:K0=0
      774  s2726  op180                i64:L19  i64:L1  i64:K0=0
      775  s2730  op132 add            i64:L18  i64:L1  i64:K10=8
      776  s2734  op132 add            i64:L19  i64:L10  i64:K10=8
      777  s2738  op204 load           i32:L19  i64:L19  i64:K0=0
      778  s2742  op44  store          i32:L19  i64:L18  i64:K0=0
      779  s2746  op132 add            i64:L18  i64:L0  i64:K8=864
      780  s2750  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      781  s2753  op132 add            i64:L18  i64:L0  i64:K3=1120
      782  s2757  op163 assign         i64:L1  i64:L18
      783  s2760  op132 add            i64:L18  i64:L0  i64:K8=864
      784  s2764  op163 assign         i64:L4  i64:L18
      785  s2767  op163 assign         i64:L10  i64:L18
      786  s2770  op37  br             i32:K203=787
      787  s2772  op204 load           i32:L19  i64:L1  i64:K0=0
      788  s2776  op163 assign         i32:L3  i32:L19
      789  s2779  op44  store          i32:L19  i64:L10  i64:K0=0
      790  s2783  op132 add            i64:L18  i64:L10  i64:K1=1
      791  s2787  op163 assign         i64:L10  i64:L18
      792  s2790  op132 add            i64:L18  i64:L1  i64:K1=1
      793  s2794  op163 assign         i64:L1  i64:L18
      794  s2797  op163 assign         i32:L18  i32:L19
      795  s2800  op22  br_if          i32:L19  i32:K203=787  i32:K204=796
      796  s2804  op163 assign         i64:L1  i64:L4
      797  s2807  op132 add            i64:L18  i64:L4  i64:K1=1
      798  s2811  op163 assign         i64:L4  i64:L18
      799  s2814  op204 load           i32:L18  i64:L1  i64:K0=0
      800  s2818  op22  br_if          i32:L18  i32:K204=796  i32:K280=801
      801  s2822  op235 global.get     i64:L19  i32:K1=1
      802  s2825  op132 add            i64:L19  i64:L19  i64:K58=52
      803  s2829  op163 assign         i64:L10  i64:L19
      804  s2832  op150                i64:L19  i64:L19  i64:K0=0
      805  s2836  op180                i64:L19  i64:L1  i64:K0=0
      806  s2840  op132 add            i64:L18  i64:L1  i64:K19=48
      807  s2844  op132 add            i64:L19  i64:L10  i64:K19=48
      808  s2848  op142                i32:L19  i64:L19  i64:K0=0
      809  s2852  op98                 i32:L19  i64:L18  i64:K0=0
      810  s2856  op132 add            i64:L18  i64:L1  i64:K31=40
      811  s2860  op132 add            i64:L19  i64:L10  i64:K31=40
      812  s2864  op150                i64:L19  i64:L19  i64:K0=0
      813  s2868  op180                i64:L19  i64:L18  i64:K0=0
      814  s2872  op132 add            i64:L18  i64:L1  i64:K15=32
      815  s2876  op132 add            i64:L19  i64:L10  i64:K15=32
      816  s2880  op150                i64:L19  i64:L19  i64:K0=0
      817  s2884  op180                i64:L19  i64:L18  i64:K0=0
      818  s2888  op132 add            i64:L18  i64:L1  i64:K21=24
      819  s2892  op132 add            i64:L19  i64:L10  i64:K21=24
      820  s2896  op150                i64:L19  i64:L19  i64:K0=0
      821  s2900  op180                i64:L19  i64:L18  i64:K0=0
      822  s2904  op132 add            i64:L18  i64:L1  i64:K12=16
      823  s2908  op132 add            i64:L19  i64:L10  i64:K12=16
      824  s2912  op150                i64:L19  i64:L19  i64:K0=0
      825  s2916  op180                i64:L19  i64:L18  i64:K0=0
      826  s2920  op132 add            i64:L18  i64:L1  i64:K10=8
      827  s2924  op132 add            i64:L19  i64:L10  i64:K10=8
      828  s2928  op150                i64:L19  i64:L19  i64:K0=0
      829  s2932  op180                i64:L19  i64:L18  i64:K0=0
      830  s2936  op132 add            i64:L18  i64:L0  i64:K20=608
      831  s2940  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K50=144
      832  s2943  op132 add            i64:L18  i64:L0  i64:K17=352
      833  s2947  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K50=144
      834  s2950  op132 add            i64:L18  i64:L0  i64:K7=2144
      835  s2954  op132 add            i64:L19  i64:L0  i64:K20=608
      836  s2958  op4   call           i32:L18  i32:K34=18  i64:L18  i64:L19
      837  s2961  op163 assign         i32:L3  i32:L18
      838  s2964  op132 add            i64:L18  i64:L0  i64:K8=864
      839  s2968  op132 add            i64:L19  i64:L0  i64:K17=352
      840  s2972  op4   call           i32:L18  i32:K34=18  i64:L18  i64:L19
      841  s2975  op163 assign         i32:L2  i32:L18
      842  s2978  op163 assign         i32:L18  i32:L3
      843  s2981  op78                 i32:L3  i32:K0=0  i32*:K205=844  i32*:K209=846
      844  s2986  op163 assign         i32:L18  i32:L2
      845  s2989  op78                 i32:L2  i32:K0=0  i32*:K201=851  i32*:K211=871
      846  s2994  op235 global.get     i64:L18  i32:K1=1
      847  s2997  op132 add            i64:L18  i64:L18  i64:K35=1024
      848  s3001  op150                i64:L19  i64:L0  i64:K207=704
      849  s3005  op98                 i64:L19  i64:L18  i64:K0=0
      850  s3009  op37  br             i32:K205=844
      851  s3011  op132 add            i64:L18  i64:L0  i64:K7=2144
      852  s3015  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      853  s3018  op132 add            i64:L18  i64:L0  i64:K7=2144
      854  s3022  op4   call           i32:L18  i32:K10=8  i64:L18  i32:K25=200
      855  s3025  op132 add            i64:L18  i64:L0  i64:K8=864
      856  s3029  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      857  s3032  op132 add            i64:L18  i64:L0  i64:K8=864
      858  s3036  op4   call           i32:L18  i32:K11=7  i64:L18  i32:K25=200
      859  s3039  op132 add            i64:L18  i64:L0  i64:K20=608
      860  s3043  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      861  s3046  op132 add            i64:L18  i64:L0  i64:K20=608
      862  s3050  op4   call           i32:L18  i32:K9=6  i64:L18  i32:K25=200
      863  s3053  op132 add            i64:L18  i64:L0  i64:K17=352
      864  s3057  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      865  s3060  op132 add            i64:L18  i64:L0  i64:K20=608
      866  s3064  op163 assign         i64:L1  i64:L18
      867  s3067  op132 add            i64:L18  i64:L0  i64:K17=352
      868  s3071  op163 assign         i64:L4  i64:L18
      869  s3074  op163 assign         i64:L10  i64:L18
      870  s3077  op37  br             i32:K198=876
      871  s3079  op235 global.get     i64:L18  i32:K1=1
      872  s3082  op132 add            i64:L18  i64:L18  i64:K76=1028
      873  s3086  op150                i64:L19  i64:L0  i64:K215=448
      874  s3090  op98                 i64:L19  i64:L18  i64:K0=0
      875  s3094  op37  br             i32:K201=851
      876  s3096  op204 load           i32:L19  i64:L1  i64:K0=0
      877  s3100  op163 assign         i32:L3  i32:L19
      878  s3103  op44  store          i32:L19  i64:L10  i64:K0=0
      879  s3107  op132 add            i64:L18  i64:L10  i64:K1=1
      880  s3111  op163 assign         i64:L10  i64:L18
      881  s3114  op132 add            i64:L18  i64:L1  i64:K1=1
      882  s3118  op163 assign         i64:L1  i64:L18
      883  s3121  op163 assign         i32:L18  i32:L19
      884  s3124  op22  br_if          i32:L19  i32:K198=876  i32:K190=885
      885  s3128  op163 assign         i64:L1  i64:L4
      886  s3131  op132 add            i64:L18  i64:L4  i64:K1=1
      887  s3135  op163 assign         i64:L4  i64:L18
      888  s3138  op204 load           i32:L18  i64:L1  i64:K0=0
      889  s3142  op22  br_if          i32:L18  i32:K190=885  i32:K217=890
      890  s3146  op235 global.get     i64:L19  i32:K1=1
      891  s3149  op132 add            i64:L19  i64:L19  i64:K202=28
      892  s3153  op163 assign         i64:L10  i64:L19
      893  s3156  op150                i64:L19  i64:L19  i64:K0=0
      894  s3160  op180                i64:L19  i64:L1  i64:K0=0
      895  s3164  op132 add            i64:L18  i64:L1  i64:K10=8
      896  s3168  op132 add            i64:L19  i64:L10  i64:K10=8
      897  s3172  op204 load           i32:L19  i64:L19  i64:K0=0
      898  s3176  op44  store          i32:L19  i64:L18  i64:K0=0
      899  s3180  op132 add            i64:L18  i64:L0  i64:K60=96
      900  s3184  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      901  s3187  op132 add            i64:L18  i64:L0  i64:K20=608
      902  s3191  op163 assign         i64:L1  i64:L18
      903  s3194  op132 add            i64:L18  i64:L0  i64:K60=96
      904  s3198  op163 assign         i64:L4  i64:L18
      905  s3201  op163 assign         i64:L10  i64:L18
      906  s3204  op37  br             i32:K189=907
      907  s3206  op204 load           i32:L19  i64:L1  i64:K0=0
      908  s3210  op163 assign         i32:L3  i32:L19
      909  s3213  op44  store          i32:L19  i64:L10  i64:K0=0
      910  s3217  op132 add            i64:L18  i64:L10  i64:K1=1
      911  s3221  op163 assign         i64:L10  i64:L18
      912  s3224  op132 add            i64:L18  i64:L1  i64:K1=1
      913  s3228  op163 assign         i64:L1  i64:L18
      914  s3231  op163 assign         i32:L18  i32:L19
      915  s3234  op22  br_if          i32:L19  i32:K189=907  i32:K187=916
      916  s3238  op163 assign         i64:L1  i64:L4
      917  s3241  op132 add            i64:L18  i64:L4  i64:K1=1
      918  s3245  op163 assign         i64:L4  i64:L18
      919  s3248  op204 load           i32:L18  i64:L1  i64:K0=0
      920  s3252  op22  br_if          i32:L18  i32:K187=916  i32:K221=921
      921  s3256  op235 global.get     i64:L19  i32:K1=1
      922  s3259  op163 assign         i64:L4  i64:L19
      923  s3262  op132 add            i64:L19  i64:L19  i64:K58=52
      924  s3266  op163 assign         i64:L10  i64:L19
      925  s3269  op150                i64:L19  i64:L19  i64:K0=0
      926  s3273  op180                i64:L19  i64:L1  i64:K0=0
      927  s3277  op132 add            i64:L18  i64:L1  i64:K19=48
      928  s3281  op132 add            i64:L19  i64:L10  i64:K19=48
      929  s3285  op142                i32:L19  i64:L19  i64:K0=0
      930  s3289  op98                 i32:L19  i64:L18  i64:K0=0
      931  s3293  op132 add            i64:L18  i64:L1  i64:K31=40
      932  s3297  op132 add            i64:L19  i64:L10  i64:K31=40
      933  s3301  op150                i64:L19  i64:L19  i64:K0=0
      934  s3305  op180                i64:L19  i64:L18  i64:K0=0
      935  s3309  op132 add            i64:L18  i64:L1  i64:K15=32
      936  s3313  op132 add            i64:L19  i64:L10  i64:K15=32
      937  s3317  op150                i64:L19  i64:L19  i64:K0=0
      938  s3321  op180                i64:L19  i64:L18  i64:K0=0
      939  s3325  op132 add            i64:L18  i64:L1  i64:K21=24
      940  s3329  op132 add            i64:L19  i64:L10  i64:K21=24
      941  s3333  op150                i64:L19  i64:L19  i64:K0=0
      942  s3337  op180                i64:L19  i64:L18  i64:K0=0
      943  s3341  op132 add            i64:L18  i64:L1  i64:K12=16
      944  s3345  op132 add            i64:L19  i64:L10  i64:K12=16
      945  s3349  op150                i64:L19  i64:L19  i64:K0=0
      946  s3353  op180                i64:L19  i64:L18  i64:K0=0
      947  s3357  op132 add            i64:L18  i64:L1  i64:K10=8
      948  s3361  op132 add            i64:L19  i64:L10  i64:K10=8
      949  s3365  op150                i64:L19  i64:L19  i64:K0=0
      950  s3369  op180                i64:L19  i64:L18  i64:K0=0
      951  s3373  op132 add            i64:L18  i64:L0  i64:K17=352
      952  s3377  op4   call           i64:L18  i32:K45=9  i64:L18
      953  s3380  op163 assign         i64:L1  i64:L18
      954  s3383  op132 add            i64:L18  i64:L0  i64:K60=96
      955  s3387  op4   call           i64:L18  i32:K45=9  i64:L18
      956  s3390  op163 assign         i64:L10  i64:L18
      957  s3393  op163 assign         i32:L3  i32:K0=0
      958  s3396  op132 add            i64:L18  i64:L0  i64:K3=1120
      959  s3400  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K14=512
      960  s3403  op132 add            i64:L18  i64:L0  i64:K51=20
      961  s3407  op98                 i64:L10  i64:L18  i64:K0=0
      962  s3411  op132 add            i64:L18  i64:L0  i64:K12=16
      963  s3415  op98                 i64:L1  i64:L18  i64:K0=0
      964  s3419  op132 add            i64:L19  i64:L0  i64:K8=864
      965  s3423  op180                i64:L19  i64:L0  i64:K10=8
      966  s3427  op132 add            i64:L19  i64:L0  i64:K7=2144
      967  s3431  op180                i64:L19  i64:L0  i64:K0=0
      968  s3435  op132 add            i64:L18  i64:L0  i64:K3=1120
      969  s3439  op132 add            i64:L19  i64:L4  i64:K12=16
      970  s3443  op163 assign         i64:L20  i64:L0
      971  s3446  op4   call           i32:L18  i32:K51=20  i64:L18  i64:K14=512  i64:L19  i64:L0
      972  s3449  op204 load           i32:L18  i64:L0  i64:K3=1120
      973  s3453  op22  br_if          i32:L18  i32:K222=982  i32:K183=974
      974  s3457  op132 add            i64:L18  i64:L0  i64:K3=1120
      975  s3461  op163 assign         i32:L19  i32:L3
      976  s3464  op4   call           void:-  i32:K2=2  i32:K224=2004  i32:K195=2501020  i64:L18  i32:L3
      977  s3467  op235 global.get     i64:L18  i32:K1=1
      978  s3470  op132 add            i64:L18  i64:L18  i64:K42=208
      979  s3474  op142                i32:L18  i64:L18  i64:K0=0
      980  s3478  op163 assign         i32:L3  i32:L18
      981  s3481  op37  br             i32:K128=742
      982  s3483  op132 add            i64:L18  i64:L0  i64:K3=1120
      983  s3487  op163 assign         i64:L1  i64:L18
      984  s3490  op37  br             i32:K182=985
      985  s3492  op132 add            i32:L18  i32:L3  i32:K1=1
      986  s3496  op163 assign         i32:L3  i32:L18
      987  s3499  op204 load           i32:L18  i64:L1  i64:K1=1
      988  s3503  op163 assign         i32:L2  i32:L18
      989  s3506  op132 add            i64:L18  i64:L1  i64:K1=1
      990  s3510  op163 assign         i64:L1  i64:L18
      991  s3513  op163 assign         i32:L18  i32:L2
      992  s3516  op22  br_if          i32:L2  i32:K182=985  i32:K183=974
      993  s3520  op132 add            i64:L18  i64:L0  i64:K77=2400
      994  s3524  op175                i32:K0=0  i64:L18
      995  s3527  op19  return         void:-
      996  s3529  op163 assign         i32:L2  i32:K0=0
      997  s3532  op132 add            i64:L18  i64:L0  i64:K7=2144
      998  s3536  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
      999  s3539  op132 add            i64:L18  i64:L0  i64:K7=2144
     1000  s3543  op4   call           i32:L18  i32:K46=10  i64:L18  i32:K25=200
     1001  s3546  op132 add            i64:L18  i64:L0  i64:K226=880
     1002  s3550  op98                 i32:K0=0  i64:L18  i64:K0=0
     1003  s3554  op180                i64:K0=0  i64:L0  i64:K181=872
     1004  s3558  op180                i64:K0=0  i64:L0  i64:K8=864
     1005  s3562  op163 assign         i32:L7  i32:K9=6
     1006  s3565  op4   call           i64:L18  i32:K43=13  i64:K0=0
     1007  s3568  op201                i32:L18  i64:L18
     1008  s3571  op163 assign         i32:L16  i32:L18
     1009  s3574  op163 assign         i32:L3  i32:L18
     1010  s3577  op37  br             i32:K180=1011
     1011  s3579  op163 assign         i32:L17  i32:L7
     1012  s3582  op132 add            i32:L18  i32:L7  i32:K22=4294967295
     1013  s3586  op163 assign         i32:L7  i32:L18
     1014  s3589  op163 assign         i32:L12  i32:L2
     1015  s3592  op132 add            i32:L18  i32:L2  i32:K1=1
     1016  s3596  op163 assign         i32:L2  i32:L18
     1017  s3599  op106                i32:L18  i32:L3  i32:K4=15
     1018  s3603  op163 assign         i32:L11  i32:L18
     1019  s3606  op192                i32:L18  i32:L3  i32:K6=4
     1020  s3610  op163 assign         i32:L3  i32:L18
     1021  s3613  op163 assign         i32:L18  i32:L11
     1022  s3616  op22  br_if          i32:L11  i32:K180=1011  i32:K229=1023
     1023  s3620  op65                 i32:L18  i32:K11=7  i32:L12
     1024  s3624  op163 assign         i32:L3  i32:L18
     1025  s3627  op16                 i32:L19  i32:L18  i32:K0=0
     1026  s3631  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1027  s3636  op163 assign         i32:L7  i32:L18
     1028  s3639  op132 add            i64:L18  i64:L0  i64:K8=864
     1029  s3643  op163 assign         i64:L1  i64:L18
     1030  s3646  op163 assign         i32:L18  i32:L12
     1031  s3649  op110                i32:L12  i32:K9=6  i32*:K29=1032  i32*:K231=1042
     1032  s3654  op132 add            i32:L18  i32:L7  i32:L2
     1033  s3658  op163 assign         i32:L2  i32:L18
     1034  s3661  op91                 i32:L18  i32:L18  i32:K1=1
     1035  s3665  op163 assign         i32:L11  i32:L18
     1036  s3668  op132 add            i32:L18  i32:L7  i32:L12
     1037  s3672  op202                i32:L18  i32:L18  i32:K2=2
     1038  s3676  op163 assign         i32:L3  i32:L18
     1039  s3679  op163 assign         i32:L18  i32:L7
     1040  s3682  op65                 i32:L19  i32:K0=0  i32:L12
     1041  s3686  op152                i32:L7  i32:L19  i32*:K177=1051  i32*:K233=1053
     1042  s3691  op132 add            i64:L18  i64:L0  i64:K8=864
     1043  s3695  op10                 i64:L19  i32:L3
     1044  s3698  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K19=48  i64:L19
     1045  s3701  op132 add            i64:L18  i64:L0  i64:K8=864
     1046  s3705  op10                 i64:L19  i32:L17
     1047  s3708  op132 add            i64:L18  i64:L18  i64:L19
     1048  s3712  op132 add            i64:L18  i64:L18  i64:K1=1
     1049  s3716  op163 assign         i64:L1  i64:L18
     1050  s3719  op37  br             i32:K29=1032
     1051  s3721  op163 assign         i32:L18  i32:L11
     1052  s3724  op22  br_if          i32:L11  i32:K234=1086  i32:K176=1081
     1053  s3728  op91                 i32:L18  i32:L2  i32:K47=2147483646
     1054  s3732  op163 assign         i32:L7  i32:L18
     1055  s3735  op163 assign         i32:L2  i32:K0=0
     1056  s3738  op37  br             i32:K173=1057
     1057  s3740  op235 global.get     i64:L19  i32:K1=1
     1058  s3743  op132 add            i64:L19  i64:L19  i64:K23=104
     1059  s3747  op163 assign         i64:L10  i64:L19
     1060  s3750  op192                i32:L20  i32:L16  i32:L3
     1061  s3754  op10                 i64:L20  i32:L20
     1062  s3757  op91                 i64:L20  i64:L20  i64:K4=15
     1063  s3761  op132 add            i64:L19  i64:L19  i64:L20
     1064  s3765  op204 load           i32:L19  i64:L19  i64:K0=0
     1065  s3769  op44  store          i32:L19  i64:L1  i64:K0=0
     1066  s3773  op132 add            i32:L21  i32:L3  i32:K48=4294967292
     1067  s3777  op192                i32:L20  i32:L16  i32:L21
     1068  s3781  op10                 i64:L20  i32:L20
     1069  s3784  op91                 i64:L20  i64:L20  i64:K4=15
     1070  s3788  op132 add            i64:L19  i64:L10  i64:L20
     1071  s3792  op204 load           i32:L19  i64:L19  i64:K0=0
     1072  s3796  op44  store          i32:L19  i64:L1  i64:K1=1
     1073  s3800  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1074  s3804  op163 assign         i32:L3  i32:L18
     1075  s3807  op132 add            i64:L18  i64:L1  i64:K2=2
     1076  s3811  op163 assign         i64:L1  i64:L18
     1077  s3814  op132 add            i32:L18  i32:L2  i32:K2=2
     1078  s3818  op163 assign         i32:L2  i32:L18
     1079  s3821  op163 assign         i32:L19  i32:L7
     1080  s3824  op55                 i32:L18  i32:L7  i32*:K173=1057  i32*:K177=1051
     1081  s3829  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1082  s3833  op235 global.get     i64:L18  i32:K1=1
     1083  s3836  op132 add            i64:L18  i64:L18  i64:K14=512
     1084  s3840  op163 assign         i64:L10  i64:L18
     1085  s3843  op37  br             i32:K171=1098
     1086  s3845  op235 global.get     i64:L19  i32:K1=1
     1087  s3848  op132 add            i64:L19  i64:L19  i64:K23=104
     1088  s3852  op163 assign         i32:L21  i32:L3
     1089  s3855  op192                i32:L20  i32:L16  i32:L3
     1090  s3859  op10                 i64:L20  i32:L20
     1091  s3862  op91                 i64:L20  i64:L20  i64:K4=15
     1092  s3866  op132 add            i64:L19  i64:L19  i64:L20
     1093  s3870  op204 load           i32:L19  i64:L19  i64:K0=0
     1094  s3874  op44  store          i32:L19  i64:L1  i64:K0=0
     1095  s3878  op132 add            i64:L18  i64:L1  i64:K1=1
     1096  s3882  op163 assign         i64:L1  i64:L18
     1097  s3885  op37  br             i32:K176=1081
     1098  s3887  op163 assign         i64:L1  i64:L10
     1099  s3890  op132 add            i64:L18  i64:L10  i64:K1=1
     1100  s3894  op163 assign         i64:L10  i64:L18
     1101  s3897  op204 load           i32:L18  i64:L1  i64:K0=0
     1102  s3901  op22  br_if          i32:L18  i32:K171=1098  i32:K238=1103
     1103  s3905  op195                i32:K239=111  i64:L1  i64:K6=4
     1104  s3909  op98                 i32:K240=1819043176  i64:L1  i64:K0=0
     1105  s3913  op235 global.get     i64:L18  i32:K1=1
     1106  s3916  op132 add            i64:L18  i64:L18  i64:K14=512
     1107  s3920  op163 assign         i64:L10  i64:L18
     1108  s3923  op37  br             i32:K169=1109
     1109  s3925  op163 assign         i64:L1  i64:L10
     1110  s3928  op132 add            i64:L18  i64:L10  i64:K1=1
     1111  s3932  op163 assign         i64:L10  i64:L18
     1112  s3935  op204 load           i32:L18  i64:L1  i64:K0=0
     1113  s3939  op22  br_if          i32:L18  i32:K169=1109  i32:K242=1114
     1114  s3943  op132 add            i64:L18  i64:L0  i64:K8=864
     1115  s3947  op163 assign         i64:L10  i64:L18
     1116  s3950  op37  br             i32:K167=1117
     1117  s3952  op204 load           i32:L19  i64:L10  i64:K0=0
     1118  s3956  op163 assign         i32:L3  i32:L19
     1119  s3959  op44  store          i32:L19  i64:L1  i64:K0=0
     1120  s3963  op132 add            i64:L18  i64:L1  i64:K1=1
     1121  s3967  op163 assign         i64:L1  i64:L18
     1122  s3970  op132 add            i64:L18  i64:L10  i64:K1=1
     1123  s3974  op163 assign         i64:L10  i64:L18
     1124  s3977  op163 assign         i32:L18  i32:L19
     1125  s3980  op22  br_if          i32:L19  i32:K167=1117  i32:K244=1126
     1126  s3984  op235 global.get     i64:L18  i32:K1=1
     1127  s3987  op132 add            i64:L18  i64:L18  i64:K14=512
     1128  s3991  op163 assign         i64:L1  i64:L18
     1129  s3994  op4   call           i64:L19  i32:K32=14  i64:L18
     1130  s3997  op201                i32:L19  i64:L19
     1131  s4000  op163 assign         i32:L11  i32:L19
     1132  s4003  op132 add            i32:L19  i32:L19  i32:K12=16
     1133  s4007  op163 assign         i32:L3  i32:L19
     1134  s4010  op83                 i64:L19  i32:L19
     1135  s4013  op4   call           i64:L19  i32:K12=16  i64:L19
     1136  s4016  op163 assign         i64:L10  i64:L19
     1137  s4019  op132 add            i64:L20  i64:L0  i64:K7=2144
     1138  s4023  op163 assign         i32:L21  i32:L11
     1139  s4026  op4   call           void:-  i32:K36=29  i64:L18  i64:L19  i64:L20  i32:L11
     1140  s4029  op163 assign         i32:L2  i32:K0=0
     1141  s4032  op132 add            i64:L18  i64:L0  i64:K3=1120
     1142  s4036  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K35=1024
     1143  s4039  op163 assign         i32:L19  i32:L3
     1144  s4042  op132 add            i64:L20  i64:L0  i64:K3=1120
     1145  s4046  op4   call           i32:L18  i32:K28=30  i64:L10  i32:L3  i64:L20  i32:K35=1024
     1146  s4049  op78                 i32:L18  i32:K1=1  i32*:K165=1147  i32*:K248=1170
     1147  s4054  op4   call           void:-  i32:K38=17  i64:L10
     1148  s4057  op132 add            i64:L18  i64:L0  i64:K8=864
     1149  s4061  op132 add            i64:L18  i64:L18  i64:K12=16
     1150  s4065  op98                 i32:K0=0  i64:L18  i64:K0=0
     1151  s4069  op180                i64:K0=0  i64:L0  i64:K181=872
     1152  s4073  op180                i64:K0=0  i64:L0  i64:K8=864
     1153  s4077  op132 add            i64:L18  i64:L0  i64:K20=608
     1154  s4081  op132 add            i64:L18  i64:L18  i64:K12=16
     1155  s4085  op98                 i32:K0=0  i64:L18  i64:K0=0
     1156  s4089  op180                i64:K0=0  i64:L0  i64:K250=616
     1157  s4093  op180                i64:K0=0  i64:L0  i64:K20=608
     1158  s4097  op132 add            i64:L18  i64:L0  i64:K17=352
     1159  s4101  op132 add            i64:L18  i64:L18  i64:K12=16
     1160  s4105  op98                 i32:K0=0  i64:L18  i64:K0=0
     1161  s4109  op180                i64:K0=0  i64:L0  i64:K251=360
     1162  s4113  op180                i64:K0=0  i64:L0  i64:K17=352
     1163  s4117  op163 assign         i32:L7  i32:K9=6
     1164  s4120  op235 global.get     i64:L18  i32:K1=1
     1165  s4123  op132 add            i64:L18  i64:L18  i64:K35=1024
     1166  s4127  op142                i32:L18  i64:L18  i64:K0=0
     1167  s4131  op163 assign         i32:L16  i32:L18
     1168  s4134  op163 assign         i32:L3  i32:L18
     1169  s4137  op37  br             i32:K163=1189
     1170  s4139  op163 assign         i32:L3  i32:K0=0
     1171  s4142  op204 load           i32:L18  i64:L0  i64:K3=1120
     1172  s4146  op22  br_if          i32:L18  i32:K253=1178  i32:K160=1173
     1173  s4150  op163 assign         i32:L18  i32:L11
     1174  s4153  op132 add            i64:L19  i64:L0  i64:K3=1120
     1175  s4157  op163 assign         i32:L20  i32:L3
     1176  s4160  op4   call           void:-  i32:K2=2  i32:K255=2998  i32:L11  i64:L19  i32:L3
     1177  s4163  op37  br             i32:K165=1147
     1178  s4165  op132 add            i64:L18  i64:L0  i64:K3=1120
     1179  s4169  op163 assign         i64:L1  i64:L18
     1180  s4172  op37  br             i32:K159=1181
     1181  s4174  op132 add            i32:L18  i32:L3  i32:K1=1
     1182  s4178  op163 assign         i32:L3  i32:L18
     1183  s4181  op204 load           i32:L18  i64:L1  i64:K1=1
     1184  s4185  op163 assign         i32:L7  i32:L18
     1185  s4188  op132 add            i64:L18  i64:L1  i64:K1=1
     1186  s4192  op163 assign         i64:L1  i64:L18
     1187  s4195  op163 assign         i32:L18  i32:L7
     1188  s4198  op22  br_if          i32:L7  i32:K159=1181  i32:K160=1173
     1189  s4202  op163 assign         i32:L17  i32:L7
     1190  s4205  op132 add            i32:L18  i32:L7  i32:K22=4294967295
     1191  s4209  op163 assign         i32:L7  i32:L18
     1192  s4212  op163 assign         i32:L12  i32:L2
     1193  s4215  op132 add            i32:L18  i32:L2  i32:K1=1
     1194  s4219  op163 assign         i32:L2  i32:L18
     1195  s4222  op106                i32:L18  i32:L3  i32:K4=15
     1196  s4226  op163 assign         i32:L11  i32:L18
     1197  s4229  op192                i32:L18  i32:L3  i32:K6=4
     1198  s4233  op163 assign         i32:L3  i32:L18
     1199  s4236  op163 assign         i32:L18  i32:L11
     1200  s4239  op22  br_if          i32:L11  i32:K163=1189  i32:K257=1201
     1201  s4243  op65                 i32:L18  i32:K11=7  i32:L12
     1202  s4247  op163 assign         i32:L3  i32:L18
     1203  s4250  op16                 i32:L19  i32:L18  i32:K0=0
     1204  s4254  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1205  s4259  op163 assign         i32:L7  i32:L18
     1206  s4262  op132 add            i64:L18  i64:L0  i64:K8=864
     1207  s4266  op163 assign         i64:L1  i64:L18
     1208  s4269  op163 assign         i32:L18  i32:L12
     1209  s4272  op110                i32:L12  i32:K9=6  i32*:K155=1210  i32*:K259=1220
     1210  s4277  op132 add            i32:L18  i32:L7  i32:L2
     1211  s4281  op163 assign         i32:L2  i32:L18
     1212  s4284  op91                 i32:L18  i32:L18  i32:K1=1
     1213  s4288  op163 assign         i32:L11  i32:L18
     1214  s4291  op132 add            i32:L18  i32:L7  i32:L12
     1215  s4295  op202                i32:L18  i32:L18  i32:K2=2
     1216  s4299  op163 assign         i32:L3  i32:L18
     1217  s4302  op163 assign         i32:L18  i32:L7
     1218  s4305  op65                 i32:L19  i32:K0=0  i32:L12
     1219  s4309  op152                i32:L7  i32:L19  i32*:K153=1229  i32*:K261=1231
     1220  s4314  op132 add            i64:L18  i64:L0  i64:K8=864
     1221  s4318  op10                 i64:L19  i32:L3
     1222  s4321  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K19=48  i64:L19
     1223  s4324  op132 add            i64:L18  i64:L0  i64:K8=864
     1224  s4328  op10                 i64:L19  i32:L17
     1225  s4331  op132 add            i64:L18  i64:L18  i64:L19
     1226  s4335  op132 add            i64:L18  i64:L18  i64:K1=1
     1227  s4339  op163 assign         i64:L1  i64:L18
     1228  s4342  op37  br             i32:K155=1210
     1229  s4344  op163 assign         i32:L18  i32:L11
     1230  s4347  op22  br_if          i32:L11  i32:K262=1268  i32:K151=1259
     1231  s4351  op91                 i32:L18  i32:L2  i32:K47=2147483646
     1232  s4355  op163 assign         i32:L7  i32:L18
     1233  s4358  op163 assign         i32:L2  i32:K0=0
     1234  s4361  op37  br             i32:K149=1235
     1235  s4363  op235 global.get     i64:L19  i32:K1=1
     1236  s4366  op132 add            i64:L19  i64:L19  i64:K23=104
     1237  s4370  op163 assign         i64:L10  i64:L19
     1238  s4373  op192                i32:L20  i32:L16  i32:L3
     1239  s4377  op10                 i64:L20  i32:L20
     1240  s4380  op91                 i64:L20  i64:L20  i64:K4=15
     1241  s4384  op132 add            i64:L19  i64:L19  i64:L20
     1242  s4388  op204 load           i32:L19  i64:L19  i64:K0=0
     1243  s4392  op44  store          i32:L19  i64:L1  i64:K0=0
     1244  s4396  op132 add            i32:L21  i32:L3  i32:K48=4294967292
     1245  s4400  op192                i32:L20  i32:L16  i32:L21
     1246  s4404  op10                 i64:L20  i32:L20
     1247  s4407  op91                 i64:L20  i64:L20  i64:K4=15
     1248  s4411  op132 add            i64:L19  i64:L10  i64:L20
     1249  s4415  op204 load           i32:L19  i64:L19  i64:K0=0
     1250  s4419  op44  store          i32:L19  i64:L1  i64:K1=1
     1251  s4423  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1252  s4427  op163 assign         i32:L3  i32:L18
     1253  s4430  op132 add            i64:L18  i64:L1  i64:K2=2
     1254  s4434  op163 assign         i64:L1  i64:L18
     1255  s4437  op132 add            i32:L18  i32:L2  i32:K2=2
     1256  s4441  op163 assign         i32:L2  i32:L18
     1257  s4444  op163 assign         i32:L19  i32:L7
     1258  s4447  op55                 i32:L18  i32:L7  i32*:K149=1235  i32*:K153=1229
     1259  s4452  op163 assign         i32:L2  i32:K0=0
     1260  s4455  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1261  s4459  op163 assign         i32:L7  i32:K9=6
     1262  s4462  op235 global.get     i64:L18  i32:K1=1
     1263  s4465  op132 add            i64:L18  i64:L18  i64:K76=1028
     1264  s4469  op142                i32:L18  i64:L18  i64:K0=0
     1265  s4473  op163 assign         i32:L16  i32:L18
     1266  s4476  op163 assign         i32:L3  i32:L18
     1267  s4479  op37  br             i32:K148=1280
     1268  s4481  op235 global.get     i64:L19  i32:K1=1
     1269  s4484  op132 add            i64:L19  i64:L19  i64:K23=104
     1270  s4488  op163 assign         i32:L21  i32:L3
     1271  s4491  op192                i32:L20  i32:L16  i32:L3
     1272  s4495  op10                 i64:L20  i32:L20
     1273  s4498  op91                 i64:L20  i64:L20  i64:K4=15
     1274  s4502  op132 add            i64:L19  i64:L19  i64:L20
     1275  s4506  op204 load           i32:L19  i64:L19  i64:K0=0
     1276  s4510  op44  store          i32:L19  i64:L1  i64:K0=0
     1277  s4514  op132 add            i64:L18  i64:L1  i64:K1=1
     1278  s4518  op163 assign         i64:L1  i64:L18
     1279  s4521  op37  br             i32:K151=1259
     1280  s4523  op163 assign         i32:L17  i32:L7
     1281  s4526  op132 add            i32:L18  i32:L7  i32:K22=4294967295
     1282  s4530  op163 assign         i32:L7  i32:L18
     1283  s4533  op163 assign         i32:L12  i32:L2
     1284  s4536  op132 add            i32:L18  i32:L2  i32:K1=1
     1285  s4540  op163 assign         i32:L2  i32:L18
     1286  s4543  op106                i32:L18  i32:L3  i32:K4=15
     1287  s4547  op163 assign         i32:L11  i32:L18
     1288  s4550  op192                i32:L18  i32:L3  i32:K6=4
     1289  s4554  op163 assign         i32:L3  i32:L18
     1290  s4557  op163 assign         i32:L18  i32:L11
     1291  s4560  op22  br_if          i32:L11  i32:K148=1280  i32:K266=1292
     1292  s4564  op65                 i32:L18  i32:K11=7  i32:L12
     1293  s4568  op163 assign         i32:L3  i32:L18
     1294  s4571  op16                 i32:L19  i32:L18  i32:K0=0
     1295  s4575  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1296  s4580  op163 assign         i32:L7  i32:L18
     1297  s4583  op132 add            i64:L18  i64:L0  i64:K20=608
     1298  s4587  op163 assign         i64:L1  i64:L18
     1299  s4590  op163 assign         i32:L18  i32:L12
     1300  s4593  op110                i32:L12  i32:K9=6  i32*:K145=1301  i32*:K268=1311
     1301  s4598  op132 add            i32:L18  i32:L7  i32:L2
     1302  s4602  op163 assign         i32:L2  i32:L18
     1303  s4605  op91                 i32:L18  i32:L18  i32:K1=1
     1304  s4609  op163 assign         i32:L11  i32:L18
     1305  s4612  op132 add            i32:L18  i32:L7  i32:L12
     1306  s4616  op202                i32:L18  i32:L18  i32:K2=2
     1307  s4620  op163 assign         i32:L3  i32:L18
     1308  s4623  op163 assign         i32:L18  i32:L7
     1309  s4626  op65                 i32:L19  i32:K0=0  i32:L12
     1310  s4630  op152                i32:L7  i32:L19  i32*:K144=1320  i32*:K270=1322
     1311  s4635  op132 add            i64:L18  i64:L0  i64:K20=608
     1312  s4639  op10                 i64:L19  i32:L3
     1313  s4642  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K19=48  i64:L19
     1314  s4645  op132 add            i64:L18  i64:L0  i64:K20=608
     1315  s4649  op10                 i64:L19  i32:L17
     1316  s4652  op132 add            i64:L18  i64:L18  i64:L19
     1317  s4656  op132 add            i64:L18  i64:L18  i64:K1=1
     1318  s4660  op163 assign         i64:L1  i64:L18
     1319  s4663  op37  br             i32:K145=1301
     1320  s4665  op163 assign         i32:L18  i32:L11
     1321  s4668  op22  br_if          i32:L11  i32:K271=1359  i32:K143=1350
     1322  s4672  op91                 i32:L18  i32:L2  i32:K47=2147483646
     1323  s4676  op163 assign         i32:L7  i32:L18
     1324  s4679  op163 assign         i32:L2  i32:K0=0
     1325  s4682  op37  br             i32:K142=1326
     1326  s4684  op235 global.get     i64:L19  i32:K1=1
     1327  s4687  op132 add            i64:L19  i64:L19  i64:K23=104
     1328  s4691  op163 assign         i64:L10  i64:L19
     1329  s4694  op192                i32:L20  i32:L16  i32:L3
     1330  s4698  op10                 i64:L20  i32:L20
     1331  s4701  op91                 i64:L20  i64:L20  i64:K4=15
     1332  s4705  op132 add            i64:L19  i64:L19  i64:L20
     1333  s4709  op204 load           i32:L19  i64:L19  i64:K0=0
     1334  s4713  op44  store          i32:L19  i64:L1  i64:K0=0
     1335  s4717  op132 add            i32:L21  i32:L3  i32:K48=4294967292
     1336  s4721  op192                i32:L20  i32:L16  i32:L21
     1337  s4725  op10                 i64:L20  i32:L20
     1338  s4728  op91                 i64:L20  i64:L20  i64:K4=15
     1339  s4732  op132 add            i64:L19  i64:L10  i64:L20
     1340  s4736  op204 load           i32:L19  i64:L19  i64:K0=0
     1341  s4740  op44  store          i32:L19  i64:L1  i64:K1=1
     1342  s4744  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1343  s4748  op163 assign         i32:L3  i32:L18
     1344  s4751  op132 add            i64:L18  i64:L1  i64:K2=2
     1345  s4755  op163 assign         i64:L1  i64:L18
     1346  s4758  op132 add            i32:L18  i32:L2  i32:K2=2
     1347  s4762  op163 assign         i32:L2  i32:L18
     1348  s4765  op163 assign         i32:L19  i32:L7
     1349  s4768  op55                 i32:L18  i32:L7  i32*:K142=1326  i32*:K144=1320
     1350  s4773  op163 assign         i32:L2  i32:K0=0
     1351  s4776  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1352  s4780  op163 assign         i32:L7  i32:K9=6
     1353  s4783  op235 global.get     i64:L18  i32:K1=1
     1354  s4786  op132 add            i64:L18  i64:L18  i64:K132=216
     1355  s4790  op142                i32:L18  i64:L18  i64:K0=0
     1356  s4794  op163 assign         i32:L16  i32:L18
     1357  s4797  op163 assign         i32:L3  i32:L18
     1358  s4800  op37  br             i32:K138=1371
     1359  s4802  op235 global.get     i64:L19  i32:K1=1
     1360  s4805  op132 add            i64:L19  i64:L19  i64:K23=104
     1361  s4809  op163 assign         i32:L21  i32:L3
     1362  s4812  op192                i32:L20  i32:L16  i32:L3
     1363  s4816  op10                 i64:L20  i32:L20
     1364  s4819  op91                 i64:L20  i64:L20  i64:K4=15
     1365  s4823  op132 add            i64:L19  i64:L19  i64:L20
     1366  s4827  op204 load           i32:L19  i64:L19  i64:K0=0
     1367  s4831  op44  store          i32:L19  i64:L1  i64:K0=0
     1368  s4835  op132 add            i64:L18  i64:L1  i64:K1=1
     1369  s4839  op163 assign         i64:L1  i64:L18
     1370  s4842  op37  br             i32:K143=1350
     1371  s4844  op163 assign         i32:L17  i32:L7
     1372  s4847  op132 add            i32:L18  i32:L7  i32:K22=4294967295
     1373  s4851  op163 assign         i32:L7  i32:L18
     1374  s4854  op163 assign         i32:L12  i32:L2
     1375  s4857  op132 add            i32:L18  i32:L2  i32:K1=1
     1376  s4861  op163 assign         i32:L2  i32:L18
     1377  s4864  op106                i32:L18  i32:L3  i32:K4=15
     1378  s4868  op163 assign         i32:L11  i32:L18
     1379  s4871  op192                i32:L18  i32:L3  i32:K6=4
     1380  s4875  op163 assign         i32:L3  i32:L18
     1381  s4878  op163 assign         i32:L18  i32:L11
     1382  s4881  op22  br_if          i32:L11  i32:K138=1371  i32:K275=1383
     1383  s4885  op65                 i32:L18  i32:K11=7  i32:L12
     1384  s4889  op163 assign         i32:L3  i32:L18
     1385  s4892  op16                 i32:L19  i32:L18  i32:K0=0
     1386  s4896  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1387  s4901  op163 assign         i32:L7  i32:L18
     1388  s4904  op132 add            i64:L18  i64:L0  i64:K17=352
     1389  s4908  op163 assign         i64:L1  i64:L18
     1390  s4911  op163 assign         i32:L18  i32:L12
     1391  s4914  op110                i32:L12  i32:K9=6  i32*:K137=1392  i32*:K277=1402
     1392  s4919  op132 add            i32:L18  i32:L7  i32:L2
     1393  s4923  op163 assign         i32:L2  i32:L18
     1394  s4926  op91                 i32:L18  i32:L18  i32:K1=1
     1395  s4930  op163 assign         i32:L11  i32:L18
     1396  s4933  op132 add            i32:L18  i32:L7  i32:L12
     1397  s4937  op202                i32:L18  i32:L18  i32:K2=2
     1398  s4941  op163 assign         i32:L3  i32:L18
     1399  s4944  op163 assign         i32:L18  i32:L7
     1400  s4947  op65                 i32:L19  i32:K0=0  i32:L12
     1401  s4951  op152                i32:L7  i32:L19  i32*:K136=1411  i32*:K279=1413
     1402  s4956  op132 add            i64:L18  i64:L0  i64:K17=352
     1403  s4960  op10                 i64:L19  i32:L3
     1404  s4963  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K19=48  i64:L19
     1405  s4966  op132 add            i64:L18  i64:L0  i64:K17=352
     1406  s4970  op10                 i64:L19  i32:L17
     1407  s4973  op132 add            i64:L18  i64:L18  i64:L19
     1408  s4977  op132 add            i64:L18  i64:L18  i64:K1=1
     1409  s4981  op163 assign         i64:L1  i64:L18
     1410  s4984  op37  br             i32:K137=1392
     1411  s4986  op163 assign         i32:L18  i32:L11
     1412  s4989  op22  br_if          i32:L11  i32:K351=1450  i32:K134=1441
     1413  s4993  op91                 i32:L18  i32:L2  i32:K47=2147483646
     1414  s4997  op163 assign         i32:L7  i32:L18
     1415  s5000  op163 assign         i32:L2  i32:K0=0
     1416  s5003  op37  br             i32:K133=1417
     1417  s5005  op235 global.get     i64:L19  i32:K1=1
     1418  s5008  op132 add            i64:L19  i64:L19  i64:K23=104
     1419  s5012  op163 assign         i64:L10  i64:L19
     1420  s5015  op192                i32:L20  i32:L16  i32:L3
     1421  s5019  op10                 i64:L20  i32:L20
     1422  s5022  op91                 i64:L20  i64:L20  i64:K4=15
     1423  s5026  op132 add            i64:L19  i64:L19  i64:L20
     1424  s5030  op204 load           i32:L19  i64:L19  i64:K0=0
     1425  s5034  op44  store          i32:L19  i64:L1  i64:K0=0
     1426  s5038  op132 add            i32:L21  i32:L3  i32:K48=4294967292
     1427  s5042  op192                i32:L20  i32:L16  i32:L21
     1428  s5046  op10                 i64:L20  i32:L20
     1429  s5049  op91                 i64:L20  i64:L20  i64:K4=15
     1430  s5053  op132 add            i64:L19  i64:L10  i64:L20
     1431  s5057  op204 load           i32:L19  i64:L19  i64:K0=0
     1432  s5061  op44  store          i32:L19  i64:L1  i64:K1=1
     1433  s5065  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1434  s5069  op163 assign         i32:L3  i32:L18
     1435  s5072  op132 add            i64:L18  i64:L1  i64:K2=2
     1436  s5076  op163 assign         i64:L1  i64:L18
     1437  s5079  op132 add            i32:L18  i32:L2  i32:K2=2
     1438  s5083  op163 assign         i32:L2  i32:L18
     1439  s5086  op163 assign         i32:L19  i32:L7
     1440  s5089  op55                 i32:L18  i32:L7  i32*:K133=1417  i32*:K136=1411
     1441  s5094  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1442  s5098  op132 add            i64:L18  i64:L0  i64:K7=2144
     1443  s5102  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K16=256
     1444  s5105  op132 add            i64:L18  i64:L0  i64:K8=864
     1445  s5109  op163 assign         i64:L1  i64:L18
     1446  s5112  op132 add            i64:L18  i64:L0  i64:K7=2144
     1447  s5116  op163 assign         i64:L4  i64:L18
     1448  s5119  op163 assign         i64:L10  i64:L18
     1449  s5122  op37  br             i32:K130=1462
     1450  s5124  op235 global.get     i64:L19  i32:K1=1
     1451  s5127  op132 add            i64:L19  i64:L19  i64:K23=104
     1452  s5131  op163 assign         i32:L21  i32:L3
     1453  s5134  op192                i32:L20  i32:L16  i32:L3
     1454  s5138  op10                 i64:L20  i32:L20
     1455  s5141  op91                 i64:L20  i64:L20  i64:K4=15
     1456  s5145  op132 add            i64:L19  i64:L19  i64:L20
     1457  s5149  op204 load           i32:L19  i64:L19  i64:K0=0
     1458  s5153  op44  store          i32:L19  i64:L1  i64:K0=0
     1459  s5157  op132 add            i64:L18  i64:L1  i64:K1=1
     1460  s5161  op163 assign         i64:L1  i64:L18
     1461  s5164  op37  br             i32:K134=1441
     1462  s5166  op204 load           i32:L19  i64:L1  i64:K0=0
     1463  s5170  op163 assign         i32:L3  i32:L19
     1464  s5173  op44  store          i32:L19  i64:L10  i64:K0=0
     1465  s5177  op132 add            i64:L18  i64:L10  i64:K1=1
     1466  s5181  op163 assign         i64:L10  i64:L18
     1467  s5184  op132 add            i64:L18  i64:L1  i64:K1=1
     1468  s5188  op163 assign         i64:L1  i64:L18
     1469  s5191  op163 assign         i32:L18  i32:L19
     1470  s5194  op22  br_if          i32:L19  i32:K130=1462  i32:K129=1471
     1471  s5198  op163 assign         i64:L1  i64:L4
     1472  s5201  op132 add            i64:L18  i64:L4  i64:K1=1
     1473  s5205  op163 assign         i64:L4  i64:L18
     1474  s5208  op204 load           i32:L18  i64:L1  i64:K0=0
     1475  s5212  op22  br_if          i32:L18  i32:K129=1471  i32:K285=1476
     1476  s5216  op235 global.get     i64:L19  i32:K1=1
     1477  s5219  op132 add            i64:L19  i64:L19  i64:K64=46
     1478  s5223  op163 assign         i64:L10  i64:L19
     1479  s5226  op142                i32:L19  i64:L19  i64:K0=0
     1480  s5230  op98                 i32:L19  i64:L1  i64:K0=0
     1481  s5234  op132 add            i64:L18  i64:L1  i64:K6=4
     1482  s5238  op132 add            i64:L19  i64:L10  i64:K6=4
     1483  s5242  op172                i32:L19  i64:L19  i64:K0=0
     1484  s5246  op195                i32:L19  i64:L18  i64:K0=0
     1485  s5250  op132 add            i64:L18  i64:L0  i64:K7=2144
     1486  s5254  op163 assign         i64:L10  i64:L18
     1487  s5257  op37  br             i32:K126=1488
     1488  s5259  op163 assign         i64:L1  i64:L10
     1489  s5262  op132 add            i64:L18  i64:L10  i64:K1=1
     1490  s5266  op163 assign         i64:L10  i64:L18
     1491  s5269  op204 load           i32:L18  i64:L1  i64:K0=0
     1492  s5273  op22  br_if          i32:L18  i32:K126=1488  i32:K288=1493
     1493  s5277  op132 add            i64:L18  i64:L0  i64:K20=608
     1494  s5281  op163 assign         i64:L10  i64:L18
     1495  s5284  op37  br             i32:K125=1496
     1496  s5286  op204 load           i32:L19  i64:L10  i64:K0=0
     1497  s5290  op163 assign         i32:L3  i32:L19
     1498  s5293  op44  store          i32:L19  i64:L1  i64:K0=0
     1499  s5297  op132 add            i64:L18  i64:L1  i64:K1=1
     1500  s5301  op163 assign         i64:L1  i64:L18
     1501  s5304  op132 add            i64:L18  i64:L10  i64:K1=1
     1502  s5308  op163 assign         i64:L10  i64:L18
     1503  s5311  op163 assign         i32:L18  i32:L19
     1504  s5314  op22  br_if          i32:L19  i32:K125=1496  i32:K290=1505
     1505  s5318  op132 add            i64:L18  i64:L0  i64:K7=2144
     1506  s5322  op163 assign         i64:L10  i64:L18
     1507  s5325  op37  br             i32:K124=1508
     1508  s5327  op163 assign         i64:L1  i64:L10
     1509  s5330  op132 add            i64:L18  i64:L10  i64:K1=1
     1510  s5334  op163 assign         i64:L10  i64:L18
     1511  s5337  op204 load           i32:L18  i64:L1  i64:K0=0
     1512  s5341  op22  br_if          i32:L18  i32:K124=1508  i32:K292=1513
     1513  s5345  op235 global.get     i64:L19  i32:K1=1
     1514  s5348  op132 add            i64:L19  i64:L19  i64:K64=46
     1515  s5352  op163 assign         i64:L10  i64:L19
     1516  s5355  op142                i32:L19  i64:L19  i64:K0=0
     1517  s5359  op98                 i32:L19  i64:L1  i64:K0=0
     1518  s5363  op132 add            i64:L18  i64:L1  i64:K6=4
     1519  s5367  op132 add            i64:L19  i64:L10  i64:K6=4
     1520  s5371  op172                i32:L19  i64:L19  i64:K0=0
     1521  s5375  op195                i32:L19  i64:L18  i64:K0=0
     1522  s5379  op132 add            i64:L18  i64:L0  i64:K7=2144
     1523  s5383  op163 assign         i64:L10  i64:L18
     1524  s5386  op37  br             i32:K123=1525
     1525  s5388  op163 assign         i64:L1  i64:L10
     1526  s5391  op132 add            i64:L18  i64:L10  i64:K1=1
     1527  s5395  op163 assign         i64:L10  i64:L18
     1528  s5398  op204 load           i32:L18  i64:L1  i64:K0=0
     1529  s5402  op22  br_if          i32:L18  i32:K123=1525  i32:K294=1530
     1530  s5406  op132 add            i64:L18  i64:L0  i64:K17=352
     1531  s5410  op163 assign         i64:L10  i64:L18
     1532  s5413  op37  br             i32:K122=1533
     1533  s5415  op204 load           i32:L19  i64:L10  i64:K0=0
     1534  s5419  op163 assign         i32:L3  i32:L19
     1535  s5422  op44  store          i32:L19  i64:L1  i64:K0=0
     1536  s5426  op132 add            i64:L18  i64:L1  i64:K1=1
     1537  s5430  op163 assign         i64:L1  i64:L18
     1538  s5433  op132 add            i64:L18  i64:L10  i64:K1=1
     1539  s5437  op163 assign         i64:L10  i64:L18
     1540  s5440  op163 assign         i32:L18  i32:L19
     1541  s5443  op22  br_if          i32:L19  i32:K122=1533  i32:K296=1542
     1542  s5447  op4   call           i64:L18  i32:K43=13  i64:K0=0
     1543  s5450  op201                i32:L18  i64:L18
     1544  s5453  op4   call           void:-  i32:K297=19  i32:L18
     1545  s5456  op235 global.get     i64:L18  i32:K1=1
     1546  s5459  op163 assign         i64:L1  i64:L18
     1547  s5462  op132 add            i64:L18  i64:L0  i64:K7=2144
     1548  s5466  op132 add            i64:L19  i64:L0  i64:K7=2144
     1549  s5470  op4   call           i64:L19  i32:K32=14  i64:L19
     1550  s5473  op201                i32:L19  i64:L19
     1551  s5476  op163 assign         i32:L7  i32:L19
     1552  s5479  op132 add            i32:L19  i32:L19  i32:K12=16
     1553  s5483  op163 assign         i32:L2  i32:L19
     1554  s5486  op83                 i64:L19  i32:L19
     1555  s5489  op4   call           i64:L19  i32:K12=16  i64:L19
     1556  s5492  op163 assign         i64:L10  i64:L19
     1557  s5495  op132 add            i64:L20  i64:L1  i64:K147=240
     1558  s5499  op163 assign         i32:L21  i32:L7
     1559  s5502  op4   call           void:-  i32:K36=29  i64:L18  i64:L19  i64:L20  i32:L7
     1560  s5505  op163 assign         i32:L3  i32:K0=0
     1561  s5508  op132 add            i64:L18  i64:L0  i64:K3=1120
     1562  s5512  op4   call           i64:L18  i32:K5=23  i64:L18  i32:K0=0  i64:K14=512
     1563  s5515  op163 assign         i32:L19  i32:L2
     1564  s5518  op132 add            i64:L20  i64:L0  i64:K3=1120
     1565  s5522  op4   call           i32:L18  i32:K28=30  i64:L10  i32:L2  i64:L20  i32:K14=512
     1566  s5525  op204 load           i32:L18  i64:L0  i64:K3=1120
     1567  s5529  op22  br_if          i32:L18  i32:K298=1574  i32:K121=1568
     1568  s5533  op132 add            i64:L19  i64:L0  i64:K3=1120
     1569  s5537  op163 assign         i32:L20  i32:L3
     1570  s5540  op4   call           void:-  i32:K2=2  i32:K300=2999  i32:L7  i64:L19  i32:L3
     1571  s5543  op163 assign         i64:L18  i64:L10
     1572  s5546  op4   call           void:-  i32:K38=17  i64:L10
     1573  s5549  op37  br             i32:K197=993
     1574  s5551  op132 add            i64:L18  i64:L0  i64:K3=1120
     1575  s5555  op163 assign         i64:L1  i64:L18
     1576  s5558  op37  br             i32:K120=1577
     1577  s5560  op132 add            i32:L18  i32:L3  i32:K1=1
     1578  s5564  op163 assign         i32:L3  i32:L18
     1579  s5567  op204 load           i32:L18  i64:L1  i64:K1=1
     1580  s5571  op163 assign         i32:L2  i32:L18
     1581  s5574  op132 add            i64:L18  i64:L1  i64:K1=1
     1582  s5578  op163 assign         i64:L1  i64:L18
     1583  s5581  op163 assign         i32:L18  i32:L2
     1584  s5584  op22  br_if          i32:L2  i32:K120=1577  i32:K121=1568
```
