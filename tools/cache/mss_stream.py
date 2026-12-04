#!/usr/bin/env python3
"""
metasec on-disk cache stream cipher: `.mss_` / `.msp_` / `.msf3_`.

STATUS: format fully characterised; keystream GENERATOR still OPEN (see below).
This module replaces the role of the disproven `mss_xxtea.py`. It is NOT a
working decryptor yet: it is (a) the verified format model, (b) the recovered
known-plaintext keystream oracle, (c) a one-call verifier so any candidate
keystream generator can be tested offline in milliseconds, and (d) a decrypt /
inflate scaffold that becomes a full decryptor the moment a generator passes
`test_generator`.

-------------------------------------------------------------------------------
WHAT IS PROVEN (off-device, TikTok `MusicallyCore` + DreaminaOversea, both apps)
-------------------------------------------------------------------------------
* Filename  = "<prefix>" + SHA1(logical_name)         (verified: sha1('mssdk_setting')
              == 9b8ed9956d7e60469912dd239a0251f93cd1e80d, the .mss_ filename, etc.)
* Cache key = MD5(logical_name), NAME-ONLY. No device / app / install / time secret.
* Cipher    = length-preserving, byte-granular, deterministic STREAM cipher
              (len(ct) == len(pt), arbitrary; identical pt -> identical ct at the
              same byte offset -> keystream combine, not a block mode).
* NONCE-LESS. The keystream for a given name is byte-identical across BOTH apps
              and across months of dumps => keystream = PRNG(MD5(name)); there is
              NO per-file IV/nonce/counter seed. (A genuine two-time-pad weakness:
              sdi_v2 in TikTok and Dreamina share one keystream.)
* Inner plaintext (after keystream removal) = [u32 rawlen_LE][zlib stream (78 9c ...)],
              the same inner layout as the solved `.msfs_` path. rawlen < 65536 for
              every sample (high bytes 00 00).

-------------------------------------------------------------------------------
RECOVERED KEYSTREAM (known-plaintext) — the oracle
-------------------------------------------------------------------------------
From the inner layout we know plaintext bytes 2,3 == 00 (rawlen high) and bytes
4,5 == 78 9c (zlib header). That yields keystream bytes at offsets 2,3,4,5 per
name, under BOTH combine models (XOR and additive). Offsets 0,1 (rawlen low) and
6+ (deflate payload) are not recoverable without inflating, which needs the key-
stream => no further known-plaintext is extractable offline.
"""

import struct, hashlib, zlib

# name -> recovered keystream bytes {offset: value}, XOR model (ks = ct ^ pt)
KEYSTREAM_XOR = {
    "mssdk_setting": {2: 0x62, 3: 0x27, 4: 0x7a, 5: 0xd5},
    "sdi_v2":        {2: 0x7a, 3: 0x64, 4: 0x5a, 5: 0xfc},
    "def":           {2: 0xd8, 3: 0x2f, 4: 0xfd, 5: 0x03},
}
# additive model (ks = (ct - pt) mod 256); offsets 2,3 identical to XOR (pt==0)
KEYSTREAM_ADD = {
    "mssdk_setting": {2: 0x62, 3: 0x27, 4: 0x8a, 5: 0xad},
    "sdi_v2":        {2: 0x7a, 3: 0x64, 4: 0xaa, 5: 0xc4},
    "def":           {2: 0xd8, 3: 0x2f, 4: 0x0d, 5: 0x03},
}

PREFIXES = (".mss_", ".msp_", ".msf3_")


def sha1_name(logical_name):
    """On-disk filename hash (prefix + this)."""
    return hashlib.sha1(logical_name.encode()).hexdigest()


def mss_key_raw(logical_name):
    """16-byte raw MD5 of the logical name (the most likely key form)."""
    return hashlib.md5(logical_name.encode()).digest()


def mss_key_hex(logical_name):
    """32-byte ASCII MD5-hex of the logical name (the form `.msfs_` AES-256 uses)."""
    return hashlib.md5(logical_name.encode()).hexdigest().encode()


def test_generator(keystream_fn, model="xor", verbose=True):
    """Verify a candidate keystream generator against the recovered oracle.

    keystream_fn(logical_name) -> bytes (>= 6 bytes of keystream, offset 0 aligned
    with ciphertext offset 0). model in {"xor","add"}. Returns True iff the
    candidate reproduces every recovered keystream byte (offsets 2..5) for all
    three names (a 96-bit check across three independent MD5 keys -> a false
    positive is ~2^-96). Use this to confirm a generator recovered dynamically
    or by further RE before trusting decrypt().
    """
    oracle = KEYSTREAM_XOR if model == "xor" else KEYSTREAM_ADD
    for name, ks in oracle.items():
        try:
            s = keystream_fn(name)
        except Exception as e:                         # noqa
            if verbose:
                print("  %-14s generator raised %r" % (name, e))
            return False
        if s is None or len(s) < 6:
            if verbose:
                print("  %-14s generator produced too little" % name)
            return False
        for off, val in ks.items():
            if s[off] != val:
                if verbose:
                    print("  %-14s MISS off %d: got %02x want %02x"
                          % (name, off, s[off], val))
                return False
    if verbose:
        print("  *** MATCH *** generator reproduces all recovered keystream bytes")
    return True


def inflate_inner(plaintext):
    """Parse decrypted plaintext `[u32 rawlen_LE][zlib]` and inflate it.
    Returns (rawlen, raw_bytes). Raises on malformed input."""
    if len(plaintext) < 6:
        raise ValueError("plaintext too short for [u32 rawlen][zlib]")
    rawlen = struct.unpack_from("<I", plaintext, 0)[0]
    raw = zlib.decompress(plaintext[4:])
    if len(raw) != rawlen:
        raise ValueError("rawlen %d != inflated %d" % (rawlen, len(raw)))
    return rawlen, raw


def decrypt(blob, logical_name, keystream_fn, model="xor"):
    """Decrypt a `.mss_`/`.msp_`/`.msf3_` blob GIVEN a working keystream generator.

    keystream_fn(logical_name) -> keystream bytes (>= len(blob)). Until the
    generator is known this stays unused; once `test_generator(keystream_fn)`
    passes, this returns the inflated config. Returns (rawlen, raw_bytes).
    """
    ks = keystream_fn(logical_name)
    if len(ks) < len(blob):
        raise ValueError("keystream shorter than ciphertext")
    if model == "xor":
        pt = bytes(c ^ k for c, k in zip(blob, ks))
    else:
        pt = bytes((c - k) & 0xff for c, k in zip(blob, ks))
    return inflate_inner(pt)


if __name__ == "__main__":
    # Demonstrate the oracle and show that a null generator fails (as expected).
    print("recovered keystream oracle (XOR model):")
    for n, ks in KEYSTREAM_XOR.items():
        print("  %-14s md5=%s  ks[2..5]=%s"
              % (n, hashlib.md5(n.encode()).hexdigest(),
                 " ".join("%02x" % ks[o] for o in (2, 3, 4, 5))))
    print("\nself-test: a zero keystream must NOT match ->",
          test_generator(lambda name: b"\x00" * 16, verbose=False))
