"""ROUND 2 (v2) rerun: identical to check_S2.py plus part J. FC independent check of S2 (real HS02 rise times + harness sample rates). Written from the REPORT's stated
method; no author analysis code is imported (rise_lib etc. are NOT used). The repo (system under test) is imported
only in part H, from FC's scratch copies of 31bf3c4 / 504c035 under src_S2/.
Usage: python3 check_S2_v2.py [parts]   parts from ABCDEFGH, default all; then I, then J."""
import sys, os, hashlib, struct, zlib, re, csv, json, subprocess, tempfile
import numpy as np, scipy.io as sio
from scipy import signal, stats
from scipy.optimize import brentq
from numpy.lib.stride_tricks import sliding_window_view as swv
import pint
U = pint.UnitRegistry()
PARTS = sys.argv[1] if len(sys.argv) > 1 else "ABCDEFGH"
MAT = "/workspace/datasets/lucchetti/HS02.mat"
AUTH = "/workspace/claude_sessions/2_real-rise-times/out"
SCR = "/workspace/fc_check/sessions_r1/src_S2"
def P(*a): print(*a, flush=True)
def n(q, unit="sample"):  # pint quantity of time -> integer sample count at FS
    return int(round((q * FS).to("dimensionless").magnitude))
def desc(v):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    q1, q2, q3 = np.percentile(v, [25, 50, 75])
    return dict(n=v.size, med=q2, q1=q1, q3=q3, lo=v.min(), hi=v.max(), sd=v.std(ddof=1), mean=v.mean())
def fmt(d): return f"n={d['n']} median {d['med']:.1f} IQR {d['q1']:.1f}-{d['q3']:.1f} (w {d['q3']-d['q1']:.1f}) range {d['lo']:.1f}-{d['hi']:.1f} SD {d['sd']:.1f}"
def bands(v): v = np.asarray(v); return f"{(v<=20).sum()} / {((v>20)&(v<30)).sum()} / {(v>=30).sum()}"

# ---------- smoothstep 10-90 fraction, own solve ----------
ss = lambda r, y: 3*r*r - 2*r**3 - y
FRAC = brentq(ss, 0, 1, args=(0.9,)) - brentq(ss, 0, 1, args=(0.1,))

# ---------- A. data facts ----------
raw = open(MAT, "rb").read()
st = sio.loadmat(MAT, squeeze_me=True, struct_as_record=False)["s"]
FS = float(st.EmgFreq) * U.Hz; FK = float(st.KinFreq) * U.Hz
tasks = list(np.atleast_1d(st.DataULdom))
if "A" in PARTS:
    P("== A. Data facts ==")
    P("md5", hashlib.md5(raw).hexdigest(), "size", len(raw))
    P("fields", [f for f in st._fieldnames], "EmgFreq", FS, "KinFreq", FK, "ntasks", len(tasks))
    for i, t in enumerate(tasks):
        E = np.asarray(t.EMG); M = np.asarray(t.Marker); s = np.atleast_1d(t.Events.Start)
        P(f" task{i+1}: EMG {E.shape} Marker {M.shape} reps {s.size} first Start {(s[0]/FK).to('s'):.2f~P} EMG/marker len ratio {E.shape[1]/M.shape[1]:.3f} 8*nM-nE {8*M.shape[1]-E.shape[1]}")
    # own MCOS label decode: decompress top-level elements, find UTF-16 'BICEP' runs, read the preceding uint64 lengths
    pos, blobs = 128, []
    while pos + 8 <= len(raw):
        typ, nb = struct.unpack("<II", raw[pos:pos+8]); d = raw[pos+8:pos+8+nb]
        blobs.append(zlib.decompress(d) if typ == 15 else d); pos += 8 + nb
    sub = blobs[-1]; found = set()
    for m in re.finditer("DELPOS".encode("utf-16le"), sub):
        t0 = m.start()
        lens = struct.unpack("<12Q", sub[t0-96:t0]); hdr = struct.unpack("<4Q", sub[t0-128:t0-96])
        txt = sub[t0:t0+2*sum(lens)].decode("utf-16le"); labs = []; k = 0
        for L in lens: labs.append(txt[k:k+L]); k += L
        found.add((hdr, tuple(labs)))
    for hdr, labs in found:
        P(f" MCOS string array hdr {hdr}: {labs}; BICEP 1-based row = {labs.index('BICEP')+1 if 'BICEP' in labs else None}")
    P(f" distinct label lists containing DELPOS: {len(found)}")

