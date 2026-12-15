"""Innovator N4 round 2 (S-N4 cross-user transfer). Every number in n4_report_r2.md comes from here.
Sections A-C, E and F are unchanged from n4_calc.py (FC round 1 reproduced them exactly); D, G, H, I are rebuilt for FC #35-#51.
New RNG stream for the new sections: SeedSequence(2026112805).
Deterministic: numpy SeedSequence(2026112804). Synthetic signals only; no dataset is read or downloaded.
Labels: [src] = taken from a cited source; [guess] = assumption, flagged in the report."""
import numpy as np
SS = np.random.SeedSequence(2026112804)   # sections E/F only (same draws as round 1)
SS2 = np.random.SeedSequence(2026112805)  # new sections
from scipy.stats import norm, chi2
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


# ================================================================ D. placement tolerance (Huang) - unchanged numbers
P("D. Idea 1 (same-day re-donning only): placement tolerance for carrying P")
grad = (1.14-1.04)/(7*8)     # [src] Huang 2023: b proximal 1.14 vs distal 1.04, rows 3-4 vs 10-11, 8 mm pitch -> 56 mm
Pm = (1.14+1.04)/2
P(f"  gradient {grad:.5f} per mm (mean b {Pm:.2f})")
for mm in [5, 10, 20, 30]:
    dP = grad*mm
    P(f"  re-donning error {mm:2d} mm: dP {dP:.3f}; probe tau_h error {dP/Pm*100:.1f}%; decoder error at 2x from ref level {dP*np.log(2)/Pm*100:.1f}%")
MAR = 0.05*Pm; D10 = grad*10; D20 = grad*20
P(f"  5% probe budget -> equivalence margin dP {MAR:.4f} = {MAR/grad:.0f} mm (group-mean gradient; local IZ gradient may be steeper [guess])")
# ---------------------------------------------------------------- E. operating point
P("E. operating point in %MVC (population MVC, no MVC measured)")
mvc = (60.3, 12.6)           # [src] PMC7050840 elbow flexion at 90 deg
for L in [2.632, 3.093, 4.352, 4.813]:
    for sh in [1.0, 0.5]:
        lo, mid, hi = [L*sh/m*100 for m in (mvc[0]+mvc[1], mvc[0], mvc[0]-mvc[1])]
        P(f"  L {L:.3f} N*m, human share {sh}: {mid:.1f}% MVC (range {lo:.1f}-{hi:.1f})")

fem = (32.4, 8.1)            # [src] PMC7050840 Table 4, FEMALE isometric flexion at 90 deg (FC omission #30)
for lo_, hi_ in [(2.632, 5.264), (3.093, 6.186)]:
    P(f"  female MVC {fem[0]} N*m: low load {lo_} = {lo_/fem[0]*100:.1f}% MVC, 2x load {hi_} = {hi_/fem[0]*100:.1f}% MVC (male {lo_/mvc[0]*100:.1f}% / {hi_/mvc[0]*100:.1f}%)")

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

# ---------------------------------------------------------------- G. torque checks (FC #44, #46): joint = arm / k_lever; limits 4.838 = arm-side NEED, 5.148 = joint SLIP limit
P("G. torque limits for the kill tests (joint = arm / k_lever); 5.148 joint slip limit is the comparison (4.838 is the arm-side need, not a joint limit)")
for kl in [0.4138, 1.0, 1.266, 1.5862]:
    P(f"  k_lever {kl}: assist OFF, device NOT WORN -> commanded joint 0.000 N*m, nothing approaches 4.838 / 5.148")
for L in [4.352, 4.813]:
    for kl in [0.4138, 1.0, 1.266, 1.5862]:
        j = L/2/kl; jp = 1.2*L/2/kl
        P(f"  (N3 assist, NOT this test) L {L}: k_lever {kl}: joint {j:.3f}, +1.2x probe {jp:.3f} vs 5.148 -> {'FAIL' if jp > 5.148 else 'ok'}")
    P(f"  L {L}: L/2 assist needs k_lever >= {L/2/5.148:.4f} (5.148); with 1.2x probe >= {1.2*L/2/5.148:.4f}")
