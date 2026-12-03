import os
import sys; sys.path.insert(0,'.')
import struct
from emu import *
import unicorn.arm64_const as _A
BLOB=sys.argv[1] if len(sys.argv)>1 else 'dr_mss_9b8e'
NAME=sys.argv[2] if len(sys.argv)>2 else 'mssdk_setting'
SERVE=open(os.path.join(os.environ.get('MS_BLOBS', os.path.join(os.path.dirname(__file__),'..','..','samples','ms_blobs')), BLOB),'rb').read()
FTAB={}; fpn=[0x6A000000]
def newfp(): p=fpn[0]; fpn[0]+=0x100; FTAB[p]=[0]; return p
def f_fopen(uc,x): return newfp()
def f_fread(uc,x):
    st=FTAB.get(x[3]);
    if st is None: return 0
    want=x[1]*x[2]; data=SERVE[st[0]:st[0]+want]; uc.mem_write(x[0],data); st[0]+=len(data); return (len(data)//x[1]) if x[1] else 0
def f_fseek(uc,x):
    st=FTAB.get(x[0])
    if st is not None:
        off=struct.unpack('<q',struct.pack('<Q',x[1]))[0]; st[0]= off if x[3]==0 else (st[0]+off if x[3]==1 else len(SERVE)+off)
    return 0
def f_ftell(uc,x): st=FTAB.get(x[0]); return st[0] if st else 0
def f_fclose(uc,x): FTAB.pop(x[0],None); return 0
def f_feof(uc,x): st=FTAB.get(x[0]); return 1 if (st and st[0]>=len(SERVE)) else 0
def f_stat(uc,x):
    buf=bytearray(176); struct.pack_into('<q',buf,96,len(SERVE)); uc.mem_write(x[1],bytes(buf)); return 0
def f_access(uc,x): return 0
EXTRA.update({'_fopen':f_fopen,'_fopen$DARWIN_EXTSF':f_fopen,'_fread':f_fread,'_fread$DARWIN_EXTSF':f_fread,
 '_fseek':f_fseek,'_ftell':f_ftell,'_fclose':f_fclose,'_feof':f_feof,
 '_stat':f_stat,'_stat$INODE64':f_stat,'_lstat':f_stat,'_lstat$INODE64':f_stat,'_access':f_access})
name=obj_from_cstr(NAME.encode()); out=newobj()
try:
    call(0x104FD8B50,x1=name,x8=out,limit=80_000_000)
    bb=obj_bytes(out); print(BLOB,'OUT len',len(bb),'bytes:',bb[:400])
    print('ascii:',''.join(chr(c) if 32<=c<127 else '.' for c in bb[:200]))
except Exception as e:
    print('EMU STOP:',e,'pc=',hex(uc.reg_read(_A.UC_ARM64_REG_PC)))
print('unmodeled imports hit:',sorted(set(unk))[:25])
