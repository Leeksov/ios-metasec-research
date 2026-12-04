# Architecture

**metasec / mssdk** (`libmetasec_ov`) is ByteDance's in-house mobile security SDK, statically
linked into the TikTok / CapCut / Dreamina / Hypic / Lemon8 family. It is a **Rust core** that
bridges into Objective-C/C for OS data, with its own obfuscation, crypto, encrypted cache, and an
embedded bytecode VM (**Navi**) for server-pushed logic. Request signing is delegated to the
embedded `TTNetworkManagerChromium`.

## Component map

```mermaid
flowchart TB
  app["Host app (Dreamina / CapCut / TikTok / Hypic)"]
  subgraph ms["metasec / mssdk (libmetasec_ov, Rust core)"]
    det["Detection<br/>jailbreak · anti-debug"]
    fp["Device fingerprint<br/>hw · ids · carrier"]
    cap["Behavioral captcha<br/>motion · touch · text"]
    risk["Risk engine<br/>InitMSRiskDetectModule"]
    navi["Navi VM<br/>runs server programs"]
    cache[("Encrypted cache<br/>Library/.iphonems/mssdk/ov")]
    cp["Control-plane<br/>seed/task/settings pull"]
    crypto["Crypto<br/>MD5 keygen · AES · string deobf"]
  end
  tt["TTNetworkManagerChromium<br/>(embedded)"]
  hmd["Heimdallr / HMD<br/>(separate APM SDK)"]
  be["ByteDance backends<br/>i.isnssdk.com · mon.byteoversea.com · zebra"]

  app --> ms
  det --> risk
  fp --> risk
  cap --> risk
  risk --> cp
  cp <--> cache
  cp -->|needCommonParams:1| tt
  navi --> risk
  cp -->|seeds/tasks| navi
  crypto -.-> cache
  crypto -.-> det
  tt -->|X-Gorgon/Argus/Ladon/Khronos| be
  cp --> be
  risk --> hmd
```

## Detection → report flow

```mermaid
flowchart LR
  c1["P_TRACED (sysctl)"] --> agg
  c2["isatty"] --> agg
  c3["process scan"] --> agg
  c4["dyld-notifier integrity"] --> agg
  c5["/Applications JB apps"] --> sink
  c6["LaunchDaemons scan"] --> sink
  agg["anti-debug aggregator<br/>sub_104EEC08C (OR)"] --> sink
  sink["verdict sink<br/>sub_104FA7394"] --> cat["categorizer<br/>sub_104F63088<br/>risk_inspect / safetyNet"]
  cat --> rep["report builder<br/>sub_104FEF2C8<br/>env_root / env_hook"]
  rep --> post["DoReportRiskInfo<br/>sub_104FA68E0"]
  post --> be["i.isnssdk.com"]
```

## Cache / control-plane pipeline

```mermaid
sequenceDiagram
  participant SDK as mssdk core
  participant FS as Library/.iphonems/mssdk/ov
  participant SRV as /ms/dyn/check (ping)
  SDK->>FS: load dyn_seed / dyn_version
  loop every 1h (seed_pull_interval)
    SDK->>SRV: POST ping (signed via TTNet)
    SRV-->>SDK: config_id, ttl, seed_count, seeds[]
    SDK->>FS: persist dyn_seed / dyn_deviceid / dyn_version
  end
  loop every 12h (task_pull_interval)
    SDK->>SRV: pull tasks
    SRV-->>SDK: tasks -> .dy/tasks (RegisterTask)
    SDK->>SDK: execute task in Navi VM
  end
  loop every 2h
    SDK->>SRV: pull mssdk_setting (setting_version delta)
    SRV-->>FS: .mss_ = SHA1(name)
  end
```

Filenames = `<prefix>` + **SHA1(logical_name)**; key is derived from the **logical name** — `.msfs_` =
AES-256-ECB with MD5**hex**(name) (decrypted); `.mss_/.msp_/.msf3_` = a name-keyed **stream cipher**
(key = raw MD5(name), **XXTEA disproven**, keystream still open). See [07 — Cache format](07-cache-format.md).

> TikTok specifics (live-confirmed hosts/endpoints, the 3 Navi modules `oec_dyn_sign`/`dy_229`/`dy_548`,
> and what remains open) are in [13 §5](13-tiktok-control-plane.md), [15](15-tiktok-navi-modules.md) and
> [21 — open items](21-open-items.md).
