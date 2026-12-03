import struct
B='/Users/leeksov/Downloads/DreaminaOversea'
BASE=0x100000000
SEGS={'__text':(0x100004000,0x109f338f8),'__tconst':(0x10a518d00,0x10b3cdde0),'__cstring':(0x10b722550,0x10be60f90),
 '__dconst':(0x10c5e6e00,0x10d222b48),'__cfstring':(0x10d222b48,0x10d2fd008),'__objc_selrefs':(0x10d7ecd70,0x10d87d018),
 '__objc_classrefs':(0x10d87ee60,0x10d8888c0),'__data':(0x10d9f4000,0x10dd66ea8),'__bss':(0x10dd6b0f0,0x10e2e8da0),
 '__common':(0x10e2e9000,0x10e33c000),'__objc_methname':(0x10a1acb90,0x10a4af7d0)}
f=open(B,'rb')
def rd(va,n): f.seek(va-BASE); return f.read(n)
def q(va): return struct.unpack('<Q',rd(va,8))[0]
def ptr(raw):
    if raw>>63: return None
    return BASE+(raw&0xFFFFFFFFF)
def segof(va):
    for k,(a,b) in SEGS.items():
        if a<=va<b: return k
    return None
def cstr(va,n=200):
    b=rd(va,n); return b.split(b'\0')[0]
