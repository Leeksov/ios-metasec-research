# navi_pbc_1031 · func 6 · (internal)

| | |
|---|---|
| build | `navi_pbc_1031` |
| local index | 6 |
| wasm function index | 27  (after 21 imported funcs) |
| export name | — not exported |
| signature | `(i64, i32, i64, i32) -> i32  [type 15]` |
| body size | 1,177 bytes |
| record XOR key | 0xEA (shared by all sections) |

## Frame and locals

- locals: 34 in 4 groups — 15×i32, 0×i64, 19×i32, 0×i64
- frame: **553 slots** (4424 bytes), from replaying `sub_31AC164`
- instructions: **154**
- index-stream entries: 160  (of which **6 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 20

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 33 | 21.4% | 32 | add |
| `op163` | 32 | 20.8% | 24 | assign |
| `op204` | 15 | 9.7% | 32 | load |
| `op44` | 10 | 6.5% | 32 | store |
| `op10` | 10 | 6.5% | 24 |  |
| `op91` | 9 | 5.8% | 32 |  |
| `op83` | 8 | 5.2% | 24 |  |
| `op159` | 7 | 4.5% | 32 |  |
| `op202` | 7 | 4.5% | 32 |  |
| `op192` | 6 | 3.9% | 32 |  |
| `op37` | 4 | 2.6% | 16 | br |
| `op235` | 3 | 1.9% | 24 | global.get |
| `op19` | 2 | 1.3% | 16 | return |
| `op173` | 2 | 1.3% | 32 |  |
| `op20` | 1 | 0.6% | 40 |  |
| `op65` | 1 | 0.6% | 32 |  |
| `op178` | 1 | 0.6% | 24 |  |
| `op122` | 1 | 0.6% | 40 |  |
| `op184` | 1 | 0.6% | 32 |  |
| `op78` | 1 | 0.6% | 40 |  |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [17, 80]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op173                i32:L15  i32:L1  i32:K11=3
        1  s4     op163 assign         i32:L4  i32:L15
        2  s7     op132 add            i32:L15  i32:L1  i32:K2=2
        3  s11    op173                i32:L15  i32:L15  i32:K11=3
        4  s15    op202                i32:L15  i32:L15  i32:K2=2
        5  s19    op163 assign         i32:L5  i32:L15
        6  s22    op163 assign         i32:L16  i32:L3
        7  s25    op122                i32:L15  i32:L3  i32*:K9=8  i32*:K64=17
        8  s30    op184                i32:L15  i32:L4  i32:K355=4294967293
        9  s34    op163 assign         i32:L3  i32:L15
       10  s37    op65                 i32:L15  i32:K0=0  i32:L15
       11  s41    op163 assign         i32:L6  i32:L15
       12  s44    op163 assign         i32:L16  i32:L1
       13  s47    op132 add            i32:L15  i32:L3  i32:L1
       14  s51    op163 assign         i32:L7  i32:L15
       15  s54    op163 assign         i32:L15  i32:L1
       16  s57    op78                 i32:L1  i32:K11=3  i32*:K45=18  i32*:K112=22
       17  s62    op19  return         i32:K0=0
       18  s64    op202                i32:L15  i32:L4  i32:K2=2
       19  s68    op163 assign         i32:L1  i32:L15
       20  s71    op132 add            i32:L15  i32:L7  i32:K23=4294967295
       21  s75    op178                i32:L15  i32:K2=2  i32:K40=128  i32:K140=90  i32:K111=79
       22  s78    op10                 i64:L15  i32:L6
       23  s81    op163 assign         i64:L8  i64:L15
       24  s84    op163 assign         i64:L9  i64:K0=0
       25  s87    op163 assign         i64:L10  i64:K0=0
       26  s90    op37  br             i32:K65=27
       27  s92    op235 global.get     i64:L15  i32:K1=1
       28  s95    op163 assign         i64:L11  i64:L15
       29  s98    op132 add            i64:L15  i64:L0  i64:L9
       30  s102   op163 assign         i64:L12  i64:L15
       31  s105   op132 add            i64:L15  i64:L15  i64:K1=1
       32  s109   op204 load           i32:L15  i64:L15  i64:K0=0
       33  s113   op163 assign         i32:L1  i32:L15
       34  s116   op132 add            i64:L15  i64:L12  i64:K2=2
       35  s120   op204 load           i32:L15  i64:L15  i64:K0=0
       36  s124   op163 assign         i32:L3  i32:L15
       37  s127   op132 add            i64:L15  i64:L2  i64:L10
       38  s131   op163 assign         i64:L13  i64:L15
       39  s134   op132 add            i64:L16  i64:L11  i64:K40=128
       40  s138   op163 assign         i64:L11  i64:L16
       41  s141   op204 load           i32:L17  i64:L12  i64:K0=0
       42  s145   op163 assign         i32:L14  i32:L17
       43  s148   op10                 i64:L17  i32:L17
       44  s151   op91                 i64:L17  i64:L17  i64:K60=252
       45  s155   op192                i64:L17  i64:L17  i64:K2=2
       46  s159   op132 add            i64:L16  i64:L16  i64:L17
       47  s163   op204 load           i32:L16  i64:L16  i64:K0=0
       48  s167   op44  store          i32:L16  i64:L15  i64:K0=0
       49  s171   op132 add            i64:L15  i64:L15  i64:K11=3
       50  s175   op10                 i64:L17  i32:L3
       51  s178   op91                 i64:L17  i64:L17  i64:K73=63
       52  s182   op132 add            i64:L16  i64:L11  i64:L17
       53  s186   op204 load           i32:L16  i64:L16  i64:K0=0
       54  s190   op44  store          i32:L16  i64:L15  i64:K0=0
       55  s194   op132 add            i64:L15  i64:L13  i64:K1=1
       56  s198   op202                i32:L17  i32:L14  i32:K5=4
       57  s202   op91                 i32:L17  i32:L17  i32:K20=48
       58  s206   op192                i32:L18  i32:L1  i32:K5=4
       59  s210   op159                i32:L17  i32:L17  i32:L18
       60  s214   op10                 i64:L17  i32:L17
       61  s217   op132 add            i64:L16  i64:L11  i64:L17
       62  s221   op204 load           i32:L16  i64:L16  i64:K0=0
       63  s225   op44  store          i32:L16  i64:L15  i64:K0=0
       64  s229   op132 add            i64:L15  i64:L13  i64:K2=2
       65  s233   op202                i32:L17  i32:L1  i32:K2=2
       66  s237   op91                 i32:L17  i32:L17  i32:K110=60
       67  s241   op192                i32:L18  i32:L3  i32:K13=6
       68  s245   op159                i32:L17  i32:L17  i32:L18
       69  s249   op10                 i64:L17  i32:L17
       70  s252   op132 add            i64:L16  i64:L11  i64:L17
       71  s256   op204 load           i32:L16  i64:L16  i64:K0=0
       72  s260   op44  store          i32:L16  i64:L15  i64:K0=0
       73  s264   op132 add            i64:L15  i64:L10  i64:K5=4
       74  s268   op163 assign         i64:L10  i64:L15
       75  s271   op132 add            i64:L15  i64:L9  i64:K11=3
       76  s275   op163 assign         i64:L9  i64:L15
       77  s278   op163 assign         i64:L16  i64:L8
       78  s281   op20                 i64:L15  i64:L8  i32*:K65=27  i32*:K45=18
       79  s286   op163 assign         i32:L15  i32:L5
       80  s289   op19  return         i32:L5
       81  s291   op159                i32:L16  i32:L1  i32:K2=2
       82  s295   op83                 i64:L16  i32:L16
       83  s298   op132 add            i64:L15  i64:L2  i64:L16
       84  s302   op44  store          i32:L3  i64:L15  i64:K0=0
       85  s306   op159                i32:L16  i32:L1  i32:K11=3
       86  s310   op83                 i64:L16  i32:L16
       87  s313   op132 add            i64:L15  i64:L2  i64:L16
       88  s317   op44  store          i32:K75=61  i64:L15  i64:K0=0
       89  s321   op37  br             i32:K111=79
       90  s323   op235 global.get     i64:L15  i32:K1=1
       91  s326   op163 assign         i64:L13  i64:L15
       92  s329   op83                 i64:L16  i32:L6
       93  s332   op132 add            i64:L15  i64:L0  i64:L16
       94  s336   op163 assign         i64:L11  i64:L15
       95  s339   op132 add            i64:L15  i64:L15  i64:K1=1
       96  s343   op204 load           i32:L15  i64:L15  i64:K0=0
       97  s347   op163 assign         i32:L3  i32:L15
       98  s350   op83                 i64:L16  i32:L1
       99  s353   op132 add            i64:L15  i64:L2  i64:L16
      100  s357   op132 add            i64:L16  i64:L13  i64:K40=128
      101  s361   op163 assign         i64:L13  i64:L16
      102  s364   op204 load           i32:L17  i64:L11  i64:K0=0
      103  s368   op163 assign         i32:L14  i32:L17
      104  s371   op10                 i64:L17  i32:L17
      105  s374   op91                 i64:L17  i64:L17  i64:K60=252
      106  s378   op192                i64:L17  i64:L17  i64:K2=2
      107  s382   op132 add            i64:L16  i64:L16  i64:L17
      108  s386   op204 load           i32:L16  i64:L16  i64:K0=0
      109  s390   op44  store          i32:L16  i64:L15  i64:K0=0
      110  s394   op159                i32:L16  i32:L1  i32:K1=1
      111  s398   op83                 i64:L16  i32:L16
      112  s401   op132 add            i64:L15  i64:L2  i64:L16
      113  s405   op202                i32:L17  i32:L14  i32:K5=4
      114  s409   op91                 i32:L17  i32:L17  i32:K20=48
      115  s413   op192                i32:L18  i32:L3  i32:K5=4
      116  s417   op159                i32:L17  i32:L17  i32:L18
      117  s421   op10                 i64:L17  i32:L17
      118  s424   op132 add            i64:L16  i64:L13  i64:L17
      119  s428   op204 load           i32:L16  i64:L16  i64:K0=0
      120  s432   op44  store          i32:L16  i64:L15  i64:K0=0
      121  s436   op202                i32:L16  i32:L3  i32:K2=2
      122  s440   op10                 i64:L16  i32:L16
      123  s443   op91                 i64:L16  i64:L16  i64:K110=60
      124  s447   op132 add            i64:L15  i64:L13  i64:L16
      125  s451   op204 load           i32:L15  i64:L15  i64:K0=0
      126  s455   op163 assign         i32:L3  i32:L15
      127  s458   op37  br             i32:K109=81
      128  s460   op83                 i64:L16  i32:L1
      129  s463   op132 add            i64:L15  i64:L2  i64:L16
      130  s467   op235 global.get     i64:L16  i32:K1=1
      131  s470   op132 add            i64:L16  i64:L16  i64:K40=128
      132  s474   op163 assign         i64:L13  i64:L16
      133  s477   op83                 i64:L18  i32:L6
      134  s480   op132 add            i64:L17  i64:L0  i64:L18
      135  s484   op204 load           i32:L17  i64:L17  i64:K0=0
      136  s488   op163 assign         i32:L3  i32:L17
      137  s491   op10                 i64:L17  i32:L17
      138  s494   op91                 i64:L17  i64:L17  i64:K60=252
      139  s498   op192                i64:L17  i64:L17  i64:K2=2
      140  s502   op132 add            i64:L16  i64:L16  i64:L17
      141  s506   op204 load           i32:L16  i64:L16  i64:K0=0
      142  s510   op44  store          i32:L16  i64:L15  i64:K0=0
      143  s514   op159                i32:L16  i32:L1  i32:K1=1
      144  s518   op83                 i64:L16  i32:L16
      145  s521   op132 add            i64:L15  i64:L2  i64:L16
      146  s525   op202                i32:L17  i32:L3  i32:K5=4
      147  s529   op10                 i64:L17  i32:L17
      148  s532   op91                 i64:L17  i64:L17  i64:K20=48
      149  s536   op132 add            i64:L16  i64:L13  i64:L17
      150  s540   op204 load           i32:L16  i64:L16  i64:K0=0
      151  s544   op44  store          i32:L16  i64:L15  i64:K0=0
      152  s548   op163 assign         i32:L3  i32:K75=61
      153  s551   op37  br             i32:K109=81
```
