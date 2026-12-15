"""FC round 3 (rerun of round-2 code), PR #14 @ 38b65ed: own two-channel (joint - pivot) chain with per-channel and common faults,
frozen-count and cross-check; one-channel stuck sensitivity with a tight decel limit; frozen-check vs noise.
Own code (drop/catch model and helpers from check_PR14_r3rerun.py, which is FC's own round-1 code)."""
import math, numpy as np
main = open("/workspace/fc_check/sessions_r1/check_PR14_r3rerun.py").read()
exec(main.split("# ---------------------------------------------------------------- D.")[0].split("# ---------------------------------------------------------------- C.")[0])
exec("def peak_of(t_on, Th): return traj(t_on, Th, dt=1e-4)[3]\n")
TB0, TEND = -0.050, 0.40
score = lambda pk: pk + GUARD > 10.0
KLO, KHI = 0.7344681196147431, 1.2655318803852569
def mk(delta, Th):
    ton = brentq(lambda x: peak_of(x, Th) - (10.0 + delta), 0.05, 0.30, xtol=1e-12); return traj(ton, Th)
def play(x, b, rng):
    out = np.empty_like(x); c = x[:, 0] + rng.uniform(-b / 2, b / 2, x.shape[0])
    for j in range(x.shape[1]):
        c = np.minimum(np.maximum(c, x[:, j] - b / 2), x[:, j] + b / 2); out[:, j] = c
    return out
def hold(v, mask):
    idx = np.maximum.accumulate(np.where(mask, 0, np.arange(v.shape[1])[None, :]), axis=1); return np.take_along_axis(v, idx, 1)
def longest(v, post):
    same = np.zeros(v.shape, bool); same[:, 1:] = (v[:, 1:] == v[:, :-1]) & post[:, 1:] & post[:, :-1]
    best = np.zeros(v.shape[0]); cur = np.zeros(v.shape[0])
    for j in range(v.shape[1]):
        cur = np.where(same[:, j], cur + 1, 0); best = np.maximum(best, cur)
    return best
def sim2(tr, n, seed, k=KLO, pivot=True, sig=1.0, jf=None, pf=None, cf=None, cref=False, chunk=500):
    tt, dd, tc, pk = tr; rng = np.random.default_rng(np.random.SeedSequence(seed)); R = {x: [] for x in ("peak", "mb", "dec", "run", "ref")}
    npts = int(round((TEND - TB0) * fs))
    for c0 in range(0, n, chunk):
        m = min(chunk, n - c0); ts = TB0 + rng.uniform(0, 1 / fs, m)[:, None] + np.arange(npts)[None, :] / fs
        tm = ts - rng.uniform(-skew_max, skew_max, m)[:, None]; ang = -np.interp(ts - lat, tt, dd, left=0, right=dd[-1])
        ftime = lambda f: np.full(m, f["t"]) if "t" in f else rng.uniform(0, tc, m)
        ct = ftime(cf) if cf and cf["kind"] in ("stuck",) else None
        def chan(x, f, sgn):
            for g in (f, cf):
                if not g: continue
                if g["kind"] == "gain": x = x * (1 + g["size"])
                if g["kind"] == "drift": x = x + sgn * g["size"] * (ts - TB0)
                if g["kind"] == "backlash": x = play(x, g["size"], rng)
            if sig: x = x + rng.normal(0, sig * q, x.shape)
            v = np.floor((x + rng.uniform(0, q, (m, 1))) / q) * q
            for g in (f, cf):
                if not g: continue
                tcom = ct if g is cf else None
                if g["kind"] == "stuck": v = hold(v, ts >= (ftime(g) if tcom is None else tcom)[:, None])
                if g["kind"] == "intermittent":
                    ep = np.zeros(ts.shape, bool)
                    for _ in range(int(g["rate"] * (TEND - TB0) * 3)):
                        s0 = rng.uniform(TB0, TEND, m)[:, None]; on = rng.uniform(0, 1, m)[:, None] < 1 / 3
                        ep |= on & (ts >= s0) & (ts < s0 + g["size"])
                    v = hold(v, ep)
                if g["kind"] == "slip": v = v + sgn * g["size"] * (ts >= ftime(g)[:, None])
            return v
        vj = chan(k * ang if pivot else ang, jf, +1.0)
        vp = chan((k - 1) * ang, pf, -1.0) if pivot else None
        val = vj - vp if pivot else vj
        bm = (tm >= -0.05) & (tm < 0); base = (val * bm).sum(1) / bm.sum(1); dm = base[:, None] - val; post = tm >= 0
        R["peak"].append(np.where(post, dm, -np.inf).max(1))
        i100 = (tm <= 0.1).sum(1) - 1; R["mb"].append(dm[np.arange(m), i100] < 0.5 * d100)
        W = 15; vc = (dm[:, W:] - dm[:, :-W]) * fs / W; R["dec"].append((-(vc[:, W:] - vc[:, :-W]) * fs / W).max(1))
        rn = longest(vj, post); rn = np.maximum(rn, longest(vp, post)) if pivot else rn; R["run"].append(rn / fs)
        x = ang + (rng.normal(0, sig * q, ang.shape) if sig else 0); vr = np.floor((x + rng.uniform(0, q, (m, 1))) / q) * q
        if cref and ct is not None: vr = hold(vr, ts >= ct[:, None])
        br = (vr * bm).sum(1) / bm.sum(1); R["ref"].append(np.where(post, br[:, None] - vr, -np.inf).max(1))
    return {x: np.concatenate(v) for x, v in R.items()}