# ---------- own estimator ----------
def bpf(x): return signal.sosfiltfilt(signal.butter(2, [20, 450], btype="bandpass", fs=FS.m, output="sos"), x)
def envl(bp, fc): return signal.sosfiltfilt(signal.butter(2, fc, btype="lowpass", fs=FS.m, output="sos"), np.abs(bp))
def onset(bp, b0, b1, frm, k=6.0, hold=30*U.ms, fc=10.0):
    e = envl(bp, fc); thr = e[b0:b1].mean() + k * e[b0:b1].std(ddof=1); h = max(1, n(hold))
    c = np.r_[0, np.cumsum(e > thr)]; ok = (c[h:] - c[:-h]) == h  # ok[i]: above on i..i+h-1
    idx = np.flatnonzero(ok[frm:]); return None if idx.size == 0 else frm + int(idx[0])
def span(e, b0, b1, ic, top=0.2*U.s, pre=100*U.ms, back=400*U.ms):
    base = np.median(e[b0:b1]); tp = np.median(e[ic:ic+n(top)])
    if tp <= base: return np.nan, base, tp
    lo, hi = base + .1*(tp-base), base + .9*(tp-base)
    s0 = max(0, ic - n(pre)); a = np.flatnonzero(e[s0:] >= hi)
    if a.size == 0: return np.nan, base, tp
    j = s0 + a[0]; l0 = max(0, ic - n(back)); b = np.flatnonzero(e[l0:j] <= lo)
    if b.size == 0: return np.nan, base, tp
    return (j - (l0 + b[-1])) / FS.m * 1e3, base, tp

REPS = []  # (task, rep, start_s, bp, b0, b1, ic, rest)
def build(k=6.0, hold=30*U.ms, cfc=10.0, bwin=(-1.0, -0.2), search=-0.2, rest_base=False):
    out = []
    for ti, t in enumerate(tasks):
        x = np.asarray(t.EMG)[4].astype(float); bp = bpf(x)
        starts = (np.atleast_1d(t.Events.Start).astype(float) / FK.m)
        for r, s in enumerate(starts):
            if rest_base:   # documented rest: record start .. first Start of the task (FC uses 0.05 s .. first Start - 0.05 s)
                b0, b1 = n(0.05*U.s), n((starts[0]-0.05)*U.s)
            else:
                b0, b1 = n((s+bwin[0])*U.s), n((s+bwin[1])*U.s)
            ic = onset(bp, b0, b1, n((s+search)*U.s), k, hold, cfc)
            out.append((ti+1, r+1, s, bp, b0, b1, ic))
    return out
def spans(reps, fc, top=0.2*U.s):
    v, rat = [], []
    for (ti, r, s, bp, b0, b1, ic) in reps:
        if ic is None: v.append(np.nan); rat.append(np.nan); continue
        sp, b, tp = span(envl(bp, fc), b0, b1, ic, top); v.append(sp); rat.append(tp / b)
    return np.array(v), np.array(rat)

if any(p in PARTS for p in "BCDEF"):
    REPS = build()
    ON = np.array([np.nan if ic is None else (ic/FS.m - s)*1e3 for (_, _, s, _, _, _, ic) in REPS])
    TASK = np.array([x[0] for x in REPS]); REP = np.array([x[1] for x in REPS])

