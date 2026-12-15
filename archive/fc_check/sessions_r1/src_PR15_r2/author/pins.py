import importlib.util, numpy as np
root="/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head"
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size; REPS=10
def step_at(a,s=1.0): return s*(tm>=T0+a/1e3)
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
def T(tr): return np.tile(tr,(REPS,1))
def show(l,x):
    r=t10.assist_arrived(x); print(f"{l:55s} {r['status']:8s} t50 {r['t50']:7.2f} start {r['start_offset']/r['step']:+.4f} tail {r['tail_drift']/r['step']:+.4f} {[q[:28] for q in r['reasons']]}")
for f in (0.12,0.13,0.14,0.16,0.17,0.18): show(f"late {f} at 560",T(step_at(20,1-f)+step_at(560,f)))
show("late drop -0.3 at 560",T(step_at(20,1.0)+step_at(560,-0.3)))
show("pulse 551-560 amp 1.0",T(step_at(20)+1.0*((tm>=T0+.551)&(tm<T0+.561))))
st=step_at(20)+0.12*(tm>=T0+0.45)+0.11*(tm>=T0+0.55)
show("staircase",T(st))
for d in (-8,-12): show(f"rise {d}/100",T(ramp(d,100)))
x=T(ramp(20,100)); i=int(round(T0*FS)); x[0,i]=1.5; show("glitch 1.5 at T0 sample",x)
x=T(ramp(20,100)); x[0,i-1]=1.5; show("glitch 1.5 at T0-1",x)
x=T(ramp(20,100)); x[0,i+1]=1.5; show("glitch 1.5 at T0+1",x)
show("floor exact 0.5",T(0.5*(tm>=T0+0.02)))
def shelf(s):
    tr=1.0*(tm>=T0+0.1)+s*((tm>=T0+0.01)&(tm<T0+0.1)); tr=tr.copy(); tr[int(round((T0+0.01)*FS))]=0.8; return T(tr)
for s in (0.30,0.375,0.40): show(f"shelf {s}",shelf(s))
x=T(ramp(20,100)); x[:,int(round((T0+.01)*FS))]=0.45; show("blip .45 all repeats",x)
def burst(ms,amp=8.0):
    x=T(ramp(150,150)); i=int(round((T0+.01)*FS)); x[0,i:i+int(round(ms*FS/1e3))]=amp; return x
for ms in (4,5,6): show(f"burst {ms} ms",burst(ms))
show("spike 1000x",burst(0.5,1000.0))
