# ByteDance GSDK telemetry — network capture + static analysis

MLBB `com.mobile.legends` 2.1.88.12021, Unity, iPad15,3 / iOS 26.2, arm64.

Two passive `NSURLSession` captures, cross-referenced against `MLBB2.1.88.i64`.
Traces the `risk_ctl` request from the report object down to the wire, and
recovers the SDK's obfuscated endpoint string table.

Companion: [`GSDK_STRINGS.md`](GSDK_STRINGS.md) — the full string-pool table.

---

## 1. Sources

| file | window (GMT) | lines | caller stacks | `.ccf` download |
|---|---|---|---|---|
| `Network.log` | 03:59:09 – 03:59:25 | 967 | — | absent (cached) |
| `Network 2.log` | 04:18:12 – 04:18:28 | 1154 | 22 | **present** |

Same device identity in both — two launches of one install, ~19 min apart.
`Network 2.log` is the better capture: it carries symbolicated request
backtraces and the actual container fetch.

IDB: `/Users/eux/Documents/MLBBDump/2.1.88/MLBB2.1.88.i64`.
All addresses below are file offsets into `UnityFramework`; the capture's
runtime base was `0x10B0F8000` (`0x10E044808 − 0x2F4C808`).

---

## 2. Endpoint inventory

Four independent backends.

### Facebook SDK — `ep2.facebook.com`, FBiOSSDK 17.0.0, app id `1591956834435357`
`server_domain_infos`, `mobile_sdk_gk`, `app_events_config`, `model_asset`,
`ios_skadnetwork_conversion_config`, then a gzipped `POST /activities`.
Server auto-upgrades v17 → v20.

### ByteDance GSDK — sdk 2.6.0, `aid=6571`
| host | path |
|---|---|
| `gpsdk-sg.bytegsdk.com` | `/game/v1/report`, `/risk_ctl/report`, `/game/v1/send` |
| `gsdk-quic-gcp-va.bytegsdk.com` | `/service/2/device_register/`, `/service/2/app_alert_check/` |
| `log-nontt.bytegsdk.com` | `/service/2/app_log/` |
| `gpm-mon-va.bytegsdk.com` | `/monitor/collect/c/crash_client_event`, `/monitor/appmonitor/v4/batch_settings` |

Signed with the ByteDance triple `X-Gorgon` / `X-Khronos` / `X-SS-STUB`
(`X-Khronos = 1785989898`, unix seconds).

### BytePlus TOS CDN — `rc-platform-gpsdk-alisg.tos-ap-southeast-1.bytepluses.com`
Serves the `.ccf` containers.

### Adjust — `analytics.adjust.com`, unity4.38.0@ios4.38.0
`third_party_sharing`, `attribution`. Signed `algorithm="adj5"`.

---

## 3. Body encoding — measured

| endpoint | len | %16 | entropy | envelope |
|---|---|---|---|---|
| `risk_ctl/report` req | 1280, 1312, 1312, 1312 | **0** | 7.79 – 7.83 | none |
| `risk_ctl/report` rsp | 64 ×4 | **0** | 5.72 – 5.91 | none |
| `device_register` | 582 | 6 | 7.63 | `74 63 05 10 00 00` |
| `app_log` | 966 | 6 | 7.77 | `74 63 05 10 00 00` |
| `crash_client_event` | 502, 518 | 6 | 7.52 – 7.67 | `74 63 05 10 00 00` |
| `game/v1/report` | 221 | 13 | 6.97 – 7.13 | none |

Findings:

- **`risk_ctl` is the only endpoint 16-byte aligned in both directions**, across all
  six samples. Block cipher.
- No repeated 16-byte blocks in any body. All four 64-byte responses differ in
  **every** block including block 0 — CBC/CTR with a varying IV, not ECB.
  §6 explains why: the nonce is the heap pointer.
- A permissive protobuf walk over offsets 0–15 yields 2 fields on a 1312-byte body
  before hitting field number 0. The `application/x-protobuf` content type on the
  response describes the *plaintext*.
- `device_register` / `app_log` / `crash_client_event` share a per-session prefix
  (`74630510 0000` + session bytes) — the TTNet envelope, tied to
  `Content-Type: application/octet-stream;tt-data=a`. `risk_ctl` does not use it.

### `X-SS-STUB` = MD5(request body)

Confirmed exactly on both fully-captured samples:

| endpoint | len | `X-SS-STUB` | md5(body) |
|---|---|---|---|
| `game/v1/report` | 221 | `F789614628F43364A0CD25BF1977672C` | match |
| `game/v1/report` | 221 | `7E2637BC1CC649A191BB86ED49E5AC56` | match |

Useful as a capture-integrity check once bodies are captured whole.

### Capture limitation