if "B" in PARTS:
    P("\n== B. REAL 10-90% spans, own estimator (40 Hz primary, plateau 0.2 s) ==")
    P(f"FRAC_SMOOTH = {FRAC:.5f}")
    P("coarse onset rel. Start (ms):", fmt(desc(ON)), f"| after Start {(ON>0).sum()}/30 | min {np.nanmin(ON):.0f} max {np.nanmax(ON):.0f}")
    for fc in (10, 20, 40, 80, 120):
        for top in (0.1, 0.2, 0.3):
            v, rat = spans(REPS, fc, top*U.s); d = desc(v)
            tag = "  <-- report table" if top == 0.2 else ""
            P(f" {fc:3d} Hz top {top}: {fmt(d)} | raw bands {bands(v)} | full-rise med {np.median(v/FRAC):.1f} IQR {np.percentile(v/FRAC,25):.1f}-{np.percentile(v/FRAC,75):.1f} bands {bands(v/FRAC)}{tag}")
    v40, rat40 = spans(REPS, 40)
    P(" burst/baseline env ratio 40 Hz:", fmt(desc(rat40)))
    P(" per task 40 Hz medians:", [float(np.median(v40[TASK == t])) for t in range(1, 7)])
    P(" rep1 only 40 Hz:", fmt(desc(v40[REP == 1])))
    P(f" 10 Hz/120 Hz median ratio: {np.median(spans(REPS,10)[0])/np.median(spans(REPS,120)[0]):.1f}x")
    np.save(f"{SCR}/fc_v40.npy", v40); np.save(f"{SCR}/fc_rat40.npy", rat40)

if "C" in PARTS:
    P("\n== C. Sensitivity (40 Hz, plateau 0.2 s unless noted) ==")
    P(" primary:", fmt(desc(spans(REPS, 40)[0])))
    for lab, kw in (("k=4", dict(k=4)), ("k=8", dict(k=8)), ("k=12", dict(k=12)), ("hold 15", dict(hold=15*U.ms)),
                    ("hold 60", dict(hold=60*U.ms)), ("coarse 6 Hz", dict(cfc=6.0)), ("coarse 20 Hz", dict(cfc=20.0))):
        P(f" {lab:14s}", fmt(desc(spans(build(**kw), 40)[0])))
    for top in (0.05, 0.5, 1.0):
        P(f" plateau {top} s  ", fmt(desc(spans(REPS, 40, top*U.s)[0])))
    rb = build(rest_base=True); vrb, _ = spans(rb, 40)
    P(" rep1, documented-rest baseline:", fmt(desc(vrb[REP == 1])))
    # FC extra: documented-rest baseline for ALL reps, onset search opened to Start-1.0 s
    for lab, kw in (("rest baseline, search from -0.2 s", dict(rest_base=True)),
                    ("rest baseline, search from -1.0 s", dict(rest_base=True, search=-1.0)),
                    ("rest baseline, search from -1.0 s, k=12", dict(rest_base=True, search=-1.0, k=12)),
                    ("Start-1.0..-0.2 baseline, search -1.0 s", dict(search=-1.0))):
        rr = build(**kw); on = np.array([np.nan if ic is None else (ic/FS.m - s)*1e3 for (_, _, s, _, _, _, ic) in rr])
        v, _ = spans(rr, 40)
        P(f" [FC] {lab}: onset rel Start {fmt(desc(on))}, after Start {(on>0).sum()}/30 (<-200 ms: {(on< -200).sum()}); span40 {fmt(desc(v))}; raw bands {bands(v)}")
    # FC extra: percentile convention
    v = spans(REPS, 40)[0]
    for meth in ("linear", "midpoint", "nearest", "hazen", "weibull"):
        P(f" IQR method {meth:8s}: {np.percentile(v,25,method=meth):.2f}-{np.percentile(v,75,method=meth):.2f}")

