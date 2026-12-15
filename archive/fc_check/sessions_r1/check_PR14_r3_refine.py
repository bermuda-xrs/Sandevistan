"""FC round 3: refine the 41-k sweep rows that pass by < 0.002 ms (and the 5 fails) on a 4001 x 512 x 512 grid
(phase x joint mount x pivot mount), FC's own worst() (check_PR14_r2_budget.py); and the k at the sweep midpoint."""
import numpy as np
from multiprocessing import Pool
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_budget.py").read()
exec(src.split("tpart = (1 / 15000")[0])
KLO, KHI = 0.7344681196147431, 1.2655318803852569
ks = np.linspace(KLO, KHI, 41)
print(f"midpoint k = {ks[20]!r}, k-1 = {ks[20]-1:.3e}")
def job(k): return (k,) + worst(float(k), nph=4001, nm=512)
if __name__ == "__main__":
    sel = [ks[i] for i in (3, 6, 9, 12, 18, 23, 26, 29, 37, 40)]   # 0.7743 0.8141 0.8540 0.8938 0.9734 1.0398 1.0797 1.1195 1.2257 1.2655
    with Pool(7) as P: rr = P.map(job, sel)
    for k, a, b in rr: print(f"  k {k:.4f}: 4001x512x512 crossing {a:.5f} ms -> {'FAIL' if a > U_t else 'pass'} (U_t {U_t:.5f}); drop {b:.5f}")