The logger truncates at 1024 bytes. Every `risk_ctl` request is 1280–1312, so
**256–288 bytes of each sample are missing**. Raise the dump cap before building
a decryptor; verify wholeness via `X-SS-STUB`.

---

## 4. The `.ccf` chain

`Network 2.log` captures `/game/v1/send` → manifest → CDN → container end to end.

- Response: `{"FileConfigs":{"B":[…37 entries…]},"PollingInterval":600}` —
  2 × `igf.ccf` (406, 1015) + 35 × `navi_pbc.ccf` (751 → 1185), each with
  `Url`, `Size`, `Sha1Checksum`. **Byte-identical in both logs.**
- **All 37 manifest SHA-1s match `containers/` exactly.** `containers/navi_pbc.ccf`
  == `navi_pbc_1185.ccf`, `containers/igf.ccf` == `igf_1015.ccf`; the 38 local files
  are the 37 manifest entries plus two aliases. Corpus complete and unmodified.
- The logged 1024-byte prefix of `navi_pbc_1185.ccf` matches the local file byte
  for byte.
- Sizes grow monotonically with id: 4680 B (751) → 48716 B (1185).
  1185 last modified 2026-07-15.

### Header confirmed on live wire data

```
0x00  cf0cadde   magic DEAD0CCF (LE)
0x04  00000100   version 0x00010000
0x08  18000000   → entry table at +0x18
0x0c  01000000   1 entry
0x18  entry: [0]=0  kind=6  off=0x30  len=0xBE1C (48668)  +0x10=4  +0x14=4
0x30  data
```

`0x30 + 48668 = 48716` = `Content-Length`. So `ccf.py`'s "file size is
`align4(0x30+len)`" inference and the "`+0x10`/`+0x14` are both 4" note hold on
wire data, not just on disk. Kind 6 = plugin package, consistent with 1185.

### New facts the logs add

- **`PollingInterval: 600`** — the client re-fetches the manifest every 10 minutes.
- The fetch is driven from `UnityFramework+0x3128A08` (`sub_3128930`), a
  `CFRunLoop` callback — **not** from `BD_GameSDK_iOS`. The Navi/`.ccf` loader lives
  in the Unity-side game code; only `device_register`/`app_log` come from the
  framework.
- The manifest is served unsigned over plain HTTPS with a plaintext SHA-1 per file.
  Integrity is transport + that hash, nothing more.

---

## 5. Call chain — report object to wire

Every frame in the captured `risk_ctl` backtrace, resolved:

```
sub_316CF2C                                        frame #6   0x1E0 bytes
    ctx = sub_2FF1814()                            context singleton
    sub_2FF09F4(&src, ctx)                         payload string
    liblogin_ReportManager_instance()              ← named symbol
    sub_2FF4C78(&v13, mgr)
    sub_3168E28(&v13, &dst, &empty, &msg)          build report message
      ↓
sub_3017CD8                                        frame #5   0x11C bytes
    size = sub_30FD8D4()                           ByteSizeLong
    buf  = operator new[](size, nothrow)
    sub_2ED25D8(msg, buf, size)                    SerializeToArray → protobuf
    sub_2F27378(&v11, buf, size)                   compress            (§7)
    sub_2F57864(v11, v12, &out, &outlen)           ENCRYPT             (§6)
      ↓
sub_3017E54                                        frame #4   0x864 bytes
    URL    = sub_2F32F54(registry) ++ str#6        "/risk_ctl/report"
    params = 10 setters → query map
    body   = out/outlen, forwarded untouched
    sub_2F3BAB8(&v62, &req, cb1, cb2)              @0x3018458, returns 0x301845C
      ↓
sub_2F3BAB8 → sub_2F3A5F4                          frames #3, #2
      ↓
-[BDGPHttpService uploadRawDataWithResponse:URLParameters:headers:bodyParameters:callback:]
                                                   frame #1   0x2F4C0E8, 0x7F4 bytes
    enableTTNet ? TTNetworkManager : NSURLSession
    setHTTPBody: → NSURLSessionDataTask            frame #1 lands at +0x2F4C808
```

### `-[BDGPHttpService uploadRawDataWithResponse:…]` — `0x2F4C0E8`

44 basic blocks, cyclomatic complexity 26. Forks on `enableTTNet`:

- **TTNet path** → `ttnetInstance` → `-[TTNetworkManager uploadRawDataWithResponse:
  method:headerField:bodyField:progress:requestSerializer:responseSerializer:
  autoResume:callback:timeout:]`
- **Fallback** → `URLWithString:` → `requestWithURL:` → `setHTTPMethod:` →
  `setHTTPBody:` → `NSURLSessionConfiguration` → `NSURLSession` → `NSURLSessionDataTask`

