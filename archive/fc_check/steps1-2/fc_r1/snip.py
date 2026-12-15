import re,html,sys
def txt(f):
    s=open(f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)))
f=sys.argv[1]; t=txt(f); w=int(sys.argv[2])
for k in sys.argv[3:]:
    ms=list(re.finditer(k,t,flags=re.I))
    for m in ms[:3]: print(f"[{k}] …{t[max(0,m.start()-w):m.start()+w]}…\n")
    if not ms: print(f"[{k}] NONE\n")
