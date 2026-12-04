# TikTok (MusicallyCore) — detection logic

Target: statically-linked `MusicallyCore` (TikTok **v47.9.0**, DB `a1577261aa50`), 607 MB `__text`, Rust core + ObjC + Swift,
`__rust` calling convention. Image > 64 MiB → emulation unavailable, pure static. Read-only.

## TL;DR — what this binary actually exposes

The **ByteDance metasec/mssdk risk-detect internals are NOT in plaintext here.** Every metasec-internal
needle searched returns **zero** literal matches: `InitMSRiskDetectModule`, `MSRiskDetect`,
`DoReportRiskInfo`, `risk_inspect`, `env_root`, `env_hook`, `PT_DENY_ATTACH`, `P_TRACED`, `cs_ops`,
`task_get_exception_ports`, `MSHookFunction`, `DYLD_INSERT_LIBRARIES`, `embedded.mobileprovision`,
`SignerIdentity`. This is consistent with the encrypted `.mss/.msp/.msf3` blobs (a name-keyed stream cipher; the commit-`057ae7a` "XXTEA" label is disproven, see docs/07):
the metasec detectors ship as encrypted data, decrypted at runtime, so the Dreamina-style plaintext
descriptor table / `DoReportRiskInfo` sink from `docs/03` has **no plaintext analogue** in this binary.

The detection logic that IS visible in cleartext belongs to two embedded third-party SDKs:

1. **PayPal `PPRiskMagnes`** (Swift, module `12PPRiskMagnes`) — a fraud/risk device-fingerprint SDK with a
   `CoreDataCollector.RootAccessChecker`. This is the fully-reversible jailbreak detector + report path.
2. An **IAP App Store receipt validator** (ObjC, PIPO/`RMStore`-style) that runs its own classic-jailbreak
   scan from a `__const` string-pointer table before validating the receipt.

Everything in categories 3/4/5 (anti-debug, anti-tamper, injection) is absent from cleartext and is
presumed to live inside the encrypted metasec payload.

---

## Category 1 — Jailbreak (CONFIRMED, PPRiskMagnes RootAccessChecker)

### Function map
| Func | Role | Primitive |
|---|---|---|
| `sub_178A6AB8` | **Main JB scanner** (`CoreDataCollector…RootAccessChecker`), result cached in a Swift static (`byte_353AABD0` guard, `qword_353AABD8/E0` cached verdict) | 5-category loop driven by selector byte `byte_353A9880[v3+40]`, `v3`=0..4 |
| `sub_178A6670` | sub-check: **URL-scheme probe** | `UIApplication.canOpenURL:` over 6 schemes at `stru_353A97C8` (`cydia://` @`0x353a97c8`, `sileo://` @`0x353a97d8`, +4) |
| `sub_178A6810` | sub-check: **sandbox-escape write test** | writes a UUID-named file containing `"IsJailBroken"` via `write(toFile:atomically:encoding:)` to 3 paths at `stru_353A9850`, then `removeItemAtPath:error:`; returns 1 if the write/remove outside the sandbox succeeds |
| `sub_178A3C14` | **CoreDataCollector** — turns results into report fields (see report path) | `PPRiskMagnes` |
| `sub_5200790` | auxiliary standalone Cydia probe (no callers; likely another SDK) | ORs two `fileExistsAtPath:`; one confirmed = `/Applications/Cydia.app` (`0x277c03a0`) |

### `sub_178A6AB8` dispatch (per selector byte, verbatim structure)
- `v5 == 0`: `fileExistsAtPath:` over table at `stru_353A9320` (count `qword_353A9310`) — path-existence probes.
- `v5 == 1`: `sub_178A6670()` — URL-scheme `canOpenURL:` probe.
- `v5 == 2`: `sub_178A6810()` — sandbox write/delete test.
- `v5 == 3`: a hard-coded chain of **9** `isReadableFileAtPath:` checks (`stru_353A98D8 … stru_353A9958`).
- `else`: loop of **8** `destinationOfSymbolicLinkAtPath:error:` checks (`stru_353A9990`) — suspicious symlinks.

Any hit jumps to `LABEL_39`, which writes the shared Swift verdict (`qword_353AABD8`) and the function
returns a cached 2-word result on subsequent calls.

### Magnes JB needle corpus (the `0x353A9xxx` cluster — xref'd by `sub_178A6AB8`)
`isReadableFileAtPath:` set: `/etc/apt` (`0x353a98d8`), `/bin/bash` (`0x353a98f8`), `/usr/sbin/sshd`
(`0x353a9908`), `/usr/bin/ssh` (`0x353a9918`), `/bin/sh` (`0x353a9490`), `/usr/libexec` (`0x353a99f0`).
URL schemes: `cydia://`, `sileo://`. (Rootless `/var/jb`, `/private/preboot` — **no** matches; this corpus
is classic-paths only.)

