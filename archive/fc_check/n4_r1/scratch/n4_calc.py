"""Innovator N4 (S-N4 cross-user transfer). Every number in n4_report.md comes from here.
Deterministic: numpy SeedSequence(2026112804). Synthetic signals only; no dataset is read or downloaded.
Labels: [src] = taken from a cited source; [guess] = assumption, flagged in the report."""
import numpy as np
SS = np.random.SeedSequence(2026112804)
def rng(): return np.random.default_rng(SS.spawn(1)[0])
P = lambda *a: print(*a)

# ---------------------------------------------------------------- A. scale and hardware barriers
P("A. data scale and hardware barriers")
meta_generic = 6527          # [src] Kaifosh 2025, participants behind the generic handwriting model
meta_public_train = 80       # [src] generic-neuromotor-interface README: 80 train / 10 val / 10 test per task
elbow_cc = {"Toro-Ossaba CC BY": 10, "Quesada CC BY-SA": 17}   # [src] Zenodo records (Rojas-Martinez count unverified)
n_elbow = sum(elbow_cc.values())
P(f"  Meta generic model used {meta_generic} participants; the public release trains on {meta_public_train} per task -> {meta_generic/meta_public_train:.0f}x less")
P(f"  verified-count commercial elbow sets: {n_elbow} people -> {meta_generic/n_elbow:.0f}x below the scale that made wrist generic models work")
for ch in [16, 4, 2]:
    P(f"  cross-spectral features per band, {ch} ch: {ch*(ch+1)//2}")
P(f"  16 ch -> 2 ch keeps {3/136*100:.1f}% of the per-band covariance entries (136 -> 3)")
fc_env = 3.6                 # [src] MyoWare 2.0 class envelope, 1st-order 3.6 Hz
P(f"  1st-order 3.6 Hz envelope: low-frequency group delay {1e3/(2*np.pi*fc_env):.1f} ms; magnitude at 10 Hz {1/np.sqrt(1+(10/fc_env)**2):.3f}")
# fraction of EMG power above 100 Hz (DB5 Myo 200 Hz Nyquist) for a generic sEMG spectrum model [guess: Shwedyk-type, fl 60 Hz, fh 120 Hz]
f = np.linspace(1, 1000, 20000); fl, fh = 60., 120.
S = fh**4*f**2/((f**2+fl**2)*(f**2+fh**2)**2)
band = (f >= 20) & (f <= 450)
P(f"  [guess spectrum] share of 20-450 Hz EMG power above 100 Hz (lost at 200 Hz sampling): {S[band & (f>100)].sum()/S[band].sum()*100:.1f}%; median freq {f[band][np.searchsorted(np.cumsum(S[band])/S[band].sum(),0.5)]:.0f} Hz")

# ---------------------------------------------------------------- B. classical few-shot baseline vs the sketch's curve
P("B. classical calibration time vs the sketch's few-shot points")
clancy_s, clancy_err = 52, 4.65   # [src] Clancy 2012 TBME, elbow, 33 subjects (MVC-normalised)
for m in [1, 5, 20]:
    P(f"  sketch point {m:2d} min = {m*60/clancy_s:.1f}x Clancy's 52 s calibration (already {clancy_err}% MVC error)")
P("  Wang/Clancy 2024 cross-joint TL: 20 s fine-tune 6.03% MVT vs linear regression with 40 s (src); headroom for pretraining is the 0-52 s region")

# ---------------------------------------------------------------- C. what a cross-user prior on P is worth
P("C. value of a population prior on the EMG-torque exponent P (in calibration holds)")
s1 = [0.064, 0.111]          # [src] FC N3 r2: per-session sd(P_hat) with 1 hold per level
sp = [0.11, 0.14]            # [src] Huang 2023 biceps, between-subject sd of b (distal 0.14, proximal 0.11)
for a in s1:
    for b in sp:
        P(f"  s1 {a:.3f}, prior sd {b:.2f}: prior = {a**2/b**2:.2f} holds per level")

# ---------------------------------------------------------------- D. placement tolerance for carrying P across donnings
P("D. Idea 1: placement tolerance for carrying P across donnings")
grad = (1.14-1.04)/(7*8)     # [src] Huang 2023: b proximal 1.14 vs distal 1.04, rows 3-4 vs 10-11, 8 mm pitch -> 56 mm
Pm = (1.14+1.04)/2
P(f"  gradient {grad:.5f} per mm (mean b {Pm:.2f})")
for mm in [5, 10, 20, 30]:
    dP = grad*mm
    P(f"  re-donning error {mm:2d} mm: dP {dP:.3f}; probe tau_h error {dP/Pm*100:.1f}%; decoder error at 2x from ref level {dP*np.log(2)/Pm*100:.1f}%")