def row(r, alim, runlim=0.010, tol=0.05):
    drop = score(r["peak"]); b = r["mb"] | (r["dec"] > alim); ru = b | (r["run"] > runlim); x = ru | (np.abs(r["peak"] - r["ref"]) > tol)
    f = lambda msk: (msk.mean(), cp(int(msk.sum()), msk.size))
    return dict(miss=f(~drop), base=f(~drop & ~b), run=f(~drop & ~ru), xchk=f(~drop & ~x), flag=x.mean())
def fmt(d): return " | ".join(f"{k} {v[0]*100:.1f}% ({v[1][0]*100:.1f}-{v[1][1]*100:.1f})" for k, v in d.items() if k != "flag") + f" | flagged(all) {d['flag']*100:.1f}%"
print("== R2-A two-channel clean max decel (1 count/channel, 4 T_h x 3 k x 1000) ==")
TR = {Th: mk(0.0, Th) for Th in (15.0, 20.0, 30.0, 50.0)}
cl = [sim2(TR[Th], 1000, 100 + i, k=kv) for i, (Th, kv) in enumerate([(a, b) for a in TR for b in (KLO, 1.0001, KHI)])]
cmax = max(c["dec"].max() for c in cl); at = math.ceil(cmax / 500) * 500
print(f"  clean max decel {cmax:.0f} -> tight limit {at:.0f} (PR: 57678 -> 58000); clean longest run {max(c['run'].max() for c in cl)*1e3:.2f} ms (PR 1.13)")
print(f"  clean flagged: base {np.mean([(c['mb']|(c['dec']>at)).mean() for c in cl])*100:.2f}%, +run {np.mean([(c['mb']|(c['dec']>at)|(c['run']>0.01)).mean() for c in cl])*100:.2f}%, +xchk {np.mean([(c['mb']|(c['dec']>at)|(c['run']>0.01)|(np.abs(c['peak']-c['ref'])>0.05)).mean() for c in cl])*100:.2f}%")
print("\n== R2-B fault rows, k_lo, true peak 10.01, T_h 30, 2000 trials; cumulative: missed | base(motion+decel) | +frozen 10 ms | +xchk 0.05 ==")
trf = mk(0.01, 30.0)
ROWS = [("joint stuck during", dict(jf=dict(kind="stuck"))), ("pivot stuck onset", dict(pf=dict(kind="stuck", t=0.0))), ("pivot stuck during", dict(pf=dict(kind="stuck"))),
        ("joint partial stick 5ms@20/s", dict(jf=dict(kind="intermittent", size=0.005, rate=20.0))), ("pivot partial stick", dict(pf=dict(kind="intermittent", size=0.005, rate=20.0))),
        ("joint slip 0.05", dict(jf=dict(kind="slip", size=0.05))), ("joint slip 0.2", dict(jf=dict(kind="slip", size=0.2))), ("pivot slip 0.05", dict(pf=dict(kind="slip", size=0.05))),
        ("joint backlash 0.05", dict(jf=dict(kind="backlash", size=0.05))), ("joint backlash 0.2", dict(jf=dict(kind="backlash", size=0.2))),
        ("joint drift 0.2/s", dict(jf=dict(kind="drift", size=0.2))), ("pivot drift 0.2/s", dict(pf=dict(kind="drift", size=0.2))),
        ("common DAQ freeze", dict(cf=dict(kind="stuck"))), ("common freeze incl ref", dict(cf=dict(kind="stuck"), cref=True)), ("common gain -0.5%", dict(cf=dict(kind="gain", size=-0.005))),
        ("pivot stuck onset, no noise", dict(pf=dict(kind="stuck", t=0.0), sig=0.0)), ("joint stuck during, no noise", dict(jf=dict(kind="stuck"), sig=0.0))]
