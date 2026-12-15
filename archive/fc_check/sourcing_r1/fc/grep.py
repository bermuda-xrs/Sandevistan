import re,sys
def grep(f,pats,w=220,maxn=4):
    t=open(f,errors='ignore').read().replace('\n',' ')
    for p in pats:
        ms=list(re.finditer(p,t,re.I))
        print(f"--- {f} /{p}/ {len(ms)} hits")
        for m in ms[:maxn]:
            print("   ...",t[max(0,m.start()-w):m.end()+w])
if __name__=="__main__":
    f=sys.argv[1]; w=int(sys.argv[2]); n=int(sys.argv[3]); grep(f,sys.argv[4:],w,n)
