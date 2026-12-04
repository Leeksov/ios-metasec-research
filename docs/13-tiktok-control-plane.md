# TikTok iOS — metasec control-plane, module delivery & on-disk cache

Target: `MusicallyCore` (TikTok **v47.9.0**, ida-assist DB hash `a1577261aa50`), static-linked ByteDance
metasec/mssdk (Rust core + ObjC/TTNet glue). 607 MB `__text`, `__rust` convention, snapshot
> 64 MiB → **pure static, read-only, no emulation**. Addresses below are from this image.

Model compared against: `docs/05-control-plane-signing.md` + `docs/07-cache-format.md` (CapCut, where
the mssdk strings were recovered live and the cache cipher was fully solved). **Key structural fact of
this build: almost every mssdk control-plane / cache string is runtime-built (decrypted on use), so it
is absent from the static string table.** Only a handful of literals survive; everything else is
inferred from structure + the (same-family) CapCut runtime dump.

---

## 1. Endpoint & host inventory

### Statically present mssdk literals (CONFIRMED in this image)
| String | Addr | How referenced |
|---|---|---|
| `/ms/get_seed` | `0x28b66152` | CFString `cfstr_MsGetSeed` → in two `__objc_arraydata` arrays (`0x2ffdfdd0`, `0x2ffe19b8`), paired with `/ri/report` — i.e. a path allow/sign list |
| `/ri/report` | `0x28b661ac` | CFString `cfstr_RiReport` → same two arrays |
| `mssdk_api_pre_path_list` | `0x28ca08cf` | CFString → `+[TikTokUGKitBootTask needAddDcTokenIncentivePaths]` (`0x1d0fed00`) |
| `mssdk_config` | `0x282cd04c` | `ADRL` in `sub_1D48F75C` (the config sub-parser) |

So `/ms/get_seed` (seed bootstrap) and `/ri/report` (risk/integrity report) are directly confirmed, and
they live together in a signed-path list — consistent with the docs/05 model where mssdk endpoints are
routed through TTNet with `needCommonParams:1`.

### Runtime-built (NOT literals here; CONFIRMED present at runtime for this SDK family via the CapCut
on-device dump `data/decoded-strings/capcut_runtime_strings.txt`)
- `/ms/dyn/check` (seed/config ping), `/ms/dyn/task` (task pull), `/ri/report_ext`.
- `/ms/dyn/task` and `/ms/dyn/check` return **0 literal matches** in this binary — expected; the Rust core
  assembles them at call time. `enable_report_extra_subscribe_info` (`0x284a71b2`) is the only
  `report_ext`-ish literal and is unrelated (app settings flag).

### Hosts
- **No mssdk host templates survive statically** — `mssdk-%s`, `mssdk-sg`, `mssdk-va`, `mssdk-v2-boot`,
  `%s%s.%s` all return 0. The only region-template literal is a bare `https://%s%s` (`0x27ea1b80`);
  the host roster is built at runtime, as in docs/05 (`sub_104FEBCA4` host-template builder on CapCut).
- The **mssdk host roster is runtime-only** here; the known family roster (from the CapCut dump) is
  `mssdk-{sg,va}.{byteoversea,tiktok,capcutapi,...}.com`, `mssdk-v2-boot.*`, `i.isnssdk.com`,
  `mon.byteoversea.com`. App-level ByteDance hosts that DO appear as literals (not mssdk control-plane):
  `*.isnssdk.com`, `mon.isnssdk.com`, `*.byteoversea.com`, `*.byteintlapi.com`, `*.tiktokv.com`,
  `*.musical.ly` — these are feed/log/APM/AR endpoints, listed for completeness only.