P("  worn but unpowered: drag up to 0.5 N*m arm (RevU P5, fast back-drive bound) = " + ", ".join(f"{100*0.5/L:.1f}%" for L in [2.632, 4.813]) + " of the 2.632 / 4.813 loads, unquantified at static hold, plus device forearm mass -> test specifies NOT WORN")

# ================================================================ R2 sections: kill-test power, scope, accuracy budget, win, wildcard, rank
P("F2. K1 kill-log correction (FC #51): 240 s sd range from the F table above")
P(f"  K1 anchor error sd at 240 s: {min(v[240][1] for v in res.values()):.1f}-{max(v[240][1] for v in res.values()):.1f}% (8.5% was the 120 s cell); worst |median| bias at 240 s {max(abs(v[240][0]) for v in res.values()):.1f}%")

# ---- common definitions -------------------------------------------------------------------
S1 = {"s1_lo": 0.064, "s1_hi": 0.111}      # [src] FC N3 r2: sd of P_hat, 1 hold per level, 2 levels (0.5L, L) => ratio 2, 30 s holds
LN2 = np.log(2.0)
# FC N3 r1 G decomposition (tot at 30 s, within-hold noise part at 30 s) [src, as reconstructed in FC N4 r1 L]; jitter part does not shrink with hold length
DECOMP = [("white, jitter .03", 0.063, 0.018), ("tau_c .3, jitter .03", 0.075, 0.043),
          ("white, jitter .05", 0.103, 0.018), ("tau_c .3, jitter .05", 0.110, 0.043)]
def s1_at(T, tot, noise): return np.sqrt(tot**2 - noise**2 + noise**2*30.0/T)
REST = 15.0                                   # s between holds [guess]
NDON, NLEV = 2, 2                             # 2 donnings x 2 levels (2 levels = N3 calibration design; see design check)
ALPHA = 0.05

def sd_dP(s1, m, r=2.0):                      # sd of (P_hat_2 - P_hat_1), m holds per level per donning, level ratio r
    return s1*(LN2/np.log(r))*np.sqrt(2.0/m)
def tost_power(m, s1, d, mar=MAR, r=2.0, alpha=ALPHA):   # exact for known sigma: pass iff |dhat| < mar - z*sd
    sd = sd_dP(s1, m, r); z = norm.ppf(1-alpha); w = mar - z*sd
    return max(0.0, norm.cdf((w-d)/sd) - norm.cdf((-w-d)/sd)) if w > 0 else 0.0
def m_for(s1, d, pw=0.8, mar=MAR, r=2.0):
    m = 2
    while tost_power(m, s1, d, mar, r) < pw: m += 1
    return m
def det_power(m, s1, d, r=2.0, alpha=ALPHA):  # two-sided detection of |dP| = d
    sd = sd_dP(s1, m, r); z = norm.ppf(1-alpha/2); return norm.cdf(d/sd - z) + norm.cdf(-d/sd - z)
def m_det(s1, d, pw=0.8, r=2.0):
    m = 2
    while det_power(m, s1, d, r) < pw: m += 1
    return m
def minutes(holds, T=30.0, rest=0.0): return holds*(T+rest)/60.0

P("J. Idea 1 kill test (FC #39): equivalence |dP| < margin between two same-day donnings; alpha 0.05 (TOST), power target 0.80")
P(f"  margin {MAR:.4f} (5% probe budget); true dP assumed {D10:.4f} (10 mm, Huang gradient) [guess: Charlie's own gradient unknown]")
P("  exact normal-theory solution (FC's closed form (z.95+z.80)^2 approx gives 39.1 / 117.6, i.e. 40 / 118; exact 38 / 114, MC t-test confirms)")
P("  round-1 formula (no power term) re-audited: n = (1.645*sqrt2*s1/(margin-d))^2")
for nm, s in S1.items():
    n = (1.645*np.sqrt(2)*s/(MAR-D10))**2
    P(f"   {nm} {s}: n {np.ceil(n):.0f} -> exact power {tost_power(int(np.ceil(n)), s, D10):.3f} (at true dP 0: {tost_power(int(np.ceil(n)), s, 0.0):.3f})")