P(f"  5% probe budget -> tolerance {0.05*Pm/grad:.0f} mm (group-mean gradient; local IZ gradient may be steeper [guess])")
# holds needed to show |dP| < 0.055 between two donnings (TOST one-sided 95%), true dP = gradient*10 mm
eq = 0.05*Pm; d0 = grad*10
for a in s1:
    n = (1.645*np.sqrt(2)*a/(eq-d0))**2
    P(f"  s1 {a:.3f}: holds/level/donning for equivalence at +-{eq:.3f} (true dP {d0:.3f}): {np.ceil(n):.0f}")
hold_s, rest_s = 5, 10       # [guess] hold and rest durations
for a in s1:
    n = np.ceil((1.645*np.sqrt(2)*a/(eq-d0))**2)
    P(f"  -> session time, 3 levels x 3 donnings, {hold_s}+{rest_s} s per hold: {n*9*(hold_s+rest_s)/60:.0f} min; 2 donnings: {n*6*(hold_s+rest_s)/60:.0f} min")
per_session_old = (4*3, 8*3)
P(f"  per-session cost now (FC N3 #9): {per_session_old[0]}-{per_session_old[1]} holds; with P carried: 1 known-load hold + 60 s rest -> saves {per_session_old[0]-1}-{per_session_old[1]-1} holds = {(per_session_old[0]-1)*15/60:.1f}-{(per_session_old[1]-1)*15/60:.1f} min at 15 s/hold every session")

# ---------------------------------------------------------------- E. operating point
P("E. operating point in %MVC (population MVC, no MVC measured)")
mvc = (60.3, 12.6)           # [src] PMC7050840 elbow flexion at 90 deg
for L in [2.632, 3.093, 4.352, 4.813]:
    for sh in [1.0, 0.5]:
        lo, mid, hi = [L*sh/m*100 for m in (mvc[0]+mvc[1], mvc[0], mvc[0]-mvc[1])]
        P(f"  L {L:.3f} N*m, human share {sh}: {mid:.1f}% MVC (range {lo:.1f}-{hi:.1f})")

# ---------------------------------------------------------------- F. Idea 1: cumulant gain anchor (shot-noise sEMG model)
P("F. Kill K1 (cumulant gain anchor): gain from 2nd/4th cumulants; synthetic shot-noise sEMG [all pool parameters guess, Fuglevand-style]")
fs = 2000
NMU = 120
i = np.arange(NMU)
RT = np.exp(np.log(30)*i/NMU)/30*50          # recruitment threshold, % drive (last at 50%)
Pf = np.exp(np.log(100)*i/NMU)               # twitch force range 100
r0 = rng(); depth0 = r0.uniform(2, 12, NMU)  # mm
def amps(depth, lam=4.0): return np.sqrt(Pf)*np.exp(-depth/lam)
def muap(w):
    t = np.arange(-6*w, 6*w+1/fs, 1/fs)
    h = -t/w*np.exp(-0.5*(t/w)**2); return h/np.abs(h).max()
W0 = 1.2e-3                                   # s, MUAP width parameter -> MDF check below
def rates(e): return np.where(e >= RT, np.minimum(8+0.6*(e-RT), 25), 0.0)
def force(e): return np.sum(Pf*np.where(e >= RT, 1-np.exp(-rates(e)/12), 0))
def emg(e, T, g=1.0, depth=depth0, w=W0, sn=0.0, R=None):
    n = int(T*fs); x = np.zeros(n); A = amps(depth); fr = rates(e)
    for k in np.nonzero(fr)[0]:
        isi = 1/fr[k]; m = int(T/isi)+3
        st = np.cumsum(R.normal(isi, 0.2*isi, m)) + R.uniform(0, isi)
        idx = (st[st < T]*fs).astype(int); x[idx] += A[k]
    x = np.convolve(x, muap(w), mode="same")*g
    return x + R.normal(0, sn, n)
def cum(x):
    x = x - x.mean(); c2 = np.mean(x**2); c4 = np.mean(x**4) - 3*c2**2; return c2, c4
