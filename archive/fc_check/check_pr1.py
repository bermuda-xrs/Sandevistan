"""Fact Checker Bot: independent check of bermuda-xrs/Sandevistan PR #1 (merge c3b9aed).
Run inside the PR venv:  python check_pr1.py  (needs numpy scipy pint, and the package installed)."""
import csv, json, sys
import numpy as np
from scipy import stats
import pint
u = pint.UnitRegistry()
OUT = sys.argv[1] if len(sys.argv) > 1 else "/workspace/fc_check/pr1/out"
R = {}

# 1. latency budget arithmetic
tot = (18.67 * u.ms + 50.0 * u.ms).to(u.ms)
R["latency_total_ms"] = round(tot.magnitude, 4)

# 2. recompute pooled stats from the author's own trial CSV (not its summary)
rows = list(csv.DictReader(open(f"{OUT}/trials.csv")))
lead = np.array([float(r["lead_ms"]) for r in rows]); true = np.array([float(r["true_lead_ms"]) for r in rows])
subj = {}
for r in rows:
    subj.setdefault(r["subject_id"], {}).setdefault(r["session_id"], []).append(float(r["lead_ms"]))
sm = np.array([np.mean([np.mean(v) for v in ss.values()]) for ss in subj.values()])
n = sm.size; se = sm.std(ddof=1) / np.sqrt(n)
R["n_trials"] = len(rows); R["pooled_mean_ms"] = sm.mean()
R["t_lb_ms"] = sm.mean() - stats.t.ppf(0.95, n - 1) * se
R["subject_mean_sd_ms"] = sm.std(ddof=1)
R["expected_subject_mean_sd_ms(8,6,10;3x10)"] = float(np.sqrt(8**2 + 6**2 / 3 + 10**2 / 30))
err = lead - true
R["trial_bias_mean_ms"] = err.mean(); R["trial_err_sd_ms"] = err.std(ddof=1)
R["trial_err_p5_p95_ms"] = np.percentile(err, [5, 95]).tolist()
R["true_mean_ms"] = true.mean()

from emg_onset_lead.detect import EmgOnsetDetector, ImuOnsetDetector, EmgParams, ImuParams
from emg_onset_lead.sources import SyntheticSource

# 3. causality: corrupt every sample after the confirmation instant -> onset must not change
#    chunk invariance: chunk sizes 1..full give identical onsets
src = list(SyntheticSource(n_subjects=2, n_sessions=1, n_trials=5, seed=7))
bad_c = bad_k = 0
for t in src:
    for Det, x, fs in ((EmgOnsetDetector, t.emg, t.fs_emg), (ImuOnsetDetector, t.angle_or_imu, t.fs_imu)):
        a = Det.run(x, fs)
        k = int(round(a.detected_s * fs)); y = x.copy(); y[k + 1:] = 1e6 * np.random.default_rng(0).normal(size=y.size - k - 1)
        b = Det.run(y, fs)
        bad_c += abs(a.onset_s - b.onset_s) > 1e-12
        for ch in (1, 7, 64, None):
            bad_k += abs(Det.run(x, fs, chunk=ch).onset_s - a.onset_s) > 1e-9
R["causality_violations"] = int(bad_c); R["chunking_violations"] = int(bad_k)

# 4. independent signal model (NOT the author's generator): min-jerk angle, varied EMG rise / SNR / fs
def mj(d, T):  # min-jerk normalised position
    s = np.clip(d / T, 0, 1); return 10*s**3 - 15*s**4 + 6*s**5
def my_trial(rng, lead_ms, rise_s, snr, move_T, span, fs_e=2000., fs_i=150., noise=0.3):
    te_on = rng.uniform(1.5, 2.5); tm = te_on + lead_ms / 1e3
    te = np.arange(int(4 * fs_e)) / fs_e
    r = np.clip((te - te_on) / rise_s, 0, 1); emg = (1 + (snr - 1) * r) * rng.normal(0, 1, te.size)
    ti = np.arange(int(4 * fs_i)) / fs_i
    ang = 20 + span * mj(ti - tm, move_T) + rng.normal(0, noise, ti.size)
    return emg, ang, fs_e, fs_i
