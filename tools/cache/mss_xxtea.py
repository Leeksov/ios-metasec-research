#!/usr/bin/env python3
"""
metasec .mss_ / .msp_ / .msf3_ cache cipher — XXTEA model: **DISPROVEN for on-disk files.**

!!! DO NOT USE decrypt() ON REAL CACHE FILES — it returns None on every one. !!!

This module is retained only as a record of the earlier XXTEA reader-emulation
artifact. XXTEA is NOT the on-disk cipher:
  * XXTEA ciphertext length is always a multiple of 4 (this very scheme encodes
    `file = xxtea(plaintext ‖ pad ‖ u32_le(L))`), but the real dumped files are
    138 / 330 / 328 / 858 / 219 bytes — not ÷4. An XXTEA writer could not have
    produced them.
  * The TikTok core MusicallyCore (a1577261aa50) contains no XXTEA delta
    0x9E3779B9 anywhere (0 byte-scan hits).
The real on-disk cipher is a length-preserving, name-keyed STREAM cipher
(key = MD5(logical_name), inner plaintext = [u32 rawlen][zlib]); its exact
keystream generator is still open. See docs/07-cache-format.md and
samples/runtime_dumps/mss_cipher_progress.md.

--- original (incorrect) description below, kept for reference ---

Reverse-engineered from DreaminaOversea (ByteDance mssdk/metasec, IDB ea54f4589cb3)
by disassembly + Unicorn emulation of the real reader. The cipher is standard
**XXTEA (Corrected Block TEA)**, NOT the "additive stream cipher" the earlier notes
guessed.

Pipeline (reader sub_104FD8B50):
    key  = raw MD5(logical_name)                      # sub_104F3CF7C(name, 0); 16 bytes, 4 LE words
    buf  = whole file bytes, zero-padded to a 32-bit-word multiple   # sub_10501B42C "new"
    XXTEA-decrypt buf in place (little-endian words)  # sub_10501B7B4 "update"
    L    = buf[-1]  (last 32-bit LE word) = plaintext length         # sub_10501B53C "final"
           valid iff  4*nwords-7 <= L <= 4*nwords-4   (the only "authenticator")
    plaintext = buf[:L]

Encoder layout (what a valid cache file contains, before encryption):
    nwords = ceil((L+4)/4)
    buf = plaintext || zero-pad || u32_le(L)          # length word is the LAST word
    file = xxtea_encrypt(buf, MD5(name))              # => length is always a multiple of 4

XXTEA params: DELTA=0x9E3779B9, rounds = 6 + 52//nwords  (standard).
The binary obfuscates the sum schedule as
    sum_init = (52//n)*DELTA + 0xB54CDA56   (== rounds*DELTA, since 0xB54CDA56 == 6*DELTA)
    sum -= DELTA  encoded as  sum = (sum ^ 0x61C88646) + (0xC3910C8C & (sum<<1)) + 1

Status: the keystream/algorithm is byte-exact vs. the real worker, and a synthetic
file encrypted here decrypts correctly through the real reader emulation. The captured
on-disk SAMPLE blobs (dr_mss_9b8e, dr_msp_092f, hy_msp_589c, dr_msf3_0def) do NOT
decrypt under this scheme — the real SDK reader itself returns NULL on them (see notes).
"""
import struct, hashlib

M = 0xFFFFFFFF
DELTA = 0x9E3779B9

def _mx(z, y, s, k, p, e):
    return (((((z >> 5) ^ ((y << 2) & M)) + ((y >> 3) ^ ((z << 4) & M))) & M)
            ^ ((((s ^ y) & M) + (k[(p & 3) ^ e] ^ z)) & M)) & M

def xxtea_decrypt_words(v, key):
    v = list(v); n = len(v)
    if n < 2: return v
    rounds = 6 + 52 // n
    s = (rounds * DELTA) & M
    y = v[0]
    for _ in range(rounds):
        e = (s >> 2) & 3
        for p in range(n - 1, 0, -1):
            z = v[p - 1]; v[p] = (v[p] - _mx(z, y, s, key, p, e)) & M; y = v[p]
        z = v[n - 1]; v[0] = (v[0] - _mx(z, y, s, key, 0, e)) & M; y = v[0]
        s = (s - DELTA) & M
    return v

def xxtea_encrypt_words(v, key):
    v = list(v); n = len(v)
    if n < 2: return v
    rounds = 6 + 52 // n
    s = 0; z = v[n - 1]
    for _ in range(rounds):
        s = (s + DELTA) & M; e = (s >> 2) & 3
        for p in range(0, n - 1):
            y = v[p + 1]; v[p] = (v[p] + _mx(z, y, s, key, p, e)) & M; z = v[p]
        y = v[0]; v[n - 1] = (v[n - 1] + _mx(z, y, s, key, n - 1, e)) & M; z = v[n - 1]
    return v

def _b2w(b):
    if len(b) % 4: b = b + b'\0' * (4 - len(b) % 4)
    return list(struct.unpack('<%dI' % (len(b) // 4), b))

def _w2b(w):
    return struct.pack('<%dI' % len(w), *[x & M for x in w])

def mss_key(logical_name):
    """Cache key = raw MD5 of the logical name (e.g. 'mssdk_setting', 'sdi_v2', 'def')."""
    return hashlib.md5(logical_name.encode()).digest()

def decrypt(blob, logical_name):
    """Decrypt a .mss_/.msp_/.msf3_ cache file. Returns plaintext bytes, or None if the
    length-word authenticator fails (same semantics as the SDK's final() stage)."""
    key = _b2w(mss_key(logical_name))
    v = _b2w(blob); n = len(v)
    if n < 2: return None
    dec = _w2b(xxtea_decrypt_words(v, key))
    L = struct.unpack('<I', dec[-4:])[0]
    if not (4 * n - 7 <= L <= 4 * n - 4):
        return None
    return dec[:L]

def encrypt(plaintext, logical_name):
    """Produce a valid cache file for the given plaintext and logical name."""
    key = _b2w(mss_key(logical_name))
    L = len(plaintext)
    n = (L + 4 + 3) // 4
    buf = bytearray(4 * n)
    buf[:L] = plaintext
    struct.pack_into('<I', buf, 4 * (n - 1), L)
    return _w2b(xxtea_encrypt_words(_b2w(bytes(buf)), key))

if __name__ == '__main__':
    import sys
    # self-test: round trip
    name = 'mssdk_setting'
    pt = b'{"enable":true,"schedule_report_interval":600}'
    assert decrypt(encrypt(pt, name), name) == pt, 'round-trip failed'
    print('self-test OK (round-trip)')
    if len(sys.argv) > 2:
        data = open(sys.argv[1], 'rb').read()
        out = decrypt(data, sys.argv[2])
        print('decrypt(%s, %s) -> %r' % (sys.argv[1], sys.argv[2], out))
