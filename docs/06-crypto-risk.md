# Crypto & risk engine

> The bytecode VM that risk tasks run on has its own section: **[Navi VM](navi-vm/README.md)**.

## Crypto
- Key hash core `sub_104F3CF7C` → `sub_104EB929C` = **MD5** (seeds MD5 init A=67452301/B=efcdab89/
  C=98badcfe/D=10325476 via `xmmword_10A8B9A40` + `0x1032547698BADCFE`).
- `SettingsEncrypt` wrapper `sub_104F2AF24`, `PBStringEncrypt` wrapper `sub_104F88818`. The cache
  cipher key = MD5(scheme name): the hardcoded obf const in `sub_104F2AF24` decodes (cipher cB) to the
  ASCII **"SettingsEncrypt"**; `.msp` analogously "PBStringEncrypt".
- Cache cipher (`.mss`/`.msp`) = a **custom additive stream cipher with AEAD auth**, key = raw `MD5(scheme_name)`:
  `sub_104F40818` → `sub_10501B128` → `sub_10501B1E4` → keystream monolith `sub_105F1F4A8` (NOT AES/RC4/ChaCha;
  the `BR X5` is dead code). Plaintext not yet recovered — see [07 — cache format](07-cache-format.md).
- Self-contained AES: block `sub_10584B470`/`sub_10584B6BC`, S-box `0x10a8fee58`; one-shot `sub_10584BC90`.
  Second AES (TTNet/Gorgon) `sub_104B0AC8C`, S-box `0x10a88d958`.
- RNG: `/dev/urandom` reader `sub_10501A528` (path deobf by LCG seed 0xDEADBEEF) → 16-byte key/nonce.
- Keychain/KV secret names: `msat_key_key_local`/`msat_token_key_local`/… (`sub_104F4478C`, record magic
  850045863); risk keys `rdk2_ms`/`rtk2_ms`/`rsk2_ms` (`sub_104F913B4`). `ur.qazwsxedc` (`sub_104FA4C98`)
  is a storage tag whose read `call_once`-bootstraps `InitMSRiskDetectModule`.
- Hardcoded material: base64 `h63QSdBCiT/z0WU6rdQv6Q` (=16 bytes, runtime-decrypted key/salt candidate).
- App Attest / DeviceCheck: `generateKeyWithCompletionHandler:`/`attestKey:…`; kill-switch `attest.off`
  read in `sub_104EF1884`.

## Risk engine
`InitMSRiskDetectModule sub_104FA6CC8` → register (cap 10000) → walk detector list (`sub_104FA4F9C`).
Category/event builder `sub_104F63088` (cases: `risk_inspect`/`content_processing`/`model_distribution`/
`safetyNet`). `DoReportRiskInfo sub_104FA68E0`; report field assembler `sub_1050066F0`. Report host built
from `https://%s%s.%s` over `i.isnssdk.com`, gated by `mssdk_setting`/`schedule_report_interval`/autoReport.

## Risk → Navi hand-off
A downloaded metasec task is executed by instantiating a Navi engine: driver `sub_104FEDE2C` (tag
`METASEC`) ← `RegisterTask sub_104F5CCE8`; engine create `sub_109DC85A0`, program register
`sub_109DCAB04`. Full VM spec, container format and tooling: **[Navi VM](navi-vm/README.md)**.
