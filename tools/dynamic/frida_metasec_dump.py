#!/usr/bin/env python3
"""
Robust on-device dump of metasec runtime strings via frida (the "proper method").

Why this works where naive scans fail:
  * runs detached/long; streams hits to the output file incrementally (partial
    progress survives interruption);
  * native Memory.scanSync over rw- ranges for a curated needle set (fast memmem
    in-process, no bulk memory transfer to the host);
  * exact bundle id (avoid substring collisions like "lemon" -> Dreamina);
  * setTimeout + send (no rpc-after-resume race / "script destroyed").

Usage:
  FRIDA_DEV=192.168.1.148:27042 python3 frida_metasec_dump.py com.lemon.lvoverseas out.txt
Then REDACT device identifiers (iid/did/lc_id/logID/0x addrs) before committing —
the raw output contains per-install PII and live request URLs.
"""
import frida, sys, os, time

DEV = os.environ.get("FRIDA_DEV", "192.168.1.148:27042")
IDENT = sys.argv[1] if len(sys.argv) > 1 else "com.lemon.lvoverseas"
OUT = sys.argv[2] if len(sys.argv) > 2 else "metasec_runtime_strings.txt"
NEEDLES = [".iphonems","msmodel_captcha","msmodel_data","/ri/report","/ms/dyn/check",
  "SettingsEncrypt","PBStringEncrypt","secdeviceid","InitMSRisk","RiskDetect","byteVMMain",
  "oec_dyn_sign","dyn_seed","dyn_deviceid","SaveSensorData","/var/jb","x-metasec","mssdk_setting",
  "FullFaceDetect","safetyNet","process_dylds",".msp_",".mss_",".msf3_","DoReportRiskInfo"]

dev = frida.get_device_manager().add_remote_device(DEV)
apps = dev.enumerate_applications()
m = [a for a in apps if a.identifier == IDENT]
if not m:
    print("not installed:", IDENT); sys.exit(1)
for p in dev.enumerate_processes():
    if p.name and IDENT.split(".")[-1][:6] in p.name.lower():
        try: dev.kill(p.pid)
        except Exception: pass
time.sleep(1)
pid = dev.spawn([IDENT]); s = dev.attach(pid)
JS = """
var NE = %r;
function hp(x){var h=[];for(var i=0;i<x.length;i++)h.push(('0'+x.charCodeAt(i).toString(16)).slice(-2));return h.join(' ');}
function around(b,sz,o){var lo=o;while(lo>0&&o-lo<256){var c;try{c=b.add(lo-1).readU8();}catch(e){break;}if(c<0x20||c>=0x7f)break;lo--;}
 var hi=o;while(hi<sz&&hi-o<256){var c;try{c=b.add(hi).readU8();}catch(e){break;}if(c<0x20||c>=0x7f)break;hi++;}
 var r='';for(var k=lo;k<hi;k++){try{r+=String.fromCharCode(b.add(k).readU8());}catch(e){break;}}return r;}
function scan(){var t0=Date.now(),seen={},batch=[],ranges=Process.enumerateRanges('rw-');
 for(var i=0;i<ranges.length;i++){if(Date.now()-t0>25000){send({note:'budget'});break;}
  var r=ranges[i];if(r.size>64*1024*1024)continue;
  for(var n=0;n<NE.length;n++){var hits;try{hits=Memory.scanSync(r.base,r.size,hp(NE[n]));}catch(e){continue;}
   for(var h=0;h<hits.length;h++){var str;try{str=around(r.base,r.size,hits[h].address.sub(r.base).toInt32());}catch(e){continue;}
    if(str.length>=3&&!seen[str]){seen[str]=1;batch.push(str);if(batch.length>=50){send({batch:batch});batch=[];}}}}}
 if(batch.length)send({batch:batch});send({done:true});}
setTimeout(scan,12000);
""" % (NEEDLES,)
sc = s.create_script(JS)
done = {"f": False}; fh = open(OUT, "a")
def on_msg(msg, data):
    p = msg.get("payload")
    if isinstance(p, dict):
        if "batch" in p:
            for x in p["batch"]: fh.write(x + "\n")
            fh.flush(); print("…+%d" % len(p["batch"]), flush=True)
        elif p.get("done"): done["f"] = True; print("SCAN DONE", flush=True)
sc.on("message", on_msg); sc.load(); dev.resume(pid)
for _ in range(120):
    if done["f"]: break
    time.sleep(0.5)
time.sleep(1)
try: s.detach()
except Exception: pass
fh.close()
u = sorted(set(l.rstrip("\n") for l in open(OUT) if l.strip()))
open(OUT, "w").write("\n".join(u) + "\n")
print("FINAL unique=%d saved=%s  (REDACT PII before committing)" % (len(u), OUT), flush=True)
