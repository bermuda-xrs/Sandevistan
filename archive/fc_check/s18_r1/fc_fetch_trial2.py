"""FC only: fetch Day-1 Session-1 Trial-2 members (Tasks 1-3, S1-S6) from Zenodo GRASP_S<k>.zip via HTTP Range,
to build a same-day/same-placement trial-to-trial reference (Trial 1 vs Trial 2). Writes to scratch only; CRC32 verified."""
import urllib.request, struct, zlib, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
REC="15077957"; OUT="/workspace/fc_check/s18_r1/scratch/trial2"
rec=json.load(open("/workspace/fc_check/s18_r1/raw/zenodo_rec_15077957.json")); sizes={f["key"]:f["size"] for f in rec["files"]}
UA={"User-Agent":"FactCheckerBot/1.0 (read-only verification)"}
def rng(url,a,b,tries=6):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={**UA,"Range":f"bytes={a}-{b}"}),timeout=180).read()
        except Exception as e: print("retry",url[-20:],a,e,flush=True); time.sleep(10)
    raise RuntimeError("fail")
def cd(k):
    url=f"https://zenodo.org/api/records/{REC}/files/GRASP_S{k}.zip/content"; size=sizes[f"GRASP_S{k}.zip"]
    tail=rng(url,size-65558,size-1); j=tail.rfind(b"PK\x06\x07"); z64=struct.unpack("<Q",tail[j+8:j+16])[0]
    z=rng(url,z64,z64+55); cds,cdo=struct.unpack("<Q",z[40:48])[0],struct.unpack("<Q",z[48:56])[0]
    c=rng(url,cdo,cdo+cds-1); out={}; p=0
    while c[p:p+4]==b"PK\x01\x02":
        meth=struct.unpack("<H",c[p+10:p+12])[0]; crc,cs,us=struct.unpack("<III",c[p+16:p+28]); fl,xl,cl=struct.unpack("<HHH",c[p+28:p+34]); off=struct.unpack("<I",c[p+42:p+46])[0]
        name=c[p+46:p+46+fl].decode(); x=c[p+46+fl:p+46+fl+xl]; q=0
        while q+4<=len(x):
            hid,hl=struct.unpack("<HH",x[q:q+4]); d=x[q+4:q+4+hl]
            if hid==1:
                v=[struct.unpack("<Q",d[t:t+8])[0] for t in range(0,len(d)-len(d)%8,8)]; i=0
                if us==0xFFFFFFFF: us=v[i]; i+=1
                if cs==0xFFFFFFFF: cs=v[i]; i+=1
                if off==0xFFFFFFFF: off=v[i]; i+=1
            q+=4+hl
        out[os.path.basename(name)]=(meth,crc,cs,us,off); p+=46+fl+xl+cl
    return url,out
def get(job):
    url,name,(meth,crc,cs,us,off)=job; dst=f"{OUT}/{name}"
    if os.path.exists(dst) and os.path.getsize(dst)==us: return name,"cached"
    h=rng(url,off,off+29); fl,xl=struct.unpack("<HH",h[26:30]); start=off+30+fl+xl
    buf=bytearray(); pos=start; end=start+cs-1; CH=8<<20
    while pos<=end:
        b=rng(url,pos,min(pos+CH-1,end)); buf+=b; pos+=len(b)
    data=zlib.decompress(bytes(buf),-15) if meth==8 else bytes(buf)
    ok=(zlib.crc32(data)==crc and len(data)==us)
    if ok: open(dst,"wb").write(data)
    return name,f"crc_ok={ok} size={len(data)}"
jobs=[]
for k in range(1,7):
    url,lst=cd(k)
    for t in (1,2,3):
        n=f"S{k}_Day1_Session1_Task{t}_Trial2.mat"; jobs.append((url,n,lst[n]))
print("jobs",len(jobs),"compressed MB",sum(j[2][2] for j in jobs)/1e6,flush=True)
with ThreadPoolExecutor(3) as ex:
    for n,r in ex.map(get,jobs): print(n,r,flush=True)
print("TRIAL2_DONE",flush=True)
