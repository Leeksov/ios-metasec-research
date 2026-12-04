# Crypto & risk engine

> **Source binary:** Dreamina (`DreaminaOversea`, v2.2.1; IDA DB `ea54f4589cb3`, base `0x104000000`)
> for all `sub_…` addresses, **except** the `/ri/report` RSA/tps section, which is Hypic
> (`547da731befa`, v10.3.0). See [docs index · source binaries](README.md).

> The bytecode VM that risk tasks run on has its own section: **[Navi VM](navi-vm/README.md)**.

## Crypto
- Key hash core `sub_104F3CF7C` → `sub_104EB929C` = **MD5** (seeds MD5 init A=67452301/B=efcdab89/
  C=98badcfe/D=10325476 via `xmmword_10A8B9A40` + `0x1032547698BADCFE`).
- `SettingsEncrypt` wrapper `sub_104F2AF24`, `PBStringEncrypt` wrapper `sub_104F88818`. The cache
  cipher key = MD5(scheme name): the hardcoded obf const in `sub_104F2AF24` decodes (cipher cB) to the
  ASCII **"SettingsEncrypt"**; `.msp` analogously "PBStringEncrypt".
- Cache cipher (`.mss`/`.msp`/`.msf3`) = a length-preserving, name-keyed **stream cipher**; exact
  keystream generator OPEN. **The earlier "standard XXTEA" conclusion is DISPROVEN** — real files are not
  ÷4 (138/330/328/858/219 B) so cannot be XXTEA output, and the TikTok core contains no XXTEA delta
  `0x9E3779B9` at all. Key = `MD5(logical_name)` (name-only). Inner plaintext = `[u32 rawlen][zlib]` (same
  as `.msfs`). New: the cipher is **NONCE-LESS** — the keystream for a name is byte-identical across both
  apps and across months (`sdi_v2` is 858 B/219 B yet shares one keystream), so keystream = `PRNG(MD5(name))`
  with no IV. Off-device cryptanalysis (1000+ combos: XXTEA, RC4, SM4, ChaCha20/Salsa20, AES-128/256 in all
  additive modes with every reasonable name→key/IV, LCG/xorshift, MD5/SHA chains & CTR) is **exhaustively
  negative** vs a 96-bit known-plaintext oracle; no custom/SM4 S-box exists (only stock AES ×3). Minimal
  remaining unknown = the `PRNG(16-byte key)→keystream` expansion, blocked statically (runtime-built names/
  path, 11 zlib + 3 AES copies) → dynamic capture needed. Oracle + generator verifier + decrypt scaffold:
  `tools/cache/mss_stream.py` (replaces `mss_xxtea.py`, retained only as the disproven artifact). See
  [07 — cache format](07-cache-format.md).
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

## Report encryption — Hypic `/ri/report` (tps hybrid)
The risk-report module ships an embedded **RSA-2048 public key**, itself stored AES-encrypted +
base64 (defence in depth). Load path `sub_105CBA9A0`: OTP-decode three `__const` consts →
AES key `"y1B9Q#2020072zzzz"` + IV `"072y1Bvz9Q3#20vz0"` (custom AES, T-tables `0x10c4e2388…`, NOT
CommonCrypto) + a 704-char base64 blob → `sub_105CB2D68` ("tps decrypt": b64-decode 704→528, AES) →
516-byte raw key `uint32 bitlen=0x800 ‖ 256B modulus ‖ 256B exp(=65537)` (ByteDance `bitlen‖N‖e` import
form, not DER). The key is fed as X2 to `sub_105CB3814` ("tps encrypt", `;`-separated hybrid output) and
stored at report-ctx `+0x190` → used to **encrypt the outgoing `/ri/report` body** (RSA-wraps the AES
session key). It is an outgoing-encryption key, not a response verifier. Extracted:
`data/decoded-strings/hypic_tps_rsa2048_pub.{pem,pkcs1.pem,blob.hex}` (validated `openssl rsa -pubin`).
