# Control-plane, network & request signing

> **Source binary:** `sub_…` addresses are Dreamina (`ea54f4589cb3`, base `0x104000000`); runtime
> endpoint/host strings were cross-checked on CapCut (v20.4.0) and TikTok (v47.9.0) live dumps.
> See [docs index · source binaries](README.md).

## Endpoints
- Hosts: `i.isnssdk.com` (region 0) / `mon.byteoversea.com` (overseas, region 1); selector `sub_104F63A74`.
- URL template `https://%s%s.%s` with region infix `va`/`sg` — builder `sub_104FEBCA4`.
- `POST /ms/dyn/check` (action `ping`) — `sub_104F623E4`, 3 retries, exp backoff 500ms×2 (`sub_104F6B554`).

## Flow
1. Cache dir bootstrap `<Library>/.iphonems/mssdk/ov/` (`sub_104F6A688`→`sub_104F69C94`, mkdir 0755).
2. Load dyn state (`dyn_seed`/`dyn_version`/`dyn_last_update_time`) — `sub_104F932D4`.
3. **Seed pull every 1h** (`seed_pull_interval`) `sub_104F93E88`→`sub_104F93988`→`/ms/dyn/check`.
4. Parse response: `config_id`/`ttl`/`seed_count`/`seeds[]` — `sub_104F6ADA8`.
5. Persist: `dyn_seed`/`dyn_deviceid`/`dyn_version` — `sub_104F934D0`.
6. **Task pull every 12h** (`task_pull_interval`) `sub_104F5FC4C`; tasks → `.dy/tasks`, `RegisterTask sub_104F5CCE8`.
7. **Settings pull every 2h** (`mssdk_setting`, floors ≥180000ms) `sub_104FCF5EC`; `setting_version` for deltas.

Cache filename = `<prefix>` + SHA1(logical_name) (`sub_104F3D15C`). Reader `sub_104FD8B50`.

## Request signing
mssdk does NOT compute Gorgon itself (no gorgon/argus strings in its Rust table). Both senders
(`sub_104F6BDBC` binary POST, `sub_104F6D4B8` download) resolve `NSClassFromString("TTNetworkManager")`
(embedded `TTNetworkManagerChromium 4.2.243.21-tiktok`) and call with **`needCommonParams:1`** — that
flag triggers common-params + X-Gorgon/X-Argus/X-Ladon/x-tt-* injection inside TTNet
(`-[TTNetworkManagerChromium pickCommonParams:commonParamLevel:]` 0x10556bee8, `apiHttpInterceptor:`).
Fallback path (TTNet absent) = raw `NSURLSession` → **unsigned**. mssdk itself sets only
`sdk_aid`/`Content-Type: application/octet-stream`/`Accept`/`Connection`/`x-tt-request-tag`
(header dict `sub_104F6B9E8`).

`http_reqsign`/`secdeviceid`/`model_distribution` are **Heimdallr APM metric category names**, not endpoints.

## Confirmed at runtime (CapCut, live frida dump)
The on-device dump (`tools/ondevice/frida_metasec_dump.py`) confirms the control-plane endpoints as
runtime-built strings: **`/ms/get_seed`** (bootstrap), **`/ms/dyn/check`**, **`/ms/dyn/task`**,
**`/ri/report`** (+`/ri/report_ext`). Host roster (region/brand variants):
`mssdk-sg.byteoversea.com`, `mssdk-sg.capcutapi.com`, `mssdk-sg-bu.byteintlapi.com`,
`mssdk-va.byteoversea.com`, `mssdk-va.capcutapi.com`, `mssdk-v2-boot.capcutapi.com`,
`mssdk.capcutapi-us.com`, `mssdk-sg.tiktok.com`. Request tag seen live:
`module_check: reqInter;1;sandbox;x-metasec-mssdk-used`. Full list: `data/decoded-strings/capcut_runtime_strings.txt`.
