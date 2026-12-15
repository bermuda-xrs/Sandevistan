"""Audit of the ML ramp kill test (SYNTHETIC). Output: out/audit.txt"""
import glob, json, sys
import numpy as np
from scipy import stats
D = "/workspace/fc_check/sessions_r1/src_S3/author"
sys.path.insert(0, D + "/frozen/scripts")
import ml_ramp_row12_sim as sim
F = sorted(glob.glob(D + "/out/raw/raw_*.npz"))
Z = [dict(np.load(f)) for f in F]
off, imu, fit, gain, ids = (np.concatenate([z[k] for z in Z]) for k in ("off", "imu", "fit", "gain", "studies"))
S = json.load(open(D + "/out/scored.json"))
n = len(ids)
print("frozen commit", open(D + "/frozen/COMMIT").read().strip(), "| studies", n, "unique", len(set(ids)), "range", ids.min(), ids.max())
# 1. own gate (numpy t-bound on means of session means; miss cap) vs LeadStats result, every cell/lead at P
mism = tot = 0
tcrit = stats.t.ppf(0.95, 15)
for c, (sh, r, q) in enumerate(sim.CELLS):
    ee = fit[:, c, ..., 0].astype(float) + sim.P * fit[:, c, ..., 1].astype(float) - sim.q_cross(sh, sim.P) * r
    for li, L in enumerate(sim.LEADS):
        lead = L + off + imu[:, li] - ee
        sm = np.nanmean(np.nanmean(lead, axis=3), axis=2)
        lb = sm.mean(1) - tcrit * sm.std(1, ddof=1) / 4
        ok = (lb > 68.67) & (np.isnan(lead).mean(axis=(1, 2, 3)) <= 0.10)
        ref = np.array([s[f"{sh}_{r}_{q}_{L}_{sim.P}"][0] for s in S], bool)
        mism += int((ok != ref).sum()); tot += n
print("own gate vs LeadStats pass/fail mismatches:", mism, "of", tot)
# 2. re-run two studies (module = frozen copy of b175d36, already imported above)
for s in (3, 617):
    R = sim.simulate_study(s)
    i = int(np.flatnonzero(ids == s)[0])
    print("study", s, "re-run identical:", all(np.array_equal(np.asarray(R[k], dtype=v.dtype), v, equal_nan=True)
          for k, v in (("off", off[i]), ("fit", fit[i]), ("imu", imu[i]))))
# 3. realised design
d = [sim.draw_design(int(s)) for s in ids]
so = np.concatenate([x["so"] for x in d]); se = np.concatenate([x["se"] for x in d]); ep = np.concatenate([x["eps"] for x in d])
sub = (so[:, None, None] + se[:, :, None] + ep).mean(axis=(1, 2))
print("realised SD subject %.3f session %.3f trial %.3f subject-mean %.3f (design 8.907)" % (so.std(ddof=1), se.std(ddof=1), ep.std(ddof=1), sub.std(ddof=1)))
print("corr(subject, session j):", [round(float(np.corrcoef(so, se[:, j])[0, 1]), 4) for j in range(3)])
# 4. misses
m = np.isnan(fit[..., 0])
print("EMG missed trials per cell (of %d):" % m[:, 0].size, [int(m[:, c].sum()) for c in range(len(sim.CELLS))],
      "| max per-study miss fraction %.4f" % m.mean(axis=(2, 3, 4)).max(), "| IMU misses", int(np.isnan(imu).sum()))
# 5. kill counts and worst cells for each onset definition (P fixed at 0.10 before any result; others post hoc)
for p in sim.P_SENS:
    k = {c: int(sum(s[f"{c[0]}_{c[1]}_{c[2]}_{sim.LEADS[1]}_{p}"][0] for s in S)) for c in sim.CELLS}
    b = {c: float(np.mean([s[f"{c[0]}_{c[1]}_{c[2]}_{sim.LEADS[0]}_{p}"][1] for s in S])) for c in sim.CELLS}
    pw = {c: sum(s[f"{c[0]}_{c[1]}_{c[2]}_{sim.LEADS[0]}_{p}"][0] for s in S) / n for c in sim.CELLS}
    over = [c for c in k if sim.cp_lower_1s(k[c], n) > 0.05]
    print("P=%.2f: cells over the kill line %d/20 | max false pass %.3f | bias range %+.2f..%+.2f | power range %.3f..%.3f | cells with power>=0.8: %d"
          % (p, len(over), max(k.values()) / n, min(b.values()), max(b.values()), min(pw.values()), max(pw.values()), sum(v >= .8 for v in pw.values())))
print("smallest count that trips the rule at n=%d: %d" % (n, next(x for x in range(n) if sim.cp_lower_1s(x, n) > 0.05)))
# 6. analytic: false pass implied by a constant bias with the gate's t bound (subject-mean SD 8.907, 16 subjects)
for bias in (0.0, 0.42, 0.65, 0.70, 1.0, 1.39):
    print("analytic one-sided t false pass at bias %+.2f ms: %.3f" % (bias, stats.nct.sf(tcrit, 15, bias / (8.907 / 4))))
