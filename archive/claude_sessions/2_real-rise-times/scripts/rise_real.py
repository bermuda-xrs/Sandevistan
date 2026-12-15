"""REAL DATA: HS02 biceps (EmgVarName row 5 = BICEP) onset rise times and envelope shape.
Usage: python -I rise_real.py HS02.mat OUTDIR
Writes OUTDIR/rise_real_reps.csv (one row per rep x cutoff) and OUTDIR/rise_real_fits.csv."""
import csv, os, sys
import numpy as np, scipy.io as sio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rise_lib as R

CUTS = (10, 20, 40, 80, 120)
FIT_CUTS = (20, 40, 80)
TOPS = (0.1, 0.2, 0.3)  # plateau window after coarse onset (s); 0.2 primary
SPANS = np.arange(1, 201, 1) / 1e3  # 10-90% span grid for fits (s)
ML_SPANS = np.arange(2, 202, 4) / 1e3
GAINS = np.geomspace(1.5, 80, 24)

path, outdir = sys.argv[1], sys.argv[2]
st = sio.loadmat(path, squeeze_me=True, struct_as_record=False)["s"]
fs, fk = float(st.EmgFreq), float(st.KinFreq)
assert fs == 1000.0 and fk == 125.0
rows, fits = [], []
for ti, t in enumerate(np.atleast_1d(st.DataULdom)):
    x = np.asarray(t.EMG)[4].astype(float)  # row 5 (1-based) = BICEP, decoded with mcos_split.py
    bp = R.bandpass(x, fs)
    starts = np.atleast_1d(t.Events.Start).astype(float) / fk
    for r, s in enumerate(starts):
        bwin = (round((s - 1.0) * fs), round((s - 0.2) * fs))
        ic = R.coarse_onset(bp, fs, bwin, round((s - 0.2) * fs))
        sd0 = float(np.std(bp[bwin[0]:bwin[1]], ddof=1))
        base = dict(task=ti + 1, rep=r + 1, start_s=s, onset_rel_start_ms=(ic / fs - s) * 1e3 if ic else np.nan)
        if ic is None:
            rows.append(dict(base, note="no onset")); continue
        for fc in CUTS:
            env = R.envelope(bp, fs, fc)
            for top_s in TOPS:
                rm, i10, i90, b, tp = R.rise1090(env, bwin, ic, fs, top_s=top_s)
                rows.append(dict(base, fc=fc, top_s=top_s, rise1090_ms=rm,
                                 smooth_equiv_ms=rm / R.FRAC_SMOOTH, base_uV=b * 1e3, top_uV=tp * 1e3,
                                 top_over_base=tp / b, i10_rel_onset_ms=(i10 - ic) if i10 is not None else np.nan))
        w0, w1 = ic - round(0.25 * fs), ic + round(0.2 * fs)
        for fc in FIT_CUTS:
            env = R.envelope(bp, fs, fc)
            for aware in (True, False):
                res = R.fit_envelope(env, fs, fc, w0, w1, ic - round(0.25 * fs), ic + round(0.05 * fs), SPANS, aware)
                for sh, d in res.items():
                    fits.append(dict(base, method=f"env{fc}{'_aware' if aware else '_naive'}", shape=sh,
                                     span1090_ms=d["span_ms"], full_rise_ms=d["full_rise_ms"], r2=d["r2"],
                                     sse=d["sse"], n=d["n"], t0_rel_onset_ms=d["t0"] - ic))
        res = R.fit_ml(bp, fs, sd0, w0, w1, ic - round(0.25 * fs), ic + round(0.05 * fs), ML_SPANS, GAINS)
        for sh, d in res.items():
            fits.append(dict(base, method="ml_bp", shape=sh, span1090_ms=d["span_ms"],
                             full_rise_ms=d["span_ms"] / {"smoothstep": R.FRAC_SMOOTH, "linear": R.FRAC_LIN,
                                                          "exponential": R.FRAC_EXP}[sh],
                             loglik=d["loglik"], G=d["G"], n=d["n"], t0_rel_onset_ms=d["t0"] - ic))
        print(f"task{ti+1} rep{r+1} onset {base['onset_rel_start_ms']:.0f} ms after Start", flush=True)
for name, data in (("rise_real_reps.csv", rows), ("rise_real_fits.csv", fits)):
    keys = list(dict.fromkeys(k for d in data for k in d))
    with open(os.path.join(outdir, name), "w", newline="") as f:
        w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(data)
print("wrote", len(rows), len(fits))
