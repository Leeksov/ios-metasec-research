import struct
K=0xDEADBEEF
M=0xFFFFFFFF
def ror(x,r): return ((x>>r)|(x<<(32-r)))&M
def cA(b,L):  # sub_104F39884
    o=bytearray(L); i=0
    while i+4<=L:
        w=struct.unpack_from('<I',b,i)[0]; o[i:i+4]=struct.pack('<I',ror(w^K,23)); i+=4
    s=0
    while i<L: o[i]=b[i]^((K>>s)&0xff); i+=1; s+=8
    return bytes(o)
def cB(b,L):  # sub_104F39944
    o=bytearray(L); i=0; prev=0
    while i+4<=L:
        w=struct.unpack_from('<I',b,i)[0]; o[i:i+4]=struct.pack('<I',prev^w^K); prev=w; i+=4
    s=0
    while i<L: o[i]=b[i]^((K>>s)&0xff); i+=1; s+=8
    return bytes(o)
def cC(b,L):  # sub_104F39A04
    o=bytearray(L); i=0; v=K
    while i+4<=L:
        v=(v*134775813+1)&M; w=struct.unpack_from('<I',b,i)[0]; o[i:i+4]=struct.pack('<I',v^w); i+=4
    s=0
    while i<L: o[i]=b[i]^((v>>(8*s))&0xff); i+=1; s+=1
    return bytes(o)
CIPH={'A':cA,'B':cB,'C':cC}