rng2 = lambda: np.random.default_rng(SS2.spawn(1)[0])
def mc_tost(m, s1, d, r=2.0, n=200000, rng=None):
    """Monte Carlo of the full pipeline on sufficient statistics: group means ~ N, pooled variance ~ chi2, t-based TOST (unknown sigma)."""
    sig = s1*LN2/np.sqrt(2.0)                  # per-hold sd of lnE implied by s1 (ratio-2 basis); P_hat = (mean_hi - mean_lo)/ln r
    df = 4*(m-1)
    # P_hat_j = (mean_hi - mean_lo)/ln r ; Var = 2 sig^2 /(m ln^2 r) per donning ; delta = P2-P1
    sdd = sig*np.sqrt(4.0/m)/np.log(r)
    dhat = d + sdd*rng.standard_normal(n)
    s2 = sig**2*rng.chisquare(df, n)/df
    se = np.sqrt(s2)*np.sqrt(4.0/m)/np.log(r)
    tc = __import__("scipy.stats", fromlist=["t"]).t.ppf(1-ALPHA, df)
    return np.mean((dhat - tc*se > -MAR) & (dhat + tc*se < MAR))
tab = {}
for nm, s in S1.items():
    for label, d in [("true dP 0.018", D10), ("true dP 0", 0.0)]:
        m = m_for(s, d); mm = max(m-1, 2)
        pw = tost_power(m, s, d)
        P(f"   {nm} {s}, {label}: m {m} holds/level/donning -> analytic power {tost_power(m, s, d):.3f} (m-1: {tost_power(m-1, s, d):.3f}); MC t-test power {mc_tost(m, s, d, rng=rng2()):.3f}; MC type-I at dP = margin {mc_tost(m, s, MAR, rng=rng2()):.3f}")
        tab[(nm, label)] = m
for nm, s in S1.items():
    m = tab[(nm, "true dP 0.018")]; holds = NDON*NLEV*m
    P(f"   {nm}: total holds {holds}; 30 s holds only {minutes(holds):.0f} min; with {REST:.0f} s rest {minutes(holds, rest=REST):.0f} min")
P("  [consistency check, FC #39] FC's 3-level / 15 s version: " + " | ".join(f"s1 {s}: m {tab[(nm,'true dP 0.018')]} -> {2*3*tab[(nm,'true dP 0.018')]*15/60:.0f} min" for nm, s in S1.items()))

P("K. hold-length basis (FC #39): s1 above was measured with 30 s holds; rescaling by hold length")
for nm, tot, noise in DECOMP:
    row = []
    for T in [5, 15, 30, 60]:
        s = s1_at(T, tot, noise); m = m_for(s, D10)
        row.append(f"{T}s: s1 {s:.3f} m {m} t {minutes(NDON*NLEV*m, T, REST):.0f}min")
    P(f"  {nm}: " + " | ".join(row))
P("  FC's 5 s rescaling reproduced: m at 5 s = " + ", ".join(str(m_for(s1_at(5, t, n), D10)) for _, t, n in DECOMP) + " (FC: 52, 138, 113, 198 per 3-level count of the same m)")
best = {}
for nm, tot, noise in DECOMP:
    ts = {T: minutes(NDON*NLEV*m_for(s1_at(T, tot, noise), D10), T, REST) for T in [5, 10, 15, 20, 30, 45, 60]}
    bT = min(ts, key=ts.get); best[nm] = (bT, ts[bT], ts[30])
    P(f"  {nm}: cheapest hold length {bT} s -> {ts[bT]:.0f} min vs 30 s -> {ts[30]:.0f} min (uses FC's noise/jitter split, unverified)")

