import sys,re
f,pat=sys.argv[1],sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 250
t=open(f).read()
for m in re.finditer(pat,t,flags=re.I):
    s=max(0,m.start()-w); print('...',t[s:m.end()+w],'\n')
