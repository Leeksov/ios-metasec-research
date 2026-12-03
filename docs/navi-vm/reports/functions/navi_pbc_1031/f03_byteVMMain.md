# navi_pbc_1031 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_1031` |
| local index | 3 |
| wasm function index | 24  (after 21 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,511 bytes |
| record XOR key | 0xEA (shared by all sections) |

## Frame and locals

- locals: 34 in 4 groups — 15×i32, 0×i64, 19×i32, 0×i64
- frame: **5692 slots** (45536 bytes), from replaying `sub_31AC164`
- instructions: **1610**
- index-stream entries: 1616  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 33

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 512 | 31.8% | 24 | assign |
| `op132` | 392 | 24.3% | 32 | add |
| `op204` | 97 | 6.0% | 32 | load |
| `op22` | 81 | 5.0% | 32 | br_if |
| `op37` | 74 | 4.6% | 16 | br |
| `op4` | 69 | 4.3% | 24 | call |
| `op44` | 42 | 2.6% | 32 | store |
| `op55` | 39 | 2.4% | 40 |  |
| `op180` | 39 | 2.4% | 32 |  |
| `op235` | 38 | 2.4% | 24 | global.get |
| `op10` | 31 | 1.9% | 24 |  |
| `op91` | 30 | 1.9% | 32 |  |
| `op142` | 26 | 1.6% | 32 |  |
| `op192` | 24 | 1.5% | 32 |  |
| `op98` | 18 | 1.1% | 32 |  |
| `op150` | 16 | 1.0% | 32 |  |
| `op65` | 13 | 0.8% | 32 |  |
| `op202` | 8 | 0.5% | 32 |  |
| `op21` | 8 | 0.5% | 32 |  |
| `op195` | 7 | 0.4% | 32 |  |
| `op152` | 7 | 0.4% | 40 |  |
| `op106` | 6 | 0.4% | 32 |  |
| `op70` | 6 | 0.4% | 40 |  |
| `op110` | 6 | 0.4% | 40 |  |
| `op16` | 6 | 0.4% | 32 |  |
| `op201` | 4 | 0.2% | 24 |  |
| `op172` | 2 | 0.1% | 32 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op158` | 2 | 0.1% | 40 |  |
| `op83` | 2 | 0.1% | 24 |  |
| `op19` | 1 | 0.1% | 16 | return |
| `op78` | 1 | 0.1% | 40 |  |
| `op187` | 1 | 0.1% | 24 |  |

## Calls

69 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 35 | s119 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 37 | s125 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 96 | s339 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 98 | s346 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 15, 36 |
| 100 | s353 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 102 | s360 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 15, 36 |
| 104 | s367 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 26 |
| 118 | s420 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 15, 26, 16, 17 |
| 144 | s516 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 297, 296, 15, 7 |
| 165 | s587 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 26 |
| 168 | s597 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 15, 36 |
| 169 | s600 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 174 | s617 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 234, 263, 15, 11 |
| 182 | s641 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 396 | s1412 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 399 | s1422 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 402 | s1433 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 404 | s1440 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 410 | s1461 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 26 |
| 422 | s1505 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 15, 26, 16, 0 |
| 476 | s1694 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 309, 303, 15, 3 |
| 496 | s1762 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 498 | s1769 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 15, 36 |
| 500 | s1776 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 531 | s1886 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 583 | s2079 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 55 |
| 585 | s2086 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 55 |
| 588 | s2097 | `op4` | i32 | `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 155, 15, 16, 0, 0, 0, 0, 0 |
| 591 | s2108 | `op4` | i32 | `env.deadFun48` | `(i32, i64, i64, i64, i64, i64, i64, i64) -> i32` | 155, 15, 16, 0, 0, 0, 0, 0 |
| 599 | s2139 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 601 | s2146 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 160, 0, 0, 15, 36 |
| 603 | s2153 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 605 | s2160 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 11, 0, 0, 15, 36 |
| 607 | s2167 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 609 | s2174 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 76, 0, 0, 15, 36 |
| 611 | s2181 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 642 | s2291 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 698 | s2501 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 28, 15, 9, 16, 9 |
| 703 | s2520 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 28, 15, 9, 16, 9 |
| 753 | s2700 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 842 | s3014 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 881 | s3153 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 26 |
| 1001 | s3568 | `op4` | void | `func25` | `(i32, i64, i64, i64, i64) -> void` | 10, 15, 27, 0, 0 |
| 1023 | s3640 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 1025 | s3647 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 15, 36 |
| 1031 | s3669 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1069 | s3802 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 1154 | s4098 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 15 |
| 1160 | s4117 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 16 |
| 1164 | s4130 | `op4` | void | `func26` | `(i64, i64, i64, i32) -> void` | 15, 16, 17, 11 |
| 1167 | s4140 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 53 |
| 1170 | s4150 | `op4` | i32 | `func27` | `(i64, i32, i64, i32) -> i32` | 10, 3, 17, 53 |
| 1172 | s4158 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1201 | s4264 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 249, 11, 16, 3 |
| 1247 | s4425 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 1338 | s4746 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 1429 | s5067 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 20, 16 |
| 1468 | s5206 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 19 |
| 1567 | s5551 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1569 | s5557 | `op4` | void | `env.srand` | `(i32) -> void` | 15 |
| 1574 | s5574 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 16 |
| 1580 | s5593 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 16 |
| 1584 | s5606 | `op4` | void | `func26` | `(i64, i64, i64, i32) -> void` | 15, 16, 17, 7 |
| 1587 | s5616 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 15, 0, 26 |
| 1590 | s5626 | `op4` | i32 | `func27` | `(i64, i32, i64, i32) -> i32` | 10, 2, 17, 26 |
| 1595 | s5644 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 293, 7, 16, 3 |
| 1597 | s5650 | `op4` | void | `env.free` | `(i64) -> void` | 10 |

Callees, by frequency: `env.memset`×28, `func25`×6, `env.testFun7`×5, `env.testFun54`×3, `env.time`×3, `env.testFun53`×2, `env.testFun55`×2, `env.snprintf`×2, `env.testFun5`×2, `env.deadFun48`×2, `env.strlen`×2, `env.malloc`×2, `func26`×2, `func27`×2, `env.free`×2, `env.testFun36`×1, `env.testFun3`×1, `env.testFun37`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [1020]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L15  i32:K0=0
        1  s3     op65                 i64:L15  i64:L15  i64:K95=2480
        2  s7     op163 assign         i64:L0  i64:L15
        3  s10    op175                i32:K0=0  i64:L15
        4  s13    op235 global.get     i64:L15  i32:K1=1
        5  s16    op132 add            i64:L15  i64:L15  i64:K46=208
        6  s20    op163 assign         i64:L1  i64:L15
        7  s23    op142                i32:L16  i64:L15  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L16
        9  s30    op132 add            i32:L16  i32:L16  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L16
       11  s37    op98                 i32:L16  i64:L15  i64:K0=0
       12  s41    op163 assign         i32:L15  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K31=14  i32:K16=16
       14  s48    op163 assign         i32:L15  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K96=161  i32*:K354=163
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L15  i32:K2=2  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L15
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L15  i32:K5=4
       22  s74    op163 assign         i32:L7  i32:L15
       23  s77    op22  br_if          i32:L15  i32:K82=35  i32:K27=24
       24  s81    op235 global.get     i64:L15  i32:K1=1
       25  s84    op163 assign         i64:L1  i64:L15
       26  s87    op132 add            i64:L15  i64:L15  i64:K120=232
       27  s91    op180                i64:L6  i64:L15  i64:K0=0
       28  s95    op132 add            i64:L15  i64:L1  i64:K340=224
       29  s99    op163 assign         i64:L16  i64:L5
       30  s102   op180                i64:L5  i64:L15  i64:K0=0
       31  s106   op163 assign         i32:L3  i32:K0=0
       32  s109   op163 assign         i32:L2  i32:K0=0
       33  s112   op163 assign         i64:L15  i64:L5
       34  s115   op22  br_if          i64:L5  i32:K330=74  i32:K78=72
       35  s119   op4   call           i64:L15  i32:K2=2  i32:L2
       36  s122   op163 assign         i64:L6  i64:L15
       37  s125   op4   call           i64:L15  i32:K11=3  i32:L2
       38  s128   op163 assign         i64:L8  i64:L15
       39  s131   op22  br_if          i64:L15  i32:K44=44  i32:K38=40
       40  s135   op132 add            i32:L15  i32:L2  i32:K1=1
       41  s139   op163 assign         i32:L2  i32:L15
       42  s142   op163 assign         i32:L16  i32:L7
       43  s145   op55                 i32:L15  i32:L7  i32*:K82=35  i32*:K329=70
       44  s150   op204 load           i32:L15  i64:L8  i64:K0=0
       45  s154   op163 assign         i32:L3  i32:L15
       46  s157   op22  br_if          i32:L15  i32:K43=47  i32:K38=40
       47  s161   op235 global.get     i64:L15  i32:K1=1
       48  s164   op132 add            i64:L15  i64:L15  i64:K42=64
       49  s168   op132 add            i64:L15  i64:L15  i64:K1=1
       50  s172   op163 assign         i64:L1  i64:L15
       51  s175   op163 assign         i64:L9  i64:K322=38
       52  s178   op132 add            i64:L15  i64:L8  i64:K1=1
       53  s182   op163 assign         i64:L8  i64:L15
       54  s185   op163 assign         i64:L10  i64:L15
       55  s188   op163 assign         i32:L15  i32:L3
       56  s191   op55                 i32:L3  i32:K30=85  i32*:K44=44  i32*:K58=57
       57  s196   op204 load           i32:L15  i64:L10  i64:K0=0
       58  s200   op163 assign         i32:L3  i32:L15
       59  s203   op204 load           i32:L16  i64:L1  i64:K0=0
       60  s207   op55                 i32:L15  i32:L16  i32*:K44=44  i32*:K75=61
       61  s212   op163 assign         i32:L15  i32:L3
       62  s215   op22  br_if          i32:L3  i32:K73=63  i32:K27=24
       63  s219   op132 add            i64:L15  i64:L10  i64:K1=1
       64  s223   op163 assign         i64:L10  i64:L15
       65  s226   op132 add            i64:L15  i64:L1  i64:K1=1
       66  s230   op163 assign         i64:L1  i64:L15
       67  s233   op132 add            i64:L15  i64:L9  i64:K32=18446744073709551615
       68  s237   op163 assign         i64:L9  i64:L15
       69  s240   op55                 i64:L15  i64:K0=0  i32*:K58=57  i32*:K27=24
       70  s245   op163 assign         i64:L6  i64:K0=0
       71  s248   op37  br             i32:K27=24
       72  s250   op163 assign         i64:L15  i64:L6
       73  s253   op22  br_if          i64:L6  i32:K316=121  i32:K136=94
       74  s257   op163 assign         i32:L2  i32:K141=2646960009
       75  s260   op37  br             i32:K144=76
       76  s262   op202                i64:L16  i64:L4  i64:K2=2
       77  s266   op132 add            i64:L15  i64:L5  i64:L16
       78  s270   op163 assign         i64:L1  i64:L15
       79  s273   op132 add            i64:L15  i64:L15  i64:K29=12
       80  s277   op142                i32:L15  i64:L15  i64:K0=0
       81  s281   op132 add            i64:L16  i64:L1  i64:K9=8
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
       93  s327   op55                 i64:L15  i64:K53=1024  i32*:K144=76  i32*:K78=72
       94  s332   op163 assign         i32:L7  i32:K0=0
       95  s335   op132 add            i64:L15  i64:L0  i64:K14=2224
       96  s339   op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
       97  s342   op132 add            i64:L15  i64:L0  i64:K14=2224
       98  s346   op4   call           i32:L15  i32:K10=7  i64:L15  i32:K36=200
       99  s349   op132 add            i64:L15  i64:L0  i64:K12=912
      100  s353   op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      101  s356   op132 add            i64:L15  i64:L0  i64:K12=912
      102  s360   op4   call           i32:L15  i32:K13=6  i64:L15  i32:K36=200
      103  s363   op132 add            i64:L15  i64:L0  i64:K3=1200
      104  s367   op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K26=512
      105  s370   op132 add            i64:L15  i64:L0  i64:K59=52
      106  s374   op98                 i32:L3  i64:L15  i64:K0=0
      107  s378   op132 add            i64:L15  i64:L0  i64:K20=48
      108  s382   op98                 i32:L2  i64:L15  i64:K0=0
      109  s386   op235 global.get     i64:L15  i32:K1=1
      110  s389   op163 assign         i64:L1  i64:L15
      111  s392   op132 add            i64:L16  i64:L0  i64:K12=912
      112  s396   op180                i64:L16  i64:L0  i64:K38=40
      113  s400   op132 add            i64:L16  i64:L0  i64:K14=2224
      114  s404   op180                i64:L16  i64:L0  i64:K18=32
      115  s408   op132 add            i64:L15  i64:L0  i64:K3=1200
      116  s412   op132 add            i64:L16  i64:L1  i64:K16=16
      117  s416   op132 add            i64:L17  i64:L0  i64:K18=32
      118  s420   op4   call           i32:L15  i32:K6=15  i64:L15  i64:K26=512  i64:L16  i64:L17
      119  s423   op204 load           i32:L15  i64:L0  i64:K3=1200
      120  s427   op22  br_if          i32:L15  i32:K299=150  i32:K147=142
      121  s431   op163 assign         i32:L3  i32:K141=2646960009
      122  s434   op163 assign         i64:L10  i64:K0=0
      123  s437   op37  br             i32:K66=124
      124  s439   op202                i64:L16  i64:L10  i64:K2=2
      125  s443   op132 add            i64:L15  i64:L6  i64:L16
      126  s447   op163 assign         i64:L1  i64:L15
      127  s450   op132 add            i64:L15  i64:L15  i64:K29=12
      128  s454   op142                i32:L15  i64:L15  i64:K0=0
      129  s458   op132 add            i64:L16  i64:L1  i64:K9=8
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
      141  s504   op55                 i64:L15  i64:K53=1024  i32*:K66=124  i32*:K136=94
      142  s509   op132 add            i64:L15  i64:L0  i64:K3=1200
      143  s513   op163 assign         i32:L16  i32:L7
      144  s516   op4   call           void:-  i32:K1=1  i32:K297=2001  i32:K296=2501030  i64:L15  i32:L7
      145  s519   op235 global.get     i64:L15  i32:K1=1
      146  s522   op132 add            i64:L15  i64:L15  i64:K46=208
      147  s526   op142                i32:L15  i64:L15  i64:K0=0
      148  s530   op163 assign         i32:L3  i32:L15
      149  s533   op37  br             i32:K31=14
      150  s535   op132 add            i64:L15  i64:L0  i64:K3=1200
      151  s539   op163 assign         i64:L1  i64:L15
      152  s542   op37  br             i32:K167=153
      153  s544   op132 add            i32:L15  i32:L7  i32:K1=1
      154  s548   op163 assign         i32:L7  i32:L15
      155  s551   op204 load           i32:L15  i64:L1  i64:K1=1
      156  s555   op163 assign         i32:L3  i32:L15
      157  s558   op132 add            i64:L15  i64:L1  i64:K1=1
      158  s562   op163 assign         i64:L1  i64:L15
      159  s565   op163 assign         i32:L15  i32:L3
      160  s568   op22  br_if          i32:L3  i32:K167=153  i32:K147=142
      161  s572   op163 assign         i32:L15  i32:L3
      162  s575   op55                 i32:L3  i32:K11=3  i32*:K209=391  i32*:K241=393
      163  s580   op163 assign         i32:L11  i32:K0=0
      164  s583   op132 add            i64:L15  i64:L0  i64:K3=1200
      165  s587   op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K26=512
      166  s590   op235 global.get     i64:L15  i32:K1=1
      167  s593   op132 add            i64:L15  i64:L15  i64:K86=240
      168  s597   op4   call           i32:L15  i32:K9=8  i64:L15  i32:K36=200
      169  s600   op4   call           i32:L15  i32:K5=4
      170  s603   op163 assign         i32:L12  i32:L15
      171  s606   op22  br_if          i32:L15  i32:K240=180  i32:K88=172
      172  s610   op132 add            i64:L15  i64:L0  i64:K3=1200
      173  s614   op163 assign         i32:L16  i32:L11
      174  s617   op4   call           void:-  i32:K1=1  i32:K234=2002  i32:K263=2501150  i64:L15  i32:L11
      175  s620   op235 global.get     i64:L15  i32:K1=1
      176  s623   op132 add            i64:L15  i64:L15  i64:K46=208
      177  s627   op142                i32:L15  i64:L15  i64:K0=0
      178  s631   op163 assign         i32:L3  i32:L15
      179  s634   op37  br             i32:K96=161
      180  s636   op163 assign         i32:L2  i32:K0=0
      181  s639   op37  br             i32:K185=182
      182  s641   op4   call           i64:L15  i32:K11=3  i32:L2
      183  s644   op163 assign         i64:L6  i64:L15
      184  s647   op163 assign         i64:L1  i64:L15
      185  s650   op22  br_if          i64:L15  i32:K33=190  i32:K41=186
      186  s654   op132 add            i32:L15  i32:L2  i32:K1=1
      187  s658   op163 assign         i32:L2  i32:L15
      188  s661   op163 assign         i32:L16  i32:L12
      189  s664   op55                 i32:L15  i32:L12  i32*:K185=182  i32*:K266=377
      190  s669   op163 assign         i64:L10  i64:L1
      191  s672   op204 load           i32:L15  i64:L1  i64:K0=0
      192  s676   op163 assign         i32:L3  i32:L15
      193  s679   op22  br_if          i32:L15  i32:K267=194  i32:K276=198
      194  s683   op132 add            i64:L15  i64:L10  i64:K1=1
      195  s687   op163 assign         i64:L1  i64:L15
      196  s690   op163 assign         i32:L15  i32:L3
      197  s693   op55                 i32:L3  i32:K43=47  i32*:K33=190  i32*:K277=363
      198  s698   op163 assign         i64:L15  i64:L6
      199  s701   op163 assign         i64:L9  i64:L6
      200  s704   op37  br             i32:K80=212
      201  s706   op163 assign         i64:L15  i64:L1
      202  s709   op195                i32:K66=124  i64:L1  i64:K0=0
      203  s713   op37  br             i32:K41=186
      204  s715   op163 assign         i32:L3  i32:K0=0
      205  s718   op163 assign         i64:L1  i64:L6
      206  s721   op204 load           i32:L15  i64:L6  i64:K0=0
      207  s725   op22  br_if          i32:L15  i32:K79=333  i32:K171=326
      208  s729   op163 assign         i64:L16  i64:L1
      209  s732   op132 add            i64:L15  i64:L6  i64:L1
      210  s736   op163 assign         i64:L1  i64:L15
      211  s739   op37  br             i32:K170=283
      212  s741   op204 load           i32:L15  i64:L9  i64:K0=0
      213  s745   op163 assign         i32:L3  i32:L15
      214  s748   op22  br_if          i32:L15  i32:K77=215  i32:K278=225
      215  s752   op235 global.get     i64:L15  i32:K1=1
      216  s755   op132 add            i64:L15  i64:L15  i64:K0=0
      217  s759   op132 add            i64:L15  i64:L15  i64:K1=1
      218  s763   op163 assign         i64:L1  i64:L15
      219  s766   op163 assign         i64:L4  i64:K31=14
      220  s769   op132 add            i64:L15  i64:L9  i64:K1=1
      221  s773   op163 assign         i64:L9  i64:L15
      222  s776   op163 assign         i64:L10  i64:L15
      223  s779   op163 assign         i32:L15  i32:L3
      224  s782   op55                 i32:L3  i32:K43=47  i32*:K80=212  i32*:K168=258
      225  s787   op163 assign         i64:L15  i64:L6
      226  s790   op163 assign         i64:L1  i64:L6
      227  s793   op37  br             i32:K24=228
      228  s795   op163 assign         i64:L10  i64:L1
      229  s798   op204 load           i32:L15  i64:L1  i64:K0=0
      230  s802   op163 assign         i32:L3  i32:L15
      231  s805   op22  br_if          i32:L15  i32:K120=232  i32:K283=204
      232  s809   op132 add            i64:L15  i64:L10  i64:K1=1
      233  s813   op163 assign         i64:L1  i64:L15
      234  s816   op163 assign         i32:L15  i32:L3
      235  s819   op55                 i32:L3  i32:K43=47  i32*:K24=228  i32*:K285=236
      236  s824   op204 load           i32:L15  i64:L1  i64:K0=0
      237  s828   op55                 i32:L15  i32:K287=112  i32*:K24=228  i32*:K292=238
      238  s833   op204 load           i32:L15  i64:L10  i64:K2=2
      239  s837   op55                 i32:L15  i32:K153=114  i32*:K24=228  i32*:K86=240
      240  s842   op204 load           i32:L15  i64:L10  i64:K11=3
      241  s846   op55                 i32:L15  i32:K152=105  i32*:K24=228  i32*:K295=242
      242  s851   op204 load           i32:L15  i64:L10  i64:K5=4
      243  s855   op55                 i32:L15  i32:K319=118  i32*:K24=228  i32*:K320=244
      244  s860   op204 load           i32:L15  i64:L10  i64:K17=5
      245  s864   op55                 i32:L15  i32:K333=97  i32*:K24=228  i32*:K338=246
      246  s869   op204 load           i32:L15  i64:L10  i64:K13=6
      247  s873   op55                 i32:L15  i32:K359=116  i32*:K24=228  i32*:K368=248
      248  s878   op204 load           i32:L15  i64:L10  i64:K10=7
      249  s882   op55                 i32:L15  i32:K223=101  i32*:K24=228  i32*:K232=250
      250  s887   op204 load           i32:L15  i64:L10  i64:K9=8
      251  s891   op55                 i32:L15  i32:K43=47  i32*:K24=228  i32*:K60=252
      252  s896   op163 assign         i32:L3  i32:K0=0
      253  s899   op163 assign         i64:L1  i64:L6
      254  s902   op204 load           i32:L15  i64:L6  i64:K0=0
      255  s906   op22  br_if          i32:L15  i32:K93=272  i32:K19=256
      256  s910   op163 assign         i64:L1  i64:K0=0
      257  s913   op37  br             i32:K46=208
      258  s915   op204 load           i32:L15  i64:L10  i64:K0=0
      259  s919   op163 assign         i32:L3  i32:L15
      260  s922   op204 load           i32:L16  i64:L1  i64:K0=0
      261  s926   op55                 i32:L15  i32:L16  i32*:K80=212  i32*:K94=262
      262  s931   op163 assign         i32:L15  i32:L3
      263  s934   op22  br_if          i32:L3  i32:K89=264  i32:K41=186
      264  s938   op132 add            i64:L15  i64:L10  i64:K1=1
      265  s942   op163 assign         i64:L10  i64:L15
      266  s945   op132 add            i64:L15  i64:L1  i64:K1=1
      267  s949   op163 assign         i64:L1  i64:L15
      268  s952   op132 add            i64:L15  i64:L4  i64:K32=18446744073709551615
      269  s956   op163 assign         i64:L4  i64:L15
      270  s959   op187                i32:L15  i64:L15
      271  s962   op22  br_if          i32:L15  i32:K41=186  i32:K168=258
      272  s966   op132 add            i32:L15  i32:L3  i32:K1=1
      273  s970   op163 assign         i32:L3  i32:L15
      274  s973   op204 load           i32:L15  i64:L1  i64:K1=1
      275  s977   op163 assign         i32:L7  i32:L15
      276  s980   op132 add            i64:L15  i64:L1  i64:K1=1
      277  s984   op163 assign         i64:L1  i64:L15
      278  s987   op163 assign         i32:L15  i32:L7
      279  s990   op22  br_if          i32:L7  i32:K93=272  i32:K367=280
      280  s994   op10                 i64:L15  i32:L3
      281  s997   op163 assign         i64:L1  i64:L15
      282  s1000  op37  br             i32:K46=208
      283  s1002  op163 assign         i64:L10  i64:L1
      284  s1005  op132 add            i64:L15  i64:L1  i64:K32=18446744073709551615
      285  s1009  op163 assign         i64:L1  i64:L15
      286  s1012  op204 load           i32:L15  i64:L15  i64:K0=0
      287  s1016  op55                 i32:L15  i32:K43=47  i32*:K170=283  i32*:K365=288
      288  s1021  op163 assign         i32:L3  i32:K0=0
      289  s1024  op37  br             i32:K98=290
      290  s1026  op132 add            i32:L15  i32:L3  i32:K1=1
      291  s1030  op163 assign         i32:L3  i32:L15
      292  s1033  op204 load           i32:L15  i64:L1  i64:K1=1
      293  s1037  op163 assign         i32:L7  i32:L15
      294  s1040  op132 add            i64:L15  i64:L1  i64:K1=1
      295  s1044  op163 assign         i64:L1  i64:L15
      296  s1047  op163 assign         i32:L15  i32:L7
      297  s1050  op22  br_if          i32:L7  i32:K98=290  i32:K364=298
      298  s1054  op132 add            i64:L15  i64:L0  i64:K3=1200
      299  s1058  op163 assign         i64:L4  i64:L15
      300  s1061  op163 assign         i32:L16  i32:L11
      301  s1064  op132 add            i32:L15  i32:L3  i32:L11
      302  s1068  op163 assign         i32:L11  i32:L15
      303  s1071  op158                i32:L15  i32:K100=499  i32*:K41=186  i32*:K101=304
      304  s1076  op163 assign         i64:L1  i64:L4
      305  s1079  op132 add            i64:L15  i64:L4  i64:K1=1
      306  s1083  op163 assign         i64:L4  i64:L15
      307  s1086  op204 load           i32:L15  i64:L1  i64:K0=0
      308  s1090  op22  br_if          i32:L15  i32:K101=304  i32:K102=309
      309  s1094  op204 load           i32:L16  i64:L10  i64:K0=0
      310  s1098  op163 assign         i32:L3  i32:L16
      311  s1101  op44  store          i32:L16  i64:L1  i64:K0=0
      312  s1105  op132 add            i64:L15  i64:L1  i64:K1=1
      313  s1109  op163 assign         i64:L1  i64:L15
      314  s1112  op132 add            i64:L15  i64:L10  i64:K1=1
      315  s1116  op163 assign         i64:L10  i64:L15
      316  s1119  op163 assign         i32:L15  i32:L16
      317  s1122  op22  br_if          i32:L16  i32:K102=309  i32:K362=318
      318  s1126  op132 add            i64:L15  i64:L0  i64:K3=1200
      319  s1130  op163 assign         i64:L10  i64:L15
      320  s1133  op37  br             i32:K104=321
      321  s1135  op163 assign         i64:L1  i64:L10
      322  s1138  op132 add            i64:L15  i64:L10  i64:K1=1
      323  s1142  op163 assign         i64:L10  i64:L15
      324  s1145  op204 load           i32:L15  i64:L1  i64:K0=0
      325  s1149  op22  br_if          i32:L15  i32:K104=321  i32:K105=201
      326  s1153  op132 add            i64:L15  i64:L0  i64:K3=1200
      327  s1157  op163 assign         i64:L10  i64:L15
      328  s1160  op163 assign         i32:L16  i32:L3
      329  s1163  op132 add            i32:L15  i32:L11  i32:L3
      330  s1167  op132 add            i32:L15  i32:L15  i32:K1=1
      331  s1171  op163 assign         i32:L11  i32:L15
      332  s1174  op158                i32:L15  i32:K100=499  i32*:K41=186  i32*:K106=341
      333  s1179  op132 add            i32:L15  i32:L3  i32:K1=1
      334  s1183  op163 assign         i32:L3  i32:L15
      335  s1186  op204 load           i32:L15  i64:L1  i64:K1=1
      336  s1190  op163 assign         i32:L7  i32:L15
      337  s1193  op132 add            i64:L15  i64:L1  i64:K1=1
      338  s1197  op163 assign         i64:L1  i64:L15
      339  s1200  op163 assign         i32:L15  i32:L7
      340  s1203  op22  br_if          i32:L7  i32:K79=333  i32:K171=326
      341  s1207  op163 assign         i64:L1  i64:L10
      342  s1210  op132 add            i64:L15  i64:L10  i64:K1=1
      343  s1214  op163 assign         i64:L10  i64:L15
      344  s1217  op204 load           i32:L15  i64:L1  i64:K0=0
      345  s1221  op22  br_if          i32:L15  i32:K106=341  i32:K107=346
      346  s1225  op204 load           i32:L16  i64:L6  i64:K0=0
      347  s1229  op163 assign         i32:L3  i32:L16
      348  s1232  op44  store          i32:L16  i64:L1  i64:K0=0
      349  s1236  op132 add            i64:L15  i64:L1  i64:K1=1
      350  s1240  op163 assign         i64:L1  i64:L15
      351  s1243  op132 add            i64:L15  i64:L6  i64:K1=1
      352  s1247  op163 assign         i64:L6  i64:L15
      353  s1250  op163 assign         i32:L15  i32:L16
      354  s1253  op22  br_if          i32:L16  i32:K107=346  i32:K361=355
      355  s1257  op132 add            i64:L15  i64:L0  i64:K3=1200
      356  s1261  op163 assign         i64:L10  i64:L15
      357  s1264  op37  br             i32:K62=358
      358  s1266  op163 assign         i64:L1  i64:L10
      359  s1269  op132 add            i64:L15  i64:L10  i64:K1=1
      360  s1273  op163 assign         i64:L10  i64:L15
      361  s1276  op204 load           i32:L15  i64:L1  i64:K0=0
      362  s1280  op22  br_if          i32:L15  i32:K62=358  i32:K105=201
      363  s1284  op204 load           i32:L15  i64:L1  i64:K0=0
      364  s1288  op55                 i32:L15  i32:K358=117  i32*:K33=190  i32*:K357=365
      365  s1293  op204 load           i32:L15  i64:L10  i64:K2=2
      366  s1297  op55                 i32:L15  i32:K356=115  i32*:K33=190  i32*:K353=367
      367  s1302  op204 load           i32:L15  i64:L10  i64:K11=3
      368  s1306  op55                 i32:L15  i32:K153=114  i32*:K33=190  i32*:K352=369
      369  s1311  op204 load           i32:L15  i64:L10  i64:K5=4
      370  s1315  op55                 i32:L15  i32:K43=47  i32*:K33=190  i32*:K351=371
      371  s1320  op204 load           i32:L15  i64:L10  i64:K17=5
      372  s1324  op55                 i32:L15  i32:K347=108  i32*:K33=190  i32*:K346=373
      373  s1329  op204 load           i32:L15  i64:L10  i64:K13=6
      374  s1333  op55                 i32:L15  i32:K152=105  i32*:K33=190  i32*:K345=375
      375  s1338  op204 load           i32:L15  i64:L10  i64:K10=7
      376  s1342  op55                 i32:L15  i32:K344=98  i32*:K33=190  i32*:K41=186
      377  s1347  op163 assign         i32:L11  i32:K0=0
      378  s1350  op204 load           i32:L15  i64:L0  i64:K3=1200
      379  s1354  op22  br_if          i32:L15  i32:K341=380  i32:K88=172
      380  s1358  op132 add            i64:L15  i64:L0  i64:K3=1200
      381  s1362  op163 assign         i64:L1  i64:L15
      382  s1365  op37  br             i32:K87=383
      383  s1367  op132 add            i32:L15  i32:L11  i32:K1=1
      384  s1371  op163 assign         i32:L11  i32:L15
      385  s1374  op204 load           i32:L15  i64:L1  i64:K1=1
      386  s1378  op163 assign         i32:L3  i32:L15
      387  s1381  op132 add            i64:L15  i64:L1  i64:K1=1
      388  s1385  op163 assign         i64:L1  i64:L15
      389  s1388  op163 assign         i32:L15  i32:L3
      390  s1391  op22  br_if          i32:L3  i32:K87=383  i32:K88=172
      391  s1395  op163 assign         i32:L15  i32:L3
      392  s1398  op55                 i32:L3  i32:K5=4  i32*:K122=493  i32*:K337=495
      393  s1403  op235 global.get     i64:L15  i32:K1=1
      394  s1406  op163 assign         i64:L10  i64:L15
      395  s1409  op163 assign         i32:L3  i32:K0=0
      396  s1412  op4   call           i64:L15  i32:K2=2  i32:K0=0
      397  s1415  op163 assign         i64:L1  i64:L15
      398  s1418  op132 add            i64:L15  i64:L10  i64:K124=216
      399  s1422  op4   call           i64:L16  i32:K63=9  i64:K0=0
      400  s1425  op180                i64:L16  i64:L15  i64:K0=0
      401  s1429  op132 add            i64:L15  i64:L0  i64:K14=2224
      402  s1433  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      403  s1436  op132 add            i64:L15  i64:L0  i64:K12=912
      404  s1440  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      405  s1443  op142                i32:L15  i64:L1  i64:K16=16
      406  s1447  op163 assign         i32:L11  i32:L15
      407  s1450  op22  br_if          i32:L15  i32:K321=425  i32:K84=408
      408  s1454  op163 assign         i32:L3  i32:K0=0
      409  s1457  op132 add            i64:L15  i64:L0  i64:K3=1200
      410  s1461  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K26=512
      411  s1464  op132 add            i64:L15  i64:L0  i64:K16=16
      412  s1468  op132 add            i64:L16  i64:L0  i64:K12=912
      413  s1472  op180                i64:L16  i64:L15  i64:K0=0
      414  s1476  op98                 i32:L11  i64:L0  i64:K0=0
      415  s1480  op235 global.get     i64:L15  i32:K1=1
      416  s1483  op163 assign         i64:L1  i64:L15
      417  s1486  op132 add            i64:L16  i64:L0  i64:K14=2224
      418  s1490  op180                i64:L16  i64:L0  i64:K9=8
      419  s1494  op132 add            i64:L15  i64:L0  i64:K3=1200
      420  s1498  op132 add            i64:L16  i64:L1  i64:K83=37
      421  s1502  op163 assign         i64:L17  i64:L0
      422  s1505  op4   call           i32:L15  i32:K6=15  i64:L15  i64:K26=512  i64:L16  i64:L0
      423  s1508  op204 load           i32:L15  i64:L0  i64:K3=1200
      424  s1512  op22  br_if          i32:L15  i32:K318=482  i32:K130=474
      425  s1516  op132 add            i64:L15  i64:L1  i64:K18=32
      426  s1520  op163 assign         i64:L4  i64:L15
      427  s1523  op163 assign         i32:L2  i32:K0=0
      428  s1526  op37  br             i32:K131=429
      429  s1528  op142                i32:L15  i64:L4  i64:K0=0
      430  s1532  op163 assign         i32:L7  i32:L15
      431  s1535  op152                i32:L15  i32:K29=12  i32*:K132=439  i32*:K317=448
      432  s1540  op142                i64:L16  i64:L4  i64:K5=4
      433  s1544  op132 add            i64:L15  i64:L4  i64:L16
      434  s1548  op163 assign         i64:L4  i64:L15
      435  s1551  op132 add            i32:L15  i32:L2  i32:K1=1
      436  s1555  op163 assign         i32:L2  i32:L15
      437  s1558  op163 assign         i32:L16  i32:L11
      438  s1561  op55                 i32:L15  i32:L11  i32*:K131=429  i32*:K84=408
      439  s1566  op132 add            i32:L15  i32:L3  i32:K1=1
      440  s1570  op163 assign         i32:L7  i32:L15
      441  s1573  op142                i64:L16  i64:L4  i64:K9=8
      442  s1577  op132 add            i64:L15  i64:L4  i64:L16
      443  s1581  op163 assign         i64:L1  i64:L15
      444  s1584  op132 add            i64:L15  i64:L0  i64:K12=912
      445  s1588  op163 assign         i64:L10  i64:L15
      446  s1591  op163 assign         i32:L15  i32:L3
      447  s1594  op22  br_if          i32:L3  i32:K134=465  i32:K314=453
      448  s1598  op163 assign         i32:L15  i32:L7
      449  s1601  op55                 i32:L7  i32:K312=2147483672  i32*:K137=432  i32*:K132=439
      450  s1606  op163 assign         i32:L15  i32:L7
      451  s1609  op163 assign         i32:L3  i32:L7
      452  s1612  op37  br             i32:K137=432
      453  s1614  op132 add            i64:L15  i64:L0  i64:K14=2224
      454  s1618  op163 assign         i64:L10  i64:L15
      455  s1621  op37  br             i32:K138=456
      456  s1623  op204 load           i32:L16  i64:L1  i64:K0=0
      457  s1627  op163 assign         i32:L3  i32:L16
      458  s1630  op44  store          i32:L16  i64:L10  i64:K0=0
      459  s1634  op132 add            i64:L15  i64:L10  i64:K1=1
      460  s1638  op163 assign         i64:L10  i64:L15
      461  s1641  op132 add            i64:L15  i64:L1  i64:K1=1
      462  s1645  op163 assign         i64:L1  i64:L15
      463  s1648  op163 assign         i32:L15  i32:L16
      464  s1651  op22  br_if          i32:L16  i32:K138=456  i32:K139=450
      465  s1655  op204 load           i32:L16  i64:L1  i64:K0=0
      466  s1659  op163 assign         i32:L3  i32:L16
      467  s1662  op44  store          i32:L16  i64:L10  i64:K0=0
      468  s1666  op132 add            i64:L15  i64:L10  i64:K1=1
      469  s1670  op163 assign         i64:L10  i64:L15
      470  s1673  op132 add            i64:L15  i64:L1  i64:K1=1
      471  s1677  op163 assign         i64:L1  i64:L15
      472  s1680  op163 assign         i32:L15  i32:L16
      473  s1683  op22  br_if          i32:L16  i32:K134=465  i32:K139=450
      474  s1687  op132 add            i64:L15  i64:L0  i64:K3=1200
      475  s1691  op163 assign         i32:L16  i32:L3
      476  s1694  op4   call           void:-  i32:K1=1  i32:K309=2003  i32:K303=2501020  i64:L15  i32:L3
      477  s1697  op235 global.get     i64:L15  i32:K1=1
      478  s1700  op132 add            i64:L15  i64:L15  i64:K46=208
      479  s1704  op142                i32:L15  i64:L15  i64:K0=0
      480  s1708  op163 assign         i32:L3  i32:L15
      481  s1711  op37  br             i32:K209=391
      482  s1713  op132 add            i64:L15  i64:L0  i64:K3=1200
      483  s1717  op163 assign         i64:L1  i64:L15
      484  s1720  op37  br             i32:K142=485
      485  s1722  op132 add            i32:L15  i32:L3  i32:K1=1
      486  s1726  op163 assign         i32:L3  i32:L15
      487  s1729  op204 load           i32:L15  i64:L1  i64:K1=1
      488  s1733  op163 assign         i32:L2  i32:L15
      489  s1736  op132 add            i64:L15  i64:L1  i64:K1=1
      490  s1740  op163 assign         i64:L1  i64:L15
      491  s1743  op163 assign         i32:L15  i32:L2
      492  s1746  op22  br_if          i32:L2  i32:K142=485  i32:K130=474
      493  s1750  op163 assign         i32:L15  i32:L3
      494  s1753  op55                 i32:L3  i32:K17=5  i32*:K143=1018  i32*:K302=1021
      495  s1758  op132 add            i64:L15  i64:L0  i64:K3=1200
      496  s1762  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      497  s1765  op132 add            i64:L15  i64:L0  i64:K3=1200
      498  s1769  op4   call           i32:L15  i32:K17=5  i64:L15  i32:K36=200
      499  s1772  op132 add            i64:L15  i64:L0  i64:K14=2224
      500  s1776  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      501  s1779  op132 add            i64:L15  i64:L0  i64:K3=1200
      502  s1783  op163 assign         i64:L1  i64:L15
      503  s1786  op132 add            i64:L15  i64:L0  i64:K14=2224
      504  s1790  op163 assign         i64:L4  i64:L15
      505  s1793  op163 assign         i64:L10  i64:L15
      506  s1796  op37  br             i32:K145=507
      507  s1798  op204 load           i32:L16  i64:L1  i64:K0=0
      508  s1802  op163 assign         i32:L3  i32:L16
      509  s1805  op44  store          i32:L16  i64:L10  i64:K0=0
      510  s1809  op132 add            i64:L15  i64:L10  i64:K1=1
      511  s1813  op163 assign         i64:L10  i64:L15
      512  s1816  op132 add            i64:L15  i64:L1  i64:K1=1
      513  s1820  op163 assign         i64:L1  i64:L15
      514  s1823  op163 assign         i32:L15  i32:L16
      515  s1826  op22  br_if          i32:L16  i32:K145=507  i32:K146=516
      516  s1830  op163 assign         i64:L1  i64:L4
      517  s1833  op132 add            i64:L15  i64:L4  i64:K1=1
      518  s1837  op163 assign         i64:L4  i64:L15
      519  s1840  op204 load           i32:L15  i64:L1  i64:K0=0
      520  s1844  op22  br_if          i32:L15  i32:K146=516  i32:K371=521
      521  s1848  op235 global.get     i64:L16  i32:K1=1
      522  s1851  op132 add            i64:L16  i64:L16  i64:K4=28
      523  s1855  op163 assign         i64:L10  i64:L16
      524  s1858  op150                i64:L16  i64:L16  i64:K0=0
      525  s1862  op180                i64:L16  i64:L1  i64:K0=0
      526  s1866  op132 add            i64:L15  i64:L1  i64:K9=8
      527  s1870  op132 add            i64:L16  i64:L10  i64:K9=8
      528  s1874  op204 load           i32:L16  i64:L16  i64:K0=0
      529  s1878  op44  store          i32:L16  i64:L15  i64:K0=0
      530  s1882  op132 add            i64:L15  i64:L0  i64:K12=912
      531  s1886  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      532  s1889  op132 add            i64:L15  i64:L0  i64:K3=1200
      533  s1893  op163 assign         i64:L1  i64:L15
      534  s1896  op132 add            i64:L15  i64:L0  i64:K12=912
      535  s1900  op163 assign         i64:L4  i64:L15
      536  s1903  op163 assign         i64:L10  i64:L15
      537  s1906  op37  br             i32:K149=538
      538  s1908  op204 load           i32:L16  i64:L1  i64:K0=0
      539  s1912  op163 assign         i32:L3  i32:L16
      540  s1915  op44  store          i32:L16  i64:L10  i64:K0=0
      541  s1919  op132 add            i64:L15  i64:L10  i64:K1=1
      542  s1923  op163 assign         i64:L10  i64:L15
      543  s1926  op132 add            i64:L15  i64:L1  i64:K1=1
      544  s1930  op163 assign         i64:L1  i64:L15
      545  s1933  op163 assign         i32:L15  i32:L16
      546  s1936  op22  br_if          i32:L16  i32:K149=538  i32:K150=547
      547  s1940  op163 assign         i64:L1  i64:L4
      548  s1943  op132 add            i64:L15  i64:L4  i64:K1=1
      549  s1947  op163 assign         i64:L4  i64:L15
      550  s1950  op204 load           i32:L15  i64:L1  i64:K0=0
      551  s1954  op22  br_if          i32:L15  i32:K150=547  i32:K294=552
      552  s1958  op235 global.get     i64:L16  i32:K1=1
      553  s1961  op163 assign         i64:L4  i64:L16
      554  s1964  op132 add            i64:L16  i64:L16  i64:K59=52
      555  s1968  op163 assign         i64:L10  i64:L16
      556  s1971  op150                i64:L16  i64:L16  i64:K0=0
      557  s1975  op180                i64:L16  i64:L1  i64:K0=0
      558  s1979  op132 add            i64:L15  i64:L1  i64:K20=48
      559  s1983  op132 add            i64:L16  i64:L10  i64:K20=48
      560  s1987  op142                i32:L16  i64:L16  i64:K0=0
      561  s1991  op98                 i32:L16  i64:L15  i64:K0=0
      562  s1995  op132 add            i64:L15  i64:L1  i64:K38=40
      563  s1999  op132 add            i64:L16  i64:L10  i64:K38=40
      564  s2003  op150                i64:L16  i64:L16  i64:K0=0
      565  s2007  op180                i64:L16  i64:L15  i64:K0=0
      566  s2011  op132 add            i64:L15  i64:L1  i64:K18=32
      567  s2015  op132 add            i64:L16  i64:L10  i64:K18=32
      568  s2019  op150                i64:L16  i64:L16  i64:K0=0
      569  s2023  op180                i64:L16  i64:L15  i64:K0=0
      570  s2027  op132 add            i64:L15  i64:L1  i64:K27=24
      571  s2031  op132 add            i64:L16  i64:L10  i64:K27=24
      572  s2035  op150                i64:L16  i64:L16  i64:K0=0
      573  s2039  op180                i64:L16  i64:L15  i64:K0=0
      574  s2043  op132 add            i64:L15  i64:L1  i64:K16=16
      575  s2047  op132 add            i64:L16  i64:L10  i64:K16=16
      576  s2051  op150                i64:L16  i64:L16  i64:K0=0
      577  s2055  op180                i64:L16  i64:L15  i64:K0=0
      578  s2059  op132 add            i64:L15  i64:L1  i64:K9=8
      579  s2063  op132 add            i64:L16  i64:L10  i64:K9=8
      580  s2067  op150                i64:L16  i64:L16  i64:K0=0
      581  s2071  op180                i64:L16  i64:L15  i64:K0=0
      582  s2075  op132 add            i64:L15  i64:L0  i64:K22=656
      583  s2079  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K55=144
      584  s2082  op132 add            i64:L15  i64:L0  i64:K25=400
      585  s2086  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K55=144
      586  s2089  op132 add            i64:L15  i64:L0  i64:K14=2224
      587  s2093  op132 add            i64:L16  i64:L0  i64:K22=656
      588  s2097  op4   call           i32:L15  i32:K0=0  i32:K155=338  i64:L15  i64:L16  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0
      589  s2100  op132 add            i64:L15  i64:L0  i64:K12=912
      590  s2104  op132 add            i64:L16  i64:L0  i64:K25=400
      591  s2108  op4   call           i32:L15  i32:K0=0  i32:K155=338  i64:L15  i64:L16  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0  i64:K0=0
      592  s2111  op132 add            i64:L15  i64:L4  i64:K53=1024
      593  s2115  op150                i64:L16  i64:L0  i64:K289=752
      594  s2119  op98                 i64:L16  i64:L15  i64:K0=0
      595  s2123  op132 add            i64:L15  i64:L4  i64:K222=1028
      596  s2127  op150                i64:L16  i64:L0  i64:K56=496
      597  s2131  op98                 i64:L16  i64:L15  i64:K0=0
      598  s2135  op132 add            i64:L15  i64:L0  i64:K14=2224
      599  s2139  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      600  s2142  op132 add            i64:L15  i64:L0  i64:K14=2224
      601  s2146  op4   call           void:-  i32:K34=25  i32:K160=33  i64:K0=0  i64:K0=0  i64:L15  i64:K36=200
      602  s2149  op132 add            i64:L15  i64:L0  i64:K12=912
      603  s2153  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      604  s2156  op132 add            i64:L15  i64:L0  i64:K12=912
      605  s2160  op4   call           void:-  i32:K34=25  i32:K11=3  i64:K0=0  i64:K0=0  i64:L15  i64:K36=200
      606  s2163  op132 add            i64:L15  i64:L0  i64:K22=656
      607  s2167  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      608  s2170  op132 add            i64:L15  i64:L0  i64:K22=656
      609  s2174  op4   call           void:-  i32:K34=25  i32:K76=34  i64:K0=0  i64:K0=0  i64:L15  i64:K36=200
      610  s2177  op132 add            i64:L15  i64:L0  i64:K25=400
      611  s2181  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      612  s2184  op132 add            i64:L15  i64:L0  i64:K22=656
      613  s2188  op163 assign         i64:L1  i64:L15
      614  s2191  op132 add            i64:L15  i64:L0  i64:K25=400
      615  s2195  op163 assign         i64:L4  i64:L15
      616  s2198  op163 assign         i64:L10  i64:L15
      617  s2201  op37  br             i32:K162=618
      618  s2203  op204 load           i32:L16  i64:L1  i64:K0=0
      619  s2207  op163 assign         i32:L3  i32:L16
      620  s2210  op44  store          i32:L16  i64:L10  i64:K0=0
      621  s2214  op132 add            i64:L15  i64:L10  i64:K1=1
      622  s2218  op163 assign         i64:L10  i64:L15
      623  s2221  op132 add            i64:L15  i64:L1  i64:K1=1
      624  s2225  op163 assign         i64:L1  i64:L15
      625  s2228  op163 assign         i32:L15  i32:L16
      626  s2231  op22  br_if          i32:L16  i32:K162=618  i32:K163=627
      627  s2235  op163 assign         i64:L1  i64:L4
      628  s2238  op132 add            i64:L15  i64:L4  i64:K1=1
      629  s2242  op163 assign         i64:L4  i64:L15
      630  s2245  op204 load           i32:L15  i64:L1  i64:K0=0
      631  s2249  op22  br_if          i32:L15  i32:K163=627  i32:K281=632
      632  s2253  op235 global.get     i64:L16  i32:K1=1
      633  s2256  op132 add            i64:L16  i64:L16  i64:K4=28
      634  s2260  op163 assign         i64:L10  i64:L16
      635  s2263  op150                i64:L16  i64:L16  i64:K0=0
      636  s2267  op180                i64:L16  i64:L1  i64:K0=0
      637  s2271  op132 add            i64:L15  i64:L1  i64:K9=8
      638  s2275  op132 add            i64:L16  i64:L10  i64:K9=8
      639  s2279  op204 load           i32:L16  i64:L16  i64:K0=0
      640  s2283  op44  store          i32:L16  i64:L15  i64:K0=0
      641  s2287  op132 add            i64:L15  i64:L0  i64:K55=144
      642  s2291  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
      643  s2294  op132 add            i64:L15  i64:L0  i64:K22=656
      644  s2298  op163 assign         i64:L1  i64:L15
      645  s2301  op132 add            i64:L15  i64:L0  i64:K55=144
      646  s2305  op163 assign         i64:L4  i64:L15
      647  s2308  op163 assign         i64:L10  i64:L15
      648  s2311  op37  br             i32:K165=649
      649  s2313  op204 load           i32:L16  i64:L1  i64:K0=0
      650  s2317  op163 assign         i32:L3  i32:L16
      651  s2320  op44  store          i32:L16  i64:L10  i64:K0=0
      652  s2324  op132 add            i64:L15  i64:L10  i64:K1=1
      653  s2328  op163 assign         i64:L10  i64:L15
      654  s2331  op132 add            i64:L15  i64:L1  i64:K1=1
      655  s2335  op163 assign         i64:L1  i64:L15
      656  s2338  op163 assign         i32:L15  i32:L16
      657  s2341  op22  br_if          i32:L16  i32:K165=649  i32:K166=658
      658  s2345  op163 assign         i64:L1  i64:L4
      659  s2348  op132 add            i64:L15  i64:L4  i64:K1=1
      660  s2352  op163 assign         i64:L4  i64:L15
      661  s2355  op204 load           i32:L15  i64:L1  i64:K0=0
      662  s2359  op22  br_if          i32:L15  i32:K166=658  i32:K280=663
      663  s2363  op235 global.get     i64:L16  i32:K1=1
      664  s2366  op132 add            i64:L16  i64:L16  i64:K59=52
      665  s2370  op163 assign         i64:L10  i64:L16
      666  s2373  op150                i64:L16  i64:L16  i64:K0=0
      667  s2377  op180                i64:L16  i64:L1  i64:K0=0
      668  s2381  op132 add            i64:L15  i64:L1  i64:K20=48
      669  s2385  op132 add            i64:L16  i64:L10  i64:K20=48
      670  s2389  op142                i32:L16  i64:L16  i64:K0=0
      671  s2393  op98                 i32:L16  i64:L15  i64:K0=0
      672  s2397  op132 add            i64:L15  i64:L1  i64:K38=40
      673  s2401  op132 add            i64:L16  i64:L10  i64:K38=40
      674  s2405  op150                i64:L16  i64:L16  i64:K0=0
      675  s2409  op180                i64:L16  i64:L15  i64:K0=0
      676  s2413  op132 add            i64:L15  i64:L1  i64:K18=32
      677  s2417  op132 add            i64:L16  i64:L10  i64:K18=32
      678  s2421  op150                i64:L16  i64:L16  i64:K0=0
      679  s2425  op180                i64:L16  i64:L15  i64:K0=0
      680  s2429  op132 add            i64:L15  i64:L1  i64:K27=24
      681  s2433  op132 add            i64:L16  i64:L10  i64:K27=24
      682  s2437  op150                i64:L16  i64:L16  i64:K0=0
      683  s2441  op180                i64:L16  i64:L15  i64:K0=0
      684  s2445  op132 add            i64:L15  i64:L1  i64:K16=16
      685  s2449  op132 add            i64:L16  i64:L10  i64:K16=16
      686  s2453  op150                i64:L16  i64:L16  i64:K0=0
      687  s2457  op180                i64:L16  i64:L15  i64:K0=0
      688  s2461  op132 add            i64:L15  i64:L1  i64:K9=8
      689  s2465  op132 add            i64:L16  i64:L10  i64:K9=8
      690  s2469  op150                i64:L16  i64:L16  i64:K0=0
      691  s2473  op180                i64:L16  i64:L15  i64:K0=0
      692  s2477  op180                i64:K0=0  i64:L0  i64:K74=136
      693  s2481  op180                i64:K0=0  i64:L0  i64:K40=128
      694  s2485  op132 add            i64:L16  i64:L0  i64:K25=400
      695  s2489  op180                i64:L16  i64:L0  i64:K3=1200
      696  s2493  op132 add            i64:L15  i64:L0  i64:K3=1200
      697  s2497  op132 add            i64:L16  i64:L0  i64:K74=136
      698  s2501  op4   call           void:-  i32:K34=25  i32:K28=13  i64:L15  i64:K9=8  i64:L16  i64:K9=8
      699  s2504  op132 add            i64:L16  i64:L0  i64:K55=144
      700  s2508  op180                i64:L16  i64:L0  i64:K3=1200
      701  s2512  op132 add            i64:L15  i64:L0  i64:K3=1200
      702  s2516  op132 add            i64:L16  i64:L0  i64:K40=128
      703  s2520  op4   call           void:-  i32:K34=25  i32:K28=13  i64:L15  i64:K9=8  i64:L16  i64:K9=8
      704  s2523  op163 assign         i32:L2  i32:K0=0
      705  s2526  op132 add            i64:L15  i64:L0  i64:K35=96
      706  s2530  op132 add            i64:L15  i64:L15  i64:K16=16
      707  s2534  op98                 i32:K0=0  i64:L15  i64:K0=0
      708  s2538  op180                i64:K0=0  i64:L0  i64:K21=104
      709  s2542  op180                i64:K0=0  i64:L0  i64:K35=96
      710  s2546  op132 add            i64:L15  i64:L0  i64:K42=64
      711  s2550  op132 add            i64:L15  i64:L15  i64:K16=16
      712  s2554  op98                 i32:K0=0  i64:L15  i64:K0=0
      713  s2558  op180                i64:K0=0  i64:L0  i64:K78=72
      714  s2562  op180                i64:K0=0  i64:L0  i64:K42=64
      715  s2566  op163 assign         i32:L7  i32:K13=6
      716  s2569  op142                i32:L15  i64:L0  i64:K74=136
      717  s2573  op163 assign         i32:L13  i32:L15
      718  s2576  op163 assign         i32:L3  i32:L15
      719  s2579  op37  br             i32:K173=720
      720  s2581  op163 assign         i32:L14  i32:L7
      721  s2584  op132 add            i32:L15  i32:L7  i32:K23=4294967295
      722  s2588  op163 assign         i32:L7  i32:L15
      723  s2591  op163 assign         i32:L12  i32:L2
      724  s2594  op132 add            i32:L15  i32:L2  i32:K1=1
      725  s2598  op163 assign         i32:L2  i32:L15
      726  s2601  op106                i32:L15  i32:L3  i32:K6=15
      727  s2605  op163 assign         i32:L11  i32:L15
      728  s2608  op192                i32:L15  i32:L3  i32:K5=4
      729  s2612  op163 assign         i32:L3  i32:L15
      730  s2615  op163 assign         i32:L15  i32:L11
      731  s2618  op22  br_if          i32:L11  i32:K173=720  i32:K275=732
      732  s2622  op65                 i32:L15  i32:K10=7  i32:L12
      733  s2626  op163 assign         i32:L3  i32:L15
      734  s2629  op16                 i32:L16  i32:L15  i32:K0=0
      735  s2633  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
      736  s2638  op163 assign         i32:L7  i32:L15
      737  s2641  op132 add            i64:L15  i64:L0  i64:K35=96
      738  s2645  op163 assign         i64:L1  i64:L15
      739  s2648  op163 assign         i32:L15  i32:L12
      740  s2651  op110                i32:L12  i32:K13=6  i32*:K176=741  i32*:K272=751
      741  s2656  op132 add            i32:L15  i32:L7  i32:L2
      742  s2660  op163 assign         i32:L2  i32:L15
      743  s2663  op91                 i32:L15  i32:L15  i32:K1=1
      744  s2667  op163 assign         i32:L11  i32:L15
      745  s2670  op132 add            i32:L15  i32:L7  i32:L12
      746  s2674  op202                i32:L15  i32:L15  i32:K2=2
      747  s2678  op163 assign         i32:L3  i32:L15
      748  s2681  op163 assign         i32:L15  i32:L7
      749  s2684  op65                 i32:L16  i32:K0=0  i32:L12
      750  s2688  op152                i32:L7  i32:L16  i32*:K178=760  i32*:K270=762
      751  s2693  op132 add            i64:L15  i64:L0  i64:K35=96
      752  s2697  op10                 i64:L16  i32:L3
      753  s2700  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
      754  s2703  op132 add            i64:L15  i64:L0  i64:K35=96
      755  s2707  op10                 i64:L16  i32:L14
      756  s2710  op132 add            i64:L15  i64:L15  i64:L16
      757  s2714  op132 add            i64:L15  i64:L15  i64:K1=1
      758  s2718  op163 assign         i64:L1  i64:L15
      759  s2721  op37  br             i32:K176=741
      760  s2723  op163 assign         i32:L15  i32:L11
      761  s2726  op22  br_if          i32:L11  i32:K268=797  i32:K181=790
      762  s2730  op91                 i32:L15  i32:L2  i32:K51=2147483646
      763  s2734  op163 assign         i32:L7  i32:L15
      764  s2737  op163 assign         i32:L2  i32:K0=0
      765  s2740  op37  br             i32:K183=766
      766  s2742  op235 global.get     i64:L16  i32:K1=1
      767  s2745  op132 add            i64:L16  i64:L16  i64:K21=104
      768  s2749  op163 assign         i64:L10  i64:L16
      769  s2752  op192                i32:L17  i32:L13  i32:L3
      770  s2756  op10                 i64:L17  i32:L17
      771  s2759  op91                 i64:L17  i64:L17  i64:K6=15
      772  s2763  op132 add            i64:L16  i64:L16  i64:L17
      773  s2767  op204 load           i32:L16  i64:L16  i64:K0=0
      774  s2771  op44  store          i32:L16  i64:L1  i64:K0=0
      775  s2775  op132 add            i32:L18  i32:L3  i32:K52=4294967292
      776  s2779  op192                i32:L17  i32:L13  i32:L18
      777  s2783  op10                 i64:L17  i32:L17
      778  s2786  op91                 i64:L17  i64:L17  i64:K6=15
      779  s2790  op132 add            i64:L16  i64:L10  i64:L17
      780  s2794  op204 load           i32:L16  i64:L16  i64:K0=0
      781  s2798  op44  store          i32:L16  i64:L1  i64:K1=1
      782  s2802  op132 add            i32:L15  i32:L3  i32:K47=4294967288
      783  s2806  op163 assign         i32:L3  i32:L15
      784  s2809  op132 add            i64:L15  i64:L1  i64:K2=2
      785  s2813  op163 assign         i64:L1  i64:L15
      786  s2816  op132 add            i32:L15  i32:L2  i32:K2=2
      787  s2820  op163 assign         i32:L2  i32:L15
      788  s2823  op163 assign         i32:L16  i32:L7
      789  s2826  op55                 i32:L15  i32:L7  i32*:K183=766  i32*:K178=760
      790  s2831  op163 assign         i32:L2  i32:K0=0
      791  s2834  op44  store          i32:K0=0  i64:L1  i64:K0=0
      792  s2838  op163 assign         i32:L7  i32:K13=6
      793  s2841  op142                i32:L15  i64:L0  i64:K40=128
      794  s2845  op163 assign         i32:L13  i32:L15
      795  s2848  op163 assign         i32:L3  i32:L15
      796  s2851  op37  br             i32:K90=809
      797  s2853  op235 global.get     i64:L16  i32:K1=1
      798  s2856  op132 add            i64:L16  i64:L16  i64:K21=104
      799  s2860  op163 assign         i32:L18  i32:L3
      800  s2863  op192                i32:L17  i32:L13  i32:L3
      801  s2867  op10                 i64:L17  i32:L17
      802  s2870  op91                 i64:L17  i64:L17  i64:K6=15
      803  s2874  op132 add            i64:L16  i64:L16  i64:L17
      804  s2878  op204 load           i32:L16  i64:L16  i64:K0=0
      805  s2882  op44  store          i32:L16  i64:L1  i64:K0=0
      806  s2886  op132 add            i64:L15  i64:L1  i64:K1=1
      807  s2890  op163 assign         i64:L1  i64:L15
      808  s2893  op37  br             i32:K181=790
      809  s2895  op163 assign         i32:L14  i32:L7
      810  s2898  op132 add            i32:L15  i32:L7  i32:K23=4294967295
      811  s2902  op163 assign         i32:L7  i32:L15
      812  s2905  op163 assign         i32:L12  i32:L2
      813  s2908  op132 add            i32:L15  i32:L2  i32:K1=1
      814  s2912  op163 assign         i32:L2  i32:L15
      815  s2915  op106                i32:L15  i32:L3  i32:K6=15
      816  s2919  op163 assign         i32:L11  i32:L15
      817  s2922  op192                i32:L15  i32:L3  i32:K5=4
      818  s2926  op163 assign         i32:L3  i32:L15
      819  s2929  op163 assign         i32:L15  i32:L11
      820  s2932  op22  br_if          i32:L11  i32:K90=809  i32:K261=821
      821  s2936  op65                 i32:L15  i32:K10=7  i32:L12
      822  s2940  op163 assign         i32:L3  i32:L15
      823  s2943  op16                 i32:L16  i32:L15  i32:K0=0
      824  s2947  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
      825  s2952  op163 assign         i32:L7  i32:L15
      826  s2955  op132 add            i64:L15  i64:L0  i64:K42=64
      827  s2959  op163 assign         i64:L1  i64:L15
      828  s2962  op163 assign         i32:L15  i32:L12
      829  s2965  op110                i32:L12  i32:K13=6  i32*:K188=830  i32*:K259=840
      830  s2970  op132 add            i32:L15  i32:L7  i32:L2
      831  s2974  op163 assign         i32:L2  i32:L15
      832  s2977  op91                 i32:L15  i32:L15  i32:K1=1
      833  s2981  op163 assign         i32:L11  i32:L15
      834  s2984  op132 add            i32:L15  i32:L7  i32:L12
      835  s2988  op202                i32:L15  i32:L15  i32:K2=2
      836  s2992  op163 assign         i32:L3  i32:L15
      837  s2995  op163 assign         i32:L15  i32:L7
      838  s2998  op65                 i32:L16  i32:K0=0  i32:L12
      839  s3002  op152                i32:L7  i32:L16  i32*:K190=849  i32*:K258=851
      840  s3007  op132 add            i64:L15  i64:L0  i64:K42=64
      841  s3011  op10                 i64:L16  i32:L3
      842  s3014  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
      843  s3017  op132 add            i64:L15  i64:L0  i64:K42=64
      844  s3021  op10                 i64:L16  i32:L14
      845  s3024  op132 add            i64:L15  i64:L15  i64:L16
      846  s3028  op132 add            i64:L15  i64:L15  i64:K1=1
      847  s3032  op163 assign         i64:L1  i64:L15
      848  s3035  op37  br             i32:K188=830
      849  s3037  op163 assign         i32:L15  i32:L11
      850  s3040  op22  br_if          i32:L11  i32:K257=888  i32:K193=879
      851  s3044  op91                 i32:L15  i32:L2  i32:K51=2147483646
      852  s3048  op163 assign         i32:L7  i32:L15
      853  s3051  op163 assign         i32:L2  i32:K0=0
      854  s3054  op37  br             i32:K194=855
      855  s3056  op235 global.get     i64:L16  i32:K1=1
      856  s3059  op132 add            i64:L16  i64:L16  i64:K21=104
      857  s3063  op163 assign         i64:L10  i64:L16
      858  s3066  op192                i32:L17  i32:L13  i32:L3
      859  s3070  op10                 i64:L17  i32:L17
      860  s3073  op91                 i64:L17  i64:L17  i64:K6=15
      861  s3077  op132 add            i64:L16  i64:L16  i64:L17
      862  s3081  op204 load           i32:L16  i64:L16  i64:K0=0
      863  s3085  op44  store          i32:L16  i64:L1  i64:K0=0
      864  s3089  op132 add            i32:L18  i32:L3  i32:K52=4294967292
      865  s3093  op192                i32:L17  i32:L13  i32:L18
      866  s3097  op10                 i64:L17  i32:L17
      867  s3100  op91                 i64:L17  i64:L17  i64:K6=15
      868  s3104  op132 add            i64:L16  i64:L10  i64:L17
      869  s3108  op204 load           i32:L16  i64:L16  i64:K0=0
      870  s3112  op44  store          i32:L16  i64:L1  i64:K1=1
      871  s3116  op132 add            i32:L15  i32:L3  i32:K47=4294967288
      872  s3120  op163 assign         i32:L3  i32:L15
      873  s3123  op132 add            i64:L15  i64:L1  i64:K2=2
      874  s3127  op163 assign         i64:L1  i64:L15
      875  s3130  op132 add            i32:L15  i32:L2  i32:K2=2
      876  s3134  op163 assign         i32:L2  i32:L15
      877  s3137  op163 assign         i32:L16  i32:L7
      878  s3140  op55                 i32:L15  i32:L7  i32*:K194=855  i32*:K190=849
      879  s3145  op44  store          i32:K0=0  i64:L1  i64:K0=0
      880  s3149  op132 add            i64:L15  i64:L0  i64:K3=1200
      881  s3153  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K26=512
      882  s3156  op132 add            i64:L15  i64:L0  i64:K14=2224
      883  s3160  op163 assign         i64:L1  i64:L15
      884  s3163  op132 add            i64:L15  i64:L0  i64:K3=1200
      885  s3167  op163 assign         i64:L4  i64:L15
      886  s3170  op163 assign         i64:L10  i64:L15
      887  s3173  op37  br             i32:K195=900
      888  s3175  op235 global.get     i64:L16  i32:K1=1
      889  s3178  op132 add            i64:L16  i64:L16  i64:K21=104
      890  s3182  op163 assign         i32:L18  i32:L3
      891  s3185  op192                i32:L17  i32:L13  i32:L3
      892  s3189  op10                 i64:L17  i32:L17
      893  s3192  op91                 i64:L17  i64:L17  i64:K6=15
      894  s3196  op132 add            i64:L16  i64:L16  i64:L17
      895  s3200  op204 load           i32:L16  i64:L16  i64:K0=0
      896  s3204  op44  store          i32:L16  i64:L1  i64:K0=0
      897  s3208  op132 add            i64:L15  i64:L1  i64:K1=1
      898  s3212  op163 assign         i64:L1  i64:L15
      899  s3215  op37  br             i32:K193=879
      900  s3217  op204 load           i32:L16  i64:L1  i64:K0=0
      901  s3221  op163 assign         i32:L3  i32:L16
      902  s3224  op44  store          i32:L16  i64:L10  i64:K0=0
      903  s3228  op132 add            i64:L15  i64:L10  i64:K1=1
      904  s3232  op163 assign         i64:L10  i64:L15
      905  s3235  op132 add            i64:L15  i64:L1  i64:K1=1
      906  s3239  op163 assign         i64:L1  i64:L15
      907  s3242  op163 assign         i32:L15  i32:L16
      908  s3245  op22  br_if          i32:L16  i32:K195=900  i32:K196=909
      909  s3249  op163 assign         i64:L1  i64:L4
      910  s3252  op132 add            i64:L15  i64:L4  i64:K1=1
      911  s3256  op163 assign         i64:L4  i64:L15
      912  s3259  op204 load           i32:L15  i64:L1  i64:K0=0
      913  s3263  op22  br_if          i32:L15  i32:K196=909  i32:K254=914
      914  s3267  op195                i32:K44=44  i64:L1  i64:K0=0
      915  s3271  op132 add            i64:L15  i64:L0  i64:K3=1200
      916  s3275  op163 assign         i64:L10  i64:L15
      917  s3278  op37  br             i32:K198=918
      918  s3280  op163 assign         i64:L1  i64:L10
      919  s3283  op132 add            i64:L15  i64:L10  i64:K1=1
      920  s3287  op163 assign         i64:L10  i64:L15
      921  s3290  op204 load           i32:L15  i64:L1  i64:K0=0
      922  s3294  op22  br_if          i32:L15  i32:K198=918  i32:K252=923
      923  s3298  op132 add            i64:L15  i64:L0  i64:K12=912
      924  s3302  op163 assign         i64:L10  i64:L15
      925  s3305  op37  br             i32:K200=926
      926  s3307  op204 load           i32:L16  i64:L10  i64:K0=0
      927  s3311  op163 assign         i32:L3  i32:L16
      928  s3314  op44  store          i32:L16  i64:L1  i64:K0=0
      929  s3318  op132 add            i64:L15  i64:L1  i64:K1=1
      930  s3322  op163 assign         i64:L1  i64:L15
      931  s3325  op132 add            i64:L15  i64:L10  i64:K1=1
      932  s3329  op163 assign         i64:L10  i64:L15
      933  s3332  op163 assign         i32:L15  i32:L16
      934  s3335  op22  br_if          i32:L16  i32:K200=926  i32:K250=935
      935  s3339  op132 add            i64:L15  i64:L0  i64:K3=1200
      936  s3343  op163 assign         i64:L1  i64:L15
      937  s3346  op37  br             i32:K202=938
      938  s3348  op163 assign         i64:L10  i64:L1
      939  s3351  op132 add            i64:L15  i64:L1  i64:K1=1
      940  s3355  op163 assign         i64:L1  i64:L15
      941  s3358  op204 load           i32:L15  i64:L10  i64:K0=0
      942  s3362  op22  br_if          i32:L15  i32:K202=938  i32:K248=943
      943  s3366  op195                i32:K44=44  i64:L10  i64:K0=0
      944  s3370  op132 add            i64:L15  i64:L0  i64:K3=1200
      945  s3374  op163 assign         i64:L10  i64:L15
      946  s3377  op37  br             i32:K204=947
      947  s3379  op163 assign         i64:L1  i64:L10
      948  s3382  op132 add            i64:L15  i64:L10  i64:K1=1
      949  s3386  op163 assign         i64:L10  i64:L15
      950  s3389  op204 load           i32:L15  i64:L1  i64:K0=0
      951  s3393  op22  br_if          i32:L15  i32:K204=947  i32:K246=952
      952  s3397  op132 add            i64:L15  i64:L0  i64:K35=96
      953  s3401  op163 assign         i64:L10  i64:L15
      954  s3404  op37  br             i32:K206=955
      955  s3406  op204 load           i32:L16  i64:L10  i64:K0=0
      956  s3410  op163 assign         i32:L3  i32:L16
      957  s3413  op44  store          i32:L16  i64:L1  i64:K0=0
      958  s3417  op132 add            i64:L15  i64:L1  i64:K1=1
      959  s3421  op163 assign         i64:L1  i64:L15
      960  s3424  op132 add            i64:L15  i64:L10  i64:K1=1
      961  s3428  op163 assign         i64:L10  i64:L15
      962  s3431  op163 assign         i32:L15  i32:L16
      963  s3434  op22  br_if          i32:L16  i32:K206=955  i32:K243=964
      964  s3438  op132 add            i64:L15  i64:L0  i64:K3=1200
      965  s3442  op163 assign         i64:L1  i64:L15
      966  s3445  op37  br             i32:K208=967
      967  s3447  op163 assign         i64:L10  i64:L1
      968  s3450  op132 add            i64:L15  i64:L1  i64:K1=1
      969  s3454  op163 assign         i64:L1  i64:L15
      970  s3457  op204 load           i32:L15  i64:L10  i64:K0=0
      971  s3461  op22  br_if          i32:L15  i32:K208=967  i32:K242=972
      972  s3465  op195                i32:K44=44  i64:L10  i64:K0=0
      973  s3469  op132 add            i64:L15  i64:L0  i64:K3=1200
      974  s3473  op163 assign         i64:L10  i64:L15
      975  s3476  op37  br             i32:K210=976
      976  s3478  op163 assign         i64:L1  i64:L10
      977  s3481  op132 add            i64:L15  i64:L10  i64:K1=1
      978  s3485  op163 assign         i64:L10  i64:L15
      979  s3488  op204 load           i32:L15  i64:L1  i64:K0=0
      980  s3492  op22  br_if          i32:L15  i32:K210=976  i32:K238=981
      981  s3496  op132 add            i64:L15  i64:L0  i64:K42=64
      982  s3500  op163 assign         i64:L10  i64:L15
      983  s3503  op37  br             i32:K212=984
      984  s3505  op204 load           i32:L16  i64:L10  i64:K0=0
      985  s3509  op163 assign         i32:L3  i32:L16
      986  s3512  op44  store          i32:L16  i64:L1  i64:K0=0
      987  s3516  op132 add            i64:L15  i64:L1  i64:K1=1
      988  s3520  op163 assign         i64:L1  i64:L15
      989  s3523  op132 add            i64:L15  i64:L10  i64:K1=1
      990  s3527  op163 assign         i64:L10  i64:L15
      991  s3530  op163 assign         i32:L15  i32:L16
      992  s3533  op22  br_if          i32:L16  i32:K212=984  i32:K236=993
      993  s3537  op163 assign         i32:L3  i32:K0=0
      994  s3540  op204 load           i32:L15  i64:L0  i64:K3=1200
      995  s3544  op22  br_if          i32:L15  i32:K231=1007  i32:K215=996
      996  s3548  op98                 i32:L3  i64:L0  i64:K230=1192
      997  s3552  op180                i64:K227=10741799106643924  i64:L0  i64:K218=1176
      998  s3556  op132 add            i64:L16  i64:L0  i64:K3=1200
      999  s3560  op180                i64:L16  i64:L0  i64:K225=1184
     1000  s3564  op132 add            i64:L15  i64:L0  i64:K218=1176
     1001  s3568  op4   call           void:-  i32:K34=25  i32:K10=7  i64:L15  i64:K27=24  i64:K0=0  i64:K0=0
     1002  s3571  op235 global.get     i64:L15  i32:K1=1
     1003  s3574  op132 add            i64:L15  i64:L15  i64:K46=208
     1004  s3578  op142                i32:L15  i64:L15  i64:K0=0
     1005  s3582  op163 assign         i32:L3  i32:L15
     1006  s3585  op37  br             i32:K122=493
     1007  s3587  op132 add            i64:L15  i64:L0  i64:K3=1200
     1008  s3591  op163 assign         i64:L1  i64:L15
     1009  s3594  op37  br             i32:K220=1010
     1010  s3596  op132 add            i32:L15  i32:L3  i32:K1=1
     1011  s3600  op163 assign         i32:L3  i32:L15
     1012  s3603  op204 load           i32:L15  i64:L1  i64:K1=1
     1013  s3607  op163 assign         i32:L2  i32:L15
     1014  s3610  op132 add            i64:L15  i64:L1  i64:K1=1
     1015  s3614  op163 assign         i64:L1  i64:L15
     1016  s3617  op163 assign         i32:L15  i32:L2
     1017  s3620  op22  br_if          i32:L2  i32:K220=1010  i32:K215=996
     1018  s3624  op132 add            i64:L15  i64:L0  i64:K95=2480
     1019  s3628  op175                i32:K0=0  i64:L15
     1020  s3631  op19  return         void:-
     1021  s3633  op163 assign         i32:L2  i32:K0=0
     1022  s3636  op132 add            i64:L15  i64:L0  i64:K14=2224
     1023  s3640  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
     1024  s3643  op132 add            i64:L15  i64:L0  i64:K14=2224
     1025  s3647  op4   call           i32:L15  i32:K9=8  i64:L15  i32:K36=200
     1026  s3650  op132 add            i64:L15  i64:L0  i64:K298=928
     1027  s3654  op98                 i32:K0=0  i64:L15  i64:K0=0
     1028  s3658  op180                i64:K0=0  i64:L0  i64:K91=920
     1029  s3662  op180                i64:K0=0  i64:L0  i64:K12=912
     1030  s3666  op163 assign         i32:L7  i32:K13=6
     1031  s3669  op4   call           i64:L15  i32:K63=9  i64:K0=0
     1032  s3672  op201                i32:L15  i64:L15
     1033  s3675  op163 assign         i32:L13  i32:L15
     1034  s3678  op163 assign         i32:L3  i32:L15
     1035  s3681  op37  br             i32:K157=1036
     1036  s3683  op163 assign         i32:L14  i32:L7
     1037  s3686  op132 add            i32:L15  i32:L7  i32:K23=4294967295
     1038  s3690  op163 assign         i32:L7  i32:L15
     1039  s3693  op163 assign         i32:L12  i32:L2
     1040  s3696  op132 add            i32:L15  i32:L2  i32:K1=1
     1041  s3700  op163 assign         i32:L2  i32:L15
     1042  s3703  op106                i32:L15  i32:L3  i32:K6=15
     1043  s3707  op163 assign         i32:L11  i32:L15
     1044  s3710  op192                i32:L15  i32:L3  i32:K5=4
     1045  s3714  op163 assign         i32:L3  i32:L15
     1046  s3717  op163 assign         i32:L15  i32:L11
     1047  s3720  op22  br_if          i32:L11  i32:K157=1036  i32:K221=1048
     1048  s3724  op65                 i32:L15  i32:K10=7  i32:L12
     1049  s3728  op163 assign         i32:L3  i32:L15
     1050  s3731  op16                 i32:L16  i32:L15  i32:K0=0
     1051  s3735  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1052  s3740  op163 assign         i32:L7  i32:L15
     1053  s3743  op132 add            i64:L15  i64:L0  i64:K12=912
     1054  s3747  op163 assign         i64:L1  i64:L15
     1055  s3750  op163 assign         i32:L15  i32:L12
     1056  s3753  op110                i32:L12  i32:K13=6  i32*:K219=1057  i32*:K226=1067
     1057  s3758  op132 add            i32:L15  i32:L7  i32:L2
     1058  s3762  op163 assign         i32:L2  i32:L15
     1059  s3765  op91                 i32:L15  i32:L15  i32:K1=1
     1060  s3769  op163 assign         i32:L11  i32:L15
     1061  s3772  op132 add            i32:L15  i32:L7  i32:L12
     1062  s3776  op202                i32:L15  i32:L15  i32:K2=2
     1063  s3780  op163 assign         i32:L3  i32:L15
     1064  s3783  op163 assign         i32:L15  i32:L7
     1065  s3786  op65                 i32:L16  i32:K0=0  i32:L12
     1066  s3790  op152                i32:L7  i32:L16  i32*:K217=1076  i32*:K228=1078
     1067  s3795  op132 add            i64:L15  i64:L0  i64:K12=912
     1068  s3799  op10                 i64:L16  i32:L3
     1069  s3802  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
     1070  s3805  op132 add            i64:L15  i64:L0  i64:K12=912
     1071  s3809  op10                 i64:L16  i32:L14
     1072  s3812  op132 add            i64:L15  i64:L15  i64:L16
     1073  s3816  op132 add            i64:L15  i64:L15  i64:K1=1
     1074  s3820  op163 assign         i64:L1  i64:L15
     1075  s3823  op37  br             i32:K219=1057
     1076  s3825  op163 assign         i32:L15  i32:L11
     1077  s3828  op22  br_if          i32:L11  i32:K229=1111  i32:K92=1106
     1078  s3832  op91                 i32:L15  i32:L2  i32:K51=2147483646
     1079  s3836  op163 assign         i32:L7  i32:L15
     1080  s3839  op163 assign         i32:L2  i32:K0=0
     1081  s3842  op37  br             i32:K214=1082
     1082  s3844  op235 global.get     i64:L16  i32:K1=1
     1083  s3847  op132 add            i64:L16  i64:L16  i64:K21=104
     1084  s3851  op163 assign         i64:L10  i64:L16
     1085  s3854  op192                i32:L17  i32:L13  i32:L3
     1086  s3858  op10                 i64:L17  i32:L17
     1087  s3861  op91                 i64:L17  i64:L17  i64:K6=15
     1088  s3865  op132 add            i64:L16  i64:L16  i64:L17
     1089  s3869  op204 load           i32:L16  i64:L16  i64:K0=0
     1090  s3873  op44  store          i32:L16  i64:L1  i64:K0=0
     1091  s3877  op132 add            i32:L18  i32:L3  i32:K52=4294967292
     1092  s3881  op192                i32:L17  i32:L13  i32:L18
     1093  s3885  op10                 i64:L17  i32:L17
     1094  s3888  op91                 i64:L17  i64:L17  i64:K6=15
     1095  s3892  op132 add            i64:L16  i64:L10  i64:L17
     1096  s3896  op204 load           i32:L16  i64:L16  i64:K0=0
     1097  s3900  op44  store          i32:L16  i64:L1  i64:K1=1
     1098  s3904  op132 add            i32:L15  i32:L3  i32:K47=4294967288
     1099  s3908  op163 assign         i32:L3  i32:L15
     1100  s3911  op132 add            i64:L15  i64:L1  i64:K2=2
     1101  s3915  op163 assign         i64:L1  i64:L15
     1102  s3918  op132 add            i32:L15  i32:L2  i32:K2=2
     1103  s3922  op163 assign         i32:L2  i32:L15
     1104  s3925  op163 assign         i32:L16  i32:L7
     1105  s3928  op55                 i32:L15  i32:L7  i32*:K214=1082  i32*:K217=1076
     1106  s3933  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1107  s3937  op235 global.get     i64:L15  i32:K1=1
     1108  s3940  op132 add            i64:L15  i64:L15  i64:K26=512
     1109  s3944  op163 assign         i64:L10  i64:L15
     1110  s3947  op37  br             i32:K216=1123
     1111  s3949  op235 global.get     i64:L16  i32:K1=1
     1112  s3952  op132 add            i64:L16  i64:L16  i64:K21=104
     1113  s3956  op163 assign         i32:L18  i32:L3
     1114  s3959  op192                i32:L17  i32:L13  i32:L3
     1115  s3963  op10                 i64:L17  i32:L17
     1116  s3966  op91                 i64:L17  i64:L17  i64:K6=15
     1117  s3970  op132 add            i64:L16  i64:L16  i64:L17
     1118  s3974  op204 load           i32:L16  i64:L16  i64:K0=0
     1119  s3978  op44  store          i32:L16  i64:L1  i64:K0=0
     1120  s3982  op132 add            i64:L15  i64:L1  i64:K1=1
     1121  s3986  op163 assign         i64:L1  i64:L15
     1122  s3989  op37  br             i32:K92=1106
     1123  s3991  op163 assign         i64:L1  i64:L10
     1124  s3994  op132 add            i64:L15  i64:L10  i64:K1=1
     1125  s3998  op163 assign         i64:L10  i64:L15
     1126  s4001  op204 load           i32:L15  i64:L1  i64:K0=0
     1127  s4005  op22  br_if          i32:L15  i32:K216=1123  i32:K233=1128
     1128  s4009  op195                i32:K72=111  i64:L1  i64:K5=4
     1129  s4013  op98                 i32:K235=1819043176  i64:L1  i64:K0=0
     1130  s4017  op235 global.get     i64:L15  i32:K1=1
     1131  s4020  op132 add            i64:L15  i64:L15  i64:K26=512
     1132  s4024  op163 assign         i64:L10  i64:L15
     1133  s4027  op37  br             i32:K213=1134
     1134  s4029  op163 assign         i64:L1  i64:L10
     1135  s4032  op132 add            i64:L15  i64:L10  i64:K1=1
     1136  s4036  op163 assign         i64:L10  i64:L15
     1137  s4039  op204 load           i32:L15  i64:L1  i64:K0=0
     1138  s4043  op22  br_if          i32:L15  i32:K213=1134  i32:K237=1139
     1139  s4047  op132 add            i64:L15  i64:L0  i64:K12=912
     1140  s4051  op163 assign         i64:L10  i64:L15
     1141  s4054  op37  br             i32:K211=1142
     1142  s4056  op204 load           i32:L16  i64:L10  i64:K0=0
     1143  s4060  op163 assign         i32:L3  i32:L16
     1144  s4063  op44  store          i32:L16  i64:L1  i64:K0=0
     1145  s4067  op132 add            i64:L15  i64:L1  i64:K1=1
     1146  s4071  op163 assign         i64:L1  i64:L15
     1147  s4074  op132 add            i64:L15  i64:L10  i64:K1=1
     1148  s4078  op163 assign         i64:L10  i64:L15
     1149  s4081  op163 assign         i32:L15  i32:L16
     1150  s4084  op22  br_if          i32:L16  i32:K211=1142  i32:K239=1151
     1151  s4088  op235 global.get     i64:L15  i32:K1=1
     1152  s4091  op132 add            i64:L15  i64:L15  i64:K26=512
     1153  s4095  op163 assign         i64:L1  i64:L15
     1154  s4098  op4   call           i64:L16  i32:K54=10  i64:L15
     1155  s4101  op201                i32:L16  i64:L16
     1156  s4104  op163 assign         i32:L11  i32:L16
     1157  s4107  op132 add            i32:L16  i32:L16  i32:K16=16
     1158  s4111  op163 assign         i32:L3  i32:L16
     1159  s4114  op83                 i64:L16  i32:L16
     1160  s4117  op4   call           i64:L16  i32:K29=12  i64:L16
     1161  s4120  op163 assign         i64:L10  i64:L16
     1162  s4123  op132 add            i64:L17  i64:L0  i64:K14=2224
     1163  s4127  op163 assign         i32:L18  i32:L11
     1164  s4130  op4   call           void:-  i32:K85=26  i64:L15  i64:L16  i64:L17  i32:L11
     1165  s4133  op163 assign         i32:L2  i32:K0=0
     1166  s4136  op132 add            i64:L15  i64:L0  i64:K3=1200
     1167  s4140  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K53=1024
     1168  s4143  op163 assign         i32:L16  i32:L3
     1169  s4146  op132 add            i64:L17  i64:L0  i64:K3=1200
     1170  s4150  op4   call           i32:L15  i32:K65=27  i64:L10  i32:L3  i64:L17  i32:K53=1024
     1171  s4153  op78                 i32:L15  i32:K1=1  i32*:K207=1172  i32*:K244=1195
     1172  s4158  op4   call           void:-  i32:K28=13  i64:L10
     1173  s4161  op132 add            i64:L15  i64:L0  i64:K12=912
     1174  s4165  op132 add            i64:L15  i64:L15  i64:K16=16
     1175  s4169  op98                 i32:K0=0  i64:L15  i64:K0=0
     1176  s4173  op180                i64:K0=0  i64:L0  i64:K91=920
     1177  s4177  op180                i64:K0=0  i64:L0  i64:K12=912
     1178  s4181  op132 add            i64:L15  i64:L0  i64:K22=656
     1179  s4185  op132 add            i64:L15  i64:L15  i64:K16=16
     1180  s4189  op98                 i32:K0=0  i64:L15  i64:K0=0
     1181  s4193  op180                i64:K0=0  i64:L0  i64:K245=664
     1182  s4197  op180                i64:K0=0  i64:L0  i64:K22=656
     1183  s4201  op132 add            i64:L15  i64:L0  i64:K25=400
     1184  s4205  op132 add            i64:L15  i64:L15  i64:K16=16
     1185  s4209  op98                 i32:K0=0  i64:L15  i64:K0=0
     1186  s4213  op180                i64:K0=0  i64:L0  i64:K84=408
     1187  s4217  op180                i64:K0=0  i64:L0  i64:K25=400
     1188  s4221  op163 assign         i32:L7  i32:K13=6
     1189  s4224  op235 global.get     i64:L15  i32:K1=1
     1190  s4227  op132 add            i64:L15  i64:L15  i64:K53=1024
     1191  s4231  op142                i32:L15  i64:L15  i64:K0=0
     1192  s4235  op163 assign         i32:L13  i32:L15
     1193  s4238  op163 assign         i32:L3  i32:L15
     1194  s4241  op37  br             i32:K205=1214
     1195  s4243  op163 assign         i32:L3  i32:K0=0
     1196  s4246  op204 load           i32:L15  i64:L0  i64:K3=1200
     1197  s4250  op22  br_if          i32:L15  i32:K247=1203  i32:K203=1198
     1198  s4254  op163 assign         i32:L15  i32:L11
     1199  s4257  op132 add            i64:L16  i64:L0  i64:K3=1200
     1200  s4261  op163 assign         i32:L17  i32:L3
     1201  s4264  op4   call           void:-  i32:K1=1  i32:K249=2998  i32:L11  i64:L16  i32:L3
     1202  s4267  op37  br             i32:K207=1172
     1203  s4269  op132 add            i64:L15  i64:L0  i64:K3=1200
     1204  s4273  op163 assign         i64:L1  i64:L15
     1205  s4276  op37  br             i32:K201=1206
     1206  s4278  op132 add            i32:L15  i32:L3  i32:K1=1
     1207  s4282  op163 assign         i32:L3  i32:L15
     1208  s4285  op204 load           i32:L15  i64:L1  i64:K1=1
     1209  s4289  op163 assign         i32:L7  i32:L15
     1210  s4292  op132 add            i64:L15  i64:L1  i64:K1=1
     1211  s4296  op163 assign         i64:L1  i64:L15
     1212  s4299  op163 assign         i32:L15  i32:L7
     1213  s4302  op22  br_if          i32:L7  i32:K201=1206  i32:K203=1198
     1214  s4306  op163 assign         i32:L14  i32:L7
     1215  s4309  op132 add            i32:L15  i32:L7  i32:K23=4294967295
     1216  s4313  op163 assign         i32:L7  i32:L15
     1217  s4316  op163 assign         i32:L12  i32:L2
     1218  s4319  op132 add            i32:L15  i32:L2  i32:K1=1
     1219  s4323  op163 assign         i32:L2  i32:L15
     1220  s4326  op106                i32:L15  i32:L3  i32:K6=15
     1221  s4330  op163 assign         i32:L11  i32:L15
     1222  s4333  op192                i32:L15  i32:L3  i32:K5=4
     1223  s4337  op163 assign         i32:L3  i32:L15
     1224  s4340  op163 assign         i32:L15  i32:L11
     1225  s4343  op22  br_if          i32:L11  i32:K205=1214  i32:K251=1226
     1226  s4347  op65                 i32:L15  i32:K10=7  i32:L12
     1227  s4351  op163 assign         i32:L3  i32:L15
     1228  s4354  op16                 i32:L16  i32:L15  i32:K0=0
     1229  s4358  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1230  s4363  op163 assign         i32:L7  i32:L15
     1231  s4366  op132 add            i64:L15  i64:L0  i64:K12=912
     1232  s4370  op163 assign         i64:L1  i64:L15
     1233  s4373  op163 assign         i32:L15  i32:L12
     1234  s4376  op110                i32:L12  i32:K13=6  i32*:K199=1235  i32*:K253=1245
     1235  s4381  op132 add            i32:L15  i32:L7  i32:L2
     1236  s4385  op163 assign         i32:L2  i32:L15
     1237  s4388  op91                 i32:L15  i32:L15  i32:K1=1
     1238  s4392  op163 assign         i32:L11  i32:L15
     1239  s4395  op132 add            i32:L15  i32:L7  i32:L12
     1240  s4399  op202                i32:L15  i32:L15  i32:K2=2
     1241  s4403  op163 assign         i32:L3  i32:L15
     1242  s4406  op163 assign         i32:L15  i32:L7
     1243  s4409  op65                 i32:L16  i32:K0=0  i32:L12
     1244  s4413  op152                i32:L7  i32:L16  i32*:K197=1254  i32*:K255=1256
     1245  s4418  op132 add            i64:L15  i64:L0  i64:K12=912
     1246  s4422  op10                 i64:L16  i32:L3
     1247  s4425  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
     1248  s4428  op132 add            i64:L15  i64:L0  i64:K12=912
     1249  s4432  op10                 i64:L16  i32:L14
     1250  s4435  op132 add            i64:L15  i64:L15  i64:L16
     1251  s4439  op132 add            i64:L15  i64:L15  i64:K1=1
     1252  s4443  op163 assign         i64:L1  i64:L15
     1253  s4446  op37  br             i32:K199=1235
     1254  s4448  op163 assign         i32:L15  i32:L11
     1255  s4451  op22  br_if          i32:L11  i32:K256=1293  i32:K192=1284
     1256  s4455  op91                 i32:L15  i32:L2  i32:K51=2147483646
     1257  s4459  op163 assign         i32:L7  i32:L15
     1258  s4462  op163 assign         i32:L2  i32:K0=0
     1259  s4465  op37  br             i32:K191=1260
     1260  s4467  op235 global.get     i64:L16  i32:K1=1
     1261  s4470  op132 add            i64:L16  i64:L16  i64:K21=104
     1262  s4474  op163 assign         i64:L10  i64:L16
     1263  s4477  op192                i32:L17  i32:L13  i32:L3
     1264  s4481  op10                 i64:L17  i32:L17
     1265  s4484  op91                 i64:L17  i64:L17  i64:K6=15
     1266  s4488  op132 add            i64:L16  i64:L16  i64:L17
     1267  s4492  op204 load           i32:L16  i64:L16  i64:K0=0
     1268  s4496  op44  store          i32:L16  i64:L1  i64:K0=0
     1269  s4500  op132 add            i32:L18  i32:L3  i32:K52=4294967292
     1270  s4504  op192                i32:L17  i32:L13  i32:L18
     1271  s4508  op10                 i64:L17  i32:L17
     1272  s4511  op91                 i64:L17  i64:L17  i64:K6=15
     1273  s4515  op132 add            i64:L16  i64:L10  i64:L17
     1274  s4519  op204 load           i32:L16  i64:L16  i64:K0=0
     1275  s4523  op44  store          i32:L16  i64:L1  i64:K1=1
     1276  s4527  op132 add            i32:L15  i32:L3  i32:K47=4294967288
     1277  s4531  op163 assign         i32:L3  i32:L15
     1278  s4534  op132 add            i64:L15  i64:L1  i64:K2=2
     1279  s4538  op163 assign         i64:L1  i64:L15
     1280  s4541  op132 add            i32:L15  i32:L2  i32:K2=2
     1281  s4545  op163 assign         i32:L2  i32:L15
     1282  s4548  op163 assign         i32:L16  i32:L7
     1283  s4551  op55                 i32:L15  i32:L7  i32*:K191=1260  i32*:K197=1254
     1284  s4556  op163 assign         i32:L2  i32:K0=0
     1285  s4559  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1286  s4563  op163 assign         i32:L7  i32:K13=6
     1287  s4566  op235 global.get     i64:L15  i32:K1=1
     1288  s4569  op132 add            i64:L15  i64:L15  i64:K222=1028
     1289  s4573  op142                i32:L15  i64:L15  i64:K0=0
     1290  s4577  op163 assign         i32:L13  i32:L15
     1291  s4580  op163 assign         i32:L3  i32:L15
     1292  s4583  op37  br             i32:K189=1305
     1293  s4585  op235 global.get     i64:L16  i32:K1=1
     1294  s4588  op132 add            i64:L16  i64:L16  i64:K21=104
     1295  s4592  op163 assign         i32:L18  i32:L3
     1296  s4595  op192                i32:L17  i32:L13  i32:L3
     1297  s4599  op10                 i64:L17  i32:L17
     1298  s4602  op91                 i64:L17  i64:L17  i64:K6=15
     1299  s4606  op132 add            i64:L16  i64:L16  i64:L17
     1300  s4610  op204 load           i32:L16  i64:L16  i64:K0=0
     1301  s4614  op44  store          i32:L16  i64:L1  i64:K0=0
     1302  s4618  op132 add            i64:L15  i64:L1  i64:K1=1
     1303  s4622  op163 assign         i64:L1  i64:L15
     1304  s4625  op37  br             i32:K192=1284
     1305  s4627  op163 assign         i32:L14  i32:L7
     1306  s4630  op132 add            i32:L15  i32:L7  i32:K23=4294967295
     1307  s4634  op163 assign         i32:L7  i32:L15
     1308  s4637  op163 assign         i32:L12  i32:L2
     1309  s4640  op132 add            i32:L15  i32:L2  i32:K1=1
     1310  s4644  op163 assign         i32:L2  i32:L15
     1311  s4647  op106                i32:L15  i32:L3  i32:K6=15
     1312  s4651  op163 assign         i32:L11  i32:L15
     1313  s4654  op192                i32:L15  i32:L3  i32:K5=4
     1314  s4658  op163 assign         i32:L3  i32:L15
     1315  s4661  op163 assign         i32:L15  i32:L11
     1316  s4664  op22  br_if          i32:L11  i32:K189=1305  i32:K260=1317
     1317  s4668  op65                 i32:L15  i32:K10=7  i32:L12
     1318  s4672  op163 assign         i32:L3  i32:L15
     1319  s4675  op16                 i32:L16  i32:L15  i32:K0=0
     1320  s4679  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1321  s4684  op163 assign         i32:L7  i32:L15
     1322  s4687  op132 add            i64:L15  i64:L0  i64:K22=656
     1323  s4691  op163 assign         i64:L1  i64:L15
     1324  s4694  op163 assign         i32:L15  i32:L12
     1325  s4697  op110                i32:L12  i32:K13=6  i32*:K187=1326  i32*:K262=1336
     1326  s4702  op132 add            i32:L15  i32:L7  i32:L2
     1327  s4706  op163 assign         i32:L2  i32:L15
     1328  s4709  op91                 i32:L15  i32:L15  i32:K1=1
     1329  s4713  op163 assign         i32:L11  i32:L15
     1330  s4716  op132 add            i32:L15  i32:L7  i32:L12
     1331  s4720  op202                i32:L15  i32:L15  i32:K2=2
     1332  s4724  op163 assign         i32:L3  i32:L15
     1333  s4727  op163 assign         i32:L15  i32:L7
     1334  s4730  op65                 i32:L16  i32:K0=0  i32:L12
     1335  s4734  op152                i32:L7  i32:L16  i32*:K186=1345  i32*:K264=1347
     1336  s4739  op132 add            i64:L15  i64:L0  i64:K22=656
     1337  s4743  op10                 i64:L16  i32:L3
     1338  s4746  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
     1339  s4749  op132 add            i64:L15  i64:L0  i64:K22=656
     1340  s4753  op10                 i64:L16  i32:L14
     1341  s4756  op132 add            i64:L15  i64:L15  i64:L16
     1342  s4760  op132 add            i64:L15  i64:L15  i64:K1=1
     1343  s4764  op163 assign         i64:L1  i64:L15
     1344  s4767  op37  br             i32:K187=1326
     1345  s4769  op163 assign         i32:L15  i32:L11
     1346  s4772  op22  br_if          i32:L11  i32:K265=1384  i32:K184=1375
     1347  s4776  op91                 i32:L15  i32:L2  i32:K51=2147483646
     1348  s4780  op163 assign         i32:L7  i32:L15
     1349  s4783  op163 assign         i32:L2  i32:K0=0
     1350  s4786  op37  br             i32:K182=1351
     1351  s4788  op235 global.get     i64:L16  i32:K1=1
     1352  s4791  op132 add            i64:L16  i64:L16  i64:K21=104
     1353  s4795  op163 assign         i64:L10  i64:L16
     1354  s4798  op192                i32:L17  i32:L13  i32:L3
     1355  s4802  op10                 i64:L17  i32:L17
     1356  s4805  op91                 i64:L17  i64:L17  i64:K6=15
     1357  s4809  op132 add            i64:L16  i64:L16  i64:L17
     1358  s4813  op204 load           i32:L16  i64:L16  i64:K0=0
     1359  s4817  op44  store          i32:L16  i64:L1  i64:K0=0
     1360  s4821  op132 add            i32:L18  i32:L3  i32:K52=4294967292
     1361  s4825  op192                i32:L17  i32:L13  i32:L18
     1362  s4829  op10                 i64:L17  i32:L17
     1363  s4832  op91                 i64:L17  i64:L17  i64:K6=15
     1364  s4836  op132 add            i64:L16  i64:L10  i64:L17
     1365  s4840  op204 load           i32:L16  i64:L16  i64:K0=0
     1366  s4844  op44  store          i32:L16  i64:L1  i64:K1=1
     1367  s4848  op132 add            i32:L15  i32:L3  i32:K47=4294967288
     1368  s4852  op163 assign         i32:L3  i32:L15
     1369  s4855  op132 add            i64:L15  i64:L1  i64:K2=2
     1370  s4859  op163 assign         i64:L1  i64:L15
     1371  s4862  op132 add            i32:L15  i32:L2  i32:K2=2
     1372  s4866  op163 assign         i32:L2  i32:L15
     1373  s4869  op163 assign         i32:L16  i32:L7
     1374  s4872  op55                 i32:L15  i32:L7  i32*:K182=1351  i32*:K186=1345
     1375  s4877  op163 assign         i32:L2  i32:K0=0
     1376  s4880  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1377  s4884  op163 assign         i32:L7  i32:K13=6
     1378  s4887  op235 global.get     i64:L15  i32:K1=1
     1379  s4890  op132 add            i64:L15  i64:L15  i64:K124=216
     1380  s4894  op142                i32:L15  i64:L15  i64:K0=0
     1381  s4898  op163 assign         i32:L13  i32:L15
     1382  s4901  op163 assign         i32:L3  i32:L15
     1383  s4904  op37  br             i32:K180=1396
     1384  s4906  op235 global.get     i64:L16  i32:K1=1
     1385  s4909  op132 add            i64:L16  i64:L16  i64:K21=104
     1386  s4913  op163 assign         i32:L18  i32:L3
     1387  s4916  op192                i32:L17  i32:L13  i32:L3
     1388  s4920  op10                 i64:L17  i32:L17
     1389  s4923  op91                 i64:L17  i64:L17  i64:K6=15
     1390  s4927  op132 add            i64:L16  i64:L16  i64:L17
     1391  s4931  op204 load           i32:L16  i64:L16  i64:K0=0
     1392  s4935  op44  store          i32:L16  i64:L1  i64:K0=0
     1393  s4939  op132 add            i64:L15  i64:L1  i64:K1=1
     1394  s4943  op163 assign         i64:L1  i64:L15
     1395  s4946  op37  br             i32:K184=1375
     1396  s4948  op163 assign         i32:L14  i32:L7
     1397  s4951  op132 add            i32:L15  i32:L7  i32:K23=4294967295
     1398  s4955  op163 assign         i32:L7  i32:L15
     1399  s4958  op163 assign         i32:L12  i32:L2
     1400  s4961  op132 add            i32:L15  i32:L2  i32:K1=1
     1401  s4965  op163 assign         i32:L2  i32:L15
     1402  s4968  op106                i32:L15  i32:L3  i32:K6=15
     1403  s4972  op163 assign         i32:L11  i32:L15
     1404  s4975  op192                i32:L15  i32:L3  i32:K5=4
     1405  s4979  op163 assign         i32:L3  i32:L15
     1406  s4982  op163 assign         i32:L15  i32:L11
     1407  s4985  op22  br_if          i32:L11  i32:K180=1396  i32:K269=1408
     1408  s4989  op65                 i32:L15  i32:K10=7  i32:L12
     1409  s4993  op163 assign         i32:L3  i32:L15
     1410  s4996  op16                 i32:L16  i32:L15  i32:K0=0
     1411  s5000  op70                 i32:L15  i32:L16  i32:L15  i32:K0=0
     1412  s5005  op163 assign         i32:L7  i32:L15
     1413  s5008  op132 add            i64:L15  i64:L0  i64:K25=400
     1414  s5012  op163 assign         i64:L1  i64:L15
     1415  s5015  op163 assign         i32:L15  i32:L12
     1416  s5018  op110                i32:L12  i32:K13=6  i32*:K179=1417  i32*:K271=1427
     1417  s5023  op132 add            i32:L15  i32:L7  i32:L2
     1418  s5027  op163 assign         i32:L2  i32:L15
     1419  s5030  op91                 i32:L15  i32:L15  i32:K1=1
     1420  s5034  op163 assign         i32:L11  i32:L15
     1421  s5037  op132 add            i32:L15  i32:L7  i32:L12
     1422  s5041  op202                i32:L15  i32:L15  i32:K2=2
     1423  s5045  op163 assign         i32:L3  i32:L15
     1424  s5048  op163 assign         i32:L15  i32:L7
     1425  s5051  op65                 i32:L16  i32:K0=0  i32:L12
     1426  s5055  op152                i32:L7  i32:L16  i32*:K177=1436  i32*:K273=1438
     1427  s5060  op132 add            i64:L15  i64:L0  i64:K25=400
     1428  s5064  op10                 i64:L16  i32:L3
     1429  s5067  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K20=48  i64:L16
     1430  s5070  op132 add            i64:L15  i64:L0  i64:K25=400
     1431  s5074  op10                 i64:L16  i32:L14
     1432  s5077  op132 add            i64:L15  i64:L15  i64:L16
     1433  s5081  op132 add            i64:L15  i64:L15  i64:K1=1
     1434  s5085  op163 assign         i64:L1  i64:L15
     1435  s5088  op37  br             i32:K179=1417
     1436  s5090  op163 assign         i32:L15  i32:L11
     1437  s5093  op22  br_if          i32:L11  i32:K274=1475  i32:K175=1466
     1438  s5097  op91                 i32:L15  i32:L2  i32:K51=2147483646
     1439  s5101  op163 assign         i32:L7  i32:L15
     1440  s5104  op163 assign         i32:L2  i32:K0=0
     1441  s5107  op37  br             i32:K174=1442
     1442  s5109  op235 global.get     i64:L16  i32:K1=1
     1443  s5112  op132 add            i64:L16  i64:L16  i64:K21=104
     1444  s5116  op163 assign         i64:L10  i64:L16
     1445  s5119  op192                i32:L17  i32:L13  i32:L3
     1446  s5123  op10                 i64:L17  i32:L17
     1447  s5126  op91                 i64:L17  i64:L17  i64:K6=15
     1448  s5130  op132 add            i64:L16  i64:L16  i64:L17
     1449  s5134  op204 load           i32:L16  i64:L16  i64:K0=0
     1450  s5138  op44  store          i32:L16  i64:L1  i64:K0=0
     1451  s5142  op132 add            i32:L18  i32:L3  i32:K52=4294967292
     1452  s5146  op192                i32:L17  i32:L13  i32:L18
     1453  s5150  op10                 i64:L17  i32:L17
     1454  s5153  op91                 i64:L17  i64:L17  i64:K6=15
     1455  s5157  op132 add            i64:L16  i64:L10  i64:L17
     1456  s5161  op204 load           i32:L16  i64:L16  i64:K0=0
     1457  s5165  op44  store          i32:L16  i64:L1  i64:K1=1
     1458  s5169  op132 add            i32:L15  i32:L3  i32:K47=4294967288
     1459  s5173  op163 assign         i32:L3  i32:L15
     1460  s5176  op132 add            i64:L15  i64:L1  i64:K2=2
     1461  s5180  op163 assign         i64:L1  i64:L15
     1462  s5183  op132 add            i32:L15  i32:L2  i32:K2=2
     1463  s5187  op163 assign         i32:L2  i32:L15
     1464  s5190  op163 assign         i32:L16  i32:L7
     1465  s5193  op55                 i32:L15  i32:L7  i32*:K174=1442  i32*:K177=1436
     1466  s5198  op44  store          i32:K0=0  i64:L1  i64:K0=0
     1467  s5202  op132 add            i64:L15  i64:L0  i64:K14=2224
     1468  s5206  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K19=256
     1469  s5209  op132 add            i64:L15  i64:L0  i64:K12=912
     1470  s5213  op163 assign         i64:L1  i64:L15
     1471  s5216  op132 add            i64:L15  i64:L0  i64:K14=2224
     1472  s5220  op163 assign         i64:L4  i64:L15
     1473  s5223  op163 assign         i64:L10  i64:L15
     1474  s5226  op37  br             i32:K172=1487
     1475  s5228  op235 global.get     i64:L16  i32:K1=1
     1476  s5231  op132 add            i64:L16  i64:L16  i64:K21=104
     1477  s5235  op163 assign         i32:L18  i32:L3
     1478  s5238  op192                i32:L17  i32:L13  i32:L3
     1479  s5242  op10                 i64:L17  i32:L17
     1480  s5245  op91                 i64:L17  i64:L17  i64:K6=15
     1481  s5249  op132 add            i64:L16  i64:L16  i64:L17
     1482  s5253  op204 load           i32:L16  i64:L16  i64:K0=0
     1483  s5257  op44  store          i32:L16  i64:L1  i64:K0=0
     1484  s5261  op132 add            i64:L15  i64:L1  i64:K1=1
     1485  s5265  op163 assign         i64:L1  i64:L15
     1486  s5268  op37  br             i32:K175=1466
     1487  s5270  op204 load           i32:L16  i64:L1  i64:K0=0
     1488  s5274  op163 assign         i32:L3  i32:L16
     1489  s5277  op44  store          i32:L16  i64:L10  i64:K0=0
     1490  s5281  op132 add            i64:L15  i64:L10  i64:K1=1
     1491  s5285  op163 assign         i64:L10  i64:L15
     1492  s5288  op132 add            i64:L15  i64:L1  i64:K1=1
     1493  s5292  op163 assign         i64:L1  i64:L15
     1494  s5295  op163 assign         i32:L15  i32:L16
     1495  s5298  op22  br_if          i32:L16  i32:K172=1487  i32:K169=1496
     1496  s5302  op163 assign         i64:L1  i64:L4
     1497  s5305  op132 add            i64:L15  i64:L4  i64:K1=1
     1498  s5309  op163 assign         i64:L4  i64:L15
     1499  s5312  op204 load           i32:L15  i64:L1  i64:K0=0
     1500  s5316  op22  br_if          i32:L15  i32:K169=1496  i32:K279=1501
     1501  s5320  op235 global.get     i64:L16  i32:K1=1
     1502  s5323  op132 add            i64:L16  i64:L16  i64:K50=46
     1503  s5327  op163 assign         i64:L10  i64:L16
     1504  s5330  op142                i32:L16  i64:L16  i64:K0=0
     1505  s5334  op98                 i32:L16  i64:L1  i64:K0=0
     1506  s5338  op132 add            i64:L15  i64:L1  i64:K5=4
     1507  s5342  op132 add            i64:L16  i64:L10  i64:K5=4
     1508  s5346  op172                i32:L16  i64:L16  i64:K0=0
     1509  s5350  op195                i32:L16  i64:L15  i64:K0=0
     1510  s5354  op132 add            i64:L15  i64:L0  i64:K14=2224
     1511  s5358  op163 assign         i64:L10  i64:L15
     1512  s5361  op37  br             i32:K164=1513
     1513  s5363  op163 assign         i64:L1  i64:L10
     1514  s5366  op132 add            i64:L15  i64:L10  i64:K1=1
     1515  s5370  op163 assign         i64:L10  i64:L15
     1516  s5373  op204 load           i32:L15  i64:L1  i64:K0=0
     1517  s5377  op22  br_if          i32:L15  i32:K164=1513  i32:K282=1518
     1518  s5381  op132 add            i64:L15  i64:L0  i64:K22=656
     1519  s5385  op163 assign         i64:L10  i64:L15
     1520  s5388  op37  br             i32:K161=1521
     1521  s5390  op204 load           i32:L16  i64:L10  i64:K0=0
     1522  s5394  op163 assign         i32:L3  i32:L16
     1523  s5397  op44  store          i32:L16  i64:L1  i64:K0=0
     1524  s5401  op132 add            i64:L15  i64:L1  i64:K1=1
     1525  s5405  op163 assign         i64:L1  i64:L15
     1526  s5408  op132 add            i64:L15  i64:L10  i64:K1=1
     1527  s5412  op163 assign         i64:L10  i64:L15
     1528  s5415  op163 assign         i32:L15  i32:L16
     1529  s5418  op22  br_if          i32:L16  i32:K161=1521  i32:K284=1530
     1530  s5422  op132 add            i64:L15  i64:L0  i64:K14=2224
     1531  s5426  op163 assign         i64:L10  i64:L15
     1532  s5429  op37  br             i32:K159=1533
     1533  s5431  op163 assign         i64:L1  i64:L10
     1534  s5434  op132 add            i64:L15  i64:L10  i64:K1=1
     1535  s5438  op163 assign         i64:L10  i64:L15
     1536  s5441  op204 load           i32:L15  i64:L1  i64:K0=0
     1537  s5445  op22  br_if          i32:L15  i32:K159=1533  i32:K286=1538
     1538  s5449  op235 global.get     i64:L16  i32:K1=1
     1539  s5452  op132 add            i64:L16  i64:L16  i64:K50=46
     1540  s5456  op163 assign         i64:L10  i64:L16
     1541  s5459  op142                i32:L16  i64:L16  i64:K0=0
     1542  s5463  op98                 i32:L16  i64:L1  i64:K0=0
     1543  s5467  op132 add            i64:L15  i64:L1  i64:K5=4
     1544  s5471  op132 add            i64:L16  i64:L10  i64:K5=4
     1545  s5475  op172                i32:L16  i64:L16  i64:K0=0
     1546  s5479  op195                i32:L16  i64:L15  i64:K0=0
     1547  s5483  op132 add            i64:L15  i64:L0  i64:K14=2224
     1548  s5487  op163 assign         i64:L10  i64:L15
     1549  s5490  op37  br             i32:K158=1550
     1550  s5492  op163 assign         i64:L1  i64:L10
     1551  s5495  op132 add            i64:L15  i64:L10  i64:K1=1
     1552  s5499  op163 assign         i64:L10  i64:L15
     1553  s5502  op204 load           i32:L15  i64:L1  i64:K0=0
     1554  s5506  op22  br_if          i32:L15  i32:K158=1550  i32:K288=1555
     1555  s5510  op132 add            i64:L15  i64:L0  i64:K25=400
     1556  s5514  op163 assign         i64:L10  i64:L15
     1557  s5517  op37  br             i32:K156=1558
     1558  s5519  op204 load           i32:L16  i64:L10  i64:K0=0
     1559  s5523  op163 assign         i32:L3  i32:L16
     1560  s5526  op44  store          i32:L16  i64:L1  i64:K0=0
     1561  s5530  op132 add            i64:L15  i64:L1  i64:K1=1
     1562  s5534  op163 assign         i64:L1  i64:L15
     1563  s5537  op132 add            i64:L15  i64:L10  i64:K1=1
     1564  s5541  op163 assign         i64:L10  i64:L15
     1565  s5544  op163 assign         i32:L15  i32:L16
     1566  s5547  op22  br_if          i32:L16  i32:K156=1558  i32:K290=1567
     1567  s5551  op4   call           i64:L15  i32:K63=9  i64:K0=0
     1568  s5554  op201                i32:L15  i64:L15
     1569  s5557  op4   call           void:-  i32:K31=14  i32:L15
     1570  s5560  op235 global.get     i64:L15  i32:K1=1
     1571  s5563  op163 assign         i64:L1  i64:L15
     1572  s5566  op132 add            i64:L15  i64:L0  i64:K14=2224
     1573  s5570  op132 add            i64:L16  i64:L0  i64:K14=2224
     1574  s5574  op4   call           i64:L16  i32:K54=10  i64:L16
     1575  s5577  op201                i32:L16  i64:L16
     1576  s5580  op163 assign         i32:L7  i32:L16
     1577  s5583  op132 add            i32:L16  i32:L16  i32:K16=16
     1578  s5587  op163 assign         i32:L2  i32:L16
     1579  s5590  op83                 i64:L16  i32:L16
     1580  s5593  op4   call           i64:L16  i32:K29=12  i64:L16
     1581  s5596  op163 assign         i64:L10  i64:L16
     1582  s5599  op132 add            i64:L17  i64:L1  i64:K86=240
     1583  s5603  op163 assign         i32:L18  i32:L7
     1584  s5606  op4   call           void:-  i32:K85=26  i64:L15  i64:L16  i64:L17  i32:L7
     1585  s5609  op163 assign         i32:L3  i32:K0=0
     1586  s5612  op132 add            i64:L15  i64:L0  i64:K3=1200
     1587  s5616  op4   call           i64:L15  i32:K7=19  i64:L15  i32:K0=0  i64:K26=512
     1588  s5619  op163 assign         i32:L16  i32:L2
     1589  s5622  op132 add            i64:L17  i64:L0  i64:K3=1200
     1590  s5626  op4   call           i32:L15  i32:K65=27  i64:L10  i32:L2  i64:L17  i32:K26=512
     1591  s5629  op204 load           i32:L15  i64:L0  i64:K3=1200
     1592  s5633  op22  br_if          i32:L15  i32:K291=1599  i32:K154=1593
     1593  s5637  op132 add            i64:L16  i64:L0  i64:K3=1200
     1594  s5641  op163 assign         i32:L17  i32:L3
     1595  s5644  op4   call           void:-  i32:K1=1  i32:K293=2999  i32:L7  i64:L16  i32:L3
     1596  s5647  op163 assign         i64:L15  i64:L10
     1597  s5650  op4   call           void:-  i32:K28=13  i64:L10
     1598  s5653  op37  br             i32:K143=1018
     1599  s5655  op132 add            i64:L15  i64:L0  i64:K3=1200
     1600  s5659  op163 assign         i64:L1  i64:L15
     1601  s5662  op37  br             i32:K151=1602
     1602  s5664  op132 add            i32:L15  i32:L3  i32:K1=1
     1603  s5668  op163 assign         i32:L3  i32:L15
     1604  s5671  op204 load           i32:L15  i64:L1  i64:K1=1
     1605  s5675  op163 assign         i32:L2  i32:L15
     1606  s5678  op132 add            i64:L15  i64:L1  i64:K1=1
     1607  s5682  op163 assign         i64:L1  i64:L15
     1608  s5685  op163 assign         i32:L15  i32:L2
     1609  s5688  op22  br_if          i32:L2  i32:K151=1602  i32:K154=1593
```
