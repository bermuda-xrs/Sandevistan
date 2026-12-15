"""FC independent harness for PR #4 (written by FC, not the PR's grid script / fc_synthetic.py).
Synthetic data only. Usage: python3 fc4_harness.py <repo_tree> <job> <out.json>
The detector under test is imported from <repo_tree>/src (head or base worktree)."""
import sys, json, os, numpy as np
from multiprocessing import Pool
TREE, JOB, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, os.path.join(TREE, "src"))
from emg_onset_lead.detect import EmgOnsetDetector, ImuOnsetDetector, EmgParams, ImuParams

FE, FI = 2000.0, 150.0
def minjerk(s):
    s = np.clip(s, 0.0, 1.0); return s**3 * (10 - 15*s + 6*s**2)

def amp_profile(t, t_on, rise, gain, shape, dur=None):
    r = np.clip((t - t_on)/rise, 0, 1) if rise > 0 else (t >= t_on).astype(float)
    if shape == "smooth": r = r*r*(3 - 2*r)
    a = 1 + (gain - 1)*r
    if dur is not None: a = np.where(t >= t_on + dur, 1.0, a)   # burst switches off after dur
    return a

def one_trial(rng, rise, snr, shape="linear", lead_ms=75.0, with_imu=True, dur=None):
    # Same draw order as FC's rerun_bias11 trial(): onset uniform, EMG noise, then angle noise.
    t_on = rng.uniform(1.5, 2.5); t_mv = t_on + lead_ms/1e3
    te = np.arange(int(4*FE))/FE
    emg = amp_profile(te, t_on, rise, snr, shape, dur) * rng.normal(0, 1, te.size)
    ti = np.arange(int(4*FI))/FI
    ang = 20 + 60*minjerk((ti - t_mv)/0.5) + rng.normal(0, 0.3, ti.size)
    a = EmgOnsetDetector.run(emg, FE, EmgParams(), chunk=100)
    e = None if a.onset_s is None else (a.onset_s - t_on)*1e3
    i = None
    if with_imu:
        b = ImuOnsetDetector.run(ang, FI, ImuParams(), chunk=8)
        if b.onset_s is not None and np.isfinite(b.onset_s): i = (b.onset_s - t_mv)*1e3
    trig = getattr(a, "trigger_s", None)
    return dict(emg=e, imu=i, lead=None if (e is None or i is None) else (i - e),
                trig=None if trig is None else (trig - t_on)*1e3,
                det=None if a.detected_s is None else (a.detected_s - t_on)*1e3)

def run_cell(spec):
    """spec: dict(rise, snr, n, seed (int or list), shape, with_imu, dur)"""
    rng = np.random.default_rng(spec["seed"])
    rows = [one_trial(rng, spec["rise"], spec["snr"], spec.get("shape", "linear"),
                      with_imu=spec.get("with_imu", True), dur=spec.get("dur")) for _ in range(spec["n"])]
    return dict(spec=spec, rows=rows)

RISES = (0.01, 0.02, 0.04, 0.08, 0.15); SNRS = (3.0, 5.0, 15.0, 30.0)
def jobs(name):
    if name == "fc40":   # FC's 40-trial seed-1 settings: default_rng(1) per cell, single stream
        return [dict(rise=r, snr=s, n=40, seed=1) for r in RISES for s in SNRS]
    if name == "testgrid":  # PR test_emg_grid settings: default_rng([1, ri, si]), 200/80
        return [dict(rise=r, snr=s, n=200 if s < 10 else 80, seed=[1, ri, si], with_imu=False)
                for ri, r in enumerate(RISES) for si, s in enumerate(SNRS)]
    if name == "c150_seeds":  # 150 ms / SNR 3: 40 trials, seeds 0..49
        return [dict(rise=0.15, snr=3.0, n=40, seed=sd, with_imu=True) for sd in range(50)]
    if name == "c150_big":
        return [dict(rise=0.15, snr=3.0, n=100, seed=[777, k], with_imu=True) for k in range(10)]
    if name == "smooth":  # smoothstep vs linear EMG-only, rises x SNRs, 200 trials
        return [dict(rise=r, snr=s, n=200, seed=[5, ri, si, k], shape=sh, with_imu=False)
                for k, sh in enumerate(("smooth", "linear"))
                for ri, r in enumerate((0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.1, 0.15))
                for si, s in enumerate(SNRS)]
    if name == "shortburst":  # rectangular-ish bursts of finite duration, 20 ms linear rise, SNR 15
        return [dict(rise=0.02, snr=s, n=60, seed=[9, di, si], dur=d, with_imu=False)
                for di, d in enumerate((0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16, 0.2, 0.3))
                for si, s in enumerate((5.0, 15.0))]
    raise SystemExit(name)

if __name__ == "__main__":
    with Pool(8) as p: res = p.map(run_cell, jobs(JOB))
    json.dump(res, open(OUT, "w"))
    print("done", JOB, len(res))