### metasec request-header surface (CONFIRMED literals — integration points, not endpoints)
`x-metasec-mssdk-used`, `x-metasec-process-mssdk-{async-mode,async-post-cost,async-native-callback,cost}`,
`x-metasec-tspk-task-id`, `x-metasec-tspk-{original-url,non-native,task-id}`, `x-metasec-event-source`,
`x-metasec-content-encoding`, `x-metasec-bp-body-compress`, `x-metasec-bypass-*`, `metaSecLicense`.
`x-metasec-tspk-task-id` is emitted by the TTNet/TSPK request interceptors (`sub_1DBFD3B8`, `sub_1E498044`,
`sub_1E93C548`, `sub_1E948C5C`, `sub_1E94D9A0`) — it is a per-request header, **not** a module loader.

### Config parser (CONFIRMED)
- `sub_1D4840AC` (`__rust`) is the full mssdk **settings parser** (one big blob). It walks keys incl.
  `http_properties_persistent_delay` and finishes on `md5_check`, calling the sub-parser `sub_1D48F75C`
  for the `mssdk_config` subsection.
- `sub_1D48F75C` = **`mssdk_config`** parser = the TTNet **request-interception policy** (which hosts/paths
  the SDK signs/intercepts), keys: `skip_wildchar_hosts`, `skip_paths`, `force_*`, `async_paths`,
  `skip_async_wildchar_hosts`, `skip_async_paths`, `async_max_thread_limit`, `async_concurrent_limit`,
  `async_scene`, `async_cold_start_time_interval`, `async_net_change_time_interval`, `force_port`,
  `new_sign`. Default thread/concurrency = `0x78` (120). This is policy, **not** module delivery.
- Pull cadence (seed 1 h / task 12 h / settings 2 h floors) is not individually confirmable here
  (interval keys are runtime-built); the machinery matches docs/05.

---

## 2. Where modules download from (the core question)

**There is no native-code / bytecode module delivery in this build.**

- The task-fetch endpoint is **`/ms/dyn/task`** (runtime-built; confirmed for this SDK family via the
  CapCut runtime dump). It is pulled over the same runtime-built mssdk hosts, signed through TTNet
  (`needCommonParams:1`, per docs/05), and the response is decoded by the **same mssdk cache cipher
  machinery** (name-keyed stream cipher, not XXTEA — see §3). This is the task/config channel, not an executable-module channel.
- **No Navi VM *visible statically*** (the engine is LCG-obfuscated → no literals). ⚠ **§5 (on-device) proves the VM IS present and running — modules ARE delivered as Navi bytecode.** This §2/§3 static view is incomplete; §5 is authoritative.
- **No native dynamic-code loader tied to metasec**: searches for a metasec-driven `dlopen`/`NSBundle`
  code-load / `mmap_exec` / `loadModule` / `bytecode` / `task_bin` / `vmcode` / `pns_task` loader all
  come back negative or app-only. The `dlopen`/`NSBundle`/`loadModule`/`bytecode` hits that exist belong
  to Lynx/JS/Kotlin-compose/effect runtimes and app plugins — unrelated to metasec. iOS code-signing
  forbids downloaded native code, which is consistent with this.
- Therefore the "modules"/tasks metasec delivers here are **data/config task payloads** (integrity jobs:
  JB-path lists, tamper checks, seed/risk reporting) — the same class of content shown in plaintext as
  `igf.ccf` in the MLBB analysis (`tools/navi/`), not executable modules.

App-side task engines seen in the image are **distinct from metasec** and must not be confused with it:
`tiktok::starship::runtime::TTMNode::Execute` (TikTok Starship rules runtime), `TTKDynamicTasksModel` /
`generateDynamicTaskID` (in-app push tasks), `ByteDT/engine/.../interpreter.cpp` (ByteDT decision engine),
`bdhm_native/src/.../interpreter.rs` (Heimdallr APM). None of these is the metasec module channel.

---

## 3. Is there a Navi VM? — not visible statically (⚠ but present at runtime, see §5)

> ⚠ **Corrected by §5.** The static searches below are all negative because the engine is
> **LCG-obfuscated** (no symbols/magic as literals). The on-device dump in §5 proves the Navi VM
> **is** present and executes three modules. Read "negative" below as "no static literals", not "absent".

