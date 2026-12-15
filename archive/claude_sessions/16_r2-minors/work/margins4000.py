"""Margins of the round-2 guard on the 4000 committed synthetic runs (the draws behind docs/t10/t10_criterion.*):
runs t10_protocol.main() with a recording wrapper around guard(). SYNTHETIC."""
import importlib.util, sys, tempfile, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
rec=[]; orig=t10.guard
def g(y,*a,**k):
    r=orig(y,*a,**k)
    if len(y)==1000: rec.append(dict(step=r["step"].copy(),tail=r["tail"].copy(),start=r["start"].copy(),drift=r["drift"].copy(),valid=r["valid"].copy(),sd=r["base_sd"].copy()))
    return r
t10.guard=g
t10.rng=np.random.default_rng(7)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): t10.main(tempfile.mkdtemp())
print("guard calls with 1000 rows:",len(rec))
for n,k in (("record-end vs plateau |tail|/step","tail"),("T0 sample |offset|/step","start"),("plateau halves |drift|/step","drift")):
    m=max(float(np.max(np.abs(r[k])/r["step"])) for r in rec); print(f"max {n}: {m:.4f}  headroom to tolerance: {(0.10 if k=='start' else 0.15)/m:.2f}x")
print("INVALID:",sum(int((~r['valid']).sum()) for r in rec),"of",sum(len(r['valid']) for r in rec))
print("min step/baseline SD:",min(float((r['step']/r['sd']).min()) for r in rec))
