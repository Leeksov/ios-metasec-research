# Jailbreak detection & anti-debug

> **Source binary:** Dreamina (`DreaminaOversea`, v2.2.1; IDA DB `ea54f4589cb3`, image base `0x104000000`).
> All `sub_…` addresses below are from this build. See [docs index · source binaries](README.md).

Verdicts are OR-combined and funnel through one sink `sub_104FA7394` (flag byte hidden via a
heap-pointer trick) → categorizer `sub_104F63088` (`risk_inspect`/`safetyNet`) → report builder
`sub_104FEF2C8` (keys `env_root`/`env_hook`) → `DoReportRiskInfo`. Init: `InitMSRiskDetectModule`
`sub_104FA6CC8`; detectors live in a `__const` descriptor table at `0x10c949630`, invoked via
`sub_104FA4F9C`.

## Checks
| # | Check | Func | Primitive | Tests |
|---|---|---|---|---|
| 1 | P_TRACED | `sub_104EEA030` | `sysctl(KERN_PROC_PID)`, 648B kinfo_proc | `p_flag & P_TRACED (0x800)`; CFG-flattened |
| 2 | TTY | `sub_104EEA5F0` | `isatty(1)` | interactive console |
| 3 | process scan | `sub_104EEA610` | `sysctl KERN_PROC_ALL` + proc-info | tracer/agent present; returns -1/0/1 (query-fail distinguished) |
| 4 | dyld notifier integrity | `sub_104EEA7D0` | parse dyld Mach-O, resolve `dyld_debugger_notification`/`gdb_image_notifier`, check 1st insn == `RET` (0xD65F03C0) | debugger OR injection framework hooked the notifier; flavor-agnostic |
| 5 | JB apps | `sub_104EEAE04` (A) | enumerate apps, set-membership | `/Applications/{Cydia,Sileo}.app`, `/var/jb/Applications/Zebra.app` |
| 6 | LaunchDaemons | `sub_104EEAE04` (B) | `opendir("/Library/LaunchDaemons/")` | non-stock daemons |

Anti-debug aggregator `sub_104EEC08C` ORs checks 1|cfg|2|3 then runs 4.

## Needle corpus (rootless-aware)
Classic: `/Applications/Cydia.app`, `/Applications/Sileo.app`, `/Library/MobileSubstrate/MobileSubstrate.dylib`,
`/Library/TweakInject`, `/Library/LaunchDaemons/`. Rootless: `/var/jb/usr/bin/dpkg`,
`/var/jb/usr/lib/libjailbreak.dylib`, `/var/jb/Applications/Zebra.app`,
`/private/preboot/basebin/libjailbreak.dylib`, `/private/var/MobileSoftwareUpdate/mnt1/System`.
Env var: `DYLD_INSERT_LIBRARIES`.

## Debunked
`go heaven1/2/3` (`sub_104F936B4`/`988`/`E88`) = the deadline task **scheduler** (mutex+condvar+steady_clock),
NOT a check. `:--Debug--:` = NSLog prefix.
