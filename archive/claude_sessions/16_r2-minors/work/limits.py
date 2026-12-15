import importlib.util, sys, numpy as np
root="/workspace/sv-r2minors"
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def run(tr,sd=0.0): return np.tile(tr,(10,1))+np.random.default_rng(1).standard_normal((10,N))*sd
for ms in (2,4,5,6,8,12):
    x=run(ramp(150,150),0.01); i=int(round((T0+.01)*FS)); x[0,i:i+int(ms*FS/1e3)]=8.0
    r=t10.assist_arrived(x); print(f"spike burst {ms} ms in 1 of 10 repeats at 10 ms: {r['status']} t50 {r['t50']}")
# masking: 6 repeats arrive at 20 ms, 4 at 300 ms
x=np.array([ (tm>=T0+0.02)*1.0]*6+[(tm>=T0+0.3)*1.0]*4); r=t10.assist_arrived(x); print("masking 6x20+4x300:",r['status'],r['t50'])