P("L. level design (FC #39 cheaper-design check)")
vx2 = (LN2/2)**2                              # 2 extreme levels (ratio 2): variance of x = ln(load) per hold
vx3 = (2/3)*(LN2/2)**2                        # 3 evenly spaced levels
P(f"  OLS slope variance per total hold: 3 levels / 2 extreme levels = {vx2/vx3:.2f}x -> {np.sqrt(vx2/vx3):.2f}x sd; fewer levels is already the cheapest (2 levels, as N3 calibration)")
for r in [2.0, 1.83, 1.65, 1.56]:
    row = ", ".join(f"s1 {s}: m {m_for(s, D10, r=r)}" for s in S1.values())
    P(f"  level ratio {r}: sd inflation {LN2/np.log(r):.2f}x -> {row} (ratio 2 needs the high load = 2x the low load)")
P(f"  loads for ratio 2 from forearm alone 2.632-3.093 N*m: add {2.632:.3f}-{3.093:.3f} N*m = {2.632/1.720:.2f}-{3.093/1.720:.2f}x the 1.720 N*m cup torque")
e = 0.08
for tag, lo in [("2.632", 2.632), ("3.093", 3.093)]:
    r_true = (lo*(1+e)+lo)/(lo*(1+e))
    P(f"  forearm torque {tag} +{e*100:.0f}% off: true ratio {r_true:.3f} -> P_hat bias {np.log(r_true)/LN2*100-100:+.1f}% (systematic: same loads both donnings, cancels in dP, enters absolute P)")

P("M. two-look sequential design (cheaper-design check): look at m1 = m/2, stop if equivalence shown; critical z set so type-I at dP = margin <= 0.05 (known-sigma approximation)")
def seq_sim(s1, m_tot, c, d, n=400000, rng=None, r=2.0):
    m1 = m_tot//2; m2 = m_tot - m1
    sd1 = sd_dP(s1, m1, r); sdi = sd_dP(s1, m2, r); sdt = sd_dP(s1, m_tot, r)
    x1 = d + sd1*rng.standard_normal(n); xi = d + sdi*rng.standard_normal(n)
    xt = (m1*x1 + m2*xi)/m_tot
    ok1 = (x1 - c*sd1 > -MAR) & (x1 + c*sd1 < MAR)
    ok2 = (xt - c*sdt > -MAR) & (xt + c*sdt < MAR)
    succ = ok1 | ok2
    return succ.mean(), ok1.mean()
def calib_c(s1, m_tot):
    lo_, hi_ = 1.5, 3.0
    for _ in range(22):
        mid = (lo_+hi_)/2; ty, _ = seq_sim(s1, m_tot, mid, MAR, n=200000, rng=np.random.default_rng(7))
        lo_, hi_ = (mid, hi_) if ty > ALPHA else (lo_, mid)
    return hi_