if "D" in PARTS:
    P("\n== D. Shape fits, own LS fitter, 40 Hz envelope naive (no filter in template) ==")
    def shape(sh, u, sp):
        if sh == "smoothstep": r = np.clip(u/(sp/FRAC), 0, 1); return r*r*(3-2*r)
        if sh == "linear": return np.clip(u/(sp/0.8), 0, 1)
        tau = sp/np.log(9); return np.where(u > 0, 1-np.exp(-np.clip(u, 0, None)/tau), 0.)
    W0, W1 = n(250*U.ms), n(200*U.ms); T0 = np.arange(-250, 51)  # onset grid, ms rel coarse onset
    SP = np.arange(1, 201) / 1e3
    R2 = {s: [] for s in ("smoothstep", "exponential", "linear")}; SPN = {s: [] for s in R2}
    for (ti, r, s, bp, b0, b1, ic) in REPS:
        y = envl(bp, 40)[ic-W0:ic+W1]; tt = (np.arange(y.size) - W0) / FS.m; yc = y - y.mean(); sst = (yc**2).sum()
        for sh in R2:
            best, bsp = np.inf, None
            for sp in SP:
                X = shape(sh, tt[None, :] - T0[:, None]/1e3, sp)   # (nt0, L)
                Xc = X - X.mean(1, keepdims=True); sxx = (Xc**2).sum(1); sxy = Xc @ yc
                ok = (sxx > 0) & (sxy > 0)
                sse = np.where(ok, sst - sxy**2/np.where(sxx > 0, sxx, 1), sst)
                k = sse.argmin()
                if sse[k] < best: best, bsp = sse[k], sp
            R2[sh].append(1 - best/sst); SPN[sh].append(bsp*1e3)
    A = np.array([R2[s] for s in R2]); names = list(R2)
    for i, s in enumerate(names):
        P(f" {s:11s} median R2 {np.median(A[i]):.4f} wins {(A.argmax(0)==i).sum()}/30 span med {np.median(SPN[s]):.1f}")
    best = A.max(0); gap = A.max(0) - A.min(0)
    P(f" best-shape R2 median {np.median(best):.3f} IQR {np.percentile(best,25):.3f}-{np.percentile(best,75):.3f}; best-minus-worst median {np.median(gap):.4f} max {gap.max():.4f}")
    w = (A[0] > A[1]).sum(); P(f" smoothstep > exponential {w}/30, two-sided sign p {stats.binomtest(int(w), 30).pvalue:.3g}")
    w = (A[0] > A[2]).sum(); P(f" smoothstep > linear {w}/30, p {stats.binomtest(int(w), 30).pvalue:.3g}")

if "E" in PARTS:
    P("\n== E. Report statistics recomputed from stated counts ==")
    P(f" sign 27/30 two-sided p {stats.binomtest(27,30).pvalue:.3g}; 24/30 {stats.binomtest(24,30).pvalue:.3g}")
    for lab, a, b in (("env40_naive ss>exp REAL 27/30 vs exp-truth 29/40", 27, 29), ("ML ss>exp REAL 24/30 vs exp-truth 15/40", 24, 15),
                      ("ML vs smoothstep-truth 24/40", 24, 24), ("ML vs linear-truth 23/40", 24, 23)):
        P(f" Fisher {lab}: p {stats.fisher_exact([[a,30-a],[b,40-b]]).pvalue:.3g}")
    pm = stats.fisher_exact([[24,6],[15,25]]).pvalue
    P(f" Bonferroni x63: {63*pm:.4f}; x21 rows only {21*pm:.4f}")
    # linear-win null cells from summary_calib section 3 (env40_naive real carrier)
    P(" calib sec.3 env40_naive real: smoothstep truth 7/6/27, exponential truth 6/9/25 -> linear wins 27/40, 25/40")
    for lab, real, syn in (("linear wins REAL 20/30 vs ss-truth 27/40", 20, 27), ("vs exp-truth 25/40", 20, 25)):
        P(f" Fisher {lab}: p {stats.fisher_exact([[real,30-real],[syn,40-syn]]).pvalue:.3g}")
    # harness rate SD ratios from final_checks (b)
    sd = [(3.57,3.05),(3.36,3.05),(3.15,3.05),(3.40,3.05),(3.69,3.21),(3.49,3.21),(3.39,3.21),(3.55,3.21)]
    r = [a/b-1 for a, b in sd]; P(f" per-trial SD increase {100*min(r):.1f}%-{100*max(r):.1f}%")
    P(f" 113-94 new tests = {113-94}; 1 miss / {16*72} trials = {1/(16*72):.5f}")

