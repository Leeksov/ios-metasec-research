# navi_pbc_1185 · func 13 · __cxa_atexit

| | |
|---|---|
| build | `navi_pbc_1185` |
| local index | 13 |
| wasm function index | 33  (after 20 imported funcs) |
| export name | `__cxa_atexit` |
| signature | `(i64, i64, i64) -> i32  [type 18]` |
| body size | 344 bytes |
| record XOR key | 0xB4 (shared by all sections) |
| identical body in | navi_pbc#13 |

## Frame and locals

- locals: 14 in 4 groups — 6×i32, 0×i64, 8×i32, 0×i64
- frame: **154 slots** (1232 bytes), from replaying `sub_31AC164`
- instructions: **45**
- index-stream entries: 48  (of which **3 decoys** — indices ≥ instruction count, read and discarded)
- distinct opcodes: 16

## Opcode profile

| opcode | count | share | frame+ | name |
|---|---|---|---|---|
| `op132` | 10 | 22.2% | 32 | add |
| `op163` | 10 | 22.2% | 24 | assign |
| `op180` | 5 | 11.1% | 32 |  |
| `op235` | 5 | 11.1% | 24 | global.get |
| `op37` | 3 | 6.7% | 16 | br |
| `op19` | 2 | 4.4% | 16 | return |
| `op55` | 1 | 2.2% | 40 |  |
| `op98` | 1 | 2.2% | 32 |  |
| `op142` | 1 | 2.2% | 32 |  |
| `op22` | 1 | 2.2% | 32 | br_if |
| `op202` | 1 | 2.2% | 32 |  |
| `op83` | 1 | 2.2% | 24 |  |
| `op187` | 1 | 2.2% | 24 |  |
| `op150` | 1 | 2.2% | 32 |  |
| `op152` | 1 | 2.2% | 40 |  |
| `op4` | 1 | 2.2% | 24 | call |

## Calls

1 call site(s). `op4` is `call`: operand 0 is the result type
(`void` when the descriptor is 0xFFFF), operand 1 is the callee index, and
the rest are arguments. The callee index is resolved through the plugin's
`0x55` record — the table `sub_31B32C4` loads into the module at `+0x38`.

| at | slot | op | result | callee | signature | args |
|---|---|---|---|---|---|---|
| 30 | s108 | `op4` | i64 | `env.calloc` | `(i64, i64) -> i64` | 1696, 1 |

Callees, by frequency: `env.calloc`×1

## Returns

`op19` (return) at instruction(s): [29, 44]

## Listing

`L<n>` is local *n*; `K<n>=v` is constant-pool entry *n* (flag-0 operands
index the pool -- they are **not** literals). Types are proven: Navi's
0–3 are the stock WASM order `i32 i64 f32 f64`, and `void` is 0xFFFF. `i32*`
marks the two operands `LABEL_35` forces to type 0 regardless of their nibble.
`s<n>` is the frame slot assigned by `sub_31AC164`. For opcodes that produce a
value, operand 0 is the destination local.

```
        0  s0     op235 global.get     i64:L6  i32:K1=1
        1  s3     op132 add            i64:L6  i64:L6  i64:K119=7592
        2  s7     op150                i64:L6  i64:L6  i64:K0=0
        3  s11    op163 assign         i64:L3  i64:L6
        4  s14    op55                 i64:L6  i64:K0=0  i32*:K8=5  i32*:K97=10
        5  s19    op235 global.get     i64:L6  i32:K1=1
        6  s22    op132 add            i64:L6  i64:L6  i64:K138=7600
        7  s26    op142                i32:L6  i64:L6  i64:K0=0
        8  s30    op163 assign         i32:L5  i32:L6
        9  s33    op152                i32:L6  i32:K23=32  i32*:K26=30  i32*:K120=34
       10  s38    op235 global.get     i64:L6  i32:K1=1
       11  s41    op163 assign         i64:L4  i64:L6
       12  s44    op132 add            i64:L6  i64:L6  i64:K119=7592
       13  s48    op132 add            i64:L7  i64:L4  i64:K1695=7608
       14  s52    op163 assign         i64:L3  i64:L7
       15  s55    op180                i64:L7  i64:L6  i64:K0=0
       16  s59    op37  br             i32:K8=5
       17  s61    op83                 i64:L7  i32:L5
       18  s64    op202                i64:L7  i64:L7  i64:K6=3
       19  s68    op132 add            i64:L6  i64:L4  i64:L7
       20  s72    op163 assign         i64:L4  i64:L6
       21  s75    op132 add            i64:L6  i64:L6  i64:K285=264
       22  s79    op180                i64:L1  i64:L6  i64:K0=0
       23  s83    op132 add            i64:L6  i64:L4  i64:K9=8
       24  s87    op180                i64:L0  i64:L6  i64:K0=0
       25  s91    op235 global.get     i64:L6  i32:K1=1
       26  s94    op132 add            i64:L6  i64:L6  i64:K138=7600
       27  s98    op132 add            i32:L7  i32:L5  i32:K1=1
       28  s102   op98                 i32:L7  i64:L6  i64:K0=0
       29  s106   op19  return         i32:K0=0
       30  s108   op4   call           i64:L6  i32:K11=16  i64:K1696=520  i64:K1=1
       31  s111   op163 assign         i64:L4  i64:L6
       32  s114   op187                i32:L6  i64:L6
       33  s117   op22  br_if          i32:L6  i32:K28=44  i32:K88=37
       34  s121   op163 assign         i64:L6  i64:L3
       35  s124   op163 assign         i64:L4  i64:L3
       36  s127   op37  br             i32:K70=17
       37  s129   op180                i64:L3  i64:L4  i64:K0=0
       38  s133   op235 global.get     i64:L6  i32:K1=1
       39  s136   op132 add            i64:L6  i64:L6  i64:K119=7592
       40  s140   op163 assign         i64:L7  i64:L4
       41  s143   op180                i64:L4  i64:L6  i64:K0=0
       42  s147   op163 assign         i32:L5  i32:K0=0
       43  s150   op37  br             i32:K70=17
       44  s152   op19  return         i32:K31=4294967295
```
