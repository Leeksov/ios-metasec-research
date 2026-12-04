# Device fingerprint & behavioral-captcha sensors

> **Source binary:** Dreamina (`DreaminaOversea`, v2.2.1; IDA DB `ea54f4589cb3`, image base `0x104000000`).
> All `sub_…` addresses below are from this build. See [docs index · source binaries](README.md).

Two monolithic ObjC collectors (opaque-predicate obfuscated, register-indirect msgSend):
- `sub_104FEF2C8` — device/app/OS: `sysctlbyname("hw.machine"/"hw.physicalcpu"/"hw.l2cachesize")`,
  UIDevice/UIScreen/NSBundle, NSLocale.
- `sub_104FF6480` — runtime status: wifi, mic (`AVAudioSession.recordPermission`), camera
  (`AVCaptureDevice`), airplane, volume, app fg/bg.
- Radio type: `+[MS_NetworkReachability ms_currentReachabilityString]` (`0x104eb60cc`) maps
  `CTRadioAccessTechnology*`. MAC/IP: `getifaddrs` over `en0` (`sub_104F6F998`, `sub_104FC3BD8`).

## Identifiers
`did`/`iid`/`secdeviceid` are **server-issued, cached in the SDK KV store** (not inline crypto).
`sdi`/`sdi_v2` = local "secure device id" slots: getter `sub_104FD8A74`, setter `sub_104FD89A8`,
store open-by-key `sub_104FAEC70`. Generation of `sdi_v2` happens in the setter's callers; IDFV/IDFA/IOKit
feed it via dynamic msgSend (no static xref).

## Behavioral captcha (`msmodel_captcha.*`)
motion {acc,gyro,euler} serialized by `sub_104FCD168`; touch/`digitizer*`, text_edit, app/wifi/mic/
camera/fly_mode/volume. Flushed by **SaveSensorData** `sub_104FCCF08` → writer `sub_104FAE488`
→ `.msfs_` cache (see cache-format.md). Record = `[u64 len][u64 ts_ms][payload]`, payload AES-256-ECB.