if "F" in PARTS:
    P("\n== F. Spectra (own Welch) and own SYNTHETIC calibration of the 40 Hz estimator ==")
    fb, Pb, Pq = None, [], []
    for (ti, r, s, bp, b0, b1, ic) in REPS:
        x = np.asarray(tasks[ti-1].EMG)[4].astype(float)
        seg = x[ic:ic+n(300*U.ms)]; f, p = signal.welch(seg - seg.mean(), FS.m, nperseg=256); Pb.append(p/p.sum())
        q = x[b0:b1]; f, p2 = signal.welch(q - q.mean(), FS.m, nperseg=256); Pq.append(p2/p2.sum()); fb = f
    Pb, Pq = np.mean(Pb, 0), np.mean(Pq, 0); mf = lambda p: fb[np.searchsorted(np.cumsum(p), .5)]
    P(f" burst median freq {mf(Pb):.0f} Hz, baseline {mf(Pq):.0f} Hz; >250 Hz burst {Pb[fb>250].sum():.3f} base {Pq[fb>250].sum():.3f}")
    ratios = np.load(f"{SCR}/fc_rat40.npy"); vreal = np.load(f"{SCR}/fc_v40.npy"); med_real = np.median(vreal)
    NS = 3000
    def colored(rng, p):
        w = np.fft.rfft(rng.normal(size=NS)); ff = np.fft.rfftfreq(NS, 1/FS.m)
        g = np.sqrt(np.interp(ff, fb, p)); v = np.fft.irfft(w*g, NS); return v / bpf(v).std()
    def sim(Rms, N, carrier, snr_mult, seed):
        out = []
        for k in range(N):
            rng = np.random.default_rng([seed, int(Rms*10), k])
            ton = 1.6 + rng.uniform(-.05, .05); ratio = rng.choice(ratios) * snr_mult
            S = np.clip((np.arange(NS)/FS.m - ton) / (Rms/1e3), 0, 1); S = S*S*(3-2*S)
            if carrier == "real": base, burst = colored(rng, Pq), colored(rng, Pb)
            else: base, burst = rng.normal(size=NS), rng.normal(size=NS)
            x = base + np.sqrt(max(ratio**2-1, 0)) * S * burst; bp = bpf(x)
            b0, b1 = n(0.4*U.s), n(1.2*U.s); ic = onset(bp, b0, b1, n(1.2*U.s))
            out.append(np.nan if ic is None else span(envl(bp, 40), b0, b1, ic)[0])
        return np.array(out)
    grid = (1, 10, 20, 30, 40, 60, 80, 120, 160)
    rng = np.random.default_rng(2026)
    for carrier, mult in (("real", 1.0), ("white", 1.0), ("real", 15/np.median(ratios)), ("real", 0.7)):
        S = {R: sim(R, 300, carrier, mult, 9100) for R in grid}
        auc = lambda a, b: (S[a][:, None] < S[b][None]).mean() + .5*(S[a][:, None] == S[b][None]).mean()
        comp = []
        cells = []
        for R in grid:
            s = S[R][np.isfinite(S[R])]; m = np.median(rng.choice(s, (4000, 30)), 1); lo, hi = np.percentile(m, [2.5, 97.5])
            if lo <= med_real <= hi: comp.append(R)
            cells.append(f"R{R}:{np.median(s):.1f}({lo:.1f}-{hi:.1f})")
        P(f" carrier {carrier} SNR x{mult:.2f} (median ratio {np.median(ratios)*mult:.1f}): AUC 20v30 {auc(20,30):.2f} 10v40 {auc(10,40):.2f} 10v80 {auc(10,80):.2f}; misses {sum(np.isnan(S[R]).sum() for R in grid)}")
        P(f"   cells {' '.join(cells)}")
        P(f"   R compatible with REAL 40 Hz median {med_real:.1f}: {comp}")

