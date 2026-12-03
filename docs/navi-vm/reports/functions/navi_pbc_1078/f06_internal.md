# navi_pbc_1078 · func 6 · (internal)

| | |
|---|---|
| build | `navi_pbc_1078` |
| local index | 6 |
| wasm function index | 26  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i32, i64) -> void  [type 15]` |
| body size | 1,133 bytes |
| record XOR key | 0xC3 (shared by all sections) |

## Frame and locals

- locals: 32 in 4 groups — 14×i32, 0×i64, 18×i32, 0×i64
- frame: **533 slots** (4264 bytes), from replaying `sub_31AC164`
- instructions: **148**
- index-stream entries: 152  (of which **4 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 20

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 32 | 21.6% | 32 | add |
| `op163` | 30 | 20.3% | 24 | assign |
| `op204` | 15 | 10.1% | 32 | load |
| `op10` | 10 | 6.8% | 24 |  |
| `op44` | 10 | 6.8% | 32 | store |
| `op91` | 9 | 6.1% | 32 |  |
| `op83` | 8 | 5.4% | 24 |  |
| `op159` | 7 | 4.7% | 32 |  |
| `op192` | 6 | 4.1% | 32 |  |
| `op202` | 6 | 4.1% | 32 |  |
| `op37` | 3 | 2.0% | 16 | br |
| `op235` | 3 | 2.0% | 24 | global.get |
| `op19` | 2 | 1.4% | 16 | return |
| `op20` | 1 | 0.7% | 40 |  |
| `op158` | 1 | 0.7% | 40 |  |
| `op178` | 1 | 0.7% | 24 |  |
| `op184` | 1 | 0.7% | 32 |  |
| `op65` | 1 | 0.7% | 32 |  |
| `op78` | 1 | 0.7% | 40 |  |
| `op173` | 1 | 0.7% | 32 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [4, 83]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op173                i32:L14  i32:L1  i32:K9=3
        1  s4     op163 assign         i32:L3  i32:L14
        2  s7     op163 assign         i32:L14  i32:L1
        3  s10    op158                i32:L1  i32:K1389=384  i32*:K4=4  i32*:K10=5
        4  s15    op19  return         void:-
        5  s17    op184                i32:L14  i32:L3  i32:K1390=4294967293
        6  s21    op163 assign         i32:L4  i32:L14
        7  s24    op65                 i32:L14  i32:K0=0  i32:L14
        8  s28    op163 assign         i32:L5  i32:L14
        9  s31    op163 assign         i32:L15  i32:L1
       10  s34    op132 add            i32:L14  i32:L4  i32:L1
       11  s38    op163 assign         i32:L6  i32:L14
       12  s41    op163 assign         i32:L14  i32:L1
       13  s44    op78                 i32:L1  i32:K9=3  i32*:K19=14  i32*:K11=18
       14  s49    op202                i32:L14  i32:L3  i32:K2=2
       15  s53    op163 assign         i32:L1  i32:L14
       16  s56    op132 add            i32:L14  i32:L6  i32:K21=4294967295
       17  s60    op178                i32:L14  i32:K2=2  i32:K1391=122  i32:K1392=84  i32:K4=4
       18  s63    op10                 i64:L14  i32:L5
       19  s66    op163 assign         i64:L7  i64:L14
       20  s69    op163 assign         i64:L8  i64:K0=0
       21  s72    op163 assign         i64:L9  i64:K0=0
       22  s75    op37  br             i32:K67=23
       23  s77    op235 global.get     i64:L14  i32:K1=1
       24  s80    op163 assign         i64:L10  i64:L14
       25  s83    op132 add            i64:L14  i64:L0  i64:L8
       26  s87    op163 assign         i64:L11  i64:L14
       27  s90    op132 add            i64:L14  i64:L14  i64:K1=1
       28  s94    op204 load           i32:L14  i64:L14  i64:K0=0
       29  s98    op163 assign         i32:L1  i32:L14
       30  s101   op132 add            i64:L14  i64:L11  i64:K2=2
       31  s105   op204 load           i32:L14  i64:L14  i64:K0=0
       32  s109   op163 assign         i32:L4  i32:L14
       33  s112   op132 add            i64:L14  i64:L2  i64:L9
       34  s116   op163 assign         i64:L12  i64:L14
       35  s119   op132 add            i64:L15  i64:L10  i64:K118=96
       36  s123   op163 assign         i64:L10  i64:L15
       37  s126   op204 load           i32:L16  i64:L11  i64:K0=0
       38  s130   op163 assign         i32:L13  i32:L16
       39  s133   op10                 i64:L16  i32:L16
       40  s136   op91                 i64:L16  i64:L16  i64:K45=252
       41  s140   op192                i64:L16  i64:L16  i64:K2=2
       42  s144   op132 add            i64:L15  i64:L15  i64:L16
       43  s148   op204 load           i32:L15  i64:L15  i64:K0=0
       44  s152   op44  store          i32:L15  i64:L14  i64:K0=0
       45  s156   op132 add            i64:L14  i64:L14  i64:K9=3
       46  s160   op10                 i64:L16  i32:L4
       47  s163   op91                 i64:L16  i64:L16  i64:K215=63
       48  s167   op132 add            i64:L15  i64:L10  i64:L16
       49  s171   op204 load           i32:L15  i64:L15  i64:K0=0
       50  s175   op44  store          i32:L15  i64:L14  i64:K0=0
       51  s179   op132 add            i64:L14  i64:L12  i64:K1=1
       52  s183   op202                i32:L16  i32:L13  i32:K4=4
       53  s187   op91                 i32:L16  i32:L16  i32:K20=48
       54  s191   op192                i32:L17  i32:L1  i32:K4=4
       55  s195   op159                i32:L16  i32:L16  i32:L17
       56  s199   op10                 i64:L16  i32:L16
       57  s202   op132 add            i64:L15  i64:L10  i64:L16
       58  s206   op204 load           i32:L15  i64:L15  i64:K0=0
       59  s210   op44  store          i32:L15  i64:L14  i64:K0=0
       60  s214   op132 add            i64:L14  i64:L12  i64:K2=2
       61  s218   op202                i32:L16  i32:L1  i32:K2=2
       62  s222   op91                 i32:L16  i32:L16  i32:K551=60
       63  s226   op192                i32:L17  i32:L4  i32:K12=6
       64  s230   op159                i32:L16  i32:L16  i32:L17
       65  s234   op10                 i64:L16  i32:L16
       66  s237   op132 add            i64:L15  i64:L10  i64:L16
       67  s241   op204 load           i32:L15  i64:L15  i64:K0=0
       68  s245   op44  store          i32:L15  i64:L14  i64:K0=0
       69  s249   op132 add            i64:L14  i64:L9  i64:K4=4
       70  s253   op163 assign         i64:L9  i64:L14
       71  s256   op132 add            i64:L14  i64:L8  i64:K9=3
       72  s260   op163 assign         i64:L8  i64:L14
       73  s263   op163 assign         i64:L15  i64:L7
       74  s266   op20                 i64:L14  i64:L7  i32*:K67=23  i32*:K19=14
       75  s271   op159                i32:L15  i32:L1  i32:K2=2
       76  s275   op83                 i64:L15  i32:L15
       77  s278   op132 add            i64:L14  i64:L2  i64:L15
       78  s282   op44  store          i32:L4  i64:L14  i64:K0=0
       79  s286   op159                i32:L15  i32:L1  i32:K9=3
       80  s290   op83                 i64:L15  i32:L15
       81  s293   op132 add            i64:L14  i64:L2  i64:L15
       82  s297   op44  store          i32:K216=61  i64:L14  i64:K0=0
       83  s301   op19  return         void:-
       84  s303   op235 global.get     i64:L14  i32:K1=1
       85  s306   op163 assign         i64:L12  i64:L14
       86  s309   op83                 i64:L15  i32:L5
       87  s312   op132 add            i64:L14  i64:L0  i64:L15
       88  s316   op163 assign         i64:L10  i64:L14
       89  s319   op132 add            i64:L14  i64:L14  i64:K1=1
       90  s323   op204 load           i32:L14  i64:L14  i64:K0=0
       91  s327   op163 assign         i32:L4  i32:L14
       92  s330   op83                 i64:L15  i32:L1
       93  s333   op132 add            i64:L14  i64:L2  i64:L15
       94  s337   op132 add            i64:L15  i64:L12  i64:K118=96
       95  s341   op163 assign         i64:L12  i64:L15
       96  s344   op204 load           i32:L16  i64:L10  i64:K0=0
       97  s348   op163 assign         i32:L13  i32:L16
       98  s351   op10                 i64:L16  i32:L16
       99  s354   op91                 i64:L16  i64:L16  i64:K45=252
      100  s358   op192                i64:L16  i64:L16  i64:K2=2
      101  s362   op132 add            i64:L15  i64:L15  i64:L16
      102  s366   op204 load           i32:L15  i64:L15  i64:K0=0
      103  s370   op44  store          i32:L15  i64:L14  i64:K0=0
      104  s374   op159                i32:L15  i32:L1  i32:K1=1
      105  s378   op83                 i64:L15  i32:L15
      106  s381   op132 add            i64:L14  i64:L2  i64:L15
      107  s385   op202                i32:L16  i32:L13  i32:K4=4
      108  s389   op91                 i32:L16  i32:L16  i32:K20=48
      109  s393   op192                i32:L17  i32:L4  i32:K4=4
      110  s397   op159                i32:L16  i32:L16  i32:L17
      111  s401   op10                 i64:L16  i32:L16
      112  s404   op132 add            i64:L15  i64:L12  i64:L16
      113  s408   op204 load           i32:L15  i64:L15  i64:K0=0
      114  s412   op44  store          i32:L15  i64:L14  i64:K0=0
      115  s416   op202                i32:L15  i32:L4  i32:K2=2
      116  s420   op10                 i64:L15  i32:L15
      117  s423   op91                 i64:L15  i64:L15  i64:K551=60
      118  s427   op132 add            i64:L14  i64:L12  i64:L15
      119  s431   op204 load           i32:L14  i64:L14  i64:K0=0
      120  s435   op163 assign         i32:L4  i32:L14
      121  s438   op37  br             i32:K553=75
      122  s440   op83                 i64:L15  i32:L1
      123  s443   op132 add            i64:L14  i64:L2  i64:L15
      124  s447   op235 global.get     i64:L15  i32:K1=1
      125  s450   op132 add            i64:L15  i64:L15  i64:K118=96
      126  s454   op163 assign         i64:L12  i64:L15
      127  s457   op83                 i64:L17  i32:L5
      128  s460   op132 add            i64:L16  i64:L0  i64:L17
      129  s464   op204 load           i32:L16  i64:L16  i64:K0=0
      130  s468   op163 assign         i32:L4  i32:L16
      131  s471   op10                 i64:L16  i32:L16
      132  s474   op91                 i64:L16  i64:L16  i64:K45=252
      133  s478   op192                i64:L16  i64:L16  i64:K2=2
      134  s482   op132 add            i64:L15  i64:L15  i64:L16
      135  s486   op204 load           i32:L15  i64:L15  i64:K0=0
      136  s490   op44  store          i32:L15  i64:L14  i64:K0=0
      137  s494   op159                i32:L15  i32:L1  i32:K1=1
      138  s498   op83                 i64:L15  i32:L15
      139  s501   op132 add            i64:L14  i64:L2  i64:L15
      140  s505   op202                i32:L16  i32:L4  i32:K4=4
      141  s509   op10                 i64:L16  i32:L16
      142  s512   op91                 i64:L16  i64:L16  i64:K20=48
      143  s516   op132 add            i64:L15  i64:L12  i64:L16
      144  s520   op204 load           i32:L15  i64:L15  i64:K0=0
      145  s524   op44  store          i32:L15  i64:L14  i64:K0=0
      146  s528   op163 assign         i32:L4  i32:K216=61
      147  s531   op37  br             i32:K553=75
```
