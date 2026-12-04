# TikTok (MusicallyCore) — fingerprint / device-risk collection

DB `MusicallyCore` (TikTok **v47.9.0**, hash `a1577261aa50`). 607 MB `__text`, Rust core (`__rust` conv) + ObjC.
Pure static (>64 MiB → no emulation, no concrete runs). Read-only.

This build differs from the apps in `04-sensor-fingerprint.md`: the plaintext logical names
`secdeviceid`, `sdi_v2`, `SaveSensorData`, `.msfs_`, `iphonems`, `tt_msfs`, `3_ss` all give
**0 string hits** (string deobfuscation, see `02-string-deobfuscation.md`). The collector
surface here is organized as two cooperating layers:

1. **TSPK*** — the "PNS" (Privacy'N'Security) API-access monitor. A family of `TSPK…Of…Pipeline`
   ObjC classes that *stub/hook* sensitive OS APIs (by class via `stubbedClass`, or by C symbol via
   `stubbedCAPIs`) and route each access through `tspk_<category>_<selector>` handlers. All are
   `__rust` glue. This is the compliance/observation layer that also feeds collection.
2. **ByteDance native collectors** (`__rust`, `0x1C…`/`0x1D…` region) — `AFSystemInfo`,
   `MMMatrixDevUtil`, the raw `sysctl` readers, and the applog/mssdk identifier KV + signed-header
   packaging (`X-Argus`/`X-Gorgon`/`X-Khronos`/`X-Ladon`).

---

## CONFIRMED vs OPEN

CONFIRMED
- `mssdk_collect_mode_refactor` is a Swift **feature-flag key**, not a collector. Accessor
  `sub_1D50A32C` builds the Swift string (literal @ `0x27a63fb0`) and passes it to `sub_1C91A3AC`
  (settings lookup). It gates "collect mode", it does not itself gather fields.
- IDFV / IDFA / ATT collection hooks exist and are addressed (TSPK idfv/idfa pipelines).
- System/hardware facts collected via `sysctl("hw.machine")`, UIDevice, NSProcessInfo, NSFileManager,
  UIScreen, CTCarrier, NSLocale — all addressed below.
- mssdk signed-report headers `X-Argus`, `X-Gorgon`, `X-Khronos`, `X-Ladon`, plus `X-Tt-Dm-Status`,
  are present and registered.
- BDTuring captcha SDK present; `x-vc-bdturing-sdk-version` header registered (`0x27713600`).
- Identifier KV slots: `device_id`/`install_id` (server-issued, cached), `openudid`, `clientudid`,
  `cdid`, `device_token` — all present as applog/mssdk param keys.

OPEN / NOT CONFIRMED
- **`.msfs_` sensor-stream disk cache is NOT confirmed on this build.** `SaveSensorData`, `.msfs_`,
  `iphonems`, `tt_msfs`, `3_ss` = 0 string hits. A motion-collection category on `CMMotionManager`
  exists (ivar `singArray` / `motion_manager`, see below), so motion sampling happens, but no
  plaintext writer/filename for the `[u64 len][u64 ts][AES-256-ECB payload]` cache from
  `07-cache-format.md` was located. Either absent, or the names are deobfuscated at runtime.
