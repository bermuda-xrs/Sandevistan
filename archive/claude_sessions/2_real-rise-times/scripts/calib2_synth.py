"""SYNTHETIC follow-up calibration, smoothstep bursts, real-spectrum carrier, many trials.
Same chain as rise_real.py, plus the filter-free ML smoothstep fit. Unlike calib_synth.py the burst/baseline
envelope ratio of each trial is DRAWN from the 30 real per-rep ratios (40 Hz, 0.2 s plateau), not fixed at 4.7.
Usage: calib2_synth.py PSD.npz rise_real_reps.csv OUT.csv R_FULL_MS N SEED"""
import csv, os, sys, numpy as np
from scipy import signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
R.SHAPES = ("smoothstep",)
psd, repcsv, out, Rms, N, seed = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
P = np.load(psd); FS = 1000.0; n = 3000
ratios = np.array([float(r["top_over_base"]) for r in csv.DictReader(open(repcsv)) if r["fc"] == "40" and r["top_s"] == "0.2"])
assert ratios.size == 30
def shaped(rng, p):
    taps = signal.firwin2(255, P["f"] / (FS / 2), np.sqrt(p / p.max()))
    v = signal.lfilter(taps, 1, rng.normal(0, 1, n + 255))[255:]
    return v / R.bandpass(v, FS).std()
rows = []
for k in range(N):
    rng = np.random.default_rng([seed, int(round(Rms * 10)), k + 1])
    t_on = 1.6 + rng.uniform(-0.05, 0.05); ratio = float(rng.choice(ratios))
    S = R.unit_shape("smoothstep", np.arange(n) / FS - t_on, Rms / 1e3 * R.FRAC_SMOOTH)
    # amplitude chosen so plateau RMS / baseline RMS = ratio
    x = shaped(rng, P["base"]) + np.sqrt(max(ratio**2 - 1, 0.0)) * S * shaped(rng, P["burst"])
    bp = R.bandpass(x, FS); bwin = (400, 1200); ic = R.coarse_onset(bp, FS, bwin, 1200)
    if ic is None:
        rows.append(dict(R_ms=Rms, k=k, ratio=ratio, est="none", val=np.nan)); continue
    for fc in (10, 20, 40, 80, 120):
        rm = R.rise1090(R.envelope(bp, FS, fc), bwin, ic, FS, top_s=0.2)[0]
        rows.append(dict(R_ms=Rms, k=k, ratio=ratio, est=f"rise1090_fc{fc}", val=rm))
    sd0 = float(np.std(bp[bwin[0]:bwin[1]], ddof=1))
    d = R.fit_ml(bp, FS, sd0, ic - 250, ic + 200, ic - 250, ic + 50, np.arange(2, 202, 4) / 1e3, np.geomspace(1.5, 80, 24))["smoothstep"]
    rows.append(dict(R_ms=Rms, k=k, ratio=ratio, est="ml_bp_span", val=d["span_ms"]))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, ["R_ms", "k", "ratio", "est", "val"]); w.writeheader(); w.writerows(rows)
