# ios-metasec-research

Reverse-engineering notes and tooling for **ByteDance's mobile security SDK** — internally
`mssdk` / **metasec** (native lib `libmetasec_ov`, statically linked on iOS). Authorized
interoperability / defensive research on the owner's own devices and apps.

## What metasec is

ByteDance's in-house device-risk / anti-fraud / anti-tamper SDK shipped across the TikTok /
CapCut / Dreamina / Hypic / Lemon8 family. It is a Rust core that bridges into Objective-C/C for
OS data, with its own string obfuscation, crypto, encrypted on-disk cache, and an embedded
bytecode VM (**Navi**) for server-pushed logic. Request signing is delegated to the embedded
`TTNetworkManagerChromium`.

```mermaid
flowchart TB
  app["Host app<br/>TikTok · CapCut · Dreamina · Hypic · MLBB"]
  subgraph ms["metasec / mssdk (libmetasec_ov, Rust core)"]
    det["Detection<br/>jailbreak · anti-debug · anti-tamper"]
    fp["Device fingerprint<br/>TSPK pipeline"]
    cap["Behavioral captcha<br/>BDTuring"]
    risk["Risk engine"]
    navi["Navi bytecode VM<br/>oec_dyn_sign · dy_229 · dy_548"]
    cache[("Encrypted cache<br/>.iphonems/mssdk/ov · oecsec")]
    cp["Control-plane"]
    crypto["Crypto · string deobf"]
  end
  tt["TTNetworkManagerChromium"]
  be["mssdk-va / mssdk-ru .tiktokv.com<br/>/ms/get_seed · /ms/dyn/task · /ri/report"]
  app --> ms
  det & fp & cap & navi --> risk
  risk --> cp
  cp <--> cache
  cp -->|"needCommonParams:1"| tt
  be -->|"/ms/dyn/task: Navi modules"| navi
  crypto -.-> cache & det
  tt -->|"X-Argus · X-Gorgon · X-Ladon · X-Khronos"| be
  cp --> be
```

> **TikTok live-confirmed** (on-device tap + cache dump): modules are pulled from
> `mssdk-{va,ru}.tiktokv.com/ms/dyn/task` as **Navi bytecode** (`oec_dyn_sign` signer,
> `dy_229`, `dy_548`) — the signer is byte-exact reimplemented. See
> [`docs/13` §5](docs/13-tiktok-control-plane.md) and [`docs/21` open items](docs/21-open-items.md).

Responsibilities, each written up under [`docs/`](docs/):

- **Request signing** — X-Gorgon / X-Argus / X-Ladon / X-Khronos / X-TTS-CSID (via embedded TTNet).
  On TikTok the signer is a **downloaded Navi program `oec_dyn_sign`** (SHA-256 ×2 → RC4 → whitening),
  byte-exact reimplemented in `tools/signing/` + `tools/navi/navi_vm.py`. MLBB's native X-Gorgon is in `xgorgon.py`.
- **Device fingerprint** — IDFV/IDFA, `sysctl hw.*`, sensors, via the **TSPK** sensitive-API pipeline.
- **Jailbreak / anti-debug / risk detection** — rootless-aware; on TikTok the visible surface is 3rd-party
  (PayPal `PPRiskMagnes` + App-Store receipt), metasec's own checks sit in the encrypted cache blobs.
- **Behavioral captcha** — `BDTuring` / `msmodel_captcha.*` motion/touch/text/sensor collection.
- **Dynamic programs** — server-pushed Navi bytecode: `oec_dyn_sign` (signer), `dy_229` (ARX-160 digest),
  `dy_548` (digest helper); `navi_pbc`/`igf` on MLBB. Interpreter: `tools/navi/navi_vm.py`.
- **Encrypted cache** — `Library/.iphonems/{mssdk/ov,oecsec}/`: `.msfs_` = AES-256-ECB (**decrypted**);
  `.mss_/.msp_/.msf3_/.css_/.ooo_` = a name-keyed **stream cipher** (**XXTEA disproven**; keystream open).

Neighboring components covered: **Navi** (the bytecode VM) and **Heimdallr/HMD** (ByteDance's
separate APM/crash SDK).

## Documentation

Start at [`docs/README.md`](docs/README.md). Reading order: architecture → string deobfuscation →
detection → fingerprint/sensors → control-plane & signing → crypto/risk → cache format →
[**Navi VM**](docs/navi-vm/README.md) (full spec + diagrams).

## Layout

```
docs/                 per-subsystem write-ups (numbered); 09–21 = TikTok; navi-vm/ (the VM); 21 = open items
tools/
  deobfuscator/       metasec string deobfuscator (0xDEADBEEF inline-XOR family)
  emulator/           Unicorn harness — parses DYLD chained fixups, runs routines off-device
  cache/              cache-blob decryptors: msfs_decrypt.py (done) + mss_stream.py (stream-cipher oracle/verifier)
  navi/               Navi container (ccf.py) + disassembler (navi_dis.py) + interpreter (navi_vm.py)
  signing/            xgorgon.py (MLBB) + oec_dyn_sign.{cpp,h} + dy_229.{cpp,h} (TikTok, byte-exact)
data/decoded-strings/ decrypted metasec string inventory + string->code map
samples/              gitignored: proprietary binaries, .ccf, device pulls, test blobs
```

Set `METASEC_BIN` to the decrypted `DreaminaOversea` Mach-O for the emulator;
`MS_BLOBS` to a dir of cache blobs.

## Not in git

Decrypted app binaries, IPAs, `.ccf`, device cache pulls, tweak builds, and any device PII (LAN
IPs, UUIDs, container paths). See [`.gitignore`](.gitignore). Keep this repo local/private.
