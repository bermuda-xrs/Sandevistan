import glob, re, numpy as np, scipy.io as sio, csv
B="/workspace/datasets/cemhsey/raw-data"; out={1:[],2:[],3:[]}
for p in sorted(glob.glob(B+"/S*/S*_Day[12]_Session1_Task*_Trial1.mat")):
    s,d,ses,t=map(int,re.search(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)",p).groups())
    m=sio.loadmat(p,variable_names=["data_force"],squeeze_me=True); f=np.asarray(m["data_force"],float).ravel()
    if len(f)<3000: continue
    fs=200.0; out[t].append(np.median(f[int(12*fs):int(18*fs)]))
print({t:(len(v),round(float(np.median(v)),4)) for t,v in out.items()})
# session-2 rms_dlog median from per_day
rows=[r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_day.csv")) if r["kind"]=="within_day1_ses2_vs_ses1"]
x=np.array([float(r["rms_dlog"]) for r in rows]); print("ses2 n",len(x),"median %.3f min %.3f max %.3f"%(np.median(x),x.min(),x.max()))
# S6 D11 T2 force ratio, matched rows etc from per_task
pt=[r for r in csv.DictReader(open("scratch/author_tree/results/cemhsey/per_task.csv")) if r["kind"]=="vs_day1"]
print(pt[0].keys())
r=[r for r in pt if int(r["subject"])==6 and int(r["day"])==11 and int(r["task"])==2][0]; print({k:r[k] for k in r if "force" in k or k in("gain_log","rms_dlog")})
fr=np.array([float(r["force_ratio"]) for r in pt]); bad=np.abs(fr-1)>0.10; print("rows",len(fr),"mismatch",bad.sum(),"ratio range of mismatch %.3f-%.3f"%(fr[bad].min(),fr[bad].max()),"all S6:",set(int(r["subject"]) for r,b in zip(pt,bad) if b),"tasks",sorted(set(int(r["task"]) for r,b in zip(pt,bad) if b)), "max|ratio-1| outside S6 %.3f"%max(abs(float(r["force_ratio"])-1) for r in pt if int(r["subject"])!=6))