### How a JB result becomes a report field — `sub_178A3C14` (CONFIRMED report path)
`sub_178A3C14` is `PPRiskMagnes CoreDataCollector`. It builds the `coreData` dictionary (ivar
`OBJC_IVAR_$__TtC12PPRiskMagnes17CoreDataCollector.coreData`), each field gated by a server-controlled bit
in `MagnesConfiguration.configFlags`. The jailbreak scanner feeds two of those fields:

```
if ( *(_BYTE *)(v10 + 46) == 1 ) {            // configFlags bit -> "is_rooted"
    v73 = sub_178A6AB8();                       // run JB scanner
    ...
    v33 = j__...8containsySbqd__...(v71);        // verdict String .contains("1")  -> Bool
    v35 = sub_178A4B90(0x65746F6F725F7369, 0xE900000000000064, ...);  // key = "is_rooted"
}
if ( *(_BYTE *)(v10 + 94) == 1 ) {            // another configFlags bit
    v77 = sub_178A6AB8();                       // same scanner, raw evidence String stored verbatim
    v40 = sub_178A4B90(26226, ...);             // short 2-char evidence key
}
```

Sibling fields collected by the same method (same `configFlags` → `coreData` pattern) include
`os_type`, `device_model` (`sub_178A11C0`), `device_name` (`UIDevice.name`), `os_version`
(`UIDevice.systemVersion`), an `is_emulator` Bool (hard-coded `0`), `canSendMail`, `canSendText`.
`coreData` is then serialized and POSTed by `MagnesNetworkManager` / `MagnesNetworkManagerProtocol`
(keys `magnesCoreData`, `magnesCoreAndDynamicData`, `magnesDynamicData`, `magnesFullData`). This is the
TikTok analogue of Dreamina's `DoReportRiskInfo` category-builder: **detector → `coreData["is_rooted"]`
Bool + raw-evidence string → Magnes network beacon**, with each field toggled by a remote `configFlags` bit.

`sub_178A3C14` caller: `sub_178A7C10`.

---

## Category 2 — Sideloading / cert origin (PARTIAL — receipt validation CONFIRMED, provisioning absent)

**Confirmed present:** an App Store **receipt validation** path with its own jailbreak gate.
- Selectors: `isJailbrokenWithSkipAdvancedJailbreakValidation:` (`0x2a063088`),
  `receiptValidationURL:appsFlyerUID:appsFlyerDevKey:isSandbox:transactionId:skipAdvancedJailbreakValidation:`
  (`0x2a05fc42`), `binaryImagesLogStrWithMustIncludeImagesNames:includePossibleJailbreakImage:` (`0x29f6796b`),
  `setSkipAdvancedJailbreakValidation:`.
- `isSandbox` + `sandboxReceipt` (`0x28375edd`) ⇒ TestFlight/sandbox-receipt awareness.
- `pipoVerifySDKSafetyNet` (`0x29bd5d80`, consumer `sub_20C6F33C`) — IAP SDK integrity hook.

**Classic-JB `__const` corpus** consumed by the receipt validator (static string-pointer tables at
`0x2da8bb60`/`0x2da8bbb0` in `__const`, distinct from the Magnes `0x353A9` set):
`/Applications/WinterBoard.app`, `/Applications/SBSettings.app`, `/Applications/blackra1n.app`,
`/Applications/FakeCarrier.app`, `/Applications/RockApp.app`, `/Applications/Icy.app`,
`/Applications/MxTube.app`, `/usr/share/jailbreak/injectme.plist`, `/usr/lib/libjailbreak.dylib`,
`/jb/jailbreakd.plist`, `/jb/libjailbreak.dylib`, `/usr/libexec/sftp-server`, `/usr/libexec/ssh-keysign`,
`/usr/libexec/cydia/firmware.sh`, `/System/Library/LaunchDaemons/com.ikey.bbot.plist`,
`/System/Library/LaunchDaemons/com.saurik.Cydia.Startup.plist`, `/private/var/stash`,
`/private/var/mobile/Library/SBSettings/Themes`, `/Library/MobileSubstrate/MobileSubstrate.dylib`,
`/Library/MobileSubstrate/CydiaSubstrate.dylib`, DynamicLibraries `LiveClock.plist` / `Veency.plist`,
`/etc/apt/sources.list.d/{electra,sileo}…`, `/etc/apt/undecimus/undecimus.list`,
`/var/lib/dpkg/info/mobilesubstrate.md5sums`. `/usr/sbin/frida-server` (`0x28425fd0`) and `ttpad_027042`
(`0x29ad92d7`) also sit in this orphan-string region.