- The local "secure device id" slot (`sdi`/`sdi_v2`/`secdeviceid` in the other build) has no string
  match; `device_id`/`install_id` here are server-issued and cached (consistent with `04`'s note).
- `AFSystemInfo getSystemInfo` returns a block wrapping Rust `sub_1C679280`; the full packed field
  set lives in the Rust core and was not fully enumerated statically.

---

## Collector function-address map

Feature-flag gate
| addr | symbol | role |
|------|--------|------|
| `0x1D50A32C` | `sub_1D50A32C` | Swift accessor → key string `mssdk_collect_mode_refactor` (@`0x27a63fb0`); calls `sub_1C91A3AC` (settings) |

Native hardware/model collectors (`__rust`, `0x1C`/`0x1D` metasec region)
| addr | symbol | collects |
|------|--------|----------|
| `0x1C73E2EC` | `sub_1C73E2EC` | returns literal `"hw.machine"` |
| `0x1D5118B8` | `sub_1D5118B8` | `sysctlbyname("hw.machine")` → model string → cache `qword_363BB4F8`; sim fallback env `SIMULATOR_MODEL_IDENTIFIER` |
| `0x1D78EB20` | `sub_1D78EB20` | same reader, cache `qword_363E1730` |
| `0x1D6AA9E0` | `+[AFSystemInfo machineModel]` | wraps the `hw.machine` reader |
| `0x1D6AAC1C` | `+[AFSystemInfo getSystemInfo]` | returns block over Rust `sub_1C679280` (packed system info) |
| `0x1D6AADA0` | `+[AFSystemInfo deviceScreenSize]` | `UIScreen.mainScreen.nativeBounds` w/h → NSNumber pair |
| — | `+[MMMatrixDevUtil platform]` (@str `0x2936343e`) | ByteDance "Matrix" device util, also reads `hw.machine` |

TSPK device-info pipeline (hooks `sysctlbyname` + Foundation/UIKit)
| addr | symbol | collects |
|------|--------|----------|
| `0x237C3F2C` | `+[TSPKDeviceInfoOfSysctlByNamePipeline preload]` | installs hook |
| `0x1CF3063C` | `+[TSPKDeviceInfoOfSysctlByNamePipeline stubbedCAPIs]` | declares hooked C symbol `sysctlbyname` |
| `0x237C4248` | `-[UIDevice tspk_device_info_model]` | device model |
| — | `-[UIDevice tspk_device_info_localizedModel/systemName/systemVersion/batteryLevel]` | OS/device strings, battery |
| `0x237C4458` | `+[UIDevice tspk_device_info_btd_isJailBroken]` | jailbreak flag |
| `0x237C2944` | `-[NSProcessInfo tspk_device_info_physicalMemory]` | total RAM |
| `0x237C25F4` | `-[NSFileManager tspk_device_info_attributesOfFileSystemForPath:error:]` | free/total disk |
| — | `-[NSFileManager tspk_device_info_attributesOfItemAtPath:error:]`, `-[NSURL …getResourceValue:forKey:error:]` | file/volume attrs |
| — | `-[UIScreen tspk_device_info_nativeScale/nativeBounds]` | screen scale + pixel bounds |

TSPK identifier pipelines
| addr | symbol | collects |
|------|--------|----------|
| `0x1E9E24C0` | `-[UIDevice tspk_idfv_identifierForVendor]` | IDFV |
| `0x1E9E2DD4` | `-[ASIdentifierManager tspk_idfa_advertisingIdentifier]` | IDFA |
| `0x237CB7E8` | `+[ATTrackingManager tspk_idfa_requestTrackingAuthorizationWithCompletionHandler:]` | ATT consent gate |

TSPK network / locale / motion pipelines
- `TSPKNetworkOfCTCarrierPipeline` → `tspk_network_carrierName / mobileCountryCode / mobileNetworkCode / isoCountryCode` (`CTCarrier`).
- `TSPKNetworkOfNSLocalePipeline` → `-[NSLocale countryCode]`.
- `TSPKMotionOfCMMotionManagerPipeline` + `TSPKMotionOfUIDevicePipeline` → wrap accelerometer / gyro /
  magnetometer / deviceMotion start/stop. A `CMMotionManager` category carries ivars `singArray`,
  `motion`, `motion_manager` (the in-memory motion sample buffer).

Orchestration / config
- `AWESecurityConfig`, `AWESecurityMessage`, `AWESecurityDelegate`, `AWESecurityDIImp`,
  `AWESecurityDIProtocol` — the app-facing security module that drives config and messaging.

---

## Field inventory by category

1. Device identifiers
   - IDFV (`identifierForVendor`), IDFA (`ASIdentifierManager.advertisingIdentifier`), ATT status.
   - `device_id`, `install_id` — **server-issued, cached** (registration response validates both;
     mismatch/invalid logging present). Related: `backup_device_id`, `retain_device_id`,
     `device_id_secret`, `safemode_cache_device_id`/`safemode_cache_install_id`, `device_id_created_at`.
   - `openudid` (`com.aweme.network.params.openudid`, ivars `OpenUDID_appUID`, `OpenUDID_createdTS`),
     `clientudid` (`f_applog_clientudid`), `cdid` (candidate device id; `ATSParamsComplianceCDIDImpl`,
     `setCdidCheckResult`, `TTKPluginCenterCDIDRequest…`), `device_token`.
   - Keychain-backed: `TikTokUserBasic.KeyChainService`, `TTKKeychainItemService`,
     `biometry_setup_install_id`; `ttinstall_ids.plist`. (metasec device-id slot not matched.)

2. Sensor fingerprint
   - Accelerometer / gyro / magnetometer / device-motion via `CMMotionManager` (TSPK motion pipeline);
     in-memory sample buffer `singArray` on a CMMotionManager category.
   - `.msfs_`/`SaveSensorData` disk cache: **not confirmed** on this build (0 string hits).

3. System / hardware facts
   - `hw.machine` (model), `hw.model`, `kern.boottime` (uptime); `kern.boottime` xrefs are in
     telemetry classes (`-[HMDInfo startTime]`, `-[TTEGKInfoCls startTime]`) not mssdk directly.
   - Total RAM (`NSProcessInfo.physicalMemory`), free/total disk (`NSFileManager`/`NSURL`),
     screen native scale + pixel bounds (`UIScreen`), battery level, system name/version,
     localizedModel, jailbreak flag (`btd_isJailBroken`).
   - Carrier: `carrierName`, `mobileCountryCode`, `mobileNetworkCode`, `isoCountryCode` (`CTCarrier`).
   - Locale/region: `NSLocale.countryCode`.

4. Collectors / pipeline
   - `mssdk_collect_mode_refactor` (Swift flag, `sub_1D50A32C`) + `mssdk_mode` / `mssdk_native` keys.
   - TSPK pipelines hook the APIs; `AFSystemInfo`/`MMMatrixDevUtil`/native `0x1C…` readers produce the
     raw values; Rust core (`sub_1C679280` behind `AFSystemInfo getSystemInfo`) packs them.
   - Packaged into the signed risk/seed request via headers **`X-Argus`** (`0x282c9a5e`),
     **`X-Gorgon`** (`0x282c9a44`), **`X-Khronos`** (`0x282c9a3a`), **`X-Ladon`** (`0x282c9a4d`),
     and **`X-Tt-Dm-Status`** (`0x28b65190`, device-management status `login={bool};ct={bool};rt={int}`).
     (See `08-request-signing.md` for the signer.)

5. captcha / bdturing
   - `TikTokSecurity.BDTuringSparkManager` (`0x27b1b420`) + full `BDTuring*` verify UI
     (picture / SMS / QA / slider web views).
   - Header `x-vc-bdturing-sdk-version` registered (`0x27713600`; cap form `0x2772e7b0`).

---

## Notes / verbatim

- `sub_1D50A32C` pseudocode stores tagged Swift string `0x8000000027A63F90` (→ `mssdk_collect_mode_refactor`)
  then `return sub_1C91A3AC(&v4);` — a settings-key getter, not a collector.
- machine-model reader (`sub_1D5118B8`): `v1 = sub_1C73E2EC();` (="hw.machine") →
  `sub_1C73E2C4(...)` / `sub_1C677EC0(...)` (sysctl) → `+[NSString stringWithUTF8String:]`;
  on empty result falls back to `objc_msgSend(getenv-wrapper, "SIMULATOR_MODEL_IDENTIFIER")`.
- `x-tt-dm-status` literal: `DM status string for x-tt-dm-status header (format: login={bool};ct={bool};rt={int})`.

No PII, no device values, and no proprietary byte dumps are recorded here — field names and function
addresses only.
