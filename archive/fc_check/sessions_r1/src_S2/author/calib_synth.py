"""SYNTHETIC calibration of the REAL-data estimators (all numbers produced here are SYNTHETIC).
Generates fs=1000 Hz bursts with a known shape and 10-90% span and runs exactly the rise_real.py chain
(coarse onset, rise1090 at 10/20/40/80/120 Hz x plateau 0.1/0.2/0.3 s, envelope fits, ML fit).
Carriers:
  white: x = (1 + (G-1) S(t)) * n(t), n white Gaussian (FC fc_sim.py style), G = 4.7
  real : x = b(t) + A S(t) c(t); b has the REAL HS02 baseline PSD, c the REAL burst PSD (out/real_psd.npz),
         each scaled to unit SD after the 20-450 Hz band-pass; A = sqrt(4.7^2 - 1)
4.7 = median REAL top/base envelope ratio at 40 Hz, 0.2 s plateau (out/summary_real.md).
Usage: calib_synth.py PSD.npz OUT.csv SHAPE SPAN_MS CARRIER N SEED [fits=1]"""
import csv, os, sys, numpy as np
from scipy import signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
psd, out, shape, span_ms, carrier, N, seed = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
do_fits = len(sys.argv) < 9 or sys.argv[8] == "1"
FS, T, RATIO = 1000.0, 3.0, 4.7
P = np.load(psd)
def shaped(rng, p):
    taps = signal.firwin2(255, P["f"] / (FS / 2), np.sqrt(p / p.max()))
    v = signal.lfilter(taps, 1, rng.normal(0, 1, int(T * FS) + 255))[255:]
    return v / R.bandpass(v, FS).std()
rows = []
for k in range(N):
    rng = np.random.default_rng([seed, int(span_ms * 10), k, {"white": 1, "real": 2}[carrier], R.SHAPES.index(shape)])
    t_on = 1.6 + rng.uniform(-0.05, 0.05); tt = np.arange(int(T * FS)) / FS
    S = R.unit_shape(shape, tt - t_on, span_ms / 1e3)
    if carrier == "white":
        x = (1 + (RATIO - 1) * S) * rng.normal(0, 1, tt.size)
    else:
        x = shaped(rng, P["base"]) + np.sqrt(RATIO**2 - 1) * S * shaped(rng, P["burst"])
    bp = R.bandpass(x, FS); bwin = (round(0.4 * FS), round(1.2 * FS))
    ic = R.coarse_onset(bp, FS, bwin, round(1.2 * FS))
    base = dict(shape=shape, true_span_ms=span_ms, carrier=carrier, k=k, true_onset_s=t_on,
                coarse_minus_true_ms=(ic / FS - t_on) * 1e3 if ic else np.nan)
    if ic is None:
        rows.append(dict(base, method="none")); continue
    for fc in (10, 20, 40, 80, 120):
        env = R.envelope(bp, FS, fc)
        for top in (0.1, 0.2, 0.3):
            rm, *_ , b, tp = R.rise1090(env, bwin, ic, FS, top_s=top)
            rows.append(dict(base, method=f"rise1090_fc{fc}_top{top}", span_est_ms=rm, top_over_base=tp / b))
    if do_fits:
        w0, w1 = ic - 250, ic + 200
        for fc in (20, 40, 80):
            env = R.envelope(bp, FS, fc)
            for aware in (True, False):
                res = R.fit_envelope(env, FS, fc, w0, w1, ic - 250, ic + 50, np.arange(1, 201) / 1e3, aware)
                for sh, d in res.items():
                    rows.append(dict(base, method=f"env{fc}_{'aware' if aware else 'naive'}", fit_shape=sh,
                                     span_est_ms=d["span_ms"], score=d["r2"], t0_minus_true_ms=(d["t0"] / FS - t_on) * 1e3))
        sd0 = float(np.std(bp[bwin[0]:bwin[1]], ddof=1))
        res = R.fit_ml(bp, FS, sd0, w0, w1, ic - 250, ic + 50, np.arange(2, 202, 4) / 1e3, np.geomspace(1.5, 80, 24))
        for sh, d in res.items():
            rows.append(dict(base, method="ml_bp", fit_shape=sh, span_est_ms=d["span_ms"], score=d["loglik"],
                             t0_minus_true_ms=(d["t0"] / FS - t_on) * 1e3))
keys = list(dict.fromkeys(k for d in rows for k in d))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
print("wrote", out, len(rows))
