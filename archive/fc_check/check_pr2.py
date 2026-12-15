"""Fact Checker Bot round 2: Sandevistan PR #2 (head 507dc9a). Run after check_pr1.py and
check_pr1_addendum.py in the PR #2 venv, from the repo root.  New items: wait-window causality,
motion outside the two fitted families, power claim, gate error rates on min-jerk data."""
import numpy as np, json
from scipy import stats
from emg_onset_lead.detect import EmgOnsetDetector, ImuOnsetDetector, EmgParams, ImuParams
from emg_onset_lead import sources as S
from emg_onset_lead.harness import Harness
from emg_onset_lead.stats import LeadStats
R = {}
fs_e, fs_i = 2000., 150.
def emg_sig(rng, t_on):
    te = np.arange(int(5 * fs_e)) / fs_e; r = np.clip((te - t_on) / .04, 0, 1)
    return (1 + 14 * r) * rng.normal(0, 1, te.size)
ti = np.arange(int(5 * fs_i)) / fs_i
def mj(s): s = np.clip(s, 0, 1); return 10*s**3 - 15*s**4 + 6*s**5
SHAPES = {  # angle(t - t_move) for t>=0, deg above rest; none of these is min-jerk or crit. damped except refs
    "ref_minjerk_0.5s": lambda d: 60 * mj(d / .5),
    "skewed_bell_late_peak(0.5s)": lambda d: 60 * mj(np.clip(d / .5, 0, 1) ** 1.8),
    "skewed_bell_early_peak(0.5s)": lambda d: 60 * mj(np.clip(d / .5, 0, 1) ** 0.6),
    "cosine_ramp_0.5s": lambda d: 60 * (1 - np.cos(np.pi * np.clip(d / .5, 0, 1))) / 2,
    "linear_ramp_0.5s": lambda d: 60 * np.clip(d / .5, 0, 1),
    "slow_creep_then_fast": lambda d: 3 * mj(d / .3) + 57 * mj((d - .3) / .4),
    "flex_and_return_0.4s": lambda d: 30 * np.sin(np.pi * np.clip(d / .4, 0, 1)) ** 2,
    "small_5deg_minjerk_0.3s": lambda d: 5 * mj(d / .3),
    "minjerk_plus_2Hz_tremor_0.5deg": lambda d: 60 * mj(d / .5),  # tremor added below
}
def bias(name, f, nrep=40, lead=75., noise=.3):
    rng = np.random.default_rng(11); e = []; miss = 0
    for _ in range(nrep):
        t_on = rng.uniform(1.5, 2.5); tm = t_on + lead / 1e3
        ang = 20 + f(np.clip(ti - tm, 0, None)) + rng.normal(0, noise, ti.size)
        if "tremor" in name: ang += 0.5 * np.sin(2 * np.pi * 2 * ti + rng.uniform(0, 6.28))
        a = EmgOnsetDetector.run(emg_sig(rng, t_on), fs_e, EmgParams(), chunk=100)
        b = ImuOnsetDetector.run(ang, fs_i, ImuParams(), chunk=8)
        if a.onset_s is None or b.onset_s is None or not np.isfinite(b.onset_s): miss += 1; continue
        e.append((b.onset_s - tm) * 1e3)
    e = np.array(e)
    return {"imu_onset_err_mean_ms": round(float(e.mean()), 2) if e.size else None,
            "p5_p95": [round(float(x), 1) for x in np.percentile(e, [5, 95])] if e.size else None, "missed": miss}
R["outside_family_sweep"] = {k: bias(k, f) for k, f in SHAPES.items()}

# causality of the 0.55 s wait: corrupt everything after detected_s; chunk invariance
rng = np.random.default_rng(3); bad_c = bad_k = 0; waits = []
for _ in range(10):
    t_on = rng.uniform(1.5, 2.5); tm = t_on + .075
    ang = 20 + 60 * mj(np.clip(ti - tm, 0, None) / .5) + rng.normal(0, .3, ti.size)
    a = ImuOnsetDetector.run(ang, fs_i); k = int(round(a.detected_s * fs_i)); waits.append(a.detected_s - a.onset_s)
    y = ang.copy(); y[k + 1:] = 1e6 * rng.normal(size=y.size - k - 1)
    bad_c += abs(ImuOnsetDetector.run(y, fs_i).onset_s - a.onset_s) > 1e-9
    for ch in (1, 5, 37, None): bad_k += abs(ImuOnsetDetector.run(ang, fs_i, chunk=ch).onset_s - a.onset_s) > 1e-9
    # truncation one sample before commit -> no onset
    bad_c += ImuOnsetDetector.run(ang[:k], fs_i).onset_s is not None
R["imu_causality_violations"] = int(bad_c); R["imu_chunking_violations"] = int(bad_k)
R["imu_commit_minus_onset_s(mean,min,max)"] = [round(float(np.mean(waits)), 3), round(float(np.min(waits)), 3), round(float(np.max(waits)), 3)]

# power claim: subject-mean var = 64 + 46/3, n=8, margin 6, alpha .05 one-sided (noncentral t)
def power(n, margin=6., vb=64., vw=46., reps=3, a=.05):
    sd = np.sqrt(vb + vw / reps); df = n - 1; nc = margin / (sd / np.sqrt(n))
    return float(1 - stats.nct.cdf(stats.t.ppf(1 - a, df), df, nc))
R["power_8x3"] = round(power(8), 3)
R["n_for_80pct"] = next(n for n in range(3, 200) if power(n) >= .8)

# gate error rates: MinJerkSource if present, else author's SyntheticSource
Src = getattr(S, "MinJerkSource", S.SyntheticSource); R["gate_source"] = Src.__name__
def rate(true_ms, seeds=20):
    out = []; lbs = []
    for sd in range(seeds):
        s = LeadStats.summarize(Harness.run(Src(true_lead_ms=true_ms, seed=200 + sd)), n_boot=200)
        out.append(s["pass"]); lbs.append(s["pooled"]["lower_bound_ms"])
    return round(float(np.mean(out)), 2), [round(float(min(lbs)), 2), round(float(max(lbs)), 2)]
R["false_pass_at_68.67(rate,[lb min,max])"] = rate(68.67)
R["pass_at_75"] = rate(75.)
R["pass_at_80"] = rate(80.)
print(json.dumps(R, indent=1))
