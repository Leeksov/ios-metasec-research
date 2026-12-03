# navi_pbc_1120 · func 5 · (internal)

| | |
|---|---|
| build | `navi_pbc_1120` |
| local index | 5 |
| wasm function index | 23  (after 18 imported funcs) |
| export name | — not exported |
| signature | `(i64, i32, i64, i32) -> void  [type 14]` |
| body size | 1,153 bytes |
| record XOR key | 0x7D (shared by all sections) |

## Frame and locals

- locals: 32 in 4 groups — 14×i32, 0×i64, 18×i32, 0×i64
- frame: **545 slots** (4360 bytes), from replaying `sub_31AC164`
- instructions: **151**
- index-stream entries: 152  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 20

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 33 | 21.9% | 32 | add |
| `op163` | 30 | 19.9% | 24 | assign |
| `op204` | 15 | 9.9% | 32 | load |
| `op44` | 10 | 6.6% | 32 | store |
| `op10` | 10 | 6.6% | 24 |  |
| `op91` | 9 | 6.0% | 32 |  |
| `op83` | 8 | 5.3% | 24 |  |
| `op159` | 7 | 4.6% | 32 |  |
| `op202` | 7 | 4.6% | 32 |  |
| `op192` | 6 | 4.0% | 32 |  |
| `op235` | 3 | 2.0% | 24 | global.get |
| `op37` | 3 | 2.0% | 16 | br |
| `op173` | 2 | 1.3% | 32 |  |
| `op19` | 2 | 1.3% | 16 | return |
| `op184` | 1 | 0.7% | 32 |  |
| `op78` | 1 | 0.7% | 40 |  |
| `op65` | 1 | 0.7% | 32 |  |
| `op178` | 1 | 0.7% | 24 |  |
| `op20` | 1 | 0.7% | 40 |  |
| `op158` | 1 | 0.7% | 40 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [7, 86]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op173                i32:L14  i32:L1  i32:K7=3
        1  s4     op163 assign         i32:L4  i32:L14
        2  s7     op132 add            i32:L14  i32:L1  i32:K2=2
        3  s11    op173                i32:L14  i32:L14  i32:K7=3
        4  s15    op202                i32:L14  i32:L14  i32:K2=2
        5  s19    op163 assign         i32:L15  i32:L3
        6  s22    op158                i32:L14  i32:L3  i32*:K12=7  i32*:K18=8
        7  s27    op19  return         void:-
        8  s29    op184                i32:L14  i32:L4  i32:K1131=4294967293
        9  s33    op163 assign         i32:L3  i32:L14
       10  s36    op65                 i32:L14  i32:K0=0  i32:L14
       11  s40    op163 assign         i32:L5  i32:L14
       12  s43    op163 assign         i32:L15  i32:L1
       13  s46    op132 add            i32:L14  i32:L3  i32:L1
       14  s50    op163 assign         i32:L6  i32:L14
       15  s53    op163 assign         i32:L14  i32:L1
       16  s56    op78                 i32:L1  i32:K7=3  i32*:K41=17  i32*:K125=21
       17  s61    op202                i32:L14  i32:L4  i32:K2=2
       18  s65    op163 assign         i32:L1  i32:L14
       19  s68    op132 add            i32:L14  i32:L6  i32:K29=4294967295
       20  s72    op178                i32:L14  i32:K2=2  i32:K163=125  i32:K343=87  i32:K12=7
       21  s75    op10                 i64:L14  i32:L5
       22  s78    op163 assign         i64:L7  i64:L14
       23  s81    op163 assign         i64:L8  i64:K0=0
       24  s84    op163 assign         i64:L9  i64:K0=0
       25  s87    op37  br             i32:K69=26
       26  s89    op235 global.get     i64:L14  i32:K1=1
       27  s92    op163 assign         i64:L10  i64:L14
       28  s95    op132 add            i64:L14  i64:L0  i64:L8
       29  s99    op163 assign         i64:L11  i64:L14
       30  s102   op132 add            i64:L14  i64:L14  i64:K1=1
       31  s106   op204 load           i32:L14  i64:L14  i64:K0=0
       32  s110   op163 assign         i32:L1  i32:L14
       33  s113   op132 add            i64:L14  i64:L11  i64:K2=2
       34  s117   op204 load           i32:L14  i64:L14  i64:K0=0
       35  s121   op163 assign         i32:L3  i32:L14
       36  s124   op132 add            i64:L14  i64:L2  i64:L9
       37  s128   op163 assign         i64:L12  i64:L14
       38  s131   op132 add            i64:L15  i64:L10  i64:K102=96
       39  s135   op163 assign         i64:L10  i64:L15
       40  s138   op204 load           i32:L16  i64:L11  i64:K0=0
       41  s142   op163 assign         i32:L13  i32:L16
       42  s145   op10                 i64:L16  i32:L16
       43  s148   op91                 i64:L16  i64:L16  i64:K43=252
       44  s152   op192                i64:L16  i64:L16  i64:K2=2
       45  s156   op132 add            i64:L15  i64:L15  i64:L16
       46  s160   op204 load           i32:L15  i64:L15  i64:K0=0
       47  s164   op44  store          i32:L15  i64:L14  i64:K0=0
       48  s168   op132 add            i64:L14  i64:L14  i64:K7=3
       49  s172   op10                 i64:L16  i32:L3
       50  s175   op91                 i64:L16  i64:L16  i64:K161=63
       51  s179   op132 add            i64:L15  i64:L10  i64:L16
       52  s183   op204 load           i32:L15  i64:L15  i64:K0=0
       53  s187   op44  store          i32:L15  i64:L14  i64:K0=0
       54  s191   op132 add            i64:L14  i64:L12  i64:K1=1
       55  s195   op202                i32:L16  i32:L13  i32:K3=4
       56  s199   op91                 i32:L16  i32:L16  i32:K20=48
       57  s203   op192                i32:L17  i32:L1  i32:K3=4
       58  s207   op159                i32:L16  i32:L16  i32:L17
       59  s211   op10                 i64:L16  i32:L16
       60  s214   op132 add            i64:L15  i64:L10  i64:L16
       61  s218   op204 load           i32:L15  i64:L15  i64:K0=0
       62  s222   op44  store          i32:L15  i64:L14  i64:K0=0
       63  s226   op132 add            i64:L14  i64:L12  i64:K2=2
       64  s230   op202                i32:L16  i32:L1  i32:K2=2
       65  s234   op91                 i32:L16  i32:L16  i32:K467=60
       66  s238   op192                i32:L17  i32:L3  i32:K14=6
       67  s242   op159                i32:L16  i32:L16  i32:L17
       68  s246   op10                 i64:L16  i32:L16
       69  s249   op132 add            i64:L15  i64:L10  i64:L16
       70  s253   op204 load           i32:L15  i64:L15  i64:K0=0
       71  s257   op44  store          i32:L15  i64:L14  i64:K0=0
       72  s261   op132 add            i64:L14  i64:L9  i64:K3=4
       73  s265   op163 assign         i64:L9  i64:L14
       74  s268   op132 add            i64:L14  i64:L8  i64:K7=3
       75  s272   op163 assign         i64:L8  i64:L14
       76  s275   op163 assign         i64:L15  i64:L7
       77  s278   op20                 i64:L14  i64:L7  i32*:K69=26  i32*:K41=17
       78  s283   op159                i32:L15  i32:L1  i32:K2=2
       79  s287   op83                 i64:L15  i32:L15
       80  s290   op132 add            i64:L14  i64:L2  i64:L15
       81  s294   op44  store          i32:L3  i64:L14  i64:K0=0
       82  s298   op159                i32:L15  i32:L1  i32:K7=3
       83  s302   op83                 i64:L15  i32:L15
       84  s305   op132 add            i64:L14  i64:L2  i64:L15
       85  s309   op44  store          i32:K159=61  i64:L14  i64:K0=0
       86  s313   op19  return         void:-
       87  s315   op235 global.get     i64:L14  i32:K1=1
       88  s318   op163 assign         i64:L12  i64:L14
       89  s321   op83                 i64:L15  i32:L5
       90  s324   op132 add            i64:L14  i64:L0  i64:L15
       91  s328   op163 assign         i64:L10  i64:L14
       92  s331   op132 add            i64:L14  i64:L14  i64:K1=1
       93  s335   op204 load           i32:L14  i64:L14  i64:K0=0
       94  s339   op163 assign         i32:L3  i32:L14
       95  s342   op83                 i64:L15  i32:L1
       96  s345   op132 add            i64:L14  i64:L2  i64:L15
       97  s349   op132 add            i64:L15  i64:L12  i64:K102=96
       98  s353   op163 assign         i64:L12  i64:L15
       99  s356   op204 load           i32:L16  i64:L10  i64:K0=0
      100  s360   op163 assign         i32:L13  i32:L16
      101  s363   op10                 i64:L16  i32:L16
      102  s366   op91                 i64:L16  i64:L16  i64:K43=252
      103  s370   op192                i64:L16  i64:L16  i64:K2=2
      104  s374   op132 add            i64:L15  i64:L15  i64:L16
      105  s378   op204 load           i32:L15  i64:L15  i64:K0=0
      106  s382   op44  store          i32:L15  i64:L14  i64:K0=0
      107  s386   op159                i32:L15  i32:L1  i32:K1=1
      108  s390   op83                 i64:L15  i32:L15
      109  s393   op132 add            i64:L14  i64:L2  i64:L15
      110  s397   op202                i32:L16  i32:L13  i32:K3=4
      111  s401   op91                 i32:L16  i32:L16  i32:K20=48
      112  s405   op192                i32:L17  i32:L3  i32:K3=4
      113  s409   op159                i32:L16  i32:L16  i32:L17
      114  s413   op10                 i64:L16  i32:L16
      115  s416   op132 add            i64:L15  i64:L12  i64:L16
      116  s420   op204 load           i32:L15  i64:L15  i64:K0=0
      117  s424   op44  store          i32:L15  i64:L14  i64:K0=0
      118  s428   op202                i32:L15  i32:L3  i32:K2=2
      119  s432   op10                 i64:L15  i32:L15
      120  s435   op91                 i64:L15  i64:L15  i64:K467=60
      121  s439   op132 add            i64:L14  i64:L12  i64:L15
      122  s443   op204 load           i32:L14  i64:L14  i64:K0=0
      123  s447   op163 assign         i32:L3  i32:L14
      124  s450   op37  br             i32:K469=78
      125  s452   op83                 i64:L15  i32:L1
      126  s455   op132 add            i64:L14  i64:L2  i64:L15
      127  s459   op235 global.get     i64:L15  i32:K1=1
      128  s462   op132 add            i64:L15  i64:L15  i64:K102=96
      129  s466   op163 assign         i64:L12  i64:L15
      130  s469   op83                 i64:L17  i32:L5
      131  s472   op132 add            i64:L16  i64:L0  i64:L17
      132  s476   op204 load           i32:L16  i64:L16  i64:K0=0
      133  s480   op163 assign         i32:L3  i32:L16
      134  s483   op10                 i64:L16  i32:L16
      135  s486   op91                 i64:L16  i64:L16  i64:K43=252
      136  s490   op192                i64:L16  i64:L16  i64:K2=2
      137  s494   op132 add            i64:L15  i64:L15  i64:L16
      138  s498   op204 load           i32:L15  i64:L15  i64:K0=0
      139  s502   op44  store          i32:L15  i64:L14  i64:K0=0
      140  s506   op159                i32:L15  i32:L1  i32:K1=1
      141  s510   op83                 i64:L15  i32:L15
      142  s513   op132 add            i64:L14  i64:L2  i64:L15
      143  s517   op202                i32:L16  i32:L3  i32:K3=4
      144  s521   op10                 i64:L16  i32:L16
      145  s524   op91                 i64:L16  i64:L16  i64:K20=48
      146  s528   op132 add            i64:L15  i64:L12  i64:L16
      147  s532   op204 load           i32:L15  i64:L15  i64:K0=0
      148  s536   op44  store          i32:L15  i64:L14  i64:K0=0
      149  s540   op163 assign         i32:L3  i32:K159=61
      150  s543   op37  br             i32:K469=78
```
