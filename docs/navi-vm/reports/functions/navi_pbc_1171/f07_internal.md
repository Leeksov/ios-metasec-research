# navi_pbc_1171 · func 7 · (internal)

| | |
|---|---|
| build | `navi_pbc_1171` |
| local index | 7 |
| wasm function index | 27  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i64, i32) -> void  [type 16]` |
| body size | 6,491 bytes |
| record XOR key | 0xB2 (shared by all sections) |

## Frame and locals

- locals: 113 in 4 groups — 55×i32, 0×i64, 58×i32, 0×i64
- frame: **2790 slots** (22320 bytes), from replaying `sub_31AC164`
- instructions: **769**
- index-stream entries: 776  (of which **7 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 29

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 174 | 22.6% | 24 | assign |
| `op132` | 146 | 19.0% | 32 | add |
| `op4` | 74 | 9.6% | 24 | call |
| `op44` | 74 | 9.6% | 32 | store |
| `op192` | 55 | 7.2% | 32 |  |
| `op202` | 45 | 5.9% | 32 |  |
| `op159` | 38 | 4.9% | 32 |  |
| `op91` | 36 | 4.7% | 32 |  |
| `op21` | 23 | 3.0% | 32 |  |
| `op136` | 16 | 2.1% | 32 |  |
| `op98` | 15 | 2.0% | 32 |  |
| `op37` | 11 | 1.4% | 16 | br |
| `op204` | 11 | 1.4% | 32 | load |
| `op22` | 9 | 1.2% | 32 | br_if |
| `op201` | 8 | 1.0% | 24 |  |
| `op235` | 7 | 0.9% | 24 | global.get |
| `op10` | 6 | 0.8% | 24 |  |
| `op55` | 5 | 0.7% | 40 |  |
| `op142` | 4 | 0.5% | 32 |  |
| `op175` | 2 | 0.3% | 24 |  |
| `op65` | 2 | 0.3% | 32 |  |
| `op19` | 1 | 0.1% | 16 | return |
| `op176` | 1 | 0.1% | 32 |  |
| `op68` | 1 | 0.1% | 32 |  |
| `op122` | 1 | 0.1% | 40 |  |
| `op59` | 1 | 0.1% | 40 |  |
| `op152` | 1 | 0.1% | 40 |  |
| `op195` | 1 | 0.1% | 32 |  |
| `op70` | 1 | 0.1% | 40 |  |

## Calls

74 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 17 | s58 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 19 | s64 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 21 | s70 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 23 | s76 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 25 | s82 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 27 | s88 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 29 | s94 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 31 | s100 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 33 | s106 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 35 | s112 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 37 | s118 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 39 | s124 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 41 | s130 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 43 | s136 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 45 | s142 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 47 | s148 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 49 | s154 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 51 | s160 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 53 | s166 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 55 | s172 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 57 | s178 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 59 | s184 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 61 | s190 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 63 | s196 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 65 | s202 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 67 | s208 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 69 | s214 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 71 | s220 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 73 | s226 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 75 | s233 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 79 | s248 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 84 | s266 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 91 | s291 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 93 | s297 | `op4` | void | `env.srand` | `(i32) -> void` | 55 |
| 100 | s320 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 102 | s326 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 104 | s332 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 106 | s338 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 108 | s344 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 110 | s350 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 112 | s356 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 114 | s362 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 116 | s368 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 118 | s374 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 120 | s380 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 122 | s386 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 135 | s432 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 137 | s438 | `op4` | void | `env.srand` | `(i32) -> void` | 55 |
| 146 | s469 | `op4` | i64 | `env.time` | `(i64) -> i64` | 0 |
| 148 | s475 | `op4` | void | `env.srand` | `(i32) -> void` | 55 |
| 153 | s491 | `op4` | i32 | `env.rand` | `() -> i32` | — |
| 245 | s849 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 55, 0, 52 |
| 289 | s1012 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 55, 0, 52 |
| 293 | s1027 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 55, 56, 52 |
| 297 | s1042 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 301 | s1057 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 305 | s1072 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 309 | s1087 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 313 | s1102 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 317 | s1117 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 321 | s1132 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 325 | s1147 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 329 | s1162 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 333 | s1177 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 337 | s1192 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 341 | s1207 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 345 | s1222 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 349 | s1237 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 353 | s1252 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 357 | s1267 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 361 | s1282 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 365 | s1297 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 367 | s1304 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 4, 56, 52 |
| 404 | s1439 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 1, 56, 52 |

Callees, by frequency: `env.rand`×45, `func30`×18, `env.time`×3, `env.srand`×3, `env.memcpy`×3, `env.memset`×2

## Returns

`op19` (return) at instruction(s): [8]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L55  i32:K0=0
        1  s3     op65                 i64:L55  i64:L55  i64:K163=640
        2  s7     op163 assign         i64:L4  i64:L55
        3  s10    op175                i32:K0=0  i64:L55
        4  s13    op163 assign         i64:L55  i64:L0
        5  s16    op22  br_if          i64:L0  i32:K60=9  i32:K20=6
        6  s20    op132 add            i64:L55  i64:L4  i64:K163=640
        7  s24    op175                i32:K0=0  i64:L55
        8  s27    op19  return         void:-
        9  s29    op163 assign         i64:L55  i64:L1
       10  s32    op22  br_if          i64:L1  i32:K36=11  i32:K20=6
       11  s36    op163 assign         i64:L55  i64:L2
       12  s39    op22  br_if          i64:L2  i32:K55=13  i32:K20=6
       13  s43    op235 global.get     i64:L55  i32:K1=1
       14  s46    op132 add            i64:L55  i64:L55  i64:K127=2960
       15  s50    op204 load           i32:L55  i64:L55  i64:K0=0
       16  s54    op22  br_if          i32:L55  i32:K64=17  i32:K345=91
       17  s58    op4   call           i32:L55  i32:K13=12
       18  s61    op163 assign         i32:L5  i32:L55
       19  s64    op4   call           i32:L55  i32:K13=12
       20  s67    op163 assign         i32:L6  i32:L55
       21  s70    op4   call           i32:L55  i32:K13=12
       22  s73    op163 assign         i32:L7  i32:L55
       23  s76    op4   call           i32:L55  i32:K13=12
       24  s79    op163 assign         i32:L8  i32:L55
       25  s82    op4   call           i32:L55  i32:K13=12
       26  s85    op163 assign         i32:L9  i32:L55
       27  s88    op4   call           i32:L55  i32:K13=12
       28  s91    op163 assign         i32:L10  i32:L55
       29  s94    op4   call           i32:L55  i32:K13=12
       30  s97    op163 assign         i32:L11  i32:L55
       31  s100   op4   call           i32:L55  i32:K13=12
       32  s103   op163 assign         i32:L12  i32:L55
       33  s106   op4   call           i32:L55  i32:K13=12
       34  s109   op163 assign         i32:L13  i32:L55
       35  s112   op4   call           i32:L55  i32:K13=12
       36  s115   op163 assign         i32:L14  i32:L55
       37  s118   op4   call           i32:L55  i32:K13=12
       38  s121   op163 assign         i32:L15  i32:L55
       39  s124   op4   call           i32:L55  i32:K13=12
       40  s127   op163 assign         i32:L16  i32:L55
       41  s130   op4   call           i32:L55  i32:K13=12
       42  s133   op163 assign         i32:L17  i32:L55
       43  s136   op4   call           i32:L55  i32:K13=12
       44  s139   op163 assign         i32:L18  i32:L55
       45  s142   op4   call           i32:L55  i32:K13=12
       46  s145   op163 assign         i32:L19  i32:L55
       47  s148   op4   call           i32:L55  i32:K13=12
       48  s151   op163 assign         i32:L20  i32:L55
       49  s154   op4   call           i32:L55  i32:K13=12
       50  s157   op163 assign         i32:L21  i32:L55
       51  s160   op4   call           i32:L55  i32:K13=12
       52  s163   op163 assign         i32:L22  i32:L55
       53  s166   op4   call           i32:L55  i32:K13=12
       54  s169   op163 assign         i32:L23  i32:L55
       55  s172   op4   call           i32:L55  i32:K13=12
       56  s175   op163 assign         i32:L24  i32:L55
       57  s178   op4   call           i32:L55  i32:K13=12
       58  s181   op163 assign         i32:L25  i32:L55
       59  s184   op4   call           i32:L55  i32:K13=12
       60  s187   op163 assign         i32:L26  i32:L55
       61  s190   op4   call           i32:L55  i32:K13=12
       62  s193   op163 assign         i32:L27  i32:L55
       63  s196   op4   call           i32:L55  i32:K13=12
       64  s199   op163 assign         i32:L28  i32:L55
       65  s202   op4   call           i32:L55  i32:K13=12
       66  s205   op163 assign         i32:L29  i32:L55
       67  s208   op4   call           i32:L55  i32:K13=12
       68  s211   op163 assign         i32:L30  i32:L55
       69  s214   op4   call           i32:L55  i32:K13=12
       70  s217   op163 assign         i32:L31  i32:L55
       71  s220   op4   call           i32:L55  i32:K13=12
       72  s223   op163 assign         i32:L32  i32:L55
       73  s226   op4   call           i32:L55  i32:K13=12
       74  s229   op91                 i32:L55  i32:L55  i32:K29=255
       75  s233   op4   call           i32:L56  i32:K13=12
       76  s236   op202                i32:L56  i32:L56  i32:K9=8
       77  s240   op91                 i32:L56  i32:L56  i32:K74=65280
       78  s244   op159                i32:L55  i32:L55  i32:L56
       79  s248   op4   call           i32:L56  i32:K13=12
       80  s251   op202                i32:L56  i32:L56  i32:K11=16
       81  s255   op91                 i32:L56  i32:L56  i32:K72=16711680
       82  s259   op159                i32:L55  i32:L55  i32:L56
       83  s263   op163 assign         i32:L33  i32:L55
       84  s266   op4   call           i32:L55  i32:K13=12
       85  s269   op202                i32:L55  i32:L55  i32:K17=24
       86  s273   op163 assign         i32:L34  i32:L55
       87  s276   op235 global.get     i64:L55  i32:K1=1
       88  s279   op132 add            i64:L55  i64:L55  i64:K127=2960
       89  s283   op204 load           i32:L55  i64:L55  i64:K0=0
       90  s287   op22  br_if          i32:L55  i32:K150=98  i32:K1273=135
       91  s291   op4   call           i64:L55  i32:K60=9  i64:K0=0
       92  s294   op201                i32:L55  i64:L55
       93  s297   op4   call           void:-  i32:K55=13  i32:L55
       94  s300   op235 global.get     i64:L55  i32:K1=1
       95  s303   op132 add            i64:L55  i64:L55  i64:K127=2960
       96  s307   op44  store          i32:K1=1  i64:L55  i64:K0=0
       97  s311   op37  br             i32:K64=17
       98  s313   op159                i32:L55  i32:L33  i32:L34
       99  s317   op163 assign         i32:L34  i32:L55
      100  s320   op4   call           i32:L55  i32:K13=12
      101  s323   op163 assign         i32:L35  i32:L55
      102  s326   op4   call           i32:L55  i32:K13=12
      103  s329   op163 assign         i32:L36  i32:L55
      104  s332   op4   call           i32:L55  i32:K13=12
      105  s335   op163 assign         i32:L37  i32:L55
      106  s338   op4   call           i32:L55  i32:K13=12
      107  s341   op163 assign         i32:L38  i32:L55
      108  s344   op4   call           i32:L55  i32:K13=12
      109  s347   op163 assign         i32:L39  i32:L55
      110  s350   op4   call           i32:L55  i32:K13=12
      111  s353   op163 assign         i32:L40  i32:L55
      112  s356   op4   call           i32:L55  i32:K13=12
      113  s359   op163 assign         i32:L41  i32:L55
      114  s362   op4   call           i32:L55  i32:K13=12
      115  s365   op163 assign         i32:L42  i32:L55
      116  s368   op4   call           i32:L55  i32:K13=12
      117  s371   op163 assign         i32:L33  i32:L55
      118  s374   op4   call           i32:L55  i32:K13=12
      119  s377   op163 assign         i32:L43  i32:L55
      120  s380   op4   call           i32:L55  i32:K13=12
      121  s383   op163 assign         i32:L44  i32:L55
      122  s386   op4   call           i32:L55  i32:K13=12
      123  s389   op163 assign         i32:L45  i32:L55
      124  s392   op195                i32:K43=512  i64:L4  i64:K37=256
      125  s396   op91                 i32:L55  i32:L33  i32:K29=255
      126  s400   op202                i32:L56  i32:L43  i32:K9=8
      127  s404   op91                 i32:L56  i32:L56  i32:K74=65280
      128  s408   op159                i32:L55  i32:L55  i32:L56
      129  s412   op202                i32:L56  i32:L44  i32:K11=16
      130  s416   op91                 i32:L56  i32:L56  i32:K72=16711680
      131  s420   op159                i32:L55  i32:L55  i32:L56
      132  s424   op163 assign         i32:L43  i32:L55
      133  s427   op163 assign         i64:L46  i64:K0=0
      134  s430   op37  br             i32:K396=142
      135  s432   op4   call           i64:L55  i32:K60=9  i64:K0=0
      136  s435   op201                i32:L55  i64:L55
      137  s438   op4   call           void:-  i32:K55=13  i32:L55
      138  s441   op235 global.get     i64:L55  i32:K1=1
      139  s444   op132 add            i64:L55  i64:L55  i64:K127=2960
      140  s448   op44  store          i32:K1=1  i64:L55  i64:K0=0
      141  s452   op37  br             i32:K150=98
      142  s454   op235 global.get     i64:L55  i32:K1=1
      143  s457   op132 add            i64:L55  i64:L55  i64:K127=2960
      144  s461   op204 load           i32:L55  i64:L55  i64:K0=0
      145  s465   op22  br_if          i32:L55  i32:K228=153  i32:K1276=146
      146  s469   op4   call           i64:L55  i32:K60=9  i64:K0=0
      147  s472   op201                i32:L55  i64:L55
      148  s475   op4   call           void:-  i32:K55=13  i32:L55
      149  s478   op235 global.get     i64:L55  i32:K1=1
      150  s481   op132 add            i64:L55  i64:L55  i64:K127=2960
      151  s485   op44  store          i32:K1=1  i64:L55  i64:K0=0
      152  s489   op37  br             i32:K228=153
      153  s491   op4   call           i32:L55  i32:K13=12
      154  s494   op163 assign         i32:L33  i32:L55
      155  s497   op91                 i32:L55  i32:L55  i32:K29=255
      156  s501   op22  br_if          i32:L55  i32:K1277=157  i32:K228=153
      157  s505   op132 add            i64:L56  i64:L4  i64:K37=256
      158  s509   op132 add            i64:L55  i64:L46  i64:L56
      159  s513   op132 add            i64:L55  i64:L55  i64:K2=2
      160  s517   op163 assign         i32:L56  i32:L33
      161  s520   op44  store          i32:L33  i64:L55  i64:K0=0
      162  s524   op132 add            i64:L55  i64:L46  i64:K1=1
      163  s528   op163 assign         i64:L46  i64:L55
      164  s531   op55                 i64:L55  i64:K450=93  i32*:K396=142  i32*:K614=165
      165  s536   op98                 i32:L34  i64:L4  i64:K1278=380
      166  s540   op44  store          i32:K0=0  i64:L4  i64:K1279=351
      167  s544   op202                i32:L56  i32:L32  i32:K17=24
      168  s548   op202                i32:L57  i32:L31  i32:K11=16
      169  s552   op91                 i32:L57  i32:L57  i32:K72=16711680
      170  s556   op159                i32:L56  i32:L56  i32:L57
      171  s560   op202                i32:L57  i32:L30  i32:K9=8
      172  s564   op91                 i32:L57  i32:L57  i32:K74=65280
      173  s568   op159                i32:L56  i32:L56  i32:L57
      174  s572   op91                 i32:L57  i32:L29  i32:K29=255
      175  s576   op159                i32:L56  i32:L56  i32:L57
      176  s580   op163 assign         i32:L29  i32:L56
      177  s583   op98                 i32:L56  i64:L4  i64:K1280=376
      178  s587   op202                i32:L56  i32:L28  i32:K17=24
      179  s591   op202                i32:L57  i32:L27  i32:K11=16
      180  s595   op91                 i32:L57  i32:L57  i32:K72=16711680
      181  s599   op159                i32:L56  i32:L56  i32:L57
      182  s603   op202                i32:L57  i32:L26  i32:K9=8
      183  s607   op91                 i32:L57  i32:L57  i32:K74=65280
      184  s611   op159                i32:L56  i32:L56  i32:L57
      185  s615   op91                 i32:L57  i32:L25  i32:K29=255
      186  s619   op159                i32:L56  i32:L56  i32:L57
      187  s623   op163 assign         i32:L25  i32:L56
      188  s626   op98                 i32:L56  i64:L4  i64:K1281=372
      189  s630   op202                i32:L56  i32:L24  i32:K17=24
      190  s634   op202                i32:L57  i32:L23  i32:K11=16
      191  s638   op91                 i32:L57  i32:L57  i32:K72=16711680
      192  s642   op159                i32:L56  i32:L56  i32:L57
      193  s646   op202                i32:L57  i32:L22  i32:K9=8
      194  s650   op91                 i32:L57  i32:L57  i32:K74=65280
      195  s654   op159                i32:L56  i32:L56  i32:L57
      196  s658   op91                 i32:L57  i32:L21  i32:K29=255
      197  s662   op159                i32:L56  i32:L56  i32:L57
      198  s666   op163 assign         i32:L23  i32:L56
      199  s669   op98                 i32:L56  i64:L4  i64:K1282=368
      200  s673   op202                i32:L56  i32:L20  i32:K17=24
      201  s677   op202                i32:L57  i32:L19  i32:K11=16
      202  s681   op91                 i32:L57  i32:L57  i32:K72=16711680
      203  s685   op159                i32:L56  i32:L56  i32:L57
      204  s689   op202                i32:L57  i32:L18  i32:K9=8
      205  s693   op91                 i32:L57  i32:L57  i32:K74=65280
      206  s697   op159                i32:L56  i32:L56  i32:L57
      207  s701   op91                 i32:L57  i32:L17  i32:K29=255
      208  s705   op159                i32:L56  i32:L56  i32:L57
      209  s709   op163 assign         i32:L24  i32:L56
      210  s712   op98                 i32:L56  i64:L4  i64:K1283=364
      211  s716   op202                i32:L56  i32:L16  i32:K17=24
      212  s720   op202                i32:L57  i32:L15  i32:K11=16
      213  s724   op91                 i32:L57  i32:L57  i32:K72=16711680
      214  s728   op159                i32:L56  i32:L56  i32:L57
      215  s732   op202                i32:L57  i32:L14  i32:K9=8
      216  s736   op91                 i32:L57  i32:L57  i32:K74=65280
      217  s740   op159                i32:L56  i32:L56  i32:L57
      218  s744   op91                 i32:L57  i32:L13  i32:K29=255
      219  s748   op159                i32:L56  i32:L56  i32:L57
      220  s752   op163 assign         i32:L26  i32:L56
      221  s755   op98                 i32:L56  i64:L4  i64:K246=360
      222  s759   op202                i32:L56  i32:L12  i32:K17=24
      223  s763   op202                i32:L57  i32:L11  i32:K11=16
      224  s767   op91                 i32:L57  i32:L57  i32:K72=16711680
      225  s771   op159                i32:L56  i32:L56  i32:L57
      226  s775   op202                i32:L57  i32:L10  i32:K9=8
      227  s779   op91                 i32:L57  i32:L57  i32:K74=65280
      228  s783   op159                i32:L56  i32:L56  i32:L57
      229  s787   op91                 i32:L57  i32:L9  i32:K29=255
      230  s791   op159                i32:L56  i32:L56  i32:L57
      231  s795   op163 assign         i32:L27  i32:L56
      232  s798   op98                 i32:L56  i64:L4  i64:K1284=356
      233  s802   op202                i32:L56  i32:L8  i32:K17=24
      234  s806   op202                i32:L57  i32:L7  i32:K11=16
      235  s810   op91                 i32:L57  i32:L57  i32:K72=16711680
      236  s814   op159                i32:L56  i32:L56  i32:L57
      237  s818   op202                i32:L57  i32:L6  i32:K9=8
      238  s822   op91                 i32:L57  i32:L57  i32:K74=65280
      239  s826   op159                i32:L56  i32:L56  i32:L57
      240  s830   op91                 i32:L57  i32:L5  i32:K29=255
      241  s834   op159                i32:L56  i32:L56  i32:L57
      242  s838   op163 assign         i32:L28  i32:L56
      243  s841   op98                 i32:L56  i64:L4  i64:K44=352
      244  s845   op132 add            i64:L55  i64:L4  i64:K52=128
      245  s849   op4   call           i64:L55  i32:K14=18  i64:L55  i32:K0=0  i64:K52=128
      246  s852   op202                i32:L55  i32:L45  i32:K17=24
      247  s856   op163 assign         i32:L5  i32:L55
      248  s859   op163 assign         i64:L46  i64:K0=0
      249  s862   op37  br             i32:K136=250
      250  s864   op132 add            i64:L55  i64:L4  i64:K52=128
      251  s868   op201                i32:L56  i64:L46
      252  s871   op202                i32:L56  i32:L56  i32:K5=3
      253  s875   op21                 i32:L56  i32:L56  i32:K131=1016
      254  s879   op163 assign         i32:L33  i32:L56
      255  s882   op192                i32:L56  i32:L56  i32:K7=5
      256  s886   op10                 i64:L56  i32:L56
      257  s889   op202                i64:L56  i64:L56  i64:K2=2
      258  s893   op132 add            i64:L55  i64:L55  i64:L56
      259  s897   op132 add            i64:L56  i64:L4  i64:K37=256
      260  s901   op132 add            i64:L56  i64:L56  i64:L46
      261  s905   op204 load           i32:L56  i64:L56  i64:K0=0
      262  s909   op202                i32:L56  i32:L56  i32:L33
      263  s913   op142                i32:L57  i64:L55  i64:K0=0
      264  s917   op159                i32:L56  i32:L56  i32:L57
      265  s921   op98                 i32:L56  i64:L55  i64:K0=0
      266  s925   op132 add            i64:L55  i64:L4  i64:K52=128
      267  s929   op159                i64:L56  i64:L46  i64:K1=1
      268  s933   op163 assign         i64:L47  i64:L56
      269  s936   op201                i32:L56  i64:L56
      270  s939   op202                i32:L56  i32:L56  i32:K5=3
      271  s943   op21                 i32:L56  i32:L56  i32:K131=1016
      272  s947   op163 assign         i32:L33  i32:L56
      273  s950   op192                i32:L56  i32:L56  i32:K7=5
      274  s954   op10                 i64:L56  i32:L56
      275  s957   op202                i64:L56  i64:L56  i64:K2=2
      276  s961   op132 add            i64:L55  i64:L55  i64:L56
      277  s965   op163 assign         i64:L48  i64:L55
      278  s968   op132 add            i64:L56  i64:L4  i64:K37=256
      279  s972   op132 add            i64:L56  i64:L56  i64:L47
      280  s976   op204 load           i32:L56  i64:L56  i64:K0=0
      281  s980   op202                i32:L56  i32:L56  i32:L33
      282  s984   op142                i32:L57  i64:L55  i64:K0=0
      283  s988   op159                i32:L56  i32:L56  i32:L57
      284  s992   op98                 i32:L56  i64:L55  i64:K0=0
      285  s996   op132 add            i64:L55  i64:L46  i64:K2=2
      286  s1000  op163 assign         i64:L46  i64:L55
      287  s1003  op55                 i64:L55  i64:K52=128  i32*:K136=250  i32*:K1285=288
      288  s1008  op132 add            i64:L55  i64:L4  i64:K43=512
      289  s1012  op4   call           i64:L55  i32:K14=18  i64:L55  i32:K0=0  i64:K52=128
      290  s1015  op98                 i32:K1=1  i64:L4  i64:K43=512
      291  s1019  op132 add            i64:L55  i64:L4  i64:K3=384
      292  s1023  op132 add            i64:L56  i64:L4  i64:K52=128
      293  s1027  op4   call           i64:L55  i32:K53=19  i64:L55  i64:L56  i64:K52=128
      294  s1030  op132 add            i64:L55  i64:L4  i64:K43=512
      295  s1034  op132 add            i64:L56  i64:L4  i64:K43=512
      296  s1038  op132 add            i64:L57  i64:L4  i64:K3=384
      297  s1042  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      298  s1045  op132 add            i64:L55  i64:L4  i64:K3=384
      299  s1049  op132 add            i64:L56  i64:L4  i64:K3=384
      300  s1053  op132 add            i64:L57  i64:L4  i64:K3=384
      301  s1057  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      302  s1060  op132 add            i64:L55  i64:L4  i64:K3=384
      303  s1064  op132 add            i64:L56  i64:L4  i64:K3=384
      304  s1068  op132 add            i64:L57  i64:L4  i64:K3=384
      305  s1072  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      306  s1075  op132 add            i64:L55  i64:L4  i64:K3=384
      307  s1079  op132 add            i64:L56  i64:L4  i64:K3=384
      308  s1083  op132 add            i64:L57  i64:L4  i64:K3=384
      309  s1087  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      310  s1090  op132 add            i64:L55  i64:L4  i64:K3=384
      311  s1094  op132 add            i64:L56  i64:L4  i64:K3=384
      312  s1098  op132 add            i64:L57  i64:L4  i64:K3=384
      313  s1102  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      314  s1105  op132 add            i64:L55  i64:L4  i64:K3=384
      315  s1109  op132 add            i64:L56  i64:L4  i64:K3=384
      316  s1113  op132 add            i64:L57  i64:L4  i64:K3=384
      317  s1117  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      318  s1120  op132 add            i64:L55  i64:L4  i64:K3=384
      319  s1124  op132 add            i64:L56  i64:L4  i64:K3=384
      320  s1128  op132 add            i64:L57  i64:L4  i64:K3=384
      321  s1132  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      322  s1135  op132 add            i64:L55  i64:L4  i64:K3=384
      323  s1139  op132 add            i64:L56  i64:L4  i64:K3=384
      324  s1143  op132 add            i64:L57  i64:L4  i64:K3=384
      325  s1147  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      326  s1150  op132 add            i64:L55  i64:L4  i64:K3=384
      327  s1154  op132 add            i64:L56  i64:L4  i64:K3=384
      328  s1158  op132 add            i64:L57  i64:L4  i64:K3=384
      329  s1162  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      330  s1165  op132 add            i64:L55  i64:L4  i64:K3=384
      331  s1169  op132 add            i64:L56  i64:L4  i64:K3=384
      332  s1173  op132 add            i64:L57  i64:L4  i64:K3=384
      333  s1177  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      334  s1180  op132 add            i64:L55  i64:L4  i64:K3=384
      335  s1184  op132 add            i64:L56  i64:L4  i64:K3=384
      336  s1188  op132 add            i64:L57  i64:L4  i64:K3=384
      337  s1192  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      338  s1195  op132 add            i64:L55  i64:L4  i64:K3=384
      339  s1199  op132 add            i64:L56  i64:L4  i64:K3=384
      340  s1203  op132 add            i64:L57  i64:L4  i64:K3=384
      341  s1207  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      342  s1210  op132 add            i64:L55  i64:L4  i64:K3=384
      343  s1214  op132 add            i64:L56  i64:L4  i64:K3=384
      344  s1218  op132 add            i64:L57  i64:L4  i64:K3=384
      345  s1222  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      346  s1225  op132 add            i64:L55  i64:L4  i64:K3=384
      347  s1229  op132 add            i64:L56  i64:L4  i64:K3=384
      348  s1233  op132 add            i64:L57  i64:L4  i64:K3=384
      349  s1237  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      350  s1240  op132 add            i64:L55  i64:L4  i64:K3=384
      351  s1244  op132 add            i64:L56  i64:L4  i64:K3=384
      352  s1248  op132 add            i64:L57  i64:L4  i64:K3=384
      353  s1252  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      354  s1255  op132 add            i64:L55  i64:L4  i64:K3=384
      355  s1259  op132 add            i64:L56  i64:L4  i64:K3=384
      356  s1263  op132 add            i64:L57  i64:L4  i64:K3=384
      357  s1267  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      358  s1270  op132 add            i64:L55  i64:L4  i64:K3=384
      359  s1274  op132 add            i64:L56  i64:L4  i64:K3=384
      360  s1278  op132 add            i64:L57  i64:L4  i64:K3=384
      361  s1282  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      362  s1285  op132 add            i64:L55  i64:L4  i64:K43=512
      363  s1289  op132 add            i64:L56  i64:L4  i64:K43=512
      364  s1293  op132 add            i64:L57  i64:L4  i64:K3=384
      365  s1297  op4   call           void:-  i32:K24=30  i64:L55  i64:L56  i64:L57
      366  s1300  op132 add            i64:L56  i64:L4  i64:K43=512
      367  s1304  op4   call           i64:L55  i32:K53=19  i64:L4  i64:L56  i64:K52=128
      368  s1307  op163 assign         i64:L46  i64:L55
      369  s1310  op163 assign         i64:L47  i64:K0=0
      370  s1313  op37  br             i32:K229=371
      371  s1315  op132 add            i64:L55  i64:L46  i64:K43=512
      372  s1319  op132 add            i64:L55  i64:L55  i64:L47
      373  s1323  op201                i32:L57  i64:L47
      374  s1326  op202                i32:L57  i32:L57  i32:K5=3
      375  s1330  op21                 i32:L57  i32:L57  i32:K131=1016
      376  s1334  op163 assign         i32:L33  i32:L57
      377  s1337  op192                i32:L57  i32:L57  i32:K7=5
      378  s1341  op10                 i64:L57  i32:L57
      379  s1344  op202                i64:L57  i64:L57  i64:K2=2
      380  s1348  op132 add            i64:L56  i64:L46  i64:L57
      381  s1352  op142                i32:L56  i64:L56  i64:K0=0
      382  s1356  op192                i32:L56  i32:L56  i32:L33
      383  s1360  op44  store          i32:L56  i64:L55  i64:K0=0
      384  s1364  op132 add            i64:L55  i64:L46  i64:K43=512
      385  s1368  op159                i64:L56  i64:L47  i64:K1=1
      386  s1372  op163 assign         i64:L48  i64:L56
      387  s1375  op132 add            i64:L55  i64:L55  i64:L56
      388  s1379  op201                i32:L57  i64:L56
      389  s1382  op202                i32:L57  i32:L57  i32:K5=3
      390  s1386  op21                 i32:L57  i32:L57  i32:K131=1016
      391  s1390  op163 assign         i32:L33  i32:L57
      392  s1393  op192                i32:L57  i32:L57  i32:K7=5
      393  s1397  op10                 i64:L57  i32:L57
      394  s1400  op202                i64:L57  i64:L57  i64:K2=2
      395  s1404  op132 add            i64:L56  i64:L46  i64:L57
      396  s1408  op142                i32:L56  i64:L56  i64:K0=0
      397  s1412  op163 assign         i32:L57  i32:L33
      398  s1415  op192                i32:L56  i32:L56  i32:L33
      399  s1419  op44  store          i32:L56  i64:L55  i64:K0=0
      400  s1423  op132 add            i64:L55  i64:L47  i64:K2=2
      401  s1427  op163 assign         i64:L47  i64:L55
      402  s1430  op55                 i64:L55  i64:K52=128  i32*:K229=371  i32*:K258=403
      403  s1435  op132 add            i64:L56  i64:L46  i64:K43=512
      404  s1439  op4   call           i64:L55  i32:K53=19  i64:L1  i64:L56  i64:K52=128
      405  s1442  op163 assign         i64:L47  i64:L55
      406  s1445  op132 add            i64:L55  i64:L55  i64:K1286=136
      407  s1449  op159                i32:L56  i32:L43  i32:L5
      408  s1453  op163 assign         i32:L30  i32:L56
      409  s1456  op98                 i32:L56  i64:L55  i64:K0=0
      410  s1460  op132 add            i64:L55  i64:L47  i64:K1287=132
      411  s1464  op202                i32:L56  i32:L42  i32:K17=24
      412  s1468  op202                i32:L57  i32:L41  i32:K11=16
      413  s1472  op91                 i32:L57  i32:L57  i32:K72=16711680
      414  s1476  op159                i32:L56  i32:L56  i32:L57
      415  s1480  op202                i32:L57  i32:L40  i32:K9=8
      416  s1484  op91                 i32:L57  i32:L57  i32:K74=65280
      417  s1488  op159                i32:L56  i32:L56  i32:L57
      418  s1492  op91                 i32:L57  i32:L39  i32:K29=255
      419  s1496  op159                i32:L56  i32:L56  i32:L57
      420  s1500  op163 assign         i32:L31  i32:L56
      421  s1503  op98                 i32:L56  i64:L55  i64:K0=0
      422  s1507  op132 add            i64:L55  i64:L47  i64:K52=128
      423  s1511  op202                i32:L56  i32:L38  i32:K17=24
      424  s1515  op202                i32:L57  i32:L37  i32:K11=16
      425  s1519  op91                 i32:L57  i32:L57  i32:K72=16711680
      426  s1523  op159                i32:L56  i32:L56  i32:L57
      427  s1527  op202                i32:L57  i32:L36  i32:K9=8
      428  s1531  op91                 i32:L57  i32:L57  i32:K74=65280
      429  s1535  op159                i32:L56  i32:L56  i32:L57
      430  s1539  op91                 i32:L57  i32:L35  i32:K29=255
      431  s1543  op159                i32:L56  i32:L56  i32:L57
      432  s1547  op163 assign         i32:L32  i32:L56
      433  s1550  op98                 i32:L56  i64:L55  i64:K0=0
      434  s1554  op132 add            i64:L55  i64:L47  i64:K260=140
      435  s1558  op163 assign         i64:L1  i64:L55
      436  s1561  op132 add            i32:L55  i32:L3  i32:K116=63
      437  s1565  op192                i32:L55  i32:L55  i32:K20=6
      438  s1569  op10                 i64:L55  i32:L55
      439  s1572  op163 assign         i64:L49  i64:L55
      440  s1575  op163 assign         i64:L50  i64:K0=0
      441  s1578  op163 assign         i32:L22  i32:K0=0
      442  s1581  op37  br             i32:K227=443
      443  s1583  op202                i32:L56  i32:L22  i32:K20=6
      444  s1587  op163 assign         i32:L33  i32:L56
      445  s1590  op132 add            i32:L56  i32:L56  i32:K15=64
      446  s1594  op68                 i32:L57  i32:L3  i32:L56
      447  s1598  op70                 i32:L55  i32:L57  i32:L3  i32:L56
      448  s1603  op163 assign         i32:L56  i32:L33
      449  s1606  op65                 i32:L55  i32:L55  i32:L33
      450  s1610  op163 assign         i32:L35  i32:L55
      451  s1613  op163 assign         i32:L8  i32:K0=0
      452  s1616  op163 assign         i32:L33  i32:L28
      453  s1619  op163 assign         i32:L9  i32:K413=1634760805
      454  s1622  op163 assign         i32:L10  i32:L32
      455  s1625  op163 assign         i32:L11  i32:L23
      456  s1628  op163 assign         i32:L5  i32:L27
      457  s1631  op163 assign         i32:L12  i32:K417=857760878
      458  s1634  op163 assign         i32:L13  i32:L31
      459  s1637  op163 assign         i32:L14  i32:L25
      460  s1640  op163 assign         i32:L6  i32:L26
      461  s1643  op163 assign         i32:L15  i32:K426=2036477234
      462  s1646  op163 assign         i32:L16  i32:L30
      463  s1649  op163 assign         i32:L17  i32:L29
      464  s1652  op163 assign         i32:L7  i32:L24
      465  s1655  op163 assign         i32:L18  i32:K444=1797285236
      466  s1658  op163 assign         i32:L19  i32:L22
      467  s1661  op163 assign         i32:L55  i32:L34
      468  s1664  op163 assign         i32:L20  i32:L34
      469  s1667  op37  br             i32:K453=470
      470  s1669  op132 add            i32:L56  i32:L18  i32:L7
      471  s1673  op21                 i32:L55  i32:L19  i32:L56
      472  s1677  op136                i32:L55  i32:L55  i32:K11=16
      473  s1681  op163 assign         i32:L19  i32:L55
      474  s1684  op132 add            i32:L55  i32:L55  i32:L20
      475  s1688  op163 assign         i32:L20  i32:L55
      476  s1691  op21                 i32:L55  i32:L55  i32:L7
      477  s1695  op136                i32:L55  i32:L55  i32:K13=12
      478  s1699  op163 assign         i32:L7  i32:L55
      479  s1702  op132 add            i32:L55  i32:L55  i32:L56
      480  s1706  op163 assign         i32:L18  i32:L55
      481  s1709  op21                 i32:L55  i32:L55  i32:L19
      482  s1713  op136                i32:L55  i32:L55  i32:K9=8
      483  s1717  op163 assign         i32:L19  i32:L55
      484  s1720  op132 add            i32:L55  i32:L55  i32:L20
      485  s1724  op163 assign         i32:L20  i32:L55
      486  s1727  op21                 i32:L55  i32:L55  i32:L7
      487  s1731  op136                i32:L55  i32:L55  i32:K12=7
      488  s1735  op163 assign         i32:L7  i32:L55
      489  s1738  op132 add            i32:L56  i32:L15  i32:L6
      490  s1742  op21                 i32:L55  i32:L16  i32:L56
      491  s1746  op136                i32:L55  i32:L55  i32:K11=16
      492  s1750  op163 assign         i32:L16  i32:L55
      493  s1753  op132 add            i32:L55  i32:L55  i32:L17
      494  s1757  op163 assign         i32:L17  i32:L55
      495  s1760  op21                 i32:L55  i32:L55  i32:L6
      496  s1764  op136                i32:L55  i32:L55  i32:K13=12
      497  s1768  op163 assign         i32:L6  i32:L55
      498  s1771  op132 add            i32:L55  i32:L55  i32:L56
      499  s1775  op163 assign         i32:L15  i32:L55
      500  s1778  op21                 i32:L55  i32:L55  i32:L16
      501  s1782  op136                i32:L55  i32:L55  i32:K9=8
      502  s1786  op163 assign         i32:L16  i32:L55
      503  s1789  op132 add            i32:L55  i32:L55  i32:L17
      504  s1793  op163 assign         i32:L17  i32:L55
      505  s1796  op21                 i32:L55  i32:L55  i32:L6
      506  s1800  op136                i32:L55  i32:L55  i32:K12=7
      507  s1804  op163 assign         i32:L6  i32:L55
      508  s1807  op132 add            i32:L56  i32:L12  i32:L5
      509  s1811  op21                 i32:L55  i32:L13  i32:L56
      510  s1815  op136                i32:L55  i32:L55  i32:K11=16
      511  s1819  op163 assign         i32:L13  i32:L55
      512  s1822  op132 add            i32:L55  i32:L55  i32:L14
      513  s1826  op163 assign         i32:L14  i32:L55
      514  s1829  op21                 i32:L55  i32:L55  i32:L5
      515  s1833  op136                i32:L55  i32:L55  i32:K13=12
      516  s1837  op163 assign         i32:L5  i32:L55
      517  s1840  op132 add            i32:L55  i32:L55  i32:L56
      518  s1844  op163 assign         i32:L12  i32:L55
      519  s1847  op21                 i32:L55  i32:L55  i32:L13
      520  s1851  op136                i32:L55  i32:L55  i32:K9=8
      521  s1855  op163 assign         i32:L13  i32:L55
      522  s1858  op132 add            i32:L55  i32:L55  i32:L14
      523  s1862  op163 assign         i32:L14  i32:L55
      524  s1865  op21                 i32:L55  i32:L55  i32:L5
      525  s1869  op136                i32:L55  i32:L55  i32:K12=7
      526  s1873  op163 assign         i32:L5  i32:L55
      527  s1876  op163 assign         i32:L57  i32:L33
      528  s1879  op132 add            i32:L56  i32:L9  i32:L33
      529  s1883  op21                 i32:L55  i32:L10  i32:L56
      530  s1887  op136                i32:L55  i32:L55  i32:K11=16
      531  s1891  op163 assign         i32:L10  i32:L55
      532  s1894  op132 add            i32:L55  i32:L55  i32:L11
      533  s1898  op163 assign         i32:L11  i32:L55
      534  s1901  op21                 i32:L55  i32:L55  i32:L33
      535  s1905  op136                i32:L55  i32:L55  i32:K13=12
      536  s1909  op163 assign         i32:L33  i32:L55
      537  s1912  op132 add            i32:L55  i32:L55  i32:L56
      538  s1916  op163 assign         i32:L9  i32:L55
      539  s1919  op21                 i32:L55  i32:L55  i32:L10
      540  s1923  op136                i32:L55  i32:L55  i32:K9=8
      541  s1927  op163 assign         i32:L10  i32:L55
      542  s1930  op132 add            i32:L55  i32:L55  i32:L11
      543  s1934  op163 assign         i32:L11  i32:L55
      544  s1937  op163 assign         i32:L56  i32:L33
      545  s1940  op21                 i32:L55  i32:L55  i32:L33
      546  s1944  op136                i32:L55  i32:L55  i32:K12=7
      547  s1948  op163 assign         i32:L33  i32:L55
      548  s1951  op176                i32:L55  i32:L8  i32:K14=18
      549  s1955  op163 assign         i32:L21  i32:L55
      550  s1958  op132 add            i32:L55  i32:L8  i32:K2=2
      551  s1962  op163 assign         i32:L8  i32:L55
      552  s1965  op163 assign         i32:L55  i32:L21
      553  s1968  op22  br_if          i32:L21  i32:K453=470  i32:K1294=554
      554  s1972  op132 add            i32:L56  i32:L19  i32:L22
      555  s1976  op163 assign         i32:L8  i32:L56
      556  s1979  op44  store          i32:L56  i64:L46  i64:K1295=444
      557  s1983  op192                i32:L56  i32:L56  i32:K17=24
      558  s1987  op44  store          i32:L56  i64:L46  i64:K1296=447
      559  s1991  op192                i32:L56  i32:L8  i32:K11=16
      560  s1995  op44  store          i32:L56  i64:L46  i64:K1297=446
      561  s1999  op192                i32:L56  i32:L8  i32:K9=8
      562  s2003  op44  store          i32:L56  i64:L46  i64:K360=445
      563  s2007  op132 add            i32:L56  i32:L16  i32:L30
      564  s2011  op163 assign         i32:L8  i32:L56
      565  s2014  op44  store          i32:L56  i64:L46  i64:K1298=440
      566  s2018  op192                i32:L56  i32:L56  i32:K17=24
      567  s2022  op44  store          i32:L56  i64:L46  i64:K227=443
      568  s2026  op192                i32:L56  i32:L8  i32:K11=16
      569  s2030  op44  store          i32:L56  i64:L46  i64:K524=442
      570  s2034  op192                i32:L56  i32:L8  i32:K9=8
      571  s2038  op44  store          i32:L56  i64:L46  i64:K1299=441
      572  s2042  op132 add            i32:L56  i32:L13  i32:L31
      573  s2046  op163 assign         i32:L8  i32:L56
      574  s2049  op44  store          i32:L56  i64:L46  i64:K1300=436
      575  s2053  op192                i32:L56  i32:L56  i32:K17=24
      576  s2057  op44  store          i32:L56  i64:L46  i64:K1301=439
      577  s2061  op192                i32:L56  i32:L8  i32:K11=16
      578  s2065  op44  store          i32:L56  i64:L46  i64:K517=438
      579  s2069  op192                i32:L56  i32:L8  i32:K9=8
      580  s2073  op44  store          i32:L56  i64:L46  i64:K1302=437
      581  s2077  op132 add            i32:L56  i32:L10  i32:L32
      582  s2081  op163 assign         i32:L8  i32:L56
      583  s2084  op44  store          i32:L56  i64:L46  i64:K421=432
      584  s2088  op192                i32:L56  i32:L56  i32:K17=24
      585  s2092  op44  store          i32:L56  i64:L46  i64:K1303=435
      586  s2096  op192                i32:L56  i32:L8  i32:K11=16
      587  s2100  op44  store          i32:L56  i64:L46  i64:K237=434
      588  s2104  op192                i32:L56  i32:L8  i32:K9=8
      589  s2108  op44  store          i32:L56  i64:L46  i64:K1304=433
      590  s2112  op132 add            i32:L56  i32:L20  i32:L34
      591  s2116  op163 assign         i32:L8  i32:L56
      592  s2119  op44  store          i32:L56  i64:L46  i64:K235=428
      593  s2123  op192                i32:L56  i32:L56  i32:K17=24
      594  s2127  op44  store          i32:L56  i64:L46  i64:K1305=431
      595  s2131  op192                i32:L56  i32:L8  i32:K11=16
      596  s2135  op44  store          i32:L56  i64:L46  i64:K1306=430
      597  s2139  op192                i32:L56  i32:L8  i32:K9=8
      598  s2143  op44  store          i32:L56  i64:L46  i64:K1307=429
      599  s2147  op132 add            i32:L56  i32:L17  i32:L29
      600  s2151  op163 assign         i32:L8  i32:L56
      601  s2154  op44  store          i32:L56  i64:L46  i64:K232=424
      602  s2158  op192                i32:L56  i32:L56  i32:K17=24
      603  s2162  op44  store          i32:L56  i64:L46  i64:K1308=427
      604  s2166  op192                i32:L56  i32:L8  i32:K11=16
      605  s2170  op44  store          i32:L56  i64:L46  i64:K1309=426
      606  s2174  op192                i32:L56  i32:L8  i32:K9=8
      607  s2178  op44  store          i32:L56  i64:L46  i64:K1310=425
      608  s2182  op132 add            i32:L56  i32:L14  i32:L25
      609  s2186  op163 assign         i32:L8  i32:L56
      610  s2189  op44  store          i32:L56  i64:L46  i64:K1311=420
      611  s2193  op192                i32:L56  i32:L56  i32:K17=24
      612  s2197  op44  store          i32:L56  i64:L46  i64:K1312=423
      613  s2201  op192                i32:L56  i32:L8  i32:K11=16
      614  s2205  op44  store          i32:L56  i64:L46  i64:K1313=422
      615  s2209  op192                i32:L56  i32:L8  i32:K9=8
      616  s2213  op44  store          i32:L56  i64:L46  i64:K1314=421
      617  s2217  op132 add            i32:L56  i32:L11  i32:L23
      618  s2221  op163 assign         i32:L8  i32:L56
      619  s2224  op44  store          i32:L56  i64:L46  i64:K424=416
      620  s2228  op192                i32:L56  i32:L56  i32:K17=24
      621  s2232  op44  store          i32:L56  i64:L46  i64:K1315=419
      622  s2236  op192                i32:L56  i32:L8  i32:K11=16
      623  s2240  op44  store          i32:L56  i64:L46  i64:K1316=418
      624  s2244  op192                i32:L56  i32:L8  i32:K9=8
      625  s2248  op44  store          i32:L56  i64:L46  i64:K1317=417
      626  s2252  op132 add            i32:L56  i32:L7  i32:L24
      627  s2256  op163 assign         i32:L7  i32:L56
      628  s2259  op44  store          i32:L56  i64:L46  i64:K148=412
      629  s2263  op192                i32:L56  i32:L56  i32:K17=24
      630  s2267  op44  store          i32:L56  i64:L46  i64:K234=415
      631  s2271  op192                i32:L56  i32:L7  i32:K11=16
      632  s2275  op44  store          i32:L56  i64:L46  i64:K275=414
      633  s2279  op192                i32:L56  i32:L7  i32:K9=8
      634  s2283  op44  store          i32:L56  i64:L46  i64:K273=413
      635  s2287  op132 add            i32:L56  i32:L6  i32:L26
      636  s2291  op163 assign         i32:L6  i32:L56
      637  s2294  op44  store          i32:L56  i64:L46  i64:K175=408
      638  s2298  op192                i32:L56  i32:L56  i32:K17=24
      639  s2302  op44  store          i32:L56  i64:L46  i64:K268=411
      640  s2306  op192                i32:L56  i32:L6  i32:K11=16
      641  s2310  op44  store          i32:L56  i64:L46  i64:K264=410
      642  s2314  op192                i32:L56  i32:L6  i32:K9=8
      643  s2318  op44  store          i32:L56  i64:L46  i64:K233=409
      644  s2322  op132 add            i32:L56  i32:L5  i32:L27
      645  s2326  op163 assign         i32:L5  i32:L56
      646  s2329  op44  store          i32:L56  i64:L46  i64:K272=404
      647  s2333  op192                i32:L56  i32:L56  i32:K17=24
      648  s2337  op44  store          i32:L56  i64:L46  i64:K265=407
      649  s2341  op192                i32:L56  i32:L5  i32:K11=16
      650  s2345  op44  store          i32:L56  i64:L46  i64:K270=406
      651  s2349  op192                i32:L56  i32:L5  i32:K9=8
      652  s2353  op44  store          i32:L56  i64:L46  i64:K271=405
      653  s2357  op163 assign         i32:L57  i32:L28
      654  s2360  op132 add            i32:L56  i32:L33  i32:L28
      655  s2364  op163 assign         i32:L33  i32:L56
      656  s2367  op44  store          i32:L56  i64:L46  i64:K85=400
      657  s2371  op192                i32:L56  i32:L56  i32:K17=24
      658  s2375  op44  store          i32:L56  i64:L46  i64:K258=403
      659  s2379  op192                i32:L56  i32:L33  i32:K11=16
      660  s2383  op44  store          i32:L56  i64:L46  i64:K178=402
      661  s2387  op192                i32:L56  i32:L33  i32:K9=8
      662  s2391  op44  store          i32:L56  i64:L46  i64:K274=401
      663  s2395  op132 add            i32:L56  i32:L18  i32:K444=1797285236
      664  s2399  op163 assign         i32:L33  i32:L56
      665  s2402  op44  store          i32:L56  i64:L46  i64:K255=396
      666  s2406  op192                i32:L56  i32:L56  i32:K17=24
      667  s2410  op44  store          i32:L56  i64:L46  i64:K257=399
      668  s2414  op192                i32:L56  i32:L33  i32:K11=16
      669  s2418  op44  store          i32:L56  i64:L46  i64:K256=398
      670  s2422  op192                i32:L56  i32:L33  i32:K9=8
      671  s2426  op44  store          i32:L56  i64:L46  i64:K135=397
      672  s2430  op132 add            i32:L56  i32:L15  i32:K426=2036477234
      673  s2434  op163 assign         i32:L33  i32:L56
      674  s2437  op44  store          i32:L56  i64:L46  i64:K99=392
      675  s2441  op192                i32:L56  i32:L56  i32:K17=24
      676  s2445  op44  store          i32:L56  i64:L46  i64:K254=395
      677  s2449  op192                i32:L56  i32:L33  i32:K11=16
      678  s2453  op44  store          i32:L56  i64:L46  i64:K253=394
      679  s2457  op192                i32:L56  i32:L33  i32:K9=8
      680  s2461  op44  store          i32:L56  i64:L46  i64:K252=393
      681  s2465  op132 add            i32:L56  i32:L12  i32:K417=857760878
      682  s2469  op163 assign         i32:L33  i32:L56
      683  s2472  op44  store          i32:L56  i64:L46  i64:K151=388
      684  s2476  op192                i32:L56  i32:L56  i32:K17=24
      685  s2480  op44  store          i32:L56  i64:L46  i64:K179=391
      686  s2484  op192                i32:L56  i32:L33  i32:K11=16
      687  s2488  op44  store          i32:L56  i64:L46  i64:K251=390
      688  s2492  op192                i32:L56  i32:L33  i32:K9=8
      689  s2496  op44  store          i32:L56  i64:L46  i64:K250=389
      690  s2500  op132 add            i32:L56  i32:L9  i32:K413=1634760805
      691  s2504  op163 assign         i32:L33  i32:L56
      692  s2507  op44  store          i32:L56  i64:L46  i64:K3=384
      693  s2511  op192                i32:L56  i32:L56  i32:K17=24
      694  s2515  op44  store          i32:L56  i64:L46  i64:K230=387
      695  s2519  op192                i32:L56  i32:L33  i32:K11=16
      696  s2523  op44  store          i32:L56  i64:L46  i64:K284=386
      697  s2527  op192                i32:L56  i32:L33  i32:K9=8
      698  s2531  op44  store          i32:L56  i64:L46  i64:K286=385
      699  s2535  op202                i64:L55  i64:L50  i64:K20=6
      700  s2539  op163 assign         i64:L48  i64:L55
      701  s2542  op201                i32:L55  i64:L55
      702  s2545  op163 assign         i32:L33  i32:L55
      703  s2548  op132 add            i32:L55  i32:L55  i32:K15=64
      704  s2552  op163 assign         i32:L56  i32:L3
      705  s2555  op122                i32:L55  i32:L3  i32*:K225=712  i32*:K1318=719
      706  s2560  op132 add            i32:L55  i32:L22  i32:K1=1
      707  s2564  op163 assign         i32:L22  i32:L55
      708  s2567  op132 add            i64:L55  i64:L50  i64:K1=1
      709  s2571  op163 assign         i64:L50  i64:L55
      710  s2574  op163 assign         i64:L56  i64:L49
      711  s2577  op55                 i64:L55  i64:L49  i32*:K227=443  i32*:K1319=765
      712  s2582  op10                 i64:L55  i32:L35
      713  s2585  op163 assign         i64:L51  i64:L55
      714  s2588  op91                 i64:L55  i64:L55  i64:K1=1
      715  s2592  op163 assign         i64:L52  i64:L55
      716  s2595  op163 assign         i64:L47  i64:K0=0
      717  s2598  op163 assign         i32:L55  i32:L35
      718  s2601  op152                i32:L35  i32:K1=1  i32*:K459=722  i32*:K1321=724
      719  s2606  op163 assign         i32:L55  i32:L33
      720  s2609  op163 assign         i32:L56  i32:L3
      721  s2612  op59                 i32:L33  i32:L3  i32*:K217=706  i32*:K225=712
      722  s2617  op163 assign         i64:L55  i64:L52
      723  s2620  op22  br_if          i64:L52  i32:K1323=754  i32:K217=706
      724  s2624  op91                 i64:L55  i64:L51  i64:K1324=4294967294
      725  s2628  op163 assign         i64:L53  i64:L55
      726  s2631  op163 assign         i64:L47  i64:K0=0
      727  s2634  op37  br             i32:K471=728
      728  s2636  op132 add            i64:L56  i64:L47  i64:L48
      729  s2640  op163 assign         i64:L51  i64:L56
      730  s2643  op132 add            i64:L55  i64:L1  i64:L56
      731  s2647  op132 add            i64:L56  i64:L46  i64:K3=384
      732  s2651  op132 add            i64:L56  i64:L56  i64:L47
      733  s2655  op204 load           i32:L56  i64:L56  i64:K0=0
      734  s2659  op132 add            i64:L57  i64:L0  i64:L51
      735  s2663  op204 load           i32:L57  i64:L57  i64:K0=0
      736  s2667  op21                 i32:L56  i32:L56  i32:L57
      737  s2671  op44  store          i32:L56  i64:L55  i64:K0=0
      738  s2675  op159                i64:L56  i64:L47  i64:K1=1
      739  s2679  op163 assign         i64:L51  i64:L56
      740  s2682  op132 add            i64:L56  i64:L56  i64:L48
      741  s2686  op163 assign         i64:L54  i64:L56
      742  s2689  op132 add            i64:L55  i64:L1  i64:L56
      743  s2693  op132 add            i64:L56  i64:L46  i64:K3=384
      744  s2697  op132 add            i64:L56  i64:L56  i64:L51
      745  s2701  op204 load           i32:L56  i64:L56  i64:K0=0
      746  s2705  op132 add            i64:L57  i64:L0  i64:L54
      747  s2709  op204 load           i32:L57  i64:L57  i64:K0=0
      748  s2713  op21                 i32:L56  i32:L56  i32:L57
      749  s2717  op44  store          i32:L56  i64:L55  i64:K0=0
      750  s2721  op132 add            i64:L55  i64:L47  i64:K2=2
      751  s2725  op163 assign         i64:L47  i64:L55
      752  s2728  op163 assign         i64:L56  i64:L53
      753  s2731  op55                 i64:L55  i64:L53  i32*:K471=728  i32*:K459=722
      754  s2736  op132 add            i64:L56  i64:L47  i64:L48
      755  s2740  op163 assign         i64:L48  i64:L56
      756  s2743  op132 add            i64:L55  i64:L1  i64:L56
      757  s2747  op132 add            i64:L56  i64:L46  i64:K3=384
      758  s2751  op132 add            i64:L56  i64:L56  i64:L47
      759  s2755  op204 load           i32:L56  i64:L56  i64:K0=0
      760  s2759  op132 add            i64:L57  i64:L0  i64:L48
      761  s2763  op204 load           i32:L57  i64:L57  i64:K0=0
      762  s2767  op21                 i32:L56  i32:L56  i32:L57
      763  s2771  op44  store          i32:L56  i64:L55  i64:K0=0
      764  s2775  op37  br             i32:K217=706
      765  s2777  op163 assign         i64:L55  i64:L2
      766  s2780  op132 add            i32:L56  i32:L3  i32:K260=140
      767  s2784  op98                 i32:L56  i64:L2  i64:K0=0
      768  s2788  op37  br             i32:K20=6
```
