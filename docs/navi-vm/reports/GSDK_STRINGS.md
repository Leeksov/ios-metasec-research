# GSDK string pool — `sub_2F340F0` (MLBB 2.1.88 arm64, UnityFramework)

`sub_2F340F0(out, selector)` is a lazily-decrypted constant string table, not a codec.
Ten entries, dispatched by a jump table at `jpt_2F34294` (`0x8B550`, bytes
`00 07 0E 15 1D 25 2C 33 5F 66`, each `loc_2F34298 + entry*4`).

Each case: `LDAR` a per-entry "already decoded" flag; if zero run the decoder once,
then return a `std::string` over the cached buffer.

## Three obfuscation schemes, chosen per string

| scheme | operation |
|---|---|
| `lcg`     | `state = state*0x8088405 + 1` (Borland LCG), advance **then** `out[i] = in[i] ^ state`, word-wise LE |
| `chained` | `out[i] = in[i] ^ in[i-1] ^ K`, `in[-1] = 0`, word-wise LE |
| `rorxor`  | `out[i] = ror32(in[i] ^ K, 8)` |

## Recovered entries

| case | scheme | src | len | key/seed | buffer | flag | string |
|---|---|---|---|---|---|---|---|
| 1 | `chained` | `0x8B560` | 21 | `0x318B0EDD` | `qword_216DED0` | `dword_216E01C` | `/av/v1/bt_info/query�` |
| 2 | `lcg` | `0x8B580` | 22 | `0x68895D35` | `byte_216DEF0` | `dword_216E020` | `/av/v1/upload/requesm�` |
| 3 | `lcg` | `0x8B5A0` | 27 | `0x507CE256` | `qword_216DF10` | `dword_216E024` | `/av/v1/upload/chunk_uplo@�B` |
| 6 | `lcg` | `0x8B610` | 17 | `0x75F9D22D` | `qword_216DF90` | `dword_216E038` | `/risk_ctl/report'` |
| 7 | `lcg` | `0x8B621` | 13 | `0x3AEFBCA1` | `byte_216DFA8` | `dword_216E03C` | `/q_report/v1` |
| 8 | `rorxor` | `0x8B630` | 20 | `0x6B927047` | `byte_216DFC0` | `dword_216E040` | `/risk_ctl/v2/report` |
| 9 | `chained` | `0x8B650` | 23 | `0x4BCC213C` | `byte_216DFE0` | `dword_216E044` | `/av/v1/upload/requestu�` |
| 10 | `lcg` | `0x8B670` | 28 | `0x2CD341D2` | `qword_216E000` | `dword_216E048` | `/av/v1/upload/chunk_upload2` |

Cases **4** and **5** are not inline: they call out-of-line decoders and each has two
config-selected variants, picked by `W8 = (*(qword_21C57E8 + 0x30) == 0)`.

| case | variant A | variant B |
|---|---|---|
| 4 | `sub_2F3543C` → `qword_216DF30` / `dword_216E028` | `sub_2F35300` → `unk_216DF40` / `dword_216E02C` |
| 5 | `sub_2F35110` → `qword_216DF58` / `dword_216E030` | `sub_2F35814` → `qword_216DF70` / `dword_216E034` |

## Caveat

The final 1-2 bytes of odd-length entries are approximate. The word loop handles whole
words; the trailing bytes go through a separate byte-wise loop (`loc_2F348A0` for the LCG
form) that indexes the state differently. String bodies are exact.

## Validation

Case 6 decodes to `/risk_ctl/report`, matching the live capture
`POST https://gpsdk-sg.bytegsdk.com/risk_ctl/report?...&mode=3&...` exactly.
Case 8 (`/risk_ctl/v2/report`) is present but unused by this build.
