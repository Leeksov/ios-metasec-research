#!/usr/bin/env python3
"""Decrypt a metasec `.msfs_` cache record (off-device, from the file alone).

Format: [u64 payload_len][u64 ts_ms][ciphertext] ; ciphertext = AES-256-ECB with
key = ASCII of MD5hex(logical_name) (e.g. "SaveSensorData"), PKCS7, then [u32 rawlen][zlib].
Proven on tt_msfs_eaf8 -> accelerometer stream. Key derivation = MD5(scheme/name), no device secret.
"""
import sys, struct, hashlib, zlib
from Crypto.Cipher import AES

def decrypt(path, name="SaveSensorData"):
    b = open(path, "rb").read()
    plen, ts = struct.unpack_from("<QQ", b, 0)
    ct = b[16:16+plen]
    key = hashlib.md5(name.encode()).hexdigest().encode()   # 32 ASCII bytes = AES-256
    p = AES.new(key, AES.MODE_ECB).decrypt(ct)
    p = p[:-p[-1]]                                            # strip PKCS7
    rawlen = struct.unpack_from("<I", p, 0)[0]
    raw = zlib.decompress(p[4:])
    return ts, rawlen, raw

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: msfs_decrypt.py <.msfs_ file> [logical_name]"); sys.exit(1)
    name = sys.argv[2] if len(sys.argv) > 2 else "SaveSensorData"
    ts, n, raw = decrypt(sys.argv[1], name)
    print(f"ts_ms={ts} rawlen={n}"); print(raw.decode("utf-8", "replace"))