**NOT found (cleartext):** `embedded.mobileprovision` (0 matches as a token; bare `mobileprovision`
`0x28336de5` is orphan), `SignerIdentity` (0), enterprise/ad-hoc provisioning strings, team-id/bundle-id
origin checks. ⇒ No evidence of plaintext provisioning-profile / signer-identity inspection; if metasec
does it, it is inside the encrypted blob.

---

## Category 3 — Anti-debug (OPEN — no plaintext detector)

- `ptrace` is **not imported** (0 imports). No `PT_DENY_ATTACH`, no `P_TRACED`, no `getppid`,
  no `task_get_exception_ports`, no `isatty` detector string.
- `sysctl` IS imported (`0x368ed6a8`) and called indirectly via `_sysctl_ptr` from ~7 `__text` sites
  (e.g. `0x1cac8384`→`LDR W1,[X20]` reads a field right after the call). None carry a `KERN_PROC`/`P_TRACED`
  plaintext anchor, so these are indistinguishable from benign `sysctl` (hw/vm stats) use at the static level.

No cleartext `P_TRACED`/`PT_DENY_ATTACH` anti-debug in this binary → presumed inside encrypted metasec.

## Category 4 — Anti-tamper / integrity (OPEN — no plaintext detector)

No `cs_ops`, no self-hash/Mach-O-walk strings, no `_dyld_image` hashing anchors in cleartext. `dyld` tokens
present are unrelated: `DYLD_FRAMEWORK_PATH` (`0x28346cc0`), `VM_MEMORY_DYLD_MALLOC`, `dyld_v1`. The
Dreamina "dyld notifier integrity / `dyld_debugger_notification` first-insn == `RET`" check (`docs/03` #4)
has **no plaintext counterpart** here. Presumed inside encrypted metasec.

## Category 5 — Injection / hooking (OPEN — no plaintext detector; fishhook is ByteDance's own)

- `DYLD_INSERT_LIBRARIES` — **0 matches**. `MSHookFunction` — 0. frida port `27042`/`REPL`/`gum` — no
  detector hits (`gum` only matches unrelated `GMSSDK…`; `27042` only `ttpad_027042`).
  `/usr/sbin/frida-server` exists only as an orphan string in the classic-JB corpus (category 2 list),
  not wired to a detector here.
- The large `fishhook` string set (`bdfishhook_*`, `AWEFishhookInitTask`, `fishhook_opt_symbol_offset_cache_*`,
  `fishhook_block_framework_list`, `hmd_fishhook_*`) is **ByteDance's own fishhook rebinding framework**
  (APM/Heimdallr instrumentation, `+[AWEFishhookInitTask execute]`), i.e. a hooking *engine the app uses*,
  not an anti-injection *detector*. No `__got`-tamper verification is exposed in cleartext.

Injection detection, if present, is inside the encrypted metasec payload.

---

## CONFIRMED vs OPEN
- **CONFIRMED:** Jailbreak detector `sub_178A6AB8` (path-exist / readable / URL-scheme `sub_178A6670` /
  sandbox-write `sub_178A6810` / symlink), its needle corpus, and the report path through
  `sub_178A3C14` → `coreData["is_rooted"]` + evidence string → `MagnesNetworkManager`, all gated by
  remote `MagnesConfiguration.configFlags` bits. Auxiliary Cydia probe `sub_5200790`.
  App Store **receipt validation** with its own classic-JB `__const` corpus + `skipAdvancedJailbreakValidation`
  + `sandboxReceipt` awareness.
- **OPEN (not in cleartext → presumed in the stream-cipher-encrypted `.mss/.msp/.msf3` metasec; XXTEA disproven, see docs/07):** anti-debug
  (`ptrace`/`P_TRACED`/`PT_DENY_ATTACH`), anti-tamper (`cs_ops`/self-hash/dyld-notifier integrity),
  injection detection (`DYLD_INSERT_LIBRARIES`/`MSHookFunction`/frida artifacts), and
  provisioning-profile / signer-identity / `embedded.mobileprovision` inspection.

## Difference vs Dreamina (docs/03)
Dreamina exposed the metasec detectors in plaintext (`__const` descriptor table @`0x10c949630`,
`sub_104FA4F9C` dispatch, OR-sink `sub_104FA7394` → categorizer → `DoReportRiskInfo`, rootless-aware
`/var/jb` corpus, dyld-notifier integrity). In MusicallyCore the metasec detectors are **encrypted**, so
no such table/sink is reachable statically; the only cleartext detection is third-party SDK jailbreak
scanning (PayPal Magnes + IAP receipt validator), classic-paths-only (no rootless `/var/jb` corpus),
reporting via Magnes `coreData` rather than `DoReportRiskInfo`.