Frame #1 sits in the second tail. **This is why the passive logger sees these
requests at all** — TTNet is off for this class on this device, so traffic goes
through stock `NSURLSession`. Anything on the `TTNetworkManager` path is invisible
to a `NSURLSession` swizzle.

"RawData" is literal: no crypto here. The body arrives formed as `bodyParameters:`.
Headers (`X-Gorgon`/`X-Khronos`/`X-SS-STUB`) are already populated; this function
only walks the dict with `countByEnumeratingWithState:objects:count:` + `objectForKey:`.

GET sibling: `0x2F4B71C -[BDGPHttpService requestForBinaryWithResponse:…]`,
frame #1 for `game/v1/send` and the `.ccf` download.

### `sub_3017E54` — URL + query builder

2148 bytes, 92 blocks, cyclomatic complexity 50. Ten setters populate a `std::map`,
each with a lazily-constructed static key guarded by its own `dword_2171Exx` atomic:

| setter | key global | value source |
|---|---|---|
| `sub_301B0F4` | `qword_2171D80` | `sub_2FF0AF8(ctx)` |
| `sub_301B42C` | `qword_2171D88` | literal `"3"` → `mode=3` |
| `sub_301B0F4` | `qword_2171D90` | `ctx+392` / `ctx+400` |
| `sub_301B74C` | `qword_2171D98` | `qword_2171DA8` |
| `sub_301BA6C` | `qword_2171DB0` | `ctx+392` / `ctx+400` |
| `sub_301BDA4` | `qword_2171DC0` | `ctx+2008` / `ctx+2016` |
| `sub_301C0DC` | `qword_2171DD0` | `qword_21C57E8 + 64` |
| `sub_301C3BC` | `unk_2171DD8` | `ctx+80` / `ctx+88` |
| `sub_301C6F4` *(cond)* | `qword_2171DE0` | — |
| `sub_301CA2C` *(cond)* | `qword_2171DE8` | `std::to_string(…)` |

Ten setters ↔ ten URL parameters (`region, did, app_ver, os_platform, mode, aid,
device_platform, sdk_ver, server_id, version_code`). The `"3"` literal is `mode=3`;
the `std::to_string` entry is the only numeric-only param, `server_id=14963`.

`&v63` is a stack-laid-out request struct — URL buffer, callback pair (`v70`/`v71`),
moved-in param map (`v75`/`v76`/`v77`), flags — which is why the map isn't passed
separately. The response is parsed via the `p & ~1` / `p | 1` tagged-pointer idiom
(`sub_3000AF8` / `sub_3000820`), i.e. a protobuf-lite arena-tagged message.

### URL assembly — `sub_2F33978`

```c
v4 = sub_2F32F54(&qword_1488258);                    // base URL from registry
sub_2F340F0(&v10, 6);                                // "/risk_ctl/report"
std::string::insert(&v10, 0, data(v4), size(v4));    // prepend base
```

`sub_2F32F54` selects between registry fields via `g_NaviConfig`: returns `a1 + 48`
when `sub_2FEF8B0(&g_NaviConfig)` is set, else `sub_2F33D8C(a1)` (`+24` if
`sub_2FEF7F0` is false). Singleton built once (`dword_1488200 = 8`, vtable
`off_F05CD0`), torn down by `sub_2F2D070`.

**Validation:** the assembled path matches the capture exactly —
`POST https://gpsdk-sg.bytegsdk.com/risk_ctl/report?region=SG&…&mode=3&…`.

---

## 6. `sub_2F57864` — the encryptor

`void sub_2F57864(const u8 *in, u32 in_len, void **out, u32 *out_len)`

2152 bytes, 91 blocks, cyclomatic complexity 54. Two call sites: `0x3017D60`
(risk_ctl) and `0x3018A84`.

Header construction, deobfuscated (`2*(a|b) - (a^b)` is just `a + b`):

```c
pad   = (-in_len) & 7;                          // pad to 8
buf   = operator new[](align8(in_len) + 15, nothrow);
bzero(buf, …);
buf[0] = ((u8)buf & 0xF8) | pad;                // low 3 bits = pad count
salt   = (u32)buf;                              // low 32 bits of the ALLOCATION ADDRESS
memcpy(buf + 1, &salt, (in_len + 2*pad - 1) & 3);   // 0-3 salt bytes
memcpy(buf + 1 + saltlen, in, in_len);
/* … cipher loop, 421 decompiled lines, NOT yet read … */
```

Two exploitable properties:

- **Low 3 bits of byte 0 = padding count.** A decryptor can recover exact plaintext
  length from the ciphertext.
- **The nonce is the heap pointer.** Byte 0's top 5 bits plus the following salt
  bytes derive from the ASLR'd allocation address. This is precisely why all four
  captured 64-byte responses differ in every block including block 0 — there is no
  fixed IV to key off, by design.

