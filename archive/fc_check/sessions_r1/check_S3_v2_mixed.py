"""FC round 2: what 'exp 10/40 mixed' rests on. Inputs: check_S3_diag_out.txt (author MlRamp unfiltered / full)
and check_S3_out.txt section 8 (FC own fitter). Implied FP via nct, design subject-mean SD 8.907, 16 subj."""
import re, numpy as np
from scipy import stats
tc = stats.t.ppf(.95, 15); sd = np.sqrt(8**2 + 6**2/3 + 10**2/30)
fp = lambda b: stats.nct.sf(tc, 15, b / (sd / 4))
P = lambda *a: print(*a)
d = {}
for l in open("check_S3_diag_out.txt"):
    m = re.match(r"(\w+)\s+(\d+) SNR (\d) \| ([+-][\d.]+) ± ([\d.]+) .*\| ([+-][\d.]+) ± ([\d.]+)", l)
    if m: d[(m[1], int(m[2]), int(m[3]))] = tuple(float(m[i]) for i in range(4, 8))
own = {}
for l in open("check_S3_v2_out.txt"):
    m = re.match(r"(\w+)\s+(\d+) SNR\s+(\d+) \| ([+-][\d.]+) ± ([\d.]+)", l)
    if m: own[(m[1], int(m[2]), int(m[3]))] = (float(m[4]), float(m[5]))
P("cell | full pipeline err (z, implied FP) | author MlRamp unfiltered err (z, FP) | FC own fitter err (z, FP)")
for c in [("exp", r, q) for r in (10, 20, 30, 40, 80) for q in (3, 5)]:
    def f(v):
        if v is None: return "not run"
        e, se = v; return f"{e:+.2f}±{se:.2f} (z {e/se:+.1f}, FP {fp(-e):.3f})"
    a = d.get(c); P(f"{c} | {f(a[:2]) if a else 'not run'} | {f(a[2:]) if a else 'not run'} | {f(own.get(c))}")
P("diag rises present:", sorted({k[1] for k in d}), "| FC own fitter exp cells:", sorted(k for k in own if k[0] == "exp"))
P("main-grid rises (sim CELLS):", (10, 20, 30, 40, 80))
P(f"trip-level bias (FP 0.063): {__import__('scipy').optimize.brentq(lambda b: fp(b) - .063, 0, 5):.3f} ms")
