# navi_pbc_1185 · func 5 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 5 |
| wasm function index | 25  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i32, i64, i32) -> void  [type 14]` |
| body size | 1,217 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#5 |

## Frame and locals

- locals: 32 in 4 groups — 14×i32, 0×i64, 18×i32, 0×i64
- frame: **573 slots** (4584 bytes), from replaying `sub_31AC164`
- instructions: **159**
- index-stream entries: 160  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 23

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 33 | 20.8% | 32 | add |
| `op163` | 32 | 20.1% | 24 | assign |
| `op10` | 17 | 10.7% | 24 |  |
| `op204` | 15 | 9.4% | 32 | load |
| `op44` | 11 | 6.9% | 32 | store |
| `op91` | 9 | 5.7% | 32 |  |
| `op159` | 7 | 4.4% | 32 |  |
| `op202` | 7 | 4.4% | 32 |  |
| `op192` | 6 | 3.8% | 32 |  |
| `op37` | 4 | 2.5% | 16 | br |
| `op235` | 3 | 1.9% | 24 | global.get |
| `op83` | 2 | 1.3% | 24 |  |
| `op22` | 2 | 1.3% | 32 | br_if |
| `op19` | 2 | 1.3% | 16 | return |
| `op27` | 1 | 0.6% | 32 |  |
| `op78` | 1 | 0.6% | 40 |  |
| `op20` | 1 | 0.6% | 40 |  |
| `op77` | 1 | 0.6% | 32 |  |
| `op173` | 1 | 0.6% | 32 |  |
| `op152` | 1 | 0.6% | 40 |  |
| `op59` | 1 | 0.6% | 40 |  |
| `op178` | 1 | 0.6% | 24 |  |
| `op65` | 1 | 0.6% | 32 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [2, 85]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op163 assign         i32:L14  i32:L1
        1  s3     op78                 i32:L1  i32:K1=1  i32*:K2=2  i32*:K6=3
        2  s8     op19  return         void:-
        3  s10    op163 assign         i64:L14  i64:L0
        4  s13    op22  br_if          i64:L0  i32:K8=5  i32:K2=2
        5  s17    op163 assign         i64:L14  i64:L2
        6  s20    op22  br_if          i64:L2  i32:K13=7  i32:K2=2
        7  s24    op77                 i32:L14  i32:L1  i32:K6=3
        8  s28    op163 assign         i32:L4  i32:L14
        9  s31    op132 add            i32:L14  i32:L1  i32:K2=2
       10  s35    op27                 i32:L14  i32:L14  i32:K6=3
       11  s39    op202                i32:L14  i32:L14  i32:K2=2
       12  s43    op163 assign         i32:L5  i32:L14
       13  s46    op163 assign         i32:L15  i32:L3
       14  s49    op59                 i32:L14  i32:L3  i32*:K2=2  i32*:K5=15
       15  s54    op65                 i32:L14  i32:L1  i32:L4
       16  s58    op163 assign         i32:L6  i32:L14
       17  s61    op163 assign         i32:L14  i32:L1
       18  s64    op163 assign         i32:L15  i32:L4
       19  s67    op152                i32:L1  i32:L4  i32*:K54=20  i32*:K68=25
       20  s72    op173                i32:L14  i32:L6  i32:K6=3
       21  s76    op202                i32:L14  i32:L14  i32:K2=2
       22  s80    op163 assign         i32:L1  i32:L14
       23  s83    op132 add            i32:L14  i32:L4  i32:K31=4294967295
       24  s87    op178                i32:L14  i32:K2=2  i32:K1583=133  i32:K238=95  i32:K154=82
       25  s90    op10                 i64:L14  i32:L6
       26  s93    op163 assign         i64:L7  i64:L14
       27  s96    op163 assign         i64:L8  i64:K0=0
       28  s99    op163 assign         i64:L9  i64:K0=0
       29  s102   op37  br             i32:K26=30
       30  s104   op235 global.get     i64:L14  i32:K1=1
       31  s107   op163 assign         i64:L10  i64:L14
       32  s110   op132 add            i64:L14  i64:L0  i64:L8
       33  s114   op163 assign         i64:L11  i64:L14
       34  s117   op132 add            i64:L14  i64:L14  i64:K1=1
       35  s121   op204 load           i32:L14  i64:L14  i64:K0=0
       36  s125   op163 assign         i32:L1  i32:L14
       37  s128   op132 add            i64:L14  i64:L11  i64:K2=2
       38  s132   op204 load           i32:L14  i64:L14  i64:K0=0
       39  s136   op163 assign         i32:L3  i32:L14
       40  s139   op132 add            i64:L14  i64:L2  i64:L9
       41  s143   op163 assign         i64:L12  i64:L14
       42  s146   op132 add            i64:L15  i64:L10  i64:K90=96
       43  s150   op163 assign         i64:L10  i64:L15
       44  s153   op204 load           i32:L16  i64:L11  i64:K0=0
       45  s157   op163 assign         i32:L13  i32:L16
       46  s160   op10                 i64:L16  i32:L16
       47  s163   op91                 i64:L16  i64:L16  i64:K67=252
       48  s167   op192                i64:L16  i64:L16  i64:K2=2
       49  s171   op132 add            i64:L15  i64:L15  i64:L16
       50  s175   op204 load           i32:L15  i64:L15  i64:K0=0
       51  s179   op44  store          i32:L15  i64:L14  i64:K0=0
       52  s183   op132 add            i64:L14  i64:L14  i64:K6=3
       53  s187   op10                 i64:L16  i32:L3
       54  s190   op91                 i64:L16  i64:L16  i64:K75=63
       55  s194   op132 add            i64:L15  i64:L10  i64:L16
       56  s198   op204 load           i32:L15  i64:L15  i64:K0=0
       57  s202   op44  store          i32:L15  i64:L14  i64:K0=0
       58  s206   op132 add            i64:L14  i64:L12  i64:K1=1
       59  s210   op202                i32:L16  i32:L13  i32:K4=4
       60  s214   op91                 i32:L16  i32:L16  i32:K20=48
       61  s218   op192                i32:L17  i32:L1  i32:K4=4
       62  s222   op159                i32:L16  i32:L16  i32:L17
       63  s226   op10                 i64:L16  i32:L16
       64  s229   op132 add            i64:L15  i64:L10  i64:L16
       65  s233   op204 load           i32:L15  i64:L15  i64:K0=0
       66  s237   op44  store          i32:L15  i64:L14  i64:K0=0
       67  s241   op132 add            i64:L14  i64:L12  i64:K2=2
       68  s245   op202                i32:L16  i32:L1  i32:K2=2
       69  s249   op91                 i32:L16  i32:L16  i32:K149=60
       70  s253   op192                i32:L17  i32:L3  i32:K17=6
       71  s257   op159                i32:L16  i32:L16  i32:L17
       72  s261   op10                 i64:L16  i32:L16
       73  s264   op132 add            i64:L15  i64:L10  i64:L16
       74  s268   op204 load           i32:L15  i64:L15  i64:K0=0
       75  s272   op44  store          i32:L15  i64:L14  i64:K0=0
       76  s276   op132 add            i64:L14  i64:L9  i64:K4=4
       77  s280   op163 assign         i64:L9  i64:L14
       78  s283   op132 add            i64:L14  i64:L8  i64:K6=3
       79  s287   op163 assign         i64:L8  i64:L14
       80  s290   op163 assign         i64:L15  i64:L7
       81  s293   op20                 i64:L14  i64:L7  i32*:K26=30  i32*:K54=20
       82  s298   op10                 i64:L15  i32:L5
       83  s301   op132 add            i64:L14  i64:L2  i64:L15
       84  s305   op44  store          i32:K0=0  i64:L14  i64:K0=0
       85  s309   op19  return         void:-
       86  s311   op159                i32:L15  i32:L1  i32:K2=2
       87  s315   op10                 i64:L15  i32:L15
       88  s318   op132 add            i64:L14  i64:L2  i64:L15
       89  s322   op44  store          i32:L3  i64:L14  i64:K0=0
       90  s326   op159                i32:L15  i32:L1  i32:K6=3
       91  s330   op10                 i64:L15  i32:L15
       92  s333   op132 add            i64:L14  i64:L2  i64:L15
       93  s337   op44  store          i32:K230=61  i64:L14  i64:K0=0
       94  s341   op37  br             i32:K154=82
       95  s343   op235 global.get     i64:L14  i32:K1=1
       96  s346   op163 assign         i64:L12  i64:L14
       97  s349   op83                 i64:L15  i32:L6
       98  s352   op132 add            i64:L14  i64:L0  i64:L15
       99  s356   op163 assign         i64:L10  i64:L14
      100  s359   op132 add            i64:L14  i64:L14  i64:K1=1
      101  s363   op204 load           i32:L14  i64:L14  i64:K0=0
      102  s367   op163 assign         i32:L3  i32:L14
      103  s370   op10                 i64:L15  i32:L1
      104  s373   op132 add            i64:L14  i64:L2  i64:L15
      105  s377   op132 add            i64:L15  i64:L12  i64:K90=96
      106  s381   op163 assign         i64:L12  i64:L15
      107  s384   op204 load           i32:L16  i64:L10  i64:K0=0
      108  s388   op163 assign         i32:L13  i32:L16
      109  s391   op10                 i64:L16  i32:L16
      110  s394   op91                 i64:L16  i64:L16  i64:K67=252
      111  s398   op192                i64:L16  i64:L16  i64:K2=2
      112  s402   op132 add            i64:L15  i64:L15  i64:L16
      113  s406   op204 load           i32:L15  i64:L15  i64:K0=0
      114  s410   op44  store          i32:L15  i64:L14  i64:K0=0
      115  s414   op159                i32:L15  i32:L1  i32:K1=1
      116  s418   op10                 i64:L15  i32:L15
      117  s421   op132 add            i64:L14  i64:L2  i64:L15
      118  s425   op202                i32:L16  i32:L13  i32:K4=4
      119  s429   op91                 i32:L16  i32:L16  i32:K20=48
      120  s433   op192                i32:L17  i32:L3  i32:K4=4
      121  s437   op159                i32:L16  i32:L16  i32:L17
      122  s441   op10                 i64:L16  i32:L16
      123  s444   op132 add            i64:L15  i64:L12  i64:L16
      124  s448   op204 load           i32:L15  i64:L15  i64:K0=0
      125  s452   op44  store          i32:L15  i64:L14  i64:K0=0
      126  s456   op202                i32:L15  i32:L3  i32:K2=2
      127  s460   op10                 i64:L15  i32:L15
      128  s463   op91                 i64:L15  i64:L15  i64:K149=60
      129  s467   op132 add            i64:L14  i64:L12  i64:L15
      130  s471   op204 load           i32:L14  i64:L14  i64:K0=0
      131  s475   op163 assign         i32:L3  i32:L14
      132  s478   op37  br             i32:K253=86
      133  s480   op10                 i64:L15  i32:L1
      134  s483   op132 add            i64:L14  i64:L2  i64:L15
      135  s487   op235 global.get     i64:L15  i32:K1=1
      136  s490   op132 add            i64:L15  i64:L15  i64:K90=96
      137  s494   op163 assign         i64:L12  i64:L15
      138  s497   op83                 i64:L17  i32:L6
      139  s500   op132 add            i64:L16  i64:L0  i64:L17
      140  s504   op204 load           i32:L16  i64:L16  i64:K0=0
      141  s508   op163 assign         i32:L3  i32:L16
      142  s511   op10                 i64:L16  i32:L16
      143  s514   op91                 i64:L16  i64:L16  i64:K67=252
      144  s518   op192                i64:L16  i64:L16  i64:K2=2
      145  s522   op132 add            i64:L15  i64:L15  i64:L16
      146  s526   op204 load           i32:L15  i64:L15  i64:K0=0
      147  s530   op44  store          i32:L15  i64:L14  i64:K0=0
      148  s534   op159                i32:L15  i32:L1  i32:K1=1
      149  s538   op10                 i64:L15  i32:L15
      150  s541   op132 add            i64:L14  i64:L2  i64:L15
      151  s545   op202                i32:L16  i32:L3  i32:K4=4
      152  s549   op10                 i64:L16  i32:L16
      153  s552   op91                 i64:L16  i64:L16  i64:K20=48
      154  s556   op132 add            i64:L15  i64:L12  i64:L16
      155  s560   op204 load           i32:L15  i64:L15  i64:K0=0
      156  s564   op44  store          i32:L15  i64:L14  i64:K0=0
      157  s568   op163 assign         i32:L3  i32:K230=61
      158  s571   op37  br             i32:K253=86
```
