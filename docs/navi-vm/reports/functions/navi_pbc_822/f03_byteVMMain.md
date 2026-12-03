# navi_pbc_822 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_822` |
| local index | 3 |
| wasm function index | 23  (after 20 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 13,860 bytes |
| record XOR key | 0x63 (shared by all sections) |

## Frame and locals

- locals: 40 in 4 groups — 18×i32, 0×i64, 22×i32, 0×i64
- frame: **5928 slots** (47424 bytes), from replaying `sub_31AC164`
- instructions: **1668**
- index-stream entries: 1672  (of which **4 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 44

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 503 | 30.2% | 24 | assign |
| `op132` | 371 | 22.2% | 32 | add |
| `op204` | 111 | 6.7% | 32 | load |
| `op37` | 77 | 4.6% | 16 | br |
| `op4` | 70 | 4.2% | 24 | call |
| `op44` | 63 | 3.8% | 32 | store |
| `op22` | 59 | 3.5% | 32 | br_if |
| `op55` | 47 | 2.8% | 40 |  |
| `op21` | 40 | 2.4% | 32 |  |
| `op91` | 38 | 2.3% | 32 |  |
| `op235` | 37 | 2.2% | 24 | global.get |
| `op10` | 30 | 1.8% | 24 |  |
| `op192` | 27 | 1.6% | 32 |  |
| `op142` | 23 | 1.4% | 32 |  |
| `op180` | 22 | 1.3% | 32 |  |
| `op202` | 20 | 1.2% | 32 |  |
| `op159` | 16 | 1.0% | 32 |  |
| `op98` | 16 | 1.0% | 32 |  |
| `op83` | 10 | 0.6% | 24 |  |
| `op150` | 9 | 0.5% | 32 |  |
| `op136` | 9 | 0.5% | 32 |  |
| `op65` | 8 | 0.5% | 32 |  |
| `op201` | 8 | 0.5% | 24 |  |
| `op70` | 7 | 0.4% | 40 |  |
| `op152` | 7 | 0.4% | 40 |  |
| `op16` | 3 | 0.2% | 32 |  |
| `op78` | 3 | 0.2% | 40 |  |
| `op106` | 3 | 0.2% | 32 |  |
| `op133` | 3 | 0.2% | 32 |  |
| `op158` | 3 | 0.2% | 40 |  |
| `op224` | 3 | 0.2% | 32 |  |
| `op110` | 3 | 0.2% | 40 |  |
| `op234` | 3 | 0.2% | 40 |  |
| `op195` | 3 | 0.2% | 32 |  |
| `op172` | 2 | 0.1% | 32 |  |
| `op178` | 2 | 0.1% | 24 |  |
| `op175` | 2 | 0.1% | 24 |  |
| `op59` | 1 | 0.1% | 40 |  |
| `op19` | 1 | 0.1% | 16 | return |
| `op184` | 1 | 0.1% | 32 |  |
| `op187` | 1 | 0.1% | 24 |  |
| `op173` | 1 | 0.1% | 32 |  |
| `op3` | 1 | 0.1% | 32 |  |
| `op20` | 1 | 0.1% | 40 |  |

## Calls

70 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 28 | s94 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 30 | s100 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 94 | s330 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 96 | s337 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 30 |
| 98 | s344 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 100 | s351 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 30 |
| 102 | s358 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 116 | s411 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 15, 19, 20 |
| 147 | s523 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 204, 209, 18, 7 |
| 168 | s594 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 171 | s604 | `op4` | i32 | `env.testFun5` | `(i64, i32) -> i32` | 18, 30 |
| 172 | s607 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 177 | s624 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 294, 297, 18, 11 |
| 185 | s648 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 399 | s1419 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 402 | s1429 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 405 | s1440 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 407 | s1447 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 413 | s1468 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 425 | s1513 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 15, 19, 20 |
| 479 | s1702 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 193, 152, 18, 3 |
| 499 | s1770 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 501 | s1777 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 18, 30 |
| 503 | s1784 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 505 | s1791 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 18, 30 |
| 507 | s1798 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 509 | s1805 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 18, 30 |
| 511 | s1812 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 542 | s1922 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 594 | s2115 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 597 | s2125 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 18 |
| 601 | s2138 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 614 | s2189 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 15, 19, 20 |
| 619 | s2207 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 181, 152, 18, 3 |
| 695 | s2476 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 786 | s2797 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 877 | s3118 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 19, 19 |
| 916 | s3257 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 24 |
| 1016 | s3605 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 1018 | s3611 | `op4` | void | `env.srand` | `(i32) -> void` | 18 |
| 1022 | s3624 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 18 |
| 1029 | s3646 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 18 |
| 1032 | s3656 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 18 |
| 1139 | s4030 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1141 | s4037 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1143 | s4044 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1145 | s4051 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1147 | s4058 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1149 | s4065 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1151 | s4072 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1153 | s4079 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1157 | s4093 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1159 | s4100 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1161 | s4107 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1163 | s4114 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1165 | s4121 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1167 | s4128 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1169 | s4135 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1171 | s4142 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 1175 | s4155 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 18 |
| 1178 | s4165 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 18, 19, 17 |
| 1190 | s4209 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 18, 10, 17 |
| 1191 | s4212 | `op4` | void | `env.free` | `(i64) -> void` | 10 |
| 1193 | s4219 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 58 |
| 1453 | s5162 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 18, 0, 15 |
| 1473 | s5232 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 18, 12, 19, 0 |
| 1653 | s5880 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 296, 15, 19, 3 |
| 1655 | s5886 | `op4` | void | `env.free` | `(i64) -> void` | 8 |

Callees, by frequency: `env.memset`×19, `env.rand`×16, `env.testFun7`×5, `env.snprintf`×4, `env.testFun54`×3, `env.testFun53`×2, `env.testFun55`×2, `env.testFun36`×2, `env.testFun3`×2, `env.time`×2, `env.testFun13`×2, `env.strlen`×2, `env.malloc`×2, `env.memcpy`×2, `env.free`×2, `env.testFun5`×1, `env.testFun37`×1, `env.srand`×1

## Returns

`op19` (return) at instruction(s): [638]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L18  i32:K0=0
        1  s3     op65                 i64:L18  i64:L18  i64:K69=2672
        2  s7     op163 assign         i64:L0  i64:L18
        3  s10    op175                i32:K0=0  i64:L18
        4  s13    op235 global.get     i64:L18  i32:K1=1
        5  s16    op132 add            i64:L18  i64:L18  i64:K36=208
        6  s20    op163 assign         i64:L1  i64:L18
        7  s23    op142                i32:L19  i64:L18  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L19
        9  s30    op132 add            i32:L19  i32:L19  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L19
       11  s37    op98                 i32:L19  i64:L18  i64:K0=0
       12  s41    op163 assign         i32:L18  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K32=14  i32:K14=16
       14  s48    op163 assign         i32:L18  i32:L3
       15  s51    op55                 i32:L3  i32:K2=2  i32*:K70=164  i32*:K292=166
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L18  i32:K1=1  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L18
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L18  i32:K11=3
       22  s74    op163 assign         i32:L7  i32:L18
       23  s77    op22  br_if          i32:L18  i32:K78=28  i32:K27=24
       24  s81    op163 assign         i32:L3  i32:K0=0
       25  s84    op163 assign         i32:L2  i32:K0=0
       26  s87    op163 assign         i64:L18  i64:L5
       27  s90    op22  br_if          i64:L5  i32:K275=67  i32:K96=65
       28  s94    op4   call           i64:L18  i32:K1=1  i32:L2
       29  s97    op163 assign         i64:L6  i64:L18
       30  s100   op4   call           i64:L18  i32:K2=2  i32:L2
       31  s103   op163 assign         i64:L8  i64:L18
       32  s106   op22  br_if          i64:L18  i32:K44=37  i32:K52=33
       33  s110   op132 add            i32:L18  i32:L2  i32:K1=1
       34  s114   op163 assign         i32:L2  i32:L18
       35  s117   op163 assign         i32:L19  i32:L7
       36  s120   op55                 i32:L18  i32:L7  i32*:K78=28  i32*:K97=63
       37  s125   op204 load           i32:L18  i64:L8  i64:K0=0
       38  s129   op163 assign         i32:L3  i32:L18
       39  s132   op22  br_if          i32:L18  i32:K59=40  i32:K52=33
       40  s136   op235 global.get     i64:L18  i32:K1=1
       41  s139   op132 add            i64:L18  i64:L18  i64:K61=69
       42  s143   op132 add            i64:L18  i64:L18  i64:K1=1
       43  s147   op163 assign         i64:L1  i64:L18
       44  s150   op163 assign         i64:L9  i64:K243=38
       45  s153   op132 add            i64:L18  i64:L8  i64:K1=1
       46  s157   op163 assign         i64:L8  i64:L18
       47  s160   op163 assign         i64:L10  i64:L18
       48  s163   op163 assign         i32:L18  i32:L3
       49  s166   op55                 i32:L3  i32:K23=85  i32*:K44=37  i32*:K111=50
       50  s171   op204 load           i32:L18  i64:L10  i64:K0=0
       51  s175   op163 assign         i32:L3  i32:L18
       52  s178   op204 load           i32:L19  i64:L1  i64:K0=0
       53  s182   op55                 i32:L18  i32:L19  i32*:K44=37  i32*:K239=54
       54  s187   op163 assign         i32:L18  i32:L3
       55  s190   op22  br_if          i32:L3  i32:K116=56  i32:K27=24
       56  s194   op132 add            i64:L18  i64:L10  i64:K1=1
       57  s198   op163 assign         i64:L10  i64:L18
       58  s201   op132 add            i64:L18  i64:L1  i64:K1=1
       59  s205   op163 assign         i64:L1  i64:L18
       60  s208   op132 add            i64:L18  i64:L9  i64:K45=18446744073709551615
       61  s212   op163 assign         i64:L9  i64:L18
       62  s215   op55                 i64:L18  i64:K0=0  i32*:K111=50  i32*:K27=24
       63  s220   op163 assign         i64:L6  i64:K0=0
       64  s223   op37  br             i32:K27=24
       65  s225   op163 assign         i64:L18  i64:L6
       66  s228   op22  br_if          i64:L6  i32:K231=119  i32:K118=92
       67  s232   op163 assign         i32:L2  i32:K120=2646960009
       68  s235   op37  br             i32:K61=69
       69  s237   op202                i64:L19  i64:L4  i64:K2=2
       70  s241   op132 add            i64:L18  i64:L5  i64:L19
       71  s245   op163 assign         i64:L1  i64:L18
       72  s248   op132 add            i64:L18  i64:L18  i64:K34=12
       73  s252   op142                i32:L18  i64:L18  i64:K0=0
       74  s256   op132 add            i64:L19  i64:L1  i64:K16=8
       75  s260   op142                i32:L19  i64:L19  i64:K0=0
       76  s264   op132 add            i64:L20  i64:L1  i64:K4=4
       77  s268   op142                i32:L20  i64:L20  i64:K0=0
       78  s272   op142                i32:L21  i64:L1  i64:K0=0
       79  s276   op21                 i32:L21  i32:L21  i32:L2
       80  s280   op21                 i32:L20  i32:L20  i32:L21
       81  s284   op21                 i32:L19  i32:L19  i32:L20
       82  s288   op21                 i32:L18  i32:L18  i32:L19
       83  s292   op163 assign         i32:L2  i32:L18
       84  s295   op132 add            i64:L18  i64:L4  i64:K4=4
       85  s299   op163 assign         i64:L4  i64:L18
       86  s302   op55                 i64:L18  i64:K58=1024  i32*:K61=69  i32*:K217=87
       87  s307   op235 global.get     i64:L18  i32:K1=1
       88  s310   op132 add            i64:L18  i64:L18  i64:K144=224
       89  s314   op163 assign         i32:L19  i32:L2
       90  s317   op98                 i32:L2  i64:L18  i64:K0=0
       91  s321   op37  br             i32:K96=65
       92  s323   op163 assign         i32:L7  i32:K0=0
       93  s326   op132 add            i64:L18  i64:L0  i64:K5=880
       94  s330   op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
       95  s333   op132 add            i64:L18  i64:L0  i64:K5=880
       96  s337   op4   call           i32:L18  i32:K9=6  i64:L18  i32:K30=200
       97  s340   op132 add            i64:L18  i64:L0  i64:K13=2416
       98  s344   op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
       99  s347   op132 add            i64:L18  i64:L0  i64:K13=2416
      100  s351   op4   call           i32:L18  i32:K12=5  i64:L18  i32:K30=200
      101  s354   op132 add            i64:L18  i64:L0  i64:K3=1392
      102  s358   op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K15=512
      103  s361   op132 add            i64:L18  i64:L0  i64:K184=100
      104  s365   op98                 i32:L3  i64:L18  i64:K0=0
      105  s369   op132 add            i64:L18  i64:L0  i64:K183=96
      106  s373   op98                 i32:L2  i64:L18  i64:K0=0
      107  s377   op235 global.get     i64:L18  i32:K1=1
      108  s380   op163 assign         i64:L1  i64:L18
      109  s383   op132 add            i64:L19  i64:L0  i64:K13=2416
      110  s387   op180                i64:L19  i64:L0  i64:K182=88
      111  s391   op132 add            i64:L19  i64:L0  i64:K5=880
      112  s395   op180                i64:L19  i64:L0  i64:K169=80
      113  s399   op132 add            i64:L18  i64:L0  i64:K3=1392
      114  s403   op132 add            i64:L19  i64:L1  i64:K172=21
      115  s407   op132 add            i64:L20  i64:L0  i64:K169=80
      116  s411   op4   call           i32:L18  i32:K7=15  i64:L18  i64:K15=512  i64:L19  i64:L20
      117  s414   op204 load           i32:L18  i64:L0  i64:K3=1392
      118  s418   op22  br_if          i32:L18  i32:K192=153  i32:K154=145
      119  s422   op163 assign         i32:L3  i32:K120=2646960009
      120  s425   op163 assign         i64:L10  i64:K0=0
      121  s428   op37  br             i32:K153=122
      122  s430   op202                i64:L19  i64:L10  i64:K2=2
      123  s434   op132 add            i64:L18  i64:L6  i64:L19
      124  s438   op163 assign         i64:L1  i64:L18
      125  s441   op132 add            i64:L18  i64:L18  i64:K34=12
      126  s445   op142                i32:L18  i64:L18  i64:K0=0
      127  s449   op132 add            i64:L19  i64:L1  i64:K16=8
      128  s453   op142                i32:L19  i64:L19  i64:K0=0
      129  s457   op132 add            i64:L20  i64:L1  i64:K4=4
      130  s461   op142                i32:L20  i64:L20  i64:K0=0
      131  s465   op142                i32:L21  i64:L1  i64:K0=0
      132  s469   op21                 i32:L21  i32:L21  i32:L3
      133  s473   op21                 i32:L20  i32:L20  i32:L21
      134  s477   op21                 i32:L19  i32:L19  i32:L20
      135  s481   op21                 i32:L18  i32:L18  i32:L19
      136  s485   op163 assign         i32:L3  i32:L18
      137  s488   op132 add            i64:L18  i64:L10  i64:K4=4
      138  s492   op163 assign         i64:L10  i64:L18
      139  s495   op55                 i64:L18  i64:K58=1024  i32*:K153=122  i32*:K201=140
      140  s500   op235 global.get     i64:L18  i32:K1=1
      141  s503   op132 add            i64:L18  i64:L18  i64:K54=228
      142  s507   op163 assign         i32:L19  i32:L3
      143  s510   op98                 i32:L3  i64:L18  i64:K0=0
      144  s514   op37  br             i32:K118=92
      145  s516   op132 add            i64:L18  i64:L0  i64:K3=1392
      146  s520   op163 assign         i32:L19  i32:L7
      147  s523   op4   call           void:-  i32:K0=0  i32:K204=2001  i32:K209=2501030  i64:L18  i32:L7
      148  s526   op235 global.get     i64:L18  i32:K1=1
      149  s529   op132 add            i64:L18  i64:L18  i64:K36=208
      150  s533   op142                i32:L18  i64:L18  i64:K0=0
      151  s537   op163 assign         i32:L3  i32:L18
      152  s540   op37  br             i32:K32=14
      153  s542   op132 add            i64:L18  i64:L0  i64:K3=1392
      154  s546   op163 assign         i64:L1  i64:L18
      155  s549   op37  br             i32:K130=156
      156  s551   op132 add            i32:L18  i32:L7  i32:K1=1
      157  s555   op163 assign         i32:L7  i32:L18
      158  s558   op204 load           i32:L18  i64:L1  i64:K1=1
      159  s562   op163 assign         i32:L3  i32:L18
      160  s565   op132 add            i64:L18  i64:L1  i64:K1=1
      161  s569   op163 assign         i64:L1  i64:L18
      162  s572   op163 assign         i32:L18  i32:L3
      163  s575   op22  br_if          i32:L3  i32:K130=156  i32:K154=145
      164  s579   op163 assign         i32:L18  i32:L3
      165  s582   op55                 i32:L3  i32:K11=3  i32*:K119=394  i32*:K278=396
      166  s587   op163 assign         i32:L11  i32:K0=0
      167  s590   op132 add            i64:L18  i64:L0  i64:K3=1392
      168  s594   op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K15=512
      169  s597   op235 global.get     i64:L18  i32:K1=1
      170  s600   op132 add            i64:L18  i64:L18  i64:K60=240
      171  s604   op4   call           i32:L18  i32:K16=8  i64:L18  i32:K30=200
      172  s607   op4   call           i32:L18  i32:K11=3
      173  s610   op163 assign         i32:L12  i32:L18
      174  s613   op22  br_if          i32:L18  i32:K290=183  i32:K62=175
      175  s617   op132 add            i64:L18  i64:L0  i64:K3=1392
      176  s621   op163 assign         i32:L19  i32:L11
      177  s624   op4   call           void:-  i32:K0=0  i32:K294=2002  i32:K297=2501150  i64:L18  i32:L11
      178  s627   op235 global.get     i64:L18  i32:K1=1
      179  s630   op132 add            i64:L18  i64:L18  i64:K36=208
      180  s634   op142                i32:L18  i64:L18  i64:K0=0
      181  s638   op163 assign         i32:L3  i32:L18
      182  s641   op37  br             i32:K70=164
      183  s643   op163 assign         i32:L2  i32:K0=0
      184  s646   op37  br             i32:K162=185
      185  s648   op4   call           i64:L18  i32:K2=2  i32:L2
      186  s651   op163 assign         i64:L6  i64:L18
      187  s654   op163 assign         i64:L1  i64:L18
      188  s657   op22  br_if          i64:L18  i32:K26=193  i32:K28=189
      189  s661   op132 add            i32:L18  i32:L2  i32:K1=1
      190  s665   op163 assign         i32:L2  i32:L18
      191  s668   op163 assign         i32:L19  i32:L12
      192  s671   op55                 i32:L18  i32:L12  i32*:K162=185  i32*:K300=380
      193  s676   op163 assign         i64:L10  i64:L1
      194  s679   op204 load           i32:L18  i64:L1  i64:K0=0
      195  s683   op163 assign         i32:L3  i32:L18
      196  s686   op22  br_if          i32:L18  i32:K299=197  i32:K298=201
      197  s690   op132 add            i64:L18  i64:L10  i64:K1=1
      198  s694   op163 assign         i64:L1  i64:L18
      199  s697   op163 assign         i32:L18  i32:L3
      200  s700   op55                 i32:L3  i32:K31=47  i32*:K26=193  i32*:K295=366
      201  s705   op163 assign         i64:L18  i64:L6
      202  s708   op163 assign         i64:L9  i64:L6
      203  s711   op37  br             i32:K63=215
      204  s713   op163 assign         i64:L18  i64:L1
      205  s716   op195                i32:K293=124  i64:L1  i64:K0=0
      206  s720   op37  br             i32:K28=189
      207  s722   op163 assign         i32:L3  i32:K0=0
      208  s725   op163 assign         i64:L1  i64:L6
      209  s728   op204 load           i32:L18  i64:L6  i64:K0=0
      210  s732   op22  br_if          i32:L18  i32:K75=336  i32:K76=329
      211  s736   op163 assign         i64:L19  i64:L1
      212  s739   op132 add            i64:L18  i64:L6  i64:L1
      213  s743   op163 assign         i64:L1  i64:L18
      214  s746   op37  br             i32:K77=286
      215  s748   op204 load           i32:L18  i64:L9  i64:K0=0
      216  s752   op163 assign         i32:L3  i32:L18
      217  s755   op22  br_if          i32:L18  i32:K291=218  i32:K54=228
      218  s759   op235 global.get     i64:L18  i32:K1=1
      219  s762   op132 add            i64:L18  i64:L18  i64:K0=0
      220  s766   op132 add            i64:L18  i64:L18  i64:K1=1
      221  s770   op163 assign         i64:L1  i64:L18
      222  s773   op163 assign         i64:L4  i64:K32=14
      223  s776   op132 add            i64:L18  i64:L9  i64:K1=1
      224  s780   op163 assign         i64:L9  i64:L18
      225  s783   op163 assign         i64:L10  i64:L18
      226  s786   op163 assign         i32:L18  i32:L3
      227  s789   op55                 i32:L3  i32:K31=47  i32*:K63=215  i32*:K79=261
      228  s794   op163 assign         i64:L18  i64:L6
      229  s797   op163 assign         i64:L1  i64:L6
      230  s800   op37  br             i32:K25=231
      231  s802   op163 assign         i64:L10  i64:L1
      232  s805   op204 load           i32:L18  i64:L1  i64:K0=0
      233  s809   op163 assign         i32:L3  i32:L18
      234  s812   op22  br_if          i32:L18  i32:K286=235  i32:K283=207
      235  s816   op132 add            i64:L18  i64:L10  i64:K1=1
      236  s820   op163 assign         i64:L1  i64:L18
      237  s823   op163 assign         i32:L18  i32:L3
      238  s826   op55                 i32:L3  i32:K31=47  i32*:K25=231  i32*:K280=239
      239  s831   op204 load           i32:L18  i64:L1  i64:K0=0
      240  s835   op55                 i32:L18  i32:K22=112  i32*:K25=231  i32*:K277=241
      241  s840   op204 load           i32:L18  i64:L10  i64:K2=2
      242  s844   op55                 i32:L18  i32:K86=114  i32*:K25=231  i32*:K273=243
      243  s849   op204 load           i32:L18  i64:L10  i64:K11=3
      244  s853   op55                 i32:L18  i32:K88=105  i32*:K25=231  i32*:K272=245
      245  s858   op204 load           i32:L18  i64:L10  i64:K4=4
      246  s862   op55                 i32:L18  i32:K271=118  i32*:K25=231  i32*:K270=247
      247  s867   op204 load           i32:L18  i64:L10  i64:K12=5
      248  s871   op55                 i32:L18  i32:K265=97  i32*:K25=231  i32*:K264=249
      249  s876   op204 load           i32:L18  i64:L10  i64:K9=6
      250  s880   op55                 i32:L18  i32:K263=116  i32*:K25=231  i32*:K262=251
      251  s885   op204 load           i32:L18  i64:L10  i64:K10=7
      252  s889   op55                 i32:L18  i32:K258=101  i32*:K25=231  i32*:K257=253
      253  s894   op204 load           i32:L18  i64:L10  i64:K16=8
      254  s898   op55                 i32:L18  i32:K31=47  i32*:K25=231  i32*:K255=255
      255  s903   op163 assign         i32:L3  i32:K0=0
      256  s906   op163 assign         i64:L1  i64:L6
      257  s909   op204 load           i32:L18  i64:L6  i64:K0=0
      258  s913   op22  br_if          i32:L18  i32:K99=275  i32:K254=259
      259  s917   op163 assign         i64:L1  i64:K0=0
      260  s920   op37  br             i32:K101=211
      261  s922   op204 load           i32:L18  i64:L10  i64:K0=0
      262  s926   op163 assign         i32:L3  i32:L18
      263  s929   op204 load           i32:L19  i64:L1  i64:K0=0
      264  s933   op55                 i32:L18  i32:L19  i32*:K63=215  i32*:K253=265
      265  s938   op163 assign         i32:L18  i32:L3
      266  s941   op22  br_if          i32:L3  i32:K252=267  i32:K28=189
      267  s945   op132 add            i64:L18  i64:L10  i64:K1=1
      268  s949   op163 assign         i64:L10  i64:L18
      269  s952   op132 add            i64:L18  i64:L1  i64:K1=1
      270  s956   op163 assign         i64:L1  i64:L18
      271  s959   op132 add            i64:L18  i64:L4  i64:K45=18446744073709551615
      272  s963   op163 assign         i64:L4  i64:L18
      273  s966   op187                i32:L18  i64:L18
      274  s969   op22  br_if          i32:L18  i32:K28=189  i32:K79=261
      275  s973   op132 add            i32:L18  i32:L3  i32:K1=1
      276  s977   op163 assign         i32:L3  i32:L18
      277  s980   op204 load           i32:L18  i64:L1  i64:K1=1
      278  s984   op163 assign         i32:L7  i32:L18
      279  s987   op132 add            i64:L18  i64:L1  i64:K1=1
      280  s991   op163 assign         i64:L1  i64:L18
      281  s994   op163 assign         i32:L18  i32:L7
      282  s997   op22  br_if          i32:L7  i32:K99=275  i32:K248=283
      283  s1001  op10                 i64:L18  i32:L3
      284  s1004  op163 assign         i64:L1  i64:L18
      285  s1007  op37  br             i32:K101=211
      286  s1009  op163 assign         i64:L10  i64:L1
      287  s1012  op132 add            i64:L18  i64:L1  i64:K45=18446744073709551615
      288  s1016  op163 assign         i64:L1  i64:L18
      289  s1019  op204 load           i32:L18  i64:L18  i64:K0=0
      290  s1023  op55                 i32:L18  i32:K31=47  i32*:K77=286  i32*:K245=291
      291  s1028  op163 assign         i32:L3  i32:K0=0
      292  s1031  op37  br             i32:K106=293
      293  s1033  op132 add            i32:L18  i32:L3  i32:K1=1
      294  s1037  op163 assign         i32:L3  i32:L18
      295  s1040  op204 load           i32:L18  i64:L1  i64:K1=1
      296  s1044  op163 assign         i32:L7  i32:L18
      297  s1047  op132 add            i64:L18  i64:L1  i64:K1=1
      298  s1051  op163 assign         i64:L1  i64:L18
      299  s1054  op163 assign         i32:L18  i32:L7
      300  s1057  op22  br_if          i32:L7  i32:K106=293  i32:K244=301
      301  s1061  op132 add            i64:L18  i64:L0  i64:K3=1392
      302  s1065  op163 assign         i64:L4  i64:L18
      303  s1068  op163 assign         i32:L19  i32:L11
      304  s1071  op132 add            i32:L18  i32:L3  i32:L11
      305  s1075  op163 assign         i32:L11  i32:L18
      306  s1078  op158                i32:L18  i32:K108=499  i32*:K28=189  i32*:K109=307
      307  s1083  op163 assign         i64:L1  i64:L4
      308  s1086  op132 add            i64:L18  i64:L4  i64:K1=1
      309  s1090  op163 assign         i64:L4  i64:L18
      310  s1093  op204 load           i32:L18  i64:L1  i64:K0=0
      311  s1097  op22  br_if          i32:L18  i32:K109=307  i32:K110=312
      312  s1101  op204 load           i32:L19  i64:L10  i64:K0=0
      313  s1105  op163 assign         i32:L3  i32:L19
      314  s1108  op44  store          i32:L19  i64:L1  i64:K0=0
      315  s1112  op132 add            i64:L18  i64:L1  i64:K1=1
      316  s1116  op163 assign         i64:L1  i64:L18
      317  s1119  op132 add            i64:L18  i64:L10  i64:K1=1
      318  s1123  op163 assign         i64:L10  i64:L18
      319  s1126  op163 assign         i32:L18  i32:L19
      320  s1129  op22  br_if          i32:L19  i32:K110=312  i32:K240=321
      321  s1133  op132 add            i64:L18  i64:L0  i64:K3=1392
      322  s1137  op163 assign         i64:L10  i64:L18
      323  s1140  op37  br             i32:K112=324
      324  s1142  op163 assign         i64:L1  i64:L10
      325  s1145  op132 add            i64:L18  i64:L10  i64:K1=1
      326  s1149  op163 assign         i64:L10  i64:L18
      327  s1152  op204 load           i32:L18  i64:L1  i64:K0=0
      328  s1156  op22  br_if          i32:L18  i32:K112=324  i32:K113=204
      329  s1160  op132 add            i64:L18  i64:L0  i64:K3=1392
      330  s1164  op163 assign         i64:L10  i64:L18
      331  s1167  op163 assign         i32:L19  i32:L3
      332  s1170  op132 add            i32:L18  i32:L11  i32:L3
      333  s1174  op132 add            i32:L18  i32:L18  i32:K1=1
      334  s1178  op163 assign         i32:L11  i32:L18
      335  s1181  op158                i32:L18  i32:K108=499  i32*:K28=189  i32*:K114=344
      336  s1186  op132 add            i32:L18  i32:L3  i32:K1=1
      337  s1190  op163 assign         i32:L3  i32:L18
      338  s1193  op204 load           i32:L18  i64:L1  i64:K1=1
      339  s1197  op163 assign         i32:L7  i32:L18
      340  s1200  op132 add            i64:L18  i64:L1  i64:K1=1
      341  s1204  op163 assign         i64:L1  i64:L18
      342  s1207  op163 assign         i32:L18  i32:L7
      343  s1210  op22  br_if          i32:L7  i32:K75=336  i32:K76=329
      344  s1214  op163 assign         i64:L1  i64:L10
      345  s1217  op132 add            i64:L18  i64:L10  i64:K1=1
      346  s1221  op163 assign         i64:L10  i64:L18
      347  s1224  op204 load           i32:L18  i64:L1  i64:K0=0
      348  s1228  op22  br_if          i32:L18  i32:K114=344  i32:K115=349
      349  s1232  op204 load           i32:L19  i64:L6  i64:K0=0
      350  s1236  op163 assign         i32:L3  i32:L19
      351  s1239  op44  store          i32:L19  i64:L1  i64:K0=0
      352  s1243  op132 add            i64:L18  i64:L1  i64:K1=1
      353  s1247  op163 assign         i64:L1  i64:L18
      354  s1250  op132 add            i64:L18  i64:L6  i64:K1=1
      355  s1254  op163 assign         i64:L6  i64:L18
      356  s1257  op163 assign         i32:L18  i32:L19
      357  s1260  op22  br_if          i32:L19  i32:K115=349  i32:K232=358
      358  s1264  op132 add            i64:L18  i64:L0  i64:K3=1392
      359  s1268  op163 assign         i64:L10  i64:L18
      360  s1271  op37  br             i32:K117=361
      361  s1273  op163 assign         i64:L1  i64:L10
      362  s1276  op132 add            i64:L18  i64:L10  i64:K1=1
      363  s1280  op163 assign         i64:L10  i64:L18
      364  s1283  op204 load           i32:L18  i64:L1  i64:K0=0
      365  s1287  op22  br_if          i32:L18  i32:K117=361  i32:K113=204
      366  s1291  op204 load           i32:L18  i64:L1  i64:K0=0
      367  s1295  op55                 i32:L18  i32:K230=117  i32*:K26=193  i32*:K18=368
      368  s1300  op204 load           i32:L18  i64:L10  i64:K2=2
      369  s1304  op55                 i32:L18  i32:K225=115  i32*:K26=193  i32*:K224=370
      370  s1309  op204 load           i32:L18  i64:L10  i64:K11=3
      371  s1313  op55                 i32:L18  i32:K86=114  i32*:K26=193  i32*:K223=372
      372  s1318  op204 load           i32:L18  i64:L10  i64:K4=4
      373  s1322  op55                 i32:L18  i32:K31=47  i32*:K26=193  i32*:K222=374
      374  s1327  op204 load           i32:L18  i64:L10  i64:K12=5
      375  s1331  op55                 i32:L18  i32:K221=108  i32*:K26=193  i32*:K125=376
      376  s1336  op204 load           i32:L18  i64:L10  i64:K9=6
      377  s1340  op55                 i32:L18  i32:K88=105  i32*:K26=193  i32*:K220=378
      378  s1345  op204 load           i32:L18  i64:L10  i64:K10=7
      379  s1349  op55                 i32:L18  i32:K215=98  i32*:K26=193  i32*:K28=189
      380  s1354  op163 assign         i32:L11  i32:K0=0
      381  s1357  op204 load           i32:L18  i64:L0  i64:K3=1392
      382  s1361  op22  br_if          i32:L18  i32:K213=383  i32:K62=175
      383  s1365  op132 add            i64:L18  i64:L0  i64:K3=1392
      384  s1369  op163 assign         i64:L1  i64:L18
      385  s1372  op37  br             i32:K129=386
      386  s1374  op132 add            i32:L18  i32:L11  i32:K1=1
      387  s1378  op163 assign         i32:L11  i32:L18
      388  s1381  op204 load           i32:L18  i64:L1  i64:K1=1
      389  s1385  op163 assign         i32:L3  i32:L18
      390  s1388  op132 add            i64:L18  i64:L1  i64:K1=1
      391  s1392  op163 assign         i64:L1  i64:L18
      392  s1395  op163 assign         i32:L18  i32:L3
      393  s1398  op22  br_if          i32:L3  i32:K129=386  i32:K62=175
      394  s1402  op163 assign         i32:L18  i32:L3
      395  s1405  op55                 i32:L3  i32:K4=4  i32*:K33=496  i32*:K211=498
      396  s1410  op235 global.get     i64:L18  i32:K1=1
      397  s1413  op163 assign         i64:L10  i64:L18
      398  s1416  op163 assign         i32:L3  i32:K0=0
      399  s1419  op4   call           i64:L18  i32:K1=1  i32:K0=0
      400  s1422  op163 assign         i64:L1  i64:L18
      401  s1425  op132 add            i64:L18  i64:L10  i64:K132=216
      402  s1429  op4   call           i64:L19  i32:K56=9  i64:K0=0
      403  s1432  op180                i64:L19  i64:L18  i64:K0=0
      404  s1436  op132 add            i64:L18  i64:L0  i64:K5=880
      405  s1440  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      406  s1443  op132 add            i64:L18  i64:L0  i64:K13=2416
      407  s1447  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      408  s1450  op142                i32:L18  i64:L1  i64:K14=16
      409  s1454  op163 assign         i32:L11  i32:L18
      410  s1457  op22  br_if          i32:L18  i32:K207=428  i32:K135=411
      411  s1461  op163 assign         i32:L3  i32:K0=0
      412  s1464  op132 add            i64:L18  i64:L0  i64:K3=1392
      413  s1468  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K15=512
      414  s1471  op132 add            i64:L18  i64:L0  i64:K206=64
      415  s1475  op132 add            i64:L19  i64:L0  i64:K13=2416
      416  s1479  op180                i64:L19  i64:L18  i64:K0=0
      417  s1483  op98                 i32:L11  i64:L0  i64:K19=48
      418  s1487  op235 global.get     i64:L18  i32:K1=1
      419  s1490  op163 assign         i64:L1  i64:L18
      420  s1493  op132 add            i64:L19  i64:L0  i64:K5=880
      421  s1497  op180                i64:L19  i64:L0  i64:K116=56
      422  s1501  op132 add            i64:L18  i64:L0  i64:K3=1392
      423  s1505  op132 add            i64:L19  i64:L1  i64:K203=42
      424  s1509  op132 add            i64:L20  i64:L0  i64:K19=48
      425  s1513  op4   call           i32:L18  i32:K7=15  i64:L18  i64:K15=512  i64:L19  i64:L20
      426  s1516  op204 load           i32:L18  i64:L0  i64:K3=1392
      427  s1520  op22  br_if          i32:L18  i32:K202=485  i32:K140=477
      428  s1524  op132 add            i64:L18  i64:L1  i64:K17=32
      429  s1528  op163 assign         i64:L4  i64:L18
      430  s1531  op163 assign         i32:L2  i32:K0=0
      431  s1534  op37  br             i32:K142=432
      432  s1536  op142                i32:L18  i64:L4  i64:K0=0
      433  s1540  op163 assign         i32:L7  i32:L18
      434  s1543  op152                i32:L18  i32:K34=12  i32*:K143=442  i32*:K198=451
      435  s1548  op142                i64:L19  i64:L4  i64:K4=4
      436  s1552  op132 add            i64:L18  i64:L4  i64:L19
      437  s1556  op163 assign         i64:L4  i64:L18
      438  s1559  op132 add            i32:L18  i32:L2  i32:K1=1
      439  s1563  op163 assign         i32:L2  i32:L18
      440  s1566  op163 assign         i32:L19  i32:L11
      441  s1569  op55                 i32:L18  i32:L11  i32*:K142=432  i32*:K135=411
      442  s1574  op132 add            i32:L18  i32:L3  i32:K1=1
      443  s1578  op163 assign         i32:L7  i32:L18
      444  s1581  op142                i64:L19  i64:L4  i64:K16=8
      445  s1585  op132 add            i64:L18  i64:L4  i64:L19
      446  s1589  op163 assign         i64:L1  i64:L18
      447  s1592  op132 add            i64:L18  i64:L0  i64:K13=2416
      448  s1596  op163 assign         i64:L10  i64:L18
      449  s1599  op163 assign         i32:L18  i32:L3
      450  s1602  op22  br_if          i32:L3  i32:K145=468  i32:K196=456
      451  s1606  op163 assign         i32:L18  i32:L7
      452  s1609  op55                 i32:L7  i32:K194=2147483672  i32*:K148=435  i32*:K143=442
      453  s1614  op163 assign         i32:L18  i32:L7
      454  s1617  op163 assign         i32:L3  i32:L7
      455  s1620  op37  br             i32:K148=435
      456  s1622  op132 add            i64:L18  i64:L0  i64:K5=880
      457  s1626  op163 assign         i64:L10  i64:L18
      458  s1629  op37  br             i32:K149=459
      459  s1631  op204 load           i32:L19  i64:L1  i64:K0=0
      460  s1635  op163 assign         i32:L3  i32:L19
      461  s1638  op44  store          i32:L19  i64:L10  i64:K0=0
      462  s1642  op132 add            i64:L18  i64:L10  i64:K1=1
      463  s1646  op163 assign         i64:L10  i64:L18
      464  s1649  op132 add            i64:L18  i64:L1  i64:K1=1
      465  s1653  op163 assign         i64:L1  i64:L18
      466  s1656  op163 assign         i32:L18  i32:L19
      467  s1659  op22  br_if          i32:L19  i32:K149=459  i32:K150=453
      468  s1663  op204 load           i32:L19  i64:L1  i64:K0=0
      469  s1667  op163 assign         i32:L3  i32:L19
      470  s1670  op44  store          i32:L19  i64:L10  i64:K0=0
      471  s1674  op132 add            i64:L18  i64:L10  i64:K1=1
      472  s1678  op163 assign         i64:L10  i64:L18
      473  s1681  op132 add            i64:L18  i64:L1  i64:K1=1
      474  s1685  op163 assign         i64:L1  i64:L18
      475  s1688  op163 assign         i32:L18  i32:L19
      476  s1691  op22  br_if          i32:L19  i32:K145=468  i32:K150=453
      477  s1695  op132 add            i64:L18  i64:L0  i64:K3=1392
      478  s1699  op163 assign         i32:L19  i32:L3
      479  s1702  op4   call           void:-  i32:K0=0  i32:K193=2003  i32:K152=2501020  i64:L18  i32:L3
      480  s1705  op235 global.get     i64:L18  i32:K1=1
      481  s1708  op132 add            i64:L18  i64:L18  i64:K36=208
      482  s1712  op142                i32:L18  i64:L18  i64:K0=0
      483  s1716  op163 assign         i32:L3  i32:L18
      484  s1719  op37  br             i32:K119=394
      485  s1721  op132 add            i64:L18  i64:L0  i64:K3=1392
      486  s1725  op163 assign         i64:L1  i64:L18
      487  s1728  op37  br             i32:K66=488
      488  s1730  op132 add            i32:L18  i32:L3  i32:K1=1
      489  s1734  op163 assign         i32:L3  i32:L18
      490  s1737  op204 load           i32:L18  i64:L1  i64:K1=1
      491  s1741  op163 assign         i32:L2  i32:L18
      492  s1744  op132 add            i64:L18  i64:L1  i64:K1=1
      493  s1748  op163 assign         i64:L1  i64:L18
      494  s1751  op163 assign         i32:L18  i32:L2
      495  s1754  op22  br_if          i32:L2  i32:K66=488  i32:K140=477
      496  s1758  op163 assign         i32:L18  i32:L3
      497  s1761  op55                 i32:L3  i32:K12=5  i32*:K155=636  i32*:K305=639
      498  s1766  op132 add            i64:L18  i64:L0  i64:K5=880
      499  s1770  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      500  s1773  op132 add            i64:L18  i64:L0  i64:K5=880
      501  s1777  op4   call           i32:L18  i32:K9=6  i64:L18  i32:K30=200
      502  s1780  op132 add            i64:L18  i64:L0  i64:K13=2416
      503  s1784  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      504  s1787  op132 add            i64:L18  i64:L0  i64:K13=2416
      505  s1791  op4   call           i32:L18  i32:K12=5  i64:L18  i32:K30=200
      506  s1794  op132 add            i64:L18  i64:L0  i64:K20=624
      507  s1798  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      508  s1801  op132 add            i64:L18  i64:L0  i64:K20=624
      509  s1805  op4   call           i32:L18  i32:K4=4  i64:L18  i32:K30=200
      510  s1808  op132 add            i64:L18  i64:L0  i64:K18=368
      511  s1812  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      512  s1815  op132 add            i64:L18  i64:L0  i64:K20=624
      513  s1819  op163 assign         i64:L1  i64:L18
      514  s1822  op132 add            i64:L18  i64:L0  i64:K18=368
      515  s1826  op163 assign         i64:L4  i64:L18
      516  s1829  op163 assign         i64:L10  i64:L18
      517  s1832  op37  br             i32:K157=518
      518  s1834  op204 load           i32:L19  i64:L1  i64:K0=0
      519  s1838  op163 assign         i32:L3  i32:L19
      520  s1841  op44  store          i32:L19  i64:L10  i64:K0=0
      521  s1845  op132 add            i64:L18  i64:L10  i64:K1=1
      522  s1849  op163 assign         i64:L10  i64:L18
      523  s1852  op132 add            i64:L18  i64:L1  i64:K1=1
      524  s1856  op163 assign         i64:L1  i64:L18
      525  s1859  op163 assign         i32:L18  i32:L19
      526  s1862  op22  br_if          i32:L19  i32:K157=518  i32:K158=527
      527  s1866  op163 assign         i64:L1  i64:L4
      528  s1869  op132 add            i64:L18  i64:L4  i64:K1=1
      529  s1873  op163 assign         i64:L4  i64:L18
      530  s1876  op204 load           i32:L18  i64:L1  i64:K0=0
      531  s1880  op22  br_if          i32:L18  i32:K158=527  i32:K189=532
      532  s1884  op235 global.get     i64:L19  i32:K1=1
      533  s1887  op132 add            i64:L19  i64:L19  i64:K52=33
      534  s1891  op163 assign         i64:L10  i64:L19
      535  s1894  op150                i64:L19  i64:L19  i64:K0=0
      536  s1898  op180                i64:L19  i64:L1  i64:K0=0
      537  s1902  op132 add            i64:L18  i64:L1  i64:K16=8
      538  s1906  op132 add            i64:L19  i64:L10  i64:K16=8
      539  s1910  op204 load           i32:L19  i64:L19  i64:K0=0
      540  s1914  op44  store          i32:L19  i64:L18  i64:K0=0
      541  s1918  op132 add            i64:L18  i64:L0  i64:K22=112
      542  s1922  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      543  s1925  op132 add            i64:L18  i64:L0  i64:K20=624
      544  s1929  op163 assign         i64:L1  i64:L18
      545  s1932  op132 add            i64:L18  i64:L0  i64:K22=112
      546  s1936  op163 assign         i64:L4  i64:L18
      547  s1939  op163 assign         i64:L10  i64:L18
      548  s1942  op37  br             i32:K160=549
      549  s1944  op204 load           i32:L19  i64:L1  i64:K0=0
      550  s1948  op163 assign         i32:L3  i32:L19
      551  s1951  op44  store          i32:L19  i64:L10  i64:K0=0
      552  s1955  op132 add            i64:L18  i64:L10  i64:K1=1
      553  s1959  op163 assign         i64:L10  i64:L18
      554  s1962  op132 add            i64:L18  i64:L1  i64:K1=1
      555  s1966  op163 assign         i64:L1  i64:L18
      556  s1969  op163 assign         i32:L18  i32:L19
      557  s1972  op22  br_if          i32:L19  i32:K160=549  i32:K161=558
      558  s1976  op163 assign         i64:L1  i64:L4
      559  s1979  op132 add            i64:L18  i64:L4  i64:K1=1
      560  s1983  op163 assign         i64:L4  i64:L18
      561  s1986  op204 load           i32:L18  i64:L1  i64:K0=0
      562  s1990  op22  br_if          i32:L18  i32:K161=558  i32:K187=563
      563  s1994  op235 global.get     i64:L19  i32:K1=1
      564  s1997  op163 assign         i64:L4  i64:L19
      565  s2000  op132 add            i64:L19  i64:L19  i64:K163=57
      566  s2004  op163 assign         i64:L10  i64:L19
      567  s2007  op150                i64:L19  i64:L19  i64:K0=0
      568  s2011  op180                i64:L19  i64:L1  i64:K0=0
      569  s2015  op132 add            i64:L18  i64:L1  i64:K19=48
      570  s2019  op132 add            i64:L19  i64:L10  i64:K19=48
      571  s2023  op142                i32:L19  i64:L19  i64:K0=0
      572  s2027  op98                 i32:L19  i64:L18  i64:K0=0
      573  s2031  op132 add            i64:L18  i64:L1  i64:K59=40
      574  s2035  op132 add            i64:L19  i64:L10  i64:K59=40
      575  s2039  op150                i64:L19  i64:L19  i64:K0=0
      576  s2043  op180                i64:L19  i64:L18  i64:K0=0
      577  s2047  op132 add            i64:L18  i64:L1  i64:K17=32
      578  s2051  op132 add            i64:L19  i64:L10  i64:K17=32
      579  s2055  op150                i64:L19  i64:L19  i64:K0=0
      580  s2059  op180                i64:L19  i64:L18  i64:K0=0
      581  s2063  op132 add            i64:L18  i64:L1  i64:K27=24
      582  s2067  op132 add            i64:L19  i64:L10  i64:K27=24
      583  s2071  op150                i64:L19  i64:L19  i64:K0=0
      584  s2075  op180                i64:L19  i64:L18  i64:K0=0
      585  s2079  op132 add            i64:L18  i64:L1  i64:K14=16
      586  s2083  op132 add            i64:L19  i64:L10  i64:K14=16
      587  s2087  op150                i64:L19  i64:L19  i64:K0=0
      588  s2091  op180                i64:L19  i64:L18  i64:K0=0
      589  s2095  op132 add            i64:L18  i64:L1  i64:K16=8
      590  s2099  op132 add            i64:L19  i64:L10  i64:K16=8
      591  s2103  op150                i64:L19  i64:L19  i64:K0=0
      592  s2107  op180                i64:L19  i64:L18  i64:K0=0
      593  s2111  op132 add            i64:L18  i64:L0  i64:K18=368
      594  s2115  op4   call           i64:L18  i32:K10=7  i64:L18
      595  s2118  op163 assign         i64:L1  i64:L18
      596  s2121  op132 add            i64:L18  i64:L0  i64:K22=112
      597  s2125  op4   call           i64:L18  i32:K10=7  i64:L18
      598  s2128  op163 assign         i64:L10  i64:L18
      599  s2131  op163 assign         i32:L3  i32:K0=0
      600  s2134  op132 add            i64:L18  i64:L0  i64:K3=1392
      601  s2138  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K15=512
      602  s2141  op132 add            i64:L18  i64:L0  i64:K186=36
      603  s2145  op98                 i64:L10  i64:L18  i64:K0=0
      604  s2149  op132 add            i64:L18  i64:L0  i64:K14=16
      605  s2153  op132 add            i64:L18  i64:L18  i64:K14=16
      606  s2157  op98                 i64:L1  i64:L18  i64:K0=0
      607  s2161  op132 add            i64:L19  i64:L0  i64:K13=2416
      608  s2165  op180                i64:L19  i64:L0  i64:K27=24
      609  s2169  op132 add            i64:L19  i64:L0  i64:K5=880
      610  s2173  op180                i64:L19  i64:L0  i64:K14=16
      611  s2177  op132 add            i64:L18  i64:L0  i64:K3=1392
      612  s2181  op132 add            i64:L19  i64:L4  i64:K172=21
      613  s2185  op132 add            i64:L20  i64:L0  i64:K14=16
      614  s2189  op4   call           i32:L18  i32:K7=15  i64:L18  i64:K15=512  i64:L19  i64:L20
      615  s2192  op204 load           i32:L18  i64:L0  i64:K3=1392
      616  s2196  op22  br_if          i32:L18  i32:K185=625  i32:K166=617
      617  s2200  op132 add            i64:L18  i64:L0  i64:K3=1392
      618  s2204  op163 assign         i32:L19  i32:L3
      619  s2207  op4   call           void:-  i32:K0=0  i32:K181=2004  i32:K152=2501020  i64:L18  i32:L3
      620  s2210  op235 global.get     i64:L18  i32:K1=1
      621  s2213  op132 add            i64:L18  i64:L18  i64:K36=208
      622  s2217  op142                i32:L18  i64:L18  i64:K0=0
      623  s2221  op163 assign         i32:L3  i32:L18
      624  s2224  op37  br             i32:K33=496
      625  s2226  op132 add            i64:L18  i64:L0  i64:K3=1392
      626  s2230  op163 assign         i64:L1  i64:L18
      627  s2233  op37  br             i32:K168=628
      628  s2235  op132 add            i32:L18  i32:L3  i32:K1=1
      629  s2239  op163 assign         i32:L3  i32:L18
      630  s2242  op204 load           i32:L18  i64:L1  i64:K1=1
      631  s2246  op163 assign         i32:L2  i32:L18
      632  s2249  op132 add            i64:L18  i64:L1  i64:K1=1
      633  s2253  op163 assign         i64:L1  i64:L18
      634  s2256  op163 assign         i32:L18  i32:L2
      635  s2259  op22  br_if          i32:L2  i32:K168=628  i32:K166=617
      636  s2263  op132 add            i64:L18  i64:L0  i64:K69=2672
      637  s2267  op175                i32:K0=0  i64:L18
      638  s2270  op19  return         void:-
      639  s2272  op163 assign         i32:L2  i32:K0=0
      640  s2275  op132 add            i64:L18  i64:L0  i64:K20=624
      641  s2279  op132 add            i64:L18  i64:L18  i64:K14=16
      642  s2283  op98                 i32:K0=0  i64:L18  i64:K0=0
      643  s2287  op180                i64:K0=0  i64:L0  i64:K180=632
      644  s2291  op180                i64:K0=0  i64:L0  i64:K20=624
      645  s2295  op132 add            i64:L18  i64:L0  i64:K18=368
      646  s2299  op132 add            i64:L18  i64:L18  i64:K14=16
      647  s2303  op98                 i32:K0=0  i64:L18  i64:K0=0
      648  s2307  op180                i64:K0=0  i64:L0  i64:K125=376
      649  s2311  op180                i64:K0=0  i64:L0  i64:K18=368
      650  s2315  op132 add            i64:L18  i64:L0  i64:K22=112
      651  s2319  op132 add            i64:L18  i64:L18  i64:K14=16
      652  s2323  op98                 i32:K0=0  i64:L18  i64:K0=0
      653  s2327  op180                i64:K0=0  i64:L0  i64:K179=120
      654  s2331  op180                i64:K0=0  i64:L0  i64:K22=112
      655  s2335  op163 assign         i32:L7  i32:K9=6
      656  s2338  op235 global.get     i64:L18  i32:K1=1
      657  s2341  op132 add            i64:L18  i64:L18  i64:K144=224
      658  s2345  op142                i32:L18  i64:L18  i64:K0=0
      659  s2349  op163 assign         i32:L13  i32:L18
      660  s2352  op163 assign         i32:L3  i32:L18
      661  s2355  op37  br             i32:K171=662
      662  s2357  op163 assign         i32:L14  i32:L7
      663  s2360  op132 add            i32:L18  i32:L7  i32:K21=4294967295
      664  s2364  op163 assign         i32:L7  i32:L18
      665  s2367  op163 assign         i32:L12  i32:L2
      666  s2370  op132 add            i32:L18  i32:L2  i32:K1=1
      667  s2374  op163 assign         i32:L2  i32:L18
      668  s2377  op106                i32:L18  i32:L3  i32:K7=15
      669  s2381  op163 assign         i32:L11  i32:L18
      670  s2384  op192                i32:L18  i32:L3  i32:K4=4
      671  s2388  op163 assign         i32:L3  i32:L18
      672  s2391  op163 assign         i32:L18  i32:L11
      673  s2394  op22  br_if          i32:L11  i32:K171=662  i32:K176=674
      674  s2398  op65                 i32:L18  i32:K10=7  i32:L12
      675  s2402  op163 assign         i32:L3  i32:L18
      676  s2405  op16                 i32:L19  i32:L18  i32:K0=0
      677  s2409  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      678  s2414  op163 assign         i32:L7  i32:L18
      679  s2417  op132 add            i64:L18  i64:L0  i64:K20=624
      680  s2421  op163 assign         i64:L1  i64:L18
      681  s2424  op163 assign         i32:L18  i32:L12
      682  s2427  op110                i32:L12  i32:K9=6  i32*:K173=683  i32*:K241=693
      683  s2432  op132 add            i32:L18  i32:L7  i32:L2
      684  s2436  op163 assign         i32:L2  i32:L18
      685  s2439  op91                 i32:L18  i32:L18  i32:K1=1
      686  s2443  op163 assign         i32:L11  i32:L18
      687  s2446  op132 add            i32:L18  i32:L7  i32:L12
      688  s2450  op202                i32:L18  i32:L18  i32:K2=2
      689  s2454  op163 assign         i32:L3  i32:L18
      690  s2457  op163 assign         i32:L18  i32:L7
      691  s2460  op65                 i32:L19  i32:K0=0  i32:L12
      692  s2464  op152                i32:L7  i32:L19  i32*:K67=702  i32*:K177=704
      693  s2469  op132 add            i64:L18  i64:L0  i64:K20=624
      694  s2473  op10                 i64:L19  i32:L3
      695  s2476  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K19=48  i64:L19
      696  s2479  op132 add            i64:L18  i64:L0  i64:K20=624
      697  s2483  op10                 i64:L19  i32:L14
      698  s2486  op132 add            i64:L18  i64:L18  i64:L19
      699  s2490  op132 add            i64:L18  i64:L18  i64:K1=1
      700  s2494  op163 assign         i64:L1  i64:L18
      701  s2497  op37  br             i32:K173=683
      702  s2499  op163 assign         i32:L18  i32:L11
      703  s2502  op22  br_if          i32:L11  i32:K178=741  i32:K170=732
      704  s2506  op91                 i32:L18  i32:L2  i32:K65=2147483646
      705  s2510  op163 assign         i32:L7  i32:L18
      706  s2513  op163 assign         i32:L2  i32:K0=0
      707  s2516  op37  br             i32:K167=708
      708  s2518  op235 global.get     i64:L19  i32:K1=1
      709  s2521  op132 add            i64:L19  i64:L19  i64:K35=109
      710  s2525  op163 assign         i64:L10  i64:L19
      711  s2528  op192                i32:L20  i32:L13  i32:L3
      712  s2532  op10                 i64:L20  i32:L20
      713  s2535  op91                 i64:L20  i64:L20  i64:K7=15
      714  s2539  op132 add            i64:L19  i64:L19  i64:L20
      715  s2543  op204 load           i32:L19  i64:L19  i64:K0=0
      716  s2547  op44  store          i32:L19  i64:L1  i64:K0=0
      717  s2551  op132 add            i32:L21  i32:L3  i32:K47=4294967292
      718  s2555  op192                i32:L20  i32:L13  i32:L21
      719  s2559  op10                 i64:L20  i32:L20
      720  s2562  op91                 i64:L20  i64:L20  i64:K7=15
      721  s2566  op132 add            i64:L19  i64:L10  i64:L20
      722  s2570  op204 load           i32:L19  i64:L19  i64:K0=0
      723  s2574  op44  store          i32:L19  i64:L1  i64:K1=1
      724  s2578  op132 add            i32:L18  i32:L3  i32:K48=4294967288
      725  s2582  op163 assign         i32:L3  i32:L18
      726  s2585  op132 add            i64:L18  i64:L1  i64:K2=2
      727  s2589  op163 assign         i64:L1  i64:L18
      728  s2592  op132 add            i32:L18  i32:L2  i32:K2=2
      729  s2596  op163 assign         i32:L2  i32:L18
      730  s2599  op163 assign         i32:L19  i32:L7
      731  s2602  op55                 i32:L18  i32:L7  i32*:K167=708  i32*:K67=702
      732  s2607  op163 assign         i32:L2  i32:K0=0
      733  s2610  op44  store          i32:K0=0  i64:L1  i64:K0=0
      734  s2614  op163 assign         i32:L7  i32:K9=6
      735  s2617  op235 global.get     i64:L18  i32:K1=1
      736  s2620  op132 add            i64:L18  i64:L18  i64:K54=228
      737  s2624  op142                i32:L18  i64:L18  i64:K0=0
      738  s2628  op163 assign         i32:L13  i32:L18
      739  s2631  op163 assign         i32:L3  i32:L18
      740  s2634  op37  br             i32:K165=753
      741  s2636  op235 global.get     i64:L19  i32:K1=1
      742  s2639  op132 add            i64:L19  i64:L19  i64:K35=109
      743  s2643  op163 assign         i32:L21  i32:L3
      744  s2646  op192                i32:L20  i32:L13  i32:L3
      745  s2650  op10                 i64:L20  i32:L20
      746  s2653  op91                 i64:L20  i64:L20  i64:K7=15
      747  s2657  op132 add            i64:L19  i64:L19  i64:L20
      748  s2661  op204 load           i32:L19  i64:L19  i64:K0=0
      749  s2665  op44  store          i32:L19  i64:L1  i64:K0=0
      750  s2669  op132 add            i64:L18  i64:L1  i64:K1=1
      751  s2673  op163 assign         i64:L1  i64:L18
      752  s2676  op37  br             i32:K170=732
      753  s2678  op163 assign         i32:L14  i32:L7
      754  s2681  op132 add            i32:L18  i32:L7  i32:K21=4294967295
      755  s2685  op163 assign         i32:L7  i32:L18
      756  s2688  op163 assign         i32:L12  i32:L2
      757  s2691  op132 add            i32:L18  i32:L2  i32:K1=1
      758  s2695  op163 assign         i32:L2  i32:L18
      759  s2698  op106                i32:L18  i32:L3  i32:K7=15
      760  s2702  op163 assign         i32:L11  i32:L18
      761  s2705  op192                i32:L18  i32:L3  i32:K4=4
      762  s2709  op163 assign         i32:L3  i32:L18
      763  s2712  op163 assign         i32:L18  i32:L11
      764  s2715  op22  br_if          i32:L11  i32:K165=753  i32:K174=765
      765  s2719  op65                 i32:L18  i32:K10=7  i32:L12
      766  s2723  op163 assign         i32:L3  i32:L18
      767  s2726  op16                 i32:L19  i32:L18  i32:K0=0
      768  s2730  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      769  s2735  op163 assign         i32:L7  i32:L18
      770  s2738  op132 add            i64:L18  i64:L0  i64:K18=368
      771  s2742  op163 assign         i64:L1  i64:L18
      772  s2745  op163 assign         i32:L18  i32:L12
      773  s2748  op110                i32:L12  i32:K9=6  i32*:K164=774  i32*:K188=784
      774  s2753  op132 add            i32:L18  i32:L7  i32:L2
      775  s2757  op163 assign         i32:L2  i32:L18
      776  s2760  op91                 i32:L18  i32:L18  i32:K1=1
      777  s2764  op163 assign         i32:L11  i32:L18
      778  s2767  op132 add            i32:L18  i32:L7  i32:L12
      779  s2771  op202                i32:L18  i32:L18  i32:K2=2
      780  s2775  op163 assign         i32:L3  i32:L18
      781  s2778  op163 assign         i32:L18  i32:L7
      782  s2781  op65                 i32:L19  i32:K0=0  i32:L12
      783  s2785  op152                i32:L7  i32:L19  i32*:K159=793  i32*:K190=795
      784  s2790  op132 add            i64:L18  i64:L0  i64:K18=368
      785  s2794  op10                 i64:L19  i32:L3
      786  s2797  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K19=48  i64:L19
      787  s2800  op132 add            i64:L18  i64:L0  i64:K18=368
      788  s2804  op10                 i64:L19  i32:L14
      789  s2807  op132 add            i64:L18  i64:L18  i64:L19
      790  s2811  op132 add            i64:L18  i64:L18  i64:K1=1
      791  s2815  op163 assign         i64:L1  i64:L18
      792  s2818  op37  br             i32:K164=774
      793  s2820  op163 assign         i32:L18  i32:L11
      794  s2823  op22  br_if          i32:L11  i32:K191=832  i32:K156=823
      795  s2827  op91                 i32:L18  i32:L2  i32:K65=2147483646
      796  s2831  op163 assign         i32:L7  i32:L18
      797  s2834  op163 assign         i32:L2  i32:K0=0
      798  s2837  op37  br             i32:K151=799
      799  s2839  op235 global.get     i64:L19  i32:K1=1
      800  s2842  op132 add            i64:L19  i64:L19  i64:K35=109
      801  s2846  op163 assign         i64:L10  i64:L19
      802  s2849  op192                i32:L20  i32:L13  i32:L3
      803  s2853  op10                 i64:L20  i32:L20
      804  s2856  op91                 i64:L20  i64:L20  i64:K7=15
      805  s2860  op132 add            i64:L19  i64:L19  i64:L20
      806  s2864  op204 load           i32:L19  i64:L19  i64:K0=0
      807  s2868  op44  store          i32:L19  i64:L1  i64:K0=0
      808  s2872  op132 add            i32:L21  i32:L3  i32:K47=4294967292
      809  s2876  op192                i32:L20  i32:L13  i32:L21
      810  s2880  op10                 i64:L20  i32:L20
      811  s2883  op91                 i64:L20  i64:L20  i64:K7=15
      812  s2887  op132 add            i64:L19  i64:L10  i64:L20
      813  s2891  op204 load           i32:L19  i64:L19  i64:K0=0
      814  s2895  op44  store          i32:L19  i64:L1  i64:K1=1
      815  s2899  op132 add            i32:L18  i32:L3  i32:K48=4294967288
      816  s2903  op163 assign         i32:L3  i32:L18
      817  s2906  op132 add            i64:L18  i64:L1  i64:K2=2
      818  s2910  op163 assign         i64:L1  i64:L18
      819  s2913  op132 add            i32:L18  i32:L2  i32:K2=2
      820  s2917  op163 assign         i32:L2  i32:L18
      821  s2920  op163 assign         i32:L19  i32:L7
      822  s2923  op55                 i32:L18  i32:L7  i32*:K151=799  i32*:K159=793
      823  s2928  op163 assign         i32:L2  i32:K0=0
      824  s2931  op44  store          i32:K0=0  i64:L1  i64:K0=0
      825  s2935  op163 assign         i32:L7  i32:K9=6
      826  s2938  op235 global.get     i64:L18  i32:K1=1
      827  s2941  op132 add            i64:L18  i64:L18  i64:K132=216
      828  s2945  op142                i32:L18  i64:L18  i64:K0=0
      829  s2949  op163 assign         i32:L13  i32:L18
      830  s2952  op163 assign         i32:L3  i32:L18
      831  s2955  op37  br             i32:K147=844
      832  s2957  op235 global.get     i64:L19  i32:K1=1
      833  s2960  op132 add            i64:L19  i64:L19  i64:K35=109
      834  s2964  op163 assign         i32:L21  i32:L3
      835  s2967  op192                i32:L20  i32:L13  i32:L3
      836  s2971  op10                 i64:L20  i32:L20
      837  s2974  op91                 i64:L20  i64:L20  i64:K7=15
      838  s2978  op132 add            i64:L19  i64:L19  i64:L20
      839  s2982  op204 load           i32:L19  i64:L19  i64:K0=0
      840  s2986  op44  store          i32:L19  i64:L1  i64:K0=0
      841  s2990  op132 add            i64:L18  i64:L1  i64:K1=1
      842  s2994  op163 assign         i64:L1  i64:L18
      843  s2997  op37  br             i32:K156=823
      844  s2999  op163 assign         i32:L14  i32:L7
      845  s3002  op132 add            i32:L18  i32:L7  i32:K21=4294967295
      846  s3006  op163 assign         i32:L7  i32:L18
      847  s3009  op163 assign         i32:L12  i32:L2
      848  s3012  op132 add            i32:L18  i32:L2  i32:K1=1
      849  s3016  op163 assign         i32:L2  i32:L18
      850  s3019  op106                i32:L18  i32:L3  i32:K7=15
      851  s3023  op163 assign         i32:L11  i32:L18
      852  s3026  op192                i32:L18  i32:L3  i32:K4=4
      853  s3030  op163 assign         i32:L3  i32:L18
      854  s3033  op163 assign         i32:L18  i32:L11
      855  s3036  op22  br_if          i32:L11  i32:K147=844  i32:K195=856
      856  s3040  op65                 i32:L18  i32:K10=7  i32:L12
      857  s3044  op163 assign         i32:L3  i32:L18
      858  s3047  op16                 i32:L19  i32:L18  i32:K0=0
      859  s3051  op70                 i32:L18  i32:L19  i32:L18  i32:K0=0
      860  s3056  op163 assign         i32:L7  i32:L18
      861  s3059  op132 add            i64:L18  i64:L0  i64:K22=112
      862  s3063  op163 assign         i64:L1  i64:L18
      863  s3066  op163 assign         i32:L18  i32:L12
      864  s3069  op110                i32:L12  i32:K9=6  i32*:K146=865  i32*:K197=875
      865  s3074  op132 add            i32:L18  i32:L7  i32:L2
      866  s3078  op163 assign         i32:L2  i32:L18
      867  s3081  op91                 i32:L18  i32:L18  i32:K1=1
      868  s3085  op163 assign         i32:L11  i32:L18
      869  s3088  op132 add            i32:L18  i32:L7  i32:L12
      870  s3092  op202                i32:L18  i32:L18  i32:K2=2
      871  s3096  op163 assign         i32:L3  i32:L18
      872  s3099  op163 assign         i32:L18  i32:L7
      873  s3102  op65                 i32:L19  i32:K0=0  i32:L12
      874  s3106  op152                i32:L7  i32:L19  i32*:K55=884  i32*:K199=886
      875  s3111  op132 add            i64:L18  i64:L0  i64:K22=112
      876  s3115  op10                 i64:L19  i32:L3
      877  s3118  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K19=48  i64:L19
      878  s3121  op132 add            i64:L18  i64:L0  i64:K22=112
      879  s3125  op10                 i64:L19  i32:L14
      880  s3128  op132 add            i64:L18  i64:L18  i64:L19
      881  s3132  op132 add            i64:L18  i64:L18  i64:K1=1
      882  s3136  op163 assign         i64:L1  i64:L18
      883  s3139  op37  br             i32:K146=865
      884  s3141  op163 assign         i32:L18  i32:L11
      885  s3144  op22  br_if          i32:L11  i32:K200=923  i32:K141=914
      886  s3148  op91                 i32:L18  i32:L2  i32:K65=2147483646
      887  s3152  op163 assign         i32:L7  i32:L18
      888  s3155  op163 assign         i32:L2  i32:K0=0
      889  s3158  op37  br             i32:K139=890
      890  s3160  op235 global.get     i64:L19  i32:K1=1
      891  s3163  op132 add            i64:L19  i64:L19  i64:K35=109
      892  s3167  op163 assign         i64:L10  i64:L19
      893  s3170  op192                i32:L20  i32:L13  i32:L3
      894  s3174  op10                 i64:L20  i32:L20
      895  s3177  op91                 i64:L20  i64:L20  i64:K7=15
      896  s3181  op132 add            i64:L19  i64:L19  i64:L20
      897  s3185  op204 load           i32:L19  i64:L19  i64:K0=0
      898  s3189  op44  store          i32:L19  i64:L1  i64:K0=0
      899  s3193  op132 add            i32:L21  i32:L3  i32:K47=4294967292
      900  s3197  op192                i32:L20  i32:L13  i32:L21
      901  s3201  op10                 i64:L20  i32:L20
      902  s3204  op91                 i64:L20  i64:L20  i64:K7=15
      903  s3208  op132 add            i64:L19  i64:L10  i64:L20
      904  s3212  op204 load           i32:L19  i64:L19  i64:K0=0
      905  s3216  op44  store          i32:L19  i64:L1  i64:K1=1
      906  s3220  op132 add            i32:L18  i32:L3  i32:K48=4294967288
      907  s3224  op163 assign         i32:L3  i32:L18
      908  s3227  op132 add            i64:L18  i64:L1  i64:K2=2
      909  s3231  op163 assign         i64:L1  i64:L18
      910  s3234  op132 add            i32:L18  i32:L2  i32:K2=2
      911  s3238  op163 assign         i32:L2  i32:L18
      912  s3241  op163 assign         i32:L19  i32:L7
      913  s3244  op55                 i32:L18  i32:L7  i32*:K139=890  i32*:K55=884
      914  s3249  op44  store          i32:K0=0  i64:L1  i64:K0=0
      915  s3253  op132 add            i64:L18  i64:L0  i64:K13=2416
      916  s3257  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K24=256
      917  s3260  op132 add            i64:L18  i64:L0  i64:K20=624
      918  s3264  op163 assign         i64:L1  i64:L18
      919  s3267  op132 add            i64:L18  i64:L0  i64:K13=2416
      920  s3271  op163 assign         i64:L4  i64:L18
      921  s3274  op163 assign         i64:L10  i64:L18
      922  s3277  op37  br             i32:K138=935
      923  s3279  op235 global.get     i64:L19  i32:K1=1
      924  s3282  op132 add            i64:L19  i64:L19  i64:K35=109
      925  s3286  op163 assign         i32:L21  i32:L3
      926  s3289  op192                i32:L20  i32:L13  i32:L3
      927  s3293  op10                 i64:L20  i32:L20
      928  s3296  op91                 i64:L20  i64:L20  i64:K7=15
      929  s3300  op132 add            i64:L19  i64:L19  i64:L20
      930  s3304  op204 load           i32:L19  i64:L19  i64:K0=0
      931  s3308  op44  store          i32:L19  i64:L1  i64:K0=0
      932  s3312  op132 add            i64:L18  i64:L1  i64:K1=1
      933  s3316  op163 assign         i64:L1  i64:L18
      934  s3319  op37  br             i32:K141=914
      935  s3321  op204 load           i32:L19  i64:L1  i64:K0=0
      936  s3325  op163 assign         i32:L3  i32:L19
      937  s3328  op44  store          i32:L19  i64:L10  i64:K0=0
      938  s3332  op132 add            i64:L18  i64:L10  i64:K1=1
      939  s3336  op163 assign         i64:L10  i64:L18
      940  s3339  op132 add            i64:L18  i64:L1  i64:K1=1
      941  s3343  op163 assign         i64:L1  i64:L18
      942  s3346  op163 assign         i32:L18  i32:L19
      943  s3349  op22  br_if          i32:L19  i32:K138=935  i32:K137=944
      944  s3353  op163 assign         i64:L1  i64:L4
      945  s3356  op132 add            i64:L18  i64:L4  i64:K1=1
      946  s3360  op163 assign         i64:L4  i64:L18
      947  s3363  op204 load           i32:L18  i64:L1  i64:K0=0
      948  s3367  op22  br_if          i32:L18  i32:K137=944  i32:K205=949
      949  s3371  op235 global.get     i64:L19  i32:K1=1
      950  s3374  op132 add            i64:L19  i64:L19  i64:K136=51
      951  s3378  op163 assign         i64:L10  i64:L19
      952  s3381  op142                i32:L19  i64:L19  i64:K0=0
      953  s3385  op98                 i32:L19  i64:L1  i64:K0=0
      954  s3389  op132 add            i64:L18  i64:L1  i64:K4=4
      955  s3393  op132 add            i64:L19  i64:L10  i64:K4=4
      956  s3397  op172                i32:L19  i64:L19  i64:K0=0
      957  s3401  op195                i32:L19  i64:L18  i64:K0=0
      958  s3405  op132 add            i64:L18  i64:L0  i64:K13=2416
      959  s3409  op163 assign         i64:L10  i64:L18
      960  s3412  op37  br             i32:K134=961
      961  s3414  op163 assign         i64:L1  i64:L10
      962  s3417  op132 add            i64:L18  i64:L10  i64:K1=1
      963  s3421  op163 assign         i64:L10  i64:L18
      964  s3424  op204 load           i32:L18  i64:L1  i64:K0=0
      965  s3428  op22  br_if          i32:L18  i32:K134=961  i32:K208=966
      966  s3432  op132 add            i64:L18  i64:L0  i64:K18=368
      967  s3436  op163 assign         i64:L10  i64:L18
      968  s3439  op37  br             i32:K133=969
      969  s3441  op204 load           i32:L19  i64:L10  i64:K0=0
      970  s3445  op163 assign         i32:L3  i32:L19
      971  s3448  op44  store          i32:L19  i64:L1  i64:K0=0
      972  s3452  op132 add            i64:L18  i64:L1  i64:K1=1
      973  s3456  op163 assign         i64:L1  i64:L18
      974  s3459  op132 add            i64:L18  i64:L10  i64:K1=1
      975  s3463  op163 assign         i64:L10  i64:L18
      976  s3466  op163 assign         i32:L18  i32:L19
      977  s3469  op22  br_if          i32:L19  i32:K133=969  i32:K210=978
      978  s3473  op132 add            i64:L18  i64:L0  i64:K13=2416
      979  s3477  op163 assign         i64:L10  i64:L18
      980  s3480  op37  br             i32:K131=981
      981  s3482  op163 assign         i64:L1  i64:L10
      982  s3485  op132 add            i64:L18  i64:L10  i64:K1=1
      983  s3489  op163 assign         i64:L10  i64:L18
      984  s3492  op204 load           i32:L18  i64:L1  i64:K0=0
      985  s3496  op22  br_if          i32:L18  i32:K131=981  i32:K212=986
      986  s3500  op235 global.get     i64:L19  i32:K1=1
      987  s3503  op132 add            i64:L19  i64:L19  i64:K136=51
      988  s3507  op163 assign         i64:L10  i64:L19
      989  s3510  op142                i32:L19  i64:L19  i64:K0=0
      990  s3514  op98                 i32:L19  i64:L1  i64:K0=0
      991  s3518  op132 add            i64:L18  i64:L1  i64:K4=4
      992  s3522  op132 add            i64:L19  i64:L10  i64:K4=4
      993  s3526  op172                i32:L19  i64:L19  i64:K0=0
      994  s3530  op195                i32:L19  i64:L18  i64:K0=0
      995  s3534  op132 add            i64:L18  i64:L0  i64:K13=2416
      996  s3538  op163 assign         i64:L10  i64:L18
      997  s3541  op37  br             i32:K128=998
      998  s3543  op163 assign         i64:L1  i64:L10
      999  s3546  op132 add            i64:L18  i64:L10  i64:K1=1
     1000  s3550  op163 assign         i64:L10  i64:L18
     1001  s3553  op204 load           i32:L18  i64:L1  i64:K0=0
     1002  s3557  op22  br_if          i32:L18  i32:K128=998  i32:K214=1003
     1003  s3561  op132 add            i64:L18  i64:L0  i64:K22=112
     1004  s3565  op163 assign         i64:L10  i64:L18
     1005  s3568  op37  br             i32:K127=1006
     1006  s3570  op204 load           i32:L19  i64:L10  i64:K0=0
     1007  s3574  op163 assign         i32:L3  i32:L19
     1008  s3577  op44  store          i32:L19  i64:L1  i64:K0=0
     1009  s3581  op132 add            i64:L18  i64:L1  i64:K1=1
     1010  s3585  op163 assign         i64:L1  i64:L18
     1011  s3588  op132 add            i64:L18  i64:L10  i64:K1=1
     1012  s3592  op163 assign         i64:L10  i64:L18
     1013  s3595  op163 assign         i32:L18  i32:L19
     1014  s3598  op22  br_if          i32:L19  i32:K127=1006  i32:K216=1015
     1015  s3602  op163 assign         i64:L1  i64:K0=0
     1016  s3605  op4   call           i64:L18  i32:K56=9  i64:K0=0
     1017  s3608  op201                i32:L18  i64:L18
     1018  s3611  op4   call           void:-  i32:K32=14  i32:L18
     1019  s3614  op235 global.get     i64:L18  i32:K1=1
     1020  s3617  op163 assign         i64:L10  i64:L18
     1021  s3620  op132 add            i64:L18  i64:L0  i64:K13=2416
     1022  s3624  op4   call           i64:L18  i32:K37=10  i64:L18
     1023  s3627  op163 assign         i64:L9  i64:L18
     1024  s3630  op201                i32:L18  i64:L18
     1025  s3633  op163 assign         i32:L15  i32:L18
     1026  s3636  op132 add            i32:L18  i32:L18  i32:K14=16
     1027  s3640  op163 assign         i32:L16  i32:L18
     1028  s3643  op83                 i64:L18  i32:L18
     1029  s3646  op4   call           i64:L18  i32:K34=12  i64:L18
     1030  s3649  op163 assign         i64:L8  i64:L18
     1031  s3652  op132 add            i64:L18  i64:L10  i64:K60=240
     1032  s3656  op4   call           i64:L18  i32:K37=10  i64:L18
     1033  s3659  op163 assign         i64:L10  i64:L18
     1034  s3662  op201                i32:L18  i64:L18
     1035  s3665  op59                 i32:L18  i32:K1=1  i32*:K218=1036  i32*:K219=1044
     1036  s3670  op91                 i64:L18  i64:L10  i64:K21=4294967295
     1037  s3674  op163 assign         i64:L4  i64:L18
     1038  s3677  op163 assign         i32:L7  i32:K126=3144134277
     1039  s3680  op163 assign         i32:L2  i32:K124=1779033703
     1040  s3683  op163 assign         i32:L12  i32:K123=1013904242
     1041  s3686  op163 assign         i32:L13  i32:K122=2773480762
     1042  s3689  op163 assign         i64:L10  i64:K0=0
     1043  s3692  op37  br             i32:K121=1049
     1044  s3694  op163 assign         i32:L7  i32:K126=3144134277
     1045  s3697  op163 assign         i32:L2  i32:K124=1779033703
     1046  s3700  op163 assign         i32:L12  i32:K123=1013904242
     1047  s3703  op163 assign         i32:L13  i32:K122=2773480762
     1048  s3706  op37  br             i32:K64=1086
     1049  s3708  op235 global.get     i64:L18  i32:K1=1
     1050  s3711  op132 add            i64:L18  i64:L18  i64:K60=240
     1051  s3715  op163 assign         i64:L19  i64:L10
     1052  s3718  op132 add            i64:L18  i64:L18  i64:L10
     1053  s3722  op3                  i32:L18  i64:L18  i64:K0=0
     1054  s3726  op163 assign         i32:L3  i32:L18
     1055  s3729  op91                 i64:L18  i64:L10  i64:K11=3
     1056  s3733  op201                i32:L18  i64:L18
     1057  s3736  op178                i32:L18  i32:K11=3  i32:K226=1080  i32:K227=1074  i32:K228=1068  i32:K229=1062
     1058  s3739  op132 add            i64:L18  i64:L10  i64:K1=1
     1059  s3743  op163 assign         i64:L10  i64:L18
     1060  s3746  op163 assign         i64:L19  i64:L4
     1061  s3749  op55                 i64:L18  i64:L4  i32*:K121=1049  i32*:K64=1086
     1062  s3754  op136                i32:L18  i32:L13  i32:K12=5
     1063  s3758  op163 assign         i32:L19  i32:L3
     1064  s3761  op21                 i32:L18  i32:L18  i32:L3
     1065  s3765  op132 add            i32:L18  i32:L18  i32:K41=2654435769
     1066  s3769  op163 assign         i32:L13  i32:L18
     1067  s3772  op37  br             i32:K42=1058
     1068  s3774  op136                i32:L18  i32:L12  i32:K12=5
     1069  s3778  op163 assign         i32:L19  i32:L3
     1070  s3781  op21                 i32:L18  i32:L18  i32:L3
     1071  s3785  op132 add            i32:L18  i32:L18  i32:K41=2654435769
     1072  s3789  op163 assign         i32:L12  i32:L18
     1073  s3792  op37  br             i32:K42=1058
     1074  s3794  op136                i32:L18  i32:L7  i32:K12=5
     1075  s3798  op163 assign         i32:L19  i32:L3
     1076  s3801  op21                 i32:L18  i32:L18  i32:L3
     1077  s3805  op132 add            i32:L18  i32:L18  i32:K41=2654435769
     1078  s3809  op163 assign         i32:L7  i32:L18
     1079  s3812  op37  br             i32:K42=1058
     1080  s3814  op136                i32:L18  i32:L2  i32:K12=5
     1081  s3818  op163 assign         i32:L19  i32:L3
     1082  s3821  op21                 i32:L18  i32:L18  i32:L3
     1083  s3825  op132 add            i32:L18  i32:L18  i32:K41=2654435769
     1084  s3829  op163 assign         i32:L2  i32:L18
     1085  s3832  op37  br             i32:K42=1058
     1086  s3834  op132 add            i64:L18  i64:L0  i64:K3=1392
     1087  s3838  op132 add            i64:L18  i64:L18  i64:L1
     1088  s3842  op201                i32:L20  i64:L1
     1089  s3845  op91                 i32:L20  i32:L20  i32:K11=3
     1090  s3849  op163 assign         i32:L3  i32:L20
     1091  s3852  op224                i32:L20  i32:L20  i32:K1=1
     1092  s3856  op70                 i32:L19  i32:L20  i32:L7  i32:K0=0
     1093  s3861  op70                 i32:L20  i32:L3  i32:K0=0  i32:L2
     1094  s3866  op21                 i32:L19  i32:L19  i32:L20
     1095  s3870  op224                i32:L21  i32:L3  i32:K2=2
     1096  s3874  op70                 i32:L20  i32:L21  i32:L12  i32:K0=0
     1097  s3879  op21                 i32:L19  i32:L19  i32:L20
     1098  s3883  op21                 i32:L20  i32:L2  i32:L7
     1099  s3887  op21                 i32:L20  i32:L20  i32:L12
     1100  s3891  op21                 i32:L20  i32:L20  i32:L13
     1101  s3895  op136                i32:L20  i32:L20  i32:K38=13
     1102  s3899  op132 add            i32:L20  i32:L20  i32:K233=2246822519
     1103  s3903  op21                 i32:L19  i32:L19  i32:L20
     1104  s3907  op163 assign         i32:L11  i32:L19
     1105  s3910  op21                 i32:L19  i32:L19  i32:L13
     1106  s3914  op163 assign         i32:L14  i32:L19
     1107  s3917  op163 assign         i32:L20  i32:L11
     1108  s3920  op224                i32:L21  i32:L3  i32:K11=3
     1109  s3924  op70                 i32:L19  i32:L21  i32:L19  i32:L11
     1110  s3929  op44  store          i32:L19  i64:L18  i64:K0=0
     1111  s3933  op163 assign         i32:L18  i32:L3
     1112  s3936  op22  br_if          i32:L3  i32:K234=1116  i32:K235=1118
     1113  s3940  op132 add            i64:L18  i64:L1  i64:K1=1
     1114  s3944  op163 assign         i64:L1  i64:L18
     1115  s3947  op55                 i64:L18  i64:K17=32  i32*:K64=1086  i32*:K236=1136
     1116  s3952  op163 assign         i32:L18  i32:L3
     1117  s3955  op55                 i32:L3  i32:K1=1  i32*:K237=1122  i32*:K238=1124
     1118  s3960  op136                i32:L19  i32:L2  i32:K39=29
     1119  s3964  op132 add            i32:L18  i32:L11  i32:L19
     1120  s3968  op163 assign         i32:L2  i32:L18
     1121  s3971  op37  br             i32:K43=1113
     1122  s3973  op163 assign         i32:L18  i32:L3
     1123  s3976  op55                 i32:L3  i32:K2=2  i32*:K307=1128  i32*:K242=1132
     1124  s3981  op136                i32:L19  i32:L7  i32:K39=29
     1125  s3985  op132 add            i32:L18  i32:L11  i32:L19
     1126  s3989  op163 assign         i32:L7  i32:L18
     1127  s3992  op37  br             i32:K43=1113
     1128  s3994  op136                i32:L19  i32:L13  i32:K39=29
     1129  s3998  op132 add            i32:L18  i32:L14  i32:L19
     1130  s4002  op163 assign         i32:L13  i32:L18
     1131  s4005  op37  br             i32:K43=1113
     1132  s4007  op136                i32:L19  i32:L12  i32:K39=29
     1133  s4011  op132 add            i32:L18  i32:L11  i32:L19
     1134  s4015  op163 assign         i32:L12  i32:L18
     1135  s4018  op37  br             i32:K43=1113
     1136  s4020  op235 global.get     i64:L18  i32:K1=1
     1137  s4023  op132 add            i64:L18  i64:L18  i64:K33=496
     1138  s4027  op163 assign         i64:L1  i64:L18
     1139  s4030  op4   call           i32:L19  i32:K8=11
     1140  s4033  op44  store          i32:L19  i64:L18  i64:K0=0
     1141  s4037  op4   call           i32:L19  i32:K8=11
     1142  s4040  op44  store          i32:L19  i64:L18  i64:K1=1
     1143  s4044  op4   call           i32:L19  i32:K8=11
     1144  s4047  op44  store          i32:L19  i64:L18  i64:K2=2
     1145  s4051  op4   call           i32:L19  i32:K8=11
     1146  s4054  op44  store          i32:L19  i64:L18  i64:K11=3
     1147  s4058  op4   call           i32:L19  i32:K8=11
     1148  s4061  op44  store          i32:L19  i64:L18  i64:K4=4
     1149  s4065  op4   call           i32:L19  i32:K8=11
     1150  s4068  op44  store          i32:L19  i64:L18  i64:K12=5
     1151  s4072  op4   call           i32:L19  i32:K8=11
     1152  s4075  op44  store          i32:L19  i64:L18  i64:K9=6
     1153  s4079  op4   call           i32:L19  i32:K8=11
     1154  s4082  op44  store          i32:L19  i64:L18  i64:K10=7
     1155  s4086  op132 add            i64:L18  i64:L18  i64:K16=8
     1156  s4090  op163 assign         i64:L4  i64:L18
     1157  s4093  op4   call           i32:L19  i32:K8=11
     1158  s4096  op44  store          i32:L19  i64:L18  i64:K0=0
     1159  s4100  op4   call           i32:L19  i32:K8=11
     1160  s4103  op44  store          i32:L19  i64:L1  i64:K56=9
     1161  s4107  op4   call           i32:L19  i32:K8=11
     1162  s4110  op44  store          i32:L19  i64:L1  i64:K37=10
     1163  s4114  op4   call           i32:L19  i32:K8=11
     1164  s4117  op44  store          i32:L19  i64:L1  i64:K8=11
     1165  s4121  op4   call           i32:L19  i32:K8=11
     1166  s4124  op44  store          i32:L19  i64:L1  i64:K34=12
     1167  s4128  op4   call           i32:L19  i32:K8=11
     1168  s4131  op44  store          i32:L19  i64:L1  i64:K38=13
     1169  s4135  op4   call           i32:L19  i32:K8=11
     1170  s4138  op44  store          i32:L19  i64:L1  i64:K32=14
     1171  s4142  op4   call           i32:L19  i32:K8=11
     1172  s4145  op44  store          i32:L19  i64:L1  i64:K7=15
     1173  s4149  op83                 i64:L18  i64:L9
     1174  s4152  op163 assign         i64:L17  i64:L18
     1175  s4155  op4   call           i64:L18  i32:K34=12  i64:L18
     1176  s4158  op132 add            i64:L19  i64:L0  i64:K13=2416
     1177  s4162  op163 assign         i64:L20  i64:L17
     1178  s4165  op4   call           i64:L18  i32:K107=19  i64:L18  i64:L19  i64:L17
     1179  s4168  op163 assign         i64:L10  i64:L18
     1180  s4171  op132 add            i64:L18  i64:L8  i64:K16=8
     1181  s4175  op150                i64:L19  i64:L4  i64:K0=0
     1182  s4179  op180                i64:L19  i64:L18  i64:K0=0
     1183  s4183  op150                i64:L19  i64:L1  i64:K0=0
     1184  s4187  op180                i64:L19  i64:L8  i64:K0=0
     1185  s4191  op163 assign         i32:L18  i32:L15
     1186  s4194  op78                 i32:L15  i32:K1=1  i32*:K105=1187  i32*:K246=1196
     1187  s4199  op132 add            i64:L18  i64:L8  i64:K14=16
     1188  s4203  op163 assign         i64:L19  i64:L10
     1189  s4206  op163 assign         i64:L20  i64:L17
     1190  s4209  op4   call           i64:L18  i32:K107=19  i64:L18  i64:L10  i64:L17
     1191  s4212  op4   call           void:-  i32:K38=13  i64:L10
     1192  s4215  op132 add            i64:L18  i64:L0  i64:K3=1392
     1193  s4219  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K58=1024
     1194  s4222  op163 assign         i32:L18  i32:L15
     1195  s4225  op78                 i32:L15  i32:K247=4294967281  i32*:K104=1452  i32*:K249=1458
     1196  s4230  op91                 i64:L18  i64:L9  i64:K21=4294967295
     1197  s4234  op163 assign         i64:L4  i64:L18
     1198  s4237  op132 add            i64:L18  i64:L9  i64:K45=18446744073709551615
     1199  s4241  op91                 i64:L18  i64:L18  i64:K21=4294967295
     1200  s4245  op163 assign         i64:L5  i64:L18
     1201  s4248  op204 load           i32:L18  i64:L0  i64:K3=1392
     1202  s4252  op163 assign         i32:L2  i32:L18
     1203  s4255  op204 load           i32:L19  i64:L10  i64:K0=0
     1204  s4259  op163 assign         i32:L3  i32:L19
     1205  s4262  op202                i32:L19  i32:L19  i32:K1=1
     1206  s4266  op192                i32:L20  i32:L3  i32:K10=7
     1207  s4270  op159                i32:L19  i32:L19  i32:L20
     1208  s4274  op21                 i32:L18  i32:L18  i32:L19
     1209  s4278  op163 assign         i32:L3  i32:L18
     1210  s4281  op163 assign         i32:L18  i32:L15
     1211  s4284  op152                i32:L15  i32:K1=1  i32*:K250=1214  i32*:K251=1218
     1212  s4289  op163 assign         i64:L1  i64:K0=0
     1213  s4292  op37  br             i32:K103=1260
     1214  s4294  op163 assign         i64:L18  i64:L10
     1215  s4297  op132 add            i32:L19  i32:L3  i32:K23=85
     1216  s4301  op44  store          i32:L19  i64:L10  i64:K0=0
     1217  s4305  op37  br             i32:K102=1212
     1218  s4307  op163 assign         i64:L18  i64:L10
     1219  s4310  op132 add            i64:L19  i64:L10  i64:K1=1
     1220  s4314  op204 load           i32:L19  i64:L19  i64:K0=0
     1221  s4318  op163 assign         i32:L20  i32:L3
     1222  s4321  op21                 i32:L19  i32:L19  i32:L3
     1223  s4325  op132 add            i32:L19  i32:L19  i32:K23=85
     1224  s4329  op163 assign         i32:L3  i32:L19
     1225  s4332  op44  store          i32:L19  i64:L10  i64:K0=0
     1226  s4336  op163 assign         i64:L1  i64:K1=1
     1227  s4339  op37  br             i32:K100=1228
     1228  s4341  op132 add            i64:L18  i64:L0  i64:K3=1392
     1229  s4345  op201                i32:L19  i64:L1
     1230  s4348  op133                i32:L19  i32:L19  i32:K17=32
     1231  s4352  op10                 i64:L19  i32:L19
     1232  s4355  op132 add            i64:L18  i64:L18  i64:L19
     1233  s4359  op204 load           i32:L18  i64:L18  i64:K0=0
     1234  s4363  op21                 i32:L18  i32:L18  i32:L3
     1235  s4367  op132 add            i64:L19  i64:L10  i64:L1
     1236  s4371  op163 assign         i64:L9  i64:L19
     1237  s4374  op204 load           i32:L19  i64:L19  i64:K0=0
     1238  s4378  op163 assign         i32:L3  i32:L19
     1239  s4381  op202                i32:L19  i32:L19  i32:K1=1
     1240  s4385  op192                i32:L20  i32:L3  i32:K10=7
     1241  s4389  op159                i32:L19  i32:L19  i32:L20
     1242  s4393  op21                 i32:L18  i32:L18  i32:L19
     1243  s4397  op163 assign         i32:L3  i32:L18
     1244  s4400  op163 assign         i64:L18  i64:L1
     1245  s4403  op163 assign         i64:L19  i64:L5
     1246  s4406  op234                i64:L1  i64:L5  i32*:K98=1247  i32*:K256=1254
     1247  s4411  op132 add            i32:L19  i32:L3  i32:K23=85
     1248  s4415  op163 assign         i32:L3  i32:L19
     1249  s4418  op44  store          i32:L19  i64:L9  i64:K0=0
     1250  s4422  op132 add            i64:L18  i64:L1  i64:K1=1
     1251  s4426  op163 assign         i64:L1  i64:L18
     1252  s4429  op163 assign         i64:L19  i64:L4
     1253  s4432  op55                 i64:L18  i64:L4  i32*:K100=1228  i32*:K102=1212
     1254  s4437  op132 add            i64:L18  i64:L9  i64:K1=1
     1255  s4441  op204 load           i32:L18  i64:L18  i64:K0=0
     1256  s4445  op163 assign         i32:L19  i32:L3
     1257  s4448  op21                 i32:L18  i32:L18  i32:L3
     1258  s4452  op163 assign         i32:L3  i32:L18
     1259  s4455  op37  br             i32:K98=1247
     1260  s4457  op132 add            i64:L18  i64:L10  i64:L1
     1261  s4461  op163 assign         i64:L9  i64:L18
     1262  s4464  op235 global.get     i64:L19  i32:K1=1
     1263  s4467  op132 add            i64:L19  i64:L19  i64:K33=496
     1264  s4471  op91                 i64:L20  i64:L1  i64:K7=15
     1265  s4475  op132 add            i64:L19  i64:L19  i64:L20
     1266  s4479  op204 load           i32:L19  i64:L19  i64:K0=0
     1267  s4483  op132 add            i64:L20  i64:L0  i64:K3=1392
     1268  s4487  op91                 i64:L21  i64:L1  i64:K57=31
     1269  s4491  op132 add            i64:L20  i64:L20  i64:L21
     1270  s4495  op204 load           i32:L20  i64:L20  i64:K0=0
     1271  s4499  op21                 i32:L19  i32:L19  i32:L20
     1272  s4503  op204 load           i32:L20  i64:L18  i64:K0=0
     1273  s4507  op21                 i32:L19  i32:L19  i32:L20
     1274  s4511  op163 assign         i32:L3  i32:L19
     1275  s4514  op202                i32:L19  i32:L19  i32:K2=2
     1276  s4518  op91                 i32:L20  i32:L3  i32:K49=192
     1277  s4522  op192                i32:L20  i32:L20  i32:K9=6
     1278  s4526  op159                i32:L19  i32:L19  i32:L20
     1279  s4530  op44  store          i32:L19  i64:L18  i64:K0=0
     1280  s4534  op132 add            i64:L18  i64:L1  i64:K1=1
     1281  s4538  op163 assign         i64:L1  i64:L18
     1282  s4541  op163 assign         i64:L19  i64:L4
     1283  s4544  op55                 i64:L18  i64:L4  i32*:K103=1260  i32*:K259=1284
     1284  s4549  op204 load           i32:L19  i64:L10  i64:K0=0
     1285  s4553  op163 assign         i32:L3  i32:L19
     1286  s4556  op202                i32:L19  i32:L19  i32:K1=1
     1287  s4560  op192                i32:L20  i32:L3  i32:K10=7
     1288  s4564  op159                i32:L19  i32:L19  i32:L20
     1289  s4568  op21                 i32:L18  i32:L2  i32:L19
     1290  s4572  op163 assign         i32:L3  i32:L18
     1291  s4575  op163 assign         i32:L18  i32:L15
     1292  s4578  op152                i32:L15  i32:K1=1  i32*:K260=1295  i32*:K261=1299
     1293  s4583  op163 assign         i64:L9  i64:K0=0
     1294  s4586  op37  br             i32:K95=1341
     1295  s4588  op163 assign         i64:L18  i64:L10
     1296  s4591  op132 add            i32:L19  i32:L3  i32:K23=85
     1297  s4595  op44  store          i32:L19  i64:L10  i64:K0=0
     1298  s4599  op37  br             i32:K94=1293
     1299  s4601  op163 assign         i64:L18  i64:L10
     1300  s4604  op132 add            i64:L19  i64:L10  i64:K1=1
     1301  s4608  op204 load           i32:L19  i64:L19  i64:K0=0
     1302  s4612  op163 assign         i32:L20  i32:L3
     1303  s4615  op21                 i32:L19  i32:L19  i32:L3
     1304  s4619  op132 add            i32:L19  i32:L19  i32:K23=85
     1305  s4623  op163 assign         i32:L3  i32:L19
     1306  s4626  op44  store          i32:L19  i64:L10  i64:K0=0
     1307  s4630  op163 assign         i64:L1  i64:K1=1
     1308  s4633  op37  br             i32:K93=1309
     1309  s4635  op132 add            i64:L18  i64:L0  i64:K3=1392
     1310  s4639  op201                i32:L19  i64:L1
     1311  s4642  op133                i32:L19  i32:L19  i32:K17=32
     1312  s4646  op10                 i64:L19  i32:L19
     1313  s4649  op132 add            i64:L18  i64:L18  i64:L19
     1314  s4653  op204 load           i32:L18  i64:L18  i64:K0=0
     1315  s4657  op21                 i32:L18  i32:L18  i32:L3
     1316  s4661  op132 add            i64:L19  i64:L10  i64:L1
     1317  s4665  op163 assign         i64:L9  i64:L19
     1318  s4668  op204 load           i32:L19  i64:L19  i64:K0=0
     1319  s4672  op163 assign         i32:L3  i32:L19
     1320  s4675  op202                i32:L19  i32:L19  i32:K1=1
     1321  s4679  op192                i32:L20  i32:L3  i32:K10=7
     1322  s4683  op159                i32:L19  i32:L19  i32:L20
     1323  s4687  op21                 i32:L18  i32:L18  i32:L19
     1324  s4691  op163 assign         i32:L3  i32:L18
     1325  s4694  op163 assign         i64:L18  i64:L1
     1326  s4697  op163 assign         i64:L19  i64:L5
     1327  s4700  op234                i64:L1  i64:L5  i32*:K92=1328  i32*:K266=1335
     1328  s4705  op132 add            i32:L19  i32:L3  i32:K23=85
     1329  s4709  op163 assign         i32:L3  i32:L19
     1330  s4712  op44  store          i32:L19  i64:L9  i64:K0=0
     1331  s4716  op132 add            i64:L18  i64:L1  i64:K1=1
     1332  s4720  op163 assign         i64:L1  i64:L18
     1333  s4723  op163 assign         i64:L19  i64:L4
     1334  s4726  op55                 i64:L18  i64:L4  i32*:K93=1309  i32*:K94=1293
     1335  s4731  op132 add            i64:L18  i64:L9  i64:K1=1
     1336  s4735  op204 load           i32:L18  i64:L18  i64:K0=0
     1337  s4739  op163 assign         i32:L19  i32:L3
     1338  s4742  op21                 i32:L18  i32:L18  i32:L3
     1339  s4746  op163 assign         i32:L3  i32:L18
     1340  s4749  op37  br             i32:K92=1328
     1341  s4751  op132 add            i64:L18  i64:L10  i64:L9
     1342  s4755  op163 assign         i64:L6  i64:L18
     1343  s4758  op235 global.get     i64:L19  i32:K1=1
     1344  s4761  op132 add            i64:L19  i64:L19  i64:K33=496
     1345  s4765  op132 add            i64:L20  i64:L9  i64:K1=1
     1346  s4769  op163 assign         i64:L1  i64:L20
     1347  s4772  op91                 i64:L20  i64:L20  i64:K7=15
     1348  s4776  op132 add            i64:L19  i64:L19  i64:L20
     1349  s4780  op204 load           i32:L19  i64:L19  i64:K0=0
     1350  s4784  op132 add            i64:L20  i64:L0  i64:K3=1392
     1351  s4788  op91                 i64:L21  i64:L1  i64:K57=31
     1352  s4792  op132 add            i64:L20  i64:L20  i64:L21
     1353  s4796  op204 load           i32:L20  i64:L20  i64:K0=0
     1354  s4800  op21                 i32:L19  i32:L19  i32:L20
     1355  s4804  op204 load           i32:L20  i64:L18  i64:K0=0
     1356  s4808  op21                 i32:L19  i32:L19  i32:L20
     1357  s4812  op163 assign         i32:L3  i32:L19
     1358  s4815  op202                i32:L19  i32:L19  i32:K2=2
     1359  s4819  op91                 i32:L20  i32:L3  i32:K49=192
     1360  s4823  op192                i32:L20  i32:L20  i32:K9=6
     1361  s4827  op159                i32:L19  i32:L19  i32:L20
     1362  s4831  op132 add            i32:L19  i32:L19  i32:K1=1
     1363  s4835  op44  store          i32:L19  i64:L18  i64:K0=0
     1364  s4839  op163 assign         i64:L9  i64:L1
     1365  s4842  op163 assign         i64:L18  i64:L1
     1366  s4845  op163 assign         i64:L19  i64:L4
     1367  s4848  op55                 i64:L1  i64:L4  i32*:K95=1341  i32*:K267=1368
     1368  s4853  op204 load           i32:L19  i64:L10  i64:K0=0
     1369  s4857  op163 assign         i32:L3  i32:L19
     1370  s4860  op202                i32:L19  i32:L19  i32:K1=1
     1371  s4864  op192                i32:L20  i32:L3  i32:K10=7
     1372  s4868  op159                i32:L19  i32:L19  i32:L20
     1373  s4872  op21                 i32:L18  i32:L2  i32:L19
     1374  s4876  op163 assign         i32:L3  i32:L18
     1375  s4879  op163 assign         i32:L18  i32:L15
     1376  s4882  op152                i32:L15  i32:K1=1  i32*:K268=1379  i32*:K269=1383
     1377  s4887  op163 assign         i64:L1  i64:K0=0
     1378  s4890  op37  br             i32:K91=1425
     1379  s4892  op163 assign         i64:L18  i64:L10
     1380  s4895  op132 add            i32:L19  i32:L3  i32:K23=85
     1381  s4899  op44  store          i32:L19  i64:L10  i64:K0=0
     1382  s4903  op37  br             i32:K90=1377
     1383  s4905  op163 assign         i64:L18  i64:L10
     1384  s4908  op132 add            i64:L19  i64:L10  i64:K1=1
     1385  s4912  op204 load           i32:L19  i64:L19  i64:K0=0
     1386  s4916  op163 assign         i32:L20  i32:L3
     1387  s4919  op21                 i32:L19  i32:L19  i32:L3
     1388  s4923  op132 add            i32:L19  i32:L19  i32:K23=85
     1389  s4927  op163 assign         i32:L3  i32:L19
     1390  s4930  op44  store          i32:L19  i64:L10  i64:K0=0
     1391  s4934  op163 assign         i64:L1  i64:K1=1
     1392  s4937  op37  br             i32:K89=1393
     1393  s4939  op132 add            i64:L18  i64:L0  i64:K3=1392
     1394  s4943  op201                i32:L19  i64:L1
     1395  s4946  op133                i32:L19  i32:L19  i32:K17=32
     1396  s4950  op10                 i64:L19  i32:L19
     1397  s4953  op132 add            i64:L18  i64:L18  i64:L19
     1398  s4957  op204 load           i32:L18  i64:L18  i64:K0=0
     1399  s4961  op21                 i32:L18  i32:L18  i32:L3
     1400  s4965  op132 add            i64:L19  i64:L10  i64:L1
     1401  s4969  op163 assign         i64:L9  i64:L19
     1402  s4972  op204 load           i32:L19  i64:L19  i64:K0=0
     1403  s4976  op163 assign         i32:L3  i32:L19
     1404  s4979  op202                i32:L19  i32:L19  i32:K1=1
     1405  s4983  op192                i32:L20  i32:L3  i32:K10=7
     1406  s4987  op159                i32:L19  i32:L19  i32:L20
     1407  s4991  op21                 i32:L18  i32:L18  i32:L19
     1408  s4995  op163 assign         i32:L3  i32:L18
     1409  s4998  op163 assign         i64:L18  i64:L1
     1410  s5001  op163 assign         i64:L19  i64:L5
     1411  s5004  op234                i64:L1  i64:L5  i32*:K87=1412  i32*:K274=1419
     1412  s5009  op132 add            i32:L19  i32:L3  i32:K23=85
     1413  s5013  op163 assign         i32:L3  i32:L19
     1414  s5016  op44  store          i32:L19  i64:L9  i64:K0=0
     1415  s5020  op132 add            i64:L18  i64:L1  i64:K1=1
     1416  s5024  op163 assign         i64:L1  i64:L18
     1417  s5027  op163 assign         i64:L19  i64:L4
     1418  s5030  op55                 i64:L18  i64:L4  i32*:K89=1393  i32*:K90=1377
     1419  s5035  op132 add            i64:L18  i64:L9  i64:K1=1
     1420  s5039  op204 load           i32:L18  i64:L18  i64:K0=0
     1421  s5043  op163 assign         i32:L19  i32:L3
     1422  s5046  op21                 i32:L18  i32:L18  i32:L3
     1423  s5050  op163 assign         i32:L3  i32:L18
     1424  s5053  op37  br             i32:K87=1412
     1425  s5055  op132 add            i64:L18  i64:L10  i64:L1
     1426  s5059  op163 assign         i64:L9  i64:L18
     1427  s5062  op235 global.get     i64:L19  i32:K1=1
     1428  s5065  op132 add            i64:L19  i64:L19  i64:K33=496
     1429  s5069  op132 add            i64:L20  i64:L1  i64:K2=2
     1430  s5073  op163 assign         i64:L6  i64:L20
     1431  s5076  op91                 i64:L20  i64:L20  i64:K7=15
     1432  s5080  op132 add            i64:L19  i64:L19  i64:L20
     1433  s5084  op204 load           i32:L19  i64:L19  i64:K0=0
     1434  s5088  op132 add            i64:L20  i64:L0  i64:K3=1392
     1435  s5092  op91                 i64:L21  i64:L6  i64:K57=31
     1436  s5096  op132 add            i64:L20  i64:L20  i64:L21
     1437  s5100  op204 load           i32:L20  i64:L20  i64:K0=0
     1438  s5104  op21                 i32:L19  i32:L19  i32:L20
     1439  s5108  op204 load           i32:L20  i64:L18  i64:K0=0
     1440  s5112  op21                 i32:L19  i32:L19  i32:L20
     1441  s5116  op163 assign         i32:L3  i32:L19
     1442  s5119  op202                i32:L19  i32:L19  i32:K2=2
     1443  s5123  op91                 i32:L20  i32:L3  i32:K49=192
     1444  s5127  op192                i32:L20  i32:L20  i32:K9=6
     1445  s5131  op159                i32:L19  i32:L19  i32:L20
     1446  s5135  op132 add            i32:L19  i32:L19  i32:K2=2
     1447  s5139  op44  store          i32:L19  i64:L18  i64:K0=0
     1448  s5143  op132 add            i64:L18  i64:L1  i64:K1=1
     1449  s5147  op163 assign         i64:L1  i64:L18
     1450  s5150  op163 assign         i64:L19  i64:L4
     1451  s5153  op55                 i64:L18  i64:L4  i32*:K91=1425  i32*:K105=1187
     1452  s5158  op132 add            i64:L18  i64:L0  i64:K5=880
     1453  s5162  op4   call           i64:L18  i32:K6=18  i64:L18  i32:K0=0  i64:K15=512
     1454  s5165  op173                i32:L18  i32:L16  i32:K11=3
     1455  s5169  op163 assign         i32:L11  i32:L18
     1456  s5172  op163 assign         i32:L18  i32:L15
     1457  s5175  op158                i32:L15  i32:K18=368  i32*:K50=1498  i32*:K276=1501
     1458  s5180  op10                 i64:L18  i32:L16
     1459  s5183  op163 assign         i64:L9  i64:L18
     1460  s5186  op163 assign         i64:L4  i64:K0=0
     1461  s5189  op132 add            i64:L18  i64:L0  i64:K55=884
     1462  s5193  op163 assign         i64:L6  i64:L18
     1463  s5196  op37  br             i32:K85=1464
     1464  s5198  op44  store          i32:K0=0  i64:L6  i64:K0=0
     1465  s5202  op98                 i32:K0=0  i64:L0  i64:K5=880
     1466  s5206  op132 add            i64:L19  i64:L8  i64:L4
     1467  s5210  op204 load           i32:L19  i64:L19  i64:K0=0
     1468  s5214  op98                 i32:L19  i64:L0  i64:K0=0
     1469  s5218  op132 add            i64:L18  i64:L0  i64:K5=880
     1470  s5222  op235 global.get     i64:L19  i32:K1=1
     1471  s5225  op132 add            i64:L19  i64:L19  i64:K14=16
     1472  s5229  op163 assign         i64:L20  i64:L0
     1473  s5232  op4   call           i32:L18  i32:K7=15  i64:L18  i64:K12=5  i64:L19  i64:L0
     1474  s5235  op132 add            i64:L18  i64:L0  i64:K3=1392
     1475  s5239  op163 assign         i64:L10  i64:L18
     1476  s5242  op37  br             i32:K84=1477
     1477  s5244  op163 assign         i64:L1  i64:L10
     1478  s5247  op132 add            i64:L18  i64:L10  i64:K1=1
     1479  s5251  op163 assign         i64:L10  i64:L18
     1480  s5254  op204 load           i32:L18  i64:L1  i64:K0=0
     1481  s5258  op22  br_if          i32:L18  i32:K84=1477  i32:K279=1482
     1482  s5262  op132 add            i64:L18  i64:L0  i64:K5=880
     1483  s5266  op163 assign         i64:L10  i64:L18
     1484  s5269  op37  br             i32:K83=1485
     1485  s5271  op204 load           i32:L19  i64:L10  i64:K0=0
     1486  s5275  op163 assign         i32:L3  i32:L19
     1487  s5278  op44  store          i32:L19  i64:L1  i64:K0=0
     1488  s5282  op132 add            i64:L18  i64:L1  i64:K1=1
     1489  s5286  op163 assign         i64:L1  i64:L18
     1490  s5289  op132 add            i64:L18  i64:L10  i64:K1=1
     1491  s5293  op163 assign         i64:L10  i64:L18
     1492  s5296  op163 assign         i32:L18  i32:L19
     1493  s5299  op22  br_if          i32:L19  i32:K83=1485  i32:K281=1494
     1494  s5303  op132 add            i64:L18  i64:L4  i64:K1=1
     1495  s5307  op163 assign         i64:L4  i64:L18
     1496  s5310  op163 assign         i64:L19  i64:L9
     1497  s5313  op55                 i64:L18  i64:L9  i32*:K85=1464  i32*:K104=1452
     1498  s5318  op163 assign         i32:L3  i32:K0=0
     1499  s5321  op204 load           i32:L18  i64:L0  i64:K5=880
     1500  s5325  op22  br_if          i32:L18  i32:K282=1657  i32:K82=1651
     1501  s5329  op184                i32:L18  i32:L11  i32:K284=4294967293
     1502  s5333  op163 assign         i32:L3  i32:L18
     1503  s5336  op65                 i32:L18  i32:K0=0  i32:L18
     1504  s5340  op163 assign         i32:L12  i32:L18
     1505  s5343  op163 assign         i32:L19  i32:L16
     1506  s5346  op132 add            i32:L18  i32:L3  i32:L16
     1507  s5350  op163 assign         i32:L13  i32:L18
     1508  s5353  op163 assign         i32:L18  i32:L15
     1509  s5356  op78                 i32:L15  i32:K285=4294967283  i32*:K81=1510  i32*:K287=1514
     1510  s5361  op202                i32:L18  i32:L11  i32:K2=2
     1511  s5365  op163 assign         i32:L3  i32:L18
     1512  s5368  op132 add            i32:L18  i32:L13  i32:K21=4294967295
     1513  s5372  op178                i32:L18  i32:K2=2  i32:K288=1623  i32:K289=1583  i32:K50=1498
     1514  s5375  op10                 i64:L18  i32:L12
     1515  s5378  op163 assign         i64:L5  i64:L18
     1516  s5381  op163 assign         i64:L4  i64:K0=0
     1517  s5384  op163 assign         i64:L9  i64:K0=0
     1518  s5387  op37  br             i32:K80=1519
     1519  s5389  op235 global.get     i64:L18  i32:K1=1
     1520  s5392  op163 assign         i64:L10  i64:L18
     1521  s5395  op132 add            i64:L18  i64:L8  i64:L4
     1522  s5399  op163 assign         i64:L6  i64:L18
     1523  s5402  op132 add            i64:L18  i64:L18  i64:K1=1
     1524  s5406  op204 load           i32:L18  i64:L18  i64:K0=0
     1525  s5410  op163 assign         i32:L3  i32:L18
     1526  s5413  op132 add            i64:L18  i64:L6  i64:K2=2
     1527  s5417  op204 load           i32:L18  i64:L18  i64:K0=0
     1528  s5421  op163 assign         i32:L2  i32:L18
     1529  s5424  op132 add            i64:L18  i64:L0  i64:K5=880
     1530  s5428  op132 add            i64:L18  i64:L18  i64:L9
     1531  s5432  op163 assign         i64:L1  i64:L18
     1532  s5435  op132 add            i64:L19  i64:L10  i64:K51=128
     1533  s5439  op163 assign         i64:L10  i64:L19
     1534  s5442  op204 load           i32:L20  i64:L6  i64:K0=0
     1535  s5446  op163 assign         i32:L7  i32:L20
     1536  s5449  op10                 i64:L20  i32:L20
     1537  s5452  op91                 i64:L20  i64:L20  i64:K53=252
     1538  s5456  op192                i64:L20  i64:L20  i64:K2=2
     1539  s5460  op132 add            i64:L19  i64:L19  i64:L20
     1540  s5464  op204 load           i32:L19  i64:L19  i64:K0=0
     1541  s5468  op44  store          i32:L19  i64:L18  i64:K0=0
     1542  s5472  op132 add            i64:L18  i64:L18  i64:K11=3
     1543  s5476  op10                 i64:L20  i32:L2
     1544  s5479  op91                 i64:L20  i64:L20  i64:K97=63
     1545  s5483  op132 add            i64:L19  i64:L10  i64:L20
     1546  s5487  op204 load           i32:L19  i64:L19  i64:K0=0
     1547  s5491  op44  store          i32:L19  i64:L18  i64:K0=0
     1548  s5495  op132 add            i64:L18  i64:L1  i64:K1=1
     1549  s5499  op202                i32:L20  i32:L7  i32:K4=4
     1550  s5503  op91                 i32:L20  i32:L20  i32:K19=48
     1551  s5507  op192                i32:L21  i32:L3  i32:K4=4
     1552  s5511  op159                i32:L20  i32:L20  i32:L21
     1553  s5515  op10                 i64:L20  i32:L20
     1554  s5518  op132 add            i64:L19  i64:L10  i64:L20
     1555  s5522  op204 load           i32:L19  i64:L19  i64:K0=0
     1556  s5526  op44  store          i32:L19  i64:L18  i64:K0=0
     1557  s5530  op132 add            i64:L18  i64:L1  i64:K2=2
     1558  s5534  op202                i32:L20  i32:L3  i32:K2=2
     1559  s5538  op91                 i32:L20  i32:L20  i32:K74=60
     1560  s5542  op192                i32:L21  i32:L2  i32:K9=6
     1561  s5546  op159                i32:L20  i32:L20  i32:L21
     1562  s5550  op10                 i64:L20  i32:L20
     1563  s5553  op132 add            i64:L19  i64:L10  i64:L20
     1564  s5557  op204 load           i32:L19  i64:L19  i64:K0=0
     1565  s5561  op44  store          i32:L19  i64:L18  i64:K0=0
     1566  s5565  op132 add            i64:L18  i64:L9  i64:K4=4
     1567  s5569  op163 assign         i64:L9  i64:L18
     1568  s5572  op132 add            i64:L18  i64:L4  i64:K11=3
     1569  s5576  op163 assign         i64:L4  i64:L18
     1570  s5579  op163 assign         i64:L19  i64:L5
     1571  s5582  op20                 i64:L18  i64:L5  i32*:K80=1519  i32*:K81=1510
     1572  s5587  op132 add            i64:L18  i64:L0  i64:K5=880
     1573  s5591  op159                i32:L19  i32:L3  i32:K2=2
     1574  s5595  op83                 i64:L19  i32:L19
     1575  s5598  op132 add            i64:L18  i64:L18  i64:L19
     1576  s5602  op44  store          i32:L2  i64:L18  i64:K0=0
     1577  s5606  op132 add            i64:L18  i64:L0  i64:K5=880
     1578  s5610  op159                i32:L19  i32:L3  i32:K11=3
     1579  s5614  op83                 i64:L19  i32:L19
     1580  s5617  op132 add            i64:L18  i64:L18  i64:L19
     1581  s5621  op44  store          i32:K73=61  i64:L18  i64:K0=0
     1582  s5625  op37  br             i32:K50=1498
     1583  s5627  op235 global.get     i64:L18  i32:K1=1
     1584  s5630  op163 assign         i64:L1  i64:L18
     1585  s5633  op83                 i64:L19  i32:L12
     1586  s5636  op132 add            i64:L18  i64:L8  i64:L19
     1587  s5640  op163 assign         i64:L10  i64:L18
     1588  s5643  op132 add            i64:L18  i64:L18  i64:K1=1
     1589  s5647  op204 load           i32:L18  i64:L18  i64:K0=0
     1590  s5651  op163 assign         i32:L2  i32:L18
     1591  s5654  op132 add            i64:L18  i64:L0  i64:K5=880
     1592  s5658  op83                 i64:L19  i32:L3
     1593  s5661  op132 add            i64:L18  i64:L18  i64:L19
     1594  s5665  op132 add            i64:L19  i64:L1  i64:K51=128
     1595  s5669  op163 assign         i64:L1  i64:L19
     1596  s5672  op204 load           i32:L20  i64:L10  i64:K0=0
     1597  s5676  op163 assign         i32:L7  i32:L20
     1598  s5679  op10                 i64:L20  i32:L20
     1599  s5682  op91                 i64:L20  i64:L20  i64:K53=252
     1600  s5686  op192                i64:L20  i64:L20  i64:K2=2
     1601  s5690  op132 add            i64:L19  i64:L19  i64:L20
     1602  s5694  op204 load           i32:L19  i64:L19  i64:K0=0
     1603  s5698  op44  store          i32:L19  i64:L18  i64:K0=0
     1604  s5702  op132 add            i64:L18  i64:L0  i64:K5=880
     1605  s5706  op159                i32:L19  i32:L3  i32:K1=1
     1606  s5710  op83                 i64:L19  i32:L19
     1607  s5713  op132 add            i64:L18  i64:L18  i64:L19
     1608  s5717  op202                i32:L20  i32:L7  i32:K4=4
     1609  s5721  op91                 i32:L20  i32:L20  i32:K19=48
     1610  s5725  op192                i32:L21  i32:L2  i32:K4=4
     1611  s5729  op159                i32:L20  i32:L20  i32:L21
     1612  s5733  op10                 i64:L20  i32:L20
     1613  s5736  op132 add            i64:L19  i64:L1  i64:L20
     1614  s5740  op204 load           i32:L19  i64:L19  i64:K0=0
     1615  s5744  op44  store          i32:L19  i64:L18  i64:K0=0
     1616  s5748  op202                i32:L19  i32:L2  i32:K2=2
     1617  s5752  op10                 i64:L19  i32:L19
     1618  s5755  op91                 i64:L19  i64:L19  i64:K74=60
     1619  s5759  op132 add            i64:L18  i64:L1  i64:L19
     1620  s5763  op204 load           i32:L18  i64:L18  i64:K0=0
     1621  s5767  op163 assign         i32:L2  i32:L18
     1622  s5770  op37  br             i32:K72=1572
     1623  s5772  op132 add            i64:L18  i64:L0  i64:K5=880
     1624  s5776  op83                 i64:L19  i32:L3
     1625  s5779  op132 add            i64:L18  i64:L18  i64:L19
     1626  s5783  op235 global.get     i64:L19  i32:K1=1
     1627  s5786  op132 add            i64:L19  i64:L19  i64:K51=128
     1628  s5790  op163 assign         i64:L1  i64:L19
     1629  s5793  op83                 i64:L21  i32:L12
     1630  s5796  op132 add            i64:L20  i64:L8  i64:L21
     1631  s5800  op204 load           i32:L20  i64:L20  i64:K0=0
     1632  s5804  op163 assign         i32:L2  i32:L20
     1633  s5807  op10                 i64:L20  i32:L20
     1634  s5810  op91                 i64:L20  i64:L20  i64:K53=252
     1635  s5814  op192                i64:L20  i64:L20  i64:K2=2
     1636  s5818  op132 add            i64:L19  i64:L19  i64:L20
     1637  s5822  op204 load           i32:L19  i64:L19  i64:K0=0
     1638  s5826  op44  store          i32:L19  i64:L18  i64:K0=0
     1639  s5830  op132 add            i64:L18  i64:L0  i64:K5=880
     1640  s5834  op159                i32:L19  i32:L3  i32:K1=1
     1641  s5838  op83                 i64:L19  i32:L19
     1642  s5841  op132 add            i64:L18  i64:L18  i64:L19
     1643  s5845  op202                i32:L20  i32:L2  i32:K4=4
     1644  s5849  op10                 i64:L20  i32:L20
     1645  s5852  op91                 i64:L20  i64:L20  i64:K19=48
     1646  s5856  op132 add            i64:L19  i64:L1  i64:L20
     1647  s5860  op204 load           i32:L19  i64:L19  i64:K0=0
     1648  s5864  op44  store          i32:L19  i64:L18  i64:K0=0
     1649  s5868  op163 assign         i32:L2  i32:K73=61
     1650  s5871  op37  br             i32:K72=1572
     1651  s5873  op132 add            i64:L19  i64:L0  i64:K5=880
     1652  s5877  op163 assign         i32:L20  i32:L3
     1653  s5880  op4   call           void:-  i32:K0=0  i32:K296=2999  i32:L15  i64:L19  i32:L3
     1654  s5883  op163 assign         i64:L18  i64:L8
     1655  s5886  op4   call           void:-  i32:K38=13  i64:L8
     1656  s5889  op37  br             i32:K155=636
     1657  s5891  op132 add            i64:L18  i64:L0  i64:K5=880
     1658  s5895  op163 assign         i64:L1  i64:L18
     1659  s5898  op37  br             i32:K71=1660
     1660  s5900  op132 add            i32:L18  i32:L3  i32:K1=1
     1661  s5904  op163 assign         i32:L3  i32:L18
     1662  s5907  op204 load           i32:L18  i64:L1  i64:K1=1
     1663  s5911  op163 assign         i32:L2  i32:L18
     1664  s5914  op132 add            i64:L18  i64:L1  i64:K1=1
     1665  s5918  op163 assign         i64:L1  i64:L18
     1666  s5921  op163 assign         i32:L18  i32:L2
     1667  s5924  op22  br_if          i32:L2  i32:K71=1660  i32:K82=1651
```
