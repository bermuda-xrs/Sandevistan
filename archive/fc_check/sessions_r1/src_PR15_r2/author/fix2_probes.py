"""Probes behind the fix-round-2 doc statements (head of fix/fc-r2-minors). SYNTHETIC, noise-free unless stated."""
import importlib.util, numpy as np
root="/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head"
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
tm,T0,FS=t10.tm,t10.T0,t10.FS; N=tm.size
def step_at(a,s=1.0): return s*(tm>=T0+a/1e3)
def ramp(d,r,s=1.0): return s*np.clip((tm-T0-d/1e3)/(r/1e3),0,1)
T=lambda tr: np.tile(tr,(10,1))
print("-- blind span: 40 % at 20 ms + 60 % at X ms (size 2, above the floor)")
for X in (580,585,590,592,594,595,596,597,598,599):
    r=t10.assist_arrived(T(step_at(20,.8)+step_at(X,1.2))); print(f"  X={X} ms: {r['status']} t50 {r['t50']:.2f} tail/step {r['tail_drift']/r['step']:+.3f}")
print("-- ramp -D/100 (torque starts D ms before T0): clean t50 after T0 from the ramp itself, status")
for D in (5,8,9,10,11,12,15,30):
    tr=ramp(-D,100); fin=tr[-1]; true=(tm[np.argmax(tr>=0.5*fin)]-T0)*1e3
    r=t10.assist_arrived(T(tr)); print(f"  D={D:2d}: offset/step {r['start_offset']/r['step']:.4f} {r['status']:8s} measured t50 {r['t50']:.2f} ms; half of final value reached {true:.2f} ms after T0")
print("-- spike on a rising trace: ramp 40/140 (true t50 110 ms after T0: FAIL), 1 repeat x8 for 1 sample at X ms")
base=t10.assist_arrived(T(ramp(40,140))); print("  no spike:",base['status'],round(base['t50'],2))
for X in (60,70,80,85,90,93,95,100):
    x=T(ramp(40,140)); x[0,int(round((T0+X/1e3)*FS))]=8.0; r=t10.assist_arrived(x); print(f"  spike at {X} ms: {r['status']} t50 {r['t50']:.2f}")
print("-- T0 sample glitch: 1.0x / 1.5x the step in 1 of 10 repeats on a valid ramp 20/100")
for amp in (0.9,1.0,1.5):
    for o in (-1,0,1):
        x=T(ramp(20,100)); x[0,int(round(T0*FS))+o]=amp; r=t10.assist_arrived(x); print(f"  amp {amp} at T0{o:+d}: {r['status']} (offset/step {r['start_offset']/r['step']:+.3f})")
