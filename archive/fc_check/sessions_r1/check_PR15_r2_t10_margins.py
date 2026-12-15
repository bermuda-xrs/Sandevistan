"""FC: largest |T0 offset|/step and |tail|/step on the author's OWN 4000 committed synthetic runs: run t10_protocol.main()
at 8210348 with guard() wrapped to record its outputs (outputs written to scratch). SYNTHETIC."""
import importlib.util, sys, tempfile, numpy as np, hashlib, os
p = "/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head/scripts/t10_protocol.py"
s = importlib.util.spec_from_file_location("t10m", p); T = importlib.util.module_from_spec(s); s.loader.exec_module(T)
rec = []; g0 = T.guard
def g(y, *a, **k):
    r = g0(y, *a, **k); rec.append((np.abs(r["start"]) / np.abs(r["step"]), np.abs(r["tail"]) / np.abs(r["step"]), len(y))); return r
T.guard = g
d = tempfile.mkdtemp(); T.main(d)
big = [x for x in rec if x[2] >= 1000]
print("guard calls with >=1000 rows:", len(big), "rows", [x[2] for x in big])
for st, tl, n in big: print(f"  max |T0 off|/step {st.max():.4f}  max |tail|/step {tl.max():.4f}")
print("ALL: max T0 off/step %.4f, max tail/step %.4f" % (max(x[0].max() for x in big), max(x[1].max() for x in big)))
print({f: hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()[:16] for f in sorted(os.listdir(d))})
