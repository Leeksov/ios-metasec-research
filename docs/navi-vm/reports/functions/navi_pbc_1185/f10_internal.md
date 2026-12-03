# navi_pbc_1185 · func 10 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 10 |
| wasm function index | 30  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i64) -> void  [type 17]` |
| body size | 2,974 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#10 |

## Frame and locals

- locals: 36 in 4 groups — 16×i32, 0×i64, 20×i32, 0×i64
- frame: **1330 slots** (10640 bytes), from replaying `sub_31AC164`
- instructions: **360**
- index-stream entries: 360  (of which **0 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 24

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 86 | 23.9% | 24 | assign |
| `op142` | 47 | 13.1% | 32 |  |
| `op202` | 38 | 10.6% | 32 |  |
| `op98` | 38 | 10.6% | 32 |  |
| `op132` | 38 | 10.6% | 32 | add |
| `op192` | 35 | 9.7% | 32 |  |
| `op159` | 34 | 9.4% | 32 |  |
| `op37` | 6 | 1.7% | 16 | br |
| `op10` | 5 | 1.4% | 24 |  |
| `op235` | 4 | 1.1% | 24 | global.get |
| `op4` | 3 | 0.8% | 24 | call |
| `op201` | 3 | 0.8% | 24 |  |
| `op55` | 3 | 0.8% | 40 |  |
| `op65` | 3 | 0.8% | 32 |  |
| `op22` | 3 | 0.8% | 32 | br_if |
| `op20` | 2 | 0.6% | 40 |  |
| `op175` | 2 | 0.6% | 24 |  |
| `op106` | 2 | 0.6% | 32 |  |
| `op110` | 2 | 0.6% | 40 |  |
| `op184` | 2 | 0.6% | 32 |  |
| `op122` | 1 | 0.3% | 40 |  |
| `op19` | 1 | 0.3% | 16 | return |
| `op187` | 1 | 0.3% | 24 |  |
| `op91` | 1 | 0.3% | 32 |  |

## Calls

3 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 4 | s13 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 16, 0, 39 |
| 55 | s198 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 0, 0, 60 |
| 355 | s1316 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 3, 17, 60 |

Callees, by frequency: `env.memset`×2, `env.memcpy`×1

## Returns

`op19` (return) at instruction(s): [359]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L16  i32:K0=0
        1  s3     op65                 i64:L16  i64:L16  i64:K3=384
        2  s7     op163 assign         i64:L3  i64:L16
        3  s10    op175                i32:K0=0  i64:L16
        4  s13    op4   call           i64:L16  i32:K10=18  i64:L16  i32:K0=0  i64:K39=256
        5  s16    op163 assign         i64:L4  i64:L16
        6  s19    op163 assign         i64:L5  i64:K0=0
        7  s22    op37  br             i32:K9=8
        8  s24    op202                i64:L17  i64:L5  i64:K2=2
        9  s28    op132 add            i64:L16  i64:L4  i64:L17
       10  s32    op163 assign         i64:L6  i64:L16
       11  s35    op132 add            i64:L16  i64:L1  i64:L17
       12  s39    op142                i64:L16  i64:L16  i64:K0=0
       13  s43    op163 assign         i64:L7  i64:L16
       14  s46    op163 assign         i64:L3  i64:K0=0
       15  s49    op163 assign         i64:L8  i64:K0=0
       16  s52    op37  br             i32:K70=17
       17  s54    op202                i64:L17  i64:L3  i64:K2=2
       18  s58    op163 assign         i64:L9  i64:L17
       19  s61    op132 add            i64:L16  i64:L6  i64:L17
       20  s65    op142                i64:L18  i64:L16  i64:K0=0
       21  s69    op132 add            i64:L17  i64:L8  i64:L18
       22  s73    op132 add            i64:L18  i64:L2  i64:L9
       23  s77    op142                i64:L18  i64:L18  i64:K0=0
       24  s81    op184                i64:L18  i64:L18  i64:L7
       25  s85    op132 add            i64:L17  i64:L17  i64:L18
       26  s89    op163 assign         i64:L8  i64:L17
       27  s92    op98                 i64:L17  i64:L16  i64:K0=0
       28  s96    op159                i64:L17  i64:L9  i64:K4=4
       29  s100   op163 assign         i64:L9  i64:L17
       30  s103   op132 add            i64:L16  i64:L6  i64:L17
       31  s107   op192                i64:L17  i64:L8  i64:K23=32
       32  s111   op142                i64:L18  i64:L16  i64:K0=0
       33  s115   op132 add            i64:L17  i64:L17  i64:L18
       34  s119   op132 add            i64:L18  i64:L2  i64:L9
       35  s123   op142                i64:L18  i64:L18  i64:K0=0
       36  s127   op163 assign         i64:L19  i64:L7
       37  s130   op184                i64:L18  i64:L18  i64:L7
       38  s134   op132 add            i64:L17  i64:L17  i64:L18
       39  s138   op163 assign         i64:L9  i64:L17
       40  s141   op98                 i64:L17  i64:L16  i64:K0=0
       41  s145   op192                i64:L16  i64:L17  i64:K23=32
       42  s149   op163 assign         i64:L8  i64:L16
       43  s152   op132 add            i64:L16  i64:L3  i64:K2=2
       44  s156   op163 assign         i64:L3  i64:L16
       45  s159   op55                 i64:L16  i64:K23=32  i32*:K70=17  i32*:K81=46
       46  s164   op132 add            i64:L16  i64:L6  i64:K60=128
       47  s168   op163 assign         i64:L3  i64:L16
       48  s171   op142                i32:L17  i64:L16  i64:K0=0
       49  s175   op201                i32:L18  i64:L8
       50  s178   op132 add            i32:L17  i32:L17  i32:L18
       51  s182   op98                 i32:L17  i64:L16  i64:K0=0
       52  s186   op132 add            i64:L16  i64:L5  i64:K1=1
       53  s190   op163 assign         i64:L5  i64:L16
       54  s193   op55                 i64:L16  i64:K23=32  i32*:K9=8  i32*:K175=55
       55  s198   op4   call           i64:L16  i32:K10=18  i64:L0  i32:K0=0  i64:K60=128
       56  s201   op163 assign         i64:L3  i64:L16
       57  s204   op163 assign         i32:L11  i32:K613=2047
       58  s207   op37  br             i32:K296=59
       59  s209   op142                i32:L17  i64:L3  i64:K0=0
       60  s213   op163 assign         i32:L12  i32:L17
       61  s216   op202                i32:L17  i32:L17  i32:K1=1
       62  s220   op163 assign         i32:L13  i32:L17
       63  s223   op98                 i32:L17  i64:L3  i64:K0=0
       64  s227   op142                i32:L17  i64:L3  i64:K4=4
       65  s231   op163 assign         i32:L14  i32:L17
       66  s234   op202                i32:L17  i32:L17  i32:K1=1
       67  s238   op192                i32:L18  i32:L12  i32:K12=31
       68  s242   op159                i32:L17  i32:L17  i32:L18
       69  s246   op98                 i32:L17  i64:L3  i64:K4=4
       70  s250   op142                i32:L17  i64:L3  i64:K9=8
       71  s254   op163 assign         i32:L12  i32:L17
       72  s257   op202                i32:L17  i32:L17  i32:K1=1
       73  s261   op192                i32:L18  i32:L14  i32:K12=31
       74  s265   op159                i32:L17  i32:L17  i32:L18
       75  s269   op98                 i32:L17  i64:L3  i64:K9=8
       76  s273   op142                i32:L17  i64:L3  i64:K16=12
       77  s277   op163 assign         i32:L14  i32:L17
       78  s280   op202                i32:L17  i32:L17  i32:K1=1
       79  s284   op192                i32:L18  i32:L12  i32:K12=31
       80  s288   op159                i32:L17  i32:L17  i32:L18
       81  s292   op98                 i32:L17  i64:L3  i64:K16=12
       82  s296   op142                i32:L17  i64:L3  i64:K11=16
       83  s300   op163 assign         i32:L12  i32:L17
       84  s303   op202                i32:L17  i32:L17  i32:K1=1
       85  s307   op192                i32:L18  i32:L14  i32:K12=31
       86  s311   op159                i32:L17  i32:L17  i32:L18
       87  s315   op98                 i32:L17  i64:L3  i64:K11=16
       88  s319   op142                i32:L17  i64:L3  i64:K54=20
       89  s323   op163 assign         i32:L14  i32:L17
       90  s326   op202                i32:L17  i32:L17  i32:K1=1
       91  s330   op192                i32:L18  i32:L12  i32:K12=31
       92  s334   op159                i32:L17  i32:L17  i32:L18
       93  s338   op98                 i32:L17  i64:L3  i64:K54=20
       94  s342   op142                i32:L17  i64:L3  i64:K15=24
       95  s346   op163 assign         i32:L12  i32:L17
       96  s349   op202                i32:L17  i32:L17  i32:K1=1
       97  s353   op192                i32:L18  i32:L14  i32:K12=31
       98  s357   op159                i32:L17  i32:L17  i32:L18
       99  s361   op98                 i32:L17  i64:L3  i64:K15=24
      100  s365   op142                i32:L17  i64:L3  i64:K59=28
      101  s369   op163 assign         i32:L14  i32:L17
      102  s372   op202                i32:L17  i32:L17  i32:K1=1
      103  s376   op192                i32:L18  i32:L12  i32:K12=31
      104  s380   op159                i32:L17  i32:L17  i32:L18
      105  s384   op98                 i32:L17  i64:L3  i64:K59=28
      106  s388   op142                i32:L17  i64:L3  i64:K23=32
      107  s392   op163 assign         i32:L12  i32:L17
      108  s395   op202                i32:L17  i32:L17  i32:K1=1
      109  s399   op192                i32:L18  i32:L14  i32:K12=31
      110  s403   op159                i32:L17  i32:L17  i32:L18
      111  s407   op98                 i32:L17  i64:L3  i64:K23=32
      112  s411   op142                i32:L17  i64:L3  i64:K79=36
      113  s415   op163 assign         i32:L14  i32:L17
      114  s418   op202                i32:L17  i32:L17  i32:K1=1
      115  s422   op192                i32:L18  i32:L12  i32:K12=31
      116  s426   op159                i32:L17  i32:L17  i32:L18
      117  s430   op98                 i32:L17  i64:L3  i64:K79=36
      118  s434   op142                i32:L17  i64:L3  i64:K62=40
      119  s438   op163 assign         i32:L12  i32:L17
      120  s441   op202                i32:L17  i32:L17  i32:K1=1
      121  s445   op192                i32:L18  i32:L14  i32:K12=31
      122  s449   op159                i32:L17  i32:L17  i32:L18
      123  s453   op98                 i32:L17  i64:L3  i64:K62=40
      124  s457   op142                i32:L17  i64:L3  i64:K28=44
      125  s461   op163 assign         i32:L14  i32:L17
      126  s464   op202                i32:L17  i32:L17  i32:K1=1
      127  s468   op192                i32:L18  i32:L12  i32:K12=31
      128  s472   op159                i32:L17  i32:L17  i32:L18
      129  s476   op98                 i32:L17  i64:L3  i64:K28=44
      130  s480   op142                i32:L17  i64:L3  i64:K20=48
      131  s484   op163 assign         i32:L12  i32:L17
      132  s487   op202                i32:L17  i32:L17  i32:K1=1
      133  s491   op192                i32:L18  i32:L14  i32:K12=31
      134  s495   op159                i32:L17  i32:L17  i32:L18
      135  s499   op98                 i32:L17  i64:L3  i64:K20=48
      136  s503   op142                i32:L17  i64:L3  i64:K142=52
      137  s507   op163 assign         i32:L14  i32:L17
      138  s510   op202                i32:L17  i32:L17  i32:K1=1
      139  s514   op192                i32:L18  i32:L12  i32:K12=31
      140  s518   op159                i32:L17  i32:L17  i32:L18
      141  s522   op98                 i32:L17  i64:L3  i64:K142=52
      142  s526   op142                i32:L17  i64:L3  i64:K66=56
      143  s530   op163 assign         i32:L12  i32:L17
      144  s533   op202                i32:L17  i32:L17  i32:K1=1
      145  s537   op192                i32:L18  i32:L14  i32:K12=31
      146  s541   op159                i32:L17  i32:L17  i32:L18
      147  s545   op98                 i32:L17  i64:L3  i64:K66=56
      148  s549   op142                i32:L17  i64:L3  i64:K149=60
      149  s553   op163 assign         i32:L14  i32:L17
      150  s556   op202                i32:L17  i32:L17  i32:K1=1
      151  s560   op192                i32:L18  i32:L12  i32:K12=31
      152  s564   op159                i32:L17  i32:L17  i32:L18
      153  s568   op98                 i32:L17  i64:L3  i64:K149=60
      154  s572   op142                i32:L17  i64:L3  i64:K29=64
      155  s576   op163 assign         i32:L12  i32:L17
      156  s579   op202                i32:L17  i32:L17  i32:K1=1
      157  s583   op192                i32:L18  i32:L14  i32:K12=31
      158  s587   op159                i32:L17  i32:L17  i32:L18
      159  s591   op98                 i32:L17  i64:L3  i64:K29=64
      160  s595   op142                i32:L17  i64:L3  i64:K295=68
      161  s599   op163 assign         i32:L14  i32:L17
      162  s602   op202                i32:L17  i32:L17  i32:K1=1
      163  s606   op192                i32:L18  i32:L12  i32:K12=31
      164  s610   op159                i32:L17  i32:L17  i32:L18
      165  s614   op98                 i32:L17  i64:L3  i64:K295=68
      166  s618   op142                i32:L17  i64:L3  i64:K87=72
      167  s622   op163 assign         i32:L12  i32:L17
      168  s625   op202                i32:L17  i32:L17  i32:K1=1
      169  s629   op192                i32:L18  i32:L14  i32:K12=31
      170  s633   op159                i32:L17  i32:L17  i32:L18
      171  s637   op98                 i32:L17  i64:L3  i64:K87=72
      172  s641   op142                i32:L17  i64:L3  i64:K182=76
      173  s645   op163 assign         i32:L14  i32:L17
      174  s648   op202                i32:L17  i32:L17  i32:K1=1
      175  s652   op192                i32:L18  i32:L12  i32:K12=31
      176  s656   op159                i32:L17  i32:L17  i32:L18
      177  s660   op98                 i32:L17  i64:L3  i64:K182=76
      178  s664   op142                i32:L17  i64:L3  i64:K152=80
      179  s668   op163 assign         i32:L12  i32:L17
      180  s671   op202                i32:L17  i32:L17  i32:K1=1
      181  s675   op192                i32:L18  i32:L14  i32:K12=31
      182  s679   op159                i32:L17  i32:L17  i32:L18
      183  s683   op98                 i32:L17  i64:L3  i64:K152=80
      184  s687   op142                i32:L17  i64:L3  i64:K122=84
      185  s691   op163 assign         i32:L14  i32:L17
      186  s694   op202                i32:L17  i32:L17  i32:K1=1
      187  s698   op192                i32:L18  i32:L12  i32:K12=31
      188  s702   op159                i32:L17  i32:L17  i32:L18
      189  s706   op98                 i32:L17  i64:L3  i64:K122=84
      190  s710   op142                i32:L17  i64:L3  i64:K109=88
      191  s714   op163 assign         i32:L12  i32:L17
      192  s717   op202                i32:L17  i32:L17  i32:K1=1
      193  s721   op192                i32:L18  i32:L14  i32:K12=31
      194  s725   op159                i32:L17  i32:L17  i32:L18
      195  s729   op98                 i32:L17  i64:L3  i64:K109=88
      196  s733   op142                i32:L17  i64:L3  i64:K272=92
      197  s737   op163 assign         i32:L14  i32:L17
      198  s740   op202                i32:L17  i32:L17  i32:K1=1
      199  s744   op192                i32:L18  i32:L12  i32:K12=31
      200  s748   op159                i32:L17  i32:L17  i32:L18
      201  s752   op98                 i32:L17  i64:L3  i64:K272=92
      202  s756   op142                i32:L17  i64:L3  i64:K90=96
      203  s760   op163 assign         i32:L12  i32:L17
      204  s763   op202                i32:L17  i32:L17  i32:K1=1
      205  s767   op192                i32:L18  i32:L14  i32:K12=31
      206  s771   op159                i32:L17  i32:L17  i32:L18
      207  s775   op98                 i32:L17  i64:L3  i64:K90=96
      208  s779   op142                i32:L17  i64:L3  i64:K132=100
      209  s783   op163 assign         i32:L14  i32:L17
      210  s786   op202                i32:L17  i32:L17  i32:K1=1
      211  s790   op192                i32:L18  i32:L12  i32:K12=31
      212  s794   op159                i32:L17  i32:L17  i32:L18
      213  s798   op98                 i32:L17  i64:L3  i64:K132=100
      214  s802   op142                i32:L17  i64:L3  i64:K89=104
      215  s806   op163 assign         i32:L12  i32:L17
      216  s809   op202                i32:L17  i32:L17  i32:K1=1
      217  s813   op192                i32:L18  i32:L14  i32:K12=31
      218  s817   op159                i32:L17  i32:L17  i32:L18
      219  s821   op98                 i32:L17  i64:L3  i64:K89=104
      220  s825   op142                i32:L17  i64:L3  i64:K57=108
      221  s829   op163 assign         i32:L14  i32:L17
      222  s832   op202                i32:L17  i32:L17  i32:K1=1
      223  s836   op192                i32:L18  i32:L12  i32:K12=31
      224  s840   op159                i32:L17  i32:L17  i32:L18
      225  s844   op98                 i32:L17  i64:L3  i64:K57=108
      226  s848   op142                i32:L17  i64:L3  i64:K168=112
      227  s852   op163 assign         i32:L12  i32:L17
      228  s855   op202                i32:L17  i32:L17  i32:K1=1
      229  s859   op192                i32:L18  i32:L14  i32:K12=31
      230  s863   op159                i32:L17  i32:L17  i32:L18
      231  s867   op98                 i32:L17  i64:L3  i64:K168=112
      232  s871   op142                i32:L17  i64:L3  i64:K86=116
      233  s875   op163 assign         i32:L14  i32:L17
      234  s878   op202                i32:L17  i32:L17  i32:K1=1
      235  s882   op192                i32:L18  i32:L12  i32:K12=31
      236  s886   op159                i32:L17  i32:L17  i32:L18
      237  s890   op98                 i32:L17  i64:L3  i64:K86=116
      238  s894   op142                i32:L17  i64:L3  i64:K203=120
      239  s898   op163 assign         i32:L12  i32:L17
      240  s901   op202                i32:L17  i32:L17  i32:K1=1
      241  s905   op192                i32:L18  i32:L14  i32:K12=31
      242  s909   op159                i32:L17  i32:L17  i32:L18
      243  s913   op98                 i32:L17  i64:L3  i64:K203=120
      244  s917   op142                i32:L17  i64:L3  i64:K71=124
      245  s921   op163 assign         i32:L15  i32:L17
      246  s924   op202                i32:L17  i32:L17  i32:K1=1
      247  s928   op192                i32:L18  i32:L12  i32:K12=31
      248  s932   op159                i32:L17  i32:L17  i32:L18
      249  s936   op98                 i32:L17  i64:L3  i64:K71=124
      250  s940   op163 assign         i32:L14  i32:L11
      251  s943   op192                i32:L17  i32:L11  i32:K8=5
      252  s947   op10                 i64:L17  i32:L17
      253  s950   op202                i64:L17  i64:L17  i64:K2=2
      254  s954   op132 add            i64:L16  i64:L4  i64:L17
      255  s958   op142                i32:L16  i64:L16  i64:K0=0
      256  s962   op163 assign         i32:L17  i32:L11
      257  s965   op192                i32:L16  i32:L16  i32:L11
      258  s969   op91                 i32:L16  i32:L16  i32:K1=1
      259  s973   op22  br_if          i32:L16  i32:K391=263  i32:K294=260
      260  s977   op163 assign         i64:L9  i64:K12=31
      261  s980   op163 assign         i32:L16  i32:L15
      262  s983   op122                i32:L15  i32:K31=4294967295  i32*:K177=271  i32*:K290=274
      263  s988   op163 assign         i64:L16  i64:L3
      264  s991   op159                i32:L17  i32:L13  i32:K1=1
      265  s995   op98                 i32:L17  i64:L3  i64:K0=0
      266  s999   op37  br             i32:K294=260
      267  s1001  op132 add            i32:L16  i32:L14  i32:K31=4294967295
      268  s1005  op163 assign         i32:L11  i32:L16
      269  s1008  op163 assign         i32:L16  i32:L14
      270  s1011  op22  br_if          i32:L14  i32:K296=59  i32:K259=357
      271  s1015  op163 assign         i64:L6  i64:K0=0
      272  s1018  op163 assign         i64:L8  i64:K0=0
      273  s1021  op37  br             i32:K191=312
      274  s1023  op235 global.get     i64:L16  i32:K1=1
      275  s1026  op163 assign         i64:L6  i64:L16
      276  s1029  op202                i64:L17  i64:L9  i64:K2=2
      277  s1033  op163 assign         i64:L8  i64:L17
      278  s1036  op132 add            i64:L16  i64:L3  i64:L17
      279  s1040  op142                i32:L16  i64:L16  i64:K0=0
      280  s1044  op163 assign         i32:L11  i32:L16
      281  s1047  op132 add            i64:L17  i64:L6  i64:K205=176
      282  s1051  op163 assign         i64:L18  i64:L8
      283  s1054  op132 add            i64:L17  i64:L17  i64:L8
      284  s1058  op142                i32:L17  i64:L17  i64:K0=0
      285  s1062  op163 assign         i32:L12  i32:L17
      286  s1065  op110                i32:L16  i32:L17  i32*:K177=271  i32*:K440=287
      287  s1070  op163 assign         i32:L16  i32:L11
      288  s1073  op163 assign         i32:L17  i32:L12
      289  s1076  op20                 i32:L11  i32:L12  i32*:K223=267  i32*:K1684=290
      290  s1081  op235 global.get     i64:L16  i32:K1=1
      291  s1084  op163 assign         i64:L6  i64:L16
      292  s1087  op132 add            i64:L17  i64:L9  i64:K37=18446744073709551615
      293  s1091  op163 assign         i64:L7  i64:L17
      294  s1094  op202                i64:L17  i64:L17  i64:K2=2
      295  s1098  op163 assign         i64:L8  i64:L17
      296  s1101  op132 add            i64:L16  i64:L3  i64:L17
      297  s1105  op142                i32:L16  i64:L16  i64:K0=0
      298  s1109  op163 assign         i32:L11  i32:L16
      299  s1112  op132 add            i64:L17  i64:L6  i64:K205=176
      300  s1116  op163 assign         i64:L18  i64:L8
      301  s1119  op132 add            i64:L17  i64:L17  i64:L8
      302  s1123  op142                i32:L17  i64:L17  i64:K0=0
      303  s1127  op163 assign         i32:L12  i32:L17
      304  s1130  op110                i32:L16  i32:L17  i32*:K177=271  i32*:K1685=305
      305  s1135  op163 assign         i32:L16  i32:L11
      306  s1138  op163 assign         i32:L17  i32:L12
      307  s1141  op20                 i32:L11  i32:L12  i32*:K223=267  i32*:K1686=308
      308  s1146  op132 add            i64:L16  i64:L9  i64:K1687=18446744073709551614
      309  s1150  op163 assign         i64:L9  i64:L16
      310  s1153  op187                i32:L16  i64:L7
      311  s1156  op22  br_if          i32:L16  i32:K177=271  i32:K290=274
      312  s1160  op235 global.get     i64:L16  i32:K1=1
      313  s1163  op163 assign         i64:L7  i64:L16
      314  s1166  op132 add            i64:L16  i64:L4  i64:K39=256
      315  s1170  op202                i64:L17  i64:L6  i64:K2=2
      316  s1174  op163 assign         i64:L9  i64:L17
      317  s1177  op132 add            i64:L16  i64:L16  i64:L17
      318  s1181  op132 add            i64:L17  i64:L3  i64:L17
      319  s1185  op142                i32:L17  i64:L17  i64:K0=0
      320  s1189  op163 assign         i32:L11  i32:L17
      321  s1192  op132 add            i64:L19  i64:L7  i64:K205=176
      322  s1196  op163 assign         i64:L7  i64:L19
      323  s1199  op132 add            i64:L19  i64:L19  i64:L9
      324  s1203  op142                i64:L19  i64:L19  i64:K0=0
      325  s1207  op132 add            i64:L18  i64:L8  i64:L19
      326  s1211  op163 assign         i64:L8  i64:L18
      327  s1214  op201                i32:L18  i64:L18
      328  s1217  op65                 i32:L17  i32:L17  i32:L18
      329  s1221  op98                 i32:L17  i64:L16  i64:K0=0
      330  s1225  op132 add            i64:L16  i64:L4  i64:K39=256
      331  s1229  op159                i64:L17  i64:L9  i64:K4=4
      332  s1233  op163 assign         i64:L9  i64:L17
      333  s1236  op132 add            i64:L16  i64:L16  i64:L17
      334  s1240  op132 add            i64:L17  i64:L3  i64:L17
      335  s1244  op142                i32:L17  i64:L17  i64:K0=0
      336  s1248  op163 assign         i32:L12  i32:L17
      337  s1251  op10                 i64:L19  i32:L11
      338  s1254  op106                i32:L18  i64:L8  i64:L19
      339  s1258  op10                 i64:L18  i32:L18
      340  s1261  op132 add            i64:L19  i64:L7  i64:L9
      341  s1265  op142                i64:L19  i64:L19  i64:K0=0
      342  s1269  op132 add            i64:L18  i64:L18  i64:L19
      343  s1273  op163 assign         i64:L9  i64:L18
      344  s1276  op201                i32:L18  i64:L18
      345  s1279  op65                 i32:L17  i32:L17  i32:L18
      346  s1283  op98                 i32:L17  i64:L16  i64:K0=0
      347  s1287  op10                 i64:L17  i32:L12
      348  s1290  op106                i32:L16  i64:L9  i64:L17
      349  s1294  op10                 i64:L16  i32:L16
      350  s1297  op163 assign         i64:L8  i64:L16
      351  s1300  op132 add            i64:L16  i64:L6  i64:K2=2
      352  s1304  op163 assign         i64:L6  i64:L16
      353  s1307  op55                 i64:L16  i64:K23=32  i32*:K191=312  i32*:K1688=354
      354  s1312  op132 add            i64:L17  i64:L4  i64:K39=256
      355  s1316  op4   call           i64:L16  i32:K63=19  i64:L3  i64:L17  i64:K60=128
      356  s1319  op37  br             i32:K223=267
      357  s1321  op132 add            i64:L16  i64:L4  i64:K3=384
      358  s1325  op175                i32:K0=0  i64:L16
      359  s1328  op19  return         void:-
```
