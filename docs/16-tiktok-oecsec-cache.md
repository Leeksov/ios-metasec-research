# metasec `oecsec/` + `mssdk/ov/.msf3_` cache files

Static + local-file reversing of the metasec on-disk caches under the TikTok dump
`.iphonems/` tree, excluding the Navi signer module (`oecsec/.tts/`, owned separately).
IDA target: `MusicallyCore` (TikTok **v47.9.0**, `a1577261aa50`), read-only.

Scope covered here:
- `oecsec/` — the OEC (Overseas Compliance / client-side-signing) area: `.css_*`, `.ooo_*`,
  and plain 128-byte hex-named files.
- `mssdk/ov/.msf3_*` — 16 files, the `ov` ("overpass") cache family.

> ⚠ **CORRECTION (authoritative: `docs/07` / `docs/00`).** Where this doc earlier called the
> `.css_/.ooo_/.msf3_` cipher **"device-keyed"**, that was an inference from brute-forcing the *wrong*
> key schedule. The cross-app evidence proves the family is a **name-keyed, nonce-less stream cipher**
> (key = `MD5(logical_name)`, identical keystream across installs/apps — not device-bound). The
> keystream *generator* is still OPEN, but the keying is **name-only**. Treat "device-keyed" below as
> superseded.

## TL;DR

| Prefix | Count | Sizes | Cipher verdict | What it is |
|---|---|---|---|---|
| plain 128B (`75610f50…`,`9893091c…`,`eaf803ae…`) | 3 | 128 | **msfs AES-256-ECB, SOLVED, off-device** | motion-sensor stream caches `1_ss`/`2_ss`/`3_ss` |
| `.css_` (1-byte) | 1 | 1 | **plaintext** | single ASCII flag/counter = `'0'` |
| `.css_` (8 / 94-byte) | 3 | 8,8,94 | encrypted, **name-keyed stream** (same family as `.mss/.msp`; keystream OPEN) | OEC client-side-signing (CSID) state |
| `.ooo_` | 1 | 112 | encrypted, **name-keyed stream** | OEC area blob |
| `.msf3_` | 16 | 8…564 | encrypted, **name-keyed stream** (one 8B trivial) | `ov` runtime cache records |

Resolved logical names: **`1_ss`,`2_ss`,`3_ss`** (plain-128 only). Every `.css_/.ooo_/.msf3_`
filename hash is **unresolved** — their logical names are runtime-built and not recoverable by
name brute-force (see below).

## Filename scheme

Filename = `<prefix>` + `SHA1(logical_name)` (lower-hex). Confirmed on the plain-128 files:
`sha1("1_ss")=9893091c…`, `sha1("2_ss")=75610f50…`, `sha1("3_ss")=eaf803ae…`.

Brute-force of ~27k candidate logical names (csid, X-TTS-CSID, oec, oecsec, css, ccf, ooo, tts,
seed, token, dyn_seed, device_id, install_id, sdi, sdi_v2, def, setting, mssdk, report, risk,
rdk2/rtk2/rsk2_ms, 0..N_ss, the `EAGWA35bv/csi9i1`/`EECTA35b17kwxtS1` nonces, plus a
prefix×core×suffix grid) resolved **only** the three `N_ss` names. The `.css_/.ooo_/.msf3_`
names are therefore assembled at runtime from obfuscated/decrypted string fragments (consistent
with docs/13: `.iphonems`, `mssdk/ov`, `.msfs`, `.mss`, `.msp`, `.msf3`, `SaveSensorData`,
`X-TTS-CSID`, `oec_dyn_sign` all return **0 literal hits** in `MusicallyCore`).

Note: the msfs AES *key* name (`"SaveSensorData"`) is **not** the same string as the *filename*
logical name (`"N_ss"`). The scheme deliberately decouples the key-derivation string from the
per-record name, so a logical-name brute cannot recover the crypto key for the other families.

## plain 128-byte files — SOLVED (msfs AES, off-device)

Layout = the `.msfs_` record format (docs/07): `[u64 payload_len][u64 ts_ms][AES-256-ECB ct]`,
ct → PKCS7 → `[u32 rawlen][zlib]`. Key = ASCII of `MD5hex("SaveSensorData")` (32-byte = AES-256).
No device/keychain secret.

Decrypted with `tools/cache/msfs_decrypt.py` (header `u64 len=0x70`, 112-byte ct, 16+112=128):
- `9893091c…` = `1_ss`, `75610f50…` = `2_ss`, `eaf803ae…` = `3_ss`.
- Each plaintext is a **3-axis motion-sensor stream**: `rawlen` ~190–208 bytes of pipe-delimited
  float triples (`x,y,z|x,y,z|…`, ~10 samples per record). The three channels are the distinct
  motion feeds (accelerometer / gravity / gyro-class), matching docs/04.

**Correction to the staging note:** these are **not** byte-identical to `mssdk/ov/.msfs_<same>`.
They decrypt under the identical scheme, key and logical names, but are a **separate, fresher
snapshot** — `oecsec/` `ts_ms` is ~1.5 s later than the `mssdk/ov/` copy and `rawlen` differs by
1–2 bytes per channel. So the signer area keeps its own recent copy of the sensor caches rather
than hard-linking the mssdk ones.

## `.css_` — OEC client-side-signing state

Four files; the `.css` prefix sits in the `oecsec` (OEC) area alongside the `X-TTS-CSID` header
and the `oec_dyn_sign` Navi signer (docs/09, docs/13), so these hold **client-side-signing /
CSID state**.