Exhaustively negative:
- Engine symbols: `byteVMMain`, `byteVM`, `ByteVM`, `NaviVM` → **0 matches**.
- Container magic `0xDEAD0CCF`: byte search both endiannesses (`CF 0C AD DE`, `DE AD 0C CF`) → **0 matches**.
- No `two-stage`, `libEChain`, `.ccf`, `vmcode`, `.navi` VM strings.
- Every `navi*` string = TikTok UI (`TTKNavi*` view-models, `NavigationSdk*`, `navigator.geolocation`,
  `ttk.naviextra.key`); every `vmp`/`interpreter`/`echain`/`DynamicTask` hit = unrelated app code
  (Swift ViewModels, Live chain, ByteDT, Heimdallr, embedded Python VM, Rust regex engine). These are the
  `TTKNavi*` decoys the task warned about — **not** the VM.

Conclusion (static only): this image exposes **no Navi literals** — the engine is LCG-obfuscated. ⚠ §5's
on-device dump proves the Navi VM **is** present and runs 3 modules, so "no VM" is a static-visibility
artifact, not reality. The control-plane work is hosted by the static-linked Rust mssdk core (which embeds the VM).

---

## 4. On-disk cache reader — SAME family, no newer container found

- **No cache-path or scheme literals survive** (`.iphonems`, `iphonems`, `mssdk/ov`, `.msfs`, `.mss`,
  `.msp`, `.msf3`, `SettingsEncrypt`, `SaveSensorData`, `sdi_v2`, `mssdk_setting` → all 0 as mssdk
  strings). The reader uses runtime-built names, exactly like CapCut. The cache dir and filename scheme
  (`<Library>/.iphonems/mssdk/<region>/`, filename = `<prefix>`+SHA1(logical_name)) are therefore
  inferred as unchanged, not re-observed.
