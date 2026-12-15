import urllib.request, json, os, sys, time
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) FactCheck/1.0","Accept":"application/json, text/html;q=0.9"}
os.makedirs("raw",exist_ok=True)
def get(name,url,accept=None):
    h=dict(UA)
    if accept: h["Accept"]=accept
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=40); b=r.read(); code=r.status
    except Exception as e:
        b=str(e).encode(); code=getattr(e,'code','ERR')
    open(f"raw/{name}","wb").write(b); print(name,code,len(b),url); return code,b
T=[l.split(None,1) for l in open(sys.argv[1]).read().splitlines() if l.strip()]
for n,u in T: get(n,u.strip()); time.sleep(4)
