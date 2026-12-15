"""REAL HS02 figures: (1) 10-90% span vs envelope cutoff (plateau 0.2 s); (2) example envelope fits (40 Hz, naive)."""
import csv, os, sys, numpy as np, scipy.io as sio, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
mat, D = sys.argv[1], sys.argv[2]
reps = list(csv.DictReader(open(f"{D}/rise_real_reps.csv")))
INK, MUTED, C = "#222222", "#8a8a8a", {"smoothstep": "#2a78d6", "exponential": "#eb6834", "linear": "#1baf7a"}
fig, ax = plt.subplots(figsize=(7, 4.2))
cuts = [10, 20, 40, 80, 120]; ax.set_xlim(-0.5, 4.6)
for i, fc in enumerate(cuts):
    v = np.array([float(r["rise1090_ms"]) for r in reps if r["fc"] == str(fc) and r["top_s"] == "0.2"])
    x = i + np.random.default_rng(i).uniform(-0.12, 0.12, v.size)
    ax.scatter(x, v, s=14, color=C["smoothstep"], alpha=0.75, linewidths=0)
    q1, md, q3 = np.percentile(v, [25, 50, 75])
    ax.plot([i - 0.25, i + 0.25], [md, md], color=INK, lw=2); ax.plot([i, i], [q1, q3], color=INK, lw=1)
    ax.text(i + 0.3, md, f"{md:.1f}", va="center", fontsize=8, color=INK)
for y, lab in ((20 * R.FRAC_SMOOTH, "R=20 ms smoothstep (span 12.2)"), (30 * R.FRAC_SMOOTH, "R=30 ms smoothstep (span 18.3)")):
    ax.axhline(y, color=MUTED, lw=0.8, ls="--"); ax.text(-0.45, y, lab, fontsize=7, color=MUTED, ha="left", va="bottom")
ax.set_xticks(range(len(cuts)), [f"{c} Hz" for c in cuts]); ax.set_xlabel("envelope low-pass cutoff (order 2, zero-phase)")
ax.set_ylabel("10–90% envelope span (ms)"); ax.set_yscale("log"); ax.grid(axis="y", alpha=0.2)
ax.set_title("HS02 biceps, 30 reps — REAL DATA. Bar = median, line = IQR; plateau window 0.2 s", fontsize=9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(f"{D}/fig_rise_vs_cutoff.png", dpi=110)

st = sio.loadmat(mat, squeeze_me=True, struct_as_record=False)["s"]; fs, fk = float(st.EmgFreq), float(st.KinFreq)
tasks = np.atleast_1d(st.DataULdom)
fig, axs = plt.subplots(2, 3, figsize=(13, 6.5))
for a, (ti, rp) in zip(axs.ravel(), [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)]):
    t = tasks[ti - 1]; s = float(np.atleast_1d(t.Events.Start)[rp - 1]) / fk
    bp = R.bandpass(np.asarray(t.EMG)[4].astype(float), fs); bwin = (round((s - 1) * fs), round((s - .2) * fs))
    ic = R.coarse_onset(bp, fs, bwin, round((s - .2) * fs)); env = R.envelope(bp, fs, 40)
    w0, w1 = ic - 250, ic + 200; tt = (np.arange(w0, w1) - ic) / fs * 1e3
    a.plot(tt, env[w0:w1] * 1e3, color=MUTED, lw=0.9, label="40 Hz envelope")
    res = R.fit_envelope(env, fs, 40, w0, w1, ic - 250, ic + 50, np.arange(1, 201) / 1e3, False)
    for sh, d in res.items():
        m = d["b"] + d["A"] * R.unit_shape(sh, (np.arange(w0, w1) - d["t0"]) / fs, d["span_ms"] / 1e3)
        a.plot(tt, m * 1e3, color=C[sh], lw=2, label=f"{sh}: span {d['span_ms']:.0f} ms, R² {d['r2']:.3f}")
    a.set_title(f"task {ti} rep {rp}", fontsize=9); a.legend(fontsize=7, frameon=False, loc="upper left")
    a.set_xlabel("ms from coarse onset"); a.set_ylabel("µV"); a.grid(alpha=0.2)
    for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.suptitle("HS02 biceps rep 1 of each task — REAL DATA: least-squares shape fits to the 40 Hz envelope (naive, 4 params each)", fontsize=10)
fig.tight_layout(); fig.savefig(f"{D}/fig_shape_fits_rep1.png", dpi=90)
print("ok")
