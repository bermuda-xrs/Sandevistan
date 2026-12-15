"""FC round 3, PR #14 @ 6c7069e: own recount of the 41-k crossing sweep across the 46.3 mm range and the k-sensitivity
table, on the PR's coarse grid AND on finer grids (a grid max is only a lower bound of the sup), plus the
lattice-aware bounds (pint units). Own drop model and worst() from check_PR14_r2_budget.py (FC's round-2 code), with
the window widened to 1.0 ms. Inputs: PR #9 budget from git show 335d4e58 (= main)."""
import sys, math, json
import numpy as np, pint
from multiprocessing import Pool
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_budget.py").read()
exec(src.split("tpart = (1 / 15000")[0])        # model, PR #9 budget, worst()
ureg = pint.UnitRegistry()
KLO, KHI = 0.7344681196147431, 1.2655318803852569
def job(a):
    kv, nph, nm = a; return (kv, nph, nm) + worst(kv, nph=nph, nm=nm)
if __name__ == "__main__":
    ks = np.linspace(KLO, KHI, 41)
    grids = [(401, 64), (2001, 128), (1001, 256)]
    res = {}
    with Pool(7) as P:
        for nph, nm in grids:
            res[(nph, nm)] = P.map(job, [(float(k), nph, nm) for k in ks])
    print(f"U_t {U_t:.7f} ms; guard {GU:.7f} deg")
    for g, rows in res.items():
        f = [r for r in rows if r[3] > U_t]
        print(f"grid {g[0]} phases x {g[1]}x{g[1]} mounts: max {max(r[3] for r in rows):.5f} ms at k {max(rows, key=lambda r: r[3])[0]:.4f}; "
              f"fail {len(f)}/41 at k {[round(r[0],4) for r in f]}; drop-at-200 min {min(r[4] for r in rows):.5f} max {max(r[4] for r in rows):.5f}; "
              f"k != 1 rows all -0.02630: {all(abs(r[4]+0.02630)<5e-6 for r in rows if abs(r[0]-1)>1e-9)}")
    print("per k (ms): k | 401x64 | 2001x128 | 1001x256 | max over grids | result")
    nf = 0
    for i, k in enumerate(ks):
        v = [res[g][i][3] for g in grids]; m = max(v); nf += m > U_t
        print(f"  {k:.4f} | {v[0]:.5f} | {v[1]:.5f} | {v[2]:.5f} | {m:.5f} | {'FAIL' if m > U_t else 'pass'}{'  (near: within 0.001 ms)' if abs(m-U_t) < 1e-3 and m <= U_t else ''}")
    print(f"fail count, max over the three grids: {nf}/41")
    print("k-sensitivity near k_lo (2001x128 and 1001x256):")
    with Pool(7) as P:
        kk = [KLO + d for d in (0.0, 1e-6, 1e-5, 0.7345 - KLO, 1e-4)]
        a = P.map(job, [(k, 2001, 128) for k in kk]); b = P.map(job, [(k, 1001, 256) for k in kk])
    for x, y in zip(a, b): print(f"  k {x[0]:.7f} (dk {x[0]-KLO:+.1e}): {x[3]:.5f} / {y[3]:.5f} ms -> {'FAIL' if max(x[3],y[3]) > U_t else 'pass'}")
    print("named rows at 1001x256 (PR table uses 2001x128):")
    with Pool(7) as P:
        nr = P.map(job, [(k, 1001, 256) for k in (KLO, 0.7345, 1.0001, KHI, 1.2655, k_hi)])
    for r in nr: print(f"  k {r[0]:.7f}: {r[3]:.5f} ms ({'FAIL' if r[3] > U_t else 'pass'}), drop {r[4]:.5f}")
    # lattice-aware bounds with units
    w = w10 * ureg.deg / ureg.s; q17 = 360 / 2**17 * ureg.deg; lim = 10 * ureg.deg
    def lb(fs=15000, qj=q17, qp=q17, lat=LAT, pivot=True):
        tp = (1 / (fs * ureg.Hz) + lat * ureg.s + SK * ureg.s)
        if pivot:
            st = min(qj, qp); n = math.ceil((lim / st).m_as("") - 1e-12); need = n * st + qj  # dm<10 -> dm<=(n-1)st, d < dm+qj+qp
            need = (n - 1) * st + qj + qp
        else:
            n = math.ceil((lim / qj).m_as("") - 1e-12); need = n * qj
        return (tp + (need - lim) / w).to("ms").m
    print(f"lattice-aware bounds (ms): 17/17 {lb():.5f}; one channel {lb(pivot=False):.5f}; pivot 18 {lb(qp=q17/2):.5f}; both 18 {lb(qj=q17/2, qp=q17/2):.5f}; 20 kHz {lb(fs=20000):.5f}; latency 0 {lb(lat=0.0):.5f}")
    print(f"loosening: U_t+q/w10 gov {(U_t*ureg.ms + q17/w).to('ms').m:.5f} ms; PR9 basis w10_min {BUD['w10_min']:.3f}: {(U_t*ureg.ms + q17/(BUD['w10_min']*ureg.deg/ureg.s)).to('ms').m:.5f} ms; guard+q {GU+q17.m:.5f} deg")
    print(f"Rev C 0.1 deg / guard = {0.1/GU:.3f}")
