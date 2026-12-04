# TikTok (MusicallyCore) — metasec string obfuscation + inventory

Binary: TikTok full Mach-O `MusicallyCore` **v47.9.0** (hash `a1577261aa50`), iOS arm64, Rust core
(`__rust` conv), 607 MB `__text`, statically-linked ByteDance metasec/mssdk. Static-only
analysis (binary >64 MiB, no emulation). Read-only, never patched.

Task #2: characterize the string-protection scheme, produce a categorized cleartext inventory of
metasec-relevant strings, and contrast with the Dreamina / Hypic / CapCut schemes in
`docs/02-string-deobfuscation.md`.

---

## Verdict (TL;DR)

**The metasec *integration* layer is NOT obfuscated in this build — it is plain cleartext in
`__TEXT:__cstring`.** There is:

- **no `0xDEADBEEF` key** — `EF BE AD DE` byte search = **0 matches**; `0xDEADBEEF`/`DEADBEEF`
  string search = 0. So no Dreamina-style inline per-dword XOR, and no CapCut-style Pangle
  0xDEADBEEF path either.
- **no decoder function** — no per-string OTP (Hypic), no XOR-into-`__bss` once-guards (Dreamina),
  no `movz`/`movk` inline-immediate SSO chains for these strings (CapCut).
- all the metasec-facing identifiers (`x-metasec-*`, `mssdk_*`, `/ms/get_seed`, `/ri/report`,
  `/sdi/get_token`, the antibot signing headers, and the jailbreak-detection path table) resolve
  directly as NUL-terminated C strings in `__cstring` and are ranked normally by the string engine.

**However, the deep C++ metasec *core* leaf identifiers are NOT static — identical to CapCut.**
Every needle that named the native risk core returned **0 static hits**:
`libmetasec`/`libmetasec_ov`, `secdeviceid`, `.iphonems`, `InitMSRiskDetect(Module)`,
`DoReportRiskInfo`, `RiskDetectModule`, `byteVM`, `ClientSecurity`, `dyn_seed`, `.msp_`, `.mss_`,
and the live metasec host `mssdk-sg.*`/`mssdk-va.*`. The C++ core builds its own string table at
runtime, so those leaf names require an on-device dump (same route taken for CapCut).

Net: TikTok has the **largest cleartext metasec surface of the four builds** at the ObjC/Swift/TTNet
integration boundary, while the native core stays runtime-built. There is nothing to "reverse" for
the integration strings — they are already plaintext; the only hidden layer is the runtime core,
which static analysis cannot reach.

---

## 1. Scheme characterization

| Probe | Result |
|---|---|
| `EF BE AD DE` byte pattern | 0 matches (no fixed-key XOR) |
| `0xDEADBEEF` / `DEADBEEF` / `secdeviceid` / `libmetasec` strings | 0 |
| metasec core leaf names (`.iphonems`, `InitMSRiskDetectModule`, `byteVM`, `dyn_seed`, …) | 0 (runtime-built) |
| metasec host `mssdk-sg`/`mssdk-va`/`.mssdk` | 0 (runtime-built) |
| `x-metasec-*`, `mssdk_*`, `/ms/get_seed`, `/ri/report`, `/sdi/get_token` | present, cleartext `__cstring` |

No decoder stub, no key buffer, no cipher, no relative/ADRL pointer-hiding for the integration
strings. The `__cstring` entries are referenced directly. The integration layer is therefore
"scheme = none". The core layer is "scheme = runtime-materialised" (not observable statically).

---

## 2. Categorized cleartext inventory (addresses are `__cstring` VAs)

### A. Metasec / risk endpoints & paths (core 4)
All live inside one shared NUL-separated endpoint path table (region `0x28b66xxx`), interleaved with
ordinary app API paths — i.e. not isolated or protected.
- `/ms/get_seed` — `0x28b66152` (seed fetch for device-identity crypto)
- `/ri/report` — `0x28b661ac` (risk-info report)
- `/sdi/get_token` — `0x28b662a1` (security device-identity token)
- `/risk/request_vendor` (`%@/risk/request_vendor`) — `0x28819746`

Note: the **host** these paths attach to is not static (runtime-built, see verdict); only the paths
are in cleartext. `report_ext`/`/ms/dyn/check` (seen live in CapCut) are not present as static paths.