for i, (lab, kw) in enumerate(ROWS):
    rr = sim2(trf, 2000, 200 + i, **kw)
    print(f"  {lab:30s}: " + fmt(row(rr, at)), flush=True)
    print(f"  {'  (at PR limit 58000)':30s}: " + fmt(row(rr, 58000.0)), flush=True)
r = sim2(mk(-0.05, 30.0), 2000, 300, k=KHI, pf=dict(kind="stuck", t=0.0)); dr = score(r["peak"])
print(f"  pivot stuck onset at k_hi on true 9.95: false DROP {dr.mean()*100:.1f}%; frozen-count flags {(r['run']>0.01).mean()*100:.1f}%")
print("\n== R2-C frozen-count check vs noise (one channel, k 1, 1000 clean (peak 10.00) / 1000 stuck U[0,t_c] (10.01)) ==")
tr0 = mk(0.0, 30.0)
for s in (0.0, 0.25, 0.5, 1.0):
    c = sim2(tr0, 1000, 400 + int(s * 4), pivot=False, sig=s); st = sim2(trf, 1000, 500 + int(s * 4), pivot=False, sig=s, jf=dict(kind="stuck"))
    print(f"  sigma {s:4} counts: clean longest {c['run'].max()*1e3:.2f} ms, stuck shortest {st['run'].min()*1e3:.1f} ms, clean flagged at 10 ms {(c['run']>0.01).mean()*100:.1f}%, separated {c['run'].max() < st['run'].min()}")
print("\n== R2-D one-channel stuck sensitivity, n 4000, CP 95%: missed | after 50k | after tight | after tight+frozen ==")
cl1 = [sim2(TR[Th], 1000, 600 + i, pivot=False) for i, Th in enumerate(TR)]
c1 = max(c["dec"].max() for c in cl1); at1 = math.ceil(c1 / 500) * 500
print(f"  one-channel clean max (1 count) {c1:.0f} -> tight {at1:.0f} (PR 38452 -> 38500)")
def sens(tr, hi, seed, sig=0.0):
    r = sim2((tr[0], tr[1], hi, tr[3]), 4000, seed, pivot=False, sig=sig, jf=dict(kind="stuck")); dr = score(r["peak"])
    f = lambda msk: f"{msk.mean()*100:.1f}% ({cp(int(msk.sum()),msk.size)[0]*100:.1f}-{cp(int(msk.sum()),msk.size)[1]*100:.1f})"
    m50 = ~dr & ~(r["mb"] | (r["dec"] > 5e4)); mt = ~dr & ~(r["mb"] | (r["dec"] > at1)); mr = mt & ~(r["run"] > 0.01)
    return f"missed {f(~dr)} | 50k {f(m50)} | tight {f(mt)} | tight+frozen {f(mr)} | <5deg share of 50k misses {np.mean(r['peak'][m50] < 5)*100:.0f}%"
i10 = lambda tr: tr[0][np.argmax(tr[1] >= 10.0)]
cases = [("base", trf, trf[2], 0.0), ("base 1 count", trf, trf[2], 1.0), ("base 0.5 count", trf, trf[2], 0.5)]
for dl in (0.1, 1.0, 3.0): t_ = mk(dl, 30.0); cases.append((f"delta {dl}", t_, t_[2], 0.0))
for Th in (15.0, 20.0, 50.0): t_ = mk(0.01, Th); cases.append((f"T_h {Th:.0f}", t_, t_[2], 0.0))
cases += [("window U[0,t10]", trf, i10(trf), 0.0), ("window U[0,T_END]", trf, TEND, 0.0)]
for j, (lab, t_, hi, sg) in enumerate(cases): print(f"  {lab:18s}: {sens(t_, hi, 700 + j, sg)}", flush=True)
print(f"  CP check: 105/400 -> {cp(105,400)}; 0/4000 upper {cp(0,4000)[1]*100:.3f}%")
