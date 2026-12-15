"""(a) REAL raw band counts; (b) SYNTHETIC rate shift, paired by trial (true lead/onset draws are shared across rates)
and tested on seed means; (c) SYNTHETIC SyntheticSource seed collision. Run with PYTHONPATH=<worktree>/src, venv-ci-3.12."""
import csv, sys, numpy as np
from scipy import stats
from emg_onset_lead import Harness, SyntheticSource, MinJerkSource
D = sys.argv[1]
print("(a) REAL, HS02 biceps, 30 reps, plateau 0.2 s: band counts (<=20 / between / >=30 ms)")
for fc in (10, 20, 40, 80, 120):
    v = np.array([float(r["rise1090_ms"]) for r in csv.DictReader(open(f"{D}/rise_real_reps.csv")) if r["fc"] == str(fc) and r["top_s"] == "0.2"])
    f = lambda x: f"{(x<=20).sum()} / {((x>20)&(x<30)).sum()} / {(x>=30).sum()}"
    print(f"  {fc:3d} Hz: raw 10-90% span {f(v)};  smoothstep-equivalent full rise {f(v/0.608400)}")
print("(b) SYNTHETIC lead-error shift vs 2000/150 Hz, 16 seeds x 72 trials, t-test on 16 seed-mean paired differences")
for cls in (SyntheticSource, MinJerkSource):
    def run(fe, fi):
        return np.array([[r.lead_ms - r.true_lead_ms for r in Harness.run(cls(n_subjects=4, n_sessions=3, n_trials=6, seed=s, fs_emg=fe, fs_imu=fi))] for s in range(100, 116)])
    b = run(2000., 150.)
    for fe, fi in ((1000., 125.), (2048., 125.), (2000., 125.), (1000., 150.)):
        x = run(fe, fi); d = np.nanmean(x - b, axis=1); se = d.std(ddof=1) / 4
        print(f"  {cls.__name__:15s} {fe:g}/{fi:g}: base {np.nanmean(b):+.2f}, this {np.nanmean(x):+.2f}, shift {d.mean():+.2f} ms (SE {se:.2f}, 95% CI {d.mean()-2.131*se:+.2f}..{d.mean()+2.131*se:+.2f}, p {stats.ttest_1samp(d,0).pvalue:.3g}); SD {np.nanstd(x,ddof=1):.2f} vs {np.nanstd(b,ddof=1):.2f}; misses {np.isnan(x).sum()} vs {np.isnan(b).sum()}", flush=True)
print("(c) SYNTHETIC session-0 offset vs subject offset in SyntheticSource's seeding")
s0 = np.array([[np.random.default_rng([sd, s]).normal(0, 8.), np.random.default_rng([sd, s, 0]).normal(0, 6.), np.random.default_rng([sd, s, 1]).normal(0, 6.)] for sd in range(50) for s in range(16)])
print(f"  corr(subject, session 0) = {np.corrcoef(s0[:,0], s0[:,1])[0,1]:.4f}, ratio {np.median(s0[:,1]/s0[:,0]):.4f}; corr(subject, session 1) = {np.corrcoef(s0[:,0], s0[:,2])[0,1]:.4f}")