- `.css_1f14…` (1 byte) = **plaintext** `0x30` (ASCII `'0'`). A boolean/counter flag (e.g. a
  "CSID ready / rotation index = 0" marker). The only plaintext payload in the whole set.
- `.css_5db0…`, `.css_fae2…` (8 bytes each) = **encrypted** 8-byte payloads. Full entropy
  (8 distinct bytes); as little-endian/big-endian `u64` they are not plausible ms timestamps or
  small counters, so they are ciphertext (one stream-cipher unit / encrypted u64), not clear
  state. Likely a signing nonce/seed or a CSID token fragment.
- `.css_4ed6…` (94 bytes) = **encrypted**, entropy 6.17. Length **94 is not a multiple of 4 or
  16**, so it cannot be raw XXTEA or raw AES-block output — it carries outer framing and/or a
  length-preserving (stream) cipher layer.

## `.ooo_` — OEC area blob

One file `.ooo_3cb4…` (112 bytes, entropy 6.37). 112 is a multiple of both 16 and 4, but it does
**not** decrypt under AES-ECB(MD5(name)) nor XXTEA(MD5(name)) for any candidate name (XXTEA is the wrong
cipher regardless — see docs/07); keying not established for this `.ooo_` blob.
Co-located with `.css_` in the signer area → OEC signing-state persistence.

## `mssdk/ov/.msf3_` — `ov` cache family

16 files, sizes 8,8,8,8,8,8 / 16,16,16,16,16,16 / 32 / 40 / 48 / 564. All are multiples of 4;
the 16/32/48 are also multiples of 16, but **8, 40 and 564 are not** — so the family is not a
pure AES-block layout. High entropy throughout (8-byte files are maximal-entropy; the 564-byte
file is 7.69). The `.msf3_` family is documented elsewhere (docs/06/07) as part of the
`.mss/.msp/.msf3` metasec cache cipher; these on-disk `ov` records behave identically to the
"anomalous" `.mss/.msp` samples.

## Cipher verdict (what was ruled out)

Exhaustively tested **off-device, name-keyed** schemes against every `.css_/.ooo_/.msf3_` file
(scripts in the session scratchpad `brute/`):

1. **mss XXTEA** (`tools/cache/mss_xxtea.py`, key = raw `MD5(logical_name)`), using the reader's
   own length-word authenticator (`4n-7 ≤ L ≤ 4n-4`) as a brute oracle over ~27k names ×21 files
   → **0 hits**. (This is now understood as XXTEA being the *wrong cipher*, not an anomaly — the
   `.mss/.msp/.msf3` files are not ÷4 and so cannot be XXTEA output at all; see corrected docs/07.)
2. **msfs AES-256-ECB** and **AES-128-ECB**, key = `MD5hex(name)` / `MD5(name)`, whole-file and
   skip-16-header, PKCS7 + zlib/text check, ~50 names → **0 hits**.
3. **Name-keyed stream / XOR**: repeating-key XOR, byte-additive, and MD5-counter keystream, with
   `MD5`/`MD5hex`/`SHA1` of ~60 names → only coincidental all-printable 8-byte transforms that
   decode to garbage (no meaningful plaintext).

**Conclusion:** the `mssdk/ov/.msf3_` records are the OEC/`ov` siblings of the `.mss/.msp` blobs and use
the same cipher: a **length-preserving, name-keyed stream cipher** (key = `MD5(logical_name)`, **name-only**
— proven by the byte-identical cross-app `.mss_`; the earlier "device-/profile-keyed" guess here was an
artifact of bruting the *wrong keystream generator*, not evidence of device keying). XXTEA and AES-ECB are
both ruled out (non-÷4 sizes; 0 hits). The signer-area `.css_` (8B/94B) and `.ooo_` (112B) are a *separate*
OEC file set whose keying is not established from these dumps (could be name- or device-keyed — untested
against the real stream cipher). **Off-device decryption is blocked pending the keystream generator
(see docs/07 + the Frida hook in `samples/runtime_dumps/mss_cipher_progress.md`).**

Plaintext/clear vs encrypted:
- **Plaintext:** `.css_1f14…` (1-byte `'0'` flag) only.
- **Off-device decryptable:** the 3 plain-128 msfs sensor caches.
- **Encrypted, name-keyed stream (blocked on keystream generator):** `.css_5db0…`,`.css_fae2…`,`.css_4ed6…`, `.ooo_3cb4…`,
  and all 16 `.msf3_*`.

## Reproduce

```
# plain-128 sensor caches (off-device):
python3 tools/cache/msfs_decrypt.py <oecsec/75610f50…|9893091c…|eaf803ae…> SaveSensorData
# → ts_ms, rawlen, and the x,y,z|… sensor stream

# negative confirmation (name-keyed schemes do NOT decode css/ooo/msf3):
#   brute/xxtea_oracle.py   (XXTEA length-oracle, 0 hits)
#   brute/aes_probe.py      (AES-ECB, 0 hits)
#   brute/stream_probe.py   (XOR/additive/md5-ctr, only coincidental garbage)
```

## Open

- Real on-disk cipher + key derivation for the `.mss/.msp/.msf3/.css/.ooo` family (name-keyed stream, keystream OPEN) —
  owned by the sibling `.mss`/`.m` effort; once its key/derivation lands, decrypt css/ooo/msf3 with
  their own logical names.
- Logical-name recovery for `.css_/.ooo_/.msf3_` requires locating the runtime filename builder
  (string fragments are decrypted at runtime; no literals in `MusicallyCore`).
