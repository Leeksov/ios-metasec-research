import struct,sys
from unicorn import *
from unicorn.arm64_const import *
import unicorn.arm64_const as _A
XR=[getattr(_A,f'UC_ARM64_REG_X{k}') for k in range(31)]
import os
B=os.environ.get('METASEC_BIN','/Users/leeksov/Downloads/DreaminaOversea')  # set METASEC_BIN to the decrypted DreaminaOversea Mach-O; BASE=0x100000000
raw=bytearray(open(B,'rb').read())
# ---- parse load commands
ncmds=struct.unpack_from('<I',raw,16)[0]; off=32; segs=[]; cf=None
for _ in range(ncmds):
    cmd,sz=struct.unpack_from('<II',raw,off)
    if cmd==0x19:
        name=raw[off+8:off+24].split(b'\0')[0].decode(); va,vs,fo,fs=struct.unpack_from('<QQQQ',raw,off+24); segs.append((name,va,vs,fo,fs))
    if cmd==0x80000034: cf=struct.unpack_from('<II',raw,off+8)
    off+=sz
do,ds=cf
fv,so,io,syo,ic,ifmt,sfmt=struct.unpack_from('<IIIIIII',raw,do)
imports=[]
for i in range(ic):
    if ifmt==1:
        v=struct.unpack_from('<I',raw,do+io+4*i)[0]; no=v>>9
    elif ifmt==2:
        v=struct.unpack_from('<I',raw,do+io+8*i)[0]; no=v>>9
    else:
        v=struct.unpack_from('<Q',raw,do+io+16*i)[0]; no=(v>>9)&0x7fffff
    nm=raw[do+syo+no:do+syo+no+200].split(b'\0')[0].decode(); imports.append(nm)
IMP=0x500000000
mem={}  # va->fixed qword
sii=do+so; segc=struct.unpack_from('<I',raw,sii)[0]
nreb=nbind=0
for s in range(segc):
    sio=struct.unpack_from('<I',raw,sii+4+4*s)[0]
    if sio==0: continue
    p=sii+sio; size,psz,pfmt,segoff,maxv,pc=struct.unpack_from('<IHHQIH',raw,p)
    starts=struct.unpack_from('<%dH'%pc,raw,p+22)
    for pi,st in enumerate(starts):
        if st==0xFFFF: continue
        o=segoff+pi*psz+st
        while True:
            v=struct.unpack_from('<Q',raw,o)[0]
            nxt=(v>>51)&0xFFF
            if v>>63:
                ordi=v&0xFFFFFF; fixed=IMP+ordi*16; nbind+=1
            else:
                fixed=BASE+(v&0xFFFFFFFFF) | (((v>>36)&0xff)<<56); nreb+=1
            struct.pack_into('<Q',raw,o,fixed)
            if nxt==0: break
            o+=nxt*4
print(f'fixups: rebase={nreb} bind={nbind} imports={len(imports)}',file=sys.stderr)
uc=Uc(UC_ARCH_ARM64,UC_MODE_ARM)
lo=min(va for n,va,vs,fo,fs in segs if n!='__PAGEZERO'); hi=max(va+vs for n,va,vs,fo,fs in segs if n!='__PAGEZERO')
hi=(hi+0xfff)&~0xfff
uc.mem_map(lo,hi-lo)
for n,va,vs,fo,fs in segs:
    if n=='__PAGEZERO' or fs==0: continue
    uc.mem_write(va,bytes(raw[fo:fo+fs]))
