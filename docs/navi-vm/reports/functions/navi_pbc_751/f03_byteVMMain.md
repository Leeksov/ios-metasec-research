# navi_pbc_751 · func 3 · byteVMMain

| | |
|---|---|
| build | `navi_pbc_751` |
| local index | 3 |
| wasm function index | 15  (after 12 imported funcs) |
| export name | `byteVMMain` |
| signature | `() -> void  [type 1]` |
| body size | 5,046 bytes |
| record XOR key | 0x92 (shared by all sections) |

## Frame and locals

- locals: 30 in 4 groups — 13×i32, 0×i64, 17×i32, 0×i64
- frame: **2186 slots** (17488 bytes), from replaying `sub_31AC164`
- instructions: **614**
- index-stream entries: 616  (of which **2 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 23

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 202 | 32.9% | 24 | assign |
| `op132` | 147 | 23.9% | 32 | add |
| `op204` | 50 | 8.1% | 32 | load |
| `op22` | 41 | 6.7% | 32 | br_if |
| `op4` | 34 | 5.5% | 24 | call |
| `op55` | 32 | 5.2% | 40 |  |
| `op37` | 26 | 4.2% | 16 | br |
| `op142` | 17 | 2.8% | 32 |  |
| `op180` | 13 | 2.1% | 32 |  |
| `op235` | 11 | 1.8% | 24 | global.get |
| `op21` | 8 | 1.3% | 32 |  |
| `op44` | 7 | 1.1% | 32 | store |
| `op150` | 7 | 1.1% | 32 |  |
| `op98` | 7 | 1.1% | 32 |  |
| `op175` | 2 | 0.3% | 24 |  |
| `op158` | 2 | 0.3% | 40 |  |
| `op202` | 2 | 0.3% | 32 |  |
| `op19` | 1 | 0.2% | 16 | return |
| `op187` | 1 | 0.2% | 24 |  |
| `op10` | 1 | 0.2% | 24 |  |
| `op152` | 1 | 0.2% | 40 |  |
| `op195` | 1 | 0.2% | 32 |  |
| `op65` | 1 | 0.2% | 32 |  |

## Calls

34 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 18 | s62 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 21 | s71 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 28 | s94 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 2 |
| 30 | s100 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 89 | s314 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 91 | s321 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 13, 25 |
| 93 | s328 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 95 | s335 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 13, 25 |
| 97 | s342 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 18 |
| 111 | s395 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 13, 18, 14, 15 |
| 137 | s491 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 145, 144, 13, 7 |
| 158 | s562 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 18 |
| 159 | s565 | `op4` | i32 | `env.testFun53` | `() -> i32` | — |
| 164 | s582 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 141, 139, 13, 11 |
| 172 | s606 | `op4` | i64 | `env.testFun55` | `(i32) -> i64` | 2 |
| 384 | s1371 | `op4` | i64 | `env.testFun54` | `(i32) -> i64` | 0 |
| 387 | s1381 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 389 | s1388 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 395 | s1409 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 18 |
| 407 | s1454 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 13, 18, 14, 15 |
| 461 | s1643 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 140, 57, 13, 3 |
| 482 | s1712 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 484 | s1719 | `op4` | i32 | `env.testFun36` | `(i64, i32) -> i32` | 13, 25 |
| 486 | s1726 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 488 | s1733 | `op4` | i32 | `env.testFun3` | `(i64, i32) -> i32` | 13, 25 |
| 490 | s1740 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 492 | s1747 | `op4` | i32 | `env.testFun37` | `(i64, i32) -> i32` | 13, 25 |
| 494 | s1754 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 525 | s1864 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 10 |
| 577 | s2057 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 13 |
| 580 | s2067 | `op4` | i64 | `env.testFun13` | `(i64) -> i64` | 13 |
| 584 | s2080 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 13, 0, 18 |
| 596 | s2126 | `op4` | i32 | `env.snprintf` | `(i64, i64, i64, i64) -> i32` | 13, 18, 14, 0 |
| 601 | s2144 | `op4` | void | `env.testFun7` | `(i32, i32, i64, i32) -> void` | 156, 57, 13, 3 |

Callees, by frequency: `env.memset`×13, `env.testFun7`×4, `env.testFun54`×3, `env.snprintf`×3, `env.testFun53`×2, `env.testFun55`×2, `env.testFun36`×2, `env.testFun3`×2, `env.testFun13`×2, `env.testFun37`×1

## Returns

`op19` (return) at instruction(s): [480]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L13  i32:K0=0
        1  s3     op65                 i64:L13  i64:L13  i64:K87=1888
        2  s7     op163 assign         i64:L0  i64:L13
        3  s10    op175                i32:K0=0  i64:L13
        4  s13    op235 global.get     i64:L13  i32:K1=1
        5  s16    op132 add            i64:L13  i64:L13  i64:K30=104
        6  s20    op163 assign         i64:L1  i64:L13
        7  s23    op142                i32:L14  i64:L13  i64:K0=0
        8  s27    op163 assign         i32:L2  i32:L14
        9  s30    op132 add            i32:L14  i32:L14  i32:K1=1
       10  s34    op163 assign         i32:L3  i32:L14
       11  s37    op98                 i32:L14  i64:L13  i64:K0=0
       12  s41    op163 assign         i32:L13  i32:L2
       13  s44    op22  br_if          i32:L2  i32:K29=14  i32:K14=16
       14  s48    op163 assign         i32:L13  i32:L3
       15  s51    op55                 i32:L3  i32:K5=2  i32*:K79=154  i32*:K165=156
       16  s56    op163 assign         i32:L2  i32:K0=0
       17  s59    op163 assign         i64:L4  i64:K0=0
       18  s62    op4   call           i64:L13  i32:K1=1  i32:K0=0
       19  s65    op163 assign         i64:L5  i64:L13
       20  s68    op163 assign         i64:L6  i64:K0=0
       21  s71    op4   call           i32:L13  i32:K16=3
       22  s74    op163 assign         i32:L7  i32:L13
       23  s77    op22  br_if          i32:L13  i32:K40=28  i32:K20=24
       24  s81    op163 assign         i32:L3  i32:K0=0
       25  s84    op163 assign         i32:L2  i32:K0=0
       26  s87    op163 assign         i64:L13  i64:L5
       27  s90    op22  br_if          i64:L5  i32:K163=67  i32:K73=65
       28  s94    op4   call           i64:L13  i32:K1=1  i32:L2
       29  s97    op163 assign         i64:L6  i64:L13
       30  s100   op4   call           i64:L13  i32:K5=2  i32:L2
       31  s103   op163 assign         i64:L8  i64:L13
       32  s106   op22  br_if          i64:L13  i32:K24=37  i32:K67=33
       33  s110   op132 add            i32:L13  i32:L2  i32:K1=1
       34  s114   op163 assign         i32:L2  i32:L13
       35  s117   op163 assign         i32:L14  i32:L7
       36  s120   op55                 i32:L13  i32:L7  i32*:K40=28  i32*:K161=63
       37  s125   op204 load           i32:L13  i64:L8  i64:K0=0
       38  s129   op163 assign         i32:L3  i32:L13
       39  s132   op22  br_if          i32:L13  i32:K26=40  i32:K67=33
       40  s136   op235 global.get     i64:L13  i32:K1=1
       41  s139   op132 add            i64:L13  i64:L13  i64:K160=58
       42  s143   op132 add            i64:L13  i64:L13  i64:K1=1
       43  s147   op163 assign         i64:L1  i64:L13
       44  s150   op163 assign         i64:L9  i64:K159=38
       45  s153   op132 add            i64:L13  i64:L8  i64:K1=1
       46  s157   op163 assign         i64:L8  i64:L13
       47  s160   op163 assign         i64:L10  i64:L13
       48  s163   op163 assign         i32:L13  i32:L3
       49  s166   op55                 i32:L3  i32:K158=85  i32*:K24=37  i32*:K61=50
       50  s171   op204 load           i32:L13  i64:L10  i64:K0=0
       51  s175   op163 assign         i32:L3  i32:L13
       52  s178   op204 load           i32:L14  i64:L1  i64:K0=0
       53  s182   op55                 i32:L13  i32:L14  i32*:K24=37  i32*:K157=54
       54  s187   op163 assign         i32:L13  i32:L3
       55  s190   op22  br_if          i32:L3  i32:K155=56  i32:K20=24
       56  s194   op132 add            i64:L13  i64:L10  i64:K1=1
       57  s198   op163 assign         i64:L10  i64:L13
       58  s201   op132 add            i64:L13  i64:L1  i64:K1=1
       59  s205   op163 assign         i64:L1  i64:L13
       60  s208   op132 add            i64:L13  i64:L9  i64:K34=18446744073709551615
       61  s212   op163 assign         i64:L9  i64:L13
       62  s215   op55                 i64:L13  i64:K0=0  i32*:K61=50  i32*:K20=24
       63  s220   op163 assign         i64:L6  i64:K0=0
       64  s223   op37  br             i32:K20=24
       65  s225   op163 assign         i64:L13  i64:L6
       66  s228   op22  br_if          i64:L6  i32:K35=114  i32:K54=87
       67  s232   op163 assign         i32:L2  i32:K51=2646960009
       68  s235   op37  br             i32:K49=69
       69  s237   op202                i64:L14  i64:L4  i64:K5=2
       70  s241   op132 add            i64:L13  i64:L5  i64:L14
       71  s245   op163 assign         i64:L1  i64:L13
       72  s248   op132 add            i64:L13  i64:L13  i64:K28=12
       73  s252   op142                i32:L13  i64:L13  i64:K0=0
       74  s256   op132 add            i64:L14  i64:L1  i64:K4=8
       75  s260   op142                i32:L14  i64:L14  i64:K0=0
       76  s264   op132 add            i64:L15  i64:L1  i64:K7=4
       77  s268   op142                i32:L15  i64:L15  i64:K0=0
       78  s272   op142                i32:L16  i64:L1  i64:K0=0
       79  s276   op21                 i32:L16  i32:L16  i32:L2
       80  s280   op21                 i32:L15  i32:L15  i32:L16
       81  s284   op21                 i32:L14  i32:L14  i32:L15
       82  s288   op21                 i32:L13  i32:L13  i32:L14
       83  s292   op163 assign         i32:L2  i32:L13
       84  s295   op132 add            i64:L13  i64:L4  i64:K7=4
       85  s299   op163 assign         i64:L4  i64:L13
       86  s302   op55                 i64:L13  i64:K45=1024  i32*:K49=69  i32*:K73=65
       87  s307   op163 assign         i32:L7  i32:K0=0
       88  s310   op132 add            i64:L13  i64:L0  i64:K11=1632
       89  s314   op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
       90  s317   op132 add            i64:L13  i64:L0  i64:K11=1632
       91  s321   op4   call           i32:L13  i32:K21=6  i64:L13  i32:K25=200
       92  s324   op132 add            i64:L13  i64:L0  i64:K9=1376
       93  s328   op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
       94  s331   op132 add            i64:L13  i64:L0  i64:K9=1376
       95  s335   op4   call           i32:L13  i32:K8=5  i64:L13  i32:K25=200
       96  s338   op132 add            i64:L13  i64:L0  i64:K2=96
       97  s342   op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K18=512
       98  s345   op132 add            i64:L13  i64:L0  i64:K150=84
       99  s349   op98                 i32:L3  i64:L13  i64:K0=0
      100  s353   op132 add            i64:L13  i64:L0  i64:K149=80
      101  s357   op98                 i32:L2  i64:L13  i64:K0=0
      102  s361   op235 global.get     i64:L13  i32:K1=1
      103  s364   op163 assign         i64:L1  i64:L13
      104  s367   op132 add            i64:L14  i64:L0  i64:K9=1376
      105  s371   op180                i64:L14  i64:L0  i64:K148=72
      106  s375   op132 add            i64:L14  i64:L0  i64:K11=1632
      107  s379   op180                i64:L14  i64:L0  i64:K46=64
      108  s383   op132 add            i64:L13  i64:L0  i64:K2=96
      109  s387   op132 add            i64:L14  i64:L1  i64:K14=16
      110  s391   op132 add            i64:L15  i64:L0  i64:K46=64
      111  s395   op4   call           i32:L13  i32:K4=8  i64:L13  i64:K18=512  i64:L14  i64:L15
      112  s398   op204 load           i32:L13  i64:L0  i64:K2=96
      113  s402   op22  br_if          i32:L13  i32:K146=143  i32:K48=135
      114  s406   op163 assign         i32:L3  i32:K51=2646960009
      115  s409   op163 assign         i64:L10  i64:K0=0
      116  s412   op37  br             i32:K37=117
      117  s414   op202                i64:L14  i64:L10  i64:K5=2
      118  s418   op132 add            i64:L13  i64:L6  i64:L14
      119  s422   op163 assign         i64:L1  i64:L13
      120  s425   op132 add            i64:L13  i64:L13  i64:K28=12
      121  s429   op142                i32:L13  i64:L13  i64:K0=0
      122  s433   op132 add            i64:L14  i64:L1  i64:K4=8
      123  s437   op142                i32:L14  i64:L14  i64:K0=0
      124  s441   op132 add            i64:L15  i64:L1  i64:K7=4
      125  s445   op142                i32:L15  i64:L15  i64:K0=0
      126  s449   op142                i32:L16  i64:L1  i64:K0=0
      127  s453   op21                 i32:L16  i32:L16  i32:L3
      128  s457   op21                 i32:L15  i32:L15  i32:L16
      129  s461   op21                 i32:L14  i32:L14  i32:L15
      130  s465   op21                 i32:L13  i32:L13  i32:L14
      131  s469   op163 assign         i32:L3  i32:L13
      132  s472   op132 add            i64:L13  i64:L10  i64:K7=4
      133  s476   op163 assign         i64:L10  i64:L13
      134  s479   op55                 i64:L13  i64:K45=1024  i32*:K37=117  i32*:K54=87
      135  s484   op132 add            i64:L13  i64:L0  i64:K2=96
      136  s488   op163 assign         i32:L14  i32:L7
      137  s491   op4   call           void:-  i32:K0=0  i32:K145=2001  i32:K144=2501030  i64:L13  i32:L7
      138  s494   op235 global.get     i64:L13  i32:K1=1
      139  s497   op132 add            i64:L13  i64:L13  i64:K30=104
      140  s501   op142                i32:L13  i64:L13  i64:K0=0
      141  s505   op163 assign         i32:L3  i32:L13
      142  s508   op37  br             i32:K29=14
      143  s510   op132 add            i64:L13  i64:L0  i64:K2=96
      144  s514   op163 assign         i64:L1  i64:L13
      145  s517   op37  br             i32:K52=146
      146  s519   op132 add            i32:L13  i32:L7  i32:K1=1
      147  s523   op163 assign         i32:L7  i32:L13
      148  s526   op204 load           i32:L13  i64:L1  i64:K1=1
      149  s530   op163 assign         i32:L3  i32:L13
      150  s533   op132 add            i64:L13  i64:L1  i64:K1=1
      151  s537   op163 assign         i64:L1  i64:L13
      152  s540   op163 assign         i32:L13  i32:L3
      153  s543   op22  br_if          i32:L3  i32:K52=146  i32:K48=135
      154  s547   op163 assign         i32:L13  i32:L3
      155  s550   op55                 i32:L3  i32:K16=3  i32*:K53=381  i32*:K143=383
      156  s555   op163 assign         i32:L11  i32:K0=0
      157  s558   op132 add            i64:L13  i64:L0  i64:K2=96
      158  s562   op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K18=512
      159  s565   op4   call           i32:L13  i32:K16=3
      160  s568   op163 assign         i32:L12  i32:L13
      161  s571   op22  br_if          i32:L13  i32:K142=170  i32:K33=162
      162  s575   op132 add            i64:L13  i64:L0  i64:K2=96
      163  s579   op163 assign         i32:L14  i32:L11
      164  s582   op4   call           void:-  i32:K0=0  i32:K141=2002  i32:K139=2501150  i64:L13  i32:L11
      165  s585   op235 global.get     i64:L13  i32:K1=1
      166  s588   op132 add            i64:L13  i64:L13  i64:K30=104
      167  s592   op142                i32:L13  i64:L13  i64:K0=0
      168  s596   op163 assign         i32:L3  i32:L13
      169  s599   op37  br             i32:K79=154
      170  s601   op163 assign         i32:L2  i32:K0=0
      171  s604   op37  br             i32:K59=172
      172  s606   op4   call           i64:L13  i32:K5=2  i32:L2
      173  s609   op163 assign         i64:L6  i64:L13
      174  s612   op163 assign         i64:L1  i64:L13
      175  s615   op22  br_if          i64:L13  i32:K12=180  i32:K19=176
      176  s619   op132 add            i32:L13  i32:L2  i32:K1=1
      177  s623   op163 assign         i32:L2  i32:L13
      178  s626   op163 assign         i32:L14  i32:L12
      179  s629   op55                 i32:L13  i32:L12  i32*:K59=172  i32*:K138=367
      180  s634   op163 assign         i64:L10  i64:L1
      181  s637   op204 load           i32:L13  i64:L1  i64:K0=0
      182  s641   op163 assign         i32:L3  i32:L13
      183  s644   op22  br_if          i32:L13  i32:K137=184  i32:K134=188
      184  s648   op132 add            i64:L13  i64:L10  i64:K1=1
      185  s652   op163 assign         i64:L1  i64:L13
      186  s655   op163 assign         i32:L13  i32:L3
      187  s658   op55                 i32:L3  i32:K22=47  i32*:K12=180  i32*:K132=353
      188  s663   op163 assign         i64:L13  i64:L6
      189  s666   op163 assign         i64:L9  i64:L6
      190  s669   op37  br             i32:K38=202
      191  s671   op163 assign         i64:L13  i64:L1
      192  s674   op195                i32:K131=124  i64:L1  i64:K0=0
      193  s678   op37  br             i32:K19=176
      194  s680   op163 assign         i32:L3  i32:K0=0
      195  s683   op163 assign         i64:L1  i64:L6
      196  s686   op204 load           i32:L13  i64:L6  i64:K0=0
      197  s690   op22  br_if          i32:L13  i32:K69=323  i32:K70=316
      198  s694   op163 assign         i64:L14  i64:L1
      199  s697   op132 add            i64:L13  i64:L6  i64:L1
      200  s701   op163 assign         i64:L1  i64:L13
      201  s704   op37  br             i32:K71=273
      202  s706   op204 load           i32:L13  i64:L9  i64:K0=0
      203  s710   op163 assign         i32:L3  i32:L13
      204  s713   op22  br_if          i32:L13  i32:K130=205  i32:K128=215
      205  s717   op235 global.get     i64:L13  i32:K1=1
      206  s720   op132 add            i64:L13  i64:L13  i64:K0=0
      207  s724   op132 add            i64:L13  i64:L13  i64:K1=1
      208  s728   op163 assign         i64:L1  i64:L13
      209  s731   op163 assign         i64:L4  i64:K29=14
      210  s734   op132 add            i64:L13  i64:L9  i64:K1=1
      211  s738   op163 assign         i64:L9  i64:L13
      212  s741   op163 assign         i64:L10  i64:L13
      213  s744   op163 assign         i32:L13  i32:L3
      214  s747   op55                 i32:L3  i32:K22=47  i32*:K38=202  i32*:K74=248
      215  s752   op163 assign         i64:L13  i64:L6
      216  s755   op163 assign         i64:L1  i64:L6
      217  s758   op37  br             i32:K6=218
      218  s760   op163 assign         i64:L10  i64:L1
      219  s763   op204 load           i32:L13  i64:L1  i64:K0=0
      220  s767   op163 assign         i32:L3  i32:L13
      221  s770   op22  br_if          i32:L13  i32:K127=222  i32:K126=194
      222  s774   op132 add            i64:L13  i64:L10  i64:K1=1
      223  s778   op163 assign         i64:L1  i64:L13
      224  s781   op163 assign         i32:L13  i32:L3
      225  s784   op55                 i32:L3  i32:K22=47  i32*:K6=218  i32*:K123=226
      226  s789   op204 load           i32:L13  i64:L1  i64:K0=0
      227  s793   op55                 i32:L13  i32:K15=112  i32*:K6=218  i32*:K122=228
      228  s798   op204 load           i32:L13  i64:L10  i64:K5=2
      229  s802   op55                 i32:L13  i32:K35=114  i32*:K6=218  i32*:K111=230
      230  s807   op204 load           i32:L13  i64:L10  i64:K16=3
      231  s811   op55                 i32:L13  i32:K82=105  i32*:K6=218  i32*:K109=232
      232  s816   op204 load           i32:L13  i64:L10  i64:K7=4
      233  s820   op55                 i32:L13  i32:K108=118  i32*:K6=218  i32*:K107=234
      234  s825   op204 load           i32:L13  i64:L10  i64:K8=5
      235  s829   op55                 i32:L13  i32:K94=97  i32*:K6=218  i32*:K106=236
      236  s834   op204 load           i32:L13  i64:L10  i64:K21=6
      237  s838   op55                 i32:L13  i32:K171=116  i32*:K6=218  i32*:K104=238
      238  s843   op204 load           i32:L13  i64:L10  i64:K13=7
      239  s847   op55                 i32:L13  i32:K103=101  i32*:K6=218  i32*:K102=240
      240  s852   op204 load           i32:L13  i64:L10  i64:K4=8
      241  s856   op55                 i32:L13  i32:K22=47  i32*:K6=218  i32*:K100=242
      242  s861   op163 assign         i32:L3  i32:K0=0
      243  s864   op163 assign         i64:L1  i64:L6
      244  s867   op204 load           i32:L13  i64:L6  i64:K0=0
      245  s871   op22  br_if          i32:L13  i32:K43=262  i32:K173=246
      246  s875   op163 assign         i64:L1  i64:K0=0
      247  s878   op37  br             i32:K42=198
      248  s880   op204 load           i32:L13  i64:L10  i64:K0=0
      249  s884   op163 assign         i32:L3  i32:L13
      250  s887   op204 load           i32:L14  i64:L1  i64:K0=0
      251  s891   op55                 i32:L13  i32:L14  i32*:K38=202  i32*:K96=252
      252  s896   op163 assign         i32:L13  i32:L3
      253  s899   op22  br_if          i32:L3  i32:K97=254  i32:K19=176
      254  s903   op132 add            i64:L13  i64:L10  i64:K1=1
      255  s907   op163 assign         i64:L10  i64:L13
      256  s910   op132 add            i64:L13  i64:L1  i64:K1=1
      257  s914   op163 assign         i64:L1  i64:L13
      258  s917   op132 add            i64:L13  i64:L4  i64:K34=18446744073709551615
      259  s921   op163 assign         i64:L4  i64:L13
      260  s924   op187                i32:L13  i64:L13
      261  s927   op22  br_if          i32:L13  i32:K19=176  i32:K74=248
      262  s931   op132 add            i32:L13  i32:L3  i32:K1=1
      263  s935   op163 assign         i32:L3  i32:L13
      264  s938   op204 load           i32:L13  i64:L1  i64:K1=1
      265  s942   op163 assign         i32:L7  i32:L13
      266  s945   op132 add            i64:L13  i64:L1  i64:K1=1
      267  s949   op163 assign         i64:L1  i64:L13
      268  s952   op163 assign         i32:L13  i32:L7
      269  s955   op22  br_if          i32:L7  i32:K43=262  i32:K98=270
      270  s959   op10                 i64:L13  i32:L3
      271  s962   op163 assign         i64:L1  i64:L13
      272  s965   op37  br             i32:K42=198
      273  s967   op163 assign         i64:L10  i64:L1
      274  s970   op132 add            i64:L13  i64:L1  i64:K34=18446744073709551615
      275  s974   op163 assign         i64:L1  i64:L13
      276  s977   op204 load           i32:L13  i64:L13  i64:K0=0
      277  s981   op55                 i32:L13  i32:K22=47  i32*:K71=273  i32*:K99=278
      278  s986   op163 assign         i32:L3  i32:K0=0
      279  s989   op37  br             i32:K92=280
      280  s991   op132 add            i32:L13  i32:L3  i32:K1=1
      281  s995   op163 assign         i32:L3  i32:L13
      282  s998   op204 load           i32:L13  i64:L1  i64:K1=1
      283  s1002  op163 assign         i32:L7  i32:L13
      284  s1005  op132 add            i64:L13  i64:L1  i64:K1=1
      285  s1009  op163 assign         i64:L1  i64:L13
      286  s1012  op163 assign         i32:L13  i32:L7
      287  s1015  op22  br_if          i32:L7  i32:K92=280  i32:K101=288
      288  s1019  op132 add            i64:L13  i64:L0  i64:K2=96
      289  s1023  op163 assign         i64:L4  i64:L13
      290  s1026  op163 assign         i32:L14  i32:L11
      291  s1029  op132 add            i32:L13  i32:L3  i32:L11
      292  s1033  op163 assign         i32:L11  i32:L13
      293  s1036  op158                i32:L13  i32:K91=499  i32*:K19=176  i32*:K90=294
      294  s1041  op163 assign         i64:L1  i64:L4
      295  s1044  op132 add            i64:L13  i64:L4  i64:K1=1
      296  s1048  op163 assign         i64:L4  i64:L13
      297  s1051  op204 load           i32:L13  i64:L1  i64:K0=0
      298  s1055  op22  br_if          i32:L13  i32:K90=294  i32:K89=299
      299  s1059  op204 load           i32:L14  i64:L10  i64:K0=0
      300  s1063  op163 assign         i32:L3  i32:L14
      301  s1066  op44  store          i32:L14  i64:L1  i64:K0=0
      302  s1070  op132 add            i64:L13  i64:L1  i64:K1=1
      303  s1074  op163 assign         i64:L1  i64:L13
      304  s1077  op132 add            i64:L13  i64:L10  i64:K1=1
      305  s1081  op163 assign         i64:L10  i64:L13
      306  s1084  op163 assign         i32:L13  i32:L14
      307  s1087  op22  br_if          i32:L14  i32:K89=299  i32:K105=308
      308  s1091  op132 add            i64:L13  i64:L0  i64:K2=96
      309  s1095  op163 assign         i64:L10  i64:L13
      310  s1098  op37  br             i32:K88=311
      311  s1100  op163 assign         i64:L1  i64:L10
      312  s1103  op132 add            i64:L13  i64:L10  i64:K1=1
      313  s1107  op163 assign         i64:L10  i64:L13
      314  s1110  op204 load           i32:L13  i64:L1  i64:K0=0
      315  s1114  op22  br_if          i32:L13  i32:K88=311  i32:K85=191
      316  s1118  op132 add            i64:L13  i64:L0  i64:K2=96
      317  s1122  op163 assign         i64:L10  i64:L13
      318  s1125  op163 assign         i32:L14  i32:L3
      319  s1128  op132 add            i32:L13  i32:L11  i32:L3
      320  s1132  op132 add            i32:L13  i32:L13  i32:K1=1
      321  s1136  op163 assign         i32:L11  i32:L13
      322  s1139  op158                i32:L13  i32:K91=499  i32*:K19=176  i32*:K84=331
      323  s1144  op132 add            i32:L13  i32:L3  i32:K1=1
      324  s1148  op163 assign         i32:L3  i32:L13
      325  s1151  op204 load           i32:L13  i64:L1  i64:K1=1
      326  s1155  op163 assign         i32:L7  i32:L13
      327  s1158  op132 add            i64:L13  i64:L1  i64:K1=1
      328  s1162  op163 assign         i64:L1  i64:L13
      329  s1165  op163 assign         i32:L13  i32:L7
      330  s1168  op22  br_if          i32:L7  i32:K69=323  i32:K70=316
      331  s1172  op163 assign         i64:L1  i64:L10
      332  s1175  op132 add            i64:L13  i64:L10  i64:K1=1
      333  s1179  op163 assign         i64:L10  i64:L13
      334  s1182  op204 load           i32:L13  i64:L1  i64:K0=0
      335  s1186  op22  br_if          i32:L13  i32:K84=331  i32:K83=336
      336  s1190  op204 load           i32:L14  i64:L6  i64:K0=0
      337  s1194  op163 assign         i32:L3  i32:L14
      338  s1197  op44  store          i32:L14  i64:L1  i64:K0=0
      339  s1201  op132 add            i64:L13  i64:L1  i64:K1=1
      340  s1205  op163 assign         i64:L1  i64:L13
      341  s1208  op132 add            i64:L13  i64:L6  i64:K1=1
      342  s1212  op163 assign         i64:L6  i64:L13
      343  s1215  op163 assign         i32:L13  i32:L14
      344  s1218  op22  br_if          i32:L14  i32:K83=336  i32:K110=345
      345  s1222  op132 add            i64:L13  i64:L0  i64:K2=96
      346  s1226  op163 assign         i64:L10  i64:L13
      347  s1229  op37  br             i32:K81=348
      348  s1231  op163 assign         i64:L1  i64:L10
      349  s1234  op132 add            i64:L13  i64:L10  i64:K1=1
      350  s1238  op163 assign         i64:L10  i64:L13
      351  s1241  op204 load           i32:L13  i64:L1  i64:K0=0
      352  s1245  op22  br_if          i32:L13  i32:K81=348  i32:K85=191
      353  s1249  op204 load           i32:L13  i64:L1  i64:K0=0
      354  s1253  op55                 i32:L13  i32:K37=117  i32*:K12=180  i32*:K112=355
      355  s1258  op204 load           i32:L13  i64:L10  i64:K5=2
      356  s1262  op55                 i32:L13  i32:K113=115  i32*:K12=180  i32*:K114=357
      357  s1267  op204 load           i32:L13  i64:L10  i64:K16=3
      358  s1271  op55                 i32:L13  i32:K35=114  i32*:K12=180  i32*:K115=359
      359  s1276  op204 load           i32:L13  i64:L10  i64:K7=4
      360  s1280  op55                 i32:L13  i32:K22=47  i32*:K12=180  i32*:K116=361
      361  s1285  op204 load           i32:L13  i64:L10  i64:K8=5
      362  s1289  op55                 i32:L13  i32:K117=108  i32*:K12=180  i32*:K118=363
      363  s1294  op204 load           i32:L13  i64:L10  i64:K21=6
      364  s1298  op55                 i32:L13  i32:K82=105  i32*:K12=180  i32*:K119=365
      365  s1303  op204 load           i32:L13  i64:L10  i64:K13=7
      366  s1307  op55                 i32:L13  i32:K120=98  i32*:K12=180  i32*:K19=176
      367  s1312  op163 assign         i32:L11  i32:K0=0
      368  s1315  op204 load           i32:L13  i64:L0  i64:K2=96
      369  s1319  op22  br_if          i32:L13  i32:K121=370  i32:K33=162
      370  s1323  op132 add            i64:L13  i64:L0  i64:K2=96
      371  s1327  op163 assign         i64:L1  i64:L13
      372  s1330  op37  br             i32:K80=373
      373  s1332  op132 add            i32:L13  i32:L11  i32:K1=1
      374  s1336  op163 assign         i32:L11  i32:L13
      375  s1339  op204 load           i32:L13  i64:L1  i64:K1=1
      376  s1343  op163 assign         i32:L3  i32:L13
      377  s1346  op132 add            i64:L13  i64:L1  i64:K1=1
      378  s1350  op163 assign         i64:L1  i64:L13
      379  s1353  op163 assign         i32:L13  i32:L3
      380  s1356  op22  br_if          i32:L3  i32:K80=373  i32:K33=162
      381  s1360  op163 assign         i32:L13  i32:L3
      382  s1363  op55                 i32:L3  i32:K7=4  i32*:K78=478  i32*:K124=481
      383  s1368  op163 assign         i32:L3  i32:K0=0
      384  s1371  op4   call           i64:L13  i32:K1=1  i32:K0=0
      385  s1374  op163 assign         i64:L1  i64:L13
      386  s1377  op132 add            i64:L13  i64:L0  i64:K11=1632
      387  s1381  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      388  s1384  op132 add            i64:L13  i64:L0  i64:K9=1376
      389  s1388  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      390  s1391  op142                i32:L13  i64:L1  i64:K14=16
      391  s1395  op163 assign         i32:L11  i32:L13
      392  s1398  op22  br_if          i32:L13  i32:K125=410  i32:K77=393
      393  s1402  op163 assign         i32:L3  i32:K0=0
      394  s1405  op132 add            i64:L13  i64:L0  i64:K2=96
      395  s1409  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K18=512
      396  s1412  op132 add            i64:L13  i64:L0  i64:K41=48
      397  s1416  op132 add            i64:L14  i64:L0  i64:K9=1376
      398  s1420  op180                i64:L14  i64:L13  i64:K0=0
      399  s1424  op98                 i32:L11  i64:L0  i64:K17=32
      400  s1428  op235 global.get     i64:L13  i32:K1=1
      401  s1431  op163 assign         i64:L1  i64:L13
      402  s1434  op132 add            i64:L14  i64:L0  i64:K11=1632
      403  s1438  op180                i64:L14  i64:L0  i64:K26=40
      404  s1442  op132 add            i64:L13  i64:L0  i64:K2=96
      405  s1446  op132 add            i64:L14  i64:L1  i64:K24=37
      406  s1450  op132 add            i64:L15  i64:L0  i64:K17=32
      407  s1454  op4   call           i32:L13  i32:K4=8  i64:L13  i64:K18=512  i64:L14  i64:L15
      408  s1457  op204 load           i32:L13  i64:L0  i64:K2=96
      409  s1461  op22  br_if          i32:L13  i32:K129=467  i32:K72=459
      410  s1465  op132 add            i64:L13  i64:L1  i64:K17=32
      411  s1469  op163 assign         i64:L4  i64:L13
      412  s1472  op163 assign         i32:L2  i32:K0=0
      413  s1475  op37  br             i32:K68=414
      414  s1477  op142                i32:L13  i64:L4  i64:K0=0
      415  s1481  op163 assign         i32:L7  i32:L13
      416  s1484  op152                i32:L13  i32:K28=12  i32*:K66=424  i32*:K133=433
      417  s1489  op142                i64:L14  i64:L4  i64:K7=4
      418  s1493  op132 add            i64:L13  i64:L4  i64:L14
      419  s1497  op163 assign         i64:L4  i64:L13
      420  s1500  op132 add            i32:L13  i32:L2  i32:K1=1
      421  s1504  op163 assign         i32:L2  i32:L13
      422  s1507  op163 assign         i32:L14  i32:L11
      423  s1510  op55                 i32:L13  i32:L11  i32*:K68=414  i32*:K77=393
      424  s1515  op132 add            i32:L13  i32:L3  i32:K1=1
      425  s1519  op163 assign         i32:L7  i32:L13
      426  s1522  op142                i64:L14  i64:L4  i64:K4=8
      427  s1526  op132 add            i64:L13  i64:L4  i64:L14
      428  s1530  op163 assign         i64:L1  i64:L13
      429  s1533  op132 add            i64:L13  i64:L0  i64:K9=1376
      430  s1537  op163 assign         i64:L10  i64:L13
      431  s1540  op163 assign         i32:L13  i32:L3
      432  s1543  op22  br_if          i32:L3  i32:K64=450  i32:K135=438
      433  s1547  op163 assign         i32:L13  i32:L7
      434  s1550  op55                 i32:L7  i32:K136=2147483672  i32*:K63=417  i32*:K66=424
      435  s1555  op163 assign         i32:L13  i32:L7
      436  s1558  op163 assign         i32:L3  i32:L7
      437  s1561  op37  br             i32:K63=417
      438  s1563  op132 add            i64:L13  i64:L0  i64:K11=1632
      439  s1567  op163 assign         i64:L10  i64:L13
      440  s1570  op37  br             i32:K62=441
      441  s1572  op204 load           i32:L14  i64:L1  i64:K0=0
      442  s1576  op163 assign         i32:L3  i32:L14
      443  s1579  op44  store          i32:L14  i64:L10  i64:K0=0
      444  s1583  op132 add            i64:L13  i64:L10  i64:K1=1
      445  s1587  op163 assign         i64:L10  i64:L13
      446  s1590  op132 add            i64:L13  i64:L1  i64:K1=1
      447  s1594  op163 assign         i64:L1  i64:L13
      448  s1597  op163 assign         i32:L13  i32:L14
      449  s1600  op22  br_if          i32:L14  i32:K62=441  i32:K58=435
      450  s1604  op204 load           i32:L14  i64:L1  i64:K0=0
      451  s1608  op163 assign         i32:L3  i32:L14
      452  s1611  op44  store          i32:L14  i64:L10  i64:K0=0
      453  s1615  op132 add            i64:L13  i64:L10  i64:K1=1
      454  s1619  op163 assign         i64:L10  i64:L13
      455  s1622  op132 add            i64:L13  i64:L1  i64:K1=1
      456  s1626  op163 assign         i64:L1  i64:L13
      457  s1629  op163 assign         i32:L13  i32:L14
      458  s1632  op22  br_if          i32:L14  i32:K64=450  i32:K58=435
      459  s1636  op132 add            i64:L13  i64:L0  i64:K2=96
      460  s1640  op163 assign         i32:L14  i32:L3
      461  s1643  op4   call           void:-  i32:K0=0  i32:K140=2003  i32:K57=2501020  i64:L13  i32:L3
      462  s1646  op235 global.get     i64:L13  i32:K1=1
      463  s1649  op132 add            i64:L13  i64:L13  i64:K30=104
      464  s1653  op142                i32:L13  i64:L13  i64:K0=0
      465  s1657  op163 assign         i32:L3  i32:L13
      466  s1660  op37  br             i32:K53=381
      467  s1662  op132 add            i64:L13  i64:L0  i64:K2=96
      468  s1666  op163 assign         i64:L1  i64:L13
      469  s1669  op37  br             i32:K55=470
      470  s1671  op132 add            i32:L13  i32:L3  i32:K1=1
      471  s1675  op163 assign         i32:L3  i32:L13
      472  s1678  op204 load           i32:L13  i64:L1  i64:K1=1
      473  s1682  op163 assign         i32:L2  i32:L13
      474  s1685  op132 add            i64:L13  i64:L1  i64:K1=1
      475  s1689  op163 assign         i64:L1  i64:L13
      476  s1692  op163 assign         i32:L13  i32:L2
      477  s1695  op22  br_if          i32:L2  i32:K55=470  i32:K72=459
      478  s1699  op132 add            i64:L13  i64:L0  i64:K87=1888
      479  s1703  op175                i32:K0=0  i64:L13
      480  s1706  op19  return         void:-
      481  s1708  op132 add            i64:L13  i64:L0  i64:K11=1632
      482  s1712  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      483  s1715  op132 add            i64:L13  i64:L0  i64:K11=1632
      484  s1719  op4   call           i32:L13  i32:K21=6  i64:L13  i32:K25=200
      485  s1722  op132 add            i64:L13  i64:L0  i64:K9=1376
      486  s1726  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      487  s1729  op132 add            i64:L13  i64:L0  i64:K9=1376
      488  s1733  op4   call           i32:L13  i32:K8=5  i64:L13  i32:K25=200
      489  s1736  op132 add            i64:L13  i64:L0  i64:K27=1120
      490  s1740  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      491  s1743  op132 add            i64:L13  i64:L0  i64:K27=1120
      492  s1747  op4   call           i32:L13  i32:K7=4  i64:L13  i32:K25=200
      493  s1750  op132 add            i64:L13  i64:L0  i64:K36=864
      494  s1754  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      495  s1757  op132 add            i64:L13  i64:L0  i64:K27=1120
      496  s1761  op163 assign         i64:L1  i64:L13
      497  s1764  op132 add            i64:L13  i64:L0  i64:K36=864
      498  s1768  op163 assign         i64:L4  i64:L13
      499  s1771  op163 assign         i64:L10  i64:L13
      500  s1774  op37  br             i32:K50=501
      501  s1776  op204 load           i32:L14  i64:L1  i64:K0=0
      502  s1780  op163 assign         i32:L3  i32:L14
      503  s1783  op44  store          i32:L14  i64:L10  i64:K0=0
      504  s1787  op132 add            i64:L13  i64:L10  i64:K1=1
      505  s1791  op163 assign         i64:L10  i64:L13
      506  s1794  op132 add            i64:L13  i64:L1  i64:K1=1
      507  s1798  op163 assign         i64:L1  i64:L13
      508  s1801  op163 assign         i32:L13  i32:L14
      509  s1804  op22  br_if          i32:L14  i32:K50=501  i32:K47=510
      510  s1808  op163 assign         i64:L1  i64:L4
      511  s1811  op132 add            i64:L13  i64:L4  i64:K1=1
      512  s1815  op163 assign         i64:L4  i64:L13
      513  s1818  op204 load           i32:L13  i64:L1  i64:K0=0
      514  s1822  op22  br_if          i32:L13  i32:K47=510  i32:K147=515
      515  s1826  op235 global.get     i64:L14  i32:K1=1
      516  s1829  op132 add            i64:L14  i64:L14  i64:K40=28
      517  s1833  op163 assign         i64:L10  i64:L14
      518  s1836  op150                i64:L14  i64:L14  i64:K0=0
      519  s1840  op180                i64:L14  i64:L1  i64:K0=0
      520  s1844  op132 add            i64:L13  i64:L1  i64:K4=8
      521  s1848  op132 add            i64:L14  i64:L10  i64:K4=8
      522  s1852  op204 load           i32:L14  i64:L14  i64:K0=0
      523  s1856  op44  store          i32:L14  i64:L13  i64:K0=0
      524  s1860  op132 add            i64:L13  i64:L0  i64:K39=608
      525  s1864  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K10=256
      526  s1867  op132 add            i64:L13  i64:L0  i64:K27=1120
      527  s1871  op163 assign         i64:L1  i64:L13
      528  s1874  op132 add            i64:L13  i64:L0  i64:K39=608
      529  s1878  op163 assign         i64:L4  i64:L13
      530  s1881  op163 assign         i64:L10  i64:L13
      531  s1884  op37  br             i32:K44=532
      532  s1886  op204 load           i32:L14  i64:L1  i64:K0=0
      533  s1890  op163 assign         i32:L3  i32:L14
      534  s1893  op44  store          i32:L14  i64:L10  i64:K0=0
      535  s1897  op132 add            i64:L13  i64:L10  i64:K1=1
      536  s1901  op163 assign         i64:L10  i64:L13
      537  s1904  op132 add            i64:L13  i64:L1  i64:K1=1
      538  s1908  op163 assign         i64:L1  i64:L13
      539  s1911  op163 assign         i32:L13  i32:L14
      540  s1914  op22  br_if          i32:L14  i32:K44=532  i32:K93=541
      541  s1918  op163 assign         i64:L1  i64:L4
      542  s1921  op132 add            i64:L13  i64:L4  i64:K1=1
      543  s1925  op163 assign         i64:L4  i64:L13
      544  s1928  op204 load           i32:L13  i64:L1  i64:K0=0
      545  s1932  op22  br_if          i32:L13  i32:K93=541  i32:K151=546
      546  s1936  op235 global.get     i64:L14  i32:K1=1
      547  s1939  op163 assign         i64:L4  i64:L14
      548  s1942  op132 add            i64:L14  i64:L14  i64:K152=46
      549  s1946  op163 assign         i64:L10  i64:L14
      550  s1949  op150                i64:L14  i64:L14  i64:K0=0
      551  s1953  op180                i64:L14  i64:L1  i64:K0=0
      552  s1957  op132 add            i64:L13  i64:L1  i64:K41=48
      553  s1961  op132 add            i64:L14  i64:L10  i64:K41=48
      554  s1965  op142                i32:L14  i64:L14  i64:K0=0
      555  s1969  op98                 i32:L14  i64:L13  i64:K0=0
      556  s1973  op132 add            i64:L13  i64:L1  i64:K26=40
      557  s1977  op132 add            i64:L14  i64:L10  i64:K26=40
      558  s1981  op150                i64:L14  i64:L14  i64:K0=0
      559  s1985  op180                i64:L14  i64:L13  i64:K0=0
      560  s1989  op132 add            i64:L13  i64:L1  i64:K17=32
      561  s1993  op132 add            i64:L14  i64:L10  i64:K17=32
      562  s1997  op150                i64:L14  i64:L14  i64:K0=0
      563  s2001  op180                i64:L14  i64:L13  i64:K0=0
      564  s2005  op132 add            i64:L13  i64:L1  i64:K20=24
      565  s2009  op132 add            i64:L14  i64:L10  i64:K20=24
      566  s2013  op150                i64:L14  i64:L14  i64:K0=0
      567  s2017  op180                i64:L14  i64:L13  i64:K0=0
      568  s2021  op132 add            i64:L13  i64:L1  i64:K14=16
      569  s2025  op132 add            i64:L14  i64:L10  i64:K14=16
      570  s2029  op150                i64:L14  i64:L14  i64:K0=0
      571  s2033  op180                i64:L14  i64:L13  i64:K0=0
      572  s2037  op132 add            i64:L13  i64:L1  i64:K4=8
      573  s2041  op132 add            i64:L14  i64:L10  i64:K4=8
      574  s2045  op150                i64:L14  i64:L14  i64:K0=0
      575  s2049  op180                i64:L14  i64:L13  i64:K0=0
      576  s2053  op132 add            i64:L13  i64:L0  i64:K36=864
      577  s2057  op4   call           i64:L13  i32:K13=7  i64:L13
      578  s2060  op163 assign         i64:L1  i64:L13
      579  s2063  op132 add            i64:L13  i64:L0  i64:K39=608
      580  s2067  op4   call           i64:L13  i32:K13=7  i64:L13
      581  s2070  op163 assign         i64:L10  i64:L13
      582  s2073  op163 assign         i32:L3  i32:K0=0
      583  s2076  op132 add            i64:L13  i64:L0  i64:K2=96
      584  s2080  op4   call           i64:L13  i32:K3=11  i64:L13  i32:K0=0  i64:K18=512
      585  s2083  op132 add            i64:L13  i64:L0  i64:K153=20
      586  s2087  op98                 i64:L10  i64:L13  i64:K0=0
      587  s2091  op132 add            i64:L13  i64:L0  i64:K14=16
      588  s2095  op98                 i64:L1  i64:L13  i64:K0=0
      589  s2099  op132 add            i64:L14  i64:L0  i64:K9=1376
      590  s2103  op180                i64:L14  i64:L0  i64:K4=8
      591  s2107  op132 add            i64:L14  i64:L0  i64:K11=1632
      592  s2111  op180                i64:L14  i64:L0  i64:K0=0
      593  s2115  op132 add            i64:L13  i64:L0  i64:K2=96
      594  s2119  op132 add            i64:L14  i64:L4  i64:K14=16
      595  s2123  op163 assign         i64:L15  i64:L0
      596  s2126  op4   call           i32:L13  i32:K4=8  i64:L13  i64:K18=512  i64:L14  i64:L0
      597  s2129  op204 load           i32:L13  i64:L0  i64:K2=96
      598  s2133  op22  br_if          i32:L13  i32:K154=603  i32:K56=599
      599  s2137  op132 add            i64:L13  i64:L0  i64:K2=96
      600  s2141  op163 assign         i32:L14  i32:L3
      601  s2144  op4   call           void:-  i32:K0=0  i32:K156=2004  i32:K57=2501020  i64:L13  i32:L3
      602  s2147  op37  br             i32:K78=478
      603  s2149  op132 add            i64:L13  i64:L0  i64:K2=96
      604  s2153  op163 assign         i64:L1  i64:L13
      605  s2156  op37  br             i32:K60=606
      606  s2158  op132 add            i32:L13  i32:L3  i32:K1=1
      607  s2162  op163 assign         i32:L3  i32:L13
      608  s2165  op204 load           i32:L13  i64:L1  i64:K1=1
      609  s2169  op163 assign         i32:L2  i32:L13
      610  s2172  op132 add            i64:L13  i64:L1  i64:K1=1
      611  s2176  op163 assign         i64:L1  i64:L13
      612  s2179  op163 assign         i32:L13  i32:L2
      613  s2182  op22  br_if          i32:L2  i32:K60=606  i32:K56=599
```
