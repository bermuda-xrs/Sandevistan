"""FC: which force sampling rate aligns force with the EMG envelope? 200 Hz fixed vs len/30 s (author)."""
import numpy as np, scipy.io as sio, scipy.signal as ss
B="/workspace/datasets/cemhsey/raw-data"
for n in ["S5/S5_Day1_Session1_Task3_Trial1","S5/S5_Day3_Session1_Task3_Trial1","S4/S4_Day1_Session1_Task3_Trial1","S4/S4_Day10_Session1_Task3_Trial1","S1/S1_Day1_Session1_Task3_Trial1"]:
    d=sio.loadmat(f"{B}/{n}.mat",squeeze_me=True); e=np.asarray(d["data_sEMG"],float); f=np.asarray(d["data_force"],float).ravel()
    sos=ss.butter(4,[20,500],btype="bandpass",fs=2048,output="sos"); y=ss.sosfilt(sos,e,axis=1)
    env=np.sqrt(np.mean(y[:, :61500].reshape(320,-1,205)**2,axis=2)).mean(0)  # ~0.1 s bins
    t=(np.arange(len(env))+0.5)*205/2048
    res={}
    for lab,fs in [("200Hz",200.0),("len/30",len(f)/30.0)]:
        tf=np.arange(len(f))/fs; fi=np.interp(t,tf,f,right=np.nan); ok=~np.isnan(fi)
        res[lab]=round(float(np.corrcoef(env[ok],fi[ok])[0,1]),4)
    # best lag/rate search
    best=max(((np.corrcoef(env, np.interp(t,np.arange(len(f))/fs,f))[0,1],fs) for fs in np.arange(180,240,0.5)))
    print(n, "n_force",len(f), res, "best fs %.1f r=%.4f"%(best[1],best[0]))
