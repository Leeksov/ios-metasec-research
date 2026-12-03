# navi_pbc_1090 · func 5 · (internal)

| | |
|---|---|
| build | `navi_pbc_1090` |
| local index | 5 |
| wasm function index | 25  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i32, i64) -> void  [type 14]` |
| body size | 777 bytes |
| record XOR key | 0x1E (shared by all sections) |

## Frame and locals

- locals: 24 in 4 groups — 10×i32, 0×i64, 14×i32, 0×i64
- frame: **360 slots** (2880 bytes), from replaying `sub_31AC164`
- instructions: **104**
- index-stream entries: 104  (of which **0 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 18

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 36 | 34.6% | 24 | assign |
| `op132` | 14 | 13.5% | 32 | add |
| `op21` | 11 | 10.6% | 32 |  |
| `op37` | 11 | 10.6% | 16 | br |
| `op136` | 9 | 8.7% | 32 |  |
| `op55` | 4 | 3.8% | 40 |  |
| `op70` | 4 | 3.8% | 40 |  |
| `op224` | 3 | 2.9% | 32 |  |
| `op201` | 2 | 1.9% | 24 |  |
| `op91` | 2 | 1.9% | 32 |  |
| `op44` | 1 | 1.0% | 32 | store |
| `op3` | 1 | 1.0% | 32 |  |
| `op19` | 1 | 1.0% | 16 | return |
| `op22` | 1 | 1.0% | 32 | br_if |
| `op10` | 1 | 1.0% | 24 |  |
| `op178` | 1 | 1.0% | 24 |  |
| `op158` | 1 | 1.0% | 40 |  |
| `op235` | 1 | 1.0% | 24 | global.get |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [103]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op163 assign         i32:L10  i32:L0
        1  s3     op158                i32:L0  i32:K0=0  i32*:K4=4  i32*:K51=12
        2  s8     op163 assign         i64:L7  i64:K0=0
        3  s11    op37  br             i32:K490=54
        4  s13    op10                 i64:L10  i32:L0
        5  s16    op163 assign         i64:L6  i64:L10
        6  s19    op163 assign         i32:L2  i32:K494=3144134277
        7  s22    op163 assign         i32:L3  i32:K497=1779033703
        8  s25    op163 assign         i32:L4  i32:K508=1013904242
        9  s28    op163 assign         i32:L5  i32:K511=2773480762
       10  s31    op163 assign         i64:L7  i64:K0=0
       11  s34    op37  br             i32:K73=17
       12  s36    op163 assign         i32:L2  i32:K494=3144134277
       13  s39    op163 assign         i32:L3  i32:K497=1779033703
       14  s42    op163 assign         i32:L4  i32:K508=1013904242
       15  s45    op163 assign         i32:L5  i32:K511=2773480762
       16  s48    op37  br             i32:K2=2
       17  s50    op235 global.get     i64:L10  i32:K1=1
       18  s53    op132 add            i64:L10  i64:L10  i64:K141=272
       19  s57    op163 assign         i64:L11  i64:L7
       20  s60    op132 add            i64:L10  i64:L10  i64:L7
       21  s64    op3                  i32:L10  i64:L10  i64:K0=0
       22  s68    op163 assign         i32:L0  i32:L10
       23  s71    op91                 i64:L10  i64:L7  i64:K9=3
       24  s75    op201                i32:L10  i64:L10
       25  s78    op178                i32:L10  i32:K9=3  i32:K19=48  i32:K130=42  i32:K61=36  i32:K72=30
       26  s81    op132 add            i64:L10  i64:L7  i64:K1=1
       27  s85    op163 assign         i64:L7  i64:L10
       28  s88    op163 assign         i64:L11  i64:L6
       29  s91    op55                 i64:L10  i64:L6  i32*:K73=17  i32*:K2=2
       30  s96    op136                i32:L10  i32:L5  i32:K10=5
       31  s100   op163 assign         i32:L11  i32:L0
       32  s103   op21                 i32:L10  i32:L10  i32:L0
       33  s107   op132 add            i32:L10  i32:L10  i32:K152=2654435769
       34  s111   op163 assign         i32:L5  i32:L10
       35  s114   op37  br             i32:K57=26
       36  s116   op136                i32:L10  i32:L4  i32:K10=5
       37  s120   op163 assign         i32:L11  i32:L0
       38  s123   op21                 i32:L10  i32:L10  i32:L0
       39  s127   op132 add            i32:L10  i32:L10  i32:K152=2654435769
       40  s131   op163 assign         i32:L4  i32:L10
       41  s134   op37  br             i32:K57=26
       42  s136   op136                i32:L10  i32:L2  i32:K10=5
       43  s140   op163 assign         i32:L11  i32:L0
       44  s143   op21                 i32:L10  i32:L10  i32:L0
       45  s147   op132 add            i32:L10  i32:L10  i32:K152=2654435769
       46  s151   op163 assign         i32:L2  i32:L10
       47  s154   op37  br             i32:K57=26
       48  s156   op136                i32:L10  i32:L3  i32:K10=5
       49  s160   op163 assign         i32:L11  i32:L0
       50  s163   op21                 i32:L10  i32:L10  i32:L0
       51  s167   op132 add            i32:L10  i32:L10  i32:K152=2654435769
       52  s171   op163 assign         i32:L3  i32:L10
       53  s174   op37  br             i32:K57=26
       54  s176   op132 add            i64:L10  i64:L1  i64:L7
       55  s180   op201                i32:L12  i64:L7
       56  s183   op91                 i32:L12  i32:L12  i32:K9=3
       57  s187   op163 assign         i32:L0  i32:L12
       58  s190   op224                i32:L12  i32:L12  i32:K1=1
       59  s194   op70                 i32:L11  i32:L12  i32:L2  i32:K0=0
       60  s199   op70                 i32:L12  i32:L0  i32:K0=0  i32:L3
       61  s204   op21                 i32:L11  i32:L11  i32:L12
       62  s208   op224                i32:L13  i32:L0  i32:K2=2
       63  s212   op70                 i32:L12  i32:L13  i32:L4  i32:K0=0
       64  s217   op21                 i32:L11  i32:L11  i32:L12
       65  s221   op21                 i32:L12  i32:L3  i32:L2
       66  s225   op21                 i32:L12  i32:L12  i32:L4
       67  s229   op21                 i32:L12  i32:L12  i32:L5
       68  s233   op136                i32:L12  i32:L12  i32:K66=13
       69  s237   op132 add            i32:L12  i32:L12  i32:K1359=2246822519
       70  s241   op21                 i32:L11  i32:L11  i32:L12
       71  s245   op163 assign         i32:L8  i32:L11
       72  s248   op21                 i32:L11  i32:L11  i32:L5
       73  s252   op163 assign         i32:L9  i32:L11
       74  s255   op163 assign         i32:L12  i32:L8
       75  s258   op224                i32:L13  i32:L0  i32:K9=3
       76  s262   op70                 i32:L11  i32:L13  i32:L11  i32:L8
       77  s267   op44  store          i32:L11  i64:L10  i64:K0=0
       78  s271   op163 assign         i32:L10  i32:L0
       79  s274   op22  br_if          i32:L0  i32:K474=83  i32:K27=85
       80  s278   op132 add            i64:L10  i64:L7  i64:K1=1
       81  s282   op163 assign         i64:L7  i64:L10
       82  s285   op55                 i64:L10  i64:K44=32  i32*:K490=54  i32*:K215=103
       83  s290   op163 assign         i32:L10  i32:L0
       84  s293   op55                 i32:L0  i32:K1=1  i32*:K1360=89  i32*:K1361=91
       85  s298   op136                i32:L11  i32:L3  i32:K85=29
       86  s302   op132 add            i32:L10  i32:L8  i32:L11
       87  s306   op163 assign         i32:L3  i32:L10
       88  s309   op37  br             i32:K139=80
       89  s311   op163 assign         i32:L10  i32:L0
       90  s314   op55                 i32:L0  i32:K2=2  i32*:K1362=95  i32*:K1363=99
       91  s319   op136                i32:L11  i32:L2  i32:K85=29
       92  s323   op132 add            i32:L10  i32:L8  i32:L11
       93  s327   op163 assign         i32:L2  i32:L10
       94  s330   op37  br             i32:K139=80
       95  s332   op136                i32:L11  i32:L5  i32:K85=29
       96  s336   op132 add            i32:L10  i32:L9  i32:L11
       97  s340   op163 assign         i32:L5  i32:L10
       98  s343   op37  br             i32:K139=80
       99  s345   op136                i32:L11  i32:L4  i32:K85=29
      100  s349   op132 add            i32:L10  i32:L8  i32:L11
      101  s353   op163 assign         i32:L4  i32:L10
      102  s356   op37  br             i32:K139=80
      103  s358   op19  return         void:-
```