- **No XXTEA in this binary.** The XXTEA `DELTA 0x9E3779B9` (and the masks `0x61C88646` / `0xC3910C8C` /
  `0xB54CDA56`) → 0 byte-matches in either endianness. The earlier reading (delta "injected by a runtime
  opaque-predicate", so absence is "confirmatory") is now rejected: combined with the real files not being
  ÷4, the absence shows the `.mss/.msp/.msf3` cache is **not XXTEA** at all. See corrected docs/07.
- All AES/MD5 primitives that are string-visible belong to app media/crypto layers (`bda_AES128*`,
  `ieslive_AES*`, `ttkci_aes192CBC*`, TTNet/QUIC `aes_base_*`, effect `aes_boost`) — none is the mssdk
  cache codec, which is the Rust core reached only by call-graph from the settings parser.

**Verdict: SAME reader family as docs/07.** Nothing in this image indicates a newer on-disk container:
- `.msfs_` → AES-256-ECB, key = ASCII of MD5hex(logical_name), `[u64 len][u64 ts_ms][ct]` → `[u32 rawlen][zlib]`.
- `.mss_`/`.msp_`/`.msf3_` → a length-preserving, name-keyed **stream cipher** (key = `MD5(logical_name)`;
  inner plaintext `[u32 rawlen][zlib]`, same as `.msfs_`). The exact keystream is OPEN; **XXTEA is
  disproven** (files not ÷4; no delta in the binary). See corrected docs/07.
- No new framing, magic, or scheme suffix is present to document.

**Open item (unchanged):** this build does **not** resolve the docs/07 "anomalous container framing" for
the specific captured CapCut `.mss`/`.msp` blobs (non-multiple-of-4 lengths). No newer on-disk container
format was found here that would explain it; it remains most likely a capture/provenance artifact of
those specific bytes rather than a crypto or format gap.

---

## CONFIRMED vs OPEN

**CONFIRMED (static, this image)**
- Endpoints `/ms/get_seed` + `/ri/report` present as CFStrings in a signed-path list; `mssdk_config` +
  `mssdk_api_pre_path_list` present.
- `sub_1D4840AC` = mssdk settings parser; `sub_1D48F75C` = `mssdk_config` request-interception policy
  (keys enumerated above).
- metasec header surface (`x-metasec-*`, `metaSecLicense`) and its TTNet/TSPK interceptor call sites.
- **No Navi VM *literals*** statically (symbols/magic/two-stage negative) — ⚠ the VM is nonetheless present and running at runtime (§5); the engine is LCG-obfuscated.
- **No metasec native/bytecode module loader.**
- Cache/control-plane strings are runtime-built; cipher constants are not stored as data.

**OPEN / inferred (not re-confirmable statically; carried from docs/05-07 + CapCut runtime dump)**
- Exact runtime endpoint strings `/ms/dyn/check`, `/ms/dyn/task`, `/ri/report_ext` and the host roster.
- Exact addresses of the Rust task-fetch, download, and cache-reader/stream-cipher functions (reachable only by
  call-graph; not located, to respect the no-emulation / effort bounds).
- Pull cadences/intervals.
- The docs/07 anomalous-framing item stays open.

(No PII, endpoint byte-dumps, host templates, or container byte structures beyond what prior docs already
published. Addresses only.)

---

## 5. LIVE-CONFIRMED (on-device tap + cache dump) — corrects §2 and §3

The static conclusions in §2/§3 ("no module delivery", "no Navi VM") were a **static-visibility** result
only. An in-process ObjC tap (ElleKit tweak, pure swizzling of `-[TTNetworkManagerChromium apiHttpInterceptor:]`
+ `NSURL`) on the live app (iPhone 16,2 / iOS 17.2 / TikTok 48.0.0) plus a dump of the on-disk cache
**prove that TikTok does run Navi and does pull modules** — the engine is simply LCG-obfuscated (no literals).

**Hosts (live):** `mssdk-va.tiktokv.com`, `mssdk-ru.tiktokv.com`.

**Endpoints (live, full params; device/app IDs redacted):**
```
GET https://mssdk-va.tiktokv.com/ms/dyn/task        ← task/module delivery
GET https://mssdk-va.tiktokv.com/ms/get_seed        ← bootstrap
    https://mssdk-{va,ru}.tiktokv.com/ri/report     ← risk report
  ?lc_id=466012054&platform=iOS&device_platform=ios
   &sdk_ver=v05.03.03-alpha.1-ov-iOS&sdk_ver_code=84083489
   &app_ver=48.0.0&version_code=480032
   &aid=<app>&sdkid=&subaid=&iid=<install>&did=<device>&bd_did=
   &client_type=inhouse&region_type=ov&mode=2
```

**Navi modules present on device** (dumped + decoded, see `docs/15`), under
`Library/.iphonems/`:
- `oecsec/.tts/tasks/1/{.m,.t}` = **`oec_dyn_sign`** (request signer; `.t` names it + header `X-TTS-CSID`).
- `mssdk/ov/.dy/tasks/229/{.m,.t}` = **`dy_229`** (ARX-160 digest).
- `mssdk/ov/.dy/tasks/548/{.m,.t}` = **`dy_548`** (digest helper; `.t` names `/ri/report`).
`.m` = protobuf envelope → plaintext `voice_plugin.plugin` bytecode + ASCII-hex MD5 integrity;
`.t` = protobuf task descriptor (name/endpoint/version/token). The signer + dy_229 are reversed and
byte-exact reimplemented (`docs/17`, `docs/19`, `tools/signing/`, `tools/navi/navi_vm.py`).

**So §2/§3 corrected:** modules ARE delivered (Navi bytecode + data/config, not native dylibs), from
`/ms/dyn/task` on the hosts above. What is NOT yet captured: the **signed headers** (X-Argus/Gorgon/…)
on these requests and the actual module `.m` download/replay — see [21 — open items](21-open-items.md).