uc.mem_map(IMP,0x100000); uc.mem_write(IMP,b'\xc0\x03\x5f\xd6'*(0x100000//4))  # RET everywhere
GUARD=IMP+0x80000; uc.mem_write(GUARD,struct.pack('<Q',0x1122334455667788))
STK=0x600000000; uc.mem_map(STK,0x800000)
HEAP=0x700000000; uc.mem_map(HEAP,0x4000000); hp=[HEAP+0x100]
def alloc(n):
    p=(hp[0]+15)&~15; hp[0]=p+max(16,(n+15)&~15)+16; return p
unk=[]
EXTRA={}   # name-> callable(uc,x[])->ret
def imp_hook(uc,addr,size,ud):
    i=(addr-IMP)//16
    if (addr-IMP)%16 or i>=len(imports): return
    nm=imports[i]; x=[uc.reg_read(XR[k]) for k in range(4)]; r=0
    if nm in ('_malloc','__Znwm','__Znam'): r=alloc(x[0])
    elif nm=='_calloc': r=alloc(x[0]*x[1]); uc.mem_write(r,b'\0'*(x[0]*x[1]))
    elif nm=='_realloc':
        r=alloc(x[1]); 
        if x[0]: uc.mem_write(r,bytes(uc.mem_read(x[0],x[1])))
    elif nm in ('_memcpy','_memmove','__platform_memmove'): 
        if x[2]: uc.mem_write(x[0],bytes(uc.mem_read(x[1],x[2])))
        r=x[0]
    elif nm in ('_memset','__platform_memset'): uc.mem_write(x[0],bytes([x[1]&0xff])*x[2]); r=x[0]
    elif nm=='_bzero': uc.mem_write(x[0],b'\0'*x[1])
    elif nm in ('_free','__ZdlPv','__ZdaPv'): r=0
    elif nm=='_strlen':
        n=0
        while uc.mem_read(x[0]+n,1)!=b'\0': n+=1
        r=n
    elif nm=='_memcmp':
        a=bytes(uc.mem_read(x[0],x[2])); b=bytes(uc.mem_read(x[1],x[2])); r=0 if a==b else (1 if a>b else 0xffffffffffffffff)
    elif nm=='___stack_chk_fail': raise Exception('stack_chk_fail')
    elif nm in EXTRA:
        r=EXTRA[nm](uc,x)
    else: unk.append(nm)
    uc.reg_write(UC_ARM64_REG_X0,r)
uc.hook_add(UC_HOOK_CODE,imp_hook,begin=IMP,end=IMP+0x7ffff)
def _intr(uc,intno,ud):
    # advance past SVC (#imm) - just continue; set x0=0
    pc=uc.reg_read(UC_ARM64_REG_PC); uc.reg_write(UC_ARM64_REG_X0,0)
import unicorn as _UC
uc.hook_add(_UC.UC_HOOK_INTR,_intr)
# stack guard symbol slots: point any bind for ___stack_chk_guard to GUARD
for i,nm in enumerate(imports):
    if nm=='___stack_chk_guard':
        pass
STOP=0x5000F0000
def call(fn,x0=0,x1=0,x2=0,x3=0,x8=0,limit=20_000_000):
    uc.reg_write(UC_ARM64_REG_SP,STK+0x700000)
    for k,v in enumerate((x0,x1,x2,x3)): uc.reg_write(XR[k],v)
    uc.reg_write(UC_ARM64_REG_X8,x8); uc.reg_write(UC_ARM64_REG_LR,STOP)
    uc.emu_start(fn,STOP,count=limit)
    return uc.reg_read(UC_ARM64_REG_X0)
def cstr(s):
    p=alloc(len(s)+1); uc.mem_write(p,s+b'\0'); return p
def newobj(): p=alloc(64); uc.mem_write(p,b'\0'*64); return p
def obj_from_cstr(s):
    o=newobj(); call(0x104EE42EC,o,cstr(s)); return o
def obj_from_bytes(b):
    o=newobj(); p=alloc(len(b)+1); uc.mem_write(p,b); call(0x104EE4060,o,p,len(b)); return o
def obj_bytes(o):
    ln=struct.unpack('<i',uc.mem_read(o+12,4))[0]; ptr=struct.unpack('<Q',uc.mem_read(o+16,8))[0]
    return bytes(uc.mem_read(ptr,ln)) if ptr and ln>0 else b''
# patch stack_chk_guard binds: find GOT slots equal to IMP+ord*16 for that import
gi=[i for i,n in enumerate(imports) if n=='___stack_chk_guard']
