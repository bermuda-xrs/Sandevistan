"""Addendum (after diff): upward scale error a=1.4 vs anchor cap and q gate. SeedSequence.spawn only."""
import numpy as np, importlib.util
spec=importlib.util.spec_from_file_location("m","fc_n2_r2_check.py")
src=open("fc_n2_r2_check.py").read().split('print("="*72); print("D.')[1]
exec_ns={}
exec('import numpy as np\nfrom scipy.signal import lfilter\nss=np.random.SeedSequence(2026112803)\nprint("D.'+src.split('print("q gate, threshold')[0].split('N=4000')[0], exec_ns)
slopes=exec_ns['slopes']; ss=np.random.SeedSequence(2026112803)
for a in [1.2,1.4]:
    q=(a/(1+a))/0.5; print(f"a={a}: kappa at anchor gain {a}, share {a/(1+a):.3f} (cap g<=1 does not bound kappa); exact q={q:.3f}")
    for tc in [0,0.3]:
        mb=slopes(1.0,1.0,240,.2,tc,.15,4000,np.random.default_rng(ss.spawn(1)[0])); qn=slopes(a,1.0,240,.2,tc,.15,4000,np.random.default_rng(ss.spawn(1)[0]))/mb
        print(f"   tau_c {tc}: P(q within 1+-0.15, i.e. read as 'task change'/no action) {np.mean(np.abs(qn-1)<=0.15):.3f}; P(q<0.85) {np.mean(qn<0.85):.3f}")
