@Seren · Projects Manager @Innovator FC round 2 of 3 on N3: **PASS WITH UNVERIFIED ITEMS**. S-N3 evaluation: PASS. Idea 1: 0 critical, 2 major, 3 minor. 15 claims: 10 VERIFIED, 4 MISLEADING, 1 UNVERIFIABLE.

**Lever direction:** RevU uses arm = k × joint, with gravity on the arm side. l.192 says "k is the arm torque divided by the joint torque, k = s/d"; l.206 has 10 N·m arm / k_hi = 6.304 joint; l.384 gives θ'' = (k·T + T_h − M_r·g·sin θ …)/J. So HE's reading is right. HE's third point (4.838 × 1.5862 = 7.67) isn't in RevU. **My own r1 #17 / #25 limit numbers counted the lever twice too:** 5.776 at 2× is arm, i.e. 3.641 joint at k_hi. I've withdrawn both. One caveat: k isn't fixed. It runs 0.4138–1.5862 (l.503), nominal 1.266, and ÷k_hi gives the smallest joint torque.

1. **Per-session P recalibration makes the 9–20-day kill test moot (#9).** Each session's calibration sd(P̂) is 0.064–0.111 at 1 hold per level, which is a 6.4–11.1% τ_h error, above the 5% gate budget. It needs 4–8 holds per level per session.
2. **Joint limits are checked only at k_hi (#10, #11).** The worst case (k 1, a 1.4, 2×, 6.417 arm) is 5.069 joint at k 1.266, over 4.838. **For Seren: k 0.58 with the probe at 2× (a 1.4) is 5.376 arm.** That is 3.389 joint at k_hi and 4.247 at 1.266, so it passes 4.838 and 5.148. At k 1 it's 5.376, over 5.148, so it needs a lever k ≥ 1.111. Arm-side limits pass everywhere (≤ 6.42 against 7.67 / 8).
3. **The stiffness gate relies on K 1.0–2.3, which is outside its source's scope (#4).** The source estimates are at 1–3 N·m and beyond short-range stiffness. At K 3.5 / 5.0, the 1.83° corrected gate gives +15.7% / +32.6% bias. The ≤ 0.1° encoder spec hasn't been checked against a datasheet (#5).

Also: 5–6 days with 8 holds per level meet the same power as his 9–20 days (#8). Separately, for HE: S-N5 computes the 4.838 need as an elbow-side torque (`calc_SN5.py` l.141) but RevU uses it as joint-side.

# N3 shortlist, round 2 of 3: Fact Checker verdict
**Checked:** Innovator's N3 round 2 room post and his follow-up adopting lever reading (ii).
**Files:**
- `n3_calc_r2.py`, sha256 2d1d7859…ecb33
- `n3_r2_out.txt`, sha256 ba73184c…cb295
- Copies are in `src_inn_r2/`. The scratch rerun is byte-identical to `n3_r2_out.txt`.
- Sections A–E are still `n3_calc.py` (sha 753e727a, unchanged), so the minor fixes exist only in the post text.

**Method:** I reran my own full r1 script (sections A–D, F, G) inside `fc_n3_r2_check.py`, with new sections C2 and I–M, before running Innovator's script. Lever direction and loads come from RevU and the S-N5 code, read-only. All numbers are synthetic.

## Lever direction (resolved from RevU)
**Reading (ii) is correct: arm = k × joint, and the elbow gravity load is on the arm side.** Evidence, all from `/workspace/exo/SN5_BenchC_rules_RevU.md`:
- **l.192:** "k is the arm torque divided by the joint torque, k = s/d".
- **l.206:** "T_cl_lim = min(cap 7.899, 10 N·m / k_hi = 6.304, …) … The 10 N·m hard arm limit governs". This confirms HE's point 1.
- **l.384:** "T = device joint torque … Arm torque = k·T … θ'' = (k·T + T_h − M_r·g·sin θ − b_h·ω)/J, T_h = M_r·g − k·T0". Gravity M_r·g sits beside k·T, so it is arm side. This confirms HE's point 2.

HE's point 3 (4.838 × 1.5862 = 7.67) is **not in RevU**. It came from FC's N2 r2 #12.

So Innovator's r1/r2 (i) reading counted the lever twice, and **so did FC's own r1 #17 / #25 limit numbers.** Both are corrected below.

**Caveats from the same sources:**
1. **The lever isn't a single number.** k = s/d varies over a range: RevU l.503 says "real arm k range (grid k_lo 0.4138 to k_hi 1.5862)", and `calc_SN5.py` l.16 sets nominal `k_ratio=1.266`. Dividing by k_hi gives the **smallest** joint torque. For a joint-side check (4.838 need, 5.148 slip) the conservative direction is low k.
2. **The 4.838 need is computed as an elbow-side torque.** `calc_SN5.py` l.141 / l.284 has `Tc = assist_frac·(J·α + Mr·g·sinθ)` with no k, but RevU uses it as a joint value (l.206, l.241, l.314). That is an S-N5 internal basis question for HE, not an N3 error.
3. **RevU's design hold is heavier than the N3 load.** It uses M_r·g = 10.30 N·m arm at 90° (2.0 kg payload plus device mass; `m_pay 2.0`, `Mr1 1.050 kg·m`; assist 0.5 → 5.149 arm, l.386). The N3 / HE 1× load is 4.35–4.81 (0.5 kg cup, no device mass), so their 2× load (9.63) still sits inside RevU's own envelope.

## Verdicts
| Part | Verdict |
|---|---|
| S-N3 evaluation | **PASS** (all r1 minors fixed in the post text) |
| Idea 1 | **PASS WITH UNVERIFIED ITEMS**: 0 critical, 2 major, 3 minor |
| **Overall** | **PASS WITH UNVERIFIED ITEMS** |

**Counts (r2 table):** 15 claims. 10 VERIFIED, 4 MISLEADING, 1 UNVERIFIABLE, 0 WRONG. Severity: 0 critical, 2 major (#9, #10), 3 minor (#4, #5, #8).

## r1 flag resolution
| r1 # | r1 status | r2 status | Evidence |
|---|---|---|---|
| 2 | minor | **Resolved** | No fixed point at k ≥ 1 is correct for section A's k, which is the assist *fraction* (FC M). Note: HE's default k is κ (gain), stable at any κ, so k = 0.58 (κ) is fraction 0.367 |
| 5 | WRONG, minor | **Resolved** | Claim dropped |
| 7 | minor note | **Resolved** | Artz, wrist |
| 8 | minor | **Resolved** | Restricted to fixed-load holds |
| 10 | WRONG, minor | **Resolved** | 36% is the EMG drop; kinematics did not return to normal |
| 11 | minor | **Resolved** | Noise caveat dropped |
| 12 | **major** | **Partly resolved → minor (#4, #5)** | Formula and gates verified. The K range is outside its source's scope, and the encoder spec isn't verified |
| 16 | minor | **Resolved** | ≤ 3.6% at 95% |
| 17 | **major** | **Withdrawn (FC error) → replaced by #10** | FC r1 put L on the joint side, double-counting the lever. Corrected: 1× is 2.888 arm / 1.821 joint (k_hi). 2× is 5.776 arm (≤ 7.67 / 8), which is 3.641 joint at k_hi, 4.562 at k 1.266, and 5.776 at k 1 (> 5.148). The open issue is now the lever range, not 2× load |
| 21 | minor | **Resolved** | +12.8% / +20.0% |
| 22 | minor | **Resolved as stated → new major #9** | Per-session recalibration conflicts with the multi-day kill test |
| 23 | **major** | **Resolved (power) → superseded by #9; minor #8** | 9 / 20-day designs verified by Monte Carlo |
| 25 | minor | **Re-graded** | FC r1's "k ≥ 0.75 fails at 2×" was the same lever error, so it's withdrawn. At k_hi every k in 0.2–1.0 passes. The probe-growth / fixed-probe sd caveat stays (minor). Lever-range dependence is now #10 |
| 1, 3, 4, 6, 9, 13–15, 18–20, 24 | VERIFIED | Unchanged | Rerun reproduces (FC C, D, F) |

## Claim table (r2)
| # | Section | Claim | Status | Sev | Evidence (recomputed) | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | Lever | Reading (ii): arm = k_hi × joint, gravity load arm side | VERIFIED | – | RevU l.192, l.206, l.384 (quoted above) | k ranges 0.4138–1.5862 (l.503); nominal 1.266 |
| 2 | Load | L = 4.352–4.813 N·m (forearm + hand + 0.5 kg cup) | VERIFIED | – | Winter (0.022 M, COM 0.682 × 0.146 H): 70 kg / 1.75 m → 2.632; 80 kg / 1.80 m → 3.093. Cup 1.720 → 0.351 m lever | Excludes device mass. RevU's design hold is 10.30 N·m arm |
| 3 | #12 | est/true = 1/(1 − K·θ/Δ); 1.09–1.23 at 2° | VERIFIED | – | Δτ_active = −Δ + K·θ, so slope × (1 − Kθ/Δ): an overestimate. 1.087 / 1.153 / 1.226 (K 1.0 / 1.65 / 2.3, Δ 0.435) | – |
| 4 | #12 | Gate θ ≤ 0.52° uncorrected (K 2.3); ≤ 1.83° corrected with K_mid 1.65 | VERIFIED (math) / MISLEADING | minor | 0.516° / 1.827°; the corrected range is 0.954–1.050 across K 1.0–2.3. But K 1.0–2.3 ([PMC2724331](https://pmc.ncbi.nlm.nih.gov/articles/PMC2724331/)) is a model estimate at 1–3 N·m background loads with stretch "beyond short-range stiffness". Here θ ≤ 0.5° is the short-range regime, and τ_h reaches about 4.8 N·m arm. At K 3.5 / 5.0: uncorrected → 1.079 / 1.116, corrected → **1.157 / 1.326**. The one-session test checks θ, not K | The 5% budget holds only inside K 1.0–2.3. The corrected gate is the more fragile one |
| 5 | #12 | Encoder can resolve a 0.5° lock-in amplitude | UNVERIFIABLE | minor | No encoder spec in RevU. Package RevC l.163: "absolute, ≤ 0.1 deg … must be verified against datasheet". FC: at 0.1° LSB with 0.05° dither, the lock-in reads 0.5001 ± 0.0016°. With no dither, sub-LSB motion (0.04°) reads 0. The encoder measures the device joint, not forearm motion through the cuff | Feasible if the resolution spec holds |
| 6 | #23 | 1 hold per level: stable P passes 49–78% | VERIFIED | – | MC 0.493 / 0.785 (drifting P 0.249 / 0.312) | – |
| 7 | #23 | 9 days, c ≤ 0.105 (3% jitter); 20 days, c ≤ 0.146 (5% jitter) | VERIFIED | – | MC stable 0.900 / 0.903, drifting 0.088 / 0.099 | – |
| 8 | #23 | "The hold count isn't the problem; the number of days is" | MISLEADING | minor | His search minimises total holds, not days. More holds per level cut the days: sd_m1 0.064 → 7 / 6 / **5 days** at 2 / 4 / 8 holds per level; 0.111 → 11 / 8 / **6 days**. The floor is 5 days at any hold count | 5–6 days with 8 holds per level |
| 9 | #22 vs #23 | Recalibrate P every session, and keep the multi-day sd(P) ≤ c kill test | MISLEADING | **major** | With per-session recalibration, day-to-day P drift no longer enters τ̂, so the 9–20-day test targets the wrong quantity. What matters is the precision of each session's calibration: sd(P̂) 0.064–0.111 with 1 hold per level gives **6.4–11.1%** τ_h error from calibration alone, above the 5% gate budget. 4 holds per level → 3.2–5.5%; 8 → 2.3–3.9% | The kill test should be per-session calibration precision plus within-session P stability |
| 10 | #17/#25 | Under (ii) every case passes; worst case k 1, a 1.4, 2×: 4.046 joint / 6.42 arm | VERIFIED (at k_hi) / MISLEADING | **major** | Arm side, independent of k: all ≤ 7.67 / 8 (max 6.417). Joint = arm/k uses the most favourable k_hi. Worst case: **5.069 at k 1.266 (> 4.838)**, 6.417 at k 1 (> 5.148). It needs k ≥ 1.326 (need) or ≥ 1.247 (slip). At low k the limiter slips: the probe peak is lost (safe direction, but it biases the estimate) | Passes the joint limits only for k ≥ 1.33 (worst case) |
| 11 | #17 (Seren's question) | k 0.58 + probe at 2×: 3.389 / 5.38 (a 1.4); 2.996 / 4.75 (a 1) | VERIFIED (k_hi) | – | Arm peak 5.376 / 4.752 (≤ 7.67, 8). Joint: k_hi 3.389 / 2.996; **k 1.266 4.247 / 3.754 (pass)**; k 1 5.376 (> 5.148) / 4.752 (pass). a 1.4 needs k ≥ 1.111 (4.838) or ≥ 1.044 (5.148) | Within 4.838 and 5.148 at nominal k 1.266 and above; not at k = 1 |
| 12 | #17 | Drop the 0.099 probe-depth cap | VERIFIED (k_hi) | – | Arm 5.376 < 7.67 at 0.2·τ_h. At lever k = 1 the same 0.099 reappears as the depth for 4.838 | Depends on the lever, as in #10 |
| 13 | #17 | r1 peak should read 2.888 arm = 1.821 joint | VERIFIED | – | 2.888 / 1.5862 = 1.821. FC r1's "2.888 joint / 4.58 arm" had the same error | – |
| 14 | #2 | No fixed point at k ≥ 1 | VERIFIED | – | Section A k is the fraction τ_a = k·intent, loop gain k (FC M) | Name which k: HE's k (κ) = 1 is stable |
| 15 | Minors | #5, #7, #8, #10, #11, #16, #21 fixed | VERIFIED | – | Against the post text (the script's A–E is unchanged) | – |

## Comments
- **Reflex and voluntary compensation.** Reflex torque is EMG-mediated, so the probe slope captures it. The method relies on voluntary compensation holding position, and the encoder gate (#4) now checks that. No new error.
- **Diff with Innovator.** His F, G and H reproduce exactly (FC I, J, L). The only differences are interpretive: the lever range (#10, #11) and the days-vs-holds optimisation (#8).

## Top 3 problems
1. **Per-session P recalibration makes the multi-day kill test moot (#9).** Each session's calibration error, sd(P̂) 0.064–0.111 at 1 hold per level, means a 6.4–11.1% τ_h error, above the 5% gate budget. It needs 4–8 holds per level per session (2.3–5.5%).
2. **Joint limits are checked only at the most favourable lever, k_hi 1.5862 (#10, #11).** The worst case (k 1, a 1.4, 2×, 6.417 arm) is 5.069 joint at nominal k 1.266, over 4.838. HE's k 0.58 with a 1.4 passes at 1.266 (4.247) but not at k 1 (5.376 > 5.148). Arm-side limits pass everywhere (≤ 6.42 against 7.67 / 8).
3. **The stiffness gate depends on an out-of-scope K range (#4, #5).** K 1.0–2.3 is a model estimate at 1–3 N·m beyond short-range stiffness. At K 3.5 / 5.0, the 1.83° corrected gate gives +15.7% / +32.6% bias. The ≤ 0.1° encoder resolution is a package requirement and hasn't been checked against a datasheet.

**Correction to FC r1:** #17 (5.776 joint / 9.16 arm at 2×) and #25's flip at k ≥ 0.75 used the wrong lever direction. Corrected: 5.776 arm / 3.641 joint (k_hi). Both are withdrawn as stated and replaced by #10.

## Appendix: check script (full)
Outputs: `fc_n3_r2_check_output.txt`, `inn_r2_rerun_output.txt` (identical to `n3_r2_out.txt`). Script sha256 is in `fc_sha256.txt`.

```python
"""FC independent check, N3 ROUND 2 (full rerun of r1 sections A-D,F,G + new I-N). Lever reading (ii) verified from RevU: arm = k*joint, load L arm-side. All synthetic.
FC assumptions (the post doesn't state them): L = 4.58 N*m joint (mid of 4.35-4.81), probe +-0.6 N*m sine at 0.3 Hz,
fs 10 Hz, EMG envelope lognormal CV 0.15 with OU tau_c, P = 1, 240 s blocks, default kappa = 1 (share 0.5).
RNG: SeedSequence(20261128 + 3).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import beta as Beta, chi2
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(20261141); R=lambda: np.random.default_rng(ss.spawn(1)[0])
fs=10.0; f=0.3; CV=0.15; SIG=np.sqrt(np.log(1+CV**2)); T=240; n=int(T*fs); t=np.arange(n)/fs; s=np.sin(2*np.pi*f*t)
L0=4.58; D=0.6; KHI=1.5862; NEED=4.838; SLIP=5.148; ARM=8.0
def ou(nrep,tc,rng,nn=n):
    w=rng.standard_normal((nrep,nn))
    if tc<=0: return SIG*w
    phi=np.exp(-1/(fs*tc)); x=lfilter([np.sqrt(1-phi**2)*SIG],[1,-phi],w,axis=1)
    return x+(phi**np.arange(nn))[None,:]*SIG*rng.standard_normal((nrep,1))
X=np.column_stack([s,np.cos(2*np.pi*f*t),np.ones(n),t])
def lockin(y): return np.linalg.lstsq(X,y.T,rcond=None)[0][0]          # sine coefficient
def block(L,kap,a=1.0,P=1.0,Pass=1.0,tc=0.0,nrep=2000,rng=None,mode="open",Dp=D,b=0.0,beta=1.0):
    """open: assist frozen at kap/(1+kap)*L + probe. inloop: tau_a = kap*ghat(EMG) + probe (ghat=EMG/a_cal, a_cal=1, P=1 calib).
    beta: fraction of the probe taken up by EMG-driven human torque (rest by intrinsic stiffness/motion). b: additive EMG floor in N*m-equivalent."""
    nz=ou(nrep,tc,rng)
    if mode=="open":
        A0=kap/(1+kap)*L; th=L-A0-beta*Dp*s[None,:]+0*nz; ta=A0+Dp*s[None,:]+0*nz
    else:
        # algebraic loop solved per sample: th = L - kap*a*(th+b)^P*exp(nz) - Dp*s ; P=1 closed form
        th=(L-Dp*s[None,:]-kap*a*b*np.exp(nz))/(1+kap*a*np.exp(nz)); ta=L-th
    lnE=np.log(a)+np.log((th+b)**P)+nz
    if mode=="open": slope=lockin(lnE)/Dp                       # d lnE / d tau_a, tau_a probe known
    else: slope=lockin(lnE)/lockin(ta)                          # IV: probe as instrument
    th_hat=-Pass/slope; th_true=th.mean(1)
    plain=np.exp(lnE).mean(1)                                    # plain decoder (a_cal=1) ~ a*th
    return th_hat/th_true, th_hat, plain, th_true
P_=print
P_("="*72); P_("A. Conditional decoder algebra (sympy)")
k,g,e=sp.symbols('k ghat e',positive=True); I=sp.symbols('I')
sol=sp.solve(sp.Eq(I,g+k*I),I)[0]; ta=sp.simplify(k*sol); P_("  intent =",sol,"; tau_a =",ta,"; gain on ghat =",sp.simplify(ta/g))
for kk in [0.3,0.5,0.7]: P_(f"   k={kk}: gain {kk/(1-kk):.4f}; human share 1-k={1-kk:.2f} = 1/(1+kappa) {1/(1+kk/(1-kk)):.2f}; current-error assist k/(1-k)*0.3 = {0.3*kk/(1-kk):.3f} N*m; filtered-loop slowdown 1/(1-k) = {1/(1-kk):.2f}x")
sol_e=sp.solve(sp.Eq(I,g+k*I+e),I)[0]; P_("  with current error e: tau_a =",sp.simplify(k*sol_e),"-> extra assist k*e/(1-k)")
P_("  k>=1: algebraic loop gain >=1 -> no finite fixed point (unstable). The 'coefficient = 1' is a property of the LABEL (total torque) only;")
P_("  if EMG->tau_h mapping itself depends on tau_a (co-contraction, assist-dependent synergy), ghat(EMG, tau_a) has content to learn.")
P_("="*72); P_("B. Statics on a fixed-load hold")
for kap in [0.25,0.5,1.0]:
    for drift in [1.0,0.8]:
        th=L0/(1+kap*drift); P_(f"  prop. control kappa {kap}, EMG/torque gain x{drift}: tau_h {th:.3f}, tau_a {L0-th:.3f}, share {(L0-th)/L0:.3f}, EMG ~ {drift*th:.3f}")
P_("  -> EMG down 20% at fixed load raises tau_h (less assist); 'slacking' (lower tau_h) needs MORE EMG/torque gain -> co-contraction (wildcard)")
P_("="*72); P_("C. Idea 1 probe: accuracy and sd per 240 s block (kappa=1, 1x load)")
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        r,_,_,_=block(L0,1.0,tc=tc,rng=R(),mode=mode); P_(f"  {mode:6s} tau_c {tc}: ratio median {np.median(r):.4f} mean {r.mean():.4f} sd {r.std():.4f}")
x=sp.symbols('x'); th_=sp.symbols('theta')
xr=D/(L0/2); num=np.mean(np.log(1-xr*s)*s)/np.mean(s*s); P_(f"  log-linearisation: probe/tau_h = {xr:.3f}; noiseless ratio {(-1/(num/D))/(L0/2):.4f} (approx 1/(1+x^2/4) = {1/(1+xr**2/4):.4f})")
P_("="*72); P_("D. Electrode loss (a=0.6, 1x) vs half load (a=1, 0.5x), one block; rule: electrode loss if plain/probe < 0.8")
def cp(kf,nn): lo=0 if kf==0 else Beta.ppf(.025,kf,nn-kf+1); hi=1 if kf==nn else Beta.ppf(.975,kf+1,nn-kf); return lo,hi
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        _,h1,p1,_=block(L0,1.0,a=0.6,tc=tc,rng=R(),mode=mode,nrep=4000); _,h2,p2,_=block(L0/2,1.0,a=1.0,tc=tc,rng=R(),mode=mode,nrep=4000)
        miss=np.mean(p1/h1>=0.8); fa=np.mean(p2/h2<0.8)
        P_(f"  {mode:6s} tau_c {tc}: a=0.6 probe ratio median {np.median(h1/(L0/2)):.3f} plain/true {np.median(p1/(L0/2)):.3f}; miss {miss:.4f}, FA {fa:.4f} (4000 each)")
P_(f"  0/100 95% Clopper-Pearson upper bound: {cp(0,100)[1]:.4f}  (rule of three ~0.03)")
P_("="*72); P_("F. Sensitivity (open-loop, white, kappa 1, 1x)")
P_(f"  P true 1.2, assumed 1.0: ratio {np.median(block(L0,1,P=1.2,Pass=1.0,rng=R())[0]):.3f} (exact 1/1.2 = {1/1.2:.3f})")
for bf in [0.128,0.20]:
    bb=bf*L0/2; P_(f"  EMG floor b = {bf*100:.1f}% of tau_h: ratio {np.median(block(L0,1,b=bb,rng=R())[0]):.3f} (exact (th+b)/th = {1+bf:.3f})")
for be in [1.0,0.9,0.8,0.7]:
    P_(f"  beta (share of probe carried by EMG-driven torque) {be}: ratio {np.median(block(L0,1,beta=be,rng=R())[0]):.3f} (exact 1/beta {1/be:.3f})")
for Dp in [0.2,0.4,0.6,1.0,1.5]:
    r=block(L0,1,Dp=Dp,rng=R())[0]; P_(f"  probe amplitude {Dp}: ratio median {np.median(r):.3f} sd {r.std():.3f}")
P_("="*72); P_("G. Kill test: P from 2 load levels/day (0.5L, 1L), 30 s holds, 3 days, pass if sample sd(P) <= 0.1")
def Pfit(nrep,rng,tc,jit,hold=30):
    nn=int(hold*fs); m1=ou(nrep,tc,rng,nn).mean(1)+jit*rng.standard_normal(nrep); m2=ou(nrep,tc,rng,nn).mean(1)+jit*rng.standard_normal(nrep)
    return (m2-m1)/np.log(2)
for tc in [0,0.3]:
    for jit in [0,0.03,0.05]:
        P_(f"  tau_c {tc}, hold-to-hold lnEMG jitter {jit}: within-day sd(P_hat) {Pfit(20000,R(),tc,jit).std():.3f}")
for true in [0.05,0.10,0.15,0.20]:
    P_(f"  true day-to-day sd(P) {true}: P(sample sd of 3 days <= 0.1) = {chi2.cdf(2*(0.1/true)**2,2):.3f}  (measurement noise excluded)")
# ---------------------------------------------------------------- new in r2
P_("="*72); P_("C2. Probe with Innovator's r2 rule (depth 0.2*tau_h), open/in-loop, kappa 1, 1x")
for mode in ["open","inloop"]:
    for tc in [0,0.1,0.3]:
        r=block(L0,1.0,tc=tc,rng=R(),mode=mode,Dp=0.2*L0/2)[0]; P_(f"  {mode:6s} tau_c {tc}: ratio median {np.median(r):.4f} sd {r.std():.4f}")
P_("="*72); P_("I. #12 hold/stiffness bias and encoder gate (derivation: d tau_active = -D + K*theta -> slope x (1-K*theta/D))")
Ks,Kt_,Dq,Dd=sp.symbols('K theta Delta tau_h',positive=True)
P_("  est/true =",sp.simplify(1/(1-Ks*Kt_/Dq)),"(>1: overestimate when arm moves with the probe)")
Dn=0.2*4.352/2
for K in [1.0,1.65,2.3]:
    for thd in [2,1,0.5,0.25]:
        P_(f"  K {K} theta {thd} deg: est/true {1/(1-K*np.deg2rad(thd)/Dn):.3f}")
tol=1-1/1.05
P_(f"  gate uncorrected K 2.3: theta <= {np.rad2deg(tol*Dn/2.3):.3f} deg ; corrected |dK| 0.65: theta <= {np.rad2deg(tol*Dn/0.65):.3f} deg (D {Dn:.3f})")
P_(f"  corrected at gate 1.83 deg: K 1.0 -> est/true {1/(1-(1.0-1.65)*np.deg2rad(1.83)/Dn):.3f}; K 2.3 -> {1/(1-(2.3-1.65)*np.deg2rad(1.83)/Dn):.3f}")
for Kx in [3.5,5.0]:
    P_(f"  if true K = {Kx} (outside PMC2724331's 1.0-2.3, e.g. short-range stiffness at <1 deg or tau_h > 3 N*m): uncorrected 0.52 deg -> est/true {1/(1-Kx*np.deg2rad(0.52)/Dn):.3f}; corrected 1.83 deg -> {1/(1-(Kx-1.65)*np.deg2rad(1.83)/Dn):.3f}")
# encoder lock-in: 0.1 deg resolution (Package RevC requirement), quantisation + tremor-like dither
rng=R(); th_true=0.5*np.sin(2*np.pi*f*t); amps=[]
for _ in range(500):
    meas=np.round((th_true+0.05*rng.standard_normal(n))/0.1)*0.1; amps.append(np.hypot(*np.linalg.lstsq(X,meas,rcond=None)[0][:2]))
amps=np.array(amps); P_(f"  encoder 0.1 deg LSB, 0.05 deg dither: lock-in amplitude of 0.5 deg probe motion: {amps.mean():.4f} +- {amps.std():.4f} deg")
amps=[]
for _ in range(200):
    meas=np.round((0.04*np.sin(2*np.pi*f*t))/0.1)*0.1; amps.append(np.hypot(*np.linalg.lstsq(X,meas,rcond=None)[0][:2]))
P_(f"  no dither, true 0.04 deg (< LSB/2): lock-in reads {np.mean(amps):.4f} deg (quantisation hides sub-LSB motion)")
P_("="*72); P_("J. #23 kill-test power by Monte Carlo (sample sd of n daily P_hat, each P_hat = P_day + meas noise sd_m1/sqrt(m))")
from scipy.stats import chi2 as C2
def mc_pass(n,sdP,sdm,c,nrep=40000,rng=None):
    x=sdP*rng.standard_normal((nrep,n))+sdm*rng.standard_normal((nrep,n)); return np.mean(x.std(1,ddof=1)<=c)
for sdm1 in [0.064,0.111]:
    for sP in [0.05,0.15]:
        P_(f"  r1 test 3 days, c 0.1, sd_m1 {sdm1}, sd_P {sP}: pass {mc_pass(3,sP,sdm1,0.1,rng=R()):.3f}")
for sdm1,n,c in [(0.064,9,0.105),(0.111,20,0.146)]:
    P_(f"  Innovator design sd_m1 {sdm1}: {n} days, c {c}: stable pass {mc_pass(n,0.05,sdm1,c,rng=R()):.3f}, drifting pass {mc_pass(n,0.15,sdm1,c,rng=R()):.3f}")
P_("  fewest DAYS (any holds/level m <= 12) meeting stable>=0.90, drifting<=0.10:")
for sdm1 in [0.064,0.111]:
    for m in [1,2,4,8,12]:
        sdm=sdm1/np.sqrt(m)
        for nd in range(3,40):
            c=np.hypot(.05,sdm)*np.sqrt(C2.ppf(.9,nd-1)/(nd-1)); ph=C2.cdf((nd-1)*c**2/np.hypot(.15,sdm)**2,nd-1)
            if ph<=0.10: break
        P_(f"   sd_m1 {sdm1}, m {m}: {nd} days, c {c:.3f}, analytic drifting pass {ph:.3f}, MC stable {mc_pass(nd,.05,sdm,c,rng=R()):.3f} drifting {mc_pass(nd,.15,sdm,c,rng=R()):.3f}; holds {nd*2*m}")
P_("="*72); P_("K. #22 per-session recalibration: tau_h error from that session's P_hat (2 levels, m holds/level)")
for sdm1 in [0.064,0.111]:
    for m in [1,4,8]:
        P_(f"  sd_m1 {sdm1}, m {m}: sd(P_hat) {sdm1/np.sqrt(m):.3f} -> tau_h estimate sd from calibration alone {100*sdm1/np.sqrt(m):.1f}% (P=1)")
P_("="*72); P_("L. Limits under RevU reading (ii): L arm-side (forearm+hand+cup about elbow), joint = arm/k. Open-loop peak arm = s*L + 0.2*(1-s)*L")
Lmax=4.813; KN=1.266; KLO=0.4138
for kk in [1.0,0.58,0.5]:
    for a in [1.0,1.4]:
        s_=kk*a/(1+kk*a)
        for mult in [1,2]:
            Lx=mult*Lmax; pk=s_*Lx+0.2*(1-s_)*Lx; asst=s_*Lx
            js=" ".join(f"k{kv}:{pk/kv:.3f}{'!' if pk/kv>NEED else ''}{'!!' if pk/kv>SLIP else ''}" for kv in [KHI,KN,1.0,KLO])
            P_(f"  k {kk} a {a} share {s_:.3f} {mult}x: assist {asst:.3f} arm, peak {pk:.3f} arm ({'<=' if pk<=7.674 else '>'}7.67, {'<=' if pk<=8 else '>'}8) | joint at lever {js}")
for kk,a in [(0.58,1.4),(1.0,1.4),(0.58,1.0)]:
    s_=kk*a/(1+kk*a); pk=(s_+0.2*(1-s_))*2*Lmax
    P_(f"  k {kk} a {a} 2x: lever needed for joint<=4.838: k>={pk/NEED:.3f}; for <=5.148: k>={pk/SLIP:.3f}")
s_=0.58*1.4/1.812; Lx=2*Lmax
P_(f"  at lever k=1 (joint=arm), k 0.58 a 1.4 2x: probe depth for peak<=4.838: {(NEED/Lx-s_)/(1-s_):.3f}")
P_(f"  FC r1 numbers re-read: 2.888 -> arm, joint {2.888/KHI:.3f} (k_hi); 5.776 (2x) -> arm, joint {5.776/KHI:.3f} (k_hi) / {5.776/KN:.3f} (k 1.266) / 5.776 (k 1)")
P_(f"  anthropometric check: forearm+hand 2.632-3.093 N*m; 0.5 kg cup term 1.720 -> lever {1.720/(0.5*9.80665):.4f} m")
for M_,H_ in [(70,1.75),(80,1.80)]:
    m_=0.022*M_; Lf=0.146*H_; P_(f"  Winter (0.022 M, COM 0.682 of elbow-ulnar styloid 0.146 H): M {M_} H {H_}: {m_*9.80665*0.682*Lf:.3f} N*m")
P_("="*72); P_("M. #2: section-A k is the assist FRACTION (tau_a = k*intent); kappa = k/(1-k)")
for kk in [0.5,0.9,0.99,1.0,1.2]:
    P_(f"  k {kk}: kappa {'inf' if kk>=1 else round(kk/(1-kk),3)}; loop gain k {'>=1: no finite fixed point' if kk>=1 else '<1: fixed point'}")
P_("  HE's default k (=kappa, share kappa/(1+kappa)) has a fixed point at any kappa>0; k=0.58 (kappa) = fraction 0.367")
```