**Open gap:** this header math yields 8-byte alignment, but every captured body is
a multiple of **16**. The extra alignment comes from the unread cipher loop. The
algorithm and key remain unknown — that loop is the last obstacle to plaintext.

---

## 7. `sub_2F27378` — compression

```
bound = sub_2F01C04(srcLen)                      compressBound(srcLen)
sub_3155908(dst, bound)                          dst.resize(bound)
sub_2F01BFC(dst.data(), &bound, src, srcLen)     compress2(dest, &destLen, src, srcLen)
sub_3155908(dst, bound)                          dst.resize(actual)
```

Matches zlib's `compress2` / `compressBound` shape exactly. **Inferred from call
structure only** — no strings confirm it. Four call sites: `0x2F95C0C`, `0x300C304`,
`0x3017D40`, `0x3018A54`.

---

## 8. `sub_2F340F0` — obfuscated string pool

Full table in [`GSDK_STRINGS.md`](GSDK_STRINGS.md). Summary:

A lazily-decrypted constant string table, **not** a codec. Ten entries, jump table
`jpt_2F34294` at `0x8B550` (`00 07 0E 15 1D 25 2C 33 5F 66`, each
`loc_2F34298 + entry*4`). 16 callers. Per case: `LDAR` a "decoded" flag, run the
decoder once, return a `std::string` over the cached buffer.

Three schemes, chosen per string:

| scheme | operation |
|---|---|
| `lcg` | `state = state*0x8088405 + 1` (Borland LCG), advance **then** `out[i] = in[i] ^ state` |
| `chained` | `out[i] = in[i] ^ in[i-1] ^ K`, `in[-1] = 0` |
| `rorxor` | `out[i] = ror32(in[i] ^ K, 8)` |

All word-wise little-endian. Recovered strings are all API paths: the
`/risk_ctl/*` pair, `/q_report/v1`, and a `/av/v1/upload/*` chunked-upload family.
Case 8 `/risk_ctl/v2/report` exists but this build uses case 6 `/risk_ctl/report`.

### Shared primitive with the Navi host bridge

The LCG multiplier is `0x8088405` = 134775813 — **the same constant
`navi_hostabi.py` already documents** for the Navi `env.testFunNN` name blobs
(`k = 134775813*k + 1`). The GSDK transport layer and the Navi host bridge share
one obfuscation primitive, which is evidence they come from the same internal
toolchain rather than being independently obfuscated components. The `chained`
form is likewise the same shape as the `.ccf` chained XOR in `ccf.py`.

Decoder: [`../gsdk_strings.py`](../gsdk_strings.py) — self-contained, with a
selfcheck anchored on the two entries whose parameters were read straight off the
disassembly.

---

## 9. Cross-stream correlation

Adjust `third_party_sharing` bodies go out **unencrypted form-urlencoded** with
`push_token`, `idfv`, `fb_anon_id`, `device_name`, `installed_at`, and
`callback_params={"channel":"ios_usa","accountId":"1941528064"}`. That account id
is the same one in `open_id=14963_1941528064_` on the ByteDance calls, so the two
telemetry streams are trivially joinable.

---

## 10. Open

- **Cipher in `sub_2F57864`** — 421 decompiled lines unread. Algorithm and key unknown.
  Blocks everything downstream.
- **16 vs 8 byte alignment** — unexplained until the cipher loop is read.
- **`sub_2F27378` = zlib?** — shape matches, unconfirmed.
- **String cases 4 and 5** — out-of-line decoders `sub_2F3543C` / `sub_2F35300`
  (case 4) and `sub_2F35110` / `sub_2F35814` (case 5), each with a config-selected
  variant picked by `W8 = (*(qword_21C57E8 + 0x30) == 0)`.
- **Protobuf schema** — `liblogin_ReportManager_instance` is a *named* symbol. If the
  binary carries more `liblogin_*` exports they may name the message types directly.
- **`sub_2F33978`'s second argument** — Hex-Rays drops it (prototype says two params,
  the `__usercall` view shows only the `X8` return slot). Verify against disassembly
  before relying on the data flow.

---

## 11. Reproducing

```sh
python3 gsdk_strings.py        # selfcheck + the decoded table (§8)
```

The §3 measurements (entropy, 16-byte alignment, `X-SS-STUB` == md5) were computed
from the two log files directly; they are recorded here rather than scripted, since
they are one-off observations about a specific capture.

IDA session: `idb_open` on `MLBB2.1.88.i64`, then `analyze_function` at the
addresses in §5. The string-pool parameters in §8 come from `disasm` of
`sub_2F340F0` at instruction offsets ~255–700, where each decoder block sets its
key, length and source blob.

Next capture should raise the body dump cap above 1312 bytes so `risk_ctl`
requests arrive whole.
