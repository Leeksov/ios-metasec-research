# navi_pbc_1105 · func 4 · (internal)

| | |
|---|---|
| build | `navi_pbc_1105` |
| local index | 4 |
| wasm function index | 23  (after 19 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i32) -> void  [type 14]` |
| body size | 3,314 bytes |
| record XOR key | 0x68 (shared by all sections) |

## Frame and locals

- locals: 36 in 4 groups — 16×i32, 0×i64, 20×i32, 0×i64
- frame: **1451 slots** (11608 bytes), from replaying `sub_31AC164`
- instructions: **410**
- index-stream entries: 416  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 31

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 130 | 31.7% | 24 | assign |
| `op132` | 67 | 16.3% | 32 | add |
| `op21` | 32 | 7.8% | 32 |  |
| `op37` | 27 | 6.6% | 16 | br |
| `op204` | 27 | 6.6% | 32 | load |
| `op44` | 13 | 3.2% | 32 | store |
| `op55` | 11 | 2.7% | 40 |  |
| `op91` | 11 | 2.7% | 32 |  |
| `op159` | 9 | 2.2% | 32 |  |
| `op136` | 9 | 2.2% | 32 |  |
| `op192` | 9 | 2.2% | 32 |  |
| `op202` | 9 | 2.2% | 32 |  |
| `op22` | 7 | 1.7% | 32 | br_if |
| `op235` | 7 | 1.7% | 24 | global.get |
| `op10` | 6 | 1.5% | 24 |  |
| `op201` | 5 | 1.2% | 24 |  |
| `op180` | 4 | 1.0% | 32 |  |
| `op70` | 4 | 1.0% | 40 |  |
| `op234` | 3 | 0.7% | 40 |  |
| `op4` | 3 | 0.7% | 24 | call |
| `op133` | 3 | 0.7% | 32 |  |
| `op224` | 3 | 0.7% | 32 |  |
| `op175` | 2 | 0.5% | 24 |  |
| `op152` | 2 | 0.5% | 40 |  |
| `op65` | 1 | 0.2% | 32 |  |
| `op178` | 1 | 0.2% | 24 |  |
| `op122` | 1 | 0.2% | 40 |  |
| `op158` | 1 | 0.2% | 40 |  |
| `op19` | 1 | 0.2% | 16 | return |
| `op3` | 1 | 0.2% | 32 |  |
| `op83` | 1 | 0.2% | 24 |  |

## Calls

3 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 125 | s433 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 3, 0, 40 |
| 142 | s489 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 4, 0, 13 |
| 408 | s1446 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 16, 4, 13 |

Callees, by frequency: `env.memcpy`×2, `env.memset`×1

## Returns

`op19` (return) at instruction(s): [131]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L16  i32:K0=0
        1  s3     op65                 i64:L16  i64:L16  i64:K231=1056
        2  s7     op163 assign         i64:L3  i64:L16
        3  s10    op175                i32:K0=0  i64:L16
        4  s13    op235 global.get     i64:L16  i32:K1=1
        5  s16    op132 add            i64:L16  i64:L16  i64:K114=208
        6  s20    op163 assign         i64:L4  i64:L16
        7  s23    op204 load           i32:L16  i64:L16  i64:K0=0
        8  s27    op22  br_if          i32:L16  i32:K29=16  i32:K22=11
        9  s31    op163 assign         i64:L4  i64:K0=0
       10  s34    op37  br             i32:K230=71
       11  s36    op163 assign         i32:L8  i32:K226=3144134277
       12  s39    op163 assign         i32:L6  i32:K225=1779033703
       13  s42    op163 assign         i32:L9  i32:K224=1013904242
       14  s45    op163 assign         i32:L10  i32:K222=2773480762
       15  s48    op37  br             i32:K58=9
       16  s50    op163 assign         i32:L5  i32:K0=0
       17  s53    op37  br             i32:K34=18
       18  s55    op132 add            i32:L16  i32:L5  i32:K1=1
       19  s59    op163 assign         i32:L5  i32:L16
       20  s62    op204 load           i32:L16  i64:L4  i64:K1=1
       21  s66    op163 assign         i32:L6  i32:L16
       22  s69    op132 add            i64:L16  i64:L4  i64:K1=1
       23  s73    op163 assign         i64:L4  i64:L16
       24  s76    op163 assign         i32:L16  i32:L6
       25  s79    op22  br_if          i32:L6  i32:K34=18  i32:K14=26
       26  s83    op10                 i64:L16  i32:L5
       27  s86    op163 assign         i64:L7  i64:L16
       28  s89    op163 assign         i32:L8  i32:K226=3144134277
       29  s92    op163 assign         i32:L6  i32:K225=1779033703
       30  s95    op163 assign         i32:L9  i32:K224=1013904242
       31  s98    op163 assign         i32:L10  i32:K222=2773480762
       32  s101   op163 assign         i64:L4  i64:K0=0
       33  s104   op37  br             i32:K50=34
       34  s106   op235 global.get     i64:L16  i32:K1=1
       35  s109   op132 add            i64:L16  i64:L16  i64:K114=208
       36  s113   op163 assign         i64:L17  i64:L4
       37  s116   op132 add            i64:L16  i64:L16  i64:L4
       38  s120   op3                  i32:L16  i64:L16  i64:K0=0
       39  s124   op163 assign         i32:L5  i32:L16
       40  s127   op91                 i64:L16  i64:L4  i64:K7=3
       41  s131   op201                i32:L16  i64:L16
       42  s134   op178                i32:L16  i32:K7=3  i32:K890=65  i32:K891=59  i32:K177=53  i32:K17=47
       43  s137   op132 add            i64:L16  i64:L4  i64:K1=1
       44  s141   op163 assign         i64:L4  i64:L16
       45  s144   op163 assign         i64:L17  i64:L7
       46  s147   op55                 i64:L16  i64:L7  i32*:K50=34  i32*:K58=9
       47  s152   op136                i32:L16  i32:L10  i32:K10=5
       48  s156   op163 assign         i32:L17  i32:L5
       49  s159   op21                 i32:L16  i32:L16  i32:L5
       50  s163   op132 add            i32:L16  i32:L16  i32:K131=2654435769
       51  s167   op163 assign         i32:L10  i32:L16
       52  s170   op37  br             i32:K61=43
       53  s172   op136                i32:L16  i32:L9  i32:K10=5
       54  s176   op163 assign         i32:L17  i32:L5
       55  s179   op21                 i32:L16  i32:L16  i32:L5
       56  s183   op132 add            i32:L16  i32:L16  i32:K131=2654435769
       57  s187   op163 assign         i32:L9  i32:L16
       58  s190   op37  br             i32:K61=43
       59  s192   op136                i32:L16  i32:L8  i32:K10=5
       60  s196   op163 assign         i32:L17  i32:L5
       61  s199   op21                 i32:L16  i32:L16  i32:L5
       62  s203   op132 add            i32:L16  i32:L16  i32:K131=2654435769
       63  s207   op163 assign         i32:L8  i32:L16
       64  s210   op37  br             i32:K61=43
       65  s212   op136                i32:L16  i32:L6  i32:K10=5
       66  s216   op163 assign         i32:L17  i32:L5
       67  s219   op21                 i32:L16  i32:L16  i32:L5
       68  s223   op132 add            i32:L16  i32:L16  i32:K131=2654435769
       69  s227   op163 assign         i32:L6  i32:L16
       70  s230   op37  br             i32:K61=43
       71  s232   op132 add            i64:L16  i64:L3  i64:K40=1024
       72  s236   op132 add            i64:L16  i64:L16  i64:L4
       73  s240   op201                i32:L18  i64:L4
       74  s243   op91                 i32:L18  i32:L18  i32:K7=3
       75  s247   op163 assign         i32:L5  i32:L18
       76  s250   op224                i32:L18  i32:L18  i32:K1=1
       77  s254   op70                 i32:L17  i32:L18  i32:L8  i32:K0=0
       78  s259   op70                 i32:L18  i32:L5  i32:K0=0  i32:L6
       79  s264   op21                 i32:L17  i32:L17  i32:L18
       80  s268   op224                i32:L19  i32:L5  i32:K2=2
       81  s272   op70                 i32:L18  i32:L19  i32:L9  i32:K0=0
       82  s277   op21                 i32:L17  i32:L17  i32:L18
       83  s281   op21                 i32:L18  i32:L6  i32:L8
       84  s285   op21                 i32:L18  i32:L18  i32:L9
       85  s289   op21                 i32:L18  i32:L18  i32:L10
       86  s293   op136                i32:L18  i32:L18  i32:K55=13
       87  s297   op132 add            i32:L18  i32:L18  i32:K894=2246822519
       88  s301   op21                 i32:L17  i32:L17  i32:L18
       89  s305   op163 assign         i32:L11  i32:L17
       90  s308   op21                 i32:L17  i32:L17  i32:L10
       91  s312   op163 assign         i32:L12  i32:L17
       92  s315   op163 assign         i32:L18  i32:L11
       93  s318   op224                i32:L19  i32:L5  i32:K7=3
       94  s322   op70                 i32:L17  i32:L19  i32:L17  i32:L11
       95  s327   op44  store          i32:L17  i64:L16  i64:K0=0
       96  s331   op163 assign         i32:L16  i32:L5
       97  s334   op22  br_if          i32:L5  i32:K33=101  i32:K149=103
       98  s338   op132 add            i64:L16  i64:L4  i64:K1=1
       99  s342   op163 assign         i64:L4  i64:L16
      100  s345   op55                 i64:L16  i64:K32=32  i32*:K230=71  i32*:K117=121
      101  s350   op163 assign         i32:L16  i32:L5
      102  s353   op55                 i32:L5  i32:K1=1  i32*:K56=107  i32*:K45=109
      103  s358   op136                i32:L17  i32:L6  i32:K68=29
      104  s362   op132 add            i32:L16  i32:L11  i32:L17
      105  s366   op163 assign         i32:L6  i32:L16
      106  s369   op37  br             i32:K113=98
      107  s371   op163 assign         i32:L16  i32:L5
      108  s374   op55                 i32:L5  i32:K2=2  i32*:K895=113  i32*:K358=117
      109  s379   op136                i32:L17  i32:L8  i32:K68=29
      110  s383   op132 add            i32:L16  i32:L11  i32:L17
      111  s387   op163 assign         i32:L8  i32:L16
      112  s390   op37  br             i32:K113=98
      113  s392   op136                i32:L17  i32:L10  i32:K68=29
      114  s396   op132 add            i32:L16  i32:L12  i32:L17
      115  s400   op163 assign         i32:L10  i32:L16
      116  s403   op37  br             i32:K113=98
      117  s405   op136                i32:L17  i32:L9  i32:K68=29
      118  s409   op132 add            i32:L16  i32:L11  i32:L17
      119  s413   op163 assign         i32:L9  i32:L16
      120  s416   op37  br             i32:K113=98
      121  s418   op235 global.get     i64:L16  i32:K1=1
      122  s421   op132 add            i64:L16  i64:L16  i64:K127=464
      123  s425   op180                i64:K217=1157159078456920585  i64:L16  i64:K16=8
      124  s429   op180                i64:K215=578437695752307201  i64:L16  i64:K0=0
      125  s433   op4   call           i64:L16  i32:K11=17  i64:L3  i32:K0=0  i64:K40=1024
      126  s436   op163 assign         i64:L4  i64:L16
      127  s439   op163 assign         i32:L16  i32:L2
      128  s442   op158                i32:L2  i32:K899=1000  i32*:K162=129  i32*:K901=132
      129  s447   op132 add            i64:L16  i64:L4  i64:K231=1056
      130  s451   op175                i32:K0=0  i64:L16
      131  s454   op19  return         void:-
      132  s456   op83                 i64:L16  i32:L2
      133  s459   op163 assign         i64:L13  i64:L16
      134  s462   op163 assign         i64:L16  i64:L0
      135  s465   op22  br_if          i64:L0  i32:K902=138  i32:K86=136
      136  s469   op163 assign         i64:L16  i64:L1
      137  s472   op22  br_if          i64:L1  i32:K268=146  i32:K30=144
      138  s476   op163 assign         i32:L16  i32:L2
      139  s479   op22  br_if          i32:L2  i32:K903=140  i32:K86=136
      140  s483   op163 assign         i64:L17  i64:L0
      141  s486   op163 assign         i64:L18  i64:L13
      142  s489   op4   call           i64:L16  i32:K34=18  i64:L4  i64:L0  i64:L13
      143  s492   op37  br             i32:K86=136
      144  s494   op163 assign         i32:L16  i32:L2
      145  s497   op122                i32:L2  i32:K0=0  i32*:K212=150  i32*:K179=152
      146  s502   op180                i64:K217=1157159078456920585  i64:L1  i64:K16=8
      147  s506   op163 assign         i64:L16  i64:L1
      148  s509   op180                i64:K215=578437695752307201  i64:L1  i64:K0=0
      149  s513   op37  br             i32:K30=144
      150  s515   op163 assign         i32:L16  i32:L2
      151  s518   op22  br_if          i32:L2  i32:K905=405  i32:K162=129
      152  s522   op132 add            i32:L16  i32:L2  i32:K36=4294967295
      153  s526   op10                 i64:L16  i32:L16
      154  s529   op163 assign         i64:L14  i64:L16
      155  s532   op10                 i64:L16  i32:L2
      156  s535   op163 assign         i64:L7  i64:L16
      157  s538   op204 load           i32:L16  i64:L4  i64:K40=1024
      158  s542   op163 assign         i32:L6  i32:L16
      159  s545   op204 load           i32:L17  i64:L4  i64:K0=0
      160  s549   op163 assign         i32:L5  i32:L17
      161  s552   op202                i32:L17  i32:L17  i32:K1=1
      162  s556   op192                i32:L18  i32:L5  i32:K12=7
      163  s560   op159                i32:L17  i32:L17  i32:L18
      164  s564   op21                 i32:L16  i32:L16  i32:L17
      165  s568   op163 assign         i32:L5  i32:L16
      166  s571   op163 assign         i32:L16  i32:L2
      167  s574   op55                 i32:L2  i32:K1=1  i32*:K906=170  i32*:K907=179
      168  s579   op163 assign         i64:L3  i64:K0=0
      169  s582   op37  br             i32:K132=215
      170  s584   op163 assign         i64:L16  i64:L4
      171  s587   op204 load           i32:L17  i64:L4  i64:K1=1
      172  s591   op163 assign         i32:L18  i32:L5
      173  s594   op21                 i32:L17  i32:L17  i32:L5
      174  s598   op132 add            i32:L17  i32:L17  i32:K27=85
      175  s602   op163 assign         i32:L5  i32:L17
      176  s605   op44  store          i32:L17  i64:L4  i64:K0=0
      177  s609   op163 assign         i64:L3  i64:K1=1
      178  s612   op37  br             i32:K210=183
      179  s614   op163 assign         i64:L16  i64:L4
      180  s617   op132 add            i32:L17  i32:L5  i32:K27=85
      181  s621   op44  store          i32:L17  i64:L4  i64:K0=0
      182  s625   op37  br             i32:K139=168
      183  s627   op132 add            i64:L16  i64:L4  i64:K40=1024
      184  s631   op201                i32:L17  i64:L3
      185  s634   op133                i32:L17  i32:L17  i32:K32=32
      186  s638   op10                 i64:L17  i32:L17
      187  s641   op132 add            i64:L16  i64:L16  i64:L17
      188  s645   op204 load           i32:L16  i64:L16  i64:K0=0
      189  s649   op21                 i32:L16  i32:L16  i32:L5
      190  s653   op132 add            i64:L17  i64:L4  i64:L3
      191  s657   op163 assign         i64:L0  i64:L17
      192  s660   op204 load           i32:L17  i64:L17  i64:K0=0
      193  s664   op163 assign         i32:L5  i32:L17
      194  s667   op202                i32:L17  i32:L17  i32:K1=1
      195  s671   op192                i32:L18  i32:L5  i32:K12=7
      196  s675   op159                i32:L17  i32:L17  i32:L18
      197  s679   op21                 i32:L16  i32:L16  i32:L17
      198  s683   op163 assign         i32:L5  i32:L16
      199  s686   op163 assign         i64:L16  i64:L3
      200  s689   op163 assign         i64:L17  i64:L14
      201  s692   op234                i64:L3  i64:L14  i32*:K207=202  i32*:K122=209
      202  s697   op132 add            i32:L17  i32:L5  i32:K27=85
      203  s701   op163 assign         i32:L5  i32:L17
      204  s704   op44  store          i32:L17  i64:L0  i64:K0=0
      205  s708   op132 add            i64:L16  i64:L3  i64:K1=1
      206  s712   op163 assign         i64:L3  i64:L16
      207  s715   op163 assign         i64:L17  i64:L7
      208  s718   op55                 i64:L16  i64:L7  i32*:K210=183  i32*:K139=168
      209  s723   op132 add            i64:L16  i64:L0  i64:K1=1
      210  s727   op204 load           i32:L16  i64:L16  i64:K0=0
      211  s731   op163 assign         i32:L17  i32:L5
      212  s734   op21                 i32:L16  i32:L16  i32:L5
      213  s738   op163 assign         i32:L5  i32:L16
      214  s741   op37  br             i32:K207=202
      215  s743   op132 add            i64:L16  i64:L4  i64:L3
      216  s747   op163 assign         i64:L0  i64:L16
      217  s750   op235 global.get     i64:L17  i32:K1=1
      218  s753   op132 add            i64:L17  i64:L17  i64:K127=464
      219  s757   op91                 i64:L18  i64:L3  i64:K8=15
      220  s761   op132 add            i64:L17  i64:L17  i64:L18
      221  s765   op204 load           i32:L17  i64:L17  i64:K0=0
      222  s769   op132 add            i64:L18  i64:L4  i64:K40=1024
      223  s773   op91                 i64:L19  i64:L3  i64:K64=31
      224  s777   op132 add            i64:L18  i64:L18  i64:L19
      225  s781   op204 load           i32:L18  i64:L18  i64:K0=0
      226  s785   op21                 i32:L17  i32:L17  i32:L18
      227  s789   op204 load           i32:L18  i64:L16  i64:K0=0
      228  s793   op21                 i32:L17  i32:L17  i32:L18
      229  s797   op163 assign         i32:L5  i32:L17
      230  s800   op202                i32:L17  i32:L17  i32:K2=2
      231  s804   op91                 i32:L18  i32:L5  i32:K118=192
      232  s808   op192                i32:L18  i32:L18  i32:K13=6
      233  s812   op159                i32:L17  i32:L17  i32:L18
      234  s816   op44  store          i32:L17  i64:L16  i64:K0=0
      235  s820   op132 add            i64:L16  i64:L3  i64:K1=1
      236  s824   op163 assign         i64:L3  i64:L16
      237  s827   op163 assign         i64:L17  i64:L7
      238  s830   op55                 i64:L16  i64:L7  i32*:K132=215  i32*:K147=239
      239  s835   op204 load           i32:L17  i64:L4  i64:K0=0
      240  s839   op163 assign         i32:L5  i32:L17
      241  s842   op202                i32:L17  i32:L17  i32:K1=1
      242  s846   op192                i32:L18  i32:L5  i32:K12=7
      243  s850   op159                i32:L17  i32:L17  i32:L18
      244  s854   op21                 i32:L16  i32:L6  i32:L17
      245  s858   op163 assign         i32:L5  i32:L16
      246  s861   op163 assign         i32:L16  i32:L2
      247  s864   op152                i32:L2  i32:K1=1  i32*:K116=250  i32*:K57=254
      248  s869   op163 assign         i64:L0  i64:K0=0
      249  s872   op37  br             i32:K204=295
      250  s874   op163 assign         i64:L16  i64:L4
      251  s877   op132 add            i32:L17  i32:L5  i32:K27=85
      252  s881   op44  store          i32:L17  i64:L4  i64:K0=0
      253  s885   op37  br             i32:K89=248
      254  s887   op163 assign         i64:L16  i64:L4
      255  s890   op204 load           i32:L17  i64:L4  i64:K1=1
      256  s894   op163 assign         i32:L18  i32:L5
      257  s897   op21                 i32:L17  i32:L17  i32:L5
      258  s901   op132 add            i32:L17  i32:L17  i32:K27=85
      259  s905   op163 assign         i32:L5  i32:L17
      260  s908   op44  store          i32:L17  i64:L4  i64:K0=0
      261  s912   op163 assign         i64:L3  i64:K1=1
      262  s915   op37  br             i32:K137=263
      263  s917   op132 add            i64:L16  i64:L4  i64:K40=1024
      264  s921   op201                i32:L17  i64:L3
      265  s924   op133                i32:L17  i32:L17  i32:K32=32
      266  s928   op10                 i64:L17  i32:L17
      267  s931   op132 add            i64:L16  i64:L16  i64:L17
      268  s935   op204 load           i32:L16  i64:L16  i64:K0=0
      269  s939   op21                 i32:L16  i32:L16  i32:L5
      270  s943   op132 add            i64:L17  i64:L4  i64:L3
      271  s947   op163 assign         i64:L0  i64:L17
      272  s950   op204 load           i32:L17  i64:L17  i64:K0=0
      273  s954   op163 assign         i32:L5  i32:L17
      274  s957   op202                i32:L17  i32:L17  i32:K1=1
      275  s961   op192                i32:L18  i32:L5  i32:K12=7
      276  s965   op159                i32:L17  i32:L17  i32:L18
      277  s969   op21                 i32:L16  i32:L16  i32:L17
      278  s973   op163 assign         i32:L5  i32:L16
      279  s976   op163 assign         i64:L16  i64:L3
      280  s979   op163 assign         i64:L17  i64:L14
      281  s982   op234                i64:L3  i64:L14  i32*:K203=282  i32*:K912=289
      282  s987   op132 add            i32:L17  i32:L5  i32:K27=85
      283  s991   op163 assign         i32:L5  i32:L17
      284  s994   op44  store          i32:L17  i64:L0  i64:K0=0
      285  s998   op132 add            i64:L16  i64:L3  i64:K1=1
      286  s1002  op163 assign         i64:L3  i64:L16
      287  s1005  op163 assign         i64:L17  i64:L7
      288  s1008  op55                 i64:L16  i64:L7  i32*:K137=263  i32*:K89=248
      289  s1013  op132 add            i64:L16  i64:L0  i64:K1=1
      290  s1017  op204 load           i32:L16  i64:L16  i64:K0=0
      291  s1021  op163 assign         i32:L17  i32:L5
      292  s1024  op21                 i32:L16  i32:L16  i32:L5
      293  s1028  op163 assign         i32:L5  i32:L16
      294  s1031  op37  br             i32:K203=282
      295  s1033  op132 add            i64:L16  i64:L4  i64:L0
      296  s1037  op163 assign         i64:L15  i64:L16
      297  s1040  op235 global.get     i64:L17  i32:K1=1
      298  s1043  op132 add            i64:L17  i64:L17  i64:K127=464
      299  s1047  op132 add            i64:L18  i64:L0  i64:K1=1
      300  s1051  op163 assign         i64:L3  i64:L18
      301  s1054  op91                 i64:L18  i64:L18  i64:K8=15
      302  s1058  op132 add            i64:L17  i64:L17  i64:L18
      303  s1062  op204 load           i32:L17  i64:L17  i64:K0=0
      304  s1066  op132 add            i64:L18  i64:L4  i64:K40=1024
      305  s1070  op91                 i64:L19  i64:L3  i64:K64=31
      306  s1074  op132 add            i64:L18  i64:L18  i64:L19
      307  s1078  op204 load           i32:L18  i64:L18  i64:K0=0
      308  s1082  op21                 i32:L17  i32:L17  i32:L18
      309  s1086  op204 load           i32:L18  i64:L16  i64:K0=0
      310  s1090  op21                 i32:L17  i32:L17  i32:L18
      311  s1094  op163 assign         i32:L5  i32:L17
      312  s1097  op202                i32:L17  i32:L17  i32:K2=2
      313  s1101  op91                 i32:L18  i32:L5  i32:K118=192
      314  s1105  op192                i32:L18  i32:L18  i32:K13=6
      315  s1109  op159                i32:L17  i32:L17  i32:L18
      316  s1113  op132 add            i32:L17  i32:L17  i32:K1=1
      317  s1117  op44  store          i32:L17  i64:L16  i64:K0=0
      318  s1121  op163 assign         i64:L0  i64:L3
      319  s1124  op163 assign         i64:L16  i64:L3
      320  s1127  op163 assign         i64:L17  i64:L7
      321  s1130  op55                 i64:L3  i64:L7  i32*:K204=295  i32*:K913=322
      322  s1135  op204 load           i32:L17  i64:L4  i64:K0=0
      323  s1139  op163 assign         i32:L5  i32:L17
      324  s1142  op202                i32:L17  i32:L17  i32:K1=1
      325  s1146  op192                i32:L18  i32:L5  i32:K12=7
      326  s1150  op159                i32:L17  i32:L17  i32:L18
      327  s1154  op21                 i32:L16  i32:L6  i32:L17
      328  s1158  op163 assign         i32:L5  i32:L16
      329  s1161  op163 assign         i32:L16  i32:L2
      330  s1164  op152                i32:L2  i32:K1=1  i32*:K427=333  i32*:K914=337
      331  s1169  op163 assign         i64:L3  i64:K0=0
      332  s1172  op37  br             i32:K202=378
      333  s1174  op163 assign         i64:L16  i64:L4
      334  s1177  op132 add            i32:L17  i32:L5  i32:K27=85
      335  s1181  op44  store          i32:L17  i64:L4  i64:K0=0
      336  s1185  op37  br             i32:K201=331
      337  s1187  op163 assign         i64:L16  i64:L4
      338  s1190  op204 load           i32:L17  i64:L4  i64:K1=1
      339  s1194  op163 assign         i32:L18  i32:L5
      340  s1197  op21                 i32:L17  i32:L17  i32:L5
      341  s1201  op132 add            i32:L17  i32:L17  i32:K27=85
      342  s1205  op163 assign         i32:L5  i32:L17
      343  s1208  op44  store          i32:L17  i64:L4  i64:K0=0
      344  s1212  op163 assign         i64:L3  i64:K1=1
      345  s1215  op37  br             i32:K197=346
      346  s1217  op132 add            i64:L16  i64:L4  i64:K40=1024
      347  s1221  op201                i32:L17  i64:L3
      348  s1224  op133                i32:L17  i32:L17  i32:K32=32
      349  s1228  op10                 i64:L17  i32:L17
      350  s1231  op132 add            i64:L16  i64:L16  i64:L17
      351  s1235  op204 load           i32:L16  i64:L16  i64:K0=0
      352  s1239  op21                 i32:L16  i32:L16  i32:L5
      353  s1243  op132 add            i64:L17  i64:L4  i64:L3
      354  s1247  op163 assign         i64:L0  i64:L17
      355  s1250  op204 load           i32:L17  i64:L17  i64:K0=0
      356  s1254  op163 assign         i32:L5  i32:L17
      357  s1257  op202                i32:L17  i32:L17  i32:K1=1
      358  s1261  op192                i32:L18  i32:L5  i32:K12=7
      359  s1265  op159                i32:L17  i32:L17  i32:L18
      360  s1269  op21                 i32:L16  i32:L16  i32:L17
      361  s1273  op163 assign         i32:L5  i32:L16
      362  s1276  op163 assign         i64:L16  i64:L3
      363  s1279  op163 assign         i64:L17  i64:L14
      364  s1282  op234                i64:L3  i64:L14  i32*:K196=365  i32*:K919=372
      365  s1287  op132 add            i32:L17  i32:L5  i32:K27=85
      366  s1291  op163 assign         i32:L5  i32:L17
      367  s1294  op44  store          i32:L17  i64:L0  i64:K0=0
      368  s1298  op132 add            i64:L16  i64:L3  i64:K1=1
      369  s1302  op163 assign         i64:L3  i64:L16
      370  s1305  op163 assign         i64:L17  i64:L7
      371  s1308  op55                 i64:L16  i64:L7  i32*:K197=346  i32*:K201=331
      372  s1313  op132 add            i64:L16  i64:L0  i64:K1=1
      373  s1317  op204 load           i32:L16  i64:L16  i64:K0=0
      374  s1321  op163 assign         i32:L17  i32:L5
      375  s1324  op21                 i32:L16  i32:L16  i32:L5
      376  s1328  op163 assign         i32:L5  i32:L16
      377  s1331  op37  br             i32:K196=365
      378  s1333  op132 add            i64:L16  i64:L4  i64:L3
      379  s1337  op163 assign         i64:L0  i64:L16
      380  s1340  op235 global.get     i64:L17  i32:K1=1
      381  s1343  op132 add            i64:L17  i64:L17  i64:K127=464
      382  s1347  op132 add            i64:L18  i64:L3  i64:K2=2
      383  s1351  op163 assign         i64:L15  i64:L18
      384  s1354  op91                 i64:L18  i64:L18  i64:K8=15
      385  s1358  op132 add            i64:L17  i64:L17  i64:L18
      386  s1362  op204 load           i32:L17  i64:L17  i64:K0=0
      387  s1366  op132 add            i64:L18  i64:L4  i64:K40=1024
      388  s1370  op91                 i64:L19  i64:L15  i64:K64=31
      389  s1374  op132 add            i64:L18  i64:L18  i64:L19
      390  s1378  op204 load           i32:L18  i64:L18  i64:K0=0
      391  s1382  op21                 i32:L17  i32:L17  i32:L18
      392  s1386  op204 load           i32:L18  i64:L16  i64:K0=0
      393  s1390  op21                 i32:L17  i32:L17  i32:L18
      394  s1394  op163 assign         i32:L5  i32:L17
      395  s1397  op202                i32:L17  i32:L17  i32:K2=2
      396  s1401  op91                 i32:L18  i32:L5  i32:K118=192
      397  s1405  op192                i32:L18  i32:L18  i32:K13=6
      398  s1409  op159                i32:L17  i32:L17  i32:L18
      399  s1413  op132 add            i32:L17  i32:L17  i32:K2=2
      400  s1417  op44  store          i32:L17  i64:L16  i64:K0=0
      401  s1421  op132 add            i64:L16  i64:L3  i64:K1=1
      402  s1425  op163 assign         i64:L3  i64:L16
      403  s1428  op163 assign         i64:L17  i64:L7
      404  s1431  op55                 i64:L16  i64:L7  i32*:K202=378  i32*:K212=150
      405  s1436  op132 add            i64:L16  i64:L1  i64:K29=16
      406  s1440  op163 assign         i64:L17  i64:L4
      407  s1443  op163 assign         i64:L18  i64:L13
      408  s1446  op4   call           i64:L16  i32:K34=18  i64:L16  i64:L4  i64:L13
      409  s1449  op37  br             i32:K162=129
```
