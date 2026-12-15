"""FC PR #17 round 1: independent recount of the 41-k crossing sweep (joint - pivot, two 17-bit channels, PR #9 chain).
Independent side = FC's own drop model (Radau) and worst() from FC's PR #14 code (check_PR14_r3_budget.py), PR #9
budget read by `git show 335d4e58:docs/ba15_numbers.json` from a fresh clone. Grids: the PR's coarse 401x64x64 and its
fine 4001x512x512, all 41 k. Then a diff against the author's committed results/angle_detector_risk.json (r3.sweep,
r3.sweep_fine) at head a32f2058."""
import json, sys, time
import numpy as np
from multiprocessing import Pool
FCROOT = "/workspace/fc_check/pr17_r1"
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_budget.py").read()
src = src.replace('REPO = f"{FC}/src_PR14_r3/repo"', f'REPO = "{FCROOT}/repo"')
exec(src.split("tpart = (1 / 15000")[0])  # model, PR #9 budget, worst()
KLO, KHI = 0.7344681196147431, 1.2655318803852569
def job(a):
    kv, nph, nm = a
    t = time.time(); r = worst(kv, nph=nph, nm=nm); return (kv, nph, nm) + r + (time.time() - t,)
if __name__ == "__main__":
    ks = np.linspace(KLO, KHI, 41)
    A = json.load(open(f"{FCROOT}/wt_head/results/angle_detector_risk.json"))["r3"]
    aks = [r["k"] for r in A["sweep"]["rows"]]
    print(f"U_t {U_t:.10f} ms; guard {GU:.10f} deg; author k grid == FC k grid: max |dk| {max(abs(a-b) for a,b in zip(aks, ks)):.2e}")
    jobs = [(float(k), 401, 64) for k in ks] + [(float(k), 4001, 512) for k in ks]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as P:
        rr = P.map(job, jobs, chunksize=1)
    co = {round(r[0], 12): r for r in rr if r[1] == 401}; fi = {round(r[0], 12): r for r in rr if r[1] == 4001}
    acr = A["sweep"]["rows"]; afr = A["sweep_fine"]["rows"]
    print("k | FC 401x64 | author 401x64 | d | FC 4001x512 | author 4001x512 | d | FC result fine")
    mx_dc = mx_df = 0.0; fcf = []; fcc = []
    for i, k in enumerate(ks):
        c = co[round(float(k), 12)]; f = fi[round(float(k), 12)]
        ac = acr[i]["t10_err_max_ms"]; af = afr[i]["t10_err_max_ms"]
        mx_dc = max(mx_dc, abs(c[3] - ac)); mx_df = max(mx_df, abs(f[3] - af))
        if f[3] > U_t: fcf.append(round(float(k), 4))
        if c[3] > U_t: fcc.append(round(float(k), 4))
        print(f"  {k:.4f} | {c[3]:.8f} | {ac:.8f} | {c[3]-ac:+.1e} | {f[3]:.8f} | {af:.8f} | {f[3]-af:+.1e} | {'FAIL' if f[3] > U_t else 'pass'}"
              f"{'  fine<coarse' if f[3] < c[3] - 1e-12 else ''}")
    fw = max(fi.values(), key=lambda r: r[3]); cw = max(co.values(), key=lambda r: r[3])
    print(f"FC coarse: {len(fcc)}/41 fail at {fcc}; max {cw[3]:.8f} ms at k {cw[0]:.4f}")
    print(f"FC fine:   {len(fcf)}/41 fail at {fcf}; max {fw[3]:.8f} ms at k {fw[0]:.4f}")
    print(f"author coarse: {A['sweep']['n_t10_fail']}/41 at {[round(x,4) for x in A['sweep']['fail_ks']]}; max {A['sweep']['t10_max_ms']:.8f} at k {A['sweep']['t10_max_k']:.4f}")
    print(f"author fine:   {A['sweep_fine']['n_t10_fail']}/41 at {[round(x,4) for x in A['sweep_fine']['fail_ks']]}; max {A['sweep_fine']['t10_max_ms']:.8f} at k {A['sweep_fine']['t10_max_k']:.4f}; n_coarse_only_fail {A['sweep_fine']['n_coarse_only_fail']}; grid '{A['sweep_fine']['grid']}'")
    print(f"max |FC - author|: coarse {mx_dc:.2e} ms, fine {mx_df:.2e} ms")
    print(f"phase grids nested? 401 vs 4001 endpoint=False: 4001 % 401 = {4001 % 401} (nested only if 0); mounts 512 % 64 = {512 % 64}")
    nlow = [(round(float(k),4)) for k in ks if fi[round(float(k),12)][3] < co[round(float(k),12)][3] - 1e-12]
    print(f"k where FC fine < FC coarse (non-nesting can lower a max): {nlow}")
    lb = A["lattice_bound_ms"]["two_channel"]
    print(f"fine max <= lattice bound {lb:.6f}: {fw[3] <= lb}; worst fine margin over U_t {fw[3]-U_t:.3e} ms; smallest failing margin {min(r[3]-U_t for r in fi.values() if r[3]>U_t):.3e} ms")
    json.dump({"coarse": {str(k): v[3] for k, v in co.items()}, "fine": {str(k): v[3] for k, v in fi.items()}}, open(f"{FCROOT}/fc/fc_pr17_sweep.json", "w"), indent=1)
    print(f"elapsed per fine k (s): mean {np.mean([r[5] for r in fi.values()]):.0f}")
