#!/usr/bin/env python3
import os
"""
CapCut (com.lemon.lvoverseas) / metasec inline-string deobfuscator.

CapCut hides its strings (incl. the bundled metasec MS*OV layer and
risk-detect module names) by *materialising them inline* as movz/movk
immediate chains instead of storing C-strings in __cstring. The plaintext
bytes ARE the little-endian immediates; there is NO cipher/XOR.

Representation (confirmed on arm64 CapCutCore_bin, hash 25379402046a):
  A 16-byte inline (SSO) value:
     bytes[0..14] = string data (capacity 15)
     bytes[15]    = 0xE0 | length        (tag nibble 0xE)
  Built by:
     movz/movk  -> data qword(s)  (lo, and hi for len 8..15)
     a tag qword whose top byte is 0xE0|len
  len<=7  : data in the lo qword, hi qword = (0xE0|len)<<56 (tag only)
  8<=len<=15: data spans lo(8) + hi(len-8), byte15 of hi = 0xE0|len
  len>15  : heap std::string (NOT inline; built from parts at runtime)

Usage: python3 capcut_inline_string_decoder.py /path/to/CapCutCore_bin
"""
import sys, array, struct, collections

TEXT_START, TEXT_END = 0x8000, 0x189ad338   # __TEXT:__text (file off == vmaddr on this image)

def load_blocks(path):
    f = open(path, 'rb')
    f.seek(TEXT_START); buf = f.read(TEXT_END - TEXT_START)
    w = array.array('I'); w.frombytes(buf[:len(buf)//4*4])
    reg = [None]*32; blocks = []
    def emit(rd):
        if reg[rd] is not None:
            v, spc, lpc = reg[rd]; blocks.append((spc, lpc, v))
    for i, word in enumerate(w):
        if (word >> 23) & 0x3f == 0x25:            # move-wide (movz/movk/movn)
            opc = (word >> 29) & 3; rd = word & 0x1f
            hw  = (word >> 21) & 3; imm = (word >> 5) & 0xffff; sf = word >> 31
            pc = TEXT_START + i*4
            if opc == 2:                            # MOVZ
                emit(rd); reg[rd] = (imm << (16*hw), pc, pc)
            elif opc == 3:                          # MOVK
                if reg[rd] is None: reg[rd] = (0, pc, pc)
                v, spc, _ = reg[rd]
                reg[rd] = ((v & ~(0xffff << (16*hw))) | (imm << (16*hw)), spc, pc)
            elif opc == 0:                          # MOVN
                m = (1 << 64)-1 if sf else (1 << 32)-1
                emit(rd); reg[rd] = ((~(imm << (16*hw))) & m, pc, pc)
    for rd in range(32): emit(rd)
    blocks.sort(key=lambda b: b[0])
    return blocks

def tag_len(v):
    tb = (v >> 56) & 0xff
    return (tb & 0x0f) if (tb & 0xf0) == 0xe0 else None

def decrypt(blocks):
    """Return list of (addr, plaintext_bytes) recovered inline strings."""
    out = []; N = len(blocks)
    for i in range(N):
        spc, lpc, v = blocks[i]
        ln = tag_len(v)
        if not ln:
            continue
        if ln <= 7:
            if (v & 0x00ffffffffffffff) != 0:        # data+tag in same qword
                data = struct.pack('<Q', v)[:ln]
            else:                                     # data in preceding block
                data = None
                for j in range(i-1, max(-1, i-6), -1):
                    if spc - blocks[j][1] <= 32:
                        data = struct.pack('<Q', blocks[j][2])[:ln]; break
                if data is None: continue
        else:                                         # 8..15: lo + hi
            lo = None
            for j in range(i-1, max(-1, i-6), -1):
                if spc - blocks[j][1] <= 32:
                    lo = blocks[j][2]; break
            if lo is None: continue
            data = struct.pack('<Q', lo) + struct.pack('<Q', v)[:ln-8]
        if len(data) == ln and all(0x20 <= c <= 0x7e for c in data):
            out.append((spc, data))
    return out

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('METASEC_BIN','/Users/leeksov/Downloads/CapCutCore_bin')
    blocks = load_blocks(path)
    strings = decrypt(blocks)
    distinct = collections.OrderedDict()
    for pc, d in strings:
        distinct.setdefault(d, pc)
    print(f"recovered {len(strings)} inline strings ({len(distinct)} distinct)")
    for d in [b'captcha', b'FullFaceDetect', b'deviceID', b'encrypt_key',
              b'app_secret', b'device_register', b'JSBRiskControl', b'HDR-Sign']:
        print(f"  validate {d!r:20} -> {'FOUND @'+hex(distinct[d]) if d in distinct else 'absent'}")
