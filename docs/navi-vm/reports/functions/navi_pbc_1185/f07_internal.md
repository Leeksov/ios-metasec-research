# navi_pbc_1185 · func 7 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 7 |
| wasm function index | 27  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i64, i64, i32) -> void  [type 16]` |
| body size | 6,539 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#7 |

## Frame and locals

- locals: 113 in 4 groups — 55×i32, 0×i64, 58×i32, 0×i64
- frame: **2813 slots** (22504 bytes), from replaying `sub_31AC164`
- instructions: **775**
- index-stream entries: 776  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 29

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 174 | 22.5% | 24 | assign |
| `op132` | 148 | 19.1% | 32 | add |
| `op44` | 76 | 9.8% | 32 | store |
| `op4` | 74 | 9.5% | 24 | call |
| `op192` | 55 | 7.1% | 32 |  |
| `op202` | 45 | 5.8% | 32 |  |
| `op159` | 38 | 4.9% | 32 |  |
| `op91` | 36 | 4.6% | 32 |  |
| `op21` | 23 | 3.0% | 32 |  |
| `op136` | 16 | 2.1% | 32 |  |
| `op98` | 15 | 1.9% | 32 |  |
| `op204` | 12 | 1.5% | 32 | load |
| `op37` | 11 | 1.4% | 16 | br |
| `op22` | 9 | 1.2% | 32 | br_if |
| `op235` | 8 | 1.0% | 24 | global.get |
| `op201` | 8 | 1.0% | 24 |  |
| `op10` | 6 | 0.8% | 24 |  |
| `op55` | 5 | 0.6% | 40 |  |
| `op142` | 4 | 0.5% | 32 |  |
| `op65` | 2 | 0.3% | 32 |  |
| `op175` | 2 | 0.3% | 24 |  |
| `op59` | 1 | 0.1% | 40 |  |
| `op122` | 1 | 0.1% | 40 |  |
| `op176` | 1 | 0.1% | 32 |  |
| `op195` | 1 | 0.1% | 32 |  |
| `op68` | 1 | 0.1% | 32 |  |
| `op70` | 1 | 0.1% | 40 |  |
| `op152` | 1 | 0.1% | 40 |  |
| `op19` | 1 | 0.1% | 16 | return |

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
| 251 | s872 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 55, 0, 60 |
| 295 | s1035 | `op4` | i64 | `env.memset` | `(i64, i32, i64) -> i64` | 55, 0, 60 |
| 299 | s1050 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 55, 56, 60 |
| 303 | s1065 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 307 | s1080 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 311 | s1095 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 315 | s1110 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 319 | s1125 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 323 | s1140 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 327 | s1155 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 331 | s1170 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 335 | s1185 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 339 | s1200 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 343 | s1215 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 347 | s1230 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 351 | s1245 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 355 | s1260 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 359 | s1275 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 363 | s1290 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 367 | s1305 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 371 | s1320 | `op4` | void | `func30` | `(i64, i64, i64) -> void` | 55, 56, 57 |
| 373 | s1327 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 4, 56, 60 |
| 410 | s1462 | `op4` | i64 | `env.memcpy` | `(i64, i64, i64) -> i64` | 1, 56, 60 |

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
        1  s3     op65                 i64:L55  i64:L55  i64:K201=640
        2  s7     op163 assign         i64:L4  i64:L55
        3  s10    op175                i32:K0=0  i64:L55
        4  s13    op163 assign         i64:L55  i64:L0
        5  s16    op22  br_if          i64:L0  i32:K61=9  i32:K17=6
        6  s20    op132 add            i64:L55  i64:L4  i64:K201=640
        7  s24    op175                i32:K0=0  i64:L55
        8  s27    op19  return         void:-
        9  s29    op163 assign         i64:L55  i64:L1
       10  s32    op22  br_if          i64:L1  i32:K43=11  i32:K17=6
       11  s36    op163 assign         i64:L55  i64:L2
       12  s39    op22  br_if          i64:L2  i32:K65=13  i32:K17=6
       13  s43    op235 global.get     i64:L55  i32:K1=1
       14  s46    op132 add            i64:L55  i64:L55  i64:K131=7584
       15  s50    op204 load           i32:L55  i64:L55  i64:K0=0
       16  s54    op22  br_if          i32:L55  i32:K70=17  i32:K590=91
       17  s58    op4   call           i32:L55  i32:K16=12
       18  s61    op163 assign         i32:L5  i32:L55
       19  s64    op4   call           i32:L55  i32:K16=12
       20  s67    op163 assign         i32:L6  i32:L55
       21  s70    op4   call           i32:L55  i32:K16=12
       22  s73    op163 assign         i32:L7  i32:L55
       23  s76    op4   call           i32:L55  i32:K16=12
       24  s79    op163 assign         i32:L8  i32:L55
       25  s82    op4   call           i32:L55  i32:K16=12
       26  s85    op163 assign         i32:L9  i32:L55
       27  s88    op4   call           i32:L55  i32:K16=12
       28  s91    op163 assign         i32:L10  i32:L55
       29  s94    op4   call           i32:L55  i32:K16=12
       30  s97    op163 assign         i32:L11  i32:L55
       31  s100   op4   call           i32:L55  i32:K16=12
       32  s103   op163 assign         i32:L12  i32:L55
       33  s106   op4   call           i32:L55  i32:K16=12
       34  s109   op163 assign         i32:L13  i32:L55
       35  s112   op4   call           i32:L55  i32:K16=12
       36  s115   op163 assign         i32:L14  i32:L55
       37  s118   op4   call           i32:L55  i32:K16=12
       38  s121   op163 assign         i32:L15  i32:L55
       39  s124   op4   call           i32:L55  i32:K16=12
       40  s127   op163 assign         i32:L16  i32:L55
       41  s130   op4   call           i32:L55  i32:K16=12
       42  s133   op163 assign         i32:L17  i32:L55
       43  s136   op4   call           i32:L55  i32:K16=12
       44  s139   op163 assign         i32:L18  i32:L55
       45  s142   op4   call           i32:L55  i32:K16=12
       46  s145   op163 assign         i32:L19  i32:L55
       47  s148   op4   call           i32:L55  i32:K16=12
       48  s151   op163 assign         i32:L20  i32:L55
       49  s154   op4   call           i32:L55  i32:K16=12
       50  s157   op163 assign         i32:L21  i32:L55
       51  s160   op4   call           i32:L55  i32:K16=12
       52  s163   op163 assign         i32:L22  i32:L55
       53  s166   op4   call           i32:L55  i32:K16=12
       54  s169   op163 assign         i32:L23  i32:L55
       55  s172   op4   call           i32:L55  i32:K16=12
       56  s175   op163 assign         i32:L24  i32:L55
       57  s178   op4   call           i32:L55  i32:K16=12
       58  s181   op163 assign         i32:L25  i32:L55
       59  s184   op4   call           i32:L55  i32:K16=12
       60  s187   op163 assign         i32:L26  i32:L55
       61  s190   op4   call           i32:L55  i32:K16=12
       62  s193   op163 assign         i32:L27  i32:L55
       63  s196   op4   call           i32:L55  i32:K16=12
       64  s199   op163 assign         i32:L28  i32:L55
       65  s202   op4   call           i32:L55  i32:K16=12
       66  s205   op163 assign         i32:L29  i32:L55
       67  s208   op4   call           i32:L55  i32:K16=12
       68  s211   op163 assign         i32:L30  i32:L55
       69  s214   op4   call           i32:L55  i32:K16=12
       70  s217   op163 assign         i32:L31  i32:L55
       71  s220   op4   call           i32:L55  i32:K16=12
       72  s223   op163 assign         i32:L32  i32:L55
       73  s226   op4   call           i32:L55  i32:K16=12
       74  s229   op91                 i32:L55  i32:L55  i32:K33=255
       75  s233   op4   call           i32:L56  i32:K16=12
       76  s236   op202                i32:L56  i32:L56  i32:K9=8
       77  s240   op91                 i32:L56  i32:L56  i32:K77=65280
       78  s244   op159                i32:L55  i32:L55  i32:L56
       79  s248   op4   call           i32:L56  i32:K16=12
       80  s251   op202                i32:L56  i32:L56  i32:K11=16
       81  s255   op91                 i32:L56  i32:L56  i32:K76=16711680
       82  s259   op159                i32:L55  i32:L55  i32:L56
       83  s263   op163 assign         i32:L33  i32:L55
       84  s266   op4   call           i32:L55  i32:K16=12
       85  s269   op202                i32:L55  i32:L55  i32:K15=24
       86  s273   op163 assign         i32:L34  i32:L55
       87  s276   op235 global.get     i64:L55  i32:K1=1
       88  s279   op132 add            i64:L55  i64:L55  i64:K131=7584
       89  s283   op204 load           i32:L55  i64:L55  i64:K0=0
       90  s287   op22  br_if          i32:L55  i32:K164=98  i32:K1599=135
       91  s291   op4   call           i64:L55  i32:K61=9  i64:K0=0
       92  s294   op201                i32:L55  i64:L55
       93  s297   op4   call           void:-  i32:K65=13  i32:L55
       94  s300   op235 global.get     i64:L55  i32:K1=1
       95  s303   op132 add            i64:L55  i64:L55  i64:K131=7584
       96  s307   op44  store          i32:K1=1  i64:L55  i64:K0=0
       97  s311   op37  br             i32:K70=17
       98  s313   op159                i32:L55  i32:L33  i32:L34
       99  s317   op163 assign         i32:L34  i32:L55
      100  s320   op4   call           i32:L55  i32:K16=12
      101  s323   op163 assign         i32:L35  i32:L55
      102  s326   op4   call           i32:L55  i32:K16=12
      103  s329   op163 assign         i32:L36  i32:L55
      104  s332   op4   call           i32:L55  i32:K16=12
      105  s335   op163 assign         i32:L37  i32:L55
      106  s338   op4   call           i32:L55  i32:K16=12
      107  s341   op163 assign         i32:L38  i32:L55
      108  s344   op4   call           i32:L55  i32:K16=12
      109  s347   op163 assign         i32:L39  i32:L55
      110  s350   op4   call           i32:L55  i32:K16=12
      111  s353   op163 assign         i32:L40  i32:L55
      112  s356   op4   call           i32:L55  i32:K16=12
      113  s359   op163 assign         i32:L41  i32:L55
      114  s362   op4   call           i32:L55  i32:K16=12
      115  s365   op163 assign         i32:L42  i32:L55
      116  s368   op4   call           i32:L55  i32:K16=12
      117  s371   op163 assign         i32:L33  i32:L55
      118  s374   op4   call           i32:L55  i32:K16=12
      119  s377   op163 assign         i32:L43  i32:L55
      120  s380   op4   call           i32:L55  i32:K16=12
      121  s383   op163 assign         i32:L44  i32:L55
      122  s386   op4   call           i32:L55  i32:K16=12
      123  s389   op163 assign         i32:L45  i32:L55
      124  s392   op195                i32:K48=512  i64:L4  i64:K39=256
      125  s396   op91                 i32:L55  i32:L33  i32:K33=255
      126  s400   op202                i32:L56  i32:L43  i32:K9=8
      127  s404   op91                 i32:L56  i32:L56  i32:K77=65280
      128  s408   op159                i32:L55  i32:L55  i32:L56
      129  s412   op202                i32:L56  i32:L44  i32:K11=16
      130  s416   op91                 i32:L56  i32:L56  i32:K76=16711680
      131  s420   op159                i32:L55  i32:L55  i32:L56
      132  s424   op163 assign         i32:L43  i32:L55
      133  s427   op163 assign         i64:L46  i64:K0=0
      134  s430   op37  br             i32:K320=142
      135  s432   op4   call           i64:L55  i32:K61=9  i64:K0=0
      136  s435   op201                i32:L55  i64:L55
      137  s438   op4   call           void:-  i32:K65=13  i32:L55
      138  s441   op235 global.get     i64:L55  i32:K1=1
      139  s444   op132 add            i64:L55  i64:L55  i64:K131=7584
      140  s448   op44  store          i32:K1=1  i64:L55  i64:K0=0
      141  s452   op37  br             i32:K164=98
      142  s454   op235 global.get     i64:L55  i32:K1=1
      143  s457   op132 add            i64:L55  i64:L55  i64:K131=7584
      144  s461   op204 load           i32:L55  i64:L55  i64:K0=0
      145  s465   op22  br_if          i32:L55  i32:K237=153  i32:K1602=146
      146  s469   op4   call           i64:L55  i32:K61=9  i64:K0=0
      147  s472   op201                i32:L55  i64:L55
      148  s475   op4   call           void:-  i32:K65=13  i32:L55
      149  s478   op235 global.get     i64:L55  i32:K1=1
      150  s481   op132 add            i64:L55  i64:L55  i64:K131=7584
      151  s485   op44  store          i32:K1=1  i64:L55  i64:K0=0
      152  s489   op37  br             i32:K237=153
      153  s491   op4   call           i32:L55  i32:K16=12
      154  s494   op163 assign         i32:L33  i32:L55
      155  s497   op91                 i32:L55  i32:L55  i32:K33=255
      156  s501   op22  br_if          i32:L55  i32:K1603=157  i32:K237=153
      157  s505   op132 add            i64:L56  i64:L4  i64:K39=256
      158  s509   op132 add            i64:L55  i64:L46  i64:L56
      159  s513   op132 add            i64:L55  i64:L55  i64:K2=2
      160  s517   op163 assign         i32:L56  i32:L33
      161  s520   op44  store          i32:L33  i64:L55  i64:K0=0
      162  s524   op132 add            i64:L55  i64:L46  i64:K1=1
      163  s528   op163 assign         i64:L46  i64:L55
      164  s531   op55                 i64:L55  i64:K563=93  i32*:K320=142  i32*:K263=165
      165  s536   op44  store          i32:K263=165  i64:L4  i64:K1604=258
      166  s540   op98                 i32:L34  i64:L4  i64:K1605=380
      167  s544   op44  store          i32:K0=0  i64:L4  i64:K1606=351
      168  s548   op235 global.get     i64:L56  i32:K1=1
      169  s551   op132 add            i64:L56  i64:L56  i64:K659=2960
      170  s555   op204 load           i32:L56  i64:L56  i64:K0=0
      171  s559   op132 add            i32:L56  i32:L56  i32:K1=1
      172  s563   op44  store          i32:L56  i64:L4  i64:K386=259
      173  s567   op202                i32:L56  i32:L32  i32:K15=24
      174  s571   op202                i32:L57  i32:L31  i32:K11=16
      175  s575   op91                 i32:L57  i32:L57  i32:K76=16711680
      176  s579   op159                i32:L56  i32:L56  i32:L57
      177  s583   op202                i32:L57  i32:L30  i32:K9=8
      178  s587   op91                 i32:L57  i32:L57  i32:K77=65280
      179  s591   op159                i32:L56  i32:L56  i32:L57
      180  s595   op91                 i32:L57  i32:L29  i32:K33=255
      181  s599   op159                i32:L56  i32:L56  i32:L57
      182  s603   op163 assign         i32:L29  i32:L56
      183  s606   op98                 i32:L56  i64:L4  i64:K1607=376
      184  s610   op202                i32:L56  i32:L28  i32:K15=24
      185  s614   op202                i32:L57  i32:L27  i32:K11=16
      186  s618   op91                 i32:L57  i32:L57  i32:K76=16711680
      187  s622   op159                i32:L56  i32:L56  i32:L57
      188  s626   op202                i32:L57  i32:L26  i32:K9=8
      189  s630   op91                 i32:L57  i32:L57  i32:K77=65280
      190  s634   op159                i32:L56  i32:L56  i32:L57
      191  s638   op91                 i32:L57  i32:L25  i32:K33=255
      192  s642   op159                i32:L56  i32:L56  i32:L57
      193  s646   op163 assign         i32:L25  i32:L56
      194  s649   op98                 i32:L56  i64:L4  i64:K1608=372
      195  s653   op202                i32:L56  i32:L24  i32:K15=24
      196  s657   op202                i32:L57  i32:L23  i32:K11=16
      197  s661   op91                 i32:L57  i32:L57  i32:K76=16711680
      198  s665   op159                i32:L56  i32:L56  i32:L57
      199  s669   op202                i32:L57  i32:L22  i32:K9=8
      200  s673   op91                 i32:L57  i32:L57  i32:K77=65280
      201  s677   op159                i32:L56  i32:L56  i32:L57
      202  s681   op91                 i32:L57  i32:L21  i32:K33=255
      203  s685   op159                i32:L56  i32:L56  i32:L57
      204  s689   op163 assign         i32:L23  i32:L56
      205  s692   op98                 i32:L56  i64:L4  i64:K1609=368
      206  s696   op202                i32:L56  i32:L20  i32:K15=24
      207  s700   op202                i32:L57  i32:L19  i32:K11=16
      208  s704   op91                 i32:L57  i32:L57  i32:K76=16711680
      209  s708   op159                i32:L56  i32:L56  i32:L57
      210  s712   op202                i32:L57  i32:L18  i32:K9=8
      211  s716   op91                 i32:L57  i32:L57  i32:K77=65280
      212  s720   op159                i32:L56  i32:L56  i32:L57
      213  s724   op91                 i32:L57  i32:L17  i32:K33=255
      214  s728   op159                i32:L56  i32:L56  i32:L57
      215  s732   op163 assign         i32:L24  i32:L56
      216  s735   op98                 i32:L56  i64:L4  i64:K1610=364
      217  s739   op202                i32:L56  i32:L16  i32:K15=24
      218  s743   op202                i32:L57  i32:L15  i32:K11=16
      219  s747   op91                 i32:L57  i32:L57  i32:K76=16711680
      220  s751   op159                i32:L56  i32:L56  i32:L57
      221  s755   op202                i32:L57  i32:L14  i32:K9=8
      222  s759   op91                 i32:L57  i32:L57  i32:K77=65280
      223  s763   op159                i32:L56  i32:L56  i32:L57
      224  s767   op91                 i32:L57  i32:L13  i32:K33=255
      225  s771   op159                i32:L56  i32:L56  i32:L57
      226  s775   op163 assign         i32:L26  i32:L56
      227  s778   op98                 i32:L56  i64:L4  i64:K207=360
      228  s782   op202                i32:L56  i32:L12  i32:K15=24
      229  s786   op202                i32:L57  i32:L11  i32:K11=16
      230  s790   op91                 i32:L57  i32:L57  i32:K76=16711680
      231  s794   op159                i32:L56  i32:L56  i32:L57
      232  s798   op202                i32:L57  i32:L10  i32:K9=8
      233  s802   op91                 i32:L57  i32:L57  i32:K77=65280
      234  s806   op159                i32:L56  i32:L56  i32:L57
      235  s810   op91                 i32:L57  i32:L9  i32:K33=255
      236  s814   op159                i32:L56  i32:L56  i32:L57
      237  s818   op163 assign         i32:L27  i32:L56
      238  s821   op98                 i32:L56  i64:L4  i64:K1611=356
      239  s825   op202                i32:L56  i32:L8  i32:K15=24
      240  s829   op202                i32:L57  i32:L7  i32:K11=16
      241  s833   op91                 i32:L57  i32:L57  i32:K76=16711680
      242  s837   op159                i32:L56  i32:L56  i32:L57
      243  s841   op202                i32:L57  i32:L6  i32:K9=8
      244  s845   op91                 i32:L57  i32:L57  i32:K77=65280
      245  s849   op159                i32:L56  i32:L56  i32:L57
      246  s853   op91                 i32:L57  i32:L5  i32:K33=255
      247  s857   op159                i32:L56  i32:L56  i32:L57
      248  s861   op163 assign         i32:L28  i32:L56
      249  s864   op98                 i32:L56  i64:L4  i64:K46=352
      250  s868   op132 add            i64:L55  i64:L4  i64:K60=128
      251  s872   op4   call           i64:L55  i32:K10=18  i64:L55  i32:K0=0  i64:K60=128
      252  s875   op202                i32:L55  i32:L45  i32:K15=24
      253  s879   op163 assign         i32:L5  i32:L55
      254  s882   op163 assign         i64:L46  i64:K0=0
      255  s885   op37  br             i32:K39=256
      256  s887   op132 add            i64:L55  i64:L4  i64:K60=128
      257  s891   op201                i32:L56  i64:L46
      258  s894   op202                i32:L56  i32:L56  i32:K6=3
      259  s898   op21                 i32:L56  i32:L56  i32:K195=1016
      260  s902   op163 assign         i32:L33  i32:L56
      261  s905   op192                i32:L56  i32:L56  i32:K8=5
      262  s909   op10                 i64:L56  i32:L56
      263  s912   op202                i64:L56  i64:L56  i64:K2=2
      264  s916   op132 add            i64:L55  i64:L55  i64:L56
      265  s920   op132 add            i64:L56  i64:L4  i64:K39=256
      266  s924   op132 add            i64:L56  i64:L56  i64:L46
      267  s928   op204 load           i32:L56  i64:L56  i64:K0=0
      268  s932   op202                i32:L56  i32:L56  i32:L33
      269  s936   op142                i32:L57  i64:L55  i64:K0=0
      270  s940   op159                i32:L56  i32:L56  i32:L57
      271  s944   op98                 i32:L56  i64:L55  i64:K0=0
      272  s948   op132 add            i64:L55  i64:L4  i64:K60=128
      273  s952   op159                i64:L56  i64:L46  i64:K1=1
      274  s956   op163 assign         i64:L47  i64:L56
      275  s959   op201                i32:L56  i64:L56
      276  s962   op202                i32:L56  i32:L56  i32:K6=3
      277  s966   op21                 i32:L56  i32:L56  i32:K195=1016
      278  s970   op163 assign         i32:L33  i32:L56
      279  s973   op192                i32:L56  i32:L56  i32:K8=5
      280  s977   op10                 i64:L56  i32:L56
      281  s980   op202                i64:L56  i64:L56  i64:K2=2
      282  s984   op132 add            i64:L55  i64:L55  i64:L56
      283  s988   op163 assign         i64:L48  i64:L55
      284  s991   op132 add            i64:L56  i64:L4  i64:K39=256
      285  s995   op132 add            i64:L56  i64:L56  i64:L47
      286  s999   op204 load           i32:L56  i64:L56  i64:K0=0
      287  s1003  op202                i32:L56  i32:L56  i32:L33
      288  s1007  op142                i32:L57  i64:L55  i64:K0=0
      289  s1011  op159                i32:L56  i32:L56  i32:L57
      290  s1015  op98                 i32:L56  i64:L55  i64:K0=0
      291  s1019  op132 add            i64:L55  i64:L46  i64:K2=2
      292  s1023  op163 assign         i64:L46  i64:L55
      293  s1026  op55                 i64:L55  i64:K60=128  i32*:K39=256  i32*:K1613=294
      294  s1031  op132 add            i64:L55  i64:L4  i64:K48=512
      295  s1035  op4   call           i64:L55  i32:K10=18  i64:L55  i32:K0=0  i64:K60=128
      296  s1038  op98                 i32:K1=1  i64:L4  i64:K48=512
      297  s1042  op132 add            i64:L55  i64:L4  i64:K3=384
      298  s1046  op132 add            i64:L56  i64:L4  i64:K60=128
      299  s1050  op4   call           i64:L55  i32:K63=19  i64:L55  i64:L56  i64:K60=128
      300  s1053  op132 add            i64:L55  i64:L4  i64:K48=512
      301  s1057  op132 add            i64:L56  i64:L4  i64:K48=512
      302  s1061  op132 add            i64:L57  i64:L4  i64:K3=384
      303  s1065  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      304  s1068  op132 add            i64:L55  i64:L4  i64:K3=384
      305  s1072  op132 add            i64:L56  i64:L4  i64:K3=384
      306  s1076  op132 add            i64:L57  i64:L4  i64:K3=384
      307  s1080  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      308  s1083  op132 add            i64:L55  i64:L4  i64:K3=384
      309  s1087  op132 add            i64:L56  i64:L4  i64:K3=384
      310  s1091  op132 add            i64:L57  i64:L4  i64:K3=384
      311  s1095  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      312  s1098  op132 add            i64:L55  i64:L4  i64:K3=384
      313  s1102  op132 add            i64:L56  i64:L4  i64:K3=384
      314  s1106  op132 add            i64:L57  i64:L4  i64:K3=384
      315  s1110  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      316  s1113  op132 add            i64:L55  i64:L4  i64:K3=384
      317  s1117  op132 add            i64:L56  i64:L4  i64:K3=384
      318  s1121  op132 add            i64:L57  i64:L4  i64:K3=384
      319  s1125  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      320  s1128  op132 add            i64:L55  i64:L4  i64:K3=384
      321  s1132  op132 add            i64:L56  i64:L4  i64:K3=384
      322  s1136  op132 add            i64:L57  i64:L4  i64:K3=384
      323  s1140  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      324  s1143  op132 add            i64:L55  i64:L4  i64:K3=384
      325  s1147  op132 add            i64:L56  i64:L4  i64:K3=384
      326  s1151  op132 add            i64:L57  i64:L4  i64:K3=384
      327  s1155  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      328  s1158  op132 add            i64:L55  i64:L4  i64:K3=384
      329  s1162  op132 add            i64:L56  i64:L4  i64:K3=384
      330  s1166  op132 add            i64:L57  i64:L4  i64:K3=384
      331  s1170  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      332  s1173  op132 add            i64:L55  i64:L4  i64:K3=384
      333  s1177  op132 add            i64:L56  i64:L4  i64:K3=384
      334  s1181  op132 add            i64:L57  i64:L4  i64:K3=384
      335  s1185  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      336  s1188  op132 add            i64:L55  i64:L4  i64:K3=384
      337  s1192  op132 add            i64:L56  i64:L4  i64:K3=384
      338  s1196  op132 add            i64:L57  i64:L4  i64:K3=384
      339  s1200  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      340  s1203  op132 add            i64:L55  i64:L4  i64:K3=384
      341  s1207  op132 add            i64:L56  i64:L4  i64:K3=384
      342  s1211  op132 add            i64:L57  i64:L4  i64:K3=384
      343  s1215  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      344  s1218  op132 add            i64:L55  i64:L4  i64:K3=384
      345  s1222  op132 add            i64:L56  i64:L4  i64:K3=384
      346  s1226  op132 add            i64:L57  i64:L4  i64:K3=384
      347  s1230  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      348  s1233  op132 add            i64:L55  i64:L4  i64:K3=384
      349  s1237  op132 add            i64:L56  i64:L4  i64:K3=384
      350  s1241  op132 add            i64:L57  i64:L4  i64:K3=384
      351  s1245  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      352  s1248  op132 add            i64:L55  i64:L4  i64:K3=384
      353  s1252  op132 add            i64:L56  i64:L4  i64:K3=384
      354  s1256  op132 add            i64:L57  i64:L4  i64:K3=384
      355  s1260  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      356  s1263  op132 add            i64:L55  i64:L4  i64:K3=384
      357  s1267  op132 add            i64:L56  i64:L4  i64:K3=384
      358  s1271  op132 add            i64:L57  i64:L4  i64:K3=384
      359  s1275  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      360  s1278  op132 add            i64:L55  i64:L4  i64:K3=384
      361  s1282  op132 add            i64:L56  i64:L4  i64:K3=384
      362  s1286  op132 add            i64:L57  i64:L4  i64:K3=384
      363  s1290  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      364  s1293  op132 add            i64:L55  i64:L4  i64:K3=384
      365  s1297  op132 add            i64:L56  i64:L4  i64:K3=384
      366  s1301  op132 add            i64:L57  i64:L4  i64:K3=384
      367  s1305  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      368  s1308  op132 add            i64:L55  i64:L4  i64:K48=512
      369  s1312  op132 add            i64:L56  i64:L4  i64:K48=512
      370  s1316  op132 add            i64:L57  i64:L4  i64:K3=384
      371  s1320  op4   call           void:-  i32:K26=30  i64:L55  i64:L56  i64:L57
      372  s1323  op132 add            i64:L56  i64:L4  i64:K48=512
      373  s1327  op4   call           i64:L55  i32:K63=19  i64:L4  i64:L56  i64:K60=128
      374  s1330  op163 assign         i64:L46  i64:L55
      375  s1333  op163 assign         i64:L47  i64:K0=0
      376  s1336  op37  br             i32:K267=377
      377  s1338  op132 add            i64:L55  i64:L46  i64:K48=512
      378  s1342  op132 add            i64:L55  i64:L55  i64:L47
      379  s1346  op201                i32:L57  i64:L47
      380  s1349  op202                i32:L57  i32:L57  i32:K6=3
      381  s1353  op21                 i32:L57  i32:L57  i32:K195=1016
      382  s1357  op163 assign         i32:L33  i32:L57
      383  s1360  op192                i32:L57  i32:L57  i32:K8=5
      384  s1364  op10                 i64:L57  i32:L57
      385  s1367  op202                i64:L57  i64:L57  i64:K2=2
      386  s1371  op132 add            i64:L56  i64:L46  i64:L57
      387  s1375  op142                i32:L56  i64:L56  i64:K0=0
      388  s1379  op192                i32:L56  i32:L56  i32:L33
      389  s1383  op44  store          i32:L56  i64:L55  i64:K0=0
      390  s1387  op132 add            i64:L55  i64:L46  i64:K48=512
      391  s1391  op159                i64:L56  i64:L47  i64:K1=1
      392  s1395  op163 assign         i64:L48  i64:L56
      393  s1398  op132 add            i64:L55  i64:L55  i64:L56
      394  s1402  op201                i32:L57  i64:L56
      395  s1405  op202                i32:L57  i32:L57  i32:K6=3
      396  s1409  op21                 i32:L57  i32:L57  i32:K195=1016
      397  s1413  op163 assign         i32:L33  i32:L57
      398  s1416  op192                i32:L57  i32:L57  i32:K8=5
      399  s1420  op10                 i64:L57  i32:L57
      400  s1423  op202                i64:L57  i64:L57  i64:K2=2
      401  s1427  op132 add            i64:L56  i64:L46  i64:L57
      402  s1431  op142                i32:L56  i64:L56  i64:K0=0
      403  s1435  op163 assign         i32:L57  i32:L33
      404  s1438  op192                i32:L56  i32:L56  i32:L33
      405  s1442  op44  store          i32:L56  i64:L55  i64:K0=0
      406  s1446  op132 add            i64:L55  i64:L47  i64:K2=2
      407  s1450  op163 assign         i64:L47  i64:L55
      408  s1453  op55                 i64:L55  i64:K60=128  i32*:K267=377  i32*:K262=409
      409  s1458  op132 add            i64:L56  i64:L46  i64:K48=512
      410  s1462  op4   call           i64:L55  i32:K63=19  i64:L1  i64:L56  i64:K60=128
      411  s1465  op163 assign         i64:L47  i64:L55
      412  s1468  op132 add            i64:L55  i64:L55  i64:K1614=136
      413  s1472  op159                i32:L56  i32:L43  i32:L5
      414  s1476  op163 assign         i32:L30  i32:L56
      415  s1479  op98                 i32:L56  i64:L55  i64:K0=0
      416  s1483  op132 add            i64:L55  i64:L47  i64:K1615=132
      417  s1487  op202                i32:L56  i32:L42  i32:K15=24
      418  s1491  op202                i32:L57  i32:L41  i32:K11=16
      419  s1495  op91                 i32:L57  i32:L57  i32:K76=16711680
      420  s1499  op159                i32:L56  i32:L56  i32:L57
      421  s1503  op202                i32:L57  i32:L40  i32:K9=8
      422  s1507  op91                 i32:L57  i32:L57  i32:K77=65280
      423  s1511  op159                i32:L56  i32:L56  i32:L57
      424  s1515  op91                 i32:L57  i32:L39  i32:K33=255
      425  s1519  op159                i32:L56  i32:L56  i32:L57
      426  s1523  op163 assign         i32:L31  i32:L56
      427  s1526  op98                 i32:L56  i64:L55  i64:K0=0
      428  s1530  op132 add            i64:L55  i64:L47  i64:K60=128
      429  s1534  op202                i32:L56  i32:L38  i32:K15=24
      430  s1538  op202                i32:L57  i32:L37  i32:K11=16
      431  s1542  op91                 i32:L57  i32:L57  i32:K76=16711680
      432  s1546  op159                i32:L56  i32:L56  i32:L57
      433  s1550  op202                i32:L57  i32:L36  i32:K9=8
      434  s1554  op91                 i32:L57  i32:L57  i32:K77=65280
      435  s1558  op159                i32:L56  i32:L56  i32:L57
      436  s1562  op91                 i32:L57  i32:L35  i32:K33=255
      437  s1566  op159                i32:L56  i32:L56  i32:L57
      438  s1570  op163 assign         i32:L32  i32:L56
      439  s1573  op98                 i32:L56  i64:L55  i64:K0=0
      440  s1577  op132 add            i64:L55  i64:L47  i64:K249=140
      441  s1581  op163 assign         i64:L1  i64:L55
      442  s1584  op132 add            i32:L55  i32:L3  i32:K75=63
      443  s1588  op192                i32:L55  i32:L55  i32:K17=6
      444  s1592  op10                 i64:L55  i32:L55
      445  s1595  op163 assign         i64:L49  i64:L55
      446  s1598  op163 assign         i64:L50  i64:K0=0
      447  s1601  op163 assign         i32:L22  i32:K0=0
      448  s1604  op37  br             i32:K316=449
      449  s1606  op202                i32:L56  i32:L22  i32:K17=6
      450  s1610  op163 assign         i32:L33  i32:L56
      451  s1613  op132 add            i32:L56  i32:L56  i32:K29=64
      452  s1617  op68                 i32:L57  i32:L3  i32:L56
      453  s1621  op70                 i32:L55  i32:L57  i32:L3  i32:L56
      454  s1626  op163 assign         i32:L56  i32:L33
      455  s1629  op65                 i32:L55  i32:L55  i32:L33
      456  s1633  op163 assign         i32:L35  i32:L55
      457  s1636  op163 assign         i32:L8  i32:K0=0
      458  s1639  op163 assign         i32:L33  i32:L28
      459  s1642  op163 assign         i32:L9  i32:K314=1634760805
      460  s1645  op163 assign         i32:L10  i32:L32
      461  s1648  op163 assign         i32:L11  i32:L23
      462  s1651  op163 assign         i32:L5  i32:L27
      463  s1654  op163 assign         i32:L12  i32:K310=857760878
      464  s1657  op163 assign         i32:L13  i32:L31
      465  s1660  op163 assign         i32:L14  i32:L25
      466  s1663  op163 assign         i32:L6  i32:L26
      467  s1666  op163 assign         i32:L15  i32:K309=2036477234
      468  s1669  op163 assign         i32:L16  i32:L30
      469  s1672  op163 assign         i32:L17  i32:L29
      470  s1675  op163 assign         i32:L7  i32:L24
      471  s1678  op163 assign         i32:L18  i32:K307=1797285236
      472  s1681  op163 assign         i32:L19  i32:L22
      473  s1684  op163 assign         i32:L55  i32:L34
      474  s1687  op163 assign         i32:L20  i32:L34
      475  s1690  op37  br             i32:K306=476
      476  s1692  op132 add            i32:L56  i32:L18  i32:L7
      477  s1696  op21                 i32:L55  i32:L19  i32:L56
      478  s1700  op136                i32:L55  i32:L55  i32:K11=16
      479  s1704  op163 assign         i32:L19  i32:L55
      480  s1707  op132 add            i32:L55  i32:L55  i32:L20
      481  s1711  op163 assign         i32:L20  i32:L55
      482  s1714  op21                 i32:L55  i32:L55  i32:L7
      483  s1718  op136                i32:L55  i32:L55  i32:K16=12
      484  s1722  op163 assign         i32:L7  i32:L55
      485  s1725  op132 add            i32:L55  i32:L55  i32:L56
      486  s1729  op163 assign         i32:L18  i32:L55
      487  s1732  op21                 i32:L55  i32:L55  i32:L19
      488  s1736  op136                i32:L55  i32:L55  i32:K9=8
      489  s1740  op163 assign         i32:L19  i32:L55
      490  s1743  op132 add            i32:L55  i32:L55  i32:L20
      491  s1747  op163 assign         i32:L20  i32:L55
      492  s1750  op21                 i32:L55  i32:L55  i32:L7
      493  s1754  op136                i32:L55  i32:L55  i32:K13=7
      494  s1758  op163 assign         i32:L7  i32:L55
      495  s1761  op132 add            i32:L56  i32:L15  i32:L6
      496  s1765  op21                 i32:L55  i32:L16  i32:L56
      497  s1769  op136                i32:L55  i32:L55  i32:K11=16
      498  s1773  op163 assign         i32:L16  i32:L55
      499  s1776  op132 add            i32:L55  i32:L55  i32:L17
      500  s1780  op163 assign         i32:L17  i32:L55
      501  s1783  op21                 i32:L55  i32:L55  i32:L6
      502  s1787  op136                i32:L55  i32:L55  i32:K16=12
      503  s1791  op163 assign         i32:L6  i32:L55
      504  s1794  op132 add            i32:L55  i32:L55  i32:L56
      505  s1798  op163 assign         i32:L15  i32:L55
      506  s1801  op21                 i32:L55  i32:L55  i32:L16
      507  s1805  op136                i32:L55  i32:L55  i32:K9=8
      508  s1809  op163 assign         i32:L16  i32:L55
      509  s1812  op132 add            i32:L55  i32:L55  i32:L17
      510  s1816  op163 assign         i32:L17  i32:L55
      511  s1819  op21                 i32:L55  i32:L55  i32:L6
      512  s1823  op136                i32:L55  i32:L55  i32:K13=7
      513  s1827  op163 assign         i32:L6  i32:L55
      514  s1830  op132 add            i32:L56  i32:L12  i32:L5
      515  s1834  op21                 i32:L55  i32:L13  i32:L56
      516  s1838  op136                i32:L55  i32:L55  i32:K11=16
      517  s1842  op163 assign         i32:L13  i32:L55
      518  s1845  op132 add            i32:L55  i32:L55  i32:L14
      519  s1849  op163 assign         i32:L14  i32:L55
      520  s1852  op21                 i32:L55  i32:L55  i32:L5
      521  s1856  op136                i32:L55  i32:L55  i32:K16=12
      522  s1860  op163 assign         i32:L5  i32:L55
      523  s1863  op132 add            i32:L55  i32:L55  i32:L56
      524  s1867  op163 assign         i32:L12  i32:L55
      525  s1870  op21                 i32:L55  i32:L55  i32:L13
      526  s1874  op136                i32:L55  i32:L55  i32:K9=8
      527  s1878  op163 assign         i32:L13  i32:L55
      528  s1881  op132 add            i32:L55  i32:L55  i32:L14
      529  s1885  op163 assign         i32:L14  i32:L55
      530  s1888  op21                 i32:L55  i32:L55  i32:L5
      531  s1892  op136                i32:L55  i32:L55  i32:K13=7
      532  s1896  op163 assign         i32:L5  i32:L55
      533  s1899  op163 assign         i32:L57  i32:L33
      534  s1902  op132 add            i32:L56  i32:L9  i32:L33
      535  s1906  op21                 i32:L55  i32:L10  i32:L56
      536  s1910  op136                i32:L55  i32:L55  i32:K11=16
      537  s1914  op163 assign         i32:L10  i32:L55
      538  s1917  op132 add            i32:L55  i32:L55  i32:L11
      539  s1921  op163 assign         i32:L11  i32:L55
      540  s1924  op21                 i32:L55  i32:L55  i32:L33
      541  s1928  op136                i32:L55  i32:L55  i32:K16=12
      542  s1932  op163 assign         i32:L33  i32:L55
      543  s1935  op132 add            i32:L55  i32:L55  i32:L56
      544  s1939  op163 assign         i32:L9  i32:L55
      545  s1942  op21                 i32:L55  i32:L55  i32:L10
      546  s1946  op136                i32:L55  i32:L55  i32:K9=8
      547  s1950  op163 assign         i32:L10  i32:L55
      548  s1953  op132 add            i32:L55  i32:L55  i32:L11
      549  s1957  op163 assign         i32:L11  i32:L55
      550  s1960  op163 assign         i32:L56  i32:L33
      551  s1963  op21                 i32:L55  i32:L55  i32:L33
      552  s1967  op136                i32:L55  i32:L55  i32:K13=7
      553  s1971  op163 assign         i32:L33  i32:L55
      554  s1974  op176                i32:L55  i32:L8  i32:K10=18
      555  s1978  op163 assign         i32:L21  i32:L55
      556  s1981  op132 add            i32:L55  i32:L8  i32:K2=2
      557  s1985  op163 assign         i32:L8  i32:L55
      558  s1988  op163 assign         i32:L55  i32:L21
      559  s1991  op22  br_if          i32:L21  i32:K306=476  i32:K1622=560
      560  s1995  op132 add            i32:L56  i32:L19  i32:L22
      561  s1999  op163 assign         i32:L8  i32:L56
      562  s2002  op44  store          i32:L56  i64:L46  i64:K1623=444
      563  s2006  op192                i32:L56  i32:L56  i32:K15=24
      564  s2010  op44  store          i32:L56  i64:L46  i64:K1624=447
      565  s2014  op192                i32:L56  i32:L8  i32:K11=16
      566  s2018  op44  store          i32:L56  i64:L46  i64:K1625=446
      567  s2022  op192                i32:L56  i32:L8  i32:K9=8
      568  s2026  op44  store          i32:L56  i64:L46  i64:K537=445
      569  s2030  op132 add            i32:L56  i32:L16  i32:L30
      570  s2034  op163 assign         i32:L8  i32:L56
      571  s2037  op44  store          i32:L56  i64:L46  i64:K1626=440
      572  s2041  op192                i32:L56  i32:L56  i32:K15=24
      573  s2045  op44  store          i32:L56  i64:L46  i64:K1627=443
      574  s2049  op192                i32:L56  i32:L8  i32:K11=16
      575  s2053  op44  store          i32:L56  i64:L46  i64:K324=442
      576  s2057  op192                i32:L56  i32:L8  i32:K9=8
      577  s2061  op44  store          i32:L56  i64:L46  i64:K1628=441
      578  s2065  op132 add            i32:L56  i32:L13  i32:L31
      579  s2069  op163 assign         i32:L8  i32:L56
      580  s2072  op44  store          i32:L56  i64:L46  i64:K1629=436
      581  s2076  op192                i32:L56  i32:L56  i32:K15=24
      582  s2080  op44  store          i32:L56  i64:L46  i64:K1630=439
      583  s2084  op192                i32:L56  i32:L8  i32:K11=16
      584  s2088  op44  store          i32:L56  i64:L46  i64:K325=438
      585  s2092  op192                i32:L56  i32:L8  i32:K9=8
      586  s2096  op44  store          i32:L56  i64:L46  i64:K1631=437
      587  s2100  op132 add            i32:L56  i32:L10  i32:L32
      588  s2104  op163 assign         i32:L8  i32:L56
      589  s2107  op44  store          i32:L56  i64:L46  i64:K421=432
      590  s2111  op192                i32:L56  i32:L56  i32:K15=24
      591  s2115  op44  store          i32:L56  i64:L46  i64:K1632=435
      592  s2119  op192                i32:L56  i32:L8  i32:K11=16
      593  s2123  op44  store          i32:L56  i64:L46  i64:K281=434
      594  s2127  op192                i32:L56  i32:L8  i32:K9=8
      595  s2131  op44  store          i32:L56  i64:L46  i64:K1633=433
      596  s2135  op132 add            i32:L56  i32:L20  i32:L34
      597  s2139  op163 assign         i32:L8  i32:L56
      598  s2142  op44  store          i32:L56  i64:L46  i64:K260=428
      599  s2146  op192                i32:L56  i32:L56  i32:K15=24
      600  s2150  op44  store          i32:L56  i64:L46  i64:K1634=431
      601  s2154  op192                i32:L56  i32:L8  i32:K11=16
      602  s2158  op44  store          i32:L56  i64:L46  i64:K1635=430
      603  s2162  op192                i32:L56  i32:L8  i32:K9=8
      604  s2166  op44  store          i32:L56  i64:L46  i64:K1636=429
      605  s2170  op132 add            i32:L56  i32:L17  i32:L29
      606  s2174  op163 assign         i32:L8  i32:L56
      607  s2177  op44  store          i32:L56  i64:L46  i64:K264=424
      608  s2181  op192                i32:L56  i32:L56  i32:K15=24
      609  s2185  op44  store          i32:L56  i64:L46  i64:K1637=427
      610  s2189  op192                i32:L56  i32:L8  i32:K11=16
      611  s2193  op44  store          i32:L56  i64:L46  i64:K1638=426
      612  s2197  op192                i32:L56  i32:L8  i32:K9=8
      613  s2201  op44  store          i32:L56  i64:L46  i64:K1639=425
      614  s2205  op132 add            i32:L56  i32:L14  i32:L25
      615  s2209  op163 assign         i32:L8  i32:L56
      616  s2212  op44  store          i32:L56  i64:L46  i64:K1640=420
      617  s2216  op192                i32:L56  i32:L56  i32:K15=24
      618  s2220  op44  store          i32:L56  i64:L46  i64:K1641=423
      619  s2224  op192                i32:L56  i32:L8  i32:K11=16
      620  s2228  op44  store          i32:L56  i64:L46  i64:K1642=422
      621  s2232  op192                i32:L56  i32:L8  i32:K9=8
      622  s2236  op44  store          i32:L56  i64:L46  i64:K1643=421
      623  s2240  op132 add            i32:L56  i32:L11  i32:L23
      624  s2244  op163 assign         i32:L8  i32:L56
      625  s2247  op44  store          i32:L56  i64:L46  i64:K424=416
      626  s2251  op192                i32:L56  i32:L56  i32:K15=24
      627  s2255  op44  store          i32:L56  i64:L46  i64:K1644=419
      628  s2259  op192                i32:L56  i32:L8  i32:K11=16
      629  s2263  op44  store          i32:L56  i64:L46  i64:K1645=418
      630  s2267  op192                i32:L56  i32:L8  i32:K9=8
      631  s2271  op44  store          i32:L56  i64:L46  i64:K1646=417
      632  s2275  op132 add            i32:L56  i32:L7  i32:L24
      633  s2279  op163 assign         i32:L7  i32:L56
      634  s2282  op44  store          i32:L56  i64:L46  i64:K179=412
      635  s2286  op192                i32:L56  i32:L56  i32:K15=24
      636  s2290  op44  store          i32:L56  i64:L46  i64:K526=415
      637  s2294  op192                i32:L56  i32:L7  i32:K11=16
      638  s2298  op44  store          i32:L56  i64:L46  i64:K1647=414
      639  s2302  op192                i32:L56  i32:L7  i32:K9=8
      640  s2306  op44  store          i32:L56  i64:L46  i64:K1648=413
      641  s2310  op132 add            i32:L56  i32:L6  i32:L26
      642  s2314  op163 assign         i32:L6  i32:L56
      643  s2317  op44  store          i32:L56  i64:L46  i64:K246=408
      644  s2321  op192                i32:L56  i32:L56  i32:K15=24
      645  s2325  op44  store          i32:L56  i64:L46  i64:K1649=411
      646  s2329  op192                i32:L56  i32:L6  i32:K11=16
      647  s2333  op44  store          i32:L56  i64:L46  i64:K1650=410
      648  s2337  op192                i32:L56  i32:L6  i32:K9=8
      649  s2341  op44  store          i32:L56  i64:L46  i64:K262=409
      650  s2345  op132 add            i32:L56  i32:L5  i32:L27
      651  s2349  op163 assign         i32:L5  i32:L56
      652  s2352  op44  store          i32:L56  i64:L46  i64:K1651=404
      653  s2356  op192                i32:L56  i32:L56  i32:K15=24
      654  s2360  op44  store          i32:L56  i64:L46  i64:K1652=407
      655  s2364  op192                i32:L56  i32:L5  i32:K11=16
      656  s2368  op44  store          i32:L56  i64:L46  i64:K1653=406
      657  s2372  op192                i32:L56  i32:L5  i32:K9=8
      658  s2376  op44  store          i32:L56  i64:L46  i64:K1654=405
      659  s2380  op163 assign         i32:L57  i32:L28
      660  s2383  op132 add            i32:L56  i32:L33  i32:L28
      661  s2387  op163 assign         i32:L33  i32:L56
      662  s2390  op44  store          i32:L56  i64:L46  i64:K104=400
      663  s2394  op192                i32:L56  i32:L56  i32:K15=24
      664  s2398  op44  store          i32:L56  i64:L46  i64:K1655=403
      665  s2402  op192                i32:L56  i32:L33  i32:K11=16
      666  s2406  op44  store          i32:L56  i64:L46  i64:K265=402
      667  s2410  op192                i32:L56  i32:L33  i32:K9=8
      668  s2414  op44  store          i32:L56  i64:L46  i64:K1656=401
      669  s2418  op132 add            i32:L56  i32:L18  i32:K307=1797285236
      670  s2422  op163 assign         i32:L33  i32:L56
      671  s2425  op44  store          i32:L56  i64:L46  i64:K584=396
      672  s2429  op192                i32:L56  i32:L56  i32:K15=24
      673  s2433  op44  store          i32:L56  i64:L46  i64:K583=399
      674  s2437  op192                i32:L56  i32:L33  i32:K11=16
      675  s2441  op44  store          i32:L56  i64:L46  i64:K588=398
      676  s2445  op192                i32:L56  i32:L33  i32:K9=8
      677  s2449  op44  store          i32:L56  i64:L46  i64:K148=397
      678  s2453  op132 add            i32:L56  i32:L15  i32:K309=2036477234
      679  s2457  op163 assign         i32:L33  i32:L56
      680  s2460  op44  store          i32:L56  i64:L46  i64:K118=392
      681  s2464  op192                i32:L56  i32:L56  i32:K15=24
      682  s2468  op44  store          i32:L56  i64:L46  i64:K586=395
      683  s2472  op192                i32:L56  i32:L33  i32:K11=16
      684  s2476  op44  store          i32:L56  i64:L46  i64:K580=394
      685  s2480  op192                i32:L56  i32:L33  i32:K9=8
      686  s2484  op44  store          i32:L56  i64:L46  i64:K581=393
      687  s2488  op132 add            i32:L56  i32:L12  i32:K310=857760878
      688  s2492  op163 assign         i32:L33  i32:L56
      689  s2495  op44  store          i32:L56  i64:L46  i64:K176=388
      690  s2499  op192                i32:L56  i32:L56  i32:K15=24
      691  s2503  op44  store          i32:L56  i64:L46  i64:K266=391
      692  s2507  op192                i32:L56  i32:L33  i32:K11=16
      693  s2511  op44  store          i32:L56  i64:L46  i64:K579=390
      694  s2515  op192                i32:L56  i32:L33  i32:K9=8
      695  s2519  op44  store          i32:L56  i64:L46  i64:K587=389
      696  s2523  op132 add            i32:L56  i32:L9  i32:K314=1634760805
      697  s2527  op163 assign         i32:L33  i32:L56
      698  s2530  op44  store          i32:L56  i64:L46  i64:K3=384
      699  s2534  op192                i32:L56  i32:L56  i32:K15=24
      700  s2538  op44  store          i32:L56  i64:L46  i64:K517=387
      701  s2542  op192                i32:L56  i32:L33  i32:K11=16
      702  s2546  op44  store          i32:L56  i64:L46  i64:K1657=386
      703  s2550  op192                i32:L56  i32:L33  i32:K9=8
      704  s2554  op44  store          i32:L56  i64:L46  i64:K1658=385
      705  s2558  op202                i64:L55  i64:L50  i64:K17=6
      706  s2562  op163 assign         i64:L48  i64:L55
      707  s2565  op201                i32:L55  i64:L55
      708  s2568  op163 assign         i32:L33  i32:L55
      709  s2571  op132 add            i32:L55  i32:L55  i32:K29=64
      710  s2575  op163 assign         i32:L56  i32:L3
      711  s2578  op122                i32:L55  i32:L3  i32*:K305=718  i32*:K282=725
      712  s2583  op132 add            i32:L55  i32:L22  i32:K1=1
      713  s2587  op163 assign         i32:L22  i32:L55
      714  s2590  op132 add            i64:L55  i64:L50  i64:K1=1
      715  s2594  op163 assign         i64:L50  i64:L55
      716  s2597  op163 assign         i64:L56  i64:L49
      717  s2600  op55                 i64:L55  i64:L49  i32*:K316=449  i32*:K212=771
      718  s2605  op10                 i64:L55  i32:L35
      719  s2608  op163 assign         i64:L51  i64:L55
      720  s2611  op91                 i64:L55  i64:L55  i64:K1=1
      721  s2615  op163 assign         i64:L52  i64:L55
      722  s2618  op163 assign         i64:L47  i64:K0=0
      723  s2621  op163 assign         i32:L55  i32:L35
      724  s2624  op152                i32:L35  i32:K1=1  i32*:K304=728  i32*:K1661=730
      725  s2629  op163 assign         i32:L55  i32:L33
      726  s2632  op163 assign         i32:L56  i32:L3
      727  s2635  op59                 i32:L33  i32:L3  i32*:K206=712  i32*:K305=718
      728  s2640  op163 assign         i64:L55  i64:L52
      729  s2643  op22  br_if          i64:L52  i32:K1663=760  i32:K206=712
      730  s2647  op91                 i64:L55  i64:L51  i64:K1664=4294967294
      731  s2651  op163 assign         i64:L53  i64:L55
      732  s2654  op163 assign         i64:L47  i64:K0=0
      733  s2657  op37  br             i32:K301=734
      734  s2659  op132 add            i64:L56  i64:L47  i64:L48
      735  s2663  op163 assign         i64:L51  i64:L56
      736  s2666  op132 add            i64:L55  i64:L1  i64:L56
      737  s2670  op132 add            i64:L56  i64:L46  i64:K3=384
      738  s2674  op132 add            i64:L56  i64:L56  i64:L47
      739  s2678  op204 load           i32:L56  i64:L56  i64:K0=0
      740  s2682  op132 add            i64:L57  i64:L0  i64:L51
      741  s2686  op204 load           i32:L57  i64:L57  i64:K0=0
      742  s2690  op21                 i32:L56  i32:L56  i32:L57
      743  s2694  op44  store          i32:L56  i64:L55  i64:K0=0
      744  s2698  op159                i64:L56  i64:L47  i64:K1=1
      745  s2702  op163 assign         i64:L51  i64:L56
      746  s2705  op132 add            i64:L56  i64:L56  i64:L48
      747  s2709  op163 assign         i64:L54  i64:L56
      748  s2712  op132 add            i64:L55  i64:L1  i64:L56
      749  s2716  op132 add            i64:L56  i64:L46  i64:K3=384
      750  s2720  op132 add            i64:L56  i64:L56  i64:L51
      751  s2724  op204 load           i32:L56  i64:L56  i64:K0=0
      752  s2728  op132 add            i64:L57  i64:L0  i64:L54
      753  s2732  op204 load           i32:L57  i64:L57  i64:K0=0
      754  s2736  op21                 i32:L56  i32:L56  i32:L57
      755  s2740  op44  store          i32:L56  i64:L55  i64:K0=0
      756  s2744  op132 add            i64:L55  i64:L47  i64:K2=2
      757  s2748  op163 assign         i64:L47  i64:L55
      758  s2751  op163 assign         i64:L56  i64:L53
      759  s2754  op55                 i64:L55  i64:L53  i32*:K301=734  i32*:K304=728
      760  s2759  op132 add            i64:L56  i64:L47  i64:L48
      761  s2763  op163 assign         i64:L48  i64:L56
      762  s2766  op132 add            i64:L55  i64:L1  i64:L56
      763  s2770  op132 add            i64:L56  i64:L46  i64:K3=384
      764  s2774  op132 add            i64:L56  i64:L56  i64:L47
      765  s2778  op204 load           i32:L56  i64:L56  i64:K0=0
      766  s2782  op132 add            i64:L57  i64:L0  i64:L48
      767  s2786  op204 load           i32:L57  i64:L57  i64:K0=0
      768  s2790  op21                 i32:L56  i32:L56  i32:L57
      769  s2794  op44  store          i32:L56  i64:L55  i64:K0=0
      770  s2798  op37  br             i32:K206=712
      771  s2800  op163 assign         i64:L55  i64:L2
      772  s2803  op132 add            i32:L56  i32:L3  i32:K249=140
      773  s2807  op98                 i32:L56  i64:L2  i64:K0=0
      774  s2811  op37  br             i32:K17=6
```