def bias(nrep=40, lead=75., **kw):
    rng = np.random.default_rng(1); e = []
    for _ in range(nrep):
        emg, ang, fe, fi = my_trial(rng, lead, **kw)
        a = EmgOnsetDetector.run(emg, fe, EmgParams(), chunk=100); b = ImuOnsetDetector.run(ang, fi, ImuParams(), chunk=8)
        if a.onset_s is None or b.onset_s is None: e.append(np.nan); continue
        e.append((b.onset_s - a.onset_s) * 1e3 - lead)
    e = np.array(e); return round(float(np.nanmean(e)), 2), int(np.isnan(e).sum())
sweep = {}
base = dict(rise_s=0.04, snr=15., move_T=0.5, span=60.)
sweep["base(minjerk 0.5s,60deg,rise40ms,snr15)"] = bias(**base)
for rs in (0.01, 0.02, 0.08, 0.15): sweep[f"emg_rise={rs*1e3:.0f}ms"] = bias(**{**base, "rise_s": rs})
for s in (3., 5., 30.): sweep[f"snr={s}"] = bias(**{**base, "snr": s})
for T in (0.3, 1.0, 1.5): sweep[f"move_T={T}s"] = bias(**{**base, "move_T": T})
for sp in (10., 30.): sweep[f"span={sp}deg"] = bias(**{**base, "span": sp})
sweep["imu_noise=1.0deg"] = bias(**base, noise=1.0)
sweep["fs_imu=100Hz"] = bias(**base, fs_i=100.)
sweep["fs_emg=1000Hz"] = bias(**base, fs_e=1000.)
R["bias_sweep_ms(mean_err,n_missed of 40)"] = sweep

# 5. gate error rates with the author's generator: true lead exactly at 68.67 (should pass <=5%),
#    and at 80 ms nominal (power). 30 seeds each.
from emg_onset_lead.harness import Harness
from emg_onset_lead.stats import LeadStats
def rate(true_ms, seeds=30, nt=10):
    p = 0
    for sd in range(seeds):
        res = Harness.run(SyntheticSource(true_lead_ms=true_ms, n_trials=nt, seed=100 + sd))
        p += LeadStats.summarize(res, n_boot=200)["pass"]
    return p / seeds
R["false_pass_rate_at_68.67"] = rate(68.67)
R["pass_rate_at_75"] = rate(75.0)
print(json.dumps(R, indent=1, default=float))

# 6. split the bias by path and confirm generator spread
def split(nrep=40, **kw):
    rng = np.random.default_rng(1); ee = []; ii = []
    for _ in range(nrep):
        st = rng.bit_generator.state
        te_on = rng.uniform(1.5, 2.5); rng.bit_generator.state = st
        emg, ang, fe, fi = my_trial(rng, 75., **kw)
        tm = te_on + 0.075
        a = EmgOnsetDetector.run(emg, fe, EmgParams(), chunk=100); b = ImuOnsetDetector.run(ang, fi, ImuParams(), chunk=8)
        ee.append((a.onset_s - te_on) * 1e3); ii.append((b.onset_s - tm) * 1e3)
    return round(float(np.mean(ee)), 2), round(float(np.mean(ii)), 2)
S = {"base": split(**base), "move_T=1.0s": split(**{**base, "move_T": 1.0}), "move_T=0.3s": split(**{**base, "move_T": 0.3})}
print("onset error ms (emg, imu):", S)
ts = {}
for r in rows: ts.setdefault(r["subject_id"], {}).setdefault(r["session_id"], []).append(float(r["true_lead_ms"]))
tsm = np.array([np.mean([np.mean(v) for v in ss.values()]) for ss in ts.values()])
print("true subject-mean SD ms:", tsm.std(ddof=1), "subject offsets drawn:",
      [round(np.random.default_rng([0, s]).normal(0, 8.0), 2) for s in range(8)])
