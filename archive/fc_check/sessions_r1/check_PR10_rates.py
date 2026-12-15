"""FC PR #10 rate-shift check (SYNTHETIC), FC's own pairing/stats code; the repo is the system under test.
Seeds 100-115 (the PR body's set), 4x3x6 trials, SyntheticSource and MinJerkSource, paired vs 2000/150 Hz.
Run on PR head 46f8b52 (old seeding: should reproduce the PR body table) and on main afafe8b + PR #10 (the #7 seeding:
what the README paragraph will describe once merged)."""
import subprocess, sys, os, json
from multiprocessing import Pool
H = '/workspace/fc_check/sessions_r1'
TREES = {'head 46f8b52': f'{H}/src_PR10/repo/src', 'main+#10': f'{H}/merge_sim/main_plus_10/src'}
RATES = [(2000., 150.), (1000., 125.), (2048., 125.), (2000., 125.), (1000., 150.)]
CODE = r'''
import sys, json, numpy as np
from emg_onset_lead import Harness, SyntheticSource, MinJerkSource
cls = {"SyntheticSource": SyntheticSource, "MinJerkSource": MinJerkSource}[sys.argv[1]]
fe, fi = float(sys.argv[2]), float(sys.argv[3])
x = [[(r.lead_ms - r.true_lead_ms) if r.lead_ms is not None else float("nan") for r in
      Harness.run(cls(n_subjects=4, n_sessions=3, n_trials=6, seed=s, fs_emg=fe, fs_imu=fi))] for s in range(100, 116)]
print(json.dumps(np.asarray(x, float).tolist()))
'''
def job(a):
    tree, c, fe, fi = a
    r = subprocess.run([sys.executable, '-c', CODE, c, str(fe), str(fi)], env={**os.environ, 'PYTHONPATH': TREES[tree],
                       'OMP_NUM_THREADS': '1'}, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    return a, json.loads(r.stdout)
if __name__ == '__main__':
    import numpy as np
    from scipy import stats
    jobs = [(t, c, fe, fi) for t in TREES for c in ('SyntheticSource', 'MinJerkSource') for fe, fi in RATES]
    with Pool(6) as p: res = dict(p.map(job, jobs))
    for t in TREES:
        print(f'== {t}')
        shifts, ratios, cis0 = [], [], []
        for c in ('SyntheticSource', 'MinJerkSource'):
            b = np.array(res[(t, c, 2000., 150.)])
            for fe, fi in RATES[1:]:
                x = np.array(res[(t, c, fe, fi)]); d = np.nanmean(x - b, axis=1)
                tt = stats.t.ppf(.975, d.size - 1); se = d.std(ddof=1) / np.sqrt(d.size); m = d.mean()
                sd_b, sd_x = np.nanstd(b, ddof=1), np.nanstd(x, ddof=1)
                shifts.append(abs(m)); ratios.append(sd_x / sd_b); cis0.append(m - tt * se <= 0 <= m + tt * se)
                print(f' {c} {fe:g}/{fi:g}: mean {np.nanmean(b):+.2f} -> {np.nanmean(x):+.2f}; shift {m:+.2f} ({m - tt * se:+.2f}..{m + tt * se:+.2f}); '
                      f'SD {sd_b:.2f} -> {sd_x:.2f} (x{sd_x / sd_b:.3f}); misses {np.isnan(b).sum()} / {np.isnan(x).sum()} of {b.size}')
        print(f' README claims: max |shift| {max(shifts):.3f} ms (claim <= 0.14); all CIs contain 0: {all(cis0)}; '
              f'SD larger by {100 * (min(ratios) - 1):.1f}-{100 * (max(ratios) - 1):.1f}% (claim 3-17%)')
