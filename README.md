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
  app["Host app"]
  subgraph ms["metasec / mssdk (libmetasec_ov)"]
    det["Detection<br/>jailbreak · anti-debug"]
    fp["Device fingerprint"]
    cap["Behavioral captcha"]
    risk["Risk engine"]
    navi["Navi VM"]
    cache[("Encrypted cache<br/>.iphonems/mssdk/ov")]
    cp["Control-plane<br/>seed/task/settings"]
    crypto["Crypto · string deobf"]
  end
  tt["TTNetworkManagerChromium"]
  be["ByteDance backends<br/>isnssdk · byteoversea · zebra"]
  app --> ms
  det & fp & cap & navi --> risk
  risk --> cp
  cp <--> cache
  cp -->|needCommonParams:1| tt
  cp -->|seeds/tasks| navi
  crypto -.-> cache & det
  tt -->|X-Gorgon/Argus/Ladon| be
  cp --> be
```

Responsibilities, each written up under [`docs/`](docs/):

- **Request signing** — X-Gorgon / X-Argus / X-Ladon / X-Khronos / X-Bogus (via embedded TTNet).
- **Device fingerprint** — `sysctl hw.*`, IOKit, IDFV/IDFA, `secdeviceid`/`sdi_v2`, `CTRadioAccessTechnology*`.
- **Jailbreak / anti-debug / risk detection** — rootless-aware, dyld-notifier integrity, `P_TRACED`.
- **Behavioral captcha** — `msmodel_captcha.*` motion/touch/text/sensor collection.
- **Dynamic programs** — server-pushed seeds/tasks executed in the **Navi** bytecode VM.
- **Encrypted cache** — `Library/.iphonems/mssdk/ov/` (`.msfs_/.msp_/.mss_/.msf3_`).

Neighboring components covered: **Navi** (the bytecode VM) and **Heimdallr/HMD** (ByteDance's
separate APM/crash SDK).

## Documentation

Start at [`docs/README.md`](docs/README.md). Reading order: architecture → string deobfuscation →
detection → fingerprint/sensors → control-plane & signing → crypto/risk → cache format →
[**Navi VM**](docs/navi-vm/README.md) (full spec + diagrams).

## Layout

```
docs/                 per-subsystem write-ups (numbered) + navi-vm/ (the VM, first-class)
tools/
  deobfuscator/       metasec string deobfuscator (0xDEADBEEF inline-XOR family)
  emulator/           Unicorn harness — parses DYLD chained fixups, runs routines off-device
  cache/              cache-blob decryptors (.msfs_ done)
  navi/               Navi container (ccf.py) + disassembler/ABI tooling
data/decoded-strings/ decrypted metasec string inventory + string->code map
samples/              gitignored: proprietary binaries, .ccf, device pulls, test blobs
```

Set `METASEC_BIN` to the decrypted `DreaminaOversea` Mach-O for the emulator;
`MS_BLOBS` to a dir of cache blobs.

## Not in git

Decrypted app binaries, IPAs, `.ccf`, device cache pulls, tweak builds, and any device PII (LAN
IPs, UUIDs, container paths). See [`.gitignore`](.gitignore). Keep this repo local/private.