def mdf(x):
    X = np.abs(np.fft.rfft(x - x.mean()))**2; fr_ = np.fft.rfftfreq(len(x), 1/fs)
    b = (fr_ >= 20) & (fr_ <= 450); c = np.cumsum(X[b]); return fr_[b][np.searchsorted(c, c[-1]/2)]
fmax = force(100.0)
def drive_for(pct):  # % of max force -> drive
    lo, hi = 0.0, 100.0
    for _ in range(50):
        mid = (lo+hi)/2; lo, hi = (mid, hi) if force(mid)/fmax*100 < pct else (lo, mid)
    return (lo+hi)/2
levels = np.array([2, 3, 4, 5, 6, 8, 10, 13, 16])   # % MVC grid (covers E's 3.6-13%)
R = rng()
ref = []
for p in levels:
    e = drive_for(p); x = emg(e, 120, R=R); c2, c4 = cum(x); ref.append((p, c2, c4, c2**2/c4, c4/c2, mdf(x)))
ref = np.array(ref)
P("  ref session (gain 1): %MVC | c2 | excess kurtosis | lam_hat=c2^2/c4 | r=c4/c2 | MDF Hz")
for p, c2, c4, lam, r, md in ref:
    P(f"   {p:4.0f} | {c2:.4f} | {c4/c2**2:.3f} | {lam:.4f} | {r:.4f} | {md:.0f}")
mono = np.all(np.diff(ref[:, 3]) > 0)
P(f"  lam_hat monotonic in level: {mono}")
lam_ref, r_ref, c2_ref, md_ref = ref[:, 3], ref[:, 4], ref[:, 1], np.median(ref[:, 5])
# smooth reference: log-log fits (the raw table is non-monotonic, see above)
lp = np.log(levels)
aL, bL = np.polyfit(lp, np.log(lam_ref), 1); aR, bR = np.polyfit(lp, np.log(r_ref), 1); aC, bC = np.polyfit(lp, np.log(c2_ref), 1)
P(f"  log-log slopes vs %MVC: lam_hat {aL:.2f}, r {aR:.2f}, c2 {aC:.2f} -> lam_hat noise amplified x{aR/aL/2:.2f} into gain (half the r/lam slope ratio)")
def anchor(x, sn2=0.0, widthcorr=True):
    c2, c4 = cum(x); c2 -= sn2
    wr = md_ref/mdf(x) if widthcorr else 1.0           # width ratio from spectrum
    lam = c2**2/c4/wr
    lpp = (np.log(max(lam, 1e-9)) - bL)/aL              # gain-free level estimate
    rr = np.exp(aR*lpp + bR)
    return np.sqrt(max(c4, 1e-12)/c2/rr*wr)             # effective gain on c2 (sqrt)
def true_gain(p, **kw):
    e = drive_for(p); c2n = np.mean([cum(emg(e, 120, R=rng(), **kw))[0] for _ in range(2)])
    c2n -= kw.get("sn", 0)**2
    return np.sqrt(c2n/np.exp(aC*np.log(p) + bC))
conds = [("pure gain x0.6 (pot/impedance)", dict(g=0.6)),
         ("noise floor sd=0.5*rms@4%, rest-corrected", dict(sn=0.5*np.sqrt(np.interp(4, levels, c2_ref)))),
         ("width +15% (fatigue-like CV drop)", dict(w=W0*1.15)),
         ("electrode 2 mm farther: gain exp(-2/4) + width +15%", dict(depth=depth0+2, w=W0*1.15)),
         ("re-don shift: 30% of MU depths redrawn", "shift30"),
         ("re-don shift: 60% of MU depths redrawn", "shift60")]
res = {}
for name, kw in conds:
    if isinstance(kw, str):
        Rr = rng(); d = depth0.copy(); frac = 0.3 if kw == "shift30" else 0.6
        sel = Rr.random(NMU) < frac; d[sel] = Rr.uniform(2, 12, sel.sum()); kw = dict(depth=d)
    gts = np.mean([true_gain(p, **kw) for p in [4, 7, 10, 13]])
    errs = {}
    for T in [30, 120, 240]:
        gh = []
        for t in range(12):
            Rt = rng(); p = Rt.uniform(3.6, 13)          # unknown load in E's range
            gh.append(anchor(emg(drive_for(p), T, R=Rt, **kw), sn2=kw.get("sn", 0)**2))
        gh = np.array(gh); errs[T] = (np.median(gh/gts-1)*100, np.std(gh/gts)*100)
    res[name] = errs
    P(f"  {name}: true eff. gain {gts:.3f}; anchor err median/sd %: " +
      " | ".join(f"{T}s {errs[T][0]:+.1f}/{errs[T][1]:.1f}" for T in errs))
