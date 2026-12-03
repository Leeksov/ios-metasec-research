# navi_pbc_1044 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_1044` |
| local index | 3 |
| wasm function index | 23  (after 20 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,793 bytes |
| record XOR key | 0xFC (shared by all sections) |

## Frame and locals

- locals: 34 in 4 groups — 15×i32, 0×i64, 19×i32, 0×i64
- frame: **5822 slots** (46576 bytes), from replaying `sub_31AC164`
- instructions: **1648**
- index-stream entries: 1648  (of which **0 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 33

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 526 | 31.9% | 24 | assign |
| `op132` | 400 | 24.3% | 32 | add |
| `op204` | 100 | 6.1% | 32 | load |
| `op22` | 84 | 5.1% | 32 | br_if |
| `op37` | 77 | 4.7% | 16 | br |
| `op4` | 68 | 4.1% | 24 | call |
| `op44` | 43 | 2.6% | 32 | store |
| `op235` | 41 | 2.5% | 24 | global.get |
| `op180` | 39 | 2.4% | 32 |  |
| `op55` | 39 | 2.4% | 40 |  |
| `op10` | 31 | 1.9% | 24 |  |
| `op91` | 30 | 1.8% | 32 |  |
| `op142` | 27 | 1.6% | 32 |  |
| `op192` | 24 | 1.5% | 32 |  |
| `op98` | 19 | 1.2% | 32 |  |
| `op150` | 16 | 1.0% | 32 |  |
| `op65` | 13 | 0.8% | 32 |  |
| `op21` | 8 | 0.5% | 32 |  |
| `op195` | 8 | 0.5% | 32 |  |
| `op202` | 8 | 0.5% | 32 |  |
| `op152` | 7 | 0.4% | 40 |  |
| `op106` | 6 | 0.4% | 32 |  |
| `op70` | 6 | 0.4% | 40 |  |
| `op16` | 6 | 0.4% | 32 |  |
| `op110` | 6 | 0.4% | 40 |  |
| `op201` | 4 | 0.2% | 24 |  |
| `op172` | 3 | 0.2% | 32 |  |
| `op83` | 2 | 0.1% | 24 |  |
| `op158` | 2 | 0.1% | 40 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op187` | 1 | 0.1% | 24 |  |
| `op78` | 1 | 0.1% | 40 |  |
| `op19` | 1 | 0.1% | 16 | return |

## Calls

68 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 35 | s119 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 37 | s125 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 96 | s339 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 98 | s346 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 15, 39 |
| 100 | s353 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 102 | s360 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 15, 39 |
| 104 | s367 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 27 |
| 118 | s420 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 15, 27, 16, 17 |
| 144 | s516 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 365, 364, 15, 7 |
| 165 | s587 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 27 |
| 168 | s597 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 15, 39 |
| 169 | s600 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 174 | s617 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 360, 359, 15, 11 |
| 182 | s641 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 396 | s1412 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 399 | s1422 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 402 | s1433 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 404 | s1440 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 410 | s1461 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 27 |
| 422 | s1505 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 15, 27, 16, 0 |
| 476 | s1694 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 280, 278, 15, 3 |
| 498 | s1768 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 55, 0, 0, 15, 39 |
| 500 | s1775 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 530 | s1881 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 582 | s2074 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 54 |
| 584 | s2081 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 54 |
| 587 | s2092 | `op4` | i32 | `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 154, 15, 16, 0, 0, 0, 0, 0 |
| 590 | s2103 | `op4` | i32 | `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 154, 15, 16, 0, 0, 0, 0, 0 |
| 598 | s2134 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 600 | s2141 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 158, 0, 0, 15, 39 |
| 602 | s2148 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 604 | s2155 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 11, 0, 0, 15, 39 |
| 606 | s2162 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 608 | s2169 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 55, 0, 0, 15, 39 |
| 610 | s2176 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 641 | s2286 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 697 | s2496 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 58, 15, 7, 16, 7 |
| 702 | s2515 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 58, 15, 7, 16, 7 |
| 752 | s2695 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 841 | s3009 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 880 | s3148 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 27 |
| 1000 | s3563 | `op4` | void | `func24` | `(i32, i64, i64, i64, i64) -> void` | 9, 15, 17, 0, 0 |
| 1022 | s3635 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 1024 | s3642 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 15, 39 |
| 1030 | s3664 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1068 | s3797 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 1153 | s4093 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 15 |
| 1159 | s4112 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 16 |
| 1163 | s4125 | `op4` | void | `func25` | `(i64, i64, i64, i32) -> void` | 15, 16, 17, 11 |
| 1166 | s4135 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 48 |
| 1169 | s4145 | `op4` | i32 | `func26` | `(i64, i32, i64, i32) -> i32` | 10, 3, 17, 48 |
| 1171 | s4153 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1200 | s4259 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 249, 11, 16, 3 |
| 1246 | s4420 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 1337 | s4741 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 1428 | s5062 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 22, 16 |
| 1467 | s5201 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 21 |
| 1605 | s5681 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1607 | s5687 | `op4` | void | `env.srand` | `(i32) -> void` | 15 |
| 1612 | s5704 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 16 |
| 1618 | s5723 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 16 |
| 1622 | s5736 | `op4` | void | `func25` | `(i64, i64, i64, i32) -> void` | 15, 16, 17, 7 |
| 1625 | s5746 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 27 |
| 1628 | s5756 | `op4` | i32 | `func26` | `(i64, i32, i64, i32) -> i32` | 10, 2, 17, 27 |
| 1633 | s5774 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 299, 7, 16, 3 |
| 1635 | s5780 | `op4` | void | `env.free` | `(i64) -> void` | 10 |

Callees, by frequency: `env.memset`×27, `func24`×7, `env.testFun7`×5, `env.testFun54`×3, `env.time`×3, `env.testFun53`×2, `env.testFun55`×2, `env.snprintf`×2, `env.testFun5`×2, `env.deadFun48`×2, `env.strlen`×2, `env.malloc`×2, `func25`×2, `func26`×2, `env.free`×2, `env.testFun36`×1, `env.testFun3`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [1019]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L15  i32:K0=0
        1  s3     op65                 i64:L15  i64:L15  i64:K210=2480
        2  s7     op163 assign         i64:L0  i64:L15
        3  s10    op175                i32:K0=0  i64:L15
        4  s13    op235 global.get     i64:L15  i32:K1=1
        5  s16    op132 add            i64:L15  i64:L15  i64:K47=208
        6  s20    op163 assign         i64:L1  i64:L15
        7  s23    op142                i32:L16  i64:L15  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L16
        9  s30    op132 add            i32:L16  i32:L16  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L16
       11  s37    op98                 i32:L16  i64:L15  i64:K0=0
       12  s41    op163 assign         i32:L15  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K29=14  i32:K15=16
       14  s48    op163 assign         i32:L15  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K208=161  i32*:K375=163
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L15  i32:K2=2  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L15
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L15  i32:K5=4
       22  s74    op163 assign         i32:L7  i32:L15
       23  s77    op22  br_if          i32:L15  i32:K189=35  i32:K17=24
       24  s81    op235 global.get     i64:L15  i32:K1=1
       25  s84    op163 assign         i64:L1  i64:L15
       26  s87    op132 add            i64:L15  i64:L15  i64:K184=232
       27  s91    op180                i64:L6  i64:L15  i64:K0=0
       28  s95    op132 add            i64:L15  i64:L1  i64:K373=224
       29  s99    op163 assign         i64:L16  i64:L5
       30  s102   op180                i64:L5  i64:L15  i64:K0=0
       31  s106   op163 assign         i32:L3  i32:K0=0
       32  s109   op163 assign         i32:L2  i32:K0=0
       33  s112   op163 assign         i64:L15  i64:L5
       34  s115   op22  br_if          i64:L5  i32:K372=74  i32:K82=72
       35  s119   op4   call           i64:L15  i32:K2=2  i32:L2
       36  s122   op163 assign         i64:L6  i64:L15
       37  s125   op4   call           i64:L15  i32:K11=3  i32:L2
       38  s128   op163 assign         i64:L8  i64:L15
       39  s131   op22  br_if          i64:L15  i32:K44=44  i32:K36=40
       40  s135   op132 add            i32:L15  i32:L2  i32:K1=1
       41  s139   op163 assign         i32:L2  i32:L15
       42  s142   op163 assign         i32:L16  i32:L7
       43  s145   op55                 i32:L15  i32:L7  i32*:K189=35  i32*:K370=70
       44  s150   op204 load           i32:L15  i64:L8  i64:K0=0
       45  s154   op163 assign         i32:L3  i32:L15
       46  s157   op22  br_if          i32:L15  i32:K43=47  i32:K36=40
       47  s161   op235 global.get     i64:L15  i32:K1=1
       48  s164   op132 add            i64:L15  i64:L15  i64:K42=64
       49  s168   op132 add            i64:L15  i64:L15  i64:K1=1
       50  s172   op163 assign         i64:L1  i64:L15
       51  s175   op163 assign         i64:L9  i64:K369=38
       52  s178   op132 add            i64:L15  i64:L8  i64:K1=1
       53  s182   op163 assign         i64:L8  i64:L15
       54  s185   op163 assign         i64:L10  i64:L15
       55  s188   op163 assign         i32:L15  i32:L3
       56  s191   op55                 i32:L3  i32:K30=85  i32*:K44=44  i32*:K52=57
       57  s196   op204 load           i32:L15  i64:L10  i64:K0=0
       58  s200   op163 assign         i32:L3  i32:L15
       59  s203   op204 load           i32:L16  i64:L1  i64:K0=0
       60  s207   op55                 i32:L15  i32:L16  i32*:K44=44  i32*:K81=61
       61  s212   op163 assign         i32:L15  i32:L3
       62  s215   op22  br_if          i32:L3  i32:K78=63  i32:K17=24
       63  s219   op132 add            i64:L15  i64:L10  i64:K1=1
       64  s223   op163 assign         i64:L10  i64:L15
       65  s226   op132 add            i64:L15  i64:L1  i64:K1=1
       66  s230   op163 assign         i64:L1  i64:L15
       67  s233   op132 add            i64:L15  i64:L9  i64:K31=18446744073709551615
       68  s237   op163 assign         i64:L9  i64:L15
       69  s240   op55                 i64:L15  i64:K0=0  i32*:K52=57  i32*:K17=24
       70  s245   op163 assign         i64:L6  i64:K0=0
       71  s248   op37  br             i32:K17=24
       72  s250   op163 assign         i64:L15  i64:L6
       73  s253   op22  br_if          i64:L6  i32:K367=121  i32:K167=94
       74  s257   op163 assign         i32:L2  i32:K159=2646960009
       75  s260   op37  br             i32:K153=76
       76  s262   op202                i64:L16  i64:L4  i64:K2=2
       77  s266   op132 add            i64:L15  i64:L5  i64:L16
       78  s270   op163 assign         i64:L1  i64:L15
       79  s273   op132 add            i64:L15  i64:L15  i64:K28=12
       80  s277   op142                i32:L15  i64:L15  i64:K0=0
       81  s281   op132 add            i64:L16  i64:L1  i64:K7=8
       82  s285   op142                i32:L16  i64:L16  i64:K0=0
       83  s289   op132 add            i64:L17  i64:L1  i64:K5=4
       84  s293   op142                i32:L17  i64:L17  i64:K0=0
       85  s297   op142                i32:L18  i64:L1  i64:K0=0
       86  s301   op21                 i32:L18  i32:L18  i32:L2
       87  s305   op21                 i32:L17  i32:L17  i32:L18
       88  s309   op21                 i32:L16  i32:L16  i32:L17
       89  s313   op21                 i32:L15  i32:L15  i32:L16
       90  s317   op163 assign         i32:L2  i32:L15
       91  s320   op132 add            i64:L15  i64:L4  i64:K5=4
       92  s324   op163 assign         i64:L4  i64:L15
       93  s327   op55                 i64:L15  i64:K48=1024  i32*:K153=76  i32*:K82=72
       94  s332   op163 assign         i32:L7  i32:K0=0
       95  s335   op132 add            i64:L15  i64:L0  i64:K10=2224
       96  s339   op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
       97  s342   op132 add            i64:L15  i64:L0  i64:K10=2224
       98  s346   op4   call           i32:L15  i32:K12=6  i64:L15  i32:K39=200
       99  s349   op132 add            i64:L15  i64:L0  i64:K13=912
      100  s353   op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      101  s356   op132 add            i64:L15  i64:L0  i64:K13=912
      102  s360   op4   call           i32:L15  i32:K20=5  i64:L15  i32:K39=200
      103  s363   op132 add            i64:L15  i64:L0  i64:K3=1200
      104  s367   op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K27=512
      105  s370   op132 add            i64:L15  i64:L0  i64:K53=52
      106  s374   op98                 i32:L3  i64:L15  i64:K0=0
      107  s378   op132 add            i64:L15  i64:L0  i64:K22=48
      108  s382   op98                 i32:L2  i64:L15  i64:K0=0
      109  s386   op235 global.get     i64:L15  i32:K1=1
      110  s389   op163 assign         i64:L1  i64:L15
      111  s392   op132 add            i64:L16  i64:L0  i64:K13=912
      112  s396   op180                i64:L16  i64:L0  i64:K36=40
      113  s400   op132 add            i64:L16  i64:L0  i64:K10=2224
      114  s404   op180                i64:L16  i64:L0  i64:K19=32
      115  s408   op132 add            i64:L15  i64:L0  i64:K3=1200
      116  s412   op132 add            i64:L16  i64:L1  i64:K15=16
      117  s416   op132 add            i64:L17  i64:L0  i64:K19=32
      118  s420   op4   call           i32:L15  i32:K29=14  i64:L15  i64:K27=512  i64:L16  i64:L17
      119  s423   op204 load           i32:L15  i64:L0  i64:K3=1200
      120  s427   op22  br_if          i32:L15  i32:K366=150  i32:K148=142
      121  s431   op163 assign         i32:L3  i32:K159=2646960009
      122  s434   op163 assign         i64:L10  i64:K0=0
      123  s437   op37  br             i32:K60=124
      124  s439   op202                i64:L16  i64:L10  i64:K2=2
      125  s443   op132 add            i64:L15  i64:L6  i64:L16
      126  s447   op163 assign         i64:L1  i64:L15
      127  s450   op132 add            i64:L15  i64:L15  i64:K28=12
      128  s454   op142                i32:L15  i64:L15  i64:K0=0
      129  s458   op132 add            i64:L16  i64:L1  i64:K7=8
      130  s462   op142                i32:L16  i64:L16  i64:K0=0
      131  s466   op132 add            i64:L17  i64:L1  i64:K5=4
      132  s470   op142                i32:L17  i64:L17  i64:K0=0
      133  s474   op142                i32:L18  i64:L1  i64:K0=0
      134  s478   op21                 i32:L18  i32:L18  i32:L3
      135  s482   op21                 i32:L17  i32:L17  i32:L18
      136  s486   op21                 i32:L16  i32:L16  i32:L17
      137  s490   op21                 i32:L15  i32:L15  i32:L16
      138  s494   op163 assign         i32:L3  i32:L15
      139  s497   op132 add            i64:L15  i64:L10  i64:K5=4
      140  s501   op163 assign         i64:L10  i64:L15
      141  s504   op55                 i64:L15  i64:K48=1024  i32*:K60=124  i32*:K167=94
      142  s509   op132 add            i64:L15  i64:L0  i64:K3=1200
      143  s513   op163 assign         i32:L16  i32:L7
      144  s516   op4   call           void:-  i32:K1=1  i32:K365=2001  i32:K364=2501030  i64:L15  i32:L7
      145  s519   op235 global.get     i64:L15  i32:K1=1
      146  s522   op132 add            i64:L15  i64:L15  i64:K47=208
      147  s526   op142                i32:L15  i64:L15  i64:K0=0
      148  s530   op163 assign         i32:L3  i32:L15
      149  s533   op37  br             i32:K29=14
      150  s535   op132 add            i64:L15  i64:L0  i64:K3=1200
      151  s539   op163 assign         i64:L1  i64:L15
      152  s542   op37  br             i32:K110=153
      153  s544   op132 add            i32:L15  i32:L7  i32:K1=1
      154  s548   op163 assign         i32:L7  i32:L15
      155  s551   op204 load           i32:L15  i64:L1  i64:K1=1
      156  s555   op163 assign         i32:L3  i32:L15
      157  s558   op132 add            i64:L15  i64:L1  i64:K1=1
      158  s562   op163 assign         i64:L1  i64:L15
      159  s565   op163 assign         i32:L15  i32:L3
      160  s568   op22  br_if          i32:L3  i32:K110=153  i32:K148=142
      161  s572   op163 assign         i32:L15  i32:L3
      162  s575   op55                 i32:L3  i32:K11=3  i32*:K109=391  i32*:K362=393
      163  s580   op163 assign         i32:L11  i32:K0=0
      164  s583   op132 add            i64:L15  i64:L0  i64:K3=1200
      165  s587   op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K27=512
      166  s590   op235 global.get     i64:L15  i32:K1=1
      167  s593   op132 add            i64:L15  i64:L15  i64:K87=240
      168  s597   op4   call           i32:L15  i32:K9=7  i64:L15  i32:K39=200
      169  s600   op4   call           i32:L15  i32:K5=4
      170  s603   op163 assign         i32:L12  i32:L15
      171  s606   op22  br_if          i32:L15  i32:K361=180  i32:K84=172
      172  s610   op132 add            i64:L15  i64:L0  i64:K3=1200
      173  s614   op163 assign         i32:L16  i32:L11
      174  s617   op4   call           void:-  i32:K1=1  i32:K360=2002  i32:K359=2501150  i64:L15  i32:L11
      175  s620   op235 global.get     i64:L15  i32:K1=1
      176  s623   op132 add            i64:L15  i64:L15  i64:K47=208
      177  s627   op142                i32:L15  i64:L15  i64:K0=0
      178  s631   op163 assign         i32:L3  i32:L15
      179  s634   op37  br             i32:K208=161
      180  s636   op163 assign         i32:L2  i32:K0=0
      181  s639   op37  br             i32:K216=182
      182  s641   op4   call           i64:L15  i32:K11=3  i32:L2
      183  s644   op163 assign         i64:L6  i64:L15
      184  s647   op163 assign         i64:L1  i64:L15
      185  s650   op22  br_if          i64:L15  i32:K32=190  i32:K40=186
      186  s654   op132 add            i32:L15  i32:L2  i32:K1=1
      187  s658   op163 assign         i32:L2  i32:L15
      188  s661   op163 assign         i32:L16  i32:L12
      189  s664   op55                 i32:L15  i32:L12  i32*:K216=182  i32*:K355=377
      190  s669   op163 assign         i64:L10  i64:L1
      191  s672   op204 load           i32:L15  i64:L1  i64:K0=0
      192  s676   op163 assign         i32:L3  i32:L15
      193  s679   op22  br_if          i32:L15  i32:K354=194  i32:K353=198
      194  s683   op132 add            i64:L15  i64:L10  i64:K1=1
      195  s687   op163 assign         i64:L1  i64:L15
      196  s690   op163 assign         i32:L15  i32:L3
      197  s693   op55                 i32:L3  i32:K43=47  i32*:K32=190  i32*:K352=363
      198  s698   op163 assign         i64:L15  i64:L6
      199  s701   op163 assign         i64:L9  i64:L6
      200  s704   op37  br             i32:K80=212
      201  s706   op163 assign         i64:L15  i64:L1
      202  s709   op195                i32:K60=124  i64:L1  i64:K0=0
      203  s713   op37  br             i32:K40=186
      204  s715   op163 assign         i32:L3  i32:K0=0
      205  s718   op163 assign         i64:L1  i64:L6
      206  s721   op204 load           i32:L15  i64:L6  i64:K0=0
      207  s725   op22  br_if          i32:L15  i32:K79=333  i32:K169=326
      208  s729   op163 assign         i64:L16  i64:L1
      209  s732   op132 add            i64:L15  i64:L6  i64:L1
      210  s736   op163 assign         i64:L1  i64:L15
      211  s739   op37  br             i32:K166=283
      212  s741   op204 load           i32:L15  i64:L9  i64:K0=0
      213  s745   op163 assign         i32:L3  i32:L15
      214  s748   op22  br_if          i32:L15  i32:K74=215  i32:K349=225
      215  s752   op235 global.get     i64:L15  i32:K1=1
      216  s755   op132 add            i64:L15  i64:L15  i64:K0=0
      217  s759   op132 add            i64:L15  i64:L15  i64:K1=1
      218  s763   op163 assign         i64:L1  i64:L15
      219  s766   op163 assign         i64:L4  i64:K29=14
      220  s769   op132 add            i64:L15  i64:L9  i64:K1=1
      221  s773   op163 assign         i64:L9  i64:L15
      222  s776   op163 assign         i64:L10  i64:L15
      223  s779   op163 assign         i32:L15  i32:L3
      224  s782   op55                 i32:L3  i32:K43=47  i32*:K80=212  i32*:K144=258
      225  s787   op163 assign         i64:L15  i64:L6
      226  s790   op163 assign         i64:L1  i64:L6
      227  s793   op37  br             i32:K26=228
      228  s795   op163 assign         i64:L10  i64:L1
      229  s798   op204 load           i32:L15  i64:L1  i64:K0=0
      230  s802   op163 assign         i32:L3  i32:L15
      231  s805   op22  br_if          i32:L15  i32:K184=232  i32:K348=204
      232  s809   op132 add            i64:L15  i64:L10  i64:K1=1
      233  s813   op163 assign         i64:L1  i64:L15
      234  s816   op163 assign         i32:L15  i32:L3
      235  s819   op55                 i32:L3  i32:K43=47  i32*:K26=228  i32*:K346=236
      236  s824   op204 load           i32:L15  i64:L1  i64:K0=0
      237  s828   op55                 i32:L15  i32:K345=112  i32*:K26=228  i32*:K341=238
      238  s833   op204 load           i32:L15  i64:L10  i64:K2=2
      239  s837   op55                 i32:L15  i32:K108=114  i32*:K26=228  i32*:K87=240
      240  s842   op204 load           i32:L15  i64:L10  i64:K11=3
      241  s846   op55                 i32:L15  i32:K107=105  i32*:K26=228  i32*:K340=242
      242  s851   op204 load           i32:L15  i64:L10  i64:K5=4
      243  s855   op55                 i32:L15  i32:K337=118  i32*:K26=228  i32*:K336=244
      244  s860   op204 load           i32:L15  i64:L10  i64:K20=5
      245  s864   op55                 i32:L15  i32:K329=97  i32*:K26=228  i32*:K328=246
      246  s869   op204 load           i32:L15  i64:L10  i64:K12=6
      247  s873   op55                 i32:L15  i32:K327=116  i32*:K26=228  i32*:K326=248
      248  s878   op204 load           i32:L15  i64:L10  i64:K9=7
      249  s882   op55                 i32:L15  i32:K325=101  i32*:K26=228  i32*:K324=250
      250  s887   op204 load           i32:L15  i64:L10  i64:K7=8
      251  s891   op55                 i32:L15  i32:K43=47  i32*:K26=228  i32*:K72=252
      252  s896   op163 assign         i32:L3  i32:K0=0
      253  s899   op163 assign         i64:L1  i64:L6
      254  s902   op204 load           i32:L15  i64:L6  i64:K0=0
      255  s906   op22  br_if          i32:L15  i32:K92=272  i32:K21=256
      256  s910   op163 assign         i64:L1  i64:K0=0
      257  s913   op37  br             i32:K47=208
      258  s915   op204 load           i32:L15  i64:L10  i64:K0=0
      259  s919   op163 assign         i32:L3  i32:L15
      260  s922   op204 load           i32:L16  i64:L1  i64:K0=0
      261  s926   op55                 i32:L15  i32:L16  i32*:K80=212  i32*:K93=262
      262  s931   op163 assign         i32:L15  i32:L3
      263  s934   op22  br_if          i32:L3  i32:K88=264  i32:K40=186
      264  s938   op132 add            i64:L15  i64:L10  i64:K1=1
      265  s942   op163 assign         i64:L10  i64:L15
      266  s945   op132 add            i64:L15  i64:L1  i64:K1=1
      267  s949   op163 assign         i64:L1  i64:L15
      268  s952   op132 add            i64:L15  i64:L4  i64:K31=18446744073709551615
      269  s956   op163 assign         i64:L4  i64:L15
      270  s959   op187                i32:L15  i64:L15
      271  s962   op22  br_if          i32:L15  i32:K40=186  i32:K144=258
      272  s966   op132 add            i32:L15  i32:L3  i32:K1=1
      273  s970   op163 assign         i32:L3  i32:L15
      274  s973   op204 load           i32:L15  i64:L1  i64:K1=1
      275  s977   op163 assign         i32:L7  i32:L15
      276  s980   op132 add            i64:L15  i64:L1  i64:K1=1
      277  s984   op163 assign         i64:L1  i64:L15
      278  s987   op163 assign         i32:L15  i32:L7
      279  s990   op22  br_if          i32:L7  i32:K92=272  i32:K323=280
      280  s994   op10                 i64:L15  i32:L3
      281  s997   op163 assign         i64:L1  i64:L15
      282  s1000  op37  br             i32:K47=208
      283  s1002  op163 assign         i64:L10  i64:L1
      284  s1005  op132 add            i64:L15  i64:L1  i64:K31=18446744073709551615
      285  s1009  op163 assign         i64:L1  i64:L15
      286  s1012  op204 load           i32:L15  i64:L15  i64:K0=0
      287  s1016  op55                 i32:L15  i32:K43=47  i32*:K166=283  i32*:K321=288
      288  s1021  op163 assign         i32:L3  i32:K0=0
      289  s1024  op37  br             i32:K97=290
      290  s1026  op132 add            i32:L15  i32:L3  i32:K1=1
      291  s1030  op163 assign         i32:L3  i32:L15
      292  s1033  op204 load           i32:L15  i64:L1  i64:K1=1
      293  s1037  op163 assign         i32:L7  i32:L15
      294  s1040  op132 add            i64:L15  i64:L1  i64:K1=1
      295  s1044  op163 assign         i64:L1  i64:L15
      296  s1047  op163 assign         i32:L15  i32:L7
      297  s1050  op22  br_if          i32:L7  i32:K97=290  i32:K319=298
      298  s1054  op132 add            i64:L15  i64:L0  i64:K3=1200
      299  s1058  op163 assign         i64:L4  i64:L15
      300  s1061  op163 assign         i32:L16  i32:L11
      301  s1064  op132 add            i32:L15  i32:L3  i32:L11
      302  s1068  op163 assign         i32:L11  i32:L15
      303  s1071  op158                i32:L15  i32:K99=499  i32*:K40=186  i32*:K100=304
      304  s1076  op163 assign         i64:L1  i64:L4
      305  s1079  op132 add            i64:L15  i64:L4  i64:K1=1
      306  s1083  op163 assign         i64:L4  i64:L15
      307  s1086  op204 load           i32:L15  i64:L1  i64:K0=0
      308  s1090  op22  br_if          i32:L15  i32:K100=304  i32:K101=309
      309  s1094  op204 load           i32:L16  i64:L10  i64:K0=0
      310  s1098  op163 assign         i32:L3  i32:L16
      311  s1101  op44  store          i32:L16  i64:L1  i64:K0=0
      312  s1105  op132 add            i64:L15  i64:L1  i64:K1=1
      313  s1109  op163 assign         i64:L1  i64:L15
      314  s1112  op132 add            i64:L15  i64:L10  i64:K1=1
      315  s1116  op163 assign         i64:L10  i64:L15
      316  s1119  op163 assign         i32:L15  i32:L16
      317  s1122  op22  br_if          i32:L16  i32:K101=309  i32:K316=318
      318  s1126  op132 add            i64:L15  i64:L0  i64:K3=1200
      319  s1130  op163 assign         i64:L10  i64:L15
      320  s1133  op37  br             i32:K103=321
      321  s1135  op163 assign         i64:L1  i64:L10
      322  s1138  op132 add            i64:L15  i64:L10  i64:K1=1
      323  s1142  op163 assign         i64:L10  i64:L15
      324  s1145  op204 load           i32:L15  i64:L1  i64:K0=0
      325  s1149  op22  br_if          i32:L15  i32:K103=321  i32:K104=201
      326  s1153  op132 add            i64:L15  i64:L0  i64:K3=1200
      327  s1157  op163 assign         i64:L10  i64:L15
      328  s1160  op163 assign         i32:L16  i32:L3
      329  s1163  op132 add            i32:L15  i32:L11  i32:L3
      330  s1167  op132 add            i32:L15  i32:L15  i32:K1=1
      331  s1171  op163 assign         i32:L11  i32:L15
      332  s1174  op158                i32:L15  i32:K99=499  i32*:K40=186  i32*:K105=341
      333  s1179  op132 add            i32:L15  i32:L3  i32:K1=1
      334  s1183  op163 assign         i32:L3  i32:L15
      335  s1186  op204 load           i32:L15  i64:L1  i64:K1=1
      336  s1190  op163 assign         i32:L7  i32:L15
      337  s1193  op132 add            i64:L15  i64:L1  i64:K1=1
      338  s1197  op163 assign         i64:L1  i64:L15
      339  s1200  op163 assign         i32:L15  i32:L7
      340  s1203  op22  br_if          i32:L7  i32:K79=333  i32:K169=326
      341  s1207  op163 assign         i64:L1  i64:L10
      342  s1210  op132 add            i64:L15  i64:L10  i64:K1=1
      343  s1214  op163 assign         i64:L10  i64:L15
      344  s1217  op204 load           i32:L15  i64:L1  i64:K0=0
      345  s1221  op22  br_if          i32:L15  i32:K105=341  i32:K106=346
      346  s1225  op204 load           i32:L16  i64:L6  i64:K0=0
      347  s1229  op163 assign         i32:L3  i32:L16
      348  s1232  op44  store          i32:L16  i64:L1  i64:K0=0
      349  s1236  op132 add            i64:L15  i64:L1  i64:K1=1
      350  s1240  op163 assign         i64:L1  i64:L15
      351  s1243  op132 add            i64:L15  i64:L6  i64:K1=1
      352  s1247  op163 assign         i64:L6  i64:L15
      353  s1250  op163 assign         i32:L15  i32:L16
      354  s1253  op22  br_if          i32:L16  i32:K106=346  i32:K310=355
      355  s1257  op132 add            i64:L15  i64:L0  i64:K3=1200
      356  s1261  op163 assign         i64:L10  i64:L15
      357  s1264  op37  br             i32:K68=358
      358  s1266  op163 assign         i64:L1  i64:L10
      359  s1269  op132 add            i64:L15  i64:L10  i64:K1=1
      360  s1273  op163 assign         i64:L10  i64:L15
      361  s1276  op204 load           i32:L15  i64:L1  i64:K0=0
      362  s1280  op22  br_if          i32:L15  i32:K68=358  i32:K104=201
      363  s1284  op204 load           i32:L15  i64:L1  i64:K0=0
      364  s1288  op55                 i32:L15  i32:K309=117  i32*:K32=190  i32*:K308=365
      365  s1293  op204 load           i32:L15  i64:L10  i64:K2=2
      366  s1297  op55                 i32:L15  i32:K305=115  i32*:K32=190  i32*:K304=367
      367  s1302  op204 load           i32:L15  i64:L10  i64:K11=3
      368  s1306  op55                 i32:L15  i32:K108=114  i32*:K32=190  i32*:K303=369
      369  s1311  op204 load           i32:L15  i64:L10  i64:K5=4
      370  s1315  op55                 i32:L15  i32:K43=47  i32*:K32=190  i32*:K378=371
      371  s1320  op204 load           i32:L15  i64:L10  i64:K20=5
      372  s1324  op55                 i32:L15  i32:K301=108  i32*:K32=190  i32*:K300=373
      373  s1329  op204 load           i32:L15  i64:L10  i64:K12=6
      374  s1333  op55                 i32:L15  i32:K107=105  i32*:K32=190  i32*:K298=375
      375  s1338  op204 load           i32:L15  i64:L10  i64:K9=7
      376  s1342  op55                 i32:L15  i32:K295=98  i32*:K32=190  i32*:K40=186
      377  s1347  op163 assign         i32:L11  i32:K0=0
      378  s1350  op204 load           i32:L15  i64:L0  i64:K3=1200
      379  s1354  op22  br_if          i32:L15  i32:K293=380  i32:K84=172
      380  s1358  op132 add            i64:L15  i64:L0  i64:K3=1200
      381  s1362  op163 assign         i64:L1  i64:L15
      382  s1365  op37  br             i32:K77=383
      383  s1367  op132 add            i32:L15  i32:L11  i32:K1=1
      384  s1371  op163 assign         i32:L11  i32:L15
      385  s1374  op204 load           i32:L15  i64:L1  i64:K1=1
      386  s1378  op163 assign         i32:L3  i32:L15
      387  s1381  op132 add            i64:L15  i64:L1  i64:K1=1
      388  s1385  op163 assign         i64:L1  i64:L15
      389  s1388  op163 assign         i32:L15  i32:L3
      390  s1391  op22  br_if          i32:L3  i32:K77=383  i32:K84=172
      391  s1395  op163 assign         i32:L15  i32:L3
      392  s1398  op55                 i32:L3  i32:K5=4  i32*:K121=493  i32*:K291=495
      393  s1403  op235 global.get     i64:L15  i32:K1=1
      394  s1406  op163 assign         i64:L10  i64:L15
      395  s1409  op163 assign         i32:L3  i32:K0=0
      396  s1412  op4   call           i64:L15  i32:K2=2  i32:K0=0
      397  s1415  op163 assign         i64:L1  i64:L15
      398  s1418  op132 add            i64:L15  i64:L10  i64:K123=216
      399  s1422  op4   call           i64:L16  i32:K7=8  i64:K0=0
      400  s1425  op180                i64:L16  i64:L15  i64:K0=0
      401  s1429  op132 add            i64:L15  i64:L0  i64:K10=2224
      402  s1433  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      403  s1436  op132 add            i64:L15  i64:L0  i64:K13=912
      404  s1440  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      405  s1443  op142                i32:L15  i64:L1  i64:K15=16
      406  s1447  op163 assign         i32:L11  i32:L15
      407  s1450  op22  br_if          i32:L15  i32:K289=425  i32:K75=408
      408  s1454  op163 assign         i32:L3  i32:K0=0
      409  s1457  op132 add            i64:L15  i64:L0  i64:K3=1200
      410  s1461  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K27=512
      411  s1464  op132 add            i64:L15  i64:L0  i64:K15=16
      412  s1468  op132 add            i64:L16  i64:L0  i64:K13=912
      413  s1472  op180                i64:L16  i64:L15  i64:K0=0
      414  s1476  op98                 i32:L11  i64:L0  i64:K0=0
      415  s1480  op235 global.get     i64:L15  i32:K1=1
      416  s1483  op163 assign         i64:L1  i64:L15
      417  s1486  op132 add            i64:L16  i64:L0  i64:K10=2224
      418  s1490  op180                i64:L16  i64:L0  i64:K7=8
      419  s1494  op132 add            i64:L15  i64:L0  i64:K3=1200
      420  s1498  op132 add            i64:L16  i64:L1  i64:K126=37
      421  s1502  op163 assign         i64:L17  i64:L0
      422  s1505  op4   call           i32:L15  i32:K29=14  i64:L15  i64:K27=512  i64:L16  i64:L0
      423  s1508  op204 load           i32:L15  i64:L0  i64:K3=1200
      424  s1512  op22  br_if          i32:L15  i32:K287=482  i32:K128=474
      425  s1516  op132 add            i64:L15  i64:L1  i64:K19=32
      426  s1520  op163 assign         i64:L4  i64:L15
      427  s1523  op163 assign         i32:L2  i32:K0=0
      428  s1526  op37  br             i32:K129=429
      429  s1528  op142                i32:L15  i64:L4  i64:K0=0
      430  s1532  op163 assign         i32:L7  i32:L15
      431  s1535  op152                i32:L15  i32:K28=12  i32*:K130=439  i32*:K285=448
      432  s1540  op142                i64:L16  i64:L4  i64:K5=4
      433  s1544  op132 add            i64:L15  i64:L4  i64:L16
      434  s1548  op163 assign         i64:L4  i64:L15
      435  s1551  op132 add            i32:L15  i32:L2  i32:K1=1
      436  s1555  op163 assign         i32:L2  i32:L15
      437  s1558  op163 assign         i32:L16  i32:L11
      438  s1561  op55                 i32:L15  i32:L11  i32*:K129=429  i32*:K75=408
      439  s1566  op132 add            i32:L15  i32:L3  i32:K1=1
      440  s1570  op163 assign         i32:L7  i32:L15
      441  s1573  op142                i64:L16  i64:L4  i64:K7=8
      442  s1577  op132 add            i64:L15  i64:L4  i64:L16
      443  s1581  op163 assign         i64:L1  i64:L15
      444  s1584  op132 add            i64:L15  i64:L0  i64:K13=912
      445  s1588  op163 assign         i64:L10  i64:L15
      446  s1591  op163 assign         i32:L15  i32:L3
      447  s1594  op22  br_if          i32:L3  i32:K132=465  i32:K283=453
      448  s1598  op163 assign         i32:L15  i32:L7
      449  s1601  op55                 i32:L7  i32:K281=2147483672  i32*:K135=432  i32*:K130=439
      450  s1606  op163 assign         i32:L15  i32:L7
      451  s1609  op163 assign         i32:L3  i32:L7
      452  s1612  op37  br             i32:K135=432
      453  s1614  op132 add            i64:L15  i64:L0  i64:K10=2224
      454  s1618  op163 assign         i64:L10  i64:L15
      455  s1621  op37  br             i32:K136=456
      456  s1623  op204 load           i32:L16  i64:L1  i64:K0=0
      457  s1627  op163 assign         i32:L3  i32:L16
      458  s1630  op44  store          i32:L16  i64:L10  i64:K0=0
      459  s1634  op132 add            i64:L15  i64:L10  i64:K1=1
      460  s1638  op163 assign         i64:L10  i64:L15
      461  s1641  op132 add            i64:L15  i64:L1  i64:K1=1
      462  s1645  op163 assign         i64:L1  i64:L15
      463  s1648  op163 assign         i32:L15  i32:L16
      464  s1651  op22  br_if          i32:L16  i32:K136=456  i32:K137=450
      465  s1655  op204 load           i32:L16  i64:L1  i64:K0=0
      466  s1659  op163 assign         i32:L3  i32:L16
      467  s1662  op44  store          i32:L16  i64:L10  i64:K0=0
      468  s1666  op132 add            i64:L15  i64:L10  i64:K1=1
      469  s1670  op163 assign         i64:L10  i64:L15
      470  s1673  op132 add            i64:L15  i64:L1  i64:K1=1
      471  s1677  op163 assign         i64:L1  i64:L15
      472  s1680  op163 assign         i32:L15  i32:L16
      473  s1683  op22  br_if          i32:L16  i32:K132=465  i32:K137=450
      474  s1687  op132 add            i64:L15  i64:L0  i64:K3=1200
      475  s1691  op163 assign         i32:L16  i32:L3
      476  s1694  op4   call           void:-  i32:K1=1  i32:K280=2003  i32:K278=2501020  i64:L15  i32:L3
      477  s1697  op235 global.get     i64:L15  i32:K1=1
      478  s1700  op132 add            i64:L15  i64:L15  i64:K47=208
      479  s1704  op142                i32:L15  i64:L15  i64:K0=0
      480  s1708  op163 assign         i32:L3  i32:L15
      481  s1711  op37  br             i32:K109=391
      482  s1713  op132 add            i64:L15  i64:L0  i64:K3=1200
      483  s1717  op163 assign         i64:L1  i64:L15
      484  s1720  op37  br             i32:K140=485
      485  s1722  op132 add            i32:L15  i32:L3  i32:K1=1
      486  s1726  op163 assign         i32:L3  i32:L15
      487  s1729  op204 load           i32:L15  i64:L1  i64:K1=1
      488  s1733  op163 assign         i32:L2  i32:L15
      489  s1736  op132 add            i64:L15  i64:L1  i64:K1=1
      490  s1740  op163 assign         i64:L1  i64:L15
      491  s1743  op163 assign         i32:L15  i32:L2
      492  s1746  op22  br_if          i32:L2  i32:K140=485  i32:K128=474
      493  s1750  op163 assign         i32:L15  i32:L3
      494  s1753  op55                 i32:L3  i32:K20=5  i32*:K141=1017  i32*:K277=1020
      495  s1758  op235 global.get     i64:L15  i32:K1=1
      496  s1761  op132 add            i64:L15  i64:L15  i64:K85=1040
      497  s1765  op163 assign         i64:L1  i64:L15
      498  s1768  op4   call           void:-  i32:K17=24  i32:K55=34  i64:K0=0  i64:K0=0  i64:L15  i64:K39=200
      499  s1771  op132 add            i64:L15  i64:L0  i64:K3=1200
      500  s1775  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      501  s1778  op132 add            i64:L15  i64:L0  i64:K3=1200
      502  s1782  op163 assign         i64:L4  i64:L15
      503  s1785  op163 assign         i64:L10  i64:L15
      504  s1788  op37  br             i32:K145=505
      505  s1790  op204 load           i32:L16  i64:L1  i64:K0=0
      506  s1794  op163 assign         i32:L3  i32:L16
      507  s1797  op44  store          i32:L16  i64:L10  i64:K0=0
      508  s1801  op132 add            i64:L15  i64:L10  i64:K1=1
      509  s1805  op163 assign         i64:L10  i64:L15
      510  s1808  op132 add            i64:L15  i64:L1  i64:K1=1
      511  s1812  op163 assign         i64:L1  i64:L15
      512  s1815  op163 assign         i32:L15  i32:L16
      513  s1818  op22  br_if          i32:L16  i32:K145=505  i32:K146=514
      514  s1822  op163 assign         i64:L1  i64:L4
      515  s1825  op132 add            i64:L15  i64:L4  i64:K1=1
      516  s1829  op163 assign         i64:L4  i64:L15
      517  s1832  op204 load           i32:L15  i64:L1  i64:K0=0
      518  s1836  op22  br_if          i32:L15  i32:K146=514  i32:K276=519
      519  s1840  op235 global.get     i64:L16  i32:K1=1
      520  s1843  op163 assign         i64:L10  i64:L16
      521  s1846  op132 add            i64:L16  i64:L16  i64:K34=28
      522  s1850  op163 assign         i64:L4  i64:L16
      523  s1853  op150                i64:L16  i64:L16  i64:K0=0
      524  s1857  op180                i64:L16  i64:L1  i64:K0=0
      525  s1861  op132 add            i64:L15  i64:L1  i64:K7=8
      526  s1865  op132 add            i64:L16  i64:L4  i64:K7=8
      527  s1869  op204 load           i32:L16  i64:L16  i64:K0=0
      528  s1873  op44  store          i32:L16  i64:L15  i64:K0=0
      529  s1877  op132 add            i64:L15  i64:L0  i64:K10=2224
      530  s1881  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      531  s1884  op132 add            i64:L15  i64:L10  i64:K85=1040
      532  s1888  op163 assign         i64:L1  i64:L15
      533  s1891  op132 add            i64:L15  i64:L0  i64:K10=2224
      534  s1895  op163 assign         i64:L4  i64:L15
      535  s1898  op163 assign         i64:L10  i64:L15
      536  s1901  op37  br             i32:K149=537
      537  s1903  op204 load           i32:L16  i64:L1  i64:K0=0
      538  s1907  op163 assign         i32:L3  i32:L16
      539  s1910  op44  store          i32:L16  i64:L10  i64:K0=0
      540  s1914  op132 add            i64:L15  i64:L10  i64:K1=1
      541  s1918  op163 assign         i64:L10  i64:L15
      542  s1921  op132 add            i64:L15  i64:L1  i64:K1=1
      543  s1925  op163 assign         i64:L1  i64:L15
      544  s1928  op163 assign         i32:L15  i32:L16
      545  s1931  op22  br_if          i32:L16  i32:K149=537  i32:K150=546
      546  s1935  op163 assign         i64:L1  i64:L4
      547  s1938  op132 add            i64:L15  i64:L4  i64:K1=1
      548  s1942  op163 assign         i64:L4  i64:L15
      549  s1945  op204 load           i32:L15  i64:L1  i64:K0=0
      550  s1949  op22  br_if          i32:L15  i32:K150=546  i32:K275=551
      551  s1953  op235 global.get     i64:L16  i32:K1=1
      552  s1956  op163 assign         i64:L4  i64:L16
      553  s1959  op132 add            i64:L16  i64:L16  i64:K53=52
      554  s1963  op163 assign         i64:L10  i64:L16
      555  s1966  op150                i64:L16  i64:L16  i64:K0=0
      556  s1970  op180                i64:L16  i64:L1  i64:K0=0
      557  s1974  op132 add            i64:L15  i64:L1  i64:K22=48
      558  s1978  op132 add            i64:L16  i64:L10  i64:K22=48
      559  s1982  op142                i32:L16  i64:L16  i64:K0=0
      560  s1986  op98                 i32:L16  i64:L15  i64:K0=0
      561  s1990  op132 add            i64:L15  i64:L1  i64:K36=40
      562  s1994  op132 add            i64:L16  i64:L10  i64:K36=40
      563  s1998  op150                i64:L16  i64:L16  i64:K0=0
      564  s2002  op180                i64:L16  i64:L15  i64:K0=0
      565  s2006  op132 add            i64:L15  i64:L1  i64:K19=32
      566  s2010  op132 add            i64:L16  i64:L10  i64:K19=32
      567  s2014  op150                i64:L16  i64:L16  i64:K0=0
      568  s2018  op180                i64:L16  i64:L15  i64:K0=0
      569  s2022  op132 add            i64:L15  i64:L1  i64:K17=24
      570  s2026  op132 add            i64:L16  i64:L10  i64:K17=24
      571  s2030  op150                i64:L16  i64:L16  i64:K0=0
      572  s2034  op180                i64:L16  i64:L15  i64:K0=0
      573  s2038  op132 add            i64:L15  i64:L1  i64:K15=16
      574  s2042  op132 add            i64:L16  i64:L10  i64:K15=16
      575  s2046  op150                i64:L16  i64:L16  i64:K0=0
      576  s2050  op180                i64:L16  i64:L15  i64:K0=0
      577  s2054  op132 add            i64:L15  i64:L1  i64:K7=8
      578  s2058  op132 add            i64:L16  i64:L10  i64:K7=8
      579  s2062  op150                i64:L16  i64:L16  i64:K0=0
      580  s2066  op180                i64:L16  i64:L15  i64:K0=0
      581  s2070  op132 add            i64:L15  i64:L0  i64:K13=912
      582  s2074  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K54=144
      583  s2077  op132 add            i64:L15  i64:L0  i64:K25=656
      584  s2081  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K54=144
      585  s2084  op132 add            i64:L15  i64:L0  i64:K3=1200
      586  s2088  op132 add            i64:L16  i64:L0  i64:K13=912
      587  s2092  op4   call           i32:L15  i32:K0=0  i32:K154=338  i64:L15  i64:L16  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0
      588  s2095  op132 add            i64:L15  i64:L0  i64:K10=2224
      589  s2099  op132 add            i64:L16  i64:L0  i64:K25=656
      590  s2103  op4   call           i32:L15  i32:K0=0  i32:K154=338  i64:L15  i64:L16  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0
      591  s2106  op132 add            i64:L15  i64:L4  i64:K48=1024
      592  s2110  op150                i64:L16  i64:L0  i64:K272=1008
      593  s2114  op98                 i64:L16  i64:L15  i64:K0=0
      594  s2118  op132 add            i64:L15  i64:L4  i64:K156=1028
      595  s2122  op150                i64:L16  i64:L0  i64:K270=752
      596  s2126  op98                 i64:L16  i64:L15  i64:K0=0
      597  s2130  op132 add            i64:L15  i64:L0  i64:K10=2224
      598  s2134  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      599  s2137  op132 add            i64:L15  i64:L0  i64:K10=2224
      600  s2141  op4   call           void:-  i32:K17=24  i32:K158=33  i64:K0=0  i64:K0=0  i64:L15  i64:K39=200
      601  s2144  op132 add            i64:L15  i64:L0  i64:K13=912
      602  s2148  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      603  s2151  op132 add            i64:L15  i64:L0  i64:K13=912
      604  s2155  op4   call           void:-  i32:K17=24  i32:K11=3  i64:K0=0  i64:K0=0  i64:L15  i64:K39=200
      605  s2158  op132 add            i64:L15  i64:L0  i64:K25=656
      606  s2162  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      607  s2165  op132 add            i64:L15  i64:L0  i64:K25=656
      608  s2169  op4   call           void:-  i32:K17=24  i32:K55=34  i64:K0=0  i64:K0=0  i64:L15  i64:K39=200
      609  s2172  op132 add            i64:L15  i64:L0  i64:K33=400
      610  s2176  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      611  s2179  op132 add            i64:L15  i64:L0  i64:K25=656
      612  s2183  op163 assign         i64:L1  i64:L15
      613  s2186  op132 add            i64:L15  i64:L0  i64:K33=400
      614  s2190  op163 assign         i64:L4  i64:L15
      615  s2193  op163 assign         i64:L10  i64:L15
      616  s2196  op37  br             i32:K160=617
      617  s2198  op204 load           i32:L16  i64:L1  i64:K0=0
      618  s2202  op163 assign         i32:L3  i32:L16
      619  s2205  op44  store          i32:L16  i64:L10  i64:K0=0
      620  s2209  op132 add            i64:L15  i64:L10  i64:K1=1
      621  s2213  op163 assign         i64:L10  i64:L15
      622  s2216  op132 add            i64:L15  i64:L1  i64:K1=1
      623  s2220  op163 assign         i64:L1  i64:L15
      624  s2223  op163 assign         i32:L15  i32:L16
      625  s2226  op22  br_if          i32:L16  i32:K160=617  i32:K161=626
      626  s2230  op163 assign         i64:L1  i64:L4
      627  s2233  op132 add            i64:L15  i64:L4  i64:K1=1
      628  s2237  op163 assign         i64:L4  i64:L15
      629  s2240  op204 load           i32:L15  i64:L1  i64:K0=0
      630  s2244  op22  br_if          i32:L15  i32:K161=626  i32:K268=631
      631  s2248  op235 global.get     i64:L16  i32:K1=1
      632  s2251  op132 add            i64:L16  i64:L16  i64:K34=28
      633  s2255  op163 assign         i64:L10  i64:L16
      634  s2258  op150                i64:L16  i64:L16  i64:K0=0
      635  s2262  op180                i64:L16  i64:L1  i64:K0=0
      636  s2266  op132 add            i64:L15  i64:L1  i64:K7=8
      637  s2270  op132 add            i64:L16  i64:L10  i64:K7=8
      638  s2274  op204 load           i32:L16  i64:L16  i64:K0=0
      639  s2278  op44  store          i32:L16  i64:L15  i64:K0=0
      640  s2282  op132 add            i64:L15  i64:L0  i64:K54=144
      641  s2286  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
      642  s2289  op132 add            i64:L15  i64:L0  i64:K25=656
      643  s2293  op163 assign         i64:L1  i64:L15
      644  s2296  op132 add            i64:L15  i64:L0  i64:K54=144
      645  s2300  op163 assign         i64:L4  i64:L15
      646  s2303  op163 assign         i64:L10  i64:L15
      647  s2306  op37  br             i32:K163=648
      648  s2308  op204 load           i32:L16  i64:L1  i64:K0=0
      649  s2312  op163 assign         i32:L3  i32:L16
      650  s2315  op44  store          i32:L16  i64:L10  i64:K0=0
      651  s2319  op132 add            i64:L15  i64:L10  i64:K1=1
      652  s2323  op163 assign         i64:L10  i64:L15
      653  s2326  op132 add            i64:L15  i64:L1  i64:K1=1
      654  s2330  op163 assign         i64:L1  i64:L15
      655  s2333  op163 assign         i32:L15  i32:L16
      656  s2336  op22  br_if          i32:L16  i32:K163=648  i32:K164=657
      657  s2340  op163 assign         i64:L1  i64:L4
      658  s2343  op132 add            i64:L15  i64:L4  i64:K1=1
      659  s2347  op163 assign         i64:L4  i64:L15
      660  s2350  op204 load           i32:L15  i64:L1  i64:K0=0
      661  s2354  op22  br_if          i32:L15  i32:K164=657  i32:K267=662
      662  s2358  op235 global.get     i64:L16  i32:K1=1
      663  s2361  op132 add            i64:L16  i64:L16  i64:K53=52
      664  s2365  op163 assign         i64:L10  i64:L16
      665  s2368  op150                i64:L16  i64:L16  i64:K0=0
      666  s2372  op180                i64:L16  i64:L1  i64:K0=0
      667  s2376  op132 add            i64:L15  i64:L1  i64:K22=48
      668  s2380  op132 add            i64:L16  i64:L10  i64:K22=48
      669  s2384  op142                i32:L16  i64:L16  i64:K0=0
      670  s2388  op98                 i32:L16  i64:L15  i64:K0=0
      671  s2392  op132 add            i64:L15  i64:L1  i64:K36=40
      672  s2396  op132 add            i64:L16  i64:L10  i64:K36=40
      673  s2400  op150                i64:L16  i64:L16  i64:K0=0
      674  s2404  op180                i64:L16  i64:L15  i64:K0=0
      675  s2408  op132 add            i64:L15  i64:L1  i64:K19=32
      676  s2412  op132 add            i64:L16  i64:L10  i64:K19=32
      677  s2416  op150                i64:L16  i64:L16  i64:K0=0
      678  s2420  op180                i64:L16  i64:L15  i64:K0=0
      679  s2424  op132 add            i64:L15  i64:L1  i64:K17=24
      680  s2428  op132 add            i64:L16  i64:L10  i64:K17=24
      681  s2432  op150                i64:L16  i64:L16  i64:K0=0
      682  s2436  op180                i64:L16  i64:L15  i64:K0=0
      683  s2440  op132 add            i64:L15  i64:L1  i64:K15=16
      684  s2444  op132 add            i64:L16  i64:L10  i64:K15=16
      685  s2448  op150                i64:L16  i64:L16  i64:K0=0
      686  s2452  op180                i64:L16  i64:L15  i64:K0=0
      687  s2456  op132 add            i64:L15  i64:L1  i64:K7=8
      688  s2460  op132 add            i64:L16  i64:L10  i64:K7=8
      689  s2464  op150                i64:L16  i64:L16  i64:K0=0
      690  s2468  op180                i64:L16  i64:L15  i64:K0=0
      691  s2472  op180                i64:K0=0  i64:L0  i64:K76=136
      692  s2476  op180                i64:K0=0  i64:L0  i64:K41=128
      693  s2480  op132 add            i64:L16  i64:L0  i64:K33=400
      694  s2484  op180                i64:L16  i64:L0  i64:K3=1200
      695  s2488  op132 add            i64:L15  i64:L0  i64:K3=1200
      696  s2492  op132 add            i64:L16  i64:L0  i64:K76=136
      697  s2496  op4   call           void:-  i32:K17=24  i32:K58=13  i64:L15  i64:K7=8  i64:L16  i64:K7=8
      698  s2499  op132 add            i64:L16  i64:L0  i64:K54=144
      699  s2503  op180                i64:L16  i64:L0  i64:K3=1200
      700  s2507  op132 add            i64:L15  i64:L0  i64:K3=1200
      701  s2511  op132 add            i64:L16  i64:L0  i64:K41=128
      702  s2515  op4   call           void:-  i32:K17=24  i32:K58=13  i64:L15  i64:K7=8  i64:L16  i64:K7=8
      703  s2518  op163 assign         i32:L2  i32:K0=0
      704  s2521  op132 add            i64:L15  i64:L0  i64:K35=96
      705  s2525  op132 add            i64:L15  i64:L15  i64:K15=16
      706  s2529  op98                 i32:K0=0  i64:L15  i64:K0=0
      707  s2533  op180                i64:K0=0  i64:L0  i64:K23=104
      708  s2537  op180                i64:K0=0  i64:L0  i64:K35=96
      709  s2541  op132 add            i64:L15  i64:L0  i64:K42=64
      710  s2545  op132 add            i64:L15  i64:L15  i64:K15=16
      711  s2549  op98                 i32:K0=0  i64:L15  i64:K0=0
      712  s2553  op180                i64:K0=0  i64:L0  i64:K82=72
      713  s2557  op180                i64:K0=0  i64:L0  i64:K42=64
      714  s2561  op163 assign         i32:L7  i32:K12=6
      715  s2564  op142                i32:L15  i64:L0  i64:K76=136
      716  s2568  op163 assign         i32:L13  i32:L15
      717  s2571  op163 assign         i32:L3  i32:L15
      718  s2574  op37  br             i32:K171=719
      719  s2576  op163 assign         i32:L14  i32:L7
      720  s2579  op132 add            i32:L15  i32:L7  i32:K24=4294967295
      721  s2583  op163 assign         i32:L7  i32:L15
      722  s2586  op163 assign         i32:L12  i32:L2
      723  s2589  op132 add            i32:L15  i32:L2  i32:K1=1
      724  s2593  op163 assign         i32:L2  i32:L15
      725  s2596  op106                i32:L15  i32:L3  i32:K6=15
      726  s2600  op163 assign         i32:L11  i32:L15
      727  s2603  op192                i32:L15  i32:L3  i32:K5=4
      728  s2607  op163 assign         i32:L3  i32:L15
      729  s2610  op163 assign         i32:L15  i32:L11
      730  s2613  op22  br_if          i32:L11  i32:K171=719  i32:K266=731
      731  s2617  op65                 i32:L15  i32:K9=7  i32:L12
      732  s2621  op163 assign         i32:L3  i32:L15
      733  s2624  op16                 i32:L16  i32:L15  i32:K0=0
      734  s2628  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
      735  s2633  op163 assign         i32:L7  i32:L15
      736  s2636  op132 add            i64:L15  i64:L0  i64:K35=96
      737  s2640  op163 assign         i64:L1  i64:L15
      738  s2643  op163 assign         i32:L15  i32:L12
      739  s2646  op110                i32:L12  i32:K12=6  i32*:K175=740  i32*:K263=750
      740  s2651  op132 add            i32:L15  i32:L7  i32:L2
      741  s2655  op163 assign         i32:L2  i32:L15
      742  s2658  op91                 i32:L15  i32:L15  i32:K1=1
      743  s2662  op163 assign         i32:L11  i32:L15
      744  s2665  op132 add            i32:L15  i32:L7  i32:L12
      745  s2669  op202                i32:L15  i32:L15  i32:K2=2
      746  s2673  op163 assign         i32:L3  i32:L15
      747  s2676  op163 assign         i32:L15  i32:L7
      748  s2679  op65                 i32:L16  i32:K0=0  i32:L12
      749  s2683  op152                i32:L7  i32:L16  i32*:K177=759  i32*:K261=761
      750  s2688  op132 add            i64:L15  i64:L0  i64:K35=96
      751  s2692  op10                 i64:L16  i32:L3
      752  s2695  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
      753  s2698  op132 add            i64:L15  i64:L0  i64:K35=96
      754  s2702  op10                 i64:L16  i32:L14
      755  s2705  op132 add            i64:L15  i64:L15  i64:L16
      756  s2709  op132 add            i64:L15  i64:L15  i64:K1=1
      757  s2713  op163 assign         i64:L1  i64:L15
      758  s2716  op37  br             i32:K175=740
      759  s2718  op163 assign         i32:L15  i32:L11
      760  s2721  op22  br_if          i32:L11  i32:K259=796  i32:K180=789
      761  s2725  op91                 i32:L15  i32:L2  i32:K49=2147483646
      762  s2729  op163 assign         i32:L7  i32:L15
      763  s2732  op163 assign         i32:L2  i32:K0=0
      764  s2735  op37  br             i32:K182=765
      765  s2737  op235 global.get     i64:L16  i32:K1=1
      766  s2740  op132 add            i64:L16  i64:L16  i64:K23=104
      767  s2744  op163 assign         i64:L10  i64:L16
      768  s2747  op192                i32:L17  i32:L13  i32:L3
      769  s2751  op10                 i64:L17  i32:L17
      770  s2754  op91                 i64:L17  i64:L17  i64:K6=15
      771  s2758  op132 add            i64:L16  i64:L16  i64:L17
      772  s2762  op204 load           i32:L16  i64:L16  i64:K0=0
      773  s2766  op44  store          i32:L16  i64:L1  i64:K0=0
      774  s2770  op132 add            i32:L18  i32:L3  i32:K50=4294967292
      775  s2774  op192                i32:L17  i32:L13  i32:L18
      776  s2778  op10                 i64:L17  i32:L17
      777  s2781  op91                 i64:L17  i64:L17  i64:K6=15
      778  s2785  op132 add            i64:L16  i64:L10  i64:L17
      779  s2789  op204 load           i32:L16  i64:L16  i64:K0=0
      780  s2793  op44  store          i32:L16  i64:L1  i64:K1=1
      781  s2797  op132 add            i32:L15  i32:L3  i32:K51=4294967288
      782  s2801  op163 assign         i32:L3  i32:L15
      783  s2804  op132 add            i64:L15  i64:L1  i64:K2=2
      784  s2808  op163 assign         i64:L1  i64:L15
      785  s2811  op132 add            i32:L15  i32:L2  i32:K2=2
      786  s2815  op163 assign         i32:L2  i32:L15
      787  s2818  op163 assign         i32:L16  i32:L7
      788  s2821  op55                 i32:L15  i32:L7  i32*:K182=765  i32*:K177=759
      789  s2826  op163 assign         i32:L2  i32:K0=0
      790  s2829  op44  store          i32:K0=0  i64:L1  i64:K0=0
      791  s2833  op163 assign         i32:L7  i32:K12=6
      792  s2836  op142                i32:L15  i64:L0  i64:K41=128
      793  s2840  op163 assign         i32:L13  i32:L15
      794  s2843  op163 assign         i32:L3  i32:L15
      795  s2846  op37  br             i32:K185=808
      796  s2848  op235 global.get     i64:L16  i32:K1=1
      797  s2851  op132 add            i64:L16  i64:L16  i64:K23=104
      798  s2855  op163 assign         i32:L18  i32:L3
      799  s2858  op192                i32:L17  i32:L13  i32:L3
      800  s2862  op10                 i64:L17  i32:L17
      801  s2865  op91                 i64:L17  i64:L17  i64:K6=15
      802  s2869  op132 add            i64:L16  i64:L16  i64:L17
      803  s2873  op204 load           i32:L16  i64:L16  i64:K0=0
      804  s2877  op44  store          i32:L16  i64:L1  i64:K0=0
      805  s2881  op132 add            i64:L15  i64:L1  i64:K1=1
      806  s2885  op163 assign         i64:L1  i64:L15
      807  s2888  op37  br             i32:K180=789
      808  s2890  op163 assign         i32:L14  i32:L7
      809  s2893  op132 add            i32:L15  i32:L7  i32:K24=4294967295
      810  s2897  op163 assign         i32:L7  i32:L15
      811  s2900  op163 assign         i32:L12  i32:L2
      812  s2903  op132 add            i32:L15  i32:L2  i32:K1=1
      813  s2907  op163 assign         i32:L2  i32:L15
      814  s2910  op106                i32:L15  i32:L3  i32:K6=15
      815  s2914  op163 assign         i32:L11  i32:L15
      816  s2917  op192                i32:L15  i32:L3  i32:K5=4
      817  s2921  op163 assign         i32:L3  i32:L15
      818  s2924  op163 assign         i32:L15  i32:L11
      819  s2927  op22  br_if          i32:L11  i32:K185=808  i32:K258=820
      820  s2931  op65                 i32:L15  i32:K9=7  i32:L12
      821  s2935  op163 assign         i32:L3  i32:L15
      822  s2938  op16                 i32:L16  i32:L15  i32:K0=0
      823  s2942  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
      824  s2947  op163 assign         i32:L7  i32:L15
      825  s2950  op132 add            i64:L15  i64:L0  i64:K42=64
      826  s2954  op163 assign         i64:L1  i64:L15
      827  s2957  op163 assign         i32:L15  i32:L12
      828  s2960  op110                i32:L12  i32:K12=6  i32*:K187=829  i32*:K225=839
      829  s2965  op132 add            i32:L15  i32:L7  i32:L2
      830  s2969  op163 assign         i32:L2  i32:L15
      831  s2972  op91                 i32:L15  i32:L15  i32:K1=1
      832  s2976  op163 assign         i32:L11  i32:L15
      833  s2979  op132 add            i32:L15  i32:L7  i32:L12
      834  s2983  op202                i32:L15  i32:L15  i32:K2=2
      835  s2987  op163 assign         i32:L3  i32:L15
      836  s2990  op163 assign         i32:L15  i32:L7
      837  s2993  op65                 i32:L16  i32:K0=0  i32:L12
      838  s2997  op152                i32:L7  i32:L16  i32*:K188=848  i32*:K257=850
      839  s3002  op132 add            i64:L15  i64:L0  i64:K42=64
      840  s3006  op10                 i64:L16  i32:L3
      841  s3009  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
      842  s3012  op132 add            i64:L15  i64:L0  i64:K42=64
      843  s3016  op10                 i64:L16  i32:L14
      844  s3019  op132 add            i64:L15  i64:L15  i64:L16
      845  s3023  op132 add            i64:L15  i64:L15  i64:K1=1
      846  s3027  op163 assign         i64:L1  i64:L15
      847  s3030  op37  br             i32:K187=829
      848  s3032  op163 assign         i32:L15  i32:L11
      849  s3035  op22  br_if          i32:L11  i32:K254=887  i32:K192=878
      850  s3039  op91                 i32:L15  i32:L2  i32:K49=2147483646
      851  s3043  op163 assign         i32:L7  i32:L15
      852  s3046  op163 assign         i32:L2  i32:K0=0
      853  s3049  op37  br             i32:K193=854
      854  s3051  op235 global.get     i64:L16  i32:K1=1
      855  s3054  op132 add            i64:L16  i64:L16  i64:K23=104
      856  s3058  op163 assign         i64:L10  i64:L16
      857  s3061  op192                i32:L17  i32:L13  i32:L3
      858  s3065  op10                 i64:L17  i32:L17
      859  s3068  op91                 i64:L17  i64:L17  i64:K6=15
      860  s3072  op132 add            i64:L16  i64:L16  i64:L17
      861  s3076  op204 load           i32:L16  i64:L16  i64:K0=0
      862  s3080  op44  store          i32:L16  i64:L1  i64:K0=0
      863  s3084  op132 add            i32:L18  i32:L3  i32:K50=4294967292
      864  s3088  op192                i32:L17  i32:L13  i32:L18
      865  s3092  op10                 i64:L17  i32:L17
      866  s3095  op91                 i64:L17  i64:L17  i64:K6=15
      867  s3099  op132 add            i64:L16  i64:L10  i64:L17
      868  s3103  op204 load           i32:L16  i64:L16  i64:K0=0
      869  s3107  op44  store          i32:L16  i64:L1  i64:K1=1
      870  s3111  op132 add            i32:L15  i32:L3  i32:K51=4294967288
      871  s3115  op163 assign         i32:L3  i32:L15
      872  s3118  op132 add            i64:L15  i64:L1  i64:K2=2
      873  s3122  op163 assign         i64:L1  i64:L15
      874  s3125  op132 add            i32:L15  i32:L2  i32:K2=2
      875  s3129  op163 assign         i32:L2  i32:L15
      876  s3132  op163 assign         i32:L16  i32:L7
      877  s3135  op55                 i32:L15  i32:L7  i32*:K193=854  i32*:K188=848
      878  s3140  op44  store          i32:K0=0  i64:L1  i64:K0=0
      879  s3144  op132 add            i64:L15  i64:L0  i64:K3=1200
      880  s3148  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K27=512
      881  s3151  op132 add            i64:L15  i64:L0  i64:K10=2224
      882  s3155  op163 assign         i64:L1  i64:L15
      883  s3158  op132 add            i64:L15  i64:L0  i64:K3=1200
      884  s3162  op163 assign         i64:L4  i64:L15
      885  s3165  op163 assign         i64:L10  i64:L15
      886  s3168  op37  br             i32:K194=899
      887  s3170  op235 global.get     i64:L16  i32:K1=1
      888  s3173  op132 add            i64:L16  i64:L16  i64:K23=104
      889  s3177  op163 assign         i32:L18  i32:L3
      890  s3180  op192                i32:L17  i32:L13  i32:L3
      891  s3184  op10                 i64:L17  i32:L17
      892  s3187  op91                 i64:L17  i64:L17  i64:K6=15
      893  s3191  op132 add            i64:L16  i64:L16  i64:L17
      894  s3195  op204 load           i32:L16  i64:L16  i64:K0=0
      895  s3199  op44  store          i32:L16  i64:L1  i64:K0=0
      896  s3203  op132 add            i64:L15  i64:L1  i64:K1=1
      897  s3207  op163 assign         i64:L1  i64:L15
      898  s3210  op37  br             i32:K192=878
      899  s3212  op204 load           i32:L16  i64:L1  i64:K0=0
      900  s3216  op163 assign         i32:L3  i32:L16
      901  s3219  op44  store          i32:L16  i64:L10  i64:K0=0
      902  s3223  op132 add            i64:L15  i64:L10  i64:K1=1
      903  s3227  op163 assign         i64:L10  i64:L15
      904  s3230  op132 add            i64:L15  i64:L1  i64:K1=1
      905  s3234  op163 assign         i64:L1  i64:L15
      906  s3237  op163 assign         i32:L15  i32:L16
      907  s3240  op22  br_if          i32:L16  i32:K194=899  i32:K195=908
      908  s3244  op163 assign         i64:L1  i64:L4
      909  s3247  op132 add            i64:L15  i64:L4  i64:K1=1
      910  s3251  op163 assign         i64:L4  i64:L15
      911  s3254  op204 load           i32:L15  i64:L1  i64:K0=0
      912  s3258  op22  br_if          i32:L15  i32:K195=908  i32:K252=913
      913  s3262  op195                i32:K44=44  i64:L1  i64:K0=0
      914  s3266  op132 add            i64:L15  i64:L0  i64:K3=1200
      915  s3270  op163 assign         i64:L10  i64:L15
      916  s3273  op37  br             i32:K197=917
      917  s3275  op163 assign         i64:L1  i64:L10
      918  s3278  op132 add            i64:L15  i64:L10  i64:K1=1
      919  s3282  op163 assign         i64:L10  i64:L15
      920  s3285  op204 load           i32:L15  i64:L1  i64:K0=0
      921  s3289  op22  br_if          i32:L15  i32:K197=917  i32:K250=922
      922  s3293  op132 add            i64:L15  i64:L0  i64:K13=912
      923  s3297  op163 assign         i64:L10  i64:L15
      924  s3300  op37  br             i32:K199=925
      925  s3302  op204 load           i32:L16  i64:L10  i64:K0=0
      926  s3306  op163 assign         i32:L3  i32:L16
      927  s3309  op44  store          i32:L16  i64:L1  i64:K0=0
      928  s3313  op132 add            i64:L15  i64:L1  i64:K1=1
      929  s3317  op163 assign         i64:L1  i64:L15
      930  s3320  op132 add            i64:L15  i64:L10  i64:K1=1
      931  s3324  op163 assign         i64:L10  i64:L15
      932  s3327  op163 assign         i32:L15  i32:L16
      933  s3330  op22  br_if          i32:L16  i32:K199=925  i32:K248=934
      934  s3334  op132 add            i64:L15  i64:L0  i64:K3=1200
      935  s3338  op163 assign         i64:L1  i64:L15
      936  s3341  op37  br             i32:K201=937
      937  s3343  op163 assign         i64:L10  i64:L1
      938  s3346  op132 add            i64:L15  i64:L1  i64:K1=1
      939  s3350  op163 assign         i64:L1  i64:L15
      940  s3353  op204 load           i32:L15  i64:L10  i64:K0=0
      941  s3357  op22  br_if          i32:L15  i32:K201=937  i32:K246=942
      942  s3361  op195                i32:K44=44  i64:L10  i64:K0=0
      943  s3365  op132 add            i64:L15  i64:L0  i64:K3=1200
      944  s3369  op163 assign         i64:L10  i64:L15
      945  s3372  op37  br             i32:K203=946
      946  s3374  op163 assign         i64:L1  i64:L10
      947  s3377  op132 add            i64:L15  i64:L10  i64:K1=1
      948  s3381  op163 assign         i64:L10  i64:L15
      949  s3384  op204 load           i32:L15  i64:L1  i64:K0=0
      950  s3388  op22  br_if          i32:L15  i32:K203=946  i32:K243=951
      951  s3392  op132 add            i64:L15  i64:L0  i64:K35=96
      952  s3396  op163 assign         i64:L10  i64:L15
      953  s3399  op37  br             i32:K205=954
      954  s3401  op204 load           i32:L16  i64:L10  i64:K0=0
      955  s3405  op163 assign         i32:L3  i32:L16
      956  s3408  op44  store          i32:L16  i64:L1  i64:K0=0
      957  s3412  op132 add            i64:L15  i64:L1  i64:K1=1
      958  s3416  op163 assign         i64:L1  i64:L15
      959  s3419  op132 add            i64:L15  i64:L10  i64:K1=1
      960  s3423  op163 assign         i64:L10  i64:L15
      961  s3426  op163 assign         i32:L15  i32:L16
      962  s3429  op22  br_if          i32:L16  i32:K205=954  i32:K242=963
      963  s3433  op132 add            i64:L15  i64:L0  i64:K3=1200
      964  s3437  op163 assign         i64:L1  i64:L15
      965  s3440  op37  br             i32:K207=966
      966  s3442  op163 assign         i64:L10  i64:L1
      967  s3445  op132 add            i64:L15  i64:L1  i64:K1=1
      968  s3449  op163 assign         i64:L1  i64:L15
      969  s3452  op204 load           i32:L15  i64:L10  i64:K0=0
      970  s3456  op22  br_if          i32:L15  i32:K207=966  i32:K241=971
      971  s3460  op195                i32:K44=44  i64:L10  i64:K0=0
      972  s3464  op132 add            i64:L15  i64:L0  i64:K3=1200
      973  s3468  op163 assign         i64:L10  i64:L15
      974  s3471  op37  br             i32:K209=975
      975  s3473  op163 assign         i64:L1  i64:L10
      976  s3476  op132 add            i64:L15  i64:L10  i64:K1=1
      977  s3480  op163 assign         i64:L10  i64:L15
      978  s3483  op204 load           i32:L15  i64:L1  i64:K0=0
      979  s3487  op22  br_if          i32:L15  i32:K209=975  i32:K240=980
      980  s3491  op132 add            i64:L15  i64:L0  i64:K42=64
      981  s3495  op163 assign         i64:L10  i64:L15
      982  s3498  op37  br             i32:K211=983
      983  s3500  op204 load           i32:L16  i64:L10  i64:K0=0
      984  s3504  op163 assign         i32:L3  i32:L16
      985  s3507  op44  store          i32:L16  i64:L1  i64:K0=0
      986  s3511  op132 add            i64:L15  i64:L1  i64:K1=1
      987  s3515  op163 assign         i64:L1  i64:L15
      988  s3518  op132 add            i64:L15  i64:L10  i64:K1=1
      989  s3522  op163 assign         i64:L10  i64:L15
      990  s3525  op163 assign         i32:L15  i32:L16
      991  s3528  op22  br_if          i32:L16  i32:K211=983  i32:K239=992
      992  s3532  op163 assign         i32:L3  i32:K0=0
      993  s3535  op204 load           i32:L15  i64:L0  i64:K3=1200
      994  s3539  op22  br_if          i32:L15  i32:K237=1006  i32:K214=995
      995  s3543  op98                 i32:L3  i64:L0  i64:K235=1192
      996  s3547  op180                i64:K233=10741799106643924  i64:L0  i64:K217=1176
      997  s3551  op132 add            i64:L16  i64:L0  i64:K3=1200
      998  s3555  op180                i64:L16  i64:L0  i64:K231=1184
      999  s3559  op132 add            i64:L15  i64:L0  i64:K217=1176
     1000  s3563  op4   call           void:-  i32:K17=24  i32:K9=7  i64:L15  i64:K17=24  i64:K0=0  i64:K0=0
     1001  s3566  op235 global.get     i64:L15  i32:K1=1
     1002  s3569  op132 add            i64:L15  i64:L15  i64:K47=208
     1003  s3573  op142                i32:L15  i64:L15  i64:K0=0
     1004  s3577  op163 assign         i32:L3  i32:L15
     1005  s3580  op37  br             i32:K121=493
     1006  s3582  op132 add            i64:L15  i64:L0  i64:K3=1200
     1007  s3586  op163 assign         i64:L1  i64:L15
     1008  s3589  op37  br             i32:K219=1009
     1009  s3591  op132 add            i32:L15  i32:L3  i32:K1=1
     1010  s3595  op163 assign         i32:L3  i32:L15
     1011  s3598  op204 load           i32:L15  i64:L1  i64:K1=1
     1012  s3602  op163 assign         i32:L2  i32:L15
     1013  s3605  op132 add            i64:L15  i64:L1  i64:K1=1
     1014  s3609  op163 assign         i64:L1  i64:L15
     1015  s3612  op163 assign         i32:L15  i32:L2
     1016  s3615  op22  br_if          i32:L2  i32:K219=1009  i32:K214=995
     1017  s3619  op132 add            i64:L15  i64:L0  i64:K210=2480
     1018  s3623  op175                i32:K0=0  i64:L15
     1019  s3626  op19  return         void:-
     1020  s3628  op163 assign         i32:L2  i32:K0=0
     1021  s3631  op132 add            i64:L15  i64:L0  i64:K10=2224
     1022  s3635  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
     1023  s3638  op132 add            i64:L15  i64:L0  i64:K10=2224
     1024  s3642  op4   call           i32:L15  i32:K9=7  i64:L15  i32:K39=200
     1025  s3645  op132 add            i64:L15  i64:L0  i64:K230=928
     1026  s3649  op98                 i32:K0=0  i64:L15  i64:K0=0
     1027  s3653  op180                i64:K0=0  i64:L0  i64:K221=920
     1028  s3657  op180                i64:K0=0  i64:L0  i64:K13=912
     1029  s3661  op163 assign         i32:L7  i32:K12=6
     1030  s3664  op4   call           i64:L15  i32:K7=8  i64:K0=0
     1031  s3667  op201                i32:L15  i64:L15
     1032  s3670  op163 assign         i32:L13  i32:L15
     1033  s3673  op163 assign         i32:L3  i32:L15
     1034  s3676  op37  br             i32:K222=1035
     1035  s3678  op163 assign         i32:L14  i32:L7
     1036  s3681  op132 add            i32:L15  i32:L7  i32:K24=4294967295
     1037  s3685  op163 assign         i32:L7  i32:L15
     1038  s3688  op163 assign         i32:L12  i32:L2
     1039  s3691  op132 add            i32:L15  i32:L2  i32:K1=1
     1040  s3695  op163 assign         i32:L2  i32:L15
     1041  s3698  op106                i32:L15  i32:L3  i32:K6=15
     1042  s3702  op163 assign         i32:L11  i32:L15
     1043  s3705  op192                i32:L15  i32:L3  i32:K5=4
     1044  s3709  op163 assign         i32:L3  i32:L15
     1045  s3712  op163 assign         i32:L15  i32:L11
     1046  s3715  op22  br_if          i32:L11  i32:K222=1035  i32:K229=1047
     1047  s3719  op65                 i32:L15  i32:K9=7  i32:L12
     1048  s3723  op163 assign         i32:L3  i32:L15
     1049  s3726  op16                 i32:L16  i32:L15  i32:K0=0
     1050  s3730  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1051  s3735  op163 assign         i32:L7  i32:L15
     1052  s3738  op132 add            i64:L15  i64:L0  i64:K13=912
     1053  s3742  op163 assign         i64:L1  i64:L15
     1054  s3745  op163 assign         i32:L15  i32:L12
     1055  s3748  op110                i32:L12  i32:K12=6  i32*:K90=1056  i32*:K302=1066
     1056  s3753  op132 add            i32:L15  i32:L7  i32:L2
     1057  s3757  op163 assign         i32:L2  i32:L15
     1058  s3760  op91                 i32:L15  i32:L15  i32:K1=1
     1059  s3764  op163 assign         i32:L11  i32:L15
     1060  s3767  op132 add            i32:L15  i32:L7  i32:L12
     1061  s3771  op202                i32:L15  i32:L15  i32:K2=2
     1062  s3775  op163 assign         i32:L3  i32:L15
     1063  s3778  op163 assign         i32:L15  i32:L7
     1064  s3781  op65                 i32:L16  i32:K0=0  i32:L12
     1065  s3785  op152                i32:L7  i32:L16  i32*:K113=1075  i32*:K227=1077
     1066  s3790  op132 add            i64:L15  i64:L0  i64:K13=912
     1067  s3794  op10                 i64:L16  i32:L3
     1068  s3797  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
     1069  s3800  op132 add            i64:L15  i64:L0  i64:K13=912
     1070  s3804  op10                 i64:L16  i32:L14
     1071  s3807  op132 add            i64:L15  i64:L15  i64:L16
     1072  s3811  op132 add            i64:L15  i64:L15  i64:K1=1
     1073  s3815  op163 assign         i64:L1  i64:L15
     1074  s3818  op37  br             i32:K90=1056
     1075  s3820  op163 assign         i32:L15  i32:L11
     1076  s3823  op22  br_if          i32:L11  i32:K228=1110  i32:K223=1105
     1077  s3827  op91                 i32:L15  i32:L2  i32:K49=2147483646
     1078  s3831  op163 assign         i32:L7  i32:L15
     1079  s3834  op163 assign         i32:L2  i32:K0=0
     1080  s3837  op37  br             i32:K220=1081
     1081  s3839  op235 global.get     i64:L16  i32:K1=1
     1082  s3842  op132 add            i64:L16  i64:L16  i64:K23=104
     1083  s3846  op163 assign         i64:L10  i64:L16
     1084  s3849  op192                i32:L17  i32:L13  i32:L3
     1085  s3853  op10                 i64:L17  i32:L17
     1086  s3856  op91                 i64:L17  i64:L17  i64:K6=15
     1087  s3860  op132 add            i64:L16  i64:L16  i64:L17
     1088  s3864  op204 load           i32:L16  i64:L16  i64:K0=0
     1089  s3868  op44  store          i32:L16  i64:L1  i64:K0=0
     1090  s3872  op132 add            i32:L18  i32:L3  i32:K50=4294967292
     1091  s3876  op192                i32:L17  i32:L13  i32:L18
     1092  s3880  op10                 i64:L17  i32:L17
     1093  s3883  op91                 i64:L17  i64:L17  i64:K6=15
     1094  s3887  op132 add            i64:L16  i64:L10  i64:L17
     1095  s3891  op204 load           i32:L16  i64:L16  i64:K0=0
     1096  s3895  op44  store          i32:L16  i64:L1  i64:K1=1
     1097  s3899  op132 add            i32:L15  i32:L3  i32:K51=4294967288
     1098  s3903  op163 assign         i32:L3  i32:L15
     1099  s3906  op132 add            i64:L15  i64:L1  i64:K2=2
     1100  s3910  op163 assign         i64:L1  i64:L15
     1101  s3913  op132 add            i32:L15  i32:L2  i32:K2=2
     1102  s3917  op163 assign         i32:L2  i32:L15
     1103  s3920  op163 assign         i32:L16  i32:L7
     1104  s3923  op55                 i32:L15  i32:L7  i32*:K220=1081  i32*:K113=1075
     1105  s3928  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1106  s3932  op235 global.get     i64:L15  i32:K1=1
     1107  s3935  op132 add            i64:L15  i64:L15  i64:K27=512
     1108  s3939  op163 assign         i64:L10  i64:L15
     1109  s3942  op37  br             i32:K218=1122
     1110  s3944  op235 global.get     i64:L16  i32:K1=1
     1111  s3947  op132 add            i64:L16  i64:L16  i64:K23=104
     1112  s3951  op163 assign         i32:L18  i32:L3
     1113  s3954  op192                i32:L17  i32:L13  i32:L3
     1114  s3958  op10                 i64:L17  i32:L17
     1115  s3961  op91                 i64:L17  i64:L17  i64:K6=15
     1116  s3965  op132 add            i64:L16  i64:L16  i64:L17
     1117  s3969  op204 load           i32:L16  i64:L16  i64:K0=0
     1118  s3973  op44  store          i32:L16  i64:L1  i64:K0=0
     1119  s3977  op132 add            i64:L15  i64:L1  i64:K1=1
     1120  s3981  op163 assign         i64:L1  i64:L15
     1121  s3984  op37  br             i32:K223=1105
     1122  s3986  op163 assign         i64:L1  i64:L10
     1123  s3989  op132 add            i64:L15  i64:L10  i64:K1=1
     1124  s3993  op163 assign         i64:L10  i64:L15
     1125  s3996  op204 load           i32:L15  i64:L1  i64:K0=0
     1126  s4000  op22  br_if          i32:L15  i32:K218=1122  i32:K232=1127
     1127  s4004  op195                i32:K86=111  i64:L1  i64:K5=4
     1128  s4008  op98                 i32:K234=1819043176  i64:L1  i64:K0=0
     1129  s4012  op235 global.get     i64:L15  i32:K1=1
     1130  s4015  op132 add            i64:L15  i64:L15  i64:K27=512
     1131  s4019  op163 assign         i64:L10  i64:L15
     1132  s4022  op37  br             i32:K215=1133
     1133  s4024  op163 assign         i64:L1  i64:L10
     1134  s4027  op132 add            i64:L15  i64:L10  i64:K1=1
     1135  s4031  op163 assign         i64:L10  i64:L15
     1136  s4034  op204 load           i32:L15  i64:L1  i64:K0=0
     1137  s4038  op22  br_if          i32:L15  i32:K215=1133  i32:K236=1138
     1138  s4042  op132 add            i64:L15  i64:L0  i64:K13=912
     1139  s4046  op163 assign         i64:L10  i64:L15
     1140  s4049  op37  br             i32:K213=1141
     1141  s4051  op204 load           i32:L16  i64:L10  i64:K0=0
     1142  s4055  op163 assign         i32:L3  i32:L16
     1143  s4058  op44  store          i32:L16  i64:L1  i64:K0=0
     1144  s4062  op132 add            i64:L15  i64:L1  i64:K1=1
     1145  s4066  op163 assign         i64:L1  i64:L15
     1146  s4069  op132 add            i64:L15  i64:L10  i64:K1=1
     1147  s4073  op163 assign         i64:L10  i64:L15
     1148  s4076  op163 assign         i32:L15  i32:L16
     1149  s4079  op22  br_if          i32:L16  i32:K213=1141  i32:K238=1150
     1150  s4083  op235 global.get     i64:L15  i32:K1=1
     1151  s4086  op132 add            i64:L15  i64:L15  i64:K27=512
     1152  s4090  op163 assign         i64:L1  i64:L15
     1153  s4093  op4   call           i64:L16  i32:K64=9  i64:L15
     1154  s4096  op201                i32:L16  i64:L16
     1155  s4099  op163 assign         i32:L11  i32:L16
     1156  s4102  op132 add            i32:L16  i32:L16  i32:K15=16
     1157  s4106  op163 assign         i32:L3  i32:L16
     1158  s4109  op83                 i64:L16  i32:L16
     1159  s4112  op4   call           i64:L16  i32:K18=11  i64:L16
     1160  s4115  op163 assign         i64:L10  i64:L16
     1161  s4118  op132 add            i64:L17  i64:L0  i64:K10=2224
     1162  s4122  op163 assign         i32:L18  i32:L11
     1163  s4125  op4   call           void:-  i32:K57=25  i64:L15  i64:L16  i64:L17  i32:L11
     1164  s4128  op163 assign         i32:L2  i32:K0=0
     1165  s4131  op132 add            i64:L15  i64:L0  i64:K3=1200
     1166  s4135  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K48=1024
     1167  s4138  op163 assign         i32:L16  i32:L3
     1168  s4141  op132 add            i64:L17  i64:L0  i64:K3=1200
     1169  s4145  op4   call           i32:L15  i32:K83=26  i64:L10  i32:L3  i64:L17  i32:K48=1024
     1170  s4148  op78                 i32:L15  i32:K1=1  i32*:K204=1171  i32*:K244=1194
     1171  s4153  op4   call           void:-  i32:K28=12  i64:L10
     1172  s4156  op132 add            i64:L15  i64:L0  i64:K13=912
     1173  s4160  op132 add            i64:L15  i64:L15  i64:K15=16
     1174  s4164  op98                 i32:K0=0  i64:L15  i64:K0=0
     1175  s4168  op180                i64:K0=0  i64:L0  i64:K221=920
     1176  s4172  op180                i64:K0=0  i64:L0  i64:K13=912
     1177  s4176  op132 add            i64:L15  i64:L0  i64:K25=656
     1178  s4180  op132 add            i64:L15  i64:L15  i64:K15=16
     1179  s4184  op98                 i32:K0=0  i64:L15  i64:K0=0
     1180  s4188  op180                i64:K0=0  i64:L0  i64:K245=664
     1181  s4192  op180                i64:K0=0  i64:L0  i64:K25=656
     1182  s4196  op132 add            i64:L15  i64:L0  i64:K33=400
     1183  s4200  op132 add            i64:L15  i64:L15  i64:K15=16
     1184  s4204  op98                 i32:K0=0  i64:L15  i64:K0=0
     1185  s4208  op180                i64:K0=0  i64:L0  i64:K75=408
     1186  s4212  op180                i64:K0=0  i64:L0  i64:K33=400
     1187  s4216  op163 assign         i32:L7  i32:K12=6
     1188  s4219  op235 global.get     i64:L15  i32:K1=1
     1189  s4222  op132 add            i64:L15  i64:L15  i64:K48=1024
     1190  s4226  op142                i32:L15  i64:L15  i64:K0=0
     1191  s4230  op163 assign         i32:L13  i32:L15
     1192  s4233  op163 assign         i32:L3  i32:L15
     1193  s4236  op37  br             i32:K202=1213
     1194  s4238  op163 assign         i32:L3  i32:K0=0
     1195  s4241  op204 load           i32:L15  i64:L0  i64:K3=1200
     1196  s4245  op22  br_if          i32:L15  i32:K247=1202  i32:K200=1197
     1197  s4249  op163 assign         i32:L15  i32:L11
     1198  s4252  op132 add            i64:L16  i64:L0  i64:K3=1200
     1199  s4256  op163 assign         i32:L17  i32:L3
     1200  s4259  op4   call           void:-  i32:K1=1  i32:K249=2998  i32:L11  i64:L16  i32:L3
     1201  s4262  op37  br             i32:K204=1171
     1202  s4264  op132 add            i64:L15  i64:L0  i64:K3=1200
     1203  s4268  op163 assign         i64:L1  i64:L15
     1204  s4271  op37  br             i32:K198=1205
     1205  s4273  op132 add            i32:L15  i32:L3  i32:K1=1
     1206  s4277  op163 assign         i32:L3  i32:L15
     1207  s4280  op204 load           i32:L15  i64:L1  i64:K1=1
     1208  s4284  op163 assign         i32:L7  i32:L15
     1209  s4287  op132 add            i64:L15  i64:L1  i64:K1=1
     1210  s4291  op163 assign         i64:L1  i64:L15
     1211  s4294  op163 assign         i32:L15  i32:L7
     1212  s4297  op22  br_if          i32:L7  i32:K198=1205  i32:K200=1197
     1213  s4301  op163 assign         i32:L14  i32:L7
     1214  s4304  op132 add            i32:L15  i32:L7  i32:K24=4294967295
     1215  s4308  op163 assign         i32:L7  i32:L15
     1216  s4311  op163 assign         i32:L12  i32:L2
     1217  s4314  op132 add            i32:L15  i32:L2  i32:K1=1
     1218  s4318  op163 assign         i32:L2  i32:L15
     1219  s4321  op106                i32:L15  i32:L3  i32:K6=15
     1220  s4325  op163 assign         i32:L11  i32:L15
     1221  s4328  op192                i32:L15  i32:L3  i32:K5=4
     1222  s4332  op163 assign         i32:L3  i32:L15
     1223  s4335  op163 assign         i32:L15  i32:L11
     1224  s4338  op22  br_if          i32:L11  i32:K202=1213  i32:K251=1225
     1225  s4342  op65                 i32:L15  i32:K9=7  i32:L12
     1226  s4346  op163 assign         i32:L3  i32:L15
     1227  s4349  op16                 i32:L16  i32:L15  i32:K0=0
     1228  s4353  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1229  s4358  op163 assign         i32:L7  i32:L15
     1230  s4361  op132 add            i64:L15  i64:L0  i64:K13=912
     1231  s4365  op163 assign         i64:L1  i64:L15
     1232  s4368  op163 assign         i32:L15  i32:L12
     1233  s4371  op110                i32:L12  i32:K12=6  i32*:K196=1234  i32*:K253=1244
     1234  s4376  op132 add            i32:L15  i32:L7  i32:L2
     1235  s4380  op163 assign         i32:L2  i32:L15
     1236  s4383  op91                 i32:L15  i32:L15  i32:K1=1
     1237  s4387  op163 assign         i32:L11  i32:L15
     1238  s4390  op132 add            i32:L15  i32:L7  i32:L12
     1239  s4394  op202                i32:L15  i32:L15  i32:K2=2
     1240  s4398  op163 assign         i32:L3  i32:L15
     1241  s4401  op163 assign         i32:L15  i32:L7
     1242  s4404  op65                 i32:L16  i32:K0=0  i32:L12
     1243  s4408  op152                i32:L7  i32:L16  i32*:K191=1253  i32*:K255=1255
     1244  s4413  op132 add            i64:L15  i64:L0  i64:K13=912
     1245  s4417  op10                 i64:L16  i32:L3
     1246  s4420  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
     1247  s4423  op132 add            i64:L15  i64:L0  i64:K13=912
     1248  s4427  op10                 i64:L16  i32:L14
     1249  s4430  op132 add            i64:L15  i64:L15  i64:L16
     1250  s4434  op132 add            i64:L15  i64:L15  i64:K1=1
     1251  s4438  op163 assign         i64:L1  i64:L15
     1252  s4441  op37  br             i32:K196=1234
     1253  s4443  op163 assign         i32:L15  i32:L11
     1254  s4446  op22  br_if          i32:L11  i32:K256=1292  i32:K190=1283
     1255  s4450  op91                 i32:L15  i32:L2  i32:K49=2147483646
     1256  s4454  op163 assign         i32:L7  i32:L15
     1257  s4457  op163 assign         i32:L2  i32:K0=0
     1258  s4460  op37  br             i32:K186=1259
     1259  s4462  op235 global.get     i64:L16  i32:K1=1
     1260  s4465  op132 add            i64:L16  i64:L16  i64:K23=104
     1261  s4469  op163 assign         i64:L10  i64:L16
     1262  s4472  op192                i32:L17  i32:L13  i32:L3
     1263  s4476  op10                 i64:L17  i32:L17
     1264  s4479  op91                 i64:L17  i64:L17  i64:K6=15
     1265  s4483  op132 add            i64:L16  i64:L16  i64:L17
     1266  s4487  op204 load           i32:L16  i64:L16  i64:K0=0
     1267  s4491  op44  store          i32:L16  i64:L1  i64:K0=0
     1268  s4495  op132 add            i32:L18  i32:L3  i32:K50=4294967292
     1269  s4499  op192                i32:L17  i32:L13  i32:L18
     1270  s4503  op10                 i64:L17  i32:L17
     1271  s4506  op91                 i64:L17  i64:L17  i64:K6=15
     1272  s4510  op132 add            i64:L16  i64:L10  i64:L17
     1273  s4514  op204 load           i32:L16  i64:L16  i64:K0=0
     1274  s4518  op44  store          i32:L16  i64:L1  i64:K1=1
     1275  s4522  op132 add            i32:L15  i32:L3  i32:K51=4294967288
     1276  s4526  op163 assign         i32:L3  i32:L15
     1277  s4529  op132 add            i64:L15  i64:L1  i64:K2=2
     1278  s4533  op163 assign         i64:L1  i64:L15
     1279  s4536  op132 add            i32:L15  i32:L2  i32:K2=2
     1280  s4540  op163 assign         i32:L2  i32:L15
     1281  s4543  op163 assign         i32:L16  i32:L7
     1282  s4546  op55                 i32:L15  i32:L7  i32*:K186=1259  i32*:K191=1253
     1283  s4551  op163 assign         i32:L2  i32:K0=0
     1284  s4554  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1285  s4558  op163 assign         i32:L7  i32:K12=6
     1286  s4561  op235 global.get     i64:L15  i32:K1=1
     1287  s4564  op132 add            i64:L15  i64:L15  i64:K156=1028
     1288  s4568  op142                i32:L15  i64:L15  i64:K0=0
     1289  s4572  op163 assign         i32:L13  i32:L15
     1290  s4575  op163 assign         i32:L3  i32:L15
     1291  s4578  op37  br             i32:K37=1304
     1292  s4580  op235 global.get     i64:L16  i32:K1=1
     1293  s4583  op132 add            i64:L16  i64:L16  i64:K23=104
     1294  s4587  op163 assign         i32:L18  i32:L3
     1295  s4590  op192                i32:L17  i32:L13  i32:L3
     1296  s4594  op10                 i64:L17  i32:L17
     1297  s4597  op91                 i64:L17  i64:L17  i64:K6=15
     1298  s4601  op132 add            i64:L16  i64:L16  i64:L17
     1299  s4605  op204 load           i32:L16  i64:L16  i64:K0=0
     1300  s4609  op44  store          i32:L16  i64:L1  i64:K0=0
     1301  s4613  op132 add            i64:L15  i64:L1  i64:K1=1
     1302  s4617  op163 assign         i64:L1  i64:L15
     1303  s4620  op37  br             i32:K190=1283
     1304  s4622  op163 assign         i32:L14  i32:L7
     1305  s4625  op132 add            i32:L15  i32:L7  i32:K24=4294967295
     1306  s4629  op163 assign         i32:L7  i32:L15
     1307  s4632  op163 assign         i32:L12  i32:L2
     1308  s4635  op132 add            i32:L15  i32:L2  i32:K1=1
     1309  s4639  op163 assign         i32:L2  i32:L15
     1310  s4642  op106                i32:L15  i32:L3  i32:K6=15
     1311  s4646  op163 assign         i32:L11  i32:L15
     1312  s4649  op192                i32:L15  i32:L3  i32:K5=4
     1313  s4653  op163 assign         i32:L3  i32:L15
     1314  s4656  op163 assign         i32:L15  i32:L11
     1315  s4659  op22  br_if          i32:L11  i32:K37=1304  i32:K260=1316
     1316  s4663  op65                 i32:L15  i32:K9=7  i32:L12
     1317  s4667  op163 assign         i32:L3  i32:L15
     1318  s4670  op16                 i32:L16  i32:L15  i32:K0=0
     1319  s4674  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1320  s4679  op163 assign         i32:L7  i32:L15
     1321  s4682  op132 add            i64:L15  i64:L0  i64:K25=656
     1322  s4686  op163 assign         i64:L1  i64:L15
     1323  s4689  op163 assign         i32:L15  i32:L12
     1324  s4692  op110                i32:L12  i32:K12=6  i32*:K178=1325  i32*:K262=1335
     1325  s4697  op132 add            i32:L15  i32:L7  i32:L2
     1326  s4701  op163 assign         i32:L2  i32:L15
     1327  s4704  op91                 i32:L15  i32:L15  i32:K1=1
     1328  s4708  op163 assign         i32:L11  i32:L15
     1329  s4711  op132 add            i32:L15  i32:L7  i32:L12
     1330  s4715  op202                i32:L15  i32:L15  i32:K2=2
     1331  s4719  op163 assign         i32:L3  i32:L15
     1332  s4722  op163 assign         i32:L15  i32:L7
     1333  s4725  op65                 i32:L16  i32:K0=0  i32:L12
     1334  s4729  op152                i32:L7  i32:L16  i32*:K176=1344  i32*:K264=1346
     1335  s4734  op132 add            i64:L15  i64:L0  i64:K25=656
     1336  s4738  op10                 i64:L16  i32:L3
     1337  s4741  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
     1338  s4744  op132 add            i64:L15  i64:L0  i64:K25=656
     1339  s4748  op10                 i64:L16  i32:L14
     1340  s4751  op132 add            i64:L15  i64:L15  i64:L16
     1341  s4755  op132 add            i64:L15  i64:L15  i64:K1=1
     1342  s4759  op163 assign         i64:L1  i64:L15
     1343  s4762  op37  br             i32:K178=1325
     1344  s4764  op163 assign         i32:L15  i32:L11
     1345  s4767  op22  br_if          i32:L11  i32:K265=1383  i32:K174=1374
     1346  s4771  op91                 i32:L15  i32:L2  i32:K49=2147483646
     1347  s4775  op163 assign         i32:L7  i32:L15
     1348  s4778  op163 assign         i32:L2  i32:K0=0
     1349  s4781  op37  br             i32:K165=1350
     1350  s4783  op235 global.get     i64:L16  i32:K1=1
     1351  s4786  op132 add            i64:L16  i64:L16  i64:K23=104
     1352  s4790  op163 assign         i64:L10  i64:L16
     1353  s4793  op192                i32:L17  i32:L13  i32:L3
     1354  s4797  op10                 i64:L17  i32:L17
     1355  s4800  op91                 i64:L17  i64:L17  i64:K6=15
     1356  s4804  op132 add            i64:L16  i64:L16  i64:L17
     1357  s4808  op204 load           i32:L16  i64:L16  i64:K0=0
     1358  s4812  op44  store          i32:L16  i64:L1  i64:K0=0
     1359  s4816  op132 add            i32:L18  i32:L3  i32:K50=4294967292
     1360  s4820  op192                i32:L17  i32:L13  i32:L18
     1361  s4824  op10                 i64:L17  i32:L17
     1362  s4827  op91                 i64:L17  i64:L17  i64:K6=15
     1363  s4831  op132 add            i64:L16  i64:L10  i64:L17
     1364  s4835  op204 load           i32:L16  i64:L16  i64:K0=0
     1365  s4839  op44  store          i32:L16  i64:L1  i64:K1=1
     1366  s4843  op132 add            i32:L15  i32:L3  i32:K51=4294967288
     1367  s4847  op163 assign         i32:L3  i32:L15
     1368  s4850  op132 add            i64:L15  i64:L1  i64:K2=2
     1369  s4854  op163 assign         i64:L1  i64:L15
     1370  s4857  op132 add            i32:L15  i32:L2  i32:K2=2
     1371  s4861  op163 assign         i32:L2  i32:L15
     1372  s4864  op163 assign         i32:L16  i32:L7
     1373  s4867  op55                 i32:L15  i32:L7  i32*:K165=1350  i32*:K176=1344
     1374  s4872  op163 assign         i32:L2  i32:K0=0
     1375  s4875  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1376  s4879  op163 assign         i32:L7  i32:K12=6
     1377  s4882  op235 global.get     i64:L15  i32:K1=1
     1378  s4885  op132 add            i64:L15  i64:L15  i64:K123=216
     1379  s4889  op142                i32:L15  i64:L15  i64:K0=0
     1380  s4893  op163 assign         i32:L13  i32:L15
     1381  s4896  op163 assign         i32:L3  i32:L15
     1382  s4899  op37  br             i32:K162=1395
     1383  s4901  op235 global.get     i64:L16  i32:K1=1
     1384  s4904  op132 add            i64:L16  i64:L16  i64:K23=104
     1385  s4908  op163 assign         i32:L18  i32:L3
     1386  s4911  op192                i32:L17  i32:L13  i32:L3
     1387  s4915  op10                 i64:L17  i32:L17
     1388  s4918  op91                 i64:L17  i64:L17  i64:K6=15
     1389  s4922  op132 add            i64:L16  i64:L16  i64:L17
     1390  s4926  op204 load           i32:L16  i64:L16  i64:K0=0
     1391  s4930  op44  store          i32:L16  i64:L1  i64:K0=0
     1392  s4934  op132 add            i64:L15  i64:L1  i64:K1=1
     1393  s4938  op163 assign         i64:L1  i64:L15
     1394  s4941  op37  br             i32:K174=1374
     1395  s4943  op163 assign         i32:L14  i32:L7
     1396  s4946  op132 add            i32:L15  i32:L7  i32:K24=4294967295
     1397  s4950  op163 assign         i32:L7  i32:L15
     1398  s4953  op163 assign         i32:L12  i32:L2
     1399  s4956  op132 add            i32:L15  i32:L2  i32:K1=1
     1400  s4960  op163 assign         i32:L2  i32:L15
     1401  s4963  op106                i32:L15  i32:L3  i32:K6=15
     1402  s4967  op163 assign         i32:L11  i32:L15
     1403  s4970  op192                i32:L15  i32:L3  i32:K5=4
     1404  s4974  op163 assign         i32:L3  i32:L15
     1405  s4977  op163 assign         i32:L15  i32:L11
     1406  s4980  op22  br_if          i32:L11  i32:K162=1395  i32:K269=1407
     1407  s4984  op65                 i32:L15  i32:K9=7  i32:L12
     1408  s4988  op163 assign         i32:L3  i32:L15
     1409  s4991  op16                 i32:L16  i32:L15  i32:K0=0
     1410  s4995  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1411  s5000  op163 assign         i32:L7  i32:L15
     1412  s5003  op132 add            i64:L15  i64:L0  i64:K33=400
     1413  s5007  op163 assign         i64:L1  i64:L15
     1414  s5010  op163 assign         i32:L15  i32:L12
     1415  s5013  op110                i32:L12  i32:K12=6  i32*:K224=1416  i32*:K271=1426
     1416  s5018  op132 add            i32:L15  i32:L7  i32:L2
     1417  s5022  op163 assign         i32:L2  i32:L15
     1418  s5025  op91                 i32:L15  i32:L15  i32:K1=1
     1419  s5029  op163 assign         i32:L11  i32:L15
     1420  s5032  op132 add            i32:L15  i32:L7  i32:L12
     1421  s5036  op202                i32:L15  i32:L15  i32:K2=2
     1422  s5040  op163 assign         i32:L3  i32:L15
     1423  s5043  op163 assign         i32:L15  i32:L7
     1424  s5046  op65                 i32:L16  i32:K0=0  i32:L12
     1425  s5050  op152                i32:L7  i32:L16  i32*:K155=1435  i32*:K273=1437
     1426  s5055  op132 add            i64:L15  i64:L0  i64:K33=400
     1427  s5059  op10                 i64:L16  i32:L3
     1428  s5062  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K22=48  i64:L16
     1429  s5065  op132 add            i64:L15  i64:L0  i64:K33=400
     1430  s5069  op10                 i64:L16  i32:L14
     1431  s5072  op132 add            i64:L15  i64:L15  i64:L16
     1432  s5076  op132 add            i64:L15  i64:L15  i64:K1=1
     1433  s5080  op163 assign         i64:L1  i64:L15
     1434  s5083  op37  br             i32:K224=1416
     1435  s5085  op163 assign         i32:L15  i32:L11
     1436  s5088  op22  br_if          i32:L11  i32:K274=1474  i32:K151=1465
     1437  s5092  op91                 i32:L15  i32:L2  i32:K49=2147483646
     1438  s5096  op163 assign         i32:L7  i32:L15
     1439  s5099  op163 assign         i32:L2  i32:K0=0
     1440  s5102  op37  br             i32:K147=1441
     1441  s5104  op235 global.get     i64:L16  i32:K1=1
     1442  s5107  op132 add            i64:L16  i64:L16  i64:K23=104
     1443  s5111  op163 assign         i64:L10  i64:L16
     1444  s5114  op192                i32:L17  i32:L13  i32:L3
     1445  s5118  op10                 i64:L17  i32:L17
     1446  s5121  op91                 i64:L17  i64:L17  i64:K6=15
     1447  s5125  op132 add            i64:L16  i64:L16  i64:L17
     1448  s5129  op204 load           i32:L16  i64:L16  i64:K0=0
     1449  s5133  op44  store          i32:L16  i64:L1  i64:K0=0
     1450  s5137  op132 add            i32:L18  i32:L3  i32:K50=4294967292
     1451  s5141  op192                i32:L17  i32:L13  i32:L18
     1452  s5145  op10                 i64:L17  i32:L17
     1453  s5148  op91                 i64:L17  i64:L17  i64:K6=15
     1454  s5152  op132 add            i64:L16  i64:L10  i64:L17
     1455  s5156  op204 load           i32:L16  i64:L16  i64:K0=0
     1456  s5160  op44  store          i32:L16  i64:L1  i64:K1=1
     1457  s5164  op132 add            i32:L15  i32:L3  i32:K51=4294967288
     1458  s5168  op163 assign         i32:L3  i32:L15
     1459  s5171  op132 add            i64:L15  i64:L1  i64:K2=2
     1460  s5175  op163 assign         i64:L1  i64:L15
     1461  s5178  op132 add            i32:L15  i32:L2  i32:K2=2
     1462  s5182  op163 assign         i32:L2  i32:L15
     1463  s5185  op163 assign         i32:L16  i32:L7
     1464  s5188  op55                 i32:L15  i32:L7  i32*:K147=1441  i32*:K155=1435
     1465  s5193  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1466  s5197  op132 add            i64:L15  i64:L0  i64:K10=2224
     1467  s5201  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K21=256
     1468  s5204  op132 add            i64:L15  i64:L0  i64:K13=912
     1469  s5208  op163 assign         i64:L1  i64:L15
     1470  s5211  op132 add            i64:L15  i64:L0  i64:K10=2224
     1471  s5215  op163 assign         i64:L4  i64:L15
     1472  s5218  op163 assign         i64:L10  i64:L15
     1473  s5221  op37  br             i32:K89=1486
     1474  s5223  op235 global.get     i64:L16  i32:K1=1
     1475  s5226  op132 add            i64:L16  i64:L16  i64:K23=104
     1476  s5230  op163 assign         i32:L18  i32:L3
     1477  s5233  op192                i32:L17  i32:L13  i32:L3
     1478  s5237  op10                 i64:L17  i32:L17
     1479  s5240  op91                 i64:L17  i64:L17  i64:K6=15
     1480  s5244  op132 add            i64:L16  i64:L16  i64:L17
     1481  s5248  op204 load           i32:L16  i64:L16  i64:K0=0
     1482  s5252  op44  store          i32:L16  i64:L1  i64:K0=0
     1483  s5256  op132 add            i64:L15  i64:L1  i64:K1=1
     1484  s5260  op163 assign         i64:L1  i64:L15
     1485  s5263  op37  br             i32:K151=1465
     1486  s5265  op204 load           i32:L16  i64:L1  i64:K0=0
     1487  s5269  op163 assign         i32:L3  i32:L16
     1488  s5272  op44  store          i32:L16  i64:L10  i64:K0=0
     1489  s5276  op132 add            i64:L15  i64:L10  i64:K1=1
     1490  s5280  op163 assign         i64:L10  i64:L15
     1491  s5283  op132 add            i64:L15  i64:L1  i64:K1=1
     1492  s5287  op163 assign         i64:L1  i64:L15
     1493  s5290  op163 assign         i32:L15  i32:L16
     1494  s5293  op22  br_if          i32:L16  i32:K89=1486  i32:K139=1495
     1495  s5297  op163 assign         i64:L1  i64:L4
     1496  s5300  op132 add            i64:L15  i64:L4  i64:K1=1
     1497  s5304  op163 assign         i64:L4  i64:L15
     1498  s5307  op204 load           i32:L15  i64:L1  i64:K0=0
     1499  s5311  op22  br_if          i32:L15  i32:K139=1495  i32:K279=1500
     1500  s5315  op235 global.get     i64:L16  i32:K1=1
     1501  s5318  op132 add            i64:L16  i64:L16  i64:K45=46
     1502  s5322  op163 assign         i64:L10  i64:L16
     1503  s5325  op142                i32:L16  i64:L16  i64:K0=0
     1504  s5329  op98                 i32:L16  i64:L1  i64:K0=0
     1505  s5333  op132 add            i64:L15  i64:L1  i64:K5=4
     1506  s5337  op132 add            i64:L16  i64:L10  i64:K5=4
     1507  s5341  op172                i32:L16  i64:L16  i64:K0=0
     1508  s5345  op195                i32:L16  i64:L15  i64:K0=0
     1509  s5349  op132 add            i64:L15  i64:L0  i64:K10=2224
     1510  s5353  op163 assign         i64:L10  i64:L15
     1511  s5356  op37  br             i32:K134=1512
     1512  s5358  op163 assign         i64:L1  i64:L10
     1513  s5361  op132 add            i64:L15  i64:L10  i64:K1=1
     1514  s5365  op163 assign         i64:L10  i64:L15
     1515  s5368  op204 load           i32:L15  i64:L1  i64:K0=0
     1516  s5372  op22  br_if          i32:L15  i32:K134=1512  i32:K282=1517
     1517  s5376  op132 add            i64:L15  i64:L0  i64:K25=656
     1518  s5380  op163 assign         i64:L10  i64:L15
     1519  s5383  op37  br             i32:K133=1520
     1520  s5385  op204 load           i32:L16  i64:L10  i64:K0=0
     1521  s5389  op163 assign         i32:L3  i32:L16
     1522  s5392  op44  store          i32:L16  i64:L1  i64:K0=0
     1523  s5396  op132 add            i64:L15  i64:L1  i64:K1=1
     1524  s5400  op163 assign         i64:L1  i64:L15
     1525  s5403  op132 add            i64:L15  i64:L10  i64:K1=1
     1526  s5407  op163 assign         i64:L10  i64:L15
     1527  s5410  op163 assign         i32:L15  i32:L16
     1528  s5413  op22  br_if          i32:L16  i32:K133=1520  i32:K284=1529
     1529  s5417  op132 add            i64:L15  i64:L0  i64:K10=2224
     1530  s5421  op163 assign         i64:L10  i64:L15
     1531  s5424  op37  br             i32:K131=1532
     1532  s5426  op163 assign         i64:L1  i64:L10
     1533  s5429  op132 add            i64:L15  i64:L10  i64:K1=1
     1534  s5433  op163 assign         i64:L10  i64:L15
     1535  s5436  op204 load           i32:L15  i64:L1  i64:K0=0
     1536  s5440  op22  br_if          i32:L15  i32:K131=1532  i32:K286=1537
     1537  s5444  op235 global.get     i64:L16  i32:K1=1
     1538  s5447  op132 add            i64:L16  i64:L16  i64:K45=46
     1539  s5451  op163 assign         i64:L10  i64:L16
     1540  s5454  op142                i32:L16  i64:L16  i64:K0=0
     1541  s5458  op98                 i32:L16  i64:L1  i64:K0=0
     1542  s5462  op132 add            i64:L15  i64:L1  i64:K5=4
     1543  s5466  op132 add            i64:L16  i64:L10  i64:K5=4
     1544  s5470  op172                i32:L16  i64:L16  i64:K0=0
     1545  s5474  op195                i32:L16  i64:L15  i64:K0=0
     1546  s5478  op132 add            i64:L15  i64:L0  i64:K10=2224
     1547  s5482  op163 assign         i64:L10  i64:L15
     1548  s5485  op37  br             i32:K127=1549
     1549  s5487  op163 assign         i64:L1  i64:L10
     1550  s5490  op132 add            i64:L15  i64:L10  i64:K1=1
     1551  s5494  op163 assign         i64:L10  i64:L15
     1552  s5497  op204 load           i32:L15  i64:L1  i64:K0=0
     1553  s5501  op22  br_if          i32:L15  i32:K127=1549  i32:K288=1554
     1554  s5505  op132 add            i64:L15  i64:L0  i64:K33=400
     1555  s5509  op163 assign         i64:L10  i64:L15
     1556  s5512  op37  br             i32:K124=1557
     1557  s5514  op204 load           i32:L16  i64:L10  i64:K0=0
     1558  s5518  op163 assign         i32:L3  i32:L16
     1559  s5521  op44  store          i32:L16  i64:L1  i64:K0=0
     1560  s5525  op132 add            i64:L15  i64:L1  i64:K1=1
     1561  s5529  op163 assign         i64:L1  i64:L15
     1562  s5532  op132 add            i64:L15  i64:L10  i64:K1=1
     1563  s5536  op163 assign         i64:L10  i64:L15
     1564  s5539  op163 assign         i32:L15  i32:L16
     1565  s5542  op22  br_if          i32:L16  i32:K124=1557  i32:K290=1566
     1566  s5546  op132 add            i64:L15  i64:L0  i64:K10=2224
     1567  s5550  op163 assign         i64:L10  i64:L15
     1568  s5553  op37  br             i32:K122=1569
     1569  s5555  op163 assign         i64:L1  i64:L10
     1570  s5558  op132 add            i64:L15  i64:L10  i64:K1=1
     1571  s5562  op163 assign         i64:L10  i64:L15
     1572  s5565  op204 load           i32:L15  i64:L1  i64:K0=0
     1573  s5569  op22  br_if          i32:L15  i32:K122=1569  i32:K292=1574
     1574  s5573  op235 global.get     i64:L16  i32:K1=1
     1575  s5576  op132 add            i64:L16  i64:L16  i64:K45=46
     1576  s5580  op163 assign         i64:L10  i64:L16
     1577  s5583  op142                i32:L16  i64:L16  i64:K0=0
     1578  s5587  op98                 i32:L16  i64:L1  i64:K0=0
     1579  s5591  op132 add            i64:L15  i64:L1  i64:K5=4
     1580  s5595  op132 add            i64:L16  i64:L10  i64:K5=4
     1581  s5599  op172                i32:L16  i64:L16  i64:K0=0
     1582  s5603  op195                i32:L16  i64:L15  i64:K0=0
     1583  s5607  op132 add            i64:L15  i64:L0  i64:K10=2224
     1584  s5611  op163 assign         i64:L10  i64:L15
     1585  s5614  op37  br             i32:K119=1586
     1586  s5616  op235 global.get     i64:L15  i32:K1=1
     1587  s5619  op163 assign         i64:L4  i64:L15
     1588  s5622  op163 assign         i64:L1  i64:L10
     1589  s5625  op132 add            i64:L15  i64:L10  i64:K1=1
     1590  s5629  op163 assign         i64:L10  i64:L15
     1591  s5632  op204 load           i32:L15  i64:L1  i64:K0=0
     1592  s5636  op22  br_if          i32:L15  i32:K119=1586  i32:K294=1593
     1593  s5640  op132 add            i64:L15  i64:L4  i64:K85=1040
     1594  s5644  op163 assign         i64:L10  i64:L15
     1595  s5647  op37  br             i32:K118=1596
     1596  s5649  op204 load           i32:L16  i64:L10  i64:K0=0
     1597  s5653  op163 assign         i32:L3  i32:L16
     1598  s5656  op44  store          i32:L16  i64:L1  i64:K0=0
     1599  s5660  op132 add            i64:L15  i64:L1  i64:K1=1
     1600  s5664  op163 assign         i64:L1  i64:L15
     1601  s5667  op132 add            i64:L15  i64:L10  i64:K1=1
     1602  s5671  op163 assign         i64:L10  i64:L15
     1603  s5674  op163 assign         i32:L15  i32:L16
     1604  s5677  op22  br_if          i32:L16  i32:K118=1596  i32:K296=1605
     1605  s5681  op4   call           i64:L15  i32:K7=8  i64:K0=0
     1606  s5684  op201                i32:L15  i64:L15
     1607  s5687  op4   call           void:-  i32:K58=13  i32:L15
     1608  s5690  op235 global.get     i64:L15  i32:K1=1
     1609  s5693  op163 assign         i64:L1  i64:L15
     1610  s5696  op132 add            i64:L15  i64:L0  i64:K10=2224
     1611  s5700  op132 add            i64:L16  i64:L0  i64:K10=2224
     1612  s5704  op4   call           i64:L16  i32:K64=9  i64:L16
     1613  s5707  op201                i32:L16  i64:L16
     1614  s5710  op163 assign         i32:L7  i32:L16
     1615  s5713  op132 add            i32:L16  i32:L16  i32:K15=16
     1616  s5717  op163 assign         i32:L2  i32:L16
     1617  s5720  op83                 i64:L16  i32:L16
     1618  s5723  op4   call           i64:L16  i32:K18=11  i64:L16
     1619  s5726  op163 assign         i64:L10  i64:L16
     1620  s5729  op132 add            i64:L17  i64:L1  i64:K87=240
     1621  s5733  op163 assign         i32:L18  i32:L7
     1622  s5736  op4   call           void:-  i32:K57=25  i64:L15  i64:L16  i64:L17  i32:L7
     1623  s5739  op163 assign         i32:L3  i32:K0=0
     1624  s5742  op132 add            i64:L15  i64:L0  i64:K3=1200
     1625  s5746  op4   call           i64:L15  i32:K4=18  i64:L15  i32:K0=0  i64:K27=512
     1626  s5749  op163 assign         i32:L16  i32:L2
     1627  s5752  op132 add            i64:L17  i64:L0  i64:K3=1200
     1628  s5756  op4   call           i32:L15  i32:K83=26  i64:L10  i32:L2  i64:L17  i32:K27=512
     1629  s5759  op204 load           i32:L15  i64:L0  i64:K3=1200
     1630  s5763  op22  br_if          i32:L15  i32:K297=1637  i32:K117=1631
     1631  s5767  op132 add            i64:L16  i64:L0  i64:K3=1200
     1632  s5771  op163 assign         i32:L17  i32:L3
     1633  s5774  op4   call           void:-  i32:K1=1  i32:K299=2999  i32:L7  i64:L16  i32:L3
     1634  s5777  op163 assign         i64:L15  i64:L10
     1635  s5780  op4   call           void:-  i32:K28=12  i64:L10
     1636  s5783  op37  br             i32:K141=1017
     1637  s5785  op132 add            i64:L15  i64:L0  i64:K3=1200
     1638  s5789  op163 assign         i64:L1  i64:L15
     1639  s5792  op37  br             i32:K116=1640
     1640  s5794  op132 add            i32:L15  i32:L3  i32:K1=1
     1641  s5798  op163 assign         i32:L3  i32:L15
     1642  s5801  op204 load           i32:L15  i64:L1  i64:K1=1
     1643  s5805  op163 assign         i32:L2  i32:L15
     1644  s5808  op132 add            i64:L15  i64:L1  i64:K1=1
     1645  s5812  op163 assign         i64:L1  i64:L15
     1646  s5815  op163 assign         i32:L15  i32:L2
     1647  s5818  op22  br_if          i32:L2  i32:K116=1640  i32:K117=1631
```
