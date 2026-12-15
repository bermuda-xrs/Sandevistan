"""REAL: sensitivity of the 40 Hz / 0.2 s-plateau 10-90% span to the analysis choices I made, and SNR summary."""
import sys, os, numpy as np, scipy.io as sio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rise_lib as R
st = sio.loadmat(sys.argv[1], squeeze_me=True, struct_as_record=False)["s"]; fs, fk = float(st.EmgFreq), float(st.KinFreq)
def q(v):
    v = np.asarray(v, float); ok = v[np.isfinite(v)]; a, b, c = np.percentile(ok, [25, 50, 75])
    return f"n={ok.size}/{v.size} median {b:.1f} IQR {a:.1f}-{c:.1f} (width {c-a:.1f}) range {ok.min():.1f}-{ok.max():.1f} SD {ok.std(ddof=1):.1f}"
def run(k=6.0, hold=0.03, cfc=10.0, full=False, rep1=False, fc=40, top=0.2, stat=None):
    out, tb, task = [], [], []
    for ti, t in enumerate(np.atleast_1d(st.DataULdom)):
        bp = R.bandpass(np.asarray(t.EMG)[4].astype(float), fs)
        for r, s in enumerate(np.atleast_1d(t.Events.Start).astype(float) / fk):
            if rep1 and r: continue
            b = (round(0.1 * fs) if full else round((s - 1) * fs), round((s - .2) * fs))
            ic = R.coarse_onset(bp, fs, b, round((s - .2) * fs), k=k, hold_s=hold, fc=cfc)
            if ic is None: out.append(np.nan); tb.append(np.nan); task.append(ti + 1); continue
            rm, _, _, ba, tp = R.rise1090(R.envelope(bp, fs, fc), b, ic, fs, top_s=top)
            out.append(rm); tb.append(tp / ba); task.append(ti + 1)
    return np.array(out), np.array(tb), np.array(task)
print("10-90% span, ms (40 Hz, 0.2 s plateau unless stated). REAL, HS02 biceps.")
for lab, kw in (("PRIMARY k=6 hold30 coarse10Hz", {}), ("k=4", dict(k=4.)), ("k=8", dict(k=8.)), ("k=12", dict(k=12.)), ("hold 15 ms", dict(hold=.015)),
                ("hold 60 ms", dict(hold=.06)), ("coarse 6 Hz", dict(cfc=6.)), ("coarse 20 Hz", dict(cfc=20.)),
                ("rep1, 0.8 s baseline", dict(rep1=True)), ("rep1, full pre-Start baseline (task's 1.27-2.74 s)", dict(rep1=True, full=True)),
                ("plateau 0.05 s", dict(top=.05)), ("plateau 0.5 s", dict(top=.5)), ("plateau 1.0 s", dict(top=1.))):
    print(f"  {lab:52s} {q(run(**kw)[0])}")
o, tb, task = run()
print("burst/baseline envelope ratio at 40 Hz:", q(tb))
print("per task (40 Hz):"); [print(f"  task {k}: {q(o[task==k])}") for k in range(1, 7)]
for fc in (10, 20, 40, 80, 120):
    print(f"  fc {fc}: {q(run(fc=fc)[0])}")