worst_sd = max(v[240][1] for v in res.values()); worst_med = max(abs(v[240][0]) for v in res.values())
P(f"  worst at 240 s: |median| {worst_med:.1f}%, sd {worst_sd:.1f}% vs 5% budget -> {'FAIL' if max(worst_sd, worst_med) > 5 else 'PASS'} in this model")
# RVC baseline: one known-load 10 s hold at 7% under same model
P("  baselines on same model (pure gain x0.6):")
Rb = rng(); rv = []
for t in range(16):
    x = emg(drive_for(7), 10, g=0.6, R=Rb); rv.append(np.sqrt(cum(x)[0]/np.interp(7, levels, c2_ref)))
rv = np.array(rv)/0.6
P(f"   1 known-load 10 s hold (RVC): err median {np.median(rv-1)*100:+.1f}% sd {np.std(rv)*100:.1f}% (model noise only; real hold-to-hold spread larger)")
P(f"   uncorrected decoder: {(0.6-1)*100:+.0f}% gain error; N3 probe: needs a fixed-load hold, sd 2.1-8.9% per 240 s block (N3 out C)")
# noise-floor immunity of c4 vs RMS
c2a, c4a = cum(emg(drive_for(4), 60, R=rng())); sn = 0.5*np.sqrt(c2a)
c2b, c4b = cum(emg(drive_for(4), 60, R=rng(), sn=sn))
P(f"  noise floor sd 0.5 x signal rms @4%: RMS-amplitude bias uncorrected {np.sqrt(c2b/c2a)*100-100:+.1f}%; c4^(1/4) bias {(c4b/c4a)**0.25*100-100:+.1f}%")
# kill-log: lam_hat as a direct 100 ms control signal
Rk = rng(); xs = emg(drive_for(7), 30, R=Rk); seg = xs[:len(xs)//200*200].reshape(-1, 200)
lam_w = np.array([cum(s)[0]**2/cum(s)[1] for s in seg]); rms_w = np.sqrt(np.array([cum(s)[0] for s in seg]))
P(f"  kill check, 100 ms windows @7%: CV of lam_hat {np.std(lam_w)/abs(np.mean(lam_w))*100:.0f}% vs CV of RMS {np.std(rms_w)/np.mean(rms_w)*100:.0f}%")

# ---------------------------------------------------------------- G. torque checks for kill tests, full lever range
P("G. torque limits for the kill tests (joint = arm / k_lever), limits 4.838 need / 5.148 slip")
for kl in [0.4138, 1.0, 1.266, 1.5862]:
    P(f"  k_lever {kl}: assist OFF -> commanded joint 0.000 N*m (margin 4.838 / 5.148)")
for L in [4.352, 4.813]:
    for kl in [0.4138, 1.0, 1.266, 1.5862]:
        j = L/2/kl; jp = 1.2*L/2/kl
        P(f"  if run at N3 assist L/2 (L {L}): k_lever {kl}: joint {j:.3f}, +probe 1.2x {jp:.3f} -> {'FAIL' if jp > 4.838 else 'ok'}")
P(f"  L/2 assist needs k_lever >= {4.813/2/4.838:.4f}; with 1.2x probe >= {1.2*4.813/2/4.838:.4f}")

# ---------------------------------------------------------------- H. wildcard: leave-one-arm-out sizing
P("H. wildcard: contralateral arm as the held-out anatomy")
P(f"  S-N4 LOSO with N=1: held-out subjects = 1 - 1 = 0; leave-one-arm-out: 1 held-out limb")
for a in s1:
    for dlt in [0.11, 0.06]:
        n = 2*(1.96+0.84)**2*a**2/dlt**2
        P(f"  s1 {a:.3f}: holds/level/arm to detect dP {dlt:.2f} (80% power): {np.ceil(n):.0f}; time 3 levels x 2 arms x 15 s: {np.ceil(n)*6*15/60:.0f} min")

# ---------------------------------------------------------------- I. rank: win x P(true)   [both factors are guesses, scored 0-1]
P("I. rank score = win x P(insight true) [guesses]")
for nm, w, p in [("K1 cumulant gain anchor (killed in F)", 0.7, 0.10), ("Idea 1 carry P across donnings", 0.5, 0.55),
                 ("Wildcard leave-one-arm-out", 0.3, 0.5)]:
    P(f"  {nm}: {w} x {p} = {w*p:.3f}")
