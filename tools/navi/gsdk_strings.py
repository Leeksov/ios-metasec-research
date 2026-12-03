#!/usr/bin/env python3
"""Decode the ByteDance GSDK endpoint string pool from MLBB 2.1.88 (arm64 iOS).

`sub_2F340F0` in UnityFramework is a lazily-decrypted constant string table, not a
codec -- 10 entries dispatched by the jump table at `jpt_2F34294` (0x8B550, bytes
`00 07 0E 15 1D 25 2C 33 5F 66`; case N lands at `loc_2F34298 + entry*4`). Each case
does `LDAR` on a per-entry "already decoded" flag, runs its decoder once, then hands
back a std::string over the cached buffer.

Three obfuscation schemes, chosen per string -- the SDK mixes them within one table:

  lcg      state = state*0x8088405 + 1, advance THEN out[i] = in[i] ^ state
  chained  out[i] = in[i] ^ in[i-1] ^ K, with in[-1] = 0
  rorxor   out[i] = ror32(in[i] ^ K, 8)

all word-wise little-endian. The multiplier 0x8088405 (134775813) is the same Borland
LCG that navi_hostabi.py already uses for the Navi `env.testFunNN` name blobs, so the
GSDK transport and the Navi host bridge share one obfuscation primitive.

Ground truth: keys, lengths and source blobs are read out of the decoder blocks in
`sub_2F340F0`, not guessed. Case 8 (`/risk_ctl/v2/report`) and case 6
(`/risk_ctl/report`) both anchor the result -- case 6 matches the path in the live
`gpsdk-sg.bytegsdk.com` capture exactly.

Cases 4 and 5 are NOT here: they call out-of-line decoders (sub_2F3543C / sub_2F35300
and sub_2F35110 / sub_2F35814) and each has a config-selected variant chosen by
`*(qword_21C57E8 + 0x30) == 0`.

Caveat: trailing 1-2 bytes of odd-length entries are approximate. The word loop covers
whole words; leftover bytes go through a separate byte-wise loop (loc_2F348A0 for the
LCG form) that indexes the state differently. String bodies are exact.

Usage
  python3 gsdk_strings.py            # selfcheck + print the table
"""
import struct

# __const dump, 0x8B550 .. 0x8B750. First 16 bytes are jpt_2F34294 + padding.
BLOB = bytes.fromhex(
    "00070e151d252c335f66000000000000f26ffd1e5950594df001bb124b601f52"
    "e30be61add00000000000000000000002547105f45d7c42870a78a2065d85a7b"
    "7722540572570000000000000000000080a2a2961a3fa99e6d9402edf6e39f72"
    "ae28908b3d3e25a7292a493486334a4a48175c7eda201d7fe100000000000000"
    "afb538ed0bbe16c826b23aedabaa374da992b7c82b370e480000000000000000"
    "2fce0d004a48175c659415580a5326466e9165590b48664674a9000000000000"
    "cd3cc164004d65b274a7878f0967ca4579 09c2a6c2da671f8cc8dd104bbc0000"
    "345fe002331bcd08751cbd1d375fe00e471fe01f000000000000000000000000"
    "1340ba645950595a151dfa704d13445e0047ed664813cc000000000000000000"
    "34f0d643fef0e33fd98b6637 2a858f26f2e5b40bd125ebef5458df1700000000"
    "67dccc481b4e5b5f7387 8e020f4a55176792 9e4b031757122 2dd965e48114f"
    "0824dcd95e6adcb8000000000000000000b18bbf5504cc80d44704e45a3907426a"
    "0c789912d4e05f788612786e133bca9e152ae4000000000000000000000000"
    "0049e02ed324d843ae75f0328345 84338f51b91ac37dac32834588 73af8531"
    "0000634988 1d1b4e5b5f7703d45617135e5a324cdb435c16544a3c05cb4866"
    "3d0000dcc61e57f677f5d1fd67177a68f39cab699134143fcf791ef77965c780"
    "b5f052".replace(" ", "")
)
BASE, M, MASK = 0x8B550, 0x8088405, 0xFFFFFFFF


def _words(addr, ln):
    off = addr - BASE
    return [struct.unpack_from("<I", BLOB, off + 4 * i)[0] for i in range((ln + 3) // 4)]


def lcg(addr, ln, seed):
    """state = state*0x8088405 + 1, advanced before each XOR."""
    s, out = seed, b""
    for w in _words(addr, ln):
        s = (s * M + 1) & MASK
        out += struct.pack("<I", w ^ s)
    return out[:ln]


def chained(addr, ln, k):
    """out[i] = in[i] ^ in[i-1] ^ K."""
    prev, out = 0, b""
    for w in _words(addr, ln):
        out += struct.pack("<I", w ^ prev ^ k)
        prev = w
    return out[:ln]


def rorxor(addr, ln, k):
    """out[i] = ror32(in[i] ^ K, 8)."""
    out = b""
    for w in _words(addr, ln):
        v = w ^ k
        out += struct.pack("<I", ((v >> 8) | (v << 24)) & MASK)
    return out[:ln]


# case, scheme, src blob, byte length, key/seed, cached buffer, decoded flag
TABLE = [
    (1,  chained, 0x8B560, 21, 0x318B0EDD, "qword_216DED0", "dword_216E01C"),
    (2,  lcg,     0x8B580, 22, 0x68895D35, "byte_216DEF0",  "dword_216E020"),
    (3,  lcg,     0x8B5A0, 27, 0x507CE256, "qword_216DF10", "dword_216E024"),
    (6,  lcg,     0x8B610, 17, 0x75F9D22D, "qword_216DF90", "dword_216E038"),
    (7,  lcg,     0x8B621, 13, 0x3AEFBCA1, "byte_216DFA8",  "dword_216E03C"),
    (8,  rorxor,  0x8B630, 20, 0x6B927047, "byte_216DFC0",  "dword_216E040"),
    (9,  chained, 0x8B650, 23, 0x4BCC213C, "byte_216DFE0",  "dword_216E044"),
    (10, lcg,     0x8B670, 28, 0x2CD341D2, "qword_216E000", "dword_216E048"),
]


def decode_all():
    """-> [(case, scheme name, src, len, key, buffer, flag, decoded str)]"""
    out = []
    for case, fn, src, ln, k, buf, flag in TABLE:
        txt = fn(src, ln, k).rstrip(b"\x00").decode("ascii", "replace")
        out.append((case, fn.__name__, src, ln, k, buf, flag, txt))
    return out


def selfcheck():
    # The two entries whose key and length were read directly off the disassembly,
    # and whose plaintext is confirmed against the live capture.
    assert rorxor(0x8B630, 20, 0x6B927047).rstrip(b"\x00") == b"/risk_ctl/v2/report"
    assert lcg(0x8B610, 17, 0x75F9D22D).startswith(b"/risk_ctl/report")
    assert chained(0x8B560, 21, 0x318B0EDD).startswith(b"/av/v1/bt_info/query")
    assert lcg(0x8B5A0, 27, 0x507CE256).startswith(b"/av/v1/upload/chunk_uplo")
    print("selfcheck ok")


if __name__ == "__main__":
    selfcheck()
    print(f"\n{'case':<5}{'scheme':<9}{'src':<10}{'len':>4}  {'key/seed':<12}string")
    for case, sch, src, ln, k, _buf, _flag, txt in decode_all():
        print(f"{case:<5}{sch:<9}0x{src:X}  {ln:>4}  0x{k:08X}    {txt}")
