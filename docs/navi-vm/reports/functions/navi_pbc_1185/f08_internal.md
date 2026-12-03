# navi_pbc_1185 · func 8 · (internal)

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 8 |
| wasm function index | 28  (after 20 imported funcs) |
| export name | — not exported |
| signature | `(i64, i32, i64, i32) -> void  [type 14]` |
| body size | 765 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#8 |

## Frame and locals

- locals: 26 in 4 groups — 11×i32, 0×i64, 15×i32, 0×i64
- frame: **357 slots** (2856 bytes), from replaying `sub_31AC164`
- instructions: **103**
- index-stream entries: 104  (of which **1 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 17

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op163` | 35 | 34.0% | 24 | assign |
| `op132` | 13 | 12.6% | 32 | add |
| `op21` | 11 | 10.7% | 32 |  |
| `op37` | 10 | 9.7% | 16 | br |
| `op136` | 9 | 8.7% | 32 |  |
| `op55` | 4 | 3.9% | 40 |  |
| `op70` | 4 | 3.9% | 40 |  |
| `op224` | 3 | 2.9% | 32 |  |
| `op91` | 2 | 1.9% | 32 |  |
| `op19` | 2 | 1.9% | 16 | return |
| `op10` | 2 | 1.9% | 24 |  |
| `op201` | 2 | 1.9% | 24 |  |
| `op22` | 2 | 1.9% | 32 | br_if |
| `op178` | 1 | 1.0% | 24 |  |
| `op78` | 1 | 1.0% | 40 |  |
| `op3` | 1 | 1.0% | 32 |  |
| `op44` | 1 | 1.0% | 32 | store |

## Calls

None. This is a **leaf function** — it makes no calls.

## Returns

`op19` (return) at instruction(s): [2, 102]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op163 assign         i32:L11  i32:L1
        1  s3     op78                 i32:L1  i32:K1=1  i32*:K2=2  i32*:K6=3
        2  s8     op19  return         void:-
        3  s10    op163 assign         i64:L11  i64:L2
        4  s13    op22  br_if          i64:L2  i32:K8=5  i32:K2=2
        5  s17    op10                 i64:L11  i32:L1
        6  s20    op163 assign         i64:L4  i64:L11
        7  s23    op163 assign         i32:L5  i32:K1666=3144134277
        8  s26    op163 assign         i32:L6  i32:K300=1779033703
        9  s29    op163 assign         i32:L7  i32:K1668=1013904242
       10  s32    op163 assign         i32:L8  i32:K1669=2773480762
       11  s35    op163 assign         i64:L9  i64:K0=0
       12  s38    op37  br             i32:K65=13
       13  s40    op163 assign         i64:L12  i64:L9
       14  s43    op132 add            i64:L11  i64:L0  i64:L9
       15  s47    op3                  i32:L11  i64:L11  i64:K0=0
       16  s51    op163 assign         i32:L1  i32:L11
       17  s54    op91                 i64:L11  i64:L9  i64:K6=3
       18  s58    op201                i32:L11  i64:L11
       19  s61    op178                i32:L11  i32:K6=3  i32:K139=42  i32:K79=36  i32:K26=30  i32:K15=24
       20  s64    op132 add            i64:L11  i64:L9  i64:K1=1
       21  s68    op163 assign         i64:L9  i64:L11
       22  s71    op163 assign         i64:L12  i64:L4
       23  s74    op55                 i64:L11  i64:L4  i32*:K65=13  i32*:K20=48
       24  s79    op136                i32:L11  i32:L8  i32:K8=5
       25  s83    op163 assign         i32:L12  i32:L1
       26  s86    op21                 i32:L11  i32:L11  i32:L1
       27  s90    op132 add            i32:L11  i32:L11  i32:K147=2654435769
       28  s94    op163 assign         i32:L8  i32:L11
       29  s97    op37  br             i32:K54=20
       30  s99    op136                i32:L11  i32:L7  i32:K8=5
       31  s103   op163 assign         i32:L12  i32:L1
       32  s106   op21                 i32:L11  i32:L11  i32:L1
       33  s110   op132 add            i32:L11  i32:L11  i32:K147=2654435769
       34  s114   op163 assign         i32:L7  i32:L11
       35  s117   op37  br             i32:K54=20
       36  s119   op136                i32:L11  i32:L5  i32:K8=5
       37  s123   op163 assign         i32:L12  i32:L1
       38  s126   op21                 i32:L11  i32:L11  i32:L1
       39  s130   op132 add            i32:L11  i32:L11  i32:K147=2654435769
       40  s134   op163 assign         i32:L5  i32:L11
       41  s137   op37  br             i32:K54=20
       42  s139   op136                i32:L11  i32:L6  i32:K8=5
       43  s143   op163 assign         i32:L12  i32:L1
       44  s146   op21                 i32:L11  i32:L11  i32:L1
       45  s150   op132 add            i32:L11  i32:L11  i32:K147=2654435769
       46  s154   op163 assign         i32:L6  i32:L11
       47  s157   op37  br             i32:K54=20
       48  s159   op10                 i64:L11  i32:L3
       49  s162   op163 assign         i64:L0  i64:L11
       50  s165   op163 assign         i64:L9  i64:K0=0
       51  s168   op37  br             i32:K142=52
       52  s170   op132 add            i64:L11  i64:L2  i64:L9
       53  s174   op201                i32:L13  i64:L9
       54  s177   op91                 i32:L13  i32:L13  i32:K6=3
       55  s181   op163 assign         i32:L1  i32:L13
       56  s184   op224                i32:L13  i32:L13  i32:K1=1
       57  s188   op70                 i32:L12  i32:L13  i32:L5  i32:K0=0
       58  s193   op70                 i32:L13  i32:L1  i32:K0=0  i32:L6
       59  s198   op21                 i32:L12  i32:L12  i32:L13
       60  s202   op224                i32:L14  i32:L1  i32:K2=2
       61  s206   op70                 i32:L13  i32:L14  i32:L7  i32:K0=0
       62  s211   op21                 i32:L12  i32:L12  i32:L13
       63  s215   op21                 i32:L13  i32:L6  i32:L5
       64  s219   op21                 i32:L13  i32:L13  i32:L7
       65  s223   op21                 i32:L13  i32:L13  i32:L8
       66  s227   op136                i32:L13  i32:L13  i32:K65=13
       67  s231   op132 add            i32:L13  i32:L13  i32:K1671=2246822519
       68  s235   op21                 i32:L12  i32:L12  i32:L13
       69  s239   op163 assign         i32:L3  i32:L12
       70  s242   op21                 i32:L12  i32:L12  i32:L8
       71  s246   op163 assign         i32:L10  i32:L12
       72  s249   op163 assign         i32:L13  i32:L3
       73  s252   op224                i32:L14  i32:L1  i32:K6=3
       74  s256   op70                 i32:L12  i32:L14  i32:L12  i32:L3
       75  s261   op44  store          i32:L12  i64:L11  i64:K0=0
       76  s265   op163 assign         i32:L11  i32:L1
       77  s268   op22  br_if          i32:L1  i32:K154=82  i32:K122=84
       78  s272   op132 add            i64:L11  i64:L9  i64:K1=1
       79  s276   op163 assign         i64:L9  i64:L11
       80  s279   op163 assign         i64:L12  i64:L0
       81  s282   op55                 i64:L11  i64:L0  i32*:K142=52  i32*:K226=102
       82  s287   op163 assign         i32:L11  i32:L1
       83  s290   op55                 i32:L1  i32:K1=1  i32*:K109=88  i32*:K322=90
       84  s295   op136                i32:L12  i32:L6  i32:K85=29
       85  s299   op132 add            i32:L11  i32:L3  i32:L12
       86  s303   op163 assign         i32:L6  i32:L11
       87  s306   op37  br             i32:K173=78
       88  s308   op163 assign         i32:L11  i32:L1
       89  s311   op55                 i32:L1  i32:K2=2  i32*:K188=94  i32*:K164=98
       90  s316   op136                i32:L12  i32:L5  i32:K85=29
       91  s320   op132 add            i32:L11  i32:L3  i32:L12
       92  s324   op163 assign         i32:L5  i32:L11
       93  s327   op37  br             i32:K173=78
       94  s329   op136                i32:L12  i32:L8  i32:K85=29
       95  s333   op132 add            i32:L11  i32:L10  i32:L12
       96  s337   op163 assign         i32:L8  i32:L11
       97  s340   op37  br             i32:K173=78
       98  s342   op136                i32:L12  i32:L7  i32:K85=29
       99  s346   op132 add            i32:L11  i32:L3  i32:L12
      100  s350   op163 assign         i32:L7  i32:L11
      101  s353   op37  br             i32:K173=78
      102  s355   op19  return         void:-
```
