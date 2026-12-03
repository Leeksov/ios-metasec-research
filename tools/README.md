# tools

| dir | what |
|---|---|
| `deobfuscator/` | metasec string deobfuscators — `ciph.py`+`refsweep.py`+`macho.py`+`gen_deob.py` (Dreamina 0xDEADBEEF dword-XOR), `hypic_strings.py` (Hypic one-time-pad), `capcut_strings.py` (CapCut inline-immediate SSO). |
| `emulator/` | `emu.py` — standalone Unicorn arm64 harness that parses DYLD chained fixups and runs metasec routines off-device (`files2.py` = file-model driver). Set `METASEC_BIN` to the decrypted Mach-O. |
| `cache/` | `msfs_decrypt.py` (`.msfs_` AES-256-ECB, DONE); `mss_keystream.md` (`.mss_`/`.msp_` additive-stream notes + emulator keystream oracle). |
| `signing/` | `xgorgon.py` — runnable X-Gorgon/X-Khronos/X-SS-STUB request signer (MLBB TTNet), byte-for-byte validated vs a live device. `from xgorgon import sign`. |
| `navi/` | Navi VM container reader `ccf.py` + disassembler `navi_dis.py` + ABI/host-bridge tooling. |
| `dynamic/`, `ondevice/` | `frida_metasec_dump.py` — on-device frida dump of runtime-built metasec strings (spawns app, native rw- scan, streams hits). Output has device IDs → keep out of git. |

Env: `METASEC_BIN=<decrypted Mach-O>` (emulator/deobfuscator), device `host:port` + bundle id for the frida tools. Deps: `pip install -r ../requirements.txt`.