### B. Config keys — `mssdk_*` (6)
- `mssdk_api_pre_path_list` — `0x28ca08cf`
- `mssdk_collect_mode_refactor` — `0x27a63fb0` (camel variant `mssdkCollectModeRefactor` `0x29be7600`)
- `mssdk_config` — `0x282cd04c`
- `mssdk_mode` — `0x282ca720`
- `mssdk_post` — `0x282ca867`
- `mssdk_native` — `0x282ca72b`
- Settings toggle nearby: `enable_report_extra_subscribe_info` — `0x284a71b2`

### C. `x-metasec-*` HTTP header names (26 distinct)
Selected (all `__cstring`):
- `x-metasec-event-source` `0x27713440`
- `x-metasec-process-mssdk-async-mode` `0x282c9616`
- `x-metasec-process-mssdk-async-post-cost` `0x282c969c`
- `x-metasec-process-mssdk-async-native-callback` `0x282c96c4`
- `x-metasec-process-mssdk-cost` `0x282c9639`
- `x-metasec-mssdk-used` `0x282c96f2`
- `x-metasec-redirect-location-enabled` `0x26d8f41e`
- `x-metasec-bypass-api-log` `0x26d8f607` / `0x27653a40`
- `x-metasec-bypass-ttnet-features` `0x27653a20`
- `x-metasec-ttnet-native-drop` `0x282cfcfc`
- `x-metasec-tspk-original-url` `0x27713420`, `x-metasec-tspk-task-id` `0x2770fa60`,
  `x-metasec-tspk-non-native` `0x27719060`
- `x-metasec-security-callback-cost` `0x282c9656`, `x-metasec-oec-security-callback-cost` `0x282c9677`
- `x-metasec-content-encoding` `0x28d8b7e1`, `x-metasec-bp-body-compress` `0x28d8b9af`
- `x-metasec-third-party-net-standard-api` `0x28d961d1`, `x-metasec-network-zone` `0x27653a60`
- `x-metasec-foreground-send` `0x288785c0`, `x-metasec-pns-dt-pass-id` `0x2771bbb0`,
  `x-metasec-webview-dataflow-id` `0x2885afd7`, `x-metasec-bypass-` `0x282ce89f`

### D. ByteDance antibot / request-signing header names (cleartext; present in both lower- and Title-case)
These are the metasec-emitted signing headers:
- `x-gorgon` `0x282c9a44`, `x-khronos` `0x282c9a3a`, `x-argus` `0x282c9a5e`, `x-ladon` `0x282c9a4d`
- `x-ss-req-ticket` `0x282c9a2a`
- `x-bd-client-key` `0x282c973c`, `x-bd-kmsv` `0x282c9991`, `x-bd-lanusk` `0x282c9985`,
  `x-bd-lanusv` `0x282c999b`
- `x-device-id` `0x28510758`
- plus a large `x-tt-*` family (179 matches, e.g. `x-tt-token`, `x-tt-store-region-did/uid`,
  `x-tt-cmpl-token` compliance token, `x-tt-tspk-biz`) — TTNet, not metasec-core, but adjacent.
- device-token signing params: `device_token,path,timestamp` `0x28d24bd8`,
  `device_token=%@&path=%@&timestamp=%@` `0x28d24bf4`

### E. Detection keywords — jailbreak / anti-tamper path table (cleartext, cluster `0x2842xxxx`)
These are a classic FS-presence jailbreak check list (shared with AppsFlyer/PIPO payment SDKs here,
but relevant as detection surface):
- `/Applications/Cydia.app` `0x277c03a0`
- `/System/Library/LaunchDaemons/com.saurik.Cydia.Startup.plist` `0x28426590`
- `/Library/MobileSubstrate/CydiaSubstrate.dylib` `0x284264a0`
- `/usr/lib/libjailbreak.dylib` `0x28426070`
- `/jb/jailbreakd.plist` `0x284261b0`, `/jb/libjailbreak.dylib` `0x284261f0`
- `/usr/share/jailbreak/injectme.plist` `0x284260f0`
- `/usr/sbin/frida-server` (present)
- flag selectors: `isJailBroken`, `isDebuggerAttached`, `isSimulator`, `isDevBuild`,
  `jailbroken_or_rooted`, `device_jailbroken`, `tspk_device_info_btd_isJailBroken`
