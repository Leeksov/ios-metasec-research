# navi_pbc_1185 · func 4 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 4 |
| wasm function index | 24  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i32) -> void  [type 13]` |
| body size | 2,502 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#4 |

## Frame and locals

- locals: 26 in 4 groups — 11×i32, 0×i64, 15×i32, 0×i64
- frame: **1111 slots** (8888 bytes), from replaying `sub_31AC164`
- instructions: **311**
- index-stream entries: 312  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 25

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 95 | 30.5% | 24 | assign |
| `op132` | 55 | 17.7% | 32 | add |
| `op204` | 27 | 8.7% | 32 | load |
| `op21` | 21 | 6.8% | 32 |  |
| `op37` | 15 | 4.8% | 16 | br |
| `op44` | 12 | 3.9% | 32 | store |
| `op91` | 10 | 3.2% | 32 |  |
| `op192` | 9 | 2.9% | 32 |  |
| `op159` | 9 | 2.9% | 32 |  |
| `op202` | 9 | 2.9% | 32 |  |
| `op55` | 7 | 2.3% | 40 |  |
| `op235` | 6 | 1.9% | 24 | global.get |
| `op22` | 6 | 1.9% | 32 | br_if |
| `op10` | 5 | 1.6% | 24 |  |
| `op4` | 4 | 1.3% | 24 | call |
| `op180` | 4 | 1.3% | 32 |  |
| `op201` | 3 | 1.0% | 24 |  |
| `op234` | 3 | 1.0% | 40 |  |
| `op133` | 3 | 1.0% | 32 |  |
| `op152` | 2 | 0.6% | 40 |  |
| `op175` | 2 | 0.6% | 24 |  |
| `op19` | 1 | 0.3% | 16 | return |
| `op20` | 1 | 0.3% | 40 |  |
| `op78` | 1 | 0.3% | 40 |  |
| `op65` | 1 | 0.3% | 32 |  |

## Calls

4 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 35 | s120 | `op4` | void | `func28` | `(i64, i32, i64, i32) -> void` | 11, 5, 13, 23 |
| 39 | s135 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 3, 0, 74 |
| 51 | s176 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 4, 0, 7 |
| 309 | s1106 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 11, 4, 7 |

Callees, by frequency: `env.memcpy`×2, `func28`×1, `env.memset`×1

## Returns

`op19` (return) at instruction(s): [10]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L11  i32:K0=0
        1  s3     op65                 i64:L11  i64:L11  i64:K338=1056
        2  s7     op163 assign         i64:L3  i64:L11
        3  s10    op175                i32:K0=0  i64:L11
        4  s13    op235 global.get     i64:L11  i32:K1=1
        5  s16    op163 assign         i64:L4  i64:L11
        6  s19    op163 assign         i64:L11  i64:L0
        7  s22    op22  br_if          i64:L0  i32:K43=11  i32:K9=8
        8  s26    op132 add            i64:L11  i64:L3  i64:K338=1056
        9  s30    op175                i32:K0=0  i64:L11
       10  s33    op19  return         void:-
       11  s35    op163 assign         i64:L11  i64:L1
       12  s38    op22  br_if          i64:L1  i32:K65=13  i32:K9=8
       13  s42    op132 add            i32:L11  i32:L2  i32:K1562=4294966295
       14  s46    op20                 i32:L11  i32:K1563=4294966296  i32*:K9=8  i32*:K5=15
       15  s51    op132 add            i64:L11  i64:L4  i64:K153=336
       16  s55    op163 assign         i64:L4  i64:L11
       17  s58    op204 load           i32:L11  i64:L11  i64:K0=0
       18  s62    op91                 i32:L11  i32:L11  i32:K33=255
       19  s66    op22  br_if          i32:L11  i32:K54=20  i32:K9=8
       20  s70    op163 assign         i32:L5  i32:K0=0
       21  s73    op37  br             i32:K117=22
       22  s75    op132 add            i32:L11  i32:L5  i32:K1=1
       23  s79    op163 assign         i32:L5  i32:L11
       24  s82    op204 load           i32:L11  i64:L4  i64:K1=1
       25  s86    op163 assign         i32:L6  i32:L11
       26  s89    op132 add            i64:L11  i64:L4  i64:K1=1
       27  s93    op163 assign         i64:L4  i64:L11
       28  s96    op163 assign         i32:L11  i32:L6
       29  s99    op22  br_if          i32:L6  i32:K117=22  i32:K26=30
       30  s103   op235 global.get     i64:L11  i32:K1=1
       31  s106   op163 assign         i64:L4  i64:L11
       32  s109   op132 add            i64:L11  i64:L11  i64:K153=336
       33  s113   op163 assign         i32:L12  i32:L5
       34  s116   op132 add            i64:L13  i64:L3  i64:K74=1024
       35  s120   op4   call           void:-  i32:K59=28  i64:L11  i32:L5  i64:L13  i32:K23=32
       36  s123   op132 add            i64:L11  i64:L4  i64:K172=592
       37  s127   op180                i64:K336=1157159078456920585  i64:L11  i64:K9=8
       38  s131   op180                i64:K335=578437695752307201  i64:L11  i64:K0=0
       39  s135   op4   call           i64:L11  i32:K10=18  i64:L3  i32:K0=0  i64:K74=1024
       40  s138   op163 assign         i64:L4  i64:L11
       41  s141   op10                 i64:L11  i32:L2
       42  s144   op163 assign         i64:L7  i64:L11
       43  s147   op163 assign         i32:L11  i32:L2
       44  s150   op22  br_if          i32:L2  i32:K113=49  i32:K64=45
       45  s154   op180                i64:K336=1157159078456920585  i64:L1  i64:K9=8
       46  s158   op180                i64:K335=578437695752307201  i64:L1  i64:K0=0
       47  s162   op163 assign         i32:L11  i32:L2
       48  s165   op78                 i32:L2  i32:K1=1  i32*:K171=53  i32*:K175=55
       49  s170   op163 assign         i64:L12  i64:L0
       50  s173   op163 assign         i64:L13  i64:L7
       51  s176   op4   call           i64:L11  i32:K63=19  i64:L4  i64:L0  i64:L7
       52  s179   op37  br             i32:K64=45
       53  s181   op163 assign         i32:L11  i32:L2
       54  s184   op22  br_if          i32:L2  i32:K1569=306  i32:K9=8
       55  s188   op132 add            i32:L11  i32:L2  i32:K31=4294967295
       56  s192   op10                 i64:L11  i32:L11
       57  s195   op163 assign         i64:L8  i64:L11
       58  s198   op204 load           i32:L11  i64:L4  i64:K74=1024
       59  s202   op163 assign         i32:L6  i32:L11
       60  s205   op204 load           i32:L12  i64:L4  i64:K0=0
       61  s209   op163 assign         i32:L5  i32:L12
       62  s212   op202                i32:L12  i32:L12  i32:K1=1
       63  s216   op192                i32:L13  i32:L5  i32:K13=7
       64  s220   op159                i32:L12  i32:L12  i32:L13
       65  s224   op21                 i32:L11  i32:L11  i32:L12
       66  s228   op163 assign         i32:L5  i32:L11
       67  s231   op163 assign         i32:L11  i32:L2
       68  s234   op55                 i32:L2  i32:K1=1  i32*:K1570=71  i32*:K152=80
       69  s239   op163 assign         i64:L0  i64:K0=0
       70  s242   op37  br             i32:K86=116
       71  s244   op163 assign         i64:L11  i64:L4
       72  s247   op204 load           i32:L12  i64:L4  i64:K1=1
       73  s251   op163 assign         i32:L13  i32:L5
       74  s254   op21                 i32:L12  i32:L12  i32:L5
       75  s258   op132 add            i32:L12  i32:L12  i32:K34=85
       76  s262   op163 assign         i32:L5  i32:L12
       77  s265   op44  store          i32:L12  i64:L4  i64:K0=0
       78  s269   op163 assign         i64:L0  i64:K1=1
       79  s272   op37  br             i32:K122=84
       80  s274   op163 assign         i64:L11  i64:L4
       81  s277   op132 add            i32:L12  i32:L5  i32:K34=85
       82  s281   op44  store          i32:L12  i64:L4  i64:K0=0
       83  s285   op37  br             i32:K333=69
       84  s287   op132 add            i64:L11  i64:L4  i64:K74=1024
       85  s291   op201                i32:L12  i64:L0
       86  s294   op133                i32:L12  i32:L12  i32:K23=32
       87  s298   op10                 i64:L12  i32:L12
       88  s301   op132 add            i64:L11  i64:L11  i64:L12
       89  s305   op204 load           i32:L11  i64:L11  i64:K0=0
       90  s309   op21                 i32:L11  i32:L11  i32:L5
       91  s313   op132 add            i64:L12  i64:L4  i64:L0
       92  s317   op163 assign         i64:L9  i64:L12
       93  s320   op204 load           i32:L12  i64:L12  i64:K0=0
       94  s324   op163 assign         i32:L5  i32:L12
       95  s327   op202                i32:L12  i32:L12  i32:K1=1
       96  s331   op192                i32:L13  i32:L5  i32:K13=7
       97  s335   op159                i32:L12  i32:L12  i32:L13
       98  s339   op21                 i32:L11  i32:L11  i32:L12
       99  s343   op163 assign         i32:L5  i32:L11
      100  s346   op163 assign         i64:L11  i64:L0
      101  s349   op163 assign         i64:L12  i64:L8
      102  s352   op234                i64:L0  i64:L8  i32*:K199=103  i32*:K110=110
      103  s357   op132 add            i32:L12  i32:L5  i32:K34=85
      104  s361   op163 assign         i32:L5  i32:L12
      105  s364   op44  store          i32:L12  i64:L9  i64:K0=0
      106  s368   op132 add            i64:L11  i64:L0  i64:K1=1
      107  s372   op163 assign         i64:L0  i64:L11
      108  s375   op163 assign         i64:L12  i64:L7
      109  s378   op55                 i64:L11  i64:L7  i32*:K122=84  i32*:K333=69
      110  s383   op132 add            i64:L11  i64:L9  i64:K1=1
      111  s387   op204 load           i32:L11  i64:L11  i64:K0=0
      112  s391   op163 assign         i32:L12  i32:L5
      113  s394   op21                 i32:L11  i32:L11  i32:L5
      114  s398   op163 assign         i32:L5  i32:L11
      115  s401   op37  br             i32:K199=103
      116  s403   op132 add            i64:L11  i64:L4  i64:L0
      117  s407   op163 assign         i64:L9  i64:L11
      118  s410   op235 global.get     i64:L12  i32:K1=1
      119  s413   op132 add            i64:L12  i64:L12  i64:K172=592
      120  s417   op91                 i64:L13  i64:L0  i64:K5=15
      121  s421   op132 add            i64:L12  i64:L12  i64:L13
      122  s425   op204 load           i32:L12  i64:L12  i64:K0=0
      123  s429   op132 add            i64:L13  i64:L4  i64:K74=1024
      124  s433   op91                 i64:L14  i64:L0  i64:K12=31
      125  s437   op132 add            i64:L13  i64:L13  i64:L14
      126  s441   op204 load           i32:L13  i64:L13  i64:K0=0
      127  s445   op21                 i32:L12  i32:L12  i32:L13
      128  s449   op204 load           i32:L13  i64:L11  i64:K0=0
      129  s453   op21                 i32:L12  i32:L12  i32:L13
      130  s457   op163 assign         i32:L5  i32:L12
      131  s460   op202                i32:L12  i32:L12  i32:K2=2
      132  s464   op91                 i32:L13  i32:L5  i32:K242=192
      133  s468   op192                i32:L13  i32:L13  i32:K17=6
      134  s472   op159                i32:L12  i32:L12  i32:L13
      135  s476   op44  store          i32:L12  i64:L11  i64:K0=0
      136  s480   op132 add            i64:L11  i64:L0  i64:K1=1
      137  s484   op163 assign         i64:L0  i64:L11
      138  s487   op163 assign         i64:L12  i64:L7
      139  s490   op55                 i64:L11  i64:L7  i32*:K86=116  i32*:K249=140
      140  s495   op204 load           i32:L12  i64:L4  i64:K0=0
      141  s499   op163 assign         i32:L5  i32:L12
      142  s502   op202                i32:L12  i32:L12  i32:K1=1
      143  s506   op192                i32:L13  i32:L5  i32:K13=7
      144  s510   op159                i32:L12  i32:L12  i32:L13
      145  s514   op21                 i32:L11  i32:L6  i32:L12
      146  s518   op163 assign         i32:L5  i32:L11
      147  s521   op163 assign         i32:L11  i32:L2
      148  s524   op152                i32:L2  i32:K1=1  i32*:K1574=151  i32*:K268=155
      149  s529   op163 assign         i64:L9  i64:K0=0
      150  s532   op37  br             i32:K331=196
      151  s534   op163 assign         i64:L11  i64:L4
      152  s537   op132 add            i32:L12  i32:L5  i32:K34=85
      153  s541   op44  store          i32:L12  i64:L4  i64:K0=0
      154  s545   op37  br             i32:K330=149
      155  s547   op163 assign         i64:L11  i64:L4
      156  s550   op204 load           i32:L12  i64:L4  i64:K1=1
      157  s554   op163 assign         i32:L13  i32:L5
      158  s557   op21                 i32:L12  i32:L12  i32:L5
      159  s561   op132 add            i32:L12  i32:L12  i32:K34=85
      160  s565   op163 assign         i32:L5  i32:L12
      161  s568   op44  store          i32:L12  i64:L4  i64:K0=0
      162  s572   op163 assign         i64:L0  i64:K1=1
      163  s575   op37  br             i32:K329=164
      164  s577   op132 add            i64:L11  i64:L4  i64:K74=1024
      165  s581   op201                i32:L12  i64:L0
      166  s584   op133                i32:L12  i32:L12  i32:K23=32
      167  s588   op10                 i64:L12  i32:L12
      168  s591   op132 add            i64:L11  i64:L11  i64:L12
      169  s595   op204 load           i32:L11  i64:L11  i64:K0=0
      170  s599   op21                 i32:L11  i32:L11  i32:L5
      171  s603   op132 add            i64:L12  i64:L4  i64:L0
      172  s607   op163 assign         i64:L9  i64:L12
      173  s610   op204 load           i32:L12  i64:L12  i64:K0=0
      174  s614   op163 assign         i32:L5  i32:L12
      175  s617   op202                i32:L12  i32:L12  i32:K1=1
      176  s621   op192                i32:L13  i32:L5  i32:K13=7
      177  s625   op159                i32:L12  i32:L12  i32:L13
      178  s629   op21                 i32:L11  i32:L11  i32:L12
      179  s633   op163 assign         i32:L5  i32:L11
      180  s636   op163 assign         i64:L11  i64:L0
      181  s639   op163 assign         i64:L12  i64:L8
      182  s642   op234                i64:L0  i64:L8  i32*:K328=183  i32*:K1579=190
      183  s647   op132 add            i32:L12  i32:L5  i32:K34=85
      184  s651   op163 assign         i32:L5  i32:L12
      185  s654   op44  store          i32:L12  i64:L9  i64:K0=0
      186  s658   op132 add            i64:L11  i64:L0  i64:K1=1
      187  s662   op163 assign         i64:L0  i64:L11
      188  s665   op163 assign         i64:L12  i64:L7
      189  s668   op55                 i64:L11  i64:L7  i32*:K329=164  i32*:K330=149
      190  s673   op132 add            i64:L11  i64:L9  i64:K1=1
      191  s677   op204 load           i32:L11  i64:L11  i64:K0=0
      192  s681   op163 assign         i32:L12  i32:L5
      193  s684   op21                 i32:L11  i32:L11  i32:L5
      194  s688   op163 assign         i32:L5  i32:L11
      195  s691   op37  br             i32:K328=183
      196  s693   op132 add            i64:L11  i64:L4  i64:L9
      197  s697   op163 assign         i64:L10  i64:L11
      198  s700   op235 global.get     i64:L12  i32:K1=1
      199  s703   op132 add            i64:L12  i64:L12  i64:K172=592
      200  s707   op132 add            i64:L13  i64:L9  i64:K1=1
      201  s711   op163 assign         i64:L0  i64:L13
      202  s714   op91                 i64:L13  i64:L13  i64:K5=15
      203  s718   op132 add            i64:L12  i64:L12  i64:L13
      204  s722   op204 load           i32:L12  i64:L12  i64:K0=0
      205  s726   op132 add            i64:L13  i64:L4  i64:K74=1024
      206  s730   op91                 i64:L14  i64:L0  i64:K12=31
      207  s734   op132 add            i64:L13  i64:L13  i64:L14
      208  s738   op204 load           i32:L13  i64:L13  i64:K0=0
      209  s742   op21                 i32:L12  i32:L12  i32:L13
      210  s746   op204 load           i32:L13  i64:L11  i64:K0=0
      211  s750   op21                 i32:L12  i32:L12  i32:L13
      212  s754   op163 assign         i32:L5  i32:L12
      213  s757   op202                i32:L12  i32:L12  i32:K2=2
      214  s761   op91                 i32:L13  i32:L5  i32:K242=192
      215  s765   op192                i32:L13  i32:L13  i32:K17=6
      216  s769   op159                i32:L12  i32:L12  i32:L13
      217  s773   op132 add            i32:L12  i32:L12  i32:K1=1
      218  s777   op44  store          i32:L12  i64:L11  i64:K0=0
      219  s781   op163 assign         i64:L9  i64:L0
      220  s784   op163 assign         i64:L11  i64:L0
      221  s787   op163 assign         i64:L12  i64:L7
      222  s790   op55                 i64:L0  i64:L7  i32*:K331=196  i32*:K221=223
      223  s795   op204 load           i32:L12  i64:L4  i64:K0=0
      224  s799   op163 assign         i32:L5  i32:L12
      225  s802   op202                i32:L12  i32:L12  i32:K1=1
      226  s806   op192                i32:L13  i32:L5  i32:K13=7
      227  s810   op159                i32:L12  i32:L12  i32:L13
      228  s814   op21                 i32:L11  i32:L6  i32:L12
      229  s818   op163 assign         i32:L5  i32:L11
      230  s821   op163 assign         i32:L11  i32:L2
      231  s824   op152                i32:L2  i32:K1=1  i32*:K231=234  i32*:K183=238
      232  s829   op163 assign         i64:L0  i64:K0=0
      233  s832   op37  br             i32:K327=279
      234  s834   op163 assign         i64:L11  i64:L4
      235  s837   op132 add            i32:L12  i32:L5  i32:K34=85
      236  s841   op44  store          i32:L12  i64:L4  i64:K0=0
      237  s845   op37  br             i32:K181=232
      238  s847   op163 assign         i64:L11  i64:L4
      239  s850   op204 load           i32:L12  i64:L4  i64:K1=1
      240  s854   op163 assign         i32:L13  i32:L5
      241  s857   op21                 i32:L12  i32:L12  i32:L5
      242  s861   op132 add            i32:L12  i32:L12  i32:K34=85
      243  s865   op163 assign         i32:L5  i32:L12
      244  s868   op44  store          i32:L12  i64:L4  i64:K0=0
      245  s872   op163 assign         i64:L0  i64:K1=1
      246  s875   op37  br             i32:K194=247
      247  s877   op132 add            i64:L11  i64:L4  i64:K74=1024
      248  s881   op201                i32:L12  i64:L0
      249  s884   op133                i32:L12  i32:L12  i32:K23=32
      250  s888   op10                 i64:L12  i32:L12
      251  s891   op132 add            i64:L11  i64:L11  i64:L12
      252  s895   op204 load           i32:L11  i64:L11  i64:K0=0
      253  s899   op21                 i32:L11  i32:L11  i32:L5
      254  s903   op132 add            i64:L12  i64:L4  i64:L0
      255  s907   op163 assign         i64:L9  i64:L12
      256  s910   op204 load           i32:L12  i64:L12  i64:K0=0
      257  s914   op163 assign         i32:L5  i32:L12
      258  s917   op202                i32:L12  i32:L12  i32:K1=1
      259  s921   op192                i32:L13  i32:L5  i32:K13=7
      260  s925   op159                i32:L12  i32:L12  i32:L13
      261  s929   op21                 i32:L11  i32:L11  i32:L12
      262  s933   op163 assign         i32:L5  i32:L11
      263  s936   op163 assign         i64:L11  i64:L0
      264  s939   op163 assign         i64:L12  i64:L8
      265  s942   op234                i64:L0  i64:L8  i32*:K326=266  i32*:K1582=273
      266  s947   op132 add            i32:L12  i32:L5  i32:K34=85
      267  s951   op163 assign         i32:L5  i32:L12
      268  s954   op44  store          i32:L12  i64:L9  i64:K0=0
      269  s958   op132 add            i64:L11  i64:L0  i64:K1=1
      270  s962   op163 assign         i64:L0  i64:L11
      271  s965   op163 assign         i64:L12  i64:L7
      272  s968   op55                 i64:L11  i64:L7  i32*:K194=247  i32*:K181=232
      273  s973   op132 add            i64:L11  i64:L9  i64:K1=1
      274  s977   op204 load           i32:L11  i64:L11  i64:K0=0
      275  s981   op163 assign         i32:L12  i32:L5
      276  s984   op21                 i32:L11  i32:L11  i32:L5
      277  s988   op163 assign         i32:L5  i32:L11
      278  s991   op37  br             i32:K326=266
      279  s993   op132 add            i64:L11  i64:L4  i64:L0
      280  s997   op163 assign         i64:L9  i64:L11
      281  s1000  op235 global.get     i64:L12  i32:K1=1
      282  s1003  op132 add            i64:L12  i64:L12  i64:K172=592
      283  s1007  op132 add            i64:L13  i64:L0  i64:K2=2
      284  s1011  op163 assign         i64:L10  i64:L13
      285  s1014  op91                 i64:L13  i64:L13  i64:K5=15
      286  s1018  op132 add            i64:L12  i64:L12  i64:L13
      287  s1022  op204 load           i32:L12  i64:L12  i64:K0=0
      288  s1026  op132 add            i64:L13  i64:L4  i64:K74=1024
      289  s1030  op91                 i64:L14  i64:L10  i64:K12=31
      290  s1034  op132 add            i64:L13  i64:L13  i64:L14
      291  s1038  op204 load           i32:L13  i64:L13  i64:K0=0
      292  s1042  op21                 i32:L12  i32:L12  i32:L13
      293  s1046  op204 load           i32:L13  i64:L11  i64:K0=0
      294  s1050  op21                 i32:L12  i32:L12  i32:L13
      295  s1054  op163 assign         i32:L5  i32:L12
      296  s1057  op202                i32:L12  i32:L12  i32:K2=2
      297  s1061  op91                 i32:L13  i32:L5  i32:K242=192
      298  s1065  op192                i32:L13  i32:L13  i32:K17=6
      299  s1069  op159                i32:L12  i32:L12  i32:L13
      300  s1073  op132 add            i32:L12  i32:L12  i32:K2=2
      301  s1077  op44  store          i32:L12  i64:L11  i64:K0=0
      302  s1081  op132 add            i64:L11  i64:L0  i64:K1=1
      303  s1085  op163 assign         i64:L0  i64:L11
      304  s1088  op163 assign         i64:L12  i64:L7
      305  s1091  op55                 i64:L11  i64:L7  i32*:K327=279  i32*:K171=53
      306  s1096  op132 add            i64:L11  i64:L1  i64:K11=16
      307  s1100  op163 assign         i64:L12  i64:L4
      308  s1103  op163 assign         i64:L13  i64:L7
      309  s1106  op4   call           i64:L11  i32:K63=19  i64:L11  i64:L4  i64:L7
      310  s1109  op37  br             i32:K9=8
```
