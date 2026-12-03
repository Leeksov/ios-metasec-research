import sys,re,struct
sys.path.insert(0,'.')
from ciph import CIPH
import capstone
md=capstone.Cs(capstone.CS_ARCH_ARM64,capstone.CS_MODE_ARM)
B=sys.argv[1]; raw=open(B,'rb').read()
# parse mach-o segments (handle fat? assume thin arm64)
magic=struct.unpack_from('<I',raw,0)[0]
assert magic in (0xFEEDFACF,), hex(magic)
ncmds=struct.unpack_from('<I',raw,16)[0]; off=32
segs=[]  # (name, vmaddr, vmsize, fileoff, filesize)
textbase=None
for _ in range(ncmds):
    cmd,sz=struct.unpack_from('<II',raw,off)
    if cmd==0x19:
        name=raw[off+8:off+24].split(b'\0')[0].decode()
        va,vs,fo,fs=struct.unpack_from('<QQQQ',raw,off+24)
        segs.append((name,va,vs,fo,fs))
        if name=='__TEXT': textbase=va
    off+=sz
def seg_of(va):
    for n,a,s,fo,fs in segs:
        if a<=va<a+s: return n,fo+(va-a) if fs else None
    return None,None
def rd_va(va,n):
    nm,fo=seg_of(va)
    if fo is None: return None
    return raw[fo:fo+n]
# text seg for scanning code
tn,ta,ts,tfo,tfs=[s for s in segs if s[0]=='__TEXT'][0]
# find exec section __text
code=raw[tfo:tfo+tfs]; CODE_VA=ta
pat=re.compile(rb'[\xe0-\xff]\xdd\x97\x52[\xa0-\xbf]\xd5\xbb\x72',re.S)
sites=[CODE_VA+m.start() for m in pat.finditer(code)]
out={}
CONST=[(n,a,s) for n,a,s,fo,fs in segs if 'const' in n.lower() or n in ('__TEXT',)]
def is_const(va):
    nm,_=seg_of(va); return nm is not None and ('const' in nm.lower())
for s in sites[:4000]:
    fo=tfo+(s-CODE_VA)
    ins=list(md.disasm(raw[fo-0x40:fo+0x400],s-0x40))
    regs={}; refs=[]; L=None; seenstub=False
    for x in ins:
        if x.address==s: seenstub=True
        if x.mnemonic=='adrp':
            r,v=x.op_str.split(', '); 
            try: regs[r]=int(v.lstrip('#'),16)
            except: pass
        elif x.mnemonic=='add':
            p=x.op_str.split(', ')
            if len(p)==3 and p[1] in regs and p[2].startswith('#'):
                try: refs.append(regs[p[1]]+int(p[2].lstrip('#'),16))
                except: pass
        elif x.mnemonic=='adr':
            try: refs.append(int(x.op_str.split(', ')[1].lstrip('#'),16))
            except: pass
        elif x.mnemonic=='mov' and seenstub and L is None and x.op_str.split(', ')[0].startswith('w'):
            try:
                v=int(x.op_str.split('#')[1],0)
                if 1<v<4096: L=v
            except: pass
    for t in refs:
        if not is_const(t): continue
        for LL in ([L] if L else range(2,80)):
            blob=rd_va(t,LL)
            if not blob or len(blob)<LL: continue
            for n,f in CIPH.items():
                p=f(blob,LL)
                if p[-1]==0 and b'\0' not in p[:-1] and len(p)>=3 and all(0x20<=c<0x7f for c in p[:-1]):
                    out[t]=(n,p[:-1].decode()); break
            if t in out: break
        if t in out: break
import collections
print("sites",len(sites),"decrypted",len(out))
good=[s for s in out.values() if len(s[1])>=4 and sum(c.isalpha() for c in s[1])>=3]
print("readable(>=4, >=3 alpha):",len(good))
for n,s in list(out.values())[:60]: print(" ",n,repr(s))
