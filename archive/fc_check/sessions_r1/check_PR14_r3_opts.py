"""FC round 3: do the passing options pass across the whole 46.3 mm k-range, not only at k_lo / 1.0001 / k_hi?
41 k, grid 1001 phases x 96 x 96 mounts (as the PR's option grid), FC's own worst() (check_PR14_r2_budget.py)."""
import numpy as np
from multiprocessing import Pool
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_budget.py").read()
exec(src.split("tpart = (1 / 15000")[0])
ks = np.linspace(0.7344681196147431, 1.2655318803852569, 41)
OPTS = {"pivot 18 bit": dict(qp=Q17 / 2), "both 18 bit": dict(qj=Q17 / 2, qp=Q17 / 2), "20 kHz": dict(fs=20000.0), "latency 0": dict(lat=0.0), "interp": dict(interp=True)}
def job(a):
    lab, k = a; return (lab, k) + worst(float(k), nph=1001, nm=96, **OPTS[lab])
if __name__ == "__main__":
    with Pool(7) as P: rr = P.map(job, [(l, k) for l in OPTS for k in ks])
    for l in OPTS:
        r = [x for x in rr if x[0] == l]; ft = [round(x[1], 4) for x in r if x[2] > U_t]; fd = [round(x[1], 4) for x in r if -x[3] > GU]
        print(f"  {l:13s}: crossing max {max(x[2] for x in r):.5f} ms at k {max(r, key=lambda x: x[2])[1]:.4f} (fails at {ft}); drop-at-200 min {min(x[3] for x in r):.5f} (fails at {len(fd)} k) -> {'passes at all 41 k' if not ft and not fd else 'FAILS somewhere'}")