if "G" in PARTS:
    P("\n== G. Author CSV cross-checks (their outputs, FC arithmetic) ==")
    rows = list(csv.DictReader(open(f"{AUTH}/rise_real_reps.csv")))
    a40 = np.array([float(r["rise1090_ms"]) for r in rows if r.get("fc") == "40" and r.get("top_s") == "0.2"])
    v40 = np.load(f"{SCR}/fc_v40.npy")
    P(f" author vs FC 40 Hz spans: max |diff| {np.nanmax(np.abs(a40 - v40)):.3g} ms over {a40.size} reps")
    fits = list(csv.DictReader(open(f"{AUTH}/rise_real_fits.csv")))
    ml = {}
    for r in fits:
        if r["method"] == "ml_bp": ml.setdefault((r["task"], r["rep"]), {})[r["shape"]] = (float(r["loglik"]), float(r["span1090_ms"]))
    w = sum(d["smoothstep"][0] > d["exponential"][0] for d in ml.values())
    P(f" ML smoothstep > exponential {w}/{len(ml)}")
    best = [max(d.items(), key=lambda kv: kv[1][0])[1][1] for d in ml.values()]
    P(" ML best-shape span:", fmt(desc(best)), f"| at >=198 ms: {sum(b >= 198 for b in best)}")
    sm = [d["smoothstep"][1] for d in ml.values()]
    P(" ML smoothstep span (band_infer 'ML span'):", fmt(desc(sm)))
    # calib2: separation and compatibility from their synthetic CSVs, FC's own resampling
    import glob; syn = {}
    for f in glob.glob(f"{AUTH}/calib2/R*.csv"):
        for r in csv.DictReader(open(f)):
            if r["est"] in ("rise1090_fc40", "ml_bp_span") and r["val"] not in ("", "nan"):
                syn.setdefault(r["est"], {}).setdefault(float(r["R_ms"]), []).append(float(r["val"]))
    rng = np.random.default_rng(11)
    for e, real in (("rise1090_fc40", v40), ("ml_bp_span", np.array(sm))):
        S = {R: np.array(v) for R, v in syn[e].items()}
        auc = lambda a, b: (S[a][:, None] < S[b][None]).mean() + .5*(S[a][:, None] == S[b][None]).mean()
        comp = [int(R) for R in sorted(S) if (lambda m: np.percentile(m, 2.5) <= np.median(real) <= np.percentile(m, 97.5))(np.median(rng.choice(S[R], (4000, 30)), 1))]
        P(f" {e}: n per R {sorted({R: len(v) for R, v in S.items()}.items())[:2]}..; AUC 20v30 {auc(20.,30.):.3f} 10v80 {auc(10.,80.):.3f}; compatible R {comp}")

