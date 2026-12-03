import struct
import os
BIN=os.environ.get('METASEC_BIN','/Users/leeksov/Downloads/Hypic_bin'); B=0x100000000
d=open(BIN,'rb').read()
TXT_OFF=0x8000; TXT_VA=0x100008000; TXT_END=0x10bbe2b80
n=(TXT_END-TXT_VA)//4
w=struct.unpack('<%dI'%n,d[TXT_OFF:TXT_OFF+n*4])
DECODERS={0x1064A8910:'xor_pad',0x105CB190C:'xor_pad2'}
CONST=[(0x10c03e480,0x10cf08bf0),(0x10ec68000,0x10fb6bc98)]
def inconst(a):
    return any(lo<=a<hi for lo,hi in CONST)
def adrp_page(insn,pc):
    immlo=(insn>>29)&3; immhi=(insn>>5)&0x7ffff; imm=((immhi<<2)|immlo)
    if imm&(1<<20): imm-=(1<<21)
    return (pc&~0xfff)+(imm<<12)
def rdbytes(va,maxlen=512):
    o=va-B
    return d[o:o+maxlen]
def decode(cipher_va,key_va):
    o_c=cipher_va-B; o_k=key_va-B
    out=bytearray()
    i=0
    while i<4096:
        kb=d[o_k+i]
        if kb==0: break
        out.append(d[o_c+i]^kb); i+=1
    return bytes(out)

# track regs for ADRL(adrp+add) only for X0,X2,X1
results=[]
for dec_va,name in DECODERS.items():
    reg={}; setat={}
    for i in range(n):
        insn=w[i]; pc=TXT_VA+i*4; rd=insn&31
        if (insn&0x9f000000)==0x90000000:
            reg[rd]=('page',adrp_page(insn,pc)); setat[rd]=i
        elif (insn&0xff800000)==0x91000000:
            rn=(insn>>5)&31; imm12=(insn>>10)&0xfff; sh=(insn>>22)&1
            if sh: imm12<<=12
            b=reg.get(rn)
            if b and b[0]=='page': reg[rd]=('addr',b[1]+imm12); setat[rd]=i
            else: reg.pop(rd,None)
        elif (insn&0xfc000000)==0x94000000:
            imm=insn&0x3ffffff
            if imm&(1<<25): imm-=(1<<26)
            tgt=pc+imm*4
            if tgt==dec_va:
                x0=reg.get(0); x2=reg.get(2); x1=reg.get(1)
                def fresh(r): return r in setat and (i-setat[r])<=10
                if x0 and x0[0]=='addr' and x2 and x2[0]=='addr' and fresh(0) and fresh(2) and inconst(x0[1]) and inconst(x2[1]):
                    try:
                        pt=decode(x0[1],x2[1])
                        results.append((pc,dec_va,x0[1],x2[1],x1[1] if x1 and x1[0]=='addr' else 0,pt))
                    except Exception as e: pass
        elif insn==0xd65f03c0 or (insn&0xfc000000)==0x14000000:
            reg={}; setat={}
# dedup by (cipher,key)
seen=set(); uniq=[]
for r in results:
    k=(r[2],r[3])
    if k in seen: continue
    seen.add(k); uniq.append(r)
printable=[r for r in uniq if r[5] and sum(1 for c in r[5] if 32<=c<127)>=max(2,int(0.8*len(r[5])))]
print('total call sites:',len(results),' unique (cipher,key):',len(uniq),' printable:',len(printable))
import json
json.dump([{'site':hex(r[0]),'dec':hex(r[1]),'cipher':hex(r[2]),'key':hex(r[3]),'dst':hex(r[4]),'pt':r[5].decode('latin1')} for r in printable],open('decoded.json','w'))
# show samples incl ground truth
gt=[b'msmodel',b'iphonems',b'SaveSensor',b'secdevice',b'dyn_seed',b'/var/jb',b'InitMS',b'RiskDet',b'mssdk',b'METASEC',b'captcha',b'SensorData',b'Detect']
print('--- ground-truth matches ---')
for r in printable:
    if any(g in r[5] for g in gt):
        print('%-12s c=%x k=%x  %r'%(hex(r[0]),r[2],r[3],r[5][:60]))
print('--- first 40 decoded strings ---')
for r in printable[:40]:
    print('%s  %r'%(hex(r[2]),r[5][:70].decode('latin1')))