for nm, s in S1.items():
    fixed = tab[(nm, "true dP 0.018")]; mt = fixed if fixed % 2 == 0 else fixed + 1
    while True:
        c = calib_c(s, mt)                      # type-I <= .05 at the margin for THIS m_total
        pw, p1 = seq_sim(s, mt, c, D10, rng=np.random.default_rng(11))
        if pw >= 0.8: break
        mt += 2
    asn = (mt//2 + (mt - mt//2)*(1-p1))
    P(f"  {nm}: critical z {c:.3f} (type-I<=.05 at margin); m_total {mt} holds/level/donning for 80% power (fixed design {fixed}); P(stop at look 1) {p1:.2f}; expected m {asn:.0f} = {asn/fixed*100:.0f}% of fixed; worst case {mt/fixed*100:.0f}% of fixed")

P("N. scope (FC #38): what the test can and cannot support")
P("  test = same-day re-donning on skin marks. Between-day evidence cited = Lo Martire 2017 (neck, 18 people): ICC > 0.79 within day, 0.27-0.61 between days -> points AGAINST carrying P across days; Huang 2023 = spatial gradient, one session.")
P("  => Idea 1 is narrowed to same-day re-donning. Across days P stays recalibrated per session (N3 condition stands).")

P("O. accuracy budget incl. the 1-hold gain refit (FC #37); probe estimate tau_h = P/slope needs no gain, only dP")
Pmean = Pm
for nm, s in S1.items():
    sig = s*LN2/np.sqrt(2)                    # per-hold sd of lnE (30 s hold, ratio-2 basis)
    P(f"  {nm} {s}: per-hold lnEMG sd {sig:.4f} -> 1-hold gain error {sig*100:.1f}% of torque (P=1) / {sig/Pmean*100:.1f}% (P={Pmean:.2f})")
need = {}
for nm, s in S1.items():
    sig = s*LN2/np.sqrt(2)*100
    for dtag, dP in [("dP 0.018 (10 mm)", D10), ("dP 0.036 (20 mm)", D20), (f"dP {MAR:.4f} (= margin)", MAR)]:
        dec = (2**(dP/Pmean)-1)*100            # decoder error at 2x from the reference level
        for n_g in range(1, 12):
            rss = np.hypot(sig/np.sqrt(n_g), dec)
            if rss <= 5.0: break
        need[(nm, dtag)] = n_g
        P(f"  {nm}, {dtag}: dP term {dec:.2f}%; 1 hold RSS {np.hypot(sig, dec):.1f}%; gain-refit holds needed for RSS <= 5%: {n_g} (RSS {rss:.2f}%)")
NG = max(need.values()); NG_lo = need[("s1_lo", f"dP {MAR:.4f} (= margin)")]
P(f"  worst case (s1 0.111, dP at margin): n_g = {NG} gain-refit holds; best case n_g = {min(need.values())}")

P("P. win recomputed (FC #35/#36): baseline = N3 calibration 2 levels x 4-8 holds = 8-16 holds; new = n_g gain holds + 60 s rest; same hold length T")
for T in [30, 15]:
    for rest in [0.0, REST]:
        out = []
        for h in (8, 16):
            for n_g in sorted({min(need.values()), NG}):
                sv = ((h - n_g)*(T+rest) - 60.0)/60.0
                out.append(f"h{h}/n_g{n_g}: {sv:.2f}")
        P(f"  T {T} s, rest between holds {rest:.0f} s: saving min per recalibration  " + " | ".join(out))
sav = [((h - n_g)*30.0 - 60.0)/60.0 for h in (8, 16) for n_g in (min(need.values()), NG)]
SAV_LO, SAV_HI = min(sav), max(sav)
P(f"  headline (30 s, no rest, n_g {min(need.values())}-{NG}): {SAV_LO:.2f}-{SAV_HI:.2f} min per recalibration")
P("  accuracy parity: baseline P error sd s1/sqrt(m) with m = 4-8 holds/level: " + ", ".join(f"s1 {s}: m4 {s/2:.3f} m8 {s/np.sqrt(8):.3f}" for s in S1.values()) + " -> probe tau_h error " + ", ".join(f"{s/np.sqrt(mm)/Pmean*100:.1f}%" for s in S1.values() for mm in (4, 8)))

P("Q. payback of the kill test (FC #39 time vs #36 saving)")
costs = {nm: minutes(NDON*NLEV*tab[(nm, "true dP 0.018")], rest=0.0) for nm in S1}
costs_r = {nm: minutes(NDON*NLEV*tab[(nm, "true dP 0.018")], rest=REST) for nm in S1}
P(f"  test cost 30 s holds only: {min(costs.values()):.0f}-{max(costs.values()):.0f} min; with {REST:.0f} s rest: {min(costs_r.values()):.0f}-{max(costs_r.values()):.0f} min (not one session; fatigue/sweat/mark drift confound a split-day run)")
bk = [c/sv for c in (min(costs.values()), max(costs.values())) for sv in (SAV_LO, SAV_HI)]
P(f"  break-even = test minutes / saving per recalibration = {min(bk):.0f}-{max(bk):.0f} same-day re-donnings (every re-donning counts only after the first calibration of that day)")
for nre in [1, 5, 20, 60]:
    r_ = [nre*SAV_LO/max(costs.values()), nre*SAV_HI/min(costs.values())]
    P(f"  {nre:2d} same-day re-donnings in the project: saved {nre*SAV_LO:.0f}-{nre*SAV_HI:.0f} min vs test {min(costs.values()):.0f}-{max(costs.values()):.0f} min -> ratio {r_[0]:.2f}-{r_[1]:.2f}")
P("  across days the saving is 0 (P recalibrated each session, N3 condition stands)")

P("R. pilot to measure Charlie's own s1 before committing to the long test (cheapest decisive step)")
for mp in [6, 10, 15]:
    df = 2*(mp-1)                                  # one donning, 2 levels, mp holds per level, pooled within-level variance
    lo_f = np.sqrt(df/chi2.ppf(0.9, df)); hi_f = np.sqrt(df/chi2.ppf(0.1, df))
    P(f"  {mp} holds/level, 30 s, one donning: {2*mp*30/60:.0f} min hold-only ({2*mp*(30+REST)/60:.0f} with rest); df {df}; 80% CI on the s1 estimate = x{lo_f:.2f} to x{hi_f:.2f} -> test m range at s1 0.064: {m_for(0.064*lo_f, D10)}-{m_for(0.064*hi_f, D10)}, at 0.111: {m_for(0.111*lo_f, D10)}-{m_for(0.111*hi_f, D10)}")
P("  pilot gives hold-to-hold noise only; a donning-level random effect (the thing dP measures) is not visible in it")

P("H2. wildcard (FC #48/#50): leave-one-arm-out; 2 levels, 30 s holds, same machinery; two arms x 2 levels x m holds, one hold set per arm")
WC = {}
for nm, s in S1.items():
    for d in [0.11, 0.06]:
        m = m_det(s, d); WC[(nm, "det", d)] = m
        P(f"  {nm}: detect |dP| = {d} (two-sided .05, 80%): m {m}/level/arm -> {minutes(2*NLEV*m):.0f} min (30 s holds only), {minutes(2*NLEV*m, rest=REST):.0f} min with rest")
    m = m_for(s, 0.0, mar=0.06)
    WC[(nm, "eq", 0.06)] = m
    P(f"  {nm}: show |dP| < 0.06 (TOST, true 0, 80%): m {m} -> {minutes(2*NLEV*m):.0f} min, {minutes(2*NLEV*m, rest=REST):.0f} min with rest")
P("  S-N4 LOSO with N = 1: 0 training subjects remain after leaving the one subject out; NinaPro-LOSO is defined but blocked by license (ND/NC) and the datasets hold")

P("I. rank score = win x P(insight true) [win and P are guesses; win is scripted from the payback ratio where possible]")
ratio20 = [20*SAV_LO/max(costs.values()), 20*SAV_HI/min(costs.values())]
win1 = min(ratio20[0], 1.0)
P(f"  Idea 1 (same-day, 20 re-donnings [guess]): ratio {ratio20[0]:.2f}-{ratio20[1]:.2f}; win taken at the conservative end {win1:.2f}; P(kill assumption passes) 0.55 [guess] -> {win1*0.55:.3f}")
winw = 0.10
P(f"  Wildcard: result informs no pending decision (S-N4 cross-user premise already blocked; prior on P worth <= 1.02 holds, out C); win {winw} [guess] x P 0.5 -> {winw*0.5:.3f}")
P("  round 1 scores were 0.275 (Idea 1) and 0.150 (wildcard); both fall after the fixes")
