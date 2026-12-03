#!/usr/bin/env python3
"""Robust on-device dump of metasec runtime strings via frida.

Spawns the target app, lets metasec init, then native-scans rw- memory for a
curated metasec needle set and streams hits to an output file (partial progress
persists). No IDA needed. Output may contain live device/install IDs (PII) —
keep it out of git.

Usage: METASEC_BIN unused here.
  python3 frida_metasec_dump.py <device_host:port> <bundle_id> <out_file>
e.g. python3 frida_metasec_dump.py 192.168.1.148:27042 com.lemon.lvoverseas out.txt
"""
import frida, sys, time
DEV = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1:27042"
IDENT = sys.argv[2] if len(sys.argv) > 2 else "com.lemon.lvoverseas"
OUT = sys.argv[3] if len(sys.argv) > 3 else "metasec_runtime.txt"

dev = frida.get_device_manager().add_remote_device(DEV)
apps = dev.enumerate_applications()
m = [a for a in apps if a.identifier == IDENT] or [a for a in apps if IDENT.split('.')[-1] in a.identifier.lower()]
if not m:
    print("app not found; sample ids:", [a.identifier for a in apps[:20]]); sys.exit(1)
IDENT = m[0].identifier; print("target", IDENT, flush=True)
for p in dev.enumerate_processes():
    if IDENT.split('.')[-1] in p.name.lower():
        try: dev.kill(p.pid)
        except: pass
time.sleep(1)
pid = dev.spawn([IDENT]); s = dev.attach(pid)
JS = r"""
var NEEDLES=[".iphonems","msmodel_captcha","msmodel_","/ri/report","/ms/dyn/check","SettingsEncrypt",
 "PBStringEncrypt","secdeviceid","InitMSRisk","RiskDetect","byteVMMain","oec_dyn_sign","dyn_seed",
 "dyn_deviceid","SaveSensorData","/var/jb","x-metasec","mssdk","FullFaceDetect","safetyNet",
 "process_dylds",".msp_",".mss_",".msf3_","DoReportRiskInfo","app_package_name","device_fingerprint"];
function hexpat(s){var h=[];for(var i=0;i<s.length;i++)h.push(('0'+s.charCodeAt(i).toString(16)).slice(-2));return h.join(' ');}
function around(base,sz,off){var lo=off;while(lo>0&&off-lo<256){var b;try{b=base.add(lo-1).readU8();}catch(e){break;}if(b<0x20||b>=0x7f)break;lo--;}
 var hi=off;while(hi<sz&&hi-off<256){var b;try{b=base.add(hi).readU8();}catch(e){break;}if(b<0x20||b>=0x7f)break;hi++;}
 var o='';for(var k=lo;k<hi;k++){try{o+=String.fromCharCode(base.add(k).readU8());}catch(e){break;}}return o;}
function scan(){var t0=Date.now(),seen={},batch=[],total=0,ranges=Process.enumerateRanges('rw-');
 for(var ri=0;ri<ranges.length;ri++){if(Date.now()-t0>25000){send({note:'time budget'});break;}
   var r=ranges[ri];if(r.size>64*1024*1024)continue;
   for(var ni=0;ni<NEEDLES.length;ni++){var hits;try{hits=Memory.scanSync(r.base,r.size,hexpat(NEEDLES[ni]));}catch(e){continue;}
     for(var hi=0;hi<hits.length;hi++){var str;try{str=around(r.base,r.size,hits[hi].address.sub(r.base).toInt32());}catch(e){continue;}
       if(str.length>=3&&!seen[str]){seen[str]=1;batch.push(str);total++;if(batch.length>=50){send({batch:batch});batch=[];}}}}}
 if(batch.length)send({batch:batch});send({done:true,total:total});}
setTimeout(scan,12000);
"""
sc = s.create_script(JS); done = {"f": False}
fh = open(OUT, "a")
def on_msg(msg, data):
    p = msg.get("payload")
    if isinstance(p, dict):
        if "batch" in p:
            for x in p["batch"]: fh.write(x + "\n")
            fh.flush(); print("…+%d" % len(p["batch"]), flush=True)
        elif p.get("done"): done["f"] = True; print("DONE total=%d" % p.get("total", 0), flush=True)
        elif "note" in p: print("note:", p["note"], flush=True)
sc.on("message", on_msg); sc.load(); dev.resume(pid)
for _ in range(120):
    if done["f"]: break
    time.sleep(0.5)
time.sleep(1)
try: s.detach()
except: pass
fh.close()
lines = sorted(set(l.rstrip("\n") for l in open(OUT) if l.strip()))
open(OUT, "w").write("\n".join(lines) + "\n")
print("FINAL unique=%d saved=%s" % (len(lines), OUT), flush=True)