if "H" in PARTS:
    P("\n== H. Harness (system under test, FC scratch copies) ==")
    py = "/tmp/venv-ci-3.12/bin/python"
    code = r'''
import sys, numpy as np, json
from scipy import stats
from emg_onset_lead import Harness, SyntheticSource, MinJerkSource
from emg_onset_lead.sources import DEFAULT_FS_EMG, DEFAULT_FS_IMU
print("defaults", DEFAULT_FS_EMG, DEFAULT_FS_IMU, SyntheticSource().fs_emg, SyntheticSource().fs_imu)
for cls in (SyntheticSource, MinJerkSource):
    def run(fe, fi):
        return np.array([[r.lead_ms - r.true_lead_ms for r in Harness.run(cls(n_subjects=4, n_sessions=3, n_trials=6, seed=s, fs_emg=fe, fs_imu=fi))] for s in range(500, 516)])
    b = run(2000., 150.)
    for fe, fi in ((1000., 125.), (2048., 125.)):
        x = run(fe, fi); d = np.nanmean(x - b, axis=1); t = stats.t.ppf(.975, d.size-1); se = d.std(ddof=1)/np.sqrt(d.size)
        print(f"FC seeds 500-515 {cls.__name__} {fe:g}/{fi:g}: shift {d.mean():+.3f} ms CI {d.mean()-t*se:+.3f}..{d.mean()+t*se:+.3f}; SD ratio {np.nanstd(x,ddof=1)/np.nanstd(b,ddof=1):.3f}; misses {np.isnan(x).sum()} vs {np.isnan(b).sum()}", flush=True)
# seed collision
a = np.array([[np.random.default_rng([sd, s]).normal(0, 8.), np.random.default_rng([sd, s, 0]).normal(0, 6.)] for sd in range(200, 260) for s in range(16)])
print("seed collision: corr", round(float(np.corrcoef(a[:,0], a[:,1])[0,1]), 6), "ratio", np.unique(np.round(a[:,1]/a[:,0], 6)))
# real-level SNR (median HS02 ratio 4.7): does the rate change matter there? (not run by the author)
for fe, fi in ((2000., 150.), (1000., 125.)):
    x = np.array([[r.lead_ms - r.true_lead_ms for r in Harness.run(SyntheticSource(n_subjects=4, n_sessions=3, n_trials=6, seed=s, fs_emg=fe, fs_imu=fi, emg_snr=4.7))] for s in range(500, 516)])
    print(f"SNR 4.7 {fe:g}/{fi:g}: mean err {np.nanmean(x):+.2f} SD {np.nanstd(x,ddof=1):.2f} misses {np.isnan(x).sum()}/{x.size}", flush=True)
for bad in (0, -1, float('nan'), float('inf'), 800, 100):
    try:
        list(Harness.run(SyntheticSource(n_subjects=1, n_sessions=1, n_trials=1, fs_emg=bad))); print("fs_emg", bad, "ACCEPTED")
    except Exception as e: print("fs_emg", bad, "->", type(e).__name__, str(e)[:90])
for bad in (10, 0):
    try:
        list(Harness.run(SyntheticSource(n_subjects=1, n_sessions=1, n_trials=1, fs_imu=bad))); print("fs_imu", bad, "ACCEPTED")
    except Exception as e: print("fs_imu", bad, "->", type(e).__name__, str(e)[:90])
'''
    env = dict(os.environ, PYTHONPATH=f"{SCR}/repo_31bf3c4/src")
    P(subprocess.run([py, "-c", code], env=env, capture_output=True, text=True).stdout)
    # defaults byte-identical: CLI default-ish run on base vs branch
    outs = {}
    for c in ("504c035", "31bf3c4"):
        d = tempfile.mkdtemp(prefix=f"fcS2_{c}_")
        r = subprocess.run([py, "-m", "emg_onset_lead.cli", "run", "--synthetic", "--subjects", "4", "--sessions", "3", "--trials", "4", "--out", d],
                           env=dict(os.environ, PYTHONPATH=f"{SCR}/repo_{c}/src"), capture_output=True, text=True)
        outs[c] = (open(f"{d}/trials.csv").read(), json.load(open(f"{d}/summary.json")), r.returncode)
    P(" CLI exit codes", outs["504c035"][2], outs["31bf3c4"][2], "| trials.csv identical:", outs["504c035"][0] == outs["31bf3c4"][0])
    a, b = outs["504c035"][1], outs["31bf3c4"][1]
    bd = dict(b); bd["demo"] = {k: v for k, v in b["demo"].items() if k not in ("fs_emg_hz", "fs_imu_hz")}
    P(" summary.json identical except new demo.fs_* keys:", a == bd, "| new keys:", {k: b["demo"][k] for k in ("fs_emg_hz", "fs_imu_hz")})
    for flag in (["--fs-emg", "0"], ["--fs-imu", "nan"], ["--fs-emg", "800"]):
        d = tempfile.mkdtemp()
        r = subprocess.run([py, "-m", "emg_onset_lead.cli", "run", "--synthetic", "--subjects", "1", "--sessions", "1", "--trials", "1", "--out", d] + flag,
                           env=dict(os.environ, PYTHONPATH=f"{SCR}/repo_31bf3c4/src"), capture_output=True, text=True)
        P(f" CLI {' '.join(flag)} -> exit {r.returncode}: {(r.stderr.strip().splitlines() or [''])[-1][:120]}")
    dif = subprocess.run(["git", "-C", "/workspace/sv-s2", "diff", "--stat", "504c035", "31bf3c4"], capture_output=True, text=True).stdout
    P(" files changed 504c035..31bf3c4:\n" + dif)
    pv = subprocess.run(["git", "-C", "/workspace/sv-s2", "diff", "-U0", "504c035", "31bf3c4", "--", "src"], capture_output=True, text=True).stdout
    for key in ("68.67", "PLANNED_SHAPE", "hold", "margin", "miss", "12.0", "proportional", "baseline"):
        hits = [l for l in pv.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---")) and key in l]
        P(f"  protected-value grep '{key}': {len(hits)} changed src lines" + (f" -> {hits[:3]}" if hits else ""))

if "I" in sys.argv[1:2] and sys.argv[1] == "I":  # extra, run separately: python3 check_S2.py I
    P("\n== I. Paired rate shift at HS02-level SNR 4.7 (not run by the author) ==")
    code = r'''
import numpy as np
from scipy import stats
from emg_onset_lead import Harness, SyntheticSource
def run(fe,fi): return np.array([[r.lead_ms-r.true_lead_ms for r in Harness.run(SyntheticSource(n_subjects=4,n_sessions=3,n_trials=6,seed=s,fs_emg=fe,fs_imu=fi,emg_snr=4.7))] for s in range(500,516)])
b=run(2000.,150.)
for fe,fi in ((1000.,125.),(2048.,125.)):
    x=run(fe,fi); d=np.nanmean(x-b,1); se=d.std(ddof=1)/4; t=stats.t.ppf(.975,15)
    print(f"SNR4.7 {fe:g}/{fi:g}: paired shift {d.mean():+.3f} CI {d.mean()-t*se:+.3f}..{d.mean()+t*se:+.3f} p {stats.ttest_1samp(d,0).pvalue:.3g}; SD {np.nanstd(x,ddof=1):.2f} vs {np.nanstd(b,ddof=1):.2f}")
'''
    P(subprocess.run(["/tmp/venv-ci-3.12/bin/python", "-c", code], env=dict(os.environ, PYTHONPATH=f"{SCR}/repo_31bf3c4/src"), capture_output=True, text=True).stdout)


if len(sys.argv) > 1 and sys.argv[1] == "J":  # v2 new claim: same-seed lead-error SD at SNR 15 vs 4.7
    P("\n== J. v2 claim: per-trial lead-error SD, SNR 15 vs 4.7, SAME seeds (FC code, 31bf3c4 copy) ==")
    code = r"""
import sys, numpy as np
from emg_onset_lead import Harness, SyntheticSource
tree = sys.argv[1]
for lo in (100, 500):
    res = {}
    for snr in (15.0, 4.7):
        e = []
        for s in range(lo, lo + 16):
            for r in Harness.run(SyntheticSource(n_subjects=4, n_sessions=3, n_trials=6, seed=s, emg_snr=snr)):
                e.append(r.lead_ms - r.true_lead_ms)
        e = np.asarray(e); ok = e[np.isfinite(e)]
        res[snr] = ok
        print(f"[{tree}] seeds {lo}-{lo+15} SNR {snr:g}: n {e.size} misses {e.size-ok.size} mean {ok.mean():+.3f} SD(ddof1) {ok.std(ddof=1):.3f} SD(ddof0) {ok.std():.3f}", flush=True)
    print(f"[{tree}] seeds {lo}-{lo+15}: SD ratio 4.7/15 = {res[4.7].std(ddof=1)/res[15.0].std(ddof=1):.3f}", flush=True)
"""
    for tree in ("repo_31bf3c4", "repo_524059c"):
        if not os.path.isdir(f"{SCR}/{tree}/src"):
            P(f" {tree}: not present"); continue
        r = subprocess.run(["/tmp/venv-ci-3.12/bin/python", "-c", code, tree], env=dict(os.environ, PYTHONPATH=f"{SCR}/{tree}/src"), capture_output=True, text=True)
        P(r.stdout + r.stderr[-500:])
