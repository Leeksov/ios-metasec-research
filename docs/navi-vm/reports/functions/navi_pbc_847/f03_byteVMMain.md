# navi_pbc_847 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_847` |
| local index | 3 |
| wasm function index | 26  (after 23 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,144 bytes |
| record XOR key | 0x38 (shared by all sections) |

## Frame and locals

- locals: 42 in 4 groups — 18×i32, 0×i64, 24×i32, 0×i64
- frame: **5552 slots** (44416 bytes), from replaying `sub_31AC164`
- instructions: **1574**
- index-stream entries: 1576  (of which **2 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 36

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 503 | 32.0% | 24 | assign |
| `op132` | 376 | 23.9% | 32 | add |
| `op204` | 93 | 5.9% | 32 | load |
| `op22` | 81 | 5.1% | 32 | br_if |
| `op37` | 74 | 4.7% | 16 | br |
| `op4` | 71 | 4.5% | 24 | call |
| `op235` | 45 | 2.9% | 24 | global.get |
| `op55` | 39 | 2.5% | 40 |  |
| `op44` | 36 | 2.3% | 32 | store |
| `op180` | 34 | 2.2% | 32 |  |
| `op142` | 30 | 1.9% | 32 |  |
| `op91` | 27 | 1.7% | 32 |  |
| `op10` | 26 | 1.7% | 24 |  |
| `op192` | 20 | 1.3% | 32 |  |
| `op98` | 19 | 1.2% | 32 |  |
| `op150` | 18 | 1.1% | 32 |  |
| `op65` | 11 | 0.7% | 32 |  |
| `op195` | 9 | 0.6% | 32 |  |
| `op21` | 8 | 0.5% | 32 |  |
| `op202` | 7 | 0.4% | 32 |  |
| `op152` | 6 | 0.4% | 40 |  |
| `op106` | 5 | 0.3% | 32 |  |
| `op16` | 5 | 0.3% | 32 |  |
| `op110` | 5 | 0.3% | 40 |  |
| `op70` | 5 | 0.3% | 40 |  |
| `op201` | 4 | 0.3% | 24 |  |
| `op78` | 3 | 0.2% | 40 |  |
| `op172` | 2 | 0.1% | 32 |  |
| `op187` | 2 | 0.1% | 24 |  |
| `op83` | 2 | 0.1% | 24 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op158` | 2 | 0.1% | 40 |  |
| `op159` | 1 | 0.1% | 32 |  |
| `op19` | 1 | 0.1% | 16 | return |
| `op252` | 1 | 0.1% | 32 |  |
| `op20` | 1 | 0.1% | 40 |  |

## Calls

71 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 35 | s119 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 37 | s125 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 97 | s342 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 99 | s349 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 28 |
| 101 | s356 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 103 | s363 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 28 |
| 105 | s370 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 119 | s423 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 20 |
| 146 | s522 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 211, 215, 18, 7 |
| 167 | s593 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 170 | s603 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 28 |
| 171 | s606 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 176 | s623 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 259, 261, 18, 11 |
| 184 | s647 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 403 | s1436 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 406 | s1446 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 409 | s1457 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 411 | s1464 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 440 | s1570 | `op4` | i32 | `env.testFun98` | `() -> i32` | — |
| 446 | s1593 | `op4` | i32 | `env.testFun56` | `(i32, i64, i64, i32, i64, i64, i64) -> i32` | 18, 19, 20, 43, 21, 22, 23 |
| 493 | s1759 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 18, 19 |
| 648 | s2288 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 660 | s2333 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 20 |
| 714 | s2522 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 221, 193, 18, 3 |
| 734 | s2590 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 736 | s2597 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 28 |
| 738 | s2604 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 769 | s2714 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 820 | s2904 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 56 |
| 822 | s2911 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 56 |
| 825 | s2922 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 829 | s2936 | `op4` | i32 | `env.stat` | `(i64, i64) -> i32` | 18, 19 |
| 841 | s2979 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 843 | s2986 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 28 |
| 845 | s2993 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 847 | s3000 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 28 |
| 849 | s3007 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 851 | s3014 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 28 |
| 853 | s3021 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 889 | s3148 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 941 | s3341 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 944 | s3351 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 948 | s3364 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 960 | s3410 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 14, 19, 0 |
| 965 | s3428 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 222, 193, 18, 3 |
| 987 | s3500 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 989 | s3507 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 28 |
| 995 | s3529 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1033 | s3662 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 18, 19 |
| 1118 | s3958 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 18 |
| 1124 | s3977 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1128 | s3990 | `op4` | void | `func27` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 11 |
| 1131 | s4000 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 39 |
| 1134 | s4010 | `op4` | i32 | `func28` | `(i64, i32, i64, i32) -> i32` | 10, 3, 20, 39 |
| 1136 | s4018 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1165 | s4124 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 249, 11, 19, 3 |
| 1211 | s4285 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 18, 19 |
| 1302 | s4606 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 18, 19 |
| 1393 | s4927 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 18, 19 |
| 1432 | s5066 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 19 |
| 1531 | s5411 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1533 | s5417 | `op4` | void | `env.srand` | `(i32) -> void` | 18 |
| 1538 | s5434 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 19 |
| 1544 | s5453 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 19 |
| 1548 | s5466 | `op4` | void | `func27` | `(i64, i64, i64, i32) -> void` | 18, 19, 20, 7 |
| 1551 | s5476 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 14 |
| 1554 | s5486 | `op4` | i32 | `func28` | `(i64, i32, i64, i32) -> i32` | 10, 2, 20, 14 |
| 1559 | s5504 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 294, 7, 19, 3 |
| 1561 | s5510 | `op4` | void | `env.free` | `(i64) -> void` | 10 |

Callees, by frequency: `env.memset`×27, `env.testFun7`×6, `env.testFun54`×3, `env.snprintf`×3, `env.time`×3, `env.testFun53`×2, `env.testFun55`×2, `env.testFun36`×2, `env.testFun3`×2, `env.testFun5`×2, `env.testFun37`×2, `env.stat`×2, `env.testFun13`×2, `env.strlen`×2, `env.malloc`×2, `func27`×2, `func28`×2, `env.free`×2, `env.testFun98`×1, `env.testFun56`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [984]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L18  i32:K0=0
        1  s3     op65                 i64:L18  i64:L18  i64:K84=2400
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
       13  s44    op22  br_if          i32:L2  i32:K29=14  i32:K13=16
       14  s48    op163 assign         i32:L18  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K89=163  i32*:K100=165
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L18  i32:K11=3  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L18
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L18  i32:K17=5
       22  s74    op163 assign         i32:L7  i32:L18
       23  s77    op22  br_if          i32:L18  i32:K64=35  i32:K24=24
       24  s81    op235 global.get     i64:L18  i32:K1=1
       25  s84    op163 assign         i64:L1  i64:L18
       26  s87    op132 add            i64:L18  i64:L18  i64:K113=232
       27  s91    op180                i64:L6  i64:L18  i64:K0=0
       28  s95    op132 add            i64:L18  i64:L1  i64:K314=224
       29  s99    op163 assign         i64:L19  i64:L5
       30  s102   op180                i64:L5  i64:L18  i64:K0=0
       31  s106   op163 assign         i32:L3  i32:K0=0
       32  s109   op163 assign         i32:L2  i32:K0=0
       33  s112   op163 assign         i64:L18  i64:L5
       34  s115   op22  br_if          i64:L5  i32:K311=74  i32:K71=72
       35  s119   op4   call           i64:L18  i32:K11=3  i32:L2
       36  s122   op163 assign         i64:L6  i64:L18
       37  s125   op4   call           i64:L18  i32:K4=4  i32:L2
       38  s128   op163 assign         i64:L8  i64:L18
       39  s131   op22  br_if          i64:L18  i32:K40=44  i32:K30=40
       40  s135   op132 add            i32:L18  i32:L2  i32:K1=1
       41  s139   op163 assign         i32:L2  i32:L18
       42  s142   op163 assign         i32:L19  i32:L7
       43  s145   op55                 i32:L18  i32:L7  i32*:K64=35  i32*:K305=70
       44  s150   op204 load           i32:L18  i64:L8  i64:K0=0
       45  s154   op163 assign         i32:L3  i32:L18
       46  s157   op22  br_if          i32:L18  i32:K37=47  i32:K30=40
       47  s161   op235 global.get     i64:L18  i32:K1=1
       48  s164   op132 add            i64:L18  i64:L18  i64:K61=64
       49  s168   op132 add            i64:L18  i64:L18  i64:K1=1
       50  s172   op163 assign         i64:L1  i64:L18
       51  s175   op163 assign         i64:L9  i64:K304=38
       52  s178   op132 add            i64:L18  i64:L8  i64:K1=1
       53  s182   op163 assign         i64:L8  i64:L18
       54  s185   op163 assign         i64:L10  i64:L18
       55  s188   op163 assign         i32:L18  i32:L3
       56  s191   op55                 i32:L3  i32:K27=85  i32*:K40=44  i32*:K60=57
       57  s196   op204 load           i32:L18  i64:L10  i64:K0=0
       58  s200   op163 assign         i32:L3  i32:L18
       59  s203   op204 load           i32:L19  i64:L1  i64:K0=0
       60  s207   op55                 i32:L18  i32:L19  i32*:K40=44  i32*:K63=61
       61  s212   op163 assign         i32:L18  i32:L3
       62  s215   op22  br_if          i32:L3  i32:K114=63  i32:K24=24
       63  s219   op132 add            i64:L18  i64:L10  i64:K1=1
       64  s223   op163 assign         i64:L10  i64:L18
       65  s226   op132 add            i64:L18  i64:L1  i64:K1=1
       66  s230   op163 assign         i64:L1  i64:L18
       67  s233   op132 add            i64:L18  i64:L9  i64:K79=18446744073709551615
       68  s237   op163 assign         i64:L9  i64:L18
       69  s240   op55                 i64:L18  i64:K0=0  i32*:K60=57  i32*:K24=24
       70  s245   op163 assign         i64:L6  i64:K0=0
       71  s248   op37  br             i32:K24=24
       72  s250   op163 assign         i64:L18  i64:L6
       73  s253   op22  br_if          i64:L6  i32:K301=122  i32:K72=95
       74  s257   op163 assign         i32:L2  i32:K123=2646960009
       75  s260   op37  br             i32:K133=76
       76  s262   op202                i64:L19  i64:L4  i64:K2=2
       77  s266   op132 add            i64:L18  i64:L5  i64:L19
       78  s270   op163 assign         i64:L1  i64:L18
       79  s273   op132 add            i64:L18  i64:L18  i64:K34=12
       80  s277   op142                i32:L18  i64:L18  i64:K0=0
       81  s281   op132 add            i64:L19  i64:L1  i64:K9=8
       82  s285   op142                i32:L19  i64:L19  i64:K0=0
       83  s289   op132 add            i64:L20  i64:L1  i64:K4=4
       84  s293   op142                i32:L20  i64:L20  i64:K0=0
       85  s297   op142                i32:L21  i64:L1  i64:K0=0
       86  s301   op163 assign         i32:L22  i32:L2
       87  s304   op21                 i32:L21  i32:L21  i32:L2
       88  s308   op21                 i32:L20  i32:L20  i32:L21
       89  s312   op21                 i32:L19  i32:L19  i32:L20
       90  s316   op21                 i32:L18  i32:L18  i32:L19
       91  s320   op163 assign         i32:L2  i32:L18
       92  s323   op132 add            i64:L18  i64:L4  i64:K4=4
       93  s327   op163 assign         i64:L4  i64:L18
       94  s330   op55                 i64:L18  i64:K39=1024  i32*:K133=76  i32*:K71=72
       95  s335   op163 assign         i32:L7  i32:K0=0
       96  s338   op132 add            i64:L18  i64:L0  i64:K8=2144
       97  s342   op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
       98  s345   op132 add            i64:L18  i64:L0  i64:K8=2144
       99  s349   op4   call           i32:L18  i32:K9=8  i64:L18  i32:K28=200
      100  s352   op132 add            i64:L18  i64:L0  i64:K7=864
      101  s356   op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      102  s359   op132 add            i64:L18  i64:L0  i64:K7=864
      103  s363   op4   call           i32:L18  i32:K12=7  i64:L18  i32:K28=200
      104  s366   op132 add            i64:L18  i64:L0  i64:K3=1120
      105  s370   op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K14=512
      106  s373   op132 add            i64:L18  i64:L0  i64:K46=84
      107  s377   op98                 i32:L3  i64:L18  i64:K0=0
      108  s381   op132 add            i64:L18  i64:L0  i64:K243=80
      109  s385   op98                 i32:L2  i64:L18  i64:K0=0
      110  s389   op235 global.get     i64:L18  i32:K1=1
      111  s392   op163 assign         i64:L1  i64:L18
      112  s395   op132 add            i64:L19  i64:L0  i64:K7=864
      113  s399   op180                i64:L19  i64:L0  i64:K71=72
      114  s403   op132 add            i64:L19  i64:L0  i64:K8=2144
      115  s407   op180                i64:L19  i64:L0  i64:K61=64
      116  s411   op132 add            i64:L18  i64:L0  i64:K3=1120
      117  s415   op132 add            i64:L19  i64:L1  i64:K13=16
      118  s419   op132 add            i64:L20  i64:L0  i64:K61=64
      119  s423   op4   call           i32:L18  i32:K31=18  i64:L18  i64:K14=512  i64:L19  i64:L20
      120  s426   op204 load           i32:L18  i64:L0  i64:K3=1120
      121  s430   op22  br_if          i32:L18  i32:K230=152  i32:K56=144
      122  s434   op163 assign         i32:L3  i32:K123=2646960009
      123  s437   op163 assign         i64:L10  i64:K0=0
      124  s440   op37  br             i32:K200=125
      125  s442   op202                i64:L19  i64:L10  i64:K2=2
      126  s446   op132 add            i64:L18  i64:L6  i64:L19
      127  s450   op163 assign         i64:L1  i64:L18
      128  s453   op132 add            i64:L18  i64:L18  i64:K34=12
      129  s457   op142                i32:L18  i64:L18  i64:K0=0
      130  s461   op132 add            i64:L19  i64:L1  i64:K9=8
      131  s465   op142                i32:L19  i64:L19  i64:K0=0
      132  s469   op132 add            i64:L20  i64:L1  i64:K4=4
      133  s473   op142                i32:L20  i64:L20  i64:K0=0
      134  s477   op142                i32:L21  i64:L1  i64:K0=0
      135  s481   op163 assign         i32:L22  i32:L3
      136  s484   op21                 i32:L21  i32:L21  i32:L3
      137  s488   op21                 i32:L20  i32:L20  i32:L21
      138  s492   op21                 i32:L19  i32:L19  i32:L20
      139  s496   op21                 i32:L18  i32:L18  i32:L19
      140  s500   op163 assign         i32:L3  i32:L18
      141  s503   op132 add            i64:L18  i64:L10  i64:K4=4
      142  s507   op163 assign         i64:L10  i64:L18
      143  s510   op55                 i64:L18  i64:K39=1024  i32*:K200=125  i32*:K72=95
      144  s515   op132 add            i64:L18  i64:L0  i64:K3=1120
      145  s519   op163 assign         i32:L19  i32:L7
      146  s522   op4   call           void:-  i32:K2=2  i32:K211=2001  i32:K215=2501030  i64:L18  i32:L7
      147  s525   op235 global.get     i64:L18  i32:K1=1
      148  s528   op132 add            i64:L18  i64:L18  i64:K42=208
      149  s532   op142                i32:L18  i64:L18  i64:K0=0
      150  s536   op163 assign         i32:L3  i32:L18
      151  s539   op37  br             i32:K29=14
      152  s541   op132 add            i64:L18  i64:L0  i64:K3=1120
      153  s545   op163 assign         i64:L1  i64:L18
      154  s548   op37  br             i32:K180=155
      155  s550   op132 add            i32:L18  i32:L7  i32:K1=1
      156  s554   op163 assign         i32:L7  i32:L18
      157  s557   op204 load           i32:L18  i64:L1  i64:K1=1
      158  s561   op163 assign         i32:L3  i32:L18
      159  s564   op132 add            i64:L18  i64:L1  i64:K1=1
      160  s568   op163 assign         i64:L1  i64:L18
      161  s571   op163 assign         i32:L18  i32:L3
      162  s574   op22  br_if          i32:L3  i32:K180=155  i32:K56=144
      163  s578   op163 assign         i32:L18  i32:L3
      164  s581   op55                 i32:L3  i32:K11=3  i32*:K174=393  i32*:K257=395
      165  s586   op163 assign         i32:L11  i32:K0=0
      166  s589   op132 add            i64:L18  i64:L0  i64:K3=1120
      167  s593   op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K14=512
      168  s596   op235 global.get     i64:L18  i32:K1=1
      169  s599   op132 add            i64:L18  i64:L18  i64:K66=240
      170  s603   op4   call           i32:L18  i32:K48=10  i64:L18  i32:K28=200
      171  s606   op4   call           i32:L18  i32:K17=5
      172  s609   op163 assign         i32:L12  i32:L18
      173  s612   op22  br_if          i32:L18  i32:K258=182  i32:K65=174
      174  s616   op132 add            i64:L18  i64:L0  i64:K3=1120
      175  s620   op163 assign         i32:L19  i32:L11
      176  s623   op4   call           void:-  i32:K2=2  i32:K259=2002  i32:K261=2501150  i64:L18  i32:L11
      177  s626   op235 global.get     i64:L18  i32:K1=1
      178  s629   op132 add            i64:L18  i64:L18  i64:K42=208
      179  s633   op142                i32:L18  i64:L18  i64:K0=0
      180  s637   op163 assign         i32:L3  i32:L18
      181  s640   op37  br             i32:K89=163
      182  s642   op163 assign         i32:L2  i32:K0=0
      183  s645   op37  br             i32:K152=184
      184  s647   op4   call           i64:L18  i32:K4=4  i32:L2
      185  s650   op163 assign         i64:L6  i64:L18
      186  s653   op163 assign         i64:L1  i64:L18
      187  s656   op22  br_if          i64:L18  i32:K22=192  i32:K35=188
      188  s660   op132 add            i32:L18  i32:L2  i32:K1=1
      189  s664   op163 assign         i32:L2  i32:L18
      190  s667   op163 assign         i32:L19  i32:L12
      191  s670   op55                 i32:L18  i32:L12  i32*:K152=184  i32*:K270=379
      192  s675   op163 assign         i64:L10  i64:L1
      193  s678   op204 load           i32:L18  i64:L1  i64:K0=0
      194  s682   op163 assign         i32:L3  i32:L18
      195  s685   op22  br_if          i32:L18  i32:K272=196  i32:K28=200
      196  s689   op132 add            i64:L18  i64:L10  i64:K1=1
      197  s693   op163 assign         i64:L1  i64:L18
      198  s696   op163 assign         i32:L18  i32:L3
      199  s699   op55                 i32:L3  i32:K37=47  i32*:K22=192  i32*:K276=365
      200  s704   op163 assign         i64:L18  i64:L6
      201  s707   op163 assign         i64:L9  i64:L6
      202  s710   op37  br             i32:K67=214
      203  s712   op163 assign         i64:L18  i64:L1
      204  s715   op195                i32:K141=124  i64:L1  i64:K0=0
      205  s719   op37  br             i32:K35=188
      206  s721   op163 assign         i32:L3  i32:K0=0
      207  s724   op163 assign         i64:L1  i64:L6
      208  s727   op204 load           i32:L18  i64:L6  i64:K0=0
      209  s731   op22  br_if          i32:L18  i32:K140=335  i32:K135=328
      210  s735   op163 assign         i64:L19  i64:L1
      211  s738   op132 add            i64:L18  i64:L6  i64:L1
      212  s742   op163 assign         i64:L1  i64:L18
      213  s745   op37  br             i32:K134=285
      214  s747   op204 load           i32:L18  i64:L9  i64:K0=0
      215  s751   op163 assign         i32:L3  i32:L18
      216  s754   op22  br_if          i32:L18  i32:K283=217  i32:K285=227
      217  s758   op235 global.get     i64:L18  i32:K1=1
      218  s761   op132 add            i64:L18  i64:L18  i64:K0=0
      219  s765   op132 add            i64:L18  i64:L18  i64:K1=1
      220  s769   op163 assign         i64:L1  i64:L18
      221  s772   op163 assign         i64:L4  i64:K29=14
      222  s775   op132 add            i64:L18  i64:L9  i64:K1=1
      223  s779   op163 assign         i64:L9  i64:L18
      224  s782   op163 assign         i64:L10  i64:L18
      225  s785   op163 assign         i32:L18  i32:L3
      226  s788   op55                 i32:L3  i32:K37=47  i32*:K67=214  i32*:K52=260
      227  s793   op163 assign         i64:L18  i64:L6
      228  s796   op163 assign         i64:L1  i64:L6
      229  s799   op37  br             i32:K26=230
      230  s801   op163 assign         i64:L10  i64:L1
      231  s804   op204 load           i32:L18  i64:L1  i64:K0=0
      232  s808   op163 assign         i32:L3  i32:L18
      233  s811   op22  br_if          i32:L18  i32:K316=234  i32:K320=206
      234  s815   op132 add            i64:L18  i64:L10  i64:K1=1
      235  s819   op163 assign         i64:L1  i64:L18
      236  s822   op163 assign         i32:L18  i32:L3
      237  s825   op55                 i32:L3  i32:K37=47  i32*:K26=230  i32*:K328=238
      238  s830   op204 load           i32:L18  i64:L1  i64:K0=0
      239  s834   op55                 i32:L18  i32:K334=112  i32*:K26=230  i32*:K66=240
      240  s839   op204 load           i32:L18  i64:L10  i64:K2=2
      241  s843   op55                 i32:L18  i32:K88=114  i32*:K26=230  i32*:K207=242
      242  s848   op204 load           i32:L18  i64:L10  i64:K11=3
      243  s852   op55                 i32:L18  i32:K82=105  i32*:K26=230  i32*:K216=244
      244  s857   op204 load           i32:L18  i64:L10  i64:K4=4
      245  s861   op55                 i32:L18  i32:K344=118  i32*:K26=230  i32*:K343=246
      246  s866   op204 load           i32:L18  i64:L10  i64:K17=5
      247  s870   op55                 i32:L18  i32:K342=97  i32*:K26=230  i32*:K341=248
      248  s875   op204 load           i32:L18  i64:L10  i64:K10=6
      249  s879   op55                 i32:L18  i32:K339=116  i32*:K26=230  i32*:K336=250
      250  s884   op204 load           i32:L18  i64:L10  i64:K12=7
      251  s888   op55                 i32:L18  i32:K335=101  i32*:K26=230  i32*:K49=252
      252  s893   op204 load           i32:L18  i64:L10  i64:K9=8
      253  s897   op55                 i32:L18  i32:K37=47  i32*:K26=230  i32*:K333=254
      254  s902   op163 assign         i32:L3  i32:K0=0
      255  s905   op163 assign         i64:L1  i64:L6
      256  s908   op204 load           i32:L18  i64:L6  i64:K0=0
      257  s912   op22  br_if          i32:L18  i32:K94=274  i32:K329=258
      258  s916   op163 assign         i64:L1  i64:K0=0
      259  s919   op37  br             i32:K96=210
      260  s921   op204 load           i32:L18  i64:L10  i64:K0=0
      261  s925   op163 assign         i32:L3  i32:L18
      262  s928   op204 load           i32:L19  i64:L1  i64:K0=0
      263  s932   op55                 i32:L18  i32:L19  i32*:K67=214  i32*:K78=264
      264  s937   op163 assign         i32:L18  i32:L3
      265  s940   op22  br_if          i32:L3  i32:K98=266  i32:K35=188
      266  s944   op132 add            i64:L18  i64:L10  i64:K1=1
      267  s948   op163 assign         i64:L10  i64:L18
      268  s951   op132 add            i64:L18  i64:L1  i64:K1=1
      269  s955   op163 assign         i64:L1  i64:L18
      270  s958   op132 add            i64:L18  i64:L4  i64:K79=18446744073709551615
      271  s962   op163 assign         i64:L4  i64:L18
      272  s965   op187                i32:L18  i64:L18
      273  s968   op22  br_if          i32:L18  i32:K35=188  i32:K52=260
      274  s972   op132 add            i32:L18  i32:L3  i32:K1=1
      275  s976   op163 assign         i32:L3  i32:L18
      276  s979   op204 load           i32:L18  i64:L1  i64:K1=1
      277  s983   op163 assign         i32:L7  i32:L18
      278  s986   op132 add            i64:L18  i64:L1  i64:K1=1
      279  s990   op163 assign         i64:L1  i64:L18
      280  s993   op163 assign         i32:L18  i32:L7
      281  s996   op22  br_if          i32:L7  i32:K94=274  i32:K327=282
      282  s1000  op10                 i64:L18  i32:L3
      283  s1003  op163 assign         i64:L1  i64:L18
      284  s1006  op37  br             i32:K96=210
      285  s1008  op163 assign         i64:L10  i64:L1
      286  s1011  op132 add            i64:L18  i64:L1  i64:K79=18446744073709551615
      287  s1015  op163 assign         i64:L1  i64:L18
      288  s1018  op204 load           i32:L18  i64:L18  i64:K0=0
      289  s1022  op55                 i32:L18  i32:K37=47  i32*:K134=285  i32*:K324=290
      290  s1027  op163 assign         i32:L3  i32:K0=0
      291  s1030  op37  br             i32:K101=292
      292  s1032  op132 add            i32:L18  i32:L3  i32:K1=1
      293  s1036  op163 assign         i32:L3  i32:L18
      294  s1039  op204 load           i32:L18  i64:L1  i64:K1=1
      295  s1043  op163 assign         i32:L7  i32:L18
      296  s1046  op132 add            i64:L18  i64:L1  i64:K1=1
      297  s1050  op163 assign         i64:L1  i64:L18
      298  s1053  op163 assign         i32:L18  i32:L7
      299  s1056  op22  br_if          i32:L7  i32:K101=292  i32:K322=300
      300  s1060  op132 add            i64:L18  i64:L0  i64:K3=1120
      301  s1064  op163 assign         i64:L4  i64:L18
      302  s1067  op163 assign         i32:L19  i32:L11
      303  s1070  op132 add            i32:L18  i32:L3  i32:L11
      304  s1074  op163 assign         i32:L11  i32:L18
      305  s1077  op158                i32:L18  i32:K103=499  i32*:K35=188  i32*:K104=306
      306  s1082  op163 assign         i64:L1  i64:L4
      307  s1085  op132 add            i64:L18  i64:L4  i64:K1=1
      308  s1089  op163 assign         i64:L4  i64:L18
      309  s1092  op204 load           i32:L18  i64:L1  i64:K0=0
      310  s1096  op22  br_if          i32:L18  i32:K104=306  i32:K105=311
      311  s1100  op204 load           i32:L19  i64:L10  i64:K0=0
      312  s1104  op163 assign         i32:L3  i32:L19
      313  s1107  op44  store          i32:L19  i64:L1  i64:K0=0
      314  s1111  op132 add            i64:L18  i64:L1  i64:K1=1
      315  s1115  op163 assign         i64:L1  i64:L18
      316  s1118  op132 add            i64:L18  i64:L10  i64:K1=1
      317  s1122  op163 assign         i64:L10  i64:L18
      318  s1125  op163 assign         i32:L18  i32:L19
      319  s1128  op22  br_if          i32:L19  i32:K105=311  i32:K321=320
      320  s1132  op132 add            i64:L18  i64:L0  i64:K3=1120
      321  s1136  op163 assign         i64:L10  i64:L18
      322  s1139  op37  br             i32:K107=323
      323  s1141  op163 assign         i64:L1  i64:L10
      324  s1144  op132 add            i64:L18  i64:L10  i64:K1=1
      325  s1148  op163 assign         i64:L10  i64:L18
      326  s1151  op204 load           i32:L18  i64:L1  i64:K0=0
      327  s1155  op22  br_if          i32:L18  i32:K107=323  i32:K108=203
      328  s1159  op132 add            i64:L18  i64:L0  i64:K3=1120
      329  s1163  op163 assign         i64:L10  i64:L18
      330  s1166  op163 assign         i32:L19  i32:L3
      331  s1169  op132 add            i32:L18  i32:L11  i32:L3
      332  s1173  op132 add            i32:L18  i32:L18  i32:K1=1
      333  s1177  op163 assign         i32:L11  i32:L18
      334  s1180  op158                i32:L18  i32:K103=499  i32*:K35=188  i32*:K109=343
      335  s1185  op132 add            i32:L18  i32:L3  i32:K1=1
      336  s1189  op163 assign         i32:L3  i32:L18
      337  s1192  op204 load           i32:L18  i64:L1  i64:K1=1
      338  s1196  op163 assign         i32:L7  i32:L18
      339  s1199  op132 add            i64:L18  i64:L1  i64:K1=1
      340  s1203  op163 assign         i64:L1  i64:L18
      341  s1206  op163 assign         i32:L18  i32:L7
      342  s1209  op22  br_if          i32:L7  i32:K140=335  i32:K135=328
      343  s1213  op163 assign         i64:L1  i64:L10
      344  s1216  op132 add            i64:L18  i64:L10  i64:K1=1
      345  s1220  op163 assign         i64:L10  i64:L18
      346  s1223  op204 load           i32:L18  i64:L1  i64:K0=0
      347  s1227  op22  br_if          i32:L18  i32:K109=343  i32:K77=348
      348  s1231  op204 load           i32:L19  i64:L6  i64:K0=0
      349  s1235  op163 assign         i32:L3  i32:L19
      350  s1238  op44  store          i32:L19  i64:L1  i64:K0=0
      351  s1242  op132 add            i64:L18  i64:L1  i64:K1=1
      352  s1246  op163 assign         i64:L1  i64:L18
      353  s1249  op132 add            i64:L18  i64:L6  i64:K1=1
      354  s1253  op163 assign         i64:L6  i64:L18
      355  s1256  op163 assign         i32:L18  i32:L19
      356  s1259  op22  br_if          i32:L19  i32:K77=348  i32:K319=357
      357  s1263  op132 add            i64:L18  i64:L0  i64:K3=1120
      358  s1267  op163 assign         i64:L10  i64:L18
      359  s1270  op37  br             i32:K76=360
      360  s1272  op163 assign         i64:L1  i64:L10
      361  s1275  op132 add            i64:L18  i64:L10  i64:K1=1
      362  s1279  op163 assign         i64:L10  i64:L18
      363  s1282  op204 load           i32:L18  i64:L1  i64:K0=0
      364  s1286  op22  br_if          i32:L18  i32:K76=360  i32:K108=203
      365  s1290  op204 load           i32:L18  i64:L1  i64:K0=0
      366  s1294  op55                 i32:L18  i32:K315=117  i32*:K22=192  i32*:K303=367
      367  s1299  op204 load           i32:L18  i64:L10  i64:K2=2
      368  s1303  op55                 i32:L18  i32:K302=115  i32*:K22=192  i32*:K300=369
      369  s1308  op204 load           i32:L18  i64:L10  i64:K11=3
      370  s1312  op55                 i32:L18  i32:K88=114  i32*:K22=192  i32*:K299=371
      371  s1317  op204 load           i32:L18  i64:L10  i64:K4=4
      372  s1321  op55                 i32:L18  i32:K37=47  i32*:K22=192  i32*:K298=373
      373  s1326  op204 load           i32:L18  i64:L10  i64:K17=5
      374  s1330  op55                 i32:L18  i32:K297=108  i32*:K22=192  i32*:K296=375
      375  s1335  op204 load           i32:L18  i64:L10  i64:K10=6
      376  s1339  op55                 i32:L18  i32:K82=105  i32*:K22=192  i32*:K295=377
      377  s1344  op204 load           i32:L18  i64:L10  i64:K12=7
      378  s1348  op55                 i32:L18  i32:K293=98  i32*:K22=192  i32*:K35=188
      379  s1353  op163 assign         i32:L11  i32:K0=0
      380  s1356  op204 load           i32:L18  i64:L0  i64:K3=1120
      381  s1360  op22  br_if          i32:L18  i32:K291=382  i32:K65=174
      382  s1364  op132 add            i64:L18  i64:L0  i64:K3=1120
      383  s1368  op163 assign         i64:L1  i64:L18
      384  s1371  op37  br             i32:K124=385
      385  s1373  op132 add            i32:L18  i32:L11  i32:K1=1
      386  s1377  op163 assign         i32:L11  i32:L18
      387  s1380  op204 load           i32:L18  i64:L1  i64:K1=1
      388  s1384  op163 assign         i32:L3  i32:L18
      389  s1387  op132 add            i64:L18  i64:L1  i64:K1=1
      390  s1391  op163 assign         i64:L1  i64:L18
      391  s1394  op163 assign         i32:L18  i32:L3
      392  s1397  op22  br_if          i32:L3  i32:K124=385  i32:K65=174
      393  s1401  op163 assign         i32:L18  i32:L3
      394  s1404  op55                 i32:L3  i32:K4=4  i32*:K125=731  i32*:K289=733
      395  s1409  op235 global.get     i64:L18  i32:K1=1
      396  s1412  op132 add            i64:L18  i64:L18  i64:K113=232
      397  s1416  op150                i64:L18  i64:L18  i64:K0=0
      398  s1420  op163 assign         i64:L6  i64:L18
      399  s1423  op22  br_if          i64:L18  i32:K287=415  i32:K73=400
      400  s1427  op235 global.get     i64:L18  i32:K1=1
      401  s1430  op163 assign         i64:L10  i64:L18
      402  s1433  op163 assign         i32:L3  i32:K0=0
      403  s1436  op4   call           i64:L18  i32:K11=3  i32:K0=0
      404  s1439  op163 assign         i64:L1  i64:L18
      405  s1442  op132 add            i64:L18  i64:L10  i64:K129=216
      406  s1446  op4   call           i64:L19  i32:K38=11  i64:K0=0
      407  s1449  op180                i64:L19  i64:L18  i64:K0=0
      408  s1453  op132 add            i64:L18  i64:L0  i64:K8=2144
      409  s1457  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      410  s1460  op132 add            i64:L18  i64:L0  i64:K7=864
      411  s1464  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      412  s1467  op142                i32:L18  i64:L1  i64:K13=16
      413  s1471  op163 assign         i32:L11  i32:L18
      414  s1474  op22  br_if          i32:L18  i32:K281=663  i32:K132=646
      415  s1478  op142                i32:L18  i64:L6  i64:K13=16
      416  s1482  op163 assign         i32:L3  i32:L18
      417  s1485  op22  br_if          i32:L18  i32:K280=418  i32:K73=400
      418  s1489  op132 add            i64:L18  i64:L6  i64:K16=32
      419  s1493  op163 assign         i64:L9  i64:L18
      420  s1496  op132 add            i64:L18  i64:L0  i64:K3=1120
      421  s1500  op159                i64:L18  i64:L18  i64:K1=1
      422  s1504  op163 assign         i64:L8  i64:L18
      423  s1507  op132 add            i64:L18  i64:L0  i64:K70=1136
      424  s1511  op163 assign         i64:L5  i64:L18
      425  s1514  op163 assign         i32:L13  i32:K0=0
      426  s1517  op37  br             i32:K136=427
      427  s1519  op142                i32:L18  i64:L9  i64:K0=0
      428  s1523  op55                 i32:L18  i32:K348=25  i32*:K138=429  i32*:K277=436
      429  s1528  op142                i64:L19  i64:L9  i64:K4=4
      430  s1532  op132 add            i64:L18  i64:L9  i64:L19
      431  s1536  op163 assign         i64:L9  i64:L18
      432  s1539  op132 add            i32:L18  i32:L13  i32:K1=1
      433  s1543  op163 assign         i32:L13  i32:L18
      434  s1546  op163 assign         i32:L19  i32:L3
      435  s1549  op20                 i32:L18  i32:L3  i32*:K136=427  i32*:K73=400
      436  s1554  op150                i64:L19  i64:L9  i64:K24=24
      437  s1558  op132 add            i64:L19  i64:L19  i64:L6
      438  s1562  op180                i64:L19  i64:L0  i64:K8=2144
      439  s1566  op98                 i32:K43=9  i64:L0  i64:K21=352
      440  s1570  op4   call           i32:L18  i32:K1=1
      441  s1573  op132 add            i64:L19  i64:L0  i64:K8=2144
      442  s1577  op132 add            i64:L20  i64:L0  i64:K7=864
      443  s1581  op132 add            i64:L21  i64:L0  i64:K3=1120
      444  s1585  op132 add            i64:L22  i64:L0  i64:K21=352
      445  s1589  op132 add            i64:L23  i64:L0  i64:K20=608
      446  s1593  op4   call           i32:L18  i32:K0=0  i32:L18  i64:L19  i64:L20  i32:K43=9  i64:L21  i64:L22  i64:L23
      447  s1596  op163 assign         i32:L14  i32:L18
      448  s1599  op142                i32:L18  i64:L0  i64:K3=1120
      449  s1603  op163 assign         i32:L2  i32:K0=0
      450  s1606  op98                 i32:K0=0  i64:L5  i64:K0=0
      451  s1610  op180                i64:K0=0  i64:L0  i64:K275=1128
      452  s1614  op180                i64:K0=0  i64:L0  i64:K3=1120
      453  s1618  op91                 i32:L18  i32:L18  i32:K4=4
      454  s1622  op163 assign         i32:L15  i32:L18
      455  s1625  op163 assign         i32:L7  i32:K10=6
      456  s1628  op142                i32:L18  i64:L9  i64:K24=24
      457  s1632  op163 assign         i32:L16  i32:L18
      458  s1635  op163 assign         i32:L3  i32:L18
      459  s1638  op37  br             i32:K144=460
      460  s1640  op163 assign         i32:L17  i32:L7
      461  s1643  op132 add            i32:L18  i32:L7  i32:K23=4294967295
      462  s1647  op163 assign         i32:L7  i32:L18
      463  s1650  op163 assign         i32:L12  i32:L2
      464  s1653  op132 add            i32:L18  i32:L2  i32:K1=1
      465  s1657  op163 assign         i32:L2  i32:L18
      466  s1660  op106                i32:L18  i32:L3  i32:K5=15
      467  s1664  op163 assign         i32:L11  i32:L18
      468  s1667  op192                i32:L18  i32:L3  i32:K4=4
      469  s1671  op163 assign         i32:L3  i32:L18
      470  s1674  op163 assign         i32:L18  i32:L11
      471  s1677  op22  br_if          i32:L11  i32:K144=460  i32:K268=472
      472  s1681  op65                 i32:L18  i32:K12=7  i32:L12
      473  s1685  op163 assign         i32:L3  i32:L18
      474  s1688  op16                 i32:L19  i32:L18  i32:K0=0
      475  s1692  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      476  s1697  op163 assign         i32:L7  i32:L18
      477  s1700  op132 add            i64:L18  i64:L0  i64:K3=1120
      478  s1704  op163 assign         i64:L1  i64:L18
      479  s1707  op163 assign         i32:L18  i32:L12
      480  s1710  op110                i32:L12  i32:K10=6  i32*:K148=481  i32*:K267=491
      481  s1715  op132 add            i32:L18  i32:L7  i32:L2
      482  s1719  op163 assign         i32:L2  i32:L18
      483  s1722  op91                 i32:L18  i32:L18  i32:K1=1
      484  s1726  op163 assign         i32:L11  i32:L18
      485  s1729  op132 add            i32:L18  i32:L7  i32:L12
      486  s1733  op202                i32:L18  i32:L18  i32:K2=2
      487  s1737  op163 assign         i32:L3  i32:L18
      488  s1740  op163 assign         i32:L18  i32:L7
      489  s1743  op65                 i32:L19  i32:K0=0  i32:L12
      490  s1747  op152                i32:L7  i32:L19  i32*:K150=498  i32*:K266=504
      491  s1752  op132 add            i64:L18  i64:L0  i64:K3=1120
      492  s1756  op10                 i64:L19  i32:L3
      493  s1759  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K18=48  i64:L19
      494  s1762  op10                 i64:L19  i32:L17
      495  s1765  op132 add            i64:L18  i64:L8  i64:L19
      496  s1769  op163 assign         i64:L1  i64:L18
      497  s1772  op37  br             i32:K148=481
      498  s1774  op252                i32:L18  i32:L15  i32:K0=0
      499  s1778  op163 assign         i32:L2  i32:L18
      500  s1781  op187                i32:L18  i32:L14
      501  s1784  op163 assign         i32:L7  i32:L18
      502  s1787  op163 assign         i32:L18  i32:L11
      503  s1790  op22  br_if          i32:L11  i32:K263=540  i32:K154=532
      504  s1794  op91                 i32:L18  i32:L2  i32:K44=2147483646
      505  s1798  op163 assign         i32:L7  i32:L18
      506  s1801  op163 assign         i32:L2  i32:K0=0
      507  s1804  op37  br             i32:K156=508
      508  s1806  op235 global.get     i64:L19  i32:K1=1
      509  s1809  op132 add            i64:L19  i64:L19  i64:K25=104
      510  s1813  op163 assign         i64:L10  i64:L19
      511  s1816  op192                i32:L20  i32:L16  i32:L3
      512  s1820  op10                 i64:L20  i32:L20
      513  s1823  op91                 i64:L20  i64:L20  i64:K5=15
      514  s1827  op132 add            i64:L19  i64:L19  i64:L20
      515  s1831  op204 load           i32:L19  i64:L19  i64:K0=0
      516  s1835  op44  store          i32:L19  i64:L1  i64:K0=0
      517  s1839  op132 add            i32:L21  i32:L3  i32:K47=4294967292
      518  s1843  op192                i32:L20  i32:L16  i32:L21
      519  s1847  op10                 i64:L20  i32:L20
      520  s1850  op91                 i64:L20  i64:L20  i64:K5=15
      521  s1854  op132 add            i64:L19  i64:L10  i64:L20
      522  s1858  op204 load           i32:L19  i64:L19  i64:K0=0
      523  s1862  op44  store          i32:L19  i64:L1  i64:K1=1
      524  s1866  op132 add            i32:L18  i32:L3  i32:K41=4294967288
      525  s1870  op163 assign         i32:L3  i32:L18
      526  s1873  op132 add            i64:L18  i64:L1  i64:K2=2
      527  s1877  op163 assign         i64:L1  i64:L18
      528  s1880  op132 add            i32:L18  i32:L2  i32:K2=2
      529  s1884  op163 assign         i32:L2  i32:L18
      530  s1887  op163 assign         i32:L19  i32:L7
      531  s1890  op55                 i32:L18  i32:L7  i32*:K156=508  i32*:K150=498
      532  s1895  op163 assign         i32:L19  i32:L2
      533  s1898  op91                 i32:L18  i32:L7  i32:L2
      534  s1902  op163 assign         i32:L2  i32:L18
      535  s1905  op44  store          i32:K0=0  i64:L1  i64:K0=0
      536  s1909  op235 global.get     i64:L18  i32:K1=1
      537  s1912  op132 add            i64:L18  i64:L18  i64:K14=512
      538  s1916  op163 assign         i64:L10  i64:L18
      539  s1919  op37  br             i32:K160=552
      540  s1921  op235 global.get     i64:L19  i32:K1=1
      541  s1924  op132 add            i64:L19  i64:L19  i64:K25=104
      542  s1928  op163 assign         i32:L21  i32:L3
      543  s1931  op192                i32:L20  i32:L16  i32:L3
      544  s1935  op10                 i64:L20  i32:L20
      545  s1938  op91                 i64:L20  i64:L20  i64:K5=15
      546  s1942  op132 add            i64:L19  i64:L19  i64:L20
      547  s1946  op204 load           i32:L19  i64:L19  i64:K0=0
      548  s1950  op44  store          i32:L19  i64:L1  i64:K0=0
      549  s1954  op132 add            i64:L18  i64:L1  i64:K1=1
      550  s1958  op163 assign         i64:L1  i64:L18
      551  s1961  op37  br             i32:K154=532
      552  s1963  op163 assign         i64:L1  i64:L10
      553  s1966  op132 add            i64:L18  i64:L10  i64:K1=1
      554  s1970  op163 assign         i64:L10  i64:L18
      555  s1973  op204 load           i32:L18  i64:L1  i64:K0=0
      556  s1977  op22  br_if          i32:L18  i32:K160=552  i32:K254=557
      557  s1981  op132 add            i64:L18  i64:L9  i64:K9=8
      558  s1985  op163 assign         i64:L10  i64:L18
      559  s1988  op37  br             i32:K162=560
      560  s1990  op204 load           i32:L19  i64:L10  i64:K0=0
      561  s1994  op163 assign         i32:L3  i32:L19
      562  s1997  op44  store          i32:L19  i64:L1  i64:K0=0
      563  s2001  op235 global.get     i64:L18  i32:K1=1
      564  s2004  op163 assign         i64:L4  i64:L18
      565  s2007  op132 add            i64:L18  i64:L1  i64:K1=1
      566  s2011  op163 assign         i64:L1  i64:L18
      567  s2014  op132 add            i64:L18  i64:L10  i64:K1=1
      568  s2018  op163 assign         i64:L10  i64:L18
      569  s2021  op163 assign         i32:L18  i32:L19
      570  s2024  op22  br_if          i32:L19  i32:K162=560  i32:K252=571
      571  s2028  op132 add            i64:L18  i64:L4  i64:K14=512
      572  s2032  op163 assign         i64:L1  i64:L18
      573  s2035  op37  br             i32:K164=574
      574  s2037  op163 assign         i64:L10  i64:L1
      575  s2040  op132 add            i64:L18  i64:L1  i64:K1=1
      576  s2044  op163 assign         i64:L1  i64:L18
      577  s2047  op204 load           i32:L18  i64:L10  i64:K0=0
      578  s2051  op22  br_if          i32:L18  i32:K164=574  i32:K250=579
      579  s2055  op195                i32:K40=44  i64:L10  i64:K0=0
      580  s2059  op235 global.get     i64:L18  i32:K1=1
      581  s2062  op132 add            i64:L18  i64:L18  i64:K14=512
      582  s2066  op163 assign         i64:L10  i64:L18
      583  s2069  op37  br             i32:K166=584
      584  s2071  op163 assign         i64:L1  i64:L10
      585  s2074  op132 add            i64:L18  i64:L10  i64:K1=1
      586  s2078  op163 assign         i64:L10  i64:L18
      587  s2081  op204 load           i32:L18  i64:L1  i64:K0=0
      588  s2085  op22  br_if          i32:L18  i32:K166=584  i32:K248=589
      589  s2089  op132 add            i64:L18  i64:L0  i64:K3=1120
      590  s2093  op163 assign         i64:L10  i64:L18
      591  s2096  op37  br             i32:K168=592
      592  s2098  op204 load           i32:L19  i64:L10  i64:K0=0
      593  s2102  op163 assign         i32:L3  i32:L19
      594  s2105  op44  store          i32:L19  i64:L1  i64:K0=0
      595  s2109  op235 global.get     i64:L18  i32:K1=1
      596  s2112  op163 assign         i64:L4  i64:L18
      597  s2115  op132 add            i64:L18  i64:L1  i64:K1=1
      598  s2119  op163 assign         i64:L1  i64:L18
      599  s2122  op132 add            i64:L18  i64:L10  i64:K1=1
      600  s2126  op163 assign         i64:L10  i64:L18
      601  s2129  op163 assign         i32:L18  i32:L19
      602  s2132  op22  br_if          i32:L19  i32:K168=592  i32:K246=603
      603  s2136  op132 add            i64:L18  i64:L4  i64:K14=512
      604  s2140  op163 assign         i64:L1  i64:L18
      605  s2143  op37  br             i32:K170=606
      606  s2145  op163 assign         i64:L10  i64:L1
      607  s2148  op132 add            i64:L18  i64:L1  i64:K1=1
      608  s2152  op163 assign         i64:L1  i64:L18
      609  s2155  op204 load           i32:L18  i64:L10  i64:K0=0
      610  s2159  op22  br_if          i32:L18  i32:K170=606  i32:K241=611
      611  s2163  op195                i32:K40=44  i64:L10  i64:K0=0
      612  s2167  op235 global.get     i64:L18  i32:K1=1
      613  s2170  op132 add            i64:L18  i64:L18  i64:K14=512
      614  s2174  op163 assign         i64:L1  i64:L18
      615  s2177  op163 assign         i32:L18  i32:L2
      616  s2180  op22  br_if          i32:L2  i32:K172=621  i32:K173=629
      617  s2184  op235 global.get     i64:L18  i32:K1=1
      618  s2187  op132 add            i64:L18  i64:L18  i64:K14=512
      619  s2191  op163 assign         i64:L1  i64:L18
      620  s2194  op37  br             i32:K80=637
      621  s2196  op163 assign         i64:L10  i64:L1
      622  s2199  op132 add            i64:L18  i64:L1  i64:K1=1
      623  s2203  op163 assign         i64:L1  i64:L18
      624  s2206  op204 load           i32:L18  i64:L10  i64:K0=0
      625  s2210  op22  br_if          i32:L18  i32:K172=621  i32:K239=626
      626  s2214  op163 assign         i64:L18  i64:L10
      627  s2217  op195                i32:K235=49  i64:L10  i64:K0=0
      628  s2221  op37  br             i32:K177=617
      629  s2223  op163 assign         i64:L10  i64:L1
      630  s2226  op132 add            i64:L18  i64:L1  i64:K1=1
      631  s2230  op163 assign         i64:L1  i64:L18
      632  s2233  op204 load           i32:L18  i64:L10  i64:K0=0
      633  s2237  op22  br_if          i32:L18  i32:K173=629  i32:K234=634
      634  s2241  op163 assign         i64:L18  i64:L10
      635  s2244  op195                i32:K18=48  i64:L10  i64:K0=0
      636  s2248  op37  br             i32:K177=617
      637  s2250  op163 assign         i64:L10  i64:L1
      638  s2253  op132 add            i64:L18  i64:L1  i64:K1=1
      639  s2257  op163 assign         i64:L1  i64:L18
      640  s2260  op204 load           i32:L18  i64:L10  i64:K0=0
      641  s2264  op22  br_if          i32:L18  i32:K80=637  i32:K233=642
      642  s2268  op195                i32:K141=124  i64:L10  i64:K0=0
      643  s2272  op142                i32:L18  i64:L6  i64:K13=16
      644  s2276  op163 assign         i32:L3  i32:L18
      645  s2279  op37  br             i32:K138=429
      646  s2281  op163 assign         i32:L3  i32:K0=0
      647  s2284  op132 add            i64:L18  i64:L0  i64:K3=1120
      648  s2288  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K14=512
      649  s2291  op132 add            i64:L18  i64:L0  i64:K18=48
      650  s2295  op132 add            i64:L19  i64:L0  i64:K7=864
      651  s2299  op180                i64:L19  i64:L18  i64:K0=0
      652  s2303  op98                 i32:L11  i64:L0  i64:K16=32
      653  s2307  op235 global.get     i64:L18  i32:K1=1
      654  s2310  op163 assign         i64:L1  i64:L18
      655  s2313  op132 add            i64:L19  i64:L0  i64:K8=2144
      656  s2317  op180                i64:L19  i64:L0  i64:K30=40
      657  s2321  op132 add            i64:L18  i64:L0  i64:K3=1120
      658  s2325  op132 add            i64:L19  i64:L1  i64:K74=37
      659  s2329  op132 add            i64:L20  i64:L0  i64:K16=32
      660  s2333  op4   call           i32:L18  i32:K31=18  i64:L18  i64:K14=512  i64:L19  i64:L20
      661  s2336  op204 load           i32:L18  i64:L0  i64:K3=1120
      662  s2340  op22  br_if          i32:L18  i32:K228=720  i32:K182=712
      663  s2344  op132 add            i64:L18  i64:L1  i64:K16=32
      664  s2348  op163 assign         i64:L4  i64:L18
      665  s2351  op163 assign         i32:L2  i32:K0=0
      666  s2354  op37  br             i32:K183=667
      667  s2356  op142                i32:L18  i64:L4  i64:K0=0
      668  s2360  op163 assign         i32:L7  i32:L18
      669  s2363  op152                i32:L18  i32:K34=12  i32*:K184=677  i32*:K226=686
      670  s2368  op142                i64:L19  i64:L4  i64:K4=4
      671  s2372  op132 add            i64:L18  i64:L4  i64:L19
      672  s2376  op163 assign         i64:L4  i64:L18
      673  s2379  op132 add            i32:L18  i32:L2  i32:K1=1
      674  s2383  op163 assign         i32:L2  i32:L18
      675  s2386  op163 assign         i32:L19  i32:L11
      676  s2389  op55                 i32:L18  i32:L11  i32*:K183=667  i32*:K132=646
      677  s2394  op132 add            i32:L18  i32:L3  i32:K1=1
      678  s2398  op163 assign         i32:L7  i32:L18
      679  s2401  op142                i64:L19  i64:L4  i64:K9=8
      680  s2405  op132 add            i64:L18  i64:L4  i64:L19
      681  s2409  op163 assign         i64:L1  i64:L18
      682  s2412  op132 add            i64:L18  i64:L0  i64:K7=864
      683  s2416  op163 assign         i64:L10  i64:L18
      684  s2419  op163 assign         i32:L18  i32:L3
      685  s2422  op22  br_if          i32:L3  i32:K186=703  i32:K225=691
      686  s2426  op163 assign         i32:L18  i32:L7
      687  s2429  op55                 i32:L7  i32:K223=2147483672  i32*:K189=670  i32*:K184=677
      688  s2434  op163 assign         i32:L18  i32:L7
      689  s2437  op163 assign         i32:L3  i32:L7
      690  s2440  op37  br             i32:K189=670
      691  s2442  op132 add            i64:L18  i64:L0  i64:K8=2144
      692  s2446  op163 assign         i64:L10  i64:L18
      693  s2449  op37  br             i32:K190=694
      694  s2451  op204 load           i32:L19  i64:L1  i64:K0=0
      695  s2455  op163 assign         i32:L3  i32:L19
      696  s2458  op44  store          i32:L19  i64:L10  i64:K0=0
      697  s2462  op132 add            i64:L18  i64:L10  i64:K1=1
      698  s2466  op163 assign         i64:L10  i64:L18
      699  s2469  op132 add            i64:L18  i64:L1  i64:K1=1
      700  s2473  op163 assign         i64:L1  i64:L18
      701  s2476  op163 assign         i32:L18  i32:L19
      702  s2479  op22  br_if          i32:L19  i32:K190=694  i32:K191=688
      703  s2483  op204 load           i32:L19  i64:L1  i64:K0=0
      704  s2487  op163 assign         i32:L3  i32:L19
      705  s2490  op44  store          i32:L19  i64:L10  i64:K0=0
      706  s2494  op132 add            i64:L18  i64:L10  i64:K1=1
      707  s2498  op163 assign         i64:L10  i64:L18
      708  s2501  op132 add            i64:L18  i64:L1  i64:K1=1
      709  s2505  op163 assign         i64:L1  i64:L18
      710  s2508  op163 assign         i32:L18  i32:L19
      711  s2511  op22  br_if          i32:L19  i32:K186=703  i32:K191=688
      712  s2515  op132 add            i64:L18  i64:L0  i64:K3=1120
      713  s2519  op163 assign         i32:L19  i32:L3
      714  s2522  op4   call           void:-  i32:K2=2  i32:K221=2003  i32:K193=2501020  i64:L18  i32:L3
      715  s2525  op235 global.get     i64:L18  i32:K1=1
      716  s2528  op132 add            i64:L18  i64:L18  i64:K42=208
      717  s2532  op142                i32:L18  i64:L18  i64:K0=0
      718  s2536  op163 assign         i32:L3  i32:L18
      719  s2539  op37  br             i32:K174=393
      720  s2541  op132 add            i64:L18  i64:L0  i64:K3=1120
      721  s2545  op163 assign         i64:L1  i64:L18
      722  s2548  op37  br             i32:K194=723
      723  s2550  op132 add            i32:L18  i32:L3  i32:K1=1
      724  s2554  op163 assign         i32:L3  i32:L18
      725  s2557  op204 load           i32:L18  i64:L1  i64:K1=1
      726  s2561  op163 assign         i32:L2  i32:L18
      727  s2564  op132 add            i64:L18  i64:L1  i64:K1=1
      728  s2568  op163 assign         i64:L1  i64:L18
      729  s2571  op163 assign         i32:L18  i32:L2
      730  s2574  op22  br_if          i32:L2  i32:K194=723  i32:K182=712
      731  s2578  op163 assign         i32:L18  i32:L3
      732  s2581  op55                 i32:L3  i32:K17=5  i32*:K195=982  i32*:K219=985
      733  s2586  op132 add            i64:L18  i64:L0  i64:K3=1120
      734  s2590  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      735  s2593  op132 add            i64:L18  i64:L0  i64:K3=1120
      736  s2597  op4   call           i32:L18  i32:K10=6  i64:L18  i32:K28=200
      737  s2600  op132 add            i64:L18  i64:L0  i64:K8=2144
      738  s2604  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      739  s2607  op132 add            i64:L18  i64:L0  i64:K3=1120
      740  s2611  op163 assign         i64:L1  i64:L18
      741  s2614  op132 add            i64:L18  i64:L0  i64:K8=2144
      742  s2618  op163 assign         i64:L4  i64:L18
      743  s2621  op163 assign         i64:L10  i64:L18
      744  s2624  op37  br             i32:K197=745
      745  s2626  op204 load           i32:L19  i64:L1  i64:K0=0
      746  s2630  op163 assign         i32:L3  i32:L19
      747  s2633  op44  store          i32:L19  i64:L10  i64:K0=0
      748  s2637  op132 add            i64:L18  i64:L10  i64:K1=1
      749  s2641  op163 assign         i64:L10  i64:L18
      750  s2644  op132 add            i64:L18  i64:L1  i64:K1=1
      751  s2648  op163 assign         i64:L1  i64:L18
      752  s2651  op163 assign         i32:L18  i32:L19
      753  s2654  op22  br_if          i32:L19  i32:K197=745  i32:K198=754
      754  s2658  op163 assign         i64:L1  i64:L4
      755  s2661  op132 add            i64:L18  i64:L4  i64:K1=1
      756  s2665  op163 assign         i64:L4  i64:L18
      757  s2668  op204 load           i32:L18  i64:L1  i64:K0=0
      758  s2672  op22  br_if          i32:L18  i32:K198=754  i32:K217=759
      759  s2676  op235 global.get     i64:L19  i32:K1=1
      760  s2679  op132 add            i64:L19  i64:L19  i64:K51=28
      761  s2683  op163 assign         i64:L10  i64:L19
      762  s2686  op150                i64:L19  i64:L19  i64:K0=0
      763  s2690  op180                i64:L19  i64:L1  i64:K0=0
      764  s2694  op132 add            i64:L18  i64:L1  i64:K9=8
      765  s2698  op132 add            i64:L19  i64:L10  i64:K9=8
      766  s2702  op204 load           i32:L19  i64:L19  i64:K0=0
      767  s2706  op44  store          i32:L19  i64:L18  i64:K0=0
      768  s2710  op132 add            i64:L18  i64:L0  i64:K7=864
      769  s2714  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      770  s2717  op132 add            i64:L18  i64:L0  i64:K3=1120
      771  s2721  op163 assign         i64:L1  i64:L18
      772  s2724  op132 add            i64:L18  i64:L0  i64:K7=864
      773  s2728  op163 assign         i64:L4  i64:L18
      774  s2731  op163 assign         i64:L10  i64:L18
      775  s2734  op37  br             i32:K201=776
      776  s2736  op204 load           i32:L19  i64:L1  i64:K0=0
      777  s2740  op163 assign         i32:L3  i32:L19
      778  s2743  op44  store          i32:L19  i64:L10  i64:K0=0
      779  s2747  op132 add            i64:L18  i64:L10  i64:K1=1
      780  s2751  op163 assign         i64:L10  i64:L18
      781  s2754  op132 add            i64:L18  i64:L1  i64:K1=1
      782  s2758  op163 assign         i64:L1  i64:L18
      783  s2761  op163 assign         i32:L18  i32:L19
      784  s2764  op22  br_if          i32:L19  i32:K201=776  i32:K202=785
      785  s2768  op163 assign         i64:L1  i64:L4
      786  s2771  op132 add            i64:L18  i64:L4  i64:K1=1
      787  s2775  op163 assign         i64:L4  i64:L18
      788  s2778  op204 load           i32:L18  i64:L1  i64:K0=0
      789  s2782  op22  br_if          i32:L18  i32:K202=785  i32:K213=790
      790  s2786  op235 global.get     i64:L19  i32:K1=1
      791  s2789  op132 add            i64:L19  i64:L19  i64:K58=52
      792  s2793  op163 assign         i64:L10  i64:L19
      793  s2796  op150                i64:L19  i64:L19  i64:K0=0
      794  s2800  op180                i64:L19  i64:L1  i64:K0=0
      795  s2804  op132 add            i64:L18  i64:L1  i64:K18=48
      796  s2808  op132 add            i64:L19  i64:L10  i64:K18=48
      797  s2812  op142                i32:L19  i64:L19  i64:K0=0
      798  s2816  op98                 i32:L19  i64:L18  i64:K0=0
      799  s2820  op132 add            i64:L18  i64:L1  i64:K30=40
      800  s2824  op132 add            i64:L19  i64:L10  i64:K30=40
      801  s2828  op150                i64:L19  i64:L19  i64:K0=0
      802  s2832  op180                i64:L19  i64:L18  i64:K0=0
      803  s2836  op132 add            i64:L18  i64:L1  i64:K16=32
      804  s2840  op132 add            i64:L19  i64:L10  i64:K16=32
      805  s2844  op150                i64:L19  i64:L19  i64:K0=0
      806  s2848  op180                i64:L19  i64:L18  i64:K0=0
      807  s2852  op132 add            i64:L18  i64:L1  i64:K24=24
      808  s2856  op132 add            i64:L19  i64:L10  i64:K24=24
      809  s2860  op150                i64:L19  i64:L19  i64:K0=0
      810  s2864  op180                i64:L19  i64:L18  i64:K0=0
      811  s2868  op132 add            i64:L18  i64:L1  i64:K13=16
      812  s2872  op132 add            i64:L19  i64:L10  i64:K13=16
      813  s2876  op150                i64:L19  i64:L19  i64:K0=0
      814  s2880  op180                i64:L19  i64:L18  i64:K0=0
      815  s2884  op132 add            i64:L18  i64:L1  i64:K9=8
      816  s2888  op132 add            i64:L19  i64:L10  i64:K9=8
      817  s2892  op150                i64:L19  i64:L19  i64:K0=0
      818  s2896  op180                i64:L19  i64:L18  i64:K0=0
      819  s2900  op132 add            i64:L18  i64:L0  i64:K20=608
      820  s2904  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K56=144
      821  s2907  op132 add            i64:L18  i64:L0  i64:K21=352
      822  s2911  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K56=144
      823  s2914  op132 add            i64:L18  i64:L0  i64:K8=2144
      824  s2918  op132 add            i64:L19  i64:L0  i64:K20=608
      825  s2922  op4   call           i32:L18  i32:K13=16  i64:L18  i64:L19
      826  s2925  op163 assign         i32:L3  i32:L18
      827  s2928  op132 add            i64:L18  i64:L0  i64:K7=864
      828  s2932  op132 add            i64:L19  i64:L0  i64:K21=352
      829  s2936  op4   call           i32:L18  i32:K13=16  i64:L18  i64:L19
      830  s2939  op163 assign         i32:L2  i32:L18
      831  s2942  op163 assign         i32:L18  i32:L3
      832  s2945  op78                 i32:L3  i32:K0=0  i32*:K205=833  i32*:K210=835
      833  s2950  op163 assign         i32:L18  i32:L2
      834  s2953  op78                 i32:L2  i32:K0=0  i32*:K206=840  i32*:K278=860
      835  s2958  op235 global.get     i64:L18  i32:K1=1
      836  s2961  op132 add            i64:L18  i64:L18  i64:K39=1024
      837  s2965  op150                i64:L19  i64:L0  i64:K209=704
      838  s2969  op98                 i64:L19  i64:L18  i64:K0=0
      839  s2973  op37  br             i32:K205=833
      840  s2975  op132 add            i64:L18  i64:L0  i64:K8=2144
      841  s2979  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      842  s2982  op132 add            i64:L18  i64:L0  i64:K8=2144
      843  s2986  op4   call           i32:L18  i32:K9=8  i64:L18  i32:K28=200
      844  s2989  op132 add            i64:L18  i64:L0  i64:K7=864
      845  s2993  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      846  s2996  op132 add            i64:L18  i64:L0  i64:K7=864
      847  s3000  op4   call           i32:L18  i32:K12=7  i64:L18  i32:K28=200
      848  s3003  op132 add            i64:L18  i64:L0  i64:K20=608
      849  s3007  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      850  s3010  op132 add            i64:L18  i64:L0  i64:K20=608
      851  s3014  op4   call           i32:L18  i32:K10=6  i64:L18  i32:K28=200
      852  s3017  op132 add            i64:L18  i64:L0  i64:K21=352
      853  s3021  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      854  s3024  op132 add            i64:L18  i64:L0  i64:K20=608
      855  s3028  op163 assign         i64:L1  i64:L18
      856  s3031  op132 add            i64:L18  i64:L0  i64:K21=352
      857  s3035  op163 assign         i64:L4  i64:L18
      858  s3038  op163 assign         i64:L10  i64:L18
      859  s3041  op37  br             i32:K81=865
      860  s3043  op235 global.get     i64:L18  i32:K1=1
      861  s3046  op132 add            i64:L18  i64:L18  i64:K204=1028
      862  s3050  op150                i64:L19  i64:L0  i64:K212=448
      863  s3054  op98                 i64:L19  i64:L18  i64:K0=0
      864  s3058  op37  br             i32:K206=840
      865  s3060  op204 load           i32:L19  i64:L1  i64:K0=0
      866  s3064  op163 assign         i32:L3  i32:L19
      867  s3067  op44  store          i32:L19  i64:L10  i64:K0=0
      868  s3071  op132 add            i64:L18  i64:L10  i64:K1=1
      869  s3075  op163 assign         i64:L10  i64:L18
      870  s3078  op132 add            i64:L18  i64:L1  i64:K1=1
      871  s3082  op163 assign         i64:L1  i64:L18
      872  s3085  op163 assign         i32:L18  i32:L19
      873  s3088  op22  br_if          i32:L19  i32:K81=865  i32:K203=874
      874  s3092  op163 assign         i64:L1  i64:L4
      875  s3095  op132 add            i64:L18  i64:L4  i64:K1=1
      876  s3099  op163 assign         i64:L4  i64:L18
      877  s3102  op204 load           i32:L18  i64:L1  i64:K0=0
      878  s3106  op22  br_if          i32:L18  i32:K203=874  i32:K214=879
      879  s3110  op235 global.get     i64:L19  i32:K1=1
      880  s3113  op132 add            i64:L19  i64:L19  i64:K51=28
      881  s3117  op163 assign         i64:L10  i64:L19
      882  s3120  op150                i64:L19  i64:L19  i64:K0=0
      883  s3124  op180                i64:L19  i64:L1  i64:K0=0
      884  s3128  op132 add            i64:L18  i64:L1  i64:K9=8
      885  s3132  op132 add            i64:L19  i64:L10  i64:K9=8
      886  s3136  op204 load           i32:L19  i64:L19  i64:K0=0
      887  s3140  op44  store          i32:L19  i64:L18  i64:K0=0
      888  s3144  op132 add            i64:L18  i64:L0  i64:K68=96
      889  s3148  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      890  s3151  op132 add            i64:L18  i64:L0  i64:K20=608
      891  s3155  op163 assign         i64:L1  i64:L18
      892  s3158  op132 add            i64:L18  i64:L0  i64:K68=96
      893  s3162  op163 assign         i64:L4  i64:L18
      894  s3165  op163 assign         i64:L10  i64:L18
      895  s3168  op37  br             i32:K83=896
      896  s3170  op204 load           i32:L19  i64:L1  i64:K0=0
      897  s3174  op163 assign         i32:L3  i32:L19
      898  s3177  op44  store          i32:L19  i64:L10  i64:K0=0
      899  s3181  op132 add            i64:L18  i64:L10  i64:K1=1
      900  s3185  op163 assign         i64:L10  i64:L18
      901  s3188  op132 add            i64:L18  i64:L1  i64:K1=1
      902  s3192  op163 assign         i64:L1  i64:L18
      903  s3195  op163 assign         i32:L18  i32:L19
      904  s3198  op22  br_if          i32:L19  i32:K83=896  i32:K199=905
      905  s3202  op163 assign         i64:L1  i64:L4
      906  s3205  op132 add            i64:L18  i64:L4  i64:K1=1
      907  s3209  op163 assign         i64:L4  i64:L18
      908  s3212  op204 load           i32:L18  i64:L1  i64:K0=0
      909  s3216  op22  br_if          i32:L18  i32:K199=905  i32:K218=910
      910  s3220  op235 global.get     i64:L19  i32:K1=1
      911  s3223  op163 assign         i64:L4  i64:L19
      912  s3226  op132 add            i64:L19  i64:L19  i64:K58=52
      913  s3230  op163 assign         i64:L10  i64:L19
      914  s3233  op150                i64:L19  i64:L19  i64:K0=0
      915  s3237  op180                i64:L19  i64:L1  i64:K0=0
      916  s3241  op132 add            i64:L18  i64:L1  i64:K18=48
      917  s3245  op132 add            i64:L19  i64:L10  i64:K18=48
      918  s3249  op142                i32:L19  i64:L19  i64:K0=0
      919  s3253  op98                 i32:L19  i64:L18  i64:K0=0
      920  s3257  op132 add            i64:L18  i64:L1  i64:K30=40
      921  s3261  op132 add            i64:L19  i64:L10  i64:K30=40
      922  s3265  op150                i64:L19  i64:L19  i64:K0=0
      923  s3269  op180                i64:L19  i64:L18  i64:K0=0
      924  s3273  op132 add            i64:L18  i64:L1  i64:K16=32
      925  s3277  op132 add            i64:L19  i64:L10  i64:K16=32
      926  s3281  op150                i64:L19  i64:L19  i64:K0=0
      927  s3285  op180                i64:L19  i64:L18  i64:K0=0
      928  s3289  op132 add            i64:L18  i64:L1  i64:K24=24
      929  s3293  op132 add            i64:L19  i64:L10  i64:K24=24
      930  s3297  op150                i64:L19  i64:L19  i64:K0=0
      931  s3301  op180                i64:L19  i64:L18  i64:K0=0
      932  s3305  op132 add            i64:L18  i64:L1  i64:K13=16
      933  s3309  op132 add            i64:L19  i64:L10  i64:K13=16
      934  s3313  op150                i64:L19  i64:L19  i64:K0=0
      935  s3317  op180                i64:L19  i64:L18  i64:K0=0
      936  s3321  op132 add            i64:L18  i64:L1  i64:K9=8
      937  s3325  op132 add            i64:L19  i64:L10  i64:K9=8
      938  s3329  op150                i64:L19  i64:L19  i64:K0=0
      939  s3333  op180                i64:L19  i64:L18  i64:K0=0
      940  s3337  op132 add            i64:L18  i64:L0  i64:K21=352
      941  s3341  op4   call           i64:L18  i32:K43=9  i64:L18
      942  s3344  op163 assign         i64:L1  i64:L18
      943  s3347  op132 add            i64:L18  i64:L0  i64:K68=96
      944  s3351  op4   call           i64:L18  i32:K43=9  i64:L18
      945  s3354  op163 assign         i64:L10  i64:L18
      946  s3357  op163 assign         i32:L3  i32:K0=0
      947  s3360  op132 add            i64:L18  i64:L0  i64:K3=1120
      948  s3364  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K14=512
      949  s3367  op132 add            i64:L18  i64:L0  i64:K196=20
      950  s3371  op98                 i64:L10  i64:L18  i64:K0=0
      951  s3375  op132 add            i64:L18  i64:L0  i64:K13=16
      952  s3379  op98                 i64:L1  i64:L18  i64:K0=0
      953  s3383  op132 add            i64:L19  i64:L0  i64:K7=864
      954  s3387  op180                i64:L19  i64:L0  i64:K9=8
      955  s3391  op132 add            i64:L19  i64:L0  i64:K8=2144
      956  s3395  op180                i64:L19  i64:L0  i64:K0=0
      957  s3399  op132 add            i64:L18  i64:L0  i64:K3=1120
      958  s3403  op132 add            i64:L19  i64:L4  i64:K13=16
      959  s3407  op163 assign         i64:L20  i64:L0
      960  s3410  op4   call           i32:L18  i32:K31=18  i64:L18  i64:K14=512  i64:L19  i64:L0
      961  s3413  op204 load           i32:L18  i64:L0  i64:K3=1120
      962  s3417  op22  br_if          i32:L18  i32:K220=971  i32:K192=963
      963  s3421  op132 add            i64:L18  i64:L0  i64:K3=1120
      964  s3425  op163 assign         i32:L19  i32:L3
      965  s3428  op4   call           void:-  i32:K2=2  i32:K222=2004  i32:K193=2501020  i64:L18  i32:L3
      966  s3431  op235 global.get     i64:L18  i32:K1=1
      967  s3434  op132 add            i64:L18  i64:L18  i64:K42=208
      968  s3438  op142                i32:L18  i64:L18  i64:K0=0
      969  s3442  op163 assign         i32:L3  i32:L18
      970  s3445  op37  br             i32:K125=731
      971  s3447  op132 add            i64:L18  i64:L0  i64:K3=1120
      972  s3451  op163 assign         i64:L1  i64:L18
      973  s3454  op37  br             i32:K188=974
      974  s3456  op132 add            i32:L18  i32:L3  i32:K1=1
      975  s3460  op163 assign         i32:L3  i32:L18
      976  s3463  op204 load           i32:L18  i64:L1  i64:K1=1
      977  s3467  op163 assign         i32:L2  i32:L18
      978  s3470  op132 add            i64:L18  i64:L1  i64:K1=1
      979  s3474  op163 assign         i64:L1  i64:L18
      980  s3477  op163 assign         i32:L18  i32:L2
      981  s3480  op22  br_if          i32:L2  i32:K188=974  i32:K192=963
      982  s3484  op132 add            i64:L18  i64:L0  i64:K84=2400
      983  s3488  op175                i32:K0=0  i64:L18
      984  s3491  op19  return         void:-
      985  s3493  op163 assign         i32:L2  i32:K0=0
      986  s3496  op132 add            i64:L18  i64:L0  i64:K8=2144
      987  s3500  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
      988  s3503  op132 add            i64:L18  i64:L0  i64:K8=2144
      989  s3507  op4   call           i32:L18  i32:K48=10  i64:L18  i32:K28=200
      990  s3510  op132 add            i64:L18  i64:L0  i64:K224=880
      991  s3514  op98                 i32:K0=0  i64:L18  i64:K0=0
      992  s3518  op180                i64:K0=0  i64:L0  i64:K187=872
      993  s3522  op180                i64:K0=0  i64:L0  i64:K7=864
      994  s3526  op163 assign         i32:L7  i32:K10=6
      995  s3529  op4   call           i64:L18  i32:K38=11  i64:K0=0
      996  s3532  op201                i32:L18  i64:L18
      997  s3535  op163 assign         i32:L16  i32:L18
      998  s3538  op163 assign         i32:L3  i32:L18
      999  s3541  op37  br             i32:K185=1000
     1000  s3543  op163 assign         i32:L17  i32:L7
     1001  s3546  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1002  s3550  op163 assign         i32:L7  i32:L18
     1003  s3553  op163 assign         i32:L12  i32:L2
     1004  s3556  op132 add            i32:L18  i32:L2  i32:K1=1
     1005  s3560  op163 assign         i32:L2  i32:L18
     1006  s3563  op106                i32:L18  i32:L3  i32:K5=15
     1007  s3567  op163 assign         i32:L11  i32:L18
     1008  s3570  op192                i32:L18  i32:L3  i32:K4=4
     1009  s3574  op163 assign         i32:L3  i32:L18
     1010  s3577  op163 assign         i32:L18  i32:L11
     1011  s3580  op22  br_if          i32:L11  i32:K185=1000  i32:K227=1012
     1012  s3584  op65                 i32:L18  i32:K12=7  i32:L12
     1013  s3588  op163 assign         i32:L3  i32:L18
     1014  s3591  op16                 i32:L19  i32:L18  i32:K0=0
     1015  s3595  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1016  s3600  op163 assign         i32:L7  i32:L18
     1017  s3603  op132 add            i64:L18  i64:L0  i64:K7=864
     1018  s3607  op163 assign         i64:L1  i64:L18
     1019  s3610  op163 assign         i32:L18  i32:L12
     1020  s3613  op110                i32:L12  i32:K10=6  i32*:K181=1021  i32*:K229=1031
     1021  s3618  op132 add            i32:L18  i32:L7  i32:L2
     1022  s3622  op163 assign         i32:L2  i32:L18
     1023  s3625  op91                 i32:L18  i32:L18  i32:K1=1
     1024  s3629  op163 assign         i32:L11  i32:L18
     1025  s3632  op132 add            i32:L18  i32:L7  i32:L12
     1026  s3636  op202                i32:L18  i32:L18  i32:K2=2
     1027  s3640  op163 assign         i32:L3  i32:L18
     1028  s3643  op163 assign         i32:L18  i32:L7
     1029  s3646  op65                 i32:L19  i32:K0=0  i32:L12
     1030  s3650  op152                i32:L7  i32:L19  i32*:K32=1040  i32*:K231=1042
     1031  s3655  op132 add            i64:L18  i64:L0  i64:K7=864
     1032  s3659  op10                 i64:L19  i32:L3
     1033  s3662  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K18=48  i64:L19
     1034  s3665  op132 add            i64:L18  i64:L0  i64:K7=864
     1035  s3669  op10                 i64:L19  i32:L17
     1036  s3672  op132 add            i64:L18  i64:L18  i64:L19
     1037  s3676  op132 add            i64:L18  i64:L18  i64:K1=1
     1038  s3680  op163 assign         i64:L1  i64:L18
     1039  s3683  op37  br             i32:K181=1021
     1040  s3685  op163 assign         i32:L18  i32:L11
     1041  s3688  op22  br_if          i32:L11  i32:K232=1075  i32:K179=1070
     1042  s3692  op91                 i32:L18  i32:L2  i32:K44=2147483646
     1043  s3696  op163 assign         i32:L7  i32:L18
     1044  s3699  op163 assign         i32:L2  i32:K0=0
     1045  s3702  op37  br             i32:K178=1046
     1046  s3704  op235 global.get     i64:L19  i32:K1=1
     1047  s3707  op132 add            i64:L19  i64:L19  i64:K25=104
     1048  s3711  op163 assign         i64:L10  i64:L19
     1049  s3714  op192                i32:L20  i32:L16  i32:L3
     1050  s3718  op10                 i64:L20  i32:L20
     1051  s3721  op91                 i64:L20  i64:L20  i64:K5=15
     1052  s3725  op132 add            i64:L19  i64:L19  i64:L20
     1053  s3729  op204 load           i32:L19  i64:L19  i64:K0=0
     1054  s3733  op44  store          i32:L19  i64:L1  i64:K0=0
     1055  s3737  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1056  s3741  op192                i32:L20  i32:L16  i32:L21
     1057  s3745  op10                 i64:L20  i32:L20
     1058  s3748  op91                 i64:L20  i64:L20  i64:K5=15
     1059  s3752  op132 add            i64:L19  i64:L10  i64:L20
     1060  s3756  op204 load           i32:L19  i64:L19  i64:K0=0
     1061  s3760  op44  store          i32:L19  i64:L1  i64:K1=1
     1062  s3764  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1063  s3768  op163 assign         i32:L3  i32:L18
     1064  s3771  op132 add            i64:L18  i64:L1  i64:K2=2
     1065  s3775  op163 assign         i64:L1  i64:L18
     1066  s3778  op132 add            i32:L18  i32:L2  i32:K2=2
     1067  s3782  op163 assign         i32:L2  i32:L18
     1068  s3785  op163 assign         i32:L19  i32:L7
     1069  s3788  op55                 i32:L18  i32:L7  i32*:K178=1046  i32*:K32=1040
     1070  s3793  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1071  s3797  op235 global.get     i64:L18  i32:K1=1
     1072  s3800  op132 add            i64:L18  i64:L18  i64:K14=512
     1073  s3804  op163 assign         i64:L10  i64:L18
     1074  s3807  op37  br             i32:K176=1087
     1075  s3809  op235 global.get     i64:L19  i32:K1=1
     1076  s3812  op132 add            i64:L19  i64:L19  i64:K25=104
     1077  s3816  op163 assign         i32:L21  i32:L3
     1078  s3819  op192                i32:L20  i32:L16  i32:L3
     1079  s3823  op10                 i64:L20  i32:L20
     1080  s3826  op91                 i64:L20  i64:L20  i64:K5=15
     1081  s3830  op132 add            i64:L19  i64:L19  i64:L20
     1082  s3834  op204 load           i32:L19  i64:L19  i64:K0=0
     1083  s3838  op44  store          i32:L19  i64:L1  i64:K0=0
     1084  s3842  op132 add            i64:L18  i64:L1  i64:K1=1
     1085  s3846  op163 assign         i64:L1  i64:L18
     1086  s3849  op37  br             i32:K179=1070
     1087  s3851  op163 assign         i64:L1  i64:L10
     1088  s3854  op132 add            i64:L18  i64:L10  i64:K1=1
     1089  s3858  op163 assign         i64:L10  i64:L18
     1090  s3861  op204 load           i32:L18  i64:L1  i64:K0=0
     1091  s3865  op22  br_if          i32:L18  i32:K176=1087  i32:K236=1092
     1092  s3869  op195                i32:K237=111  i64:L1  i64:K4=4
     1093  s3873  op98                 i32:K238=1819043176  i64:L1  i64:K0=0
     1094  s3877  op235 global.get     i64:L18  i32:K1=1
     1095  s3880  op132 add            i64:L18  i64:L18  i64:K14=512
     1096  s3884  op163 assign         i64:L10  i64:L18
     1097  s3887  op37  br             i32:K175=1098
     1098  s3889  op163 assign         i64:L1  i64:L10
     1099  s3892  op132 add            i64:L18  i64:L10  i64:K1=1
     1100  s3896  op163 assign         i64:L10  i64:L18
     1101  s3899  op204 load           i32:L18  i64:L1  i64:K0=0
     1102  s3903  op22  br_if          i32:L18  i32:K175=1098  i32:K240=1103
     1103  s3907  op132 add            i64:L18  i64:L0  i64:K7=864
     1104  s3911  op163 assign         i64:L10  i64:L18
     1105  s3914  op37  br             i32:K171=1106
     1106  s3916  op204 load           i32:L19  i64:L10  i64:K0=0
     1107  s3920  op163 assign         i32:L3  i32:L19
     1108  s3923  op44  store          i32:L19  i64:L1  i64:K0=0
     1109  s3927  op132 add            i64:L18  i64:L1  i64:K1=1
     1110  s3931  op163 assign         i64:L1  i64:L18
     1111  s3934  op132 add            i64:L18  i64:L10  i64:K1=1
     1112  s3938  op163 assign         i64:L10  i64:L18
     1113  s3941  op163 assign         i32:L18  i32:L19
     1114  s3944  op22  br_if          i32:L19  i32:K171=1106  i32:K242=1115
     1115  s3948  op235 global.get     i64:L18  i32:K1=1
     1116  s3951  op132 add            i64:L18  i64:L18  i64:K14=512
     1117  s3955  op163 assign         i64:L1  i64:L18
     1118  s3958  op4   call           i64:L19  i32:K34=12  i64:L18
     1119  s3961  op201                i32:L19  i64:L19
     1120  s3964  op163 assign         i32:L11  i32:L19
     1121  s3967  op132 add            i32:L19  i32:L19  i32:K13=16
     1122  s3971  op163 assign         i32:L3  i32:L19
     1123  s3974  op83                 i64:L19  i32:L19
     1124  s3977  op4   call           i64:L19  i32:K29=14  i64:L19
     1125  s3980  op163 assign         i64:L10  i64:L19
     1126  s3983  op132 add            i64:L20  i64:L0  i64:K8=2144
     1127  s3987  op163 assign         i32:L21  i32:L11
     1128  s3990  op4   call           void:-  i32:K57=27  i64:L18  i64:L19  i64:L20  i32:L11
     1129  s3993  op163 assign         i32:L2  i32:K0=0
     1130  s3996  op132 add            i64:L18  i64:L0  i64:K3=1120
     1131  s4000  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K39=1024
     1132  s4003  op163 assign         i32:L19  i32:L3
     1133  s4006  op132 add            i64:L20  i64:L0  i64:K3=1120
     1134  s4010  op4   call           i32:L18  i32:K51=28  i64:L10  i32:L3  i64:L20  i32:K39=1024
     1135  s4013  op78                 i32:L18  i32:K1=1  i32*:K70=1136  i32*:K244=1159
     1136  s4018  op4   call           void:-  i32:K5=15  i64:L10
     1137  s4021  op132 add            i64:L18  i64:L0  i64:K7=864
     1138  s4025  op132 add            i64:L18  i64:L18  i64:K13=16
     1139  s4029  op98                 i32:K0=0  i64:L18  i64:K0=0
     1140  s4033  op180                i64:K0=0  i64:L0  i64:K187=872
     1141  s4037  op180                i64:K0=0  i64:L0  i64:K7=864
     1142  s4041  op132 add            i64:L18  i64:L0  i64:K20=608
     1143  s4045  op132 add            i64:L18  i64:L18  i64:K13=16
     1144  s4049  op98                 i32:K0=0  i64:L18  i64:K0=0
     1145  s4053  op180                i64:K0=0  i64:L0  i64:K245=616
     1146  s4057  op180                i64:K0=0  i64:L0  i64:K20=608
     1147  s4061  op132 add            i64:L18  i64:L0  i64:K21=352
     1148  s4065  op132 add            i64:L18  i64:L18  i64:K13=16
     1149  s4069  op98                 i32:K0=0  i64:L18  i64:K0=0
     1150  s4073  op180                i64:K0=0  i64:L0  i64:K76=360
     1151  s4077  op180                i64:K0=0  i64:L0  i64:K21=352
     1152  s4081  op163 assign         i32:L7  i32:K10=6
     1153  s4084  op235 global.get     i64:L18  i32:K1=1
     1154  s4087  op132 add            i64:L18  i64:L18  i64:K39=1024
     1155  s4091  op142                i32:L18  i64:L18  i64:K0=0
     1156  s4095  op163 assign         i32:L16  i32:L18
     1157  s4098  op163 assign         i32:L3  i32:L18
     1158  s4101  op37  br             i32:K169=1178
     1159  s4103  op163 assign         i32:L3  i32:K0=0
     1160  s4106  op204 load           i32:L18  i64:L0  i64:K3=1120
     1161  s4110  op22  br_if          i32:L18  i32:K247=1167  i32:K167=1162
     1162  s4114  op163 assign         i32:L18  i32:L11
     1163  s4117  op132 add            i64:L19  i64:L0  i64:K3=1120
     1164  s4121  op163 assign         i32:L20  i32:L3
     1165  s4124  op4   call           void:-  i32:K2=2  i32:K249=2998  i32:L11  i64:L19  i32:L3
     1166  s4127  op37  br             i32:K70=1136
     1167  s4129  op132 add            i64:L18  i64:L0  i64:K3=1120
     1168  s4133  op163 assign         i64:L1  i64:L18
     1169  s4136  op37  br             i32:K165=1170
     1170  s4138  op132 add            i32:L18  i32:L3  i32:K1=1
     1171  s4142  op163 assign         i32:L3  i32:L18
     1172  s4145  op204 load           i32:L18  i64:L1  i64:K1=1
     1173  s4149  op163 assign         i32:L7  i32:L18
     1174  s4152  op132 add            i64:L18  i64:L1  i64:K1=1
     1175  s4156  op163 assign         i64:L1  i64:L18
     1176  s4159  op163 assign         i32:L18  i32:L7
     1177  s4162  op22  br_if          i32:L7  i32:K165=1170  i32:K167=1162
     1178  s4166  op163 assign         i32:L17  i32:L7
     1179  s4169  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1180  s4173  op163 assign         i32:L7  i32:L18
     1181  s4176  op163 assign         i32:L12  i32:L2
     1182  s4179  op132 add            i32:L18  i32:L2  i32:K1=1
     1183  s4183  op163 assign         i32:L2  i32:L18
     1184  s4186  op106                i32:L18  i32:L3  i32:K5=15
     1185  s4190  op163 assign         i32:L11  i32:L18
     1186  s4193  op192                i32:L18  i32:L3  i32:K4=4
     1187  s4197  op163 assign         i32:L3  i32:L18
     1188  s4200  op163 assign         i32:L18  i32:L11
     1189  s4203  op22  br_if          i32:L11  i32:K169=1178  i32:K251=1190
     1190  s4207  op65                 i32:L18  i32:K12=7  i32:L12
     1191  s4211  op163 assign         i32:L3  i32:L18
     1192  s4214  op16                 i32:L19  i32:L18  i32:K0=0
     1193  s4218  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1194  s4223  op163 assign         i32:L7  i32:L18
     1195  s4226  op132 add            i64:L18  i64:L0  i64:K7=864
     1196  s4230  op163 assign         i64:L1  i64:L18
     1197  s4233  op163 assign         i32:L18  i32:L12
     1198  s4236  op110                i32:L12  i32:K10=6  i32*:K163=1199  i32*:K253=1209
     1199  s4241  op132 add            i32:L18  i32:L7  i32:L2
     1200  s4245  op163 assign         i32:L2  i32:L18
     1201  s4248  op91                 i32:L18  i32:L18  i32:K1=1
     1202  s4252  op163 assign         i32:L11  i32:L18
     1203  s4255  op132 add            i32:L18  i32:L7  i32:L12
     1204  s4259  op202                i32:L18  i32:L18  i32:K2=2
     1205  s4263  op163 assign         i32:L3  i32:L18
     1206  s4266  op163 assign         i32:L18  i32:L7
     1207  s4269  op65                 i32:L19  i32:K0=0  i32:L12
     1208  s4273  op152                i32:L7  i32:L19  i32*:K161=1218  i32*:K255=1220
     1209  s4278  op132 add            i64:L18  i64:L0  i64:K7=864
     1210  s4282  op10                 i64:L19  i32:L3
     1211  s4285  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K18=48  i64:L19
     1212  s4288  op132 add            i64:L18  i64:L0  i64:K7=864
     1213  s4292  op10                 i64:L19  i32:L17
     1214  s4295  op132 add            i64:L18  i64:L18  i64:L19
     1215  s4299  op132 add            i64:L18  i64:L18  i64:K1=1
     1216  s4303  op163 assign         i64:L1  i64:L18
     1217  s4306  op37  br             i32:K163=1199
     1218  s4308  op163 assign         i32:L18  i32:L11
     1219  s4311  op22  br_if          i32:L11  i32:K256=1257  i32:K159=1248
     1220  s4315  op91                 i32:L18  i32:L2  i32:K44=2147483646
     1221  s4319  op163 assign         i32:L7  i32:L18
     1222  s4322  op163 assign         i32:L2  i32:K0=0
     1223  s4325  op37  br             i32:K158=1224
     1224  s4327  op235 global.get     i64:L19  i32:K1=1
     1225  s4330  op132 add            i64:L19  i64:L19  i64:K25=104
     1226  s4334  op163 assign         i64:L10  i64:L19
     1227  s4337  op192                i32:L20  i32:L16  i32:L3
     1228  s4341  op10                 i64:L20  i32:L20
     1229  s4344  op91                 i64:L20  i64:L20  i64:K5=15
     1230  s4348  op132 add            i64:L19  i64:L19  i64:L20
     1231  s4352  op204 load           i32:L19  i64:L19  i64:K0=0
     1232  s4356  op44  store          i32:L19  i64:L1  i64:K0=0
     1233  s4360  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1234  s4364  op192                i32:L20  i32:L16  i32:L21
     1235  s4368  op10                 i64:L20  i32:L20
     1236  s4371  op91                 i64:L20  i64:L20  i64:K5=15
     1237  s4375  op132 add            i64:L19  i64:L10  i64:L20
     1238  s4379  op204 load           i32:L19  i64:L19  i64:K0=0
     1239  s4383  op44  store          i32:L19  i64:L1  i64:K1=1
     1240  s4387  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1241  s4391  op163 assign         i32:L3  i32:L18
     1242  s4394  op132 add            i64:L18  i64:L1  i64:K2=2
     1243  s4398  op163 assign         i64:L1  i64:L18
     1244  s4401  op132 add            i32:L18  i32:L2  i32:K2=2
     1245  s4405  op163 assign         i32:L2  i32:L18
     1246  s4408  op163 assign         i32:L19  i32:L7
     1247  s4411  op55                 i32:L18  i32:L7  i32*:K158=1224  i32*:K161=1218
     1248  s4416  op163 assign         i32:L2  i32:K0=0
     1249  s4419  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1250  s4423  op163 assign         i32:L7  i32:K10=6
     1251  s4426  op235 global.get     i64:L18  i32:K1=1
     1252  s4429  op132 add            i64:L18  i64:L18  i64:K204=1028
     1253  s4433  op142                i32:L18  i64:L18  i64:K0=0
     1254  s4437  op163 assign         i32:L16  i32:L18
     1255  s4440  op163 assign         i32:L3  i32:L18
     1256  s4443  op37  br             i32:K157=1269
     1257  s4445  op235 global.get     i64:L19  i32:K1=1
     1258  s4448  op132 add            i64:L19  i64:L19  i64:K25=104
     1259  s4452  op163 assign         i32:L21  i32:L3
     1260  s4455  op192                i32:L20  i32:L16  i32:L3
     1261  s4459  op10                 i64:L20  i32:L20
     1262  s4462  op91                 i64:L20  i64:L20  i64:K5=15
     1263  s4466  op132 add            i64:L19  i64:L19  i64:L20
     1264  s4470  op204 load           i32:L19  i64:L19  i64:K0=0
     1265  s4474  op44  store          i32:L19  i64:L1  i64:K0=0
     1266  s4478  op132 add            i64:L18  i64:L1  i64:K1=1
     1267  s4482  op163 assign         i64:L1  i64:L18
     1268  s4485  op37  br             i32:K159=1248
     1269  s4487  op163 assign         i32:L17  i32:L7
     1270  s4490  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1271  s4494  op163 assign         i32:L7  i32:L18
     1272  s4497  op163 assign         i32:L12  i32:L2
     1273  s4500  op132 add            i32:L18  i32:L2  i32:K1=1
     1274  s4504  op163 assign         i32:L2  i32:L18
     1275  s4507  op106                i32:L18  i32:L3  i32:K5=15
     1276  s4511  op163 assign         i32:L11  i32:L18
     1277  s4514  op192                i32:L18  i32:L3  i32:K4=4
     1278  s4518  op163 assign         i32:L3  i32:L18
     1279  s4521  op163 assign         i32:L18  i32:L11
     1280  s4524  op22  br_if          i32:L11  i32:K157=1269  i32:K260=1281
     1281  s4528  op65                 i32:L18  i32:K12=7  i32:L12
     1282  s4532  op163 assign         i32:L3  i32:L18
     1283  s4535  op16                 i32:L19  i32:L18  i32:K0=0
     1284  s4539  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1285  s4544  op163 assign         i32:L7  i32:L18
     1286  s4547  op132 add            i64:L18  i64:L0  i64:K20=608
     1287  s4551  op163 assign         i64:L1  i64:L18
     1288  s4554  op163 assign         i32:L18  i32:L12
     1289  s4557  op110                i32:L12  i32:K10=6  i32*:K155=1290  i32*:K262=1300
     1290  s4562  op132 add            i32:L18  i32:L7  i32:L2
     1291  s4566  op163 assign         i32:L2  i32:L18
     1292  s4569  op91                 i32:L18  i32:L18  i32:K1=1
     1293  s4573  op163 assign         i32:L11  i32:L18
     1294  s4576  op132 add            i32:L18  i32:L7  i32:L12
     1295  s4580  op202                i32:L18  i32:L18  i32:K2=2
     1296  s4584  op163 assign         i32:L3  i32:L18
     1297  s4587  op163 assign         i32:L18  i32:L7
     1298  s4590  op65                 i32:L19  i32:K0=0  i32:L12
     1299  s4594  op152                i32:L7  i32:L19  i32*:K153=1309  i32*:K264=1311
     1300  s4599  op132 add            i64:L18  i64:L0  i64:K20=608
     1301  s4603  op10                 i64:L19  i32:L3
     1302  s4606  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K18=48  i64:L19
     1303  s4609  op132 add            i64:L18  i64:L0  i64:K20=608
     1304  s4613  op10                 i64:L19  i32:L17
     1305  s4616  op132 add            i64:L18  i64:L18  i64:L19
     1306  s4620  op132 add            i64:L18  i64:L18  i64:K1=1
     1307  s4624  op163 assign         i64:L1  i64:L18
     1308  s4627  op37  br             i32:K155=1290
     1309  s4629  op163 assign         i32:L18  i32:L11
     1310  s4632  op22  br_if          i32:L11  i32:K265=1348  i32:K151=1339
     1311  s4636  op91                 i32:L18  i32:L2  i32:K44=2147483646
     1312  s4640  op163 assign         i32:L7  i32:L18
     1313  s4643  op163 assign         i32:L2  i32:K0=0
     1314  s4646  op37  br             i32:K149=1315
     1315  s4648  op235 global.get     i64:L19  i32:K1=1
     1316  s4651  op132 add            i64:L19  i64:L19  i64:K25=104
     1317  s4655  op163 assign         i64:L10  i64:L19
     1318  s4658  op192                i32:L20  i32:L16  i32:L3
     1319  s4662  op10                 i64:L20  i32:L20
     1320  s4665  op91                 i64:L20  i64:L20  i64:K5=15
     1321  s4669  op132 add            i64:L19  i64:L19  i64:L20
     1322  s4673  op204 load           i32:L19  i64:L19  i64:K0=0
     1323  s4677  op44  store          i32:L19  i64:L1  i64:K0=0
     1324  s4681  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1325  s4685  op192                i32:L20  i32:L16  i32:L21
     1326  s4689  op10                 i64:L20  i32:L20
     1327  s4692  op91                 i64:L20  i64:L20  i64:K5=15
     1328  s4696  op132 add            i64:L19  i64:L10  i64:L20
     1329  s4700  op204 load           i32:L19  i64:L19  i64:K0=0
     1330  s4704  op44  store          i32:L19  i64:L1  i64:K1=1
     1331  s4708  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1332  s4712  op163 assign         i32:L3  i32:L18
     1333  s4715  op132 add            i64:L18  i64:L1  i64:K2=2
     1334  s4719  op163 assign         i64:L1  i64:L18
     1335  s4722  op132 add            i32:L18  i32:L2  i32:K2=2
     1336  s4726  op163 assign         i32:L2  i32:L18
     1337  s4729  op163 assign         i32:L19  i32:L7
     1338  s4732  op55                 i32:L18  i32:L7  i32*:K149=1315  i32*:K153=1309
     1339  s4737  op163 assign         i32:L2  i32:K0=0
     1340  s4740  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1341  s4744  op163 assign         i32:L7  i32:K10=6
     1342  s4747  op235 global.get     i64:L18  i32:K1=1
     1343  s4750  op132 add            i64:L18  i64:L18  i64:K129=216
     1344  s4754  op142                i32:L18  i64:L18  i64:K0=0
     1345  s4758  op163 assign         i32:L16  i32:L18
     1346  s4761  op163 assign         i32:L3  i32:L18
     1347  s4764  op37  br             i32:K147=1360
     1348  s4766  op235 global.get     i64:L19  i32:K1=1
     1349  s4769  op132 add            i64:L19  i64:L19  i64:K25=104
     1350  s4773  op163 assign         i32:L21  i32:L3
     1351  s4776  op192                i32:L20  i32:L16  i32:L3
     1352  s4780  op10                 i64:L20  i32:L20
     1353  s4783  op91                 i64:L20  i64:L20  i64:K5=15
     1354  s4787  op132 add            i64:L19  i64:L19  i64:L20
     1355  s4791  op204 load           i32:L19  i64:L19  i64:K0=0
     1356  s4795  op44  store          i32:L19  i64:L1  i64:K0=0
     1357  s4799  op132 add            i64:L18  i64:L1  i64:K1=1
     1358  s4803  op163 assign         i64:L1  i64:L18
     1359  s4806  op37  br             i32:K151=1339
     1360  s4808  op163 assign         i32:L17  i32:L7
     1361  s4811  op132 add            i32:L18  i32:L7  i32:K23=4294967295
     1362  s4815  op163 assign         i32:L7  i32:L18
     1363  s4818  op163 assign         i32:L12  i32:L2
     1364  s4821  op132 add            i32:L18  i32:L2  i32:K1=1
     1365  s4825  op163 assign         i32:L2  i32:L18
     1366  s4828  op106                i32:L18  i32:L3  i32:K5=15
     1367  s4832  op163 assign         i32:L11  i32:L18
     1368  s4835  op192                i32:L18  i32:L3  i32:K4=4
     1369  s4839  op163 assign         i32:L3  i32:L18
     1370  s4842  op163 assign         i32:L18  i32:L11
     1371  s4845  op22  br_if          i32:L11  i32:K147=1360  i32:K269=1372
     1372  s4849  op65                 i32:L18  i32:K12=7  i32:L12
     1373  s4853  op163 assign         i32:L3  i32:L18
     1374  s4856  op16                 i32:L19  i32:L18  i32:K0=0
     1375  s4860  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
     1376  s4865  op163 assign         i32:L7  i32:L18
     1377  s4868  op132 add            i64:L18  i64:L0  i64:K21=352
     1378  s4872  op163 assign         i64:L1  i64:L18
     1379  s4875  op163 assign         i32:L18  i32:L12
     1380  s4878  op110                i32:L12  i32:K10=6  i32*:K146=1381  i32*:K271=1391
     1381  s4883  op132 add            i32:L18  i32:L7  i32:L2
     1382  s4887  op163 assign         i32:L2  i32:L18
     1383  s4890  op91                 i32:L18  i32:L18  i32:K1=1
     1384  s4894  op163 assign         i32:L11  i32:L18
     1385  s4897  op132 add            i32:L18  i32:L7  i32:L12
     1386  s4901  op202                i32:L18  i32:L18  i32:K2=2
     1387  s4905  op163 assign         i32:L3  i32:L18
     1388  s4908  op163 assign         i32:L18  i32:L7
     1389  s4911  op65                 i32:L19  i32:K0=0  i32:L12
     1390  s4915  op152                i32:L7  i32:L19  i32*:K145=1400  i32*:K273=1402
     1391  s4920  op132 add            i64:L18  i64:L0  i64:K21=352
     1392  s4924  op10                 i64:L19  i32:L3
     1393  s4927  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K18=48  i64:L19
     1394  s4930  op132 add            i64:L18  i64:L0  i64:K21=352
     1395  s4934  op10                 i64:L19  i32:L17
     1396  s4937  op132 add            i64:L18  i64:L18  i64:L19
     1397  s4941  op132 add            i64:L18  i64:L18  i64:K1=1
     1398  s4945  op163 assign         i64:L1  i64:L18
     1399  s4948  op37  br             i32:K146=1381
     1400  s4950  op163 assign         i32:L18  i32:L11
     1401  s4953  op22  br_if          i32:L11  i32:K274=1439  i32:K143=1430
     1402  s4957  op91                 i32:L18  i32:L2  i32:K44=2147483646
     1403  s4961  op163 assign         i32:L7  i32:L18
     1404  s4964  op163 assign         i32:L2  i32:K0=0
     1405  s4967  op37  br             i32:K142=1406
     1406  s4969  op235 global.get     i64:L19  i32:K1=1
     1407  s4972  op132 add            i64:L19  i64:L19  i64:K25=104
     1408  s4976  op163 assign         i64:L10  i64:L19
     1409  s4979  op192                i32:L20  i32:L16  i32:L3
     1410  s4983  op10                 i64:L20  i32:L20
     1411  s4986  op91                 i64:L20  i64:L20  i64:K5=15
     1412  s4990  op132 add            i64:L19  i64:L19  i64:L20
     1413  s4994  op204 load           i32:L19  i64:L19  i64:K0=0
     1414  s4998  op44  store          i32:L19  i64:L1  i64:K0=0
     1415  s5002  op132 add            i32:L21  i32:L3  i32:K47=4294967292
     1416  s5006  op192                i32:L20  i32:L16  i32:L21
     1417  s5010  op10                 i64:L20  i32:L20
     1418  s5013  op91                 i64:L20  i64:L20  i64:K5=15
     1419  s5017  op132 add            i64:L19  i64:L10  i64:L20
     1420  s5021  op204 load           i32:L19  i64:L19  i64:K0=0
     1421  s5025  op44  store          i32:L19  i64:L1  i64:K1=1
     1422  s5029  op132 add            i32:L18  i32:L3  i32:K41=4294967288
     1423  s5033  op163 assign         i32:L3  i32:L18
     1424  s5036  op132 add            i64:L18  i64:L1  i64:K2=2
     1425  s5040  op163 assign         i64:L1  i64:L18
     1426  s5043  op132 add            i32:L18  i32:L2  i32:K2=2
     1427  s5047  op163 assign         i32:L2  i32:L18
     1428  s5050  op163 assign         i32:L19  i32:L7
     1429  s5053  op55                 i32:L18  i32:L7  i32*:K142=1406  i32*:K145=1400
     1430  s5058  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1431  s5062  op132 add            i64:L18  i64:L0  i64:K8=2144
     1432  s5066  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K19=256
     1433  s5069  op132 add            i64:L18  i64:L0  i64:K7=864
     1434  s5073  op163 assign         i64:L1  i64:L18
     1435  s5076  op132 add            i64:L18  i64:L0  i64:K8=2144
     1436  s5080  op163 assign         i64:L4  i64:L18
     1437  s5083  op163 assign         i64:L10  i64:L18
     1438  s5086  op37  br             i32:K139=1451
     1439  s5088  op235 global.get     i64:L19  i32:K1=1
     1440  s5091  op132 add            i64:L19  i64:L19  i64:K25=104
     1441  s5095  op163 assign         i32:L21  i32:L3
     1442  s5098  op192                i32:L20  i32:L16  i32:L3
     1443  s5102  op10                 i64:L20  i32:L20
     1444  s5105  op91                 i64:L20  i64:L20  i64:K5=15
     1445  s5109  op132 add            i64:L19  i64:L19  i64:L20
     1446  s5113  op204 load           i32:L19  i64:L19  i64:K0=0
     1447  s5117  op44  store          i32:L19  i64:L1  i64:K0=0
     1448  s5121  op132 add            i64:L18  i64:L1  i64:K1=1
     1449  s5125  op163 assign         i64:L1  i64:L18
     1450  s5128  op37  br             i32:K143=1430
     1451  s5130  op204 load           i32:L19  i64:L1  i64:K0=0
     1452  s5134  op163 assign         i32:L3  i32:L19
     1453  s5137  op44  store          i32:L19  i64:L10  i64:K0=0
     1454  s5141  op132 add            i64:L18  i64:L10  i64:K1=1
     1455  s5145  op163 assign         i64:L10  i64:L18
     1456  s5148  op132 add            i64:L18  i64:L1  i64:K1=1
     1457  s5152  op163 assign         i64:L1  i64:L18
     1458  s5155  op163 assign         i32:L18  i32:L19
     1459  s5158  op22  br_if          i32:L19  i32:K139=1451  i32:K137=1460
     1460  s5162  op163 assign         i64:L1  i64:L4
     1461  s5165  op132 add            i64:L18  i64:L4  i64:K1=1
     1462  s5169  op163 assign         i64:L4  i64:L18
     1463  s5172  op204 load           i32:L18  i64:L1  i64:K0=0
     1464  s5176  op22  br_if          i32:L18  i32:K137=1460  i32:K279=1465
     1465  s5180  op235 global.get     i64:L19  i32:K1=1
     1466  s5183  op132 add            i64:L19  i64:L19  i64:K69=46
     1467  s5187  op163 assign         i64:L10  i64:L19
     1468  s5190  op142                i32:L19  i64:L19  i64:K0=0
     1469  s5194  op98                 i32:L19  i64:L1  i64:K0=0
     1470  s5198  op132 add            i64:L18  i64:L1  i64:K4=4
     1471  s5202  op132 add            i64:L19  i64:L10  i64:K4=4
     1472  s5206  op172                i32:L19  i64:L19  i64:K0=0
     1473  s5210  op195                i32:L19  i64:L18  i64:K0=0
     1474  s5214  op132 add            i64:L18  i64:L0  i64:K8=2144
     1475  s5218  op163 assign         i64:L10  i64:L18
     1476  s5221  op37  br             i32:K131=1477
     1477  s5223  op163 assign         i64:L1  i64:L10
     1478  s5226  op132 add            i64:L18  i64:L10  i64:K1=1
     1479  s5230  op163 assign         i64:L10  i64:L18
     1480  s5233  op204 load           i32:L18  i64:L1  i64:K0=0
     1481  s5237  op22  br_if          i32:L18  i32:K131=1477  i32:K282=1482
     1482  s5241  op132 add            i64:L18  i64:L0  i64:K20=608
     1483  s5245  op163 assign         i64:L10  i64:L18
     1484  s5248  op37  br             i32:K130=1485
     1485  s5250  op204 load           i32:L19  i64:L10  i64:K0=0
     1486  s5254  op163 assign         i32:L3  i32:L19
     1487  s5257  op44  store          i32:L19  i64:L1  i64:K0=0
     1488  s5261  op132 add            i64:L18  i64:L1  i64:K1=1
     1489  s5265  op163 assign         i64:L1  i64:L18
     1490  s5268  op132 add            i64:L18  i64:L10  i64:K1=1
     1491  s5272  op163 assign         i64:L10  i64:L18
     1492  s5275  op163 assign         i32:L18  i32:L19
     1493  s5278  op22  br_if          i32:L19  i32:K130=1485  i32:K284=1494
     1494  s5282  op132 add            i64:L18  i64:L0  i64:K8=2144
     1495  s5286  op163 assign         i64:L10  i64:L18
     1496  s5289  op37  br             i32:K128=1497
     1497  s5291  op163 assign         i64:L1  i64:L10
     1498  s5294  op132 add            i64:L18  i64:L10  i64:K1=1
     1499  s5298  op163 assign         i64:L10  i64:L18
     1500  s5301  op204 load           i32:L18  i64:L1  i64:K0=0
     1501  s5305  op22  br_if          i32:L18  i32:K128=1497  i32:K286=1502
     1502  s5309  op235 global.get     i64:L19  i32:K1=1
     1503  s5312  op132 add            i64:L19  i64:L19  i64:K69=46
     1504  s5316  op163 assign         i64:L10  i64:L19
     1505  s5319  op142                i32:L19  i64:L19  i64:K0=0
     1506  s5323  op98                 i32:L19  i64:L1  i64:K0=0
     1507  s5327  op132 add            i64:L18  i64:L1  i64:K4=4
     1508  s5331  op132 add            i64:L19  i64:L10  i64:K4=4
     1509  s5335  op172                i32:L19  i64:L19  i64:K0=0
     1510  s5339  op195                i32:L19  i64:L18  i64:K0=0
     1511  s5343  op132 add            i64:L18  i64:L0  i64:K8=2144
     1512  s5347  op163 assign         i64:L10  i64:L18
     1513  s5350  op37  br             i32:K127=1514
     1514  s5352  op163 assign         i64:L1  i64:L10
     1515  s5355  op132 add            i64:L18  i64:L10  i64:K1=1
     1516  s5359  op163 assign         i64:L10  i64:L18
     1517  s5362  op204 load           i32:L18  i64:L1  i64:K0=0
     1518  s5366  op22  br_if          i32:L18  i32:K127=1514  i32:K288=1519
     1519  s5370  op132 add            i64:L18  i64:L0  i64:K21=352
     1520  s5374  op163 assign         i64:L10  i64:L18
     1521  s5377  op37  br             i32:K126=1522
     1522  s5379  op204 load           i32:L19  i64:L10  i64:K0=0
     1523  s5383  op163 assign         i32:L3  i32:L19
     1524  s5386  op44  store          i32:L19  i64:L1  i64:K0=0
     1525  s5390  op132 add            i64:L18  i64:L1  i64:K1=1
     1526  s5394  op163 assign         i64:L1  i64:L18
     1527  s5397  op132 add            i64:L18  i64:L10  i64:K1=1
     1528  s5401  op163 assign         i64:L10  i64:L18
     1529  s5404  op163 assign         i32:L18  i32:L19
     1530  s5407  op22  br_if          i32:L19  i32:K126=1522  i32:K290=1531
     1531  s5411  op4   call           i64:L18  i32:K38=11  i64:K0=0
     1532  s5414  op201                i32:L18  i64:L18
     1533  s5417  op4   call           void:-  i32:K53=17  i32:L18
     1534  s5420  op235 global.get     i64:L18  i32:K1=1
     1535  s5423  op163 assign         i64:L1  i64:L18
     1536  s5426  op132 add            i64:L18  i64:L0  i64:K8=2144
     1537  s5430  op132 add            i64:L19  i64:L0  i64:K8=2144
     1538  s5434  op4   call           i64:L19  i32:K34=12  i64:L19
     1539  s5437  op201                i32:L19  i64:L19
     1540  s5440  op163 assign         i32:L7  i32:L19
     1541  s5443  op132 add            i32:L19  i32:L19  i32:K13=16
     1542  s5447  op163 assign         i32:L2  i32:L19
     1543  s5450  op83                 i64:L19  i32:L19
     1544  s5453  op4   call           i64:L19  i32:K29=14  i64:L19
     1545  s5456  op163 assign         i64:L10  i64:L19
     1546  s5459  op132 add            i64:L20  i64:L1  i64:K66=240
     1547  s5463  op163 assign         i32:L21  i32:L7
     1548  s5466  op4   call           void:-  i32:K57=27  i64:L18  i64:L19  i64:L20  i32:L7
     1549  s5469  op163 assign         i32:L3  i32:K0=0
     1550  s5472  op132 add            i64:L18  i64:L0  i64:K3=1120
     1551  s5476  op4   call           i64:L18  i32:K6=21  i64:L18  i32:K0=0  i64:K14=512
     1552  s5479  op163 assign         i32:L19  i32:L2
     1553  s5482  op132 add            i64:L20  i64:L0  i64:K3=1120
     1554  s5486  op4   call           i32:L18  i32:K51=28  i64:L10  i32:L2  i64:L20  i32:K14=512
     1555  s5489  op204 load           i32:L18  i64:L0  i64:K3=1120
     1556  s5493  op22  br_if          i32:L18  i32:K292=1563  i32:K122=1557
     1557  s5497  op132 add            i64:L19  i64:L0  i64:K3=1120
     1558  s5501  op163 assign         i32:L20  i32:L3
     1559  s5504  op4   call           void:-  i32:K2=2  i32:K294=2999  i32:L7  i64:L19  i32:L3
     1560  s5507  op163 assign         i64:L18  i64:L10
     1561  s5510  op4   call           void:-  i32:K5=15  i64:L10
     1562  s5513  op37  br             i32:K195=982
     1563  s5515  op132 add            i64:L18  i64:L0  i64:K3=1120
     1564  s5519  op163 assign         i64:L1  i64:L18
     1565  s5522  op37  br             i32:K121=1566
     1566  s5524  op132 add            i32:L18  i32:L3  i32:K1=1
     1567  s5528  op163 assign         i32:L3  i32:L18
     1568  s5531  op204 load           i32:L18  i64:L1  i64:K1=1
     1569  s5535  op163 assign         i32:L2  i32:L18
     1570  s5538  op132 add            i64:L18  i64:L1  i64:K1=1
     1571  s5542  op163 assign         i64:L1  i64:L18
     1572  s5545  op163 assign         i32:L18  i32:L2
     1573  s5548  op22  br_if          i32:L2  i32:K121=1566  i32:K122=1557
```