- (no `unc0ver`/`checkra`/`palera`/`TrollStore`/`DYLD_INSERT_LIBRARIES`/`ptrace`/`P_TRACED`
  string constants surfaced — those checks, if present, are not string-driven.)

### F. Keychain / secure-store (KV) names (cleartext identifiers)
- `kTikTokKeychainService` `0x27ccb070`, `kTikTokKeychainServiceSavedUserInfoKey` `0x27cca8c0`
- `ttk_keychain_service_get_all_data` `0x28ca2f14`
- `TTKKeychainItemService(Impl/Config)` `0x294dbd16`/`0x294dbcf9`, `TTKKeychainItemSearchModel`
- `KOTokenSecItemErrorDomain` `0x284125f7`; `SecItemAdd/Update/Delete/CopyMatching` wrapper strings
- shared-group accessors: `setSharedKeyChain`, `p_setSharedKeyChainAccessGroup:`,
  `setSharingKeyChainGroup:`

### G. TSPK sensitive-API monitoring pipeline (cleartext, 1162 `tspk_*` matches)
ByteDance "sensitive privacy kit" — hooks for clipboard/pasteboard, user input, album/PHPicker,
cookie, camera/`AVCaptureDevice`, `SecItem*`, network. All plaintext ObjC selectors/class names
(e.g. `tspk_clipboard_dataForPasteboardType:…`, `TSPKDeviceInfoOfSecItemAddPipeline`,
`tspk_util_setValue:forHTTPHeaderField:`). Feeds `x-metasec-tspk-*` headers (cat. C).

### Category counts
| Category | Count (distinct, static cleartext) |
|---|---|
| A. metasec/risk endpoints & paths | 4 |
| B. `mssdk_*` config keys | 6 (+1 settings toggle) |
| C. `x-metasec-*` headers | 26 |
| D. antibot signing headers (gorgon/khronos/argus/ladon/ss-req/bd-*/device-id) | ~11 (x-tt-* family +179 adjacent) |
| E. jailbreak/anti-tamper detection paths | 8 FS paths (+ flag selectors) |
| F. keychain / secure-store names | ~10 service identifiers |
| G. TSPK sensitive-API pipeline | 1162 `tspk_*` |
| — metasec native-core leaf names (runtime-built, NOT static) | 0 |

---

## 3. Contrast with Dreamina / Hypic / CapCut (`docs/02-string-deobfuscation.md`)

| | Dreamina | Hypic | CapCut | **TikTok (this build)** |
|---|---|---|---|---|
| Integration-layer strings | XOR→`__bss` (`0xDEADBEEF`) | per-string OTP | inline `movz/movk` SSO | **cleartext `__cstring`** |
| Stored cipher/key | fixed `0xDEADBEEF` | per-string pad | none | **none** |
| Decoder fn(s) | ~377 inline stubs | 2 shared fns | none | **none** |
| `0xDEADBEEF` present | yes (metasec key) | yes (struct sentinel) | yes (**Pangle Ad SDK only**) | **no (0 byte hits)** |
| metasec native-core leaf names | obfuscated/static | static | **runtime-built (0 static)** | **runtime-built (0 static)** |
| Recovery route | 3-cipher refsweep | ADRL-pair harvest | immediate-chain reconstruct | **read `__cstring` directly; core needs on-device dump** |

Distinctive points for TikTok:
1. **No obfuscator at all on the integration layer** — unlike all three prior builds. It does not even
   carry CapCut's separate Pangle `0xDEADBEEF` path (0 byte hits), so no cross-SDK obfuscator is linked
   into this slice. This is the plainest of the four.
2. **Core = CapCut pattern.** The native C++ metasec core leaf identifiers are runtime-materialised and
   invisible statically — the same conclusion reached for CapCut; TikTok likewise needs an on-device
   frida dump to recover `.iphonems`/`InitMSRiskDetectModule`/`secdeviceid`/live `mssdk-*` host.
3. **Confirms the doc-02 thesis that the scheme is per-build.** Here the "scheme" for the observable
   surface is simply *absence of a scheme*; the only hidden layer is the runtime core, which no static
   cipher reversal applies to.

---

*Method: narrow `search_strings` (patterns, max_results ≤40) + `find_bytes EF BE AD DE` + one
`get_bytes` read of the endpoint-path table region. No PII, keys, or proprietary byte dumps recorded
here; opaque token constants adjacent to the endpoint table were deliberately omitted.*
