import importlib.util, sys, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size
B=t10.BASE; BA=slice(B.start,(B.start+B.stop)//2); BB=slice((B.start+B.stop)//2,B.stop)
TAIL=slice(t10.PLAT.stop,None)
def feats(y):  # y: (K,N) ensemble means
    base=y[:,B].mean(1); step=y[:,t10.PLAT].mean(1)-base
    f=dict(base_drift=(y[:,BB].mean(1)-y[:,BA].mean(1))/step,
           tail=(y[:,TAIL].mean(1)-y[:,t10.PLAT].mean(1))/step,
           at_T0=(y[:,int(T0*FS)]-base)/step,
           pre=(y[:,int(T0*FS)-1]-base)/step)
    return f
if __name__=="__main__":
    rng=np.random.default_rng(11)
    for sn in (0.02,0.05):
        for M in (10,20):
            ys=[]
            for _ in range(M):
                y=t10.chain(t10.noise_trials(1000)); st=(y[:,int((T0+.35)*FS):].mean(1)-y[:,:int(T0*FS)].mean(1)).mean()
                ys.append(y+rng.standard_normal(y.shape)*sn*st)
            m=np.mean(ys,0); f=feats(m)
            print(sn,M,{k:(round(float(np.abs(v).max()),4),round(float(np.abs(v).mean()),4)) for k,v in f.items()})
