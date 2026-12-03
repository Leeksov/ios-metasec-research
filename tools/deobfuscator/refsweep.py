import sys,json,re
sys.path.insert(0,'.')
from macho import *
from ciph import CIPH
import capstone
md=capstone.Cs(capstone.CS_ARCH_ARM64,capstone.CS_MODE_ARM)
LO,HI=0x104E80000,0x105120000
code=rd(LO,HI-LO)
refs={}  # target -> list of (insn addr)
regs={}
def sweep():
    off=0
    while off<len(code):
        last=None
        for x in md.disasm_lite(code[off:],LO+off):
            last=x; yield x
        off = (last[0]-LO+4) if last else off
        if last is None or last[0]-LO+4>=len(code): 
            if last is None: off+=4
            else: break
        else:
            off=last[0]-LO+8  # skip the undecodable word
for x in sweep():
    addr,size,mn,op=x
    if mn=='adrp':
        r,v=op.split(', '); regs[r]=int(v.lstrip('#'),16)
    elif mn=='add':
        p=op.split(', ')
        if len(p)==3 and p[1] in regs and p[2].startswith('#'):
            try: t=regs[p[1]]+int(p[2].lstrip('#'),16)
            except: continue
            if segof(t) in ('__tconst','__dconst'): refs.setdefault(t,[]).append(addr)
    elif mn in ('b','ret','br'): regs={}
print('distinct __const refs from metasec code:',len(refs))
out={}
for t,frm in refs.items():
    for L in range(2,96):
        blob=rd(t,L); best=None
        for n,f in CIPH.items():
            p=f(blob,L)
            if p[-1]==0 and b'\0' not in p[:-1] and all(0x20<=c<0x7f for c in p[:-1]):
                best=(n,p[:-1].decode()); break
        if best: out[hex(t)]=(best[0],best[1],[hex(a) for a in frm[:4]]); break
print('decrypted',len(out))
json.dump(out,open('refsweep.json','w'),indent=0)
