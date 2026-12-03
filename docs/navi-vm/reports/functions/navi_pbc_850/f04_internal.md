# navi_pbc_850 · func 4 · (internal)

| | |
|---|---|
| build | `navi_pbc_850` |
| local index | 4 |
| wasm function index | 27  (after 23 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i64, i32) -> void  [type 14]` |
| body size | 3,296 bytes |
| record XOR key | 0x3D (shared by all sections) |

## Frame and locals

- locals: 38 in 4 groups — 17×i32, 0×i64, 21×i32, 0×i64
- frame: **1473 slots** (11784 bytes), from replaying `sub_31AC164`
- instructions: **415**
- index-stream entries: 416  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 32

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 120 | 28.9% | 24 | assign |
| `op132` | 61 | 14.7% | 32 | add |
| `op21` | 32 | 7.7% | 32 |  |
| `op44` | 29 | 7.0% | 32 | store |
| `op204` | 25 | 6.0% | 32 | load |
| `op37` | 23 | 5.5% | 16 | br |
| `op4` | 21 | 5.1% | 24 | call |
| `op91` | 12 | 2.9% | 32 |  |
| `op55` | 10 | 2.4% | 40 |  |
| `op159` | 9 | 2.2% | 32 |  |
| `op136` | 9 | 2.2% | 32 |  |
| `op192` | 9 | 2.2% | 32 |  |
| `op202` | 9 | 2.2% | 32 |  |
| `op201` | 6 | 1.4% | 24 |  |
| `op10` | 5 | 1.2% | 24 |  |
| `op235` | 5 | 1.2% | 24 | global.get |
| `op70` | 4 | 1.0% | 40 |  |
| `op224` | 3 | 0.7% | 32 |  |
| `op152` | 3 | 0.7% | 40 |  |
| `op133` | 3 | 0.7% | 32 |  |
| `op234` | 3 | 0.7% | 40 |  |
| `op150` | 2 | 0.5% | 32 |  |
| `op180` | 2 | 0.5% | 32 |  |
| `op175` | 2 | 0.5% | 24 |  |
| `op65` | 1 | 0.2% | 32 |  |
| `op59` | 1 | 0.2% | 40 |  |
| `op78` | 1 | 0.2% | 40 |  |
| `op22` | 1 | 0.2% | 32 | br_if |
| `op178` | 1 | 0.2% | 24 |  |
| `op83` | 1 | 0.2% | 24 |  |
| `op3` | 1 | 0.2% | 32 |  |
| `op19` | 1 | 0.2% | 16 | return |

## Calls

21 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 4 | s13 | `op4` | i64 | `env.strlen` | `(i64) -> i64` | 2 |
| 110 | s381 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 112 | s388 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 114 | s395 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 116 | s402 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 118 | s409 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 120 | s416 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 122 | s423 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 124 | s430 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 128 | s444 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 130 | s451 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 132 | s458 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 134 | s465 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 136 | s472 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 138 | s479 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 140 | s486 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 142 | s493 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 146 | s506 | `op4` | i64 | `env.malloc` | `(i64) -> i64` | 17 |
| 148 | s512 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 17, 0, 14 |
| 160 | s556 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 17, 2, 14 |
| 161 | s559 | `op4` | void | `env.free` | `(i64) -> void` | 2 |

Callees, by frequency: `env.rand`×16, `env.memcpy`×2, `env.strlen`×1, `env.malloc`×1, `env.free`×1

## Returns

`op19` (return) at instruction(s): [164]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L17  i32:K0=0
        1  s3     op65                 i64:L17  i64:L17  i64:K16=32
        2  s7     op163 assign         i64:L4  i64:L17
        3  s10    op175                i32:K0=0  i64:L17
        4  s13    op4   call           i64:L17  i32:K34=12  i64:L2
        5  s16    op163 assign         i64:L5  i64:L17
        6  s19    op201                i32:L17  i64:L17
        7  s22    op59                 i32:L17  i32:K1=1  i32*:K48=10  i32*:K31=18
        8  s27    op163 assign         i64:L5  i64:K0=0
        9  s30    op37  br             i32:K120=58
       10  s32    op91                 i64:L17  i64:L5  i64:K23=4294967295
       11  s36    op163 assign         i64:L10  i64:L17
       12  s39    op163 assign         i32:L6  i32:K119=3144134277
       13  s42    op163 assign         i32:L7  i32:K118=1779033703
       14  s45    op163 assign         i32:L8  i32:K117=1013904242
       15  s48    op163 assign         i32:L9  i32:K116=2773480762
       16  s51    op163 assign         i64:L5  i64:K0=0
       17  s54    op37  br             i32:K75=23
       18  s56    op163 assign         i32:L6  i32:K119=3144134277
       19  s59    op163 assign         i32:L7  i32:K118=1779033703
       20  s62    op163 assign         i32:L8  i32:K117=1013904242
       21  s65    op163 assign         i32:L9  i32:K116=2773480762
       22  s68    op37  br             i32:K9=8
       23  s70    op163 assign         i64:L18  i64:L5
       24  s73    op132 add            i64:L17  i64:L2  i64:L5
       25  s77    op3                  i32:L17  i64:L17  i64:K0=0
       26  s81    op163 assign         i32:L11  i32:L17
       27  s84    op91                 i64:L17  i64:L5  i64:K11=3
       28  s88    op201                i32:L17  i64:L17
       29  s91    op178                i32:L17  i32:K11=3  i32:K58=52  i32:K69=46  i32:K30=40  i32:K115=34
       30  s94    op132 add            i64:L17  i64:L5  i64:K1=1
       31  s98    op163 assign         i64:L5  i64:L17
       32  s101   op163 assign         i64:L18  i64:L10
       33  s104   op55                 i64:L17  i64:L10  i32*:K75=23  i32*:K9=8
       34  s109   op136                i32:L17  i32:L9  i32:K17=5
       35  s113   op163 assign         i32:L18  i32:L11
       36  s116   op21                 i32:L17  i32:L17  i32:L11
       37  s120   op132 add            i32:L17  i32:L17  i32:K54=2654435769
       38  s124   op163 assign         i32:L9  i32:L17
       39  s127   op37  br             i32:K36=30
       40  s129   op136                i32:L17  i32:L8  i32:K17=5
       41  s133   op163 assign         i32:L18  i32:L11
       42  s136   op21                 i32:L17  i32:L17  i32:L11
       43  s140   op132 add            i32:L17  i32:L17  i32:K54=2654435769
       44  s144   op163 assign         i32:L8  i32:L17
       45  s147   op37  br             i32:K36=30
       46  s149   op136                i32:L17  i32:L6  i32:K17=5
       47  s153   op163 assign         i32:L18  i32:L11
       48  s156   op21                 i32:L17  i32:L17  i32:L11
       49  s160   op132 add            i32:L17  i32:L17  i32:K54=2654435769
       50  s164   op163 assign         i32:L6  i32:L17
       51  s167   op37  br             i32:K36=30
       52  s169   op136                i32:L17  i32:L7  i32:K17=5
       53  s173   op163 assign         i32:L18  i32:L11
       54  s176   op21                 i32:L17  i32:L17  i32:L11
       55  s180   op132 add            i32:L17  i32:L17  i32:K54=2654435769
       56  s184   op163 assign         i32:L7  i32:L17
       57  s187   op37  br             i32:K36=30
       58  s189   op132 add            i64:L17  i64:L4  i64:L5
       59  s193   op201                i32:L19  i64:L5
       60  s196   op91                 i32:L19  i32:L19  i32:K11=3
       61  s200   op163 assign         i32:L11  i32:L19
       62  s203   op224                i32:L19  i32:L19  i32:K1=1
       63  s207   op70                 i32:L18  i32:L19  i32:L6  i32:K0=0
       64  s212   op70                 i32:L19  i32:L11  i32:K0=0  i32:L7
       65  s217   op21                 i32:L18  i32:L18  i32:L19
       66  s221   op224                i32:L20  i32:L11  i32:K2=2
       67  s225   op70                 i32:L19  i32:L20  i32:L8  i32:K0=0
       68  s230   op21                 i32:L18  i32:L18  i32:L19
       69  s234   op21                 i32:L19  i32:L7  i32:L6
       70  s238   op21                 i32:L19  i32:L19  i32:L8
       71  s242   op21                 i32:L19  i32:L19  i32:L9
       72  s246   op136                i32:L19  i32:L19  i32:K15=13
       73  s250   op132 add            i32:L19  i32:L19  i32:K306=2246822519
       74  s254   op21                 i32:L18  i32:L18  i32:L19
       75  s258   op163 assign         i32:L12  i32:L18
       76  s261   op21                 i32:L18  i32:L18  i32:L9
       77  s265   op163 assign         i32:L13  i32:L18
       78  s268   op163 assign         i32:L19  i32:L12
       79  s271   op224                i32:L20  i32:L11  i32:K11=3
       80  s275   op70                 i32:L18  i32:L20  i32:L18  i32:L12
       81  s280   op44  store          i32:L18  i64:L17  i64:K0=0
       82  s284   op163 assign         i32:L17  i32:L11
       83  s287   op22  br_if          i32:L11  i32:K307=87  i32:K308=89
       84  s291   op132 add            i64:L17  i64:L5  i64:K1=1
       85  s295   op163 assign         i64:L5  i64:L17
       86  s298   op55                 i64:L17  i64:K16=32  i32*:K120=58  i32*:K309=107
       87  s303   op163 assign         i32:L17  i32:L11
       88  s306   op55                 i32:L11  i32:K1=1  i32*:K310=93  i32*:K72=95
       89  s311   op136                i32:L18  i32:L7  i32:K45=29
       90  s315   op132 add            i32:L17  i32:L12  i32:L18
       91  s319   op163 assign         i32:L7  i32:L17
       92  s322   op37  br             i32:K46=84
       93  s324   op163 assign         i32:L17  i32:L11
       94  s327   op55                 i32:L11  i32:K2=2  i32*:K312=99  i32*:K313=103
       95  s332   op136                i32:L18  i32:L6  i32:K45=29
       96  s336   op132 add            i32:L17  i32:L12  i32:L18
       97  s340   op163 assign         i32:L6  i32:L17
       98  s343   op37  br             i32:K46=84
       99  s345   op136                i32:L18  i32:L9  i32:K45=29
      100  s349   op132 add            i32:L17  i32:L13  i32:L18
      101  s353   op163 assign         i32:L9  i32:L17
      102  s356   op37  br             i32:K46=84
      103  s358   op136                i32:L18  i32:L8  i32:K45=29
      104  s362   op132 add            i32:L17  i32:L12  i32:L18
      105  s366   op163 assign         i32:L8  i32:L17
      106  s369   op37  br             i32:K46=84
      107  s371   op235 global.get     i64:L17  i32:K1=1
      108  s374   op132 add            i64:L17  i64:L17  i64:K50=496
      109  s378   op163 assign         i64:L5  i64:L17
      110  s381   op4   call           i32:L18  i32:K15=13
      111  s384   op44  store          i32:L18  i64:L17  i64:K0=0
      112  s388   op4   call           i32:L18  i32:K15=13
      113  s391   op44  store          i32:L18  i64:L17  i64:K1=1
      114  s395   op4   call           i32:L18  i32:K15=13
      115  s398   op44  store          i32:L18  i64:L17  i64:K2=2
      116  s402   op4   call           i32:L18  i32:K15=13
      117  s405   op44  store          i32:L18  i64:L17  i64:K11=3
      118  s409   op4   call           i32:L18  i32:K15=13
      119  s412   op44  store          i32:L18  i64:L17  i64:K4=4
      120  s416   op4   call           i32:L18  i32:K15=13
      121  s419   op44  store          i32:L18  i64:L17  i64:K17=5
      122  s423   op4   call           i32:L18  i32:K15=13
      123  s426   op44  store          i32:L18  i64:L17  i64:K10=6
      124  s430   op4   call           i32:L18  i32:K15=13
      125  s433   op44  store          i32:L18  i64:L17  i64:K12=7
      126  s437   op132 add            i64:L17  i64:L17  i64:K9=8
      127  s441   op163 assign         i64:L10  i64:L17
      128  s444   op4   call           i32:L18  i32:K15=13
      129  s447   op44  store          i32:L18  i64:L17  i64:K0=0
      130  s451   op4   call           i32:L18  i32:K15=13
      131  s454   op44  store          i32:L18  i64:L5  i64:K43=9
      132  s458   op4   call           i32:L18  i32:K15=13
      133  s461   op44  store          i32:L18  i64:L5  i64:K48=10
      134  s465   op4   call           i32:L18  i32:K15=13
      135  s468   op44  store          i32:L18  i64:L5  i64:K38=11
      136  s472   op4   call           i32:L18  i32:K15=13
      137  s475   op44  store          i32:L18  i64:L5  i64:K34=12
      138  s479   op4   call           i32:L18  i32:K15=13
      139  s482   op44  store          i32:L18  i64:L5  i64:K15=13
      140  s486   op4   call           i32:L18  i32:K15=13
      141  s489   op44  store          i32:L18  i64:L5  i64:K29=14
      142  s493   op4   call           i32:L18  i32:K15=13
      143  s496   op44  store          i32:L18  i64:L5  i64:K5=15
      144  s500   op83                 i64:L17  i32:L3
      145  s503   op163 assign         i64:L14  i64:L17
      146  s506   op4   call           i64:L17  i32:K29=14  i64:L17
      147  s509   op163 assign         i64:L19  i64:L14
      148  s512   op4   call           i64:L17  i32:K62=22  i64:L17  i64:L0  i64:L14
      149  s515   op163 assign         i64:L2  i64:L17
      150  s518   op132 add            i64:L17  i64:L1  i64:K9=8
      151  s522   op150                i64:L18  i64:L10  i64:K0=0
      152  s526   op180                i64:L18  i64:L17  i64:K0=0
      153  s530   op150                i64:L18  i64:L5  i64:K0=0
      154  s534   op180                i64:L18  i64:L1  i64:K0=0
      155  s538   op163 assign         i32:L17  i32:L3
      156  s541   op78                 i32:L3  i32:K1=1  i32*:K112=157  i32*:K100=165
      157  s546   op132 add            i64:L17  i64:L1  i64:K13=16
      158  s550   op163 assign         i64:L18  i64:L2
      159  s553   op163 assign         i64:L19  i64:L14
      160  s556   op4   call           i64:L17  i32:K62=22  i64:L17  i64:L2  i64:L14
      161  s559   op4   call           void:-  i32:K5=15  i64:L2
      162  s562   op132 add            i64:L17  i64:L4  i64:K16=32
      163  s566   op175                i32:K0=0  i64:L17
      164  s569   op19  return         void:-
      165  s571   op132 add            i32:L17  i32:L3  i32:K23=4294967295
      166  s575   op10                 i64:L17  i32:L17
      167  s578   op163 assign         i64:L15  i64:L17
      168  s581   op10                 i64:L17  i32:L3
      169  s584   op163 assign         i64:L10  i64:L17
      170  s587   op204 load           i32:L17  i64:L4  i64:K0=0
      171  s591   op163 assign         i32:L7  i32:L17
      172  s594   op204 load           i32:L18  i64:L2  i64:K0=0
      173  s598   op163 assign         i32:L11  i32:L18
      174  s601   op202                i32:L18  i32:L18  i32:K1=1
      175  s605   op192                i32:L19  i32:L11  i32:K12=7
      176  s609   op159                i32:L18  i32:L18  i32:L19
      177  s613   op21                 i32:L17  i32:L17  i32:L18
      178  s617   op163 assign         i32:L11  i32:L17
      179  s620   op163 assign         i32:L17  i32:L3
      180  s623   op152                i32:L3  i32:K1=1  i32*:K317=183  i32*:K318=187
      181  s628   op163 assign         i64:L5  i64:K0=0
      182  s631   op37  br             i32:K111=228
      183  s633   op163 assign         i64:L17  i64:L2
      184  s636   op132 add            i32:L18  i32:L11  i32:K27=85
      185  s640   op44  store          i32:L18  i64:L2  i64:K0=0
      186  s644   op37  br             i32:K110=181
      187  s646   op163 assign         i64:L17  i64:L2
      188  s649   op132 add            i64:L18  i64:L2  i64:K1=1
      189  s653   op204 load           i32:L18  i64:L18  i64:K0=0
      190  s657   op163 assign         i32:L19  i32:L11
      191  s660   op21                 i32:L18  i32:L18  i32:L11
      192  s664   op132 add            i32:L18  i32:L18  i32:K27=85
      193  s668   op163 assign         i32:L11  i32:L18
      194  s671   op44  store          i32:L18  i64:L2  i64:K0=0
      195  s675   op163 assign         i64:L5  i64:K1=1
      196  s678   op37  br             i32:K106=197
      197  s680   op201                i32:L18  i64:L5
      198  s683   op133                i32:L18  i32:L18  i32:K16=32
      199  s687   op10                 i64:L18  i32:L18
      200  s690   op132 add            i64:L17  i64:L4  i64:L18
      201  s694   op204 load           i32:L17  i64:L17  i64:K0=0
      202  s698   op21                 i32:L17  i32:L17  i32:L11
      203  s702   op132 add            i64:L18  i64:L2  i64:L5
      204  s706   op163 assign         i64:L0  i64:L18
      205  s709   op204 load           i32:L18  i64:L18  i64:K0=0
      206  s713   op163 assign         i32:L11  i32:L18
      207  s716   op202                i32:L18  i32:L18  i32:K1=1
      208  s720   op192                i32:L19  i32:L11  i32:K12=7
      209  s724   op159                i32:L18  i32:L18  i32:L19
      210  s728   op21                 i32:L17  i32:L17  i32:L18
      211  s732   op163 assign         i32:L11  i32:L17
      212  s735   op163 assign         i64:L17  i64:L5
      213  s738   op163 assign         i64:L18  i64:L15
      214  s741   op234                i64:L5  i64:L15  i32*:K102=215  i32*:K323=222
      215  s746   op132 add            i32:L18  i32:L11  i32:K27=85
      216  s750   op163 assign         i32:L11  i32:L18
      217  s753   op44  store          i32:L18  i64:L0  i64:K0=0
      218  s757   op132 add            i64:L17  i64:L5  i64:K1=1
      219  s761   op163 assign         i64:L5  i64:L17
      220  s764   op163 assign         i64:L18  i64:L10
      221  s767   op55                 i64:L17  i64:L10  i32*:K106=197  i32*:K110=181
      222  s772   op132 add            i64:L17  i64:L0  i64:K1=1
      223  s776   op204 load           i32:L17  i64:L17  i64:K0=0
      224  s780   op163 assign         i32:L18  i32:L11
      225  s783   op21                 i32:L17  i32:L17  i32:L11
      226  s787   op163 assign         i32:L11  i32:L17
      227  s790   op37  br             i32:K102=215
      228  s792   op132 add            i64:L17  i64:L2  i64:L5
      229  s796   op163 assign         i64:L0  i64:L17
      230  s799   op235 global.get     i64:L18  i32:K1=1
      231  s802   op132 add            i64:L18  i64:L18  i64:K50=496
      232  s806   op91                 i64:L19  i64:L5  i64:K5=15
      233  s810   op132 add            i64:L18  i64:L18  i64:L19
      234  s814   op204 load           i32:L18  i64:L18  i64:K0=0
      235  s818   op91                 i64:L20  i64:L5  i64:K59=31
      236  s822   op132 add            i64:L19  i64:L4  i64:L20
      237  s826   op204 load           i32:L19  i64:L19  i64:K0=0
      238  s830   op21                 i32:L18  i32:L18  i32:L19
      239  s834   op204 load           i32:L19  i64:L17  i64:K0=0
      240  s838   op21                 i32:L18  i32:L18  i32:L19
      241  s842   op163 assign         i32:L11  i32:L18
      242  s845   op202                i32:L18  i32:L18  i32:K2=2
      243  s849   op91                 i32:L19  i32:L11  i32:K22=192
      244  s853   op192                i32:L19  i32:L19  i32:K10=6
      245  s857   op159                i32:L18  i32:L18  i32:L19
      246  s861   op44  store          i32:L18  i64:L17  i64:K0=0
      247  s865   op132 add            i64:L17  i64:L5  i64:K1=1
      248  s869   op163 assign         i64:L5  i64:L17
      249  s872   op163 assign         i64:L18  i64:L10
      250  s875   op55                 i64:L17  i64:L10  i32*:K111=228  i32*:K325=251
      251  s880   op204 load           i32:L18  i64:L2  i64:K0=0
      252  s884   op163 assign         i32:L11  i32:L18
      253  s887   op202                i32:L18  i32:L18  i32:K1=1
      254  s891   op192                i32:L19  i32:L11  i32:K12=7
      255  s895   op159                i32:L18  i32:L18  i32:L19
      256  s899   op21                 i32:L17  i32:L7  i32:L18
      257  s903   op163 assign         i32:L11  i32:L17
      258  s906   op163 assign         i32:L17  i32:L3
      259  s909   op152                i32:L3  i32:K1=1  i32*:K326=262  i32*:K98=266
      260  s914   op163 assign         i64:L0  i64:K0=0
      261  s917   op37  br             i32:K99=307
      262  s919   op163 assign         i64:L17  i64:L2
      263  s922   op132 add            i32:L18  i32:L11  i32:K27=85
      264  s926   op44  store          i32:L18  i64:L2  i64:K0=0
      265  s930   op37  br             i32:K52=260
      266  s932   op163 assign         i64:L17  i64:L2
      267  s935   op132 add            i64:L18  i64:L2  i64:K1=1
      268  s939   op204 load           i32:L18  i64:L18  i64:K0=0
      269  s943   op163 assign         i32:L19  i32:L11
      270  s946   op21                 i32:L18  i32:L18  i32:L11
      271  s950   op132 add            i32:L18  i32:L18  i32:K27=85
      272  s954   op163 assign         i32:L11  i32:L18
      273  s957   op44  store          i32:L18  i64:L2  i64:K0=0
      274  s961   op163 assign         i64:L5  i64:K1=1
      275  s964   op37  br             i32:K97=276
      276  s966   op201                i32:L18  i64:L5
      277  s969   op133                i32:L18  i32:L18  i32:K16=32
      278  s973   op10                 i64:L18  i32:L18
      279  s976   op132 add            i64:L17  i64:L4  i64:L18
      280  s980   op204 load           i32:L17  i64:L17  i64:K0=0
      281  s984   op21                 i32:L17  i32:L17  i32:L11
      282  s988   op132 add            i64:L18  i64:L2  i64:L5
      283  s992   op163 assign         i64:L0  i64:L18
      284  s995   op204 load           i32:L18  i64:L18  i64:K0=0
      285  s999   op163 assign         i32:L11  i32:L18
      286  s1002  op202                i32:L18  i32:L18  i32:K1=1
      287  s1006  op192                i32:L19  i32:L11  i32:K12=7
      288  s1010  op159                i32:L18  i32:L18  i32:L19
      289  s1014  op21                 i32:L17  i32:L17  i32:L18
      290  s1018  op163 assign         i32:L11  i32:L17
      291  s1021  op163 assign         i64:L17  i64:L5
      292  s1024  op163 assign         i64:L18  i64:L15
      293  s1027  op234                i64:L5  i64:L15  i32*:K95=294  i32*:K330=301
      294  s1032  op132 add            i32:L18  i32:L11  i32:K27=85
      295  s1036  op163 assign         i32:L11  i32:L18
      296  s1039  op44  store          i32:L18  i64:L0  i64:K0=0
      297  s1043  op132 add            i64:L17  i64:L5  i64:K1=1
      298  s1047  op163 assign         i64:L5  i64:L17
      299  s1050  op163 assign         i64:L18  i64:L10
      300  s1053  op55                 i64:L17  i64:L10  i32*:K97=276  i32*:K52=260
      301  s1058  op132 add            i64:L17  i64:L0  i64:K1=1
      302  s1062  op204 load           i32:L17  i64:L17  i64:K0=0
      303  s1066  op163 assign         i32:L18  i32:L11
      304  s1069  op21                 i32:L17  i32:L17  i32:L11
      305  s1073  op163 assign         i32:L11  i32:L17
      306  s1076  op37  br             i32:K95=294
      307  s1078  op132 add            i64:L17  i64:L2  i64:L0
      308  s1082  op163 assign         i64:L16  i64:L17
      309  s1085  op235 global.get     i64:L18  i32:K1=1
      310  s1088  op132 add            i64:L18  i64:L18  i64:K50=496
      311  s1092  op132 add            i64:L19  i64:L0  i64:K1=1
      312  s1096  op163 assign         i64:L5  i64:L19
      313  s1099  op91                 i64:L19  i64:L19  i64:K5=15
      314  s1103  op132 add            i64:L18  i64:L18  i64:L19
      315  s1107  op204 load           i32:L18  i64:L18  i64:K0=0
      316  s1111  op91                 i64:L20  i64:L5  i64:K59=31
      317  s1115  op132 add            i64:L19  i64:L4  i64:L20
      318  s1119  op204 load           i32:L19  i64:L19  i64:K0=0
      319  s1123  op21                 i32:L18  i32:L18  i32:L19
      320  s1127  op204 load           i32:L19  i64:L17  i64:K0=0
      321  s1131  op21                 i32:L18  i32:L18  i32:L19
      322  s1135  op163 assign         i32:L11  i32:L18
      323  s1138  op202                i32:L18  i32:L18  i32:K2=2
      324  s1142  op91                 i32:L19  i32:L11  i32:K22=192
      325  s1146  op192                i32:L19  i32:L19  i32:K10=6
      326  s1150  op159                i32:L18  i32:L18  i32:L19
      327  s1154  op132 add            i32:L18  i32:L18  i32:K1=1
      328  s1158  op44  store          i32:L18  i64:L17  i64:K0=0
      329  s1162  op163 assign         i64:L0  i64:L5
      330  s1165  op163 assign         i64:L17  i64:L5
      331  s1168  op163 assign         i64:L18  i64:L10
      332  s1171  op55                 i64:L5  i64:L10  i32*:K99=307  i32*:K331=333
      333  s1176  op204 load           i32:L18  i64:L2  i64:K0=0
      334  s1180  op163 assign         i32:L11  i32:L18
      335  s1183  op202                i32:L18  i32:L18  i32:K1=1
      336  s1187  op192                i32:L19  i32:L11  i32:K12=7
      337  s1191  op159                i32:L18  i32:L18  i32:L19
      338  s1195  op21                 i32:L17  i32:L7  i32:L18
      339  s1199  op163 assign         i32:L11  i32:L17
      340  s1202  op163 assign         i32:L17  i32:L3
      341  s1205  op152                i32:L3  i32:K1=1  i32*:K332=344  i32*:K77=348
      342  s1210  op163 assign         i64:L5  i64:K0=0
      343  s1213  op37  br             i32:K93=389
      344  s1215  op163 assign         i64:L17  i64:L2
      345  s1218  op132 add            i32:L18  i32:L11  i32:K27=85
      346  s1222  op44  store          i32:L18  i64:L2  i64:K0=0
      347  s1226  op37  br             i32:K92=342
      348  s1228  op163 assign         i64:L17  i64:L2
      349  s1231  op132 add            i64:L18  i64:L2  i64:K1=1
      350  s1235  op204 load           i32:L18  i64:L18  i64:K0=0
      351  s1239  op163 assign         i32:L19  i32:L11
      352  s1242  op21                 i32:L18  i32:L18  i32:L11
      353  s1246  op132 add            i32:L18  i32:L18  i32:K27=85
      354  s1250  op163 assign         i32:L11  i32:L18
      355  s1253  op44  store          i32:L18  i64:L2  i64:K0=0
      356  s1257  op163 assign         i64:L5  i64:K1=1
      357  s1260  op37  br             i32:K91=358
      358  s1262  op201                i32:L18  i64:L5
      359  s1265  op133                i32:L18  i32:L18  i32:K16=32
      360  s1269  op10                 i64:L18  i32:L18
      361  s1272  op132 add            i64:L17  i64:L4  i64:L18
      362  s1276  op204 load           i32:L17  i64:L17  i64:K0=0
      363  s1280  op21                 i32:L17  i32:L17  i32:L11
      364  s1284  op132 add            i64:L18  i64:L2  i64:L5
      365  s1288  op163 assign         i64:L0  i64:L18
      366  s1291  op204 load           i32:L18  i64:L18  i64:K0=0
      367  s1295  op163 assign         i32:L11  i32:L18
      368  s1298  op202                i32:L18  i32:L18  i32:K1=1
      369  s1302  op192                i32:L19  i32:L11  i32:K12=7
      370  s1306  op159                i32:L18  i32:L18  i32:L19
      371  s1310  op21                 i32:L17  i32:L17  i32:L18
      372  s1314  op163 assign         i32:L11  i32:L17
      373  s1317  op163 assign         i64:L17  i64:L5
      374  s1320  op163 assign         i64:L18  i64:L15
      375  s1323  op234                i64:L5  i64:L15  i32*:K90=376  i32*:K337=383
      376  s1328  op132 add            i32:L18  i32:L11  i32:K27=85
      377  s1332  op163 assign         i32:L11  i32:L18
      378  s1335  op44  store          i32:L18  i64:L0  i64:K0=0
      379  s1339  op132 add            i64:L17  i64:L5  i64:K1=1
      380  s1343  op163 assign         i64:L5  i64:L17
      381  s1346  op163 assign         i64:L18  i64:L10
      382  s1349  op55                 i64:L17  i64:L10  i32*:K91=358  i32*:K92=342
      383  s1354  op132 add            i64:L17  i64:L0  i64:K1=1
      384  s1358  op204 load           i32:L17  i64:L17  i64:K0=0
      385  s1362  op163 assign         i32:L18  i32:L11
      386  s1365  op21                 i32:L17  i32:L17  i32:L11
      387  s1369  op163 assign         i32:L11  i32:L17
      388  s1372  op37  br             i32:K90=376
      389  s1374  op132 add            i64:L17  i64:L2  i64:L5
      390  s1378  op163 assign         i64:L0  i64:L17
      391  s1381  op235 global.get     i64:L18  i32:K1=1
      392  s1384  op132 add            i64:L18  i64:L18  i64:K50=496
      393  s1388  op132 add            i64:L19  i64:L5  i64:K2=2
      394  s1392  op163 assign         i64:L16  i64:L19
      395  s1395  op91                 i64:L19  i64:L19  i64:K5=15
      396  s1399  op132 add            i64:L18  i64:L18  i64:L19
      397  s1403  op204 load           i32:L18  i64:L18  i64:K0=0
      398  s1407  op91                 i64:L20  i64:L16  i64:K59=31
      399  s1411  op132 add            i64:L19  i64:L4  i64:L20
      400  s1415  op204 load           i32:L19  i64:L19  i64:K0=0
      401  s1419  op21                 i32:L18  i32:L18  i32:L19
      402  s1423  op204 load           i32:L19  i64:L17  i64:K0=0
      403  s1427  op21                 i32:L18  i32:L18  i32:L19
      404  s1431  op163 assign         i32:L11  i32:L18
      405  s1434  op202                i32:L18  i32:L18  i32:K2=2
      406  s1438  op91                 i32:L19  i32:L11  i32:K22=192
      407  s1442  op192                i32:L19  i32:L19  i32:K10=6
      408  s1446  op159                i32:L18  i32:L18  i32:L19
      409  s1450  op132 add            i32:L18  i32:L18  i32:K2=2
      410  s1454  op44  store          i32:L18  i64:L17  i64:K0=0
      411  s1458  op132 add            i64:L17  i64:L5  i64:K1=1
      412  s1462  op163 assign         i64:L5  i64:L17
      413  s1465  op163 assign         i64:L18  i64:L10
      414  s1468  op55                 i64:L17  i64:L10  i32*:K93=389  i32*:K112=157
```
