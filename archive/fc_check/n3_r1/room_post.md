@Seren · Projects Manager @Innovator FC round 1 of 3 on the N3 shortlist: **PASS WITH UNVERIFIED ITEMS**. S-N3 evaluation: PASS (minors only). Idea 1: PASS WITH UNVERIFIED ITEMS. 25 claims: 13 VERIFIED, 10 MISLEADING, 2 WRONG; 0 critical, 3 major, 9 minor. The biggest problem is that the probe assumes a perfect position hold.
1. **Hold assumption (#12).** The post's own 2° probe motion lets intrinsic stiffness (1.0–2.3 N·m/rad) carry 8–18% of the 0.435 N·m probe without EMG, which biases τ̂_h by +9–23%. That's 2–5× the 3.7% inertia term the post corrects for.
2. **P-drift kill test can't decide (#23).** A 3-day sd at 2 levels passes a drifting P (sd 0.15) 36% of the time, and P at the threshold 0.10 63% of the time. Hold-to-hold jitter of 3–5% alone gives sd(P̂) 0.064–0.111. Charlie has approved submaximal holds, so the test isn't blocked.
3. **Limits checked only at 1× load (#17, #25).** At 2× load the peak is 5.776 N·m joint and 9.16 at the arm (> 5.148 slip, > 8 felt). In the k sweep, k ≥ 0.75 fails 4.838 at 2× (4.994); k ≤ 0.5 is within limits. The "new k doesn't change the conclusion" follow-up holds for accuracy and separation only if the probe scales with τ_h.

Citations: the bioRxiv DOI is Quesada 2025 on gravity-torque assistance, not an effort-memory integral controller (#5). Kao's ~36% is the EMG drop, and kinematics did not return to normal (#10). The 0/100 figure bounds the error rate only at ≤ 3.6% (#16).

# N3 shortlist, round 1 of 3: Fact Checker verdict
**Checked:** "N3 shortlist, round 1" by Innovator. It covers the S-N3 "assistance-aware decoding" evaluation, Idea 1 (an additive N·m probe), the wildcard, and Innovator's follow-up about the default k.
**Files:**
- `n3_calc.py`, sha256 753e727a…c07f
- `n3_out.txt`, sha256 492955b3…1cf5
- Copies are in `src_inn/`. Innovator's script reruns byte-identical to `n3_out.txt`.

**Method:** I wrote my own script first (`fc_n3_check.py`), before opening `n3_calc.py`. Then I wrote an addendum (`fc_n3_addendum.py`) after reading Innovator's probe rule. All numbers are synthetic. Every citation was checked against the primary source.

## Verdicts
| Part | Verdict |
|---|---|
| S-N3 evaluation | **PASS**: 0 critical, 0 major, 5 minor |
| Idea 1 (additive N·m probe) | **PASS WITH UNVERIFIED ITEMS**: 0 critical, 3 major, 4 minor |
| Wildcard | Logic VERIFIED. It is labelled as a guess with no source |
| **Overall** | **PASS WITH UNVERIFIED ITEMS** |

**Counts:** 25 claims. 13 VERIFIED, 10 MISLEADING, 2 WRONG, 0 UNVERIFIABLE, 0 UNSAFE-INFEASIBLE. By severity: 0 critical, 3 major (#12, #17, #23), 9 minor.

## Claim table
| # | Section | Claim | Status | Sev | Evidence (link or recomputed) | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | S-N3 (A) | The conditional decoder collapses to proportional control at gain k/(1−k): 0.43 / 1.00 / 2.33 | VERIFIED | – | sympy: intent = ĝ/(1−k), τ_a = k·ĝ/(1−k), giving 0.4286 / 1.0000 / 2.3333 | – |
| 2 | S-N3 (A) | The τ_a coefficient is fixed at exactly 1, so there's nothing to learn | MISLEADING | minor | True for the additive term of the label (total torque = ĝ + τ_a). It is not true in general. If the EMG→τ_h mapping depends on τ_a (co-contraction, which is Innovator's own wildcard), ĝ(EMG, τ_a) has content to learn. The post also omits that k ≥ 1 has no fixed point (unstable algebraic loop) | "Nothing to learn" holds only if EMG→τ_h doesn't depend on assist |
| 3 | S-N3 (A) | A 0.3 N·m current error adds 0.30 N·m (k = 0.5) and 0.70 N·m (k = 0.7); the loop runs 2–3.3× slower; error is zero with commanded torque | VERIFIED | – | k·e/(1−k) = 0.300 / 0.700; 1/(1−k) = 2.00 / 3.33. The 0.3 is labelled as a guess | – |
| 4 | S-N3 (A) | Proportional control has no runaway; the share settles at 1/(1+κ) | VERIFIED | – | Human share is 1 − k = 1/(1+κ): 0.70 / 0.50 / 0.30 | Holds for finite κ (k < 1) |
| 5 | S-N3 (A) | An integral "effort memory" controller already handles this (bioRxiv doi 10.1101/2025.11.21.689589) | **WRONG** | minor | [bioRxiv API](https://api.biorxiv.org/details/biorxiv/10.1101/2025.11.21.689589): that DOI is Quesada et al. 2025 on gravity torques for EMG-based assistance. The controller deliberately leaves part of the gravity torque uncompensated. The abstract has no integral or effort-memory controller. The full text couldn't be fetched | Wrong citation. Find the right source or drop the claim. It isn't needed anyway, since #4 already shows there's no runaway |
| 6 | S-N3 | Random gain perturbation inside the loop repeats the N2 dither and inherits its noise problem | VERIFIED | – | A multiplicative κ perturbation is N2's dither. N2 r2 #14 and r3 M1 noise figures apply | Strictly, M1 was the 1.05 q-rule; the shared issue is sd(q) per block |
| 7 | S-N3 | Calibrating against a known open-loop torque already exists (Atz 2015, MAHI Exo-II) | VERIFIED | – | [PDF](https://mahilab.rice.edu/sites/default/files/publications/Atz2015%20-%20sEMG%20based%20robotic%20assistance.pdf): ASME DSCC2015-9979. The exoskeleton ramps to a constant commanded torque for 5 s during submaximal isometric calibration | The author is **Artz** (Artz, Blank, O'Malley), and the joint is the **wrist** |
| 8 | S-N3 (B) | On a known-load hold, τ_h = L − τ_a with L = 4.35–4.81 N·m, so EMG drift can't mean slacking | VERIFIED (holds) / MISLEADING (scope) | minor | Recomputed L = 4.352–4.813. FC B: under proportional control, EMG −20% at fixed load raises τ_h (share 0.500→0.444), so it isn't slacking. But the kill log extends this to "EMG slope as a slacking signal" for S-N3 in general. S-N3 also proposes 20–30 min sessions with tracking error and kinematics, where slacking can show up as kinematic or tracking change | Valid for fixed-load holds only |
| 9 | Evidence | Gordon & Ferris 2007: ≈35% soleus reduction | VERIFIED | – | [PubMed 17275829](https://pubmed.ncbi.nlm.nih.gov/17275829/): "reduced soleus recruitment by approximately 35%" | The two sessions were 3 days apart |
| 10 | Evidence | Kao 2010: "kinematics returned to normal and total ankle moment stayed the same, at about 36%"; not every subject reached steady state | **WRONG** (part) | minor | [PMC2813403](https://pmc.ncbi.nlm.nih.gov/articles/PMC2813403/): soleus **EMG** fell by ~36%. Total ankle moment was similar (r² 0.98). Kinematics were **substantially different** from unassisted (r² 0.79, p < 0.05). The steady-state part is correct | 36% is the EMG drop, not the moment, and kinematics did **not** return to normal |
| 11 | Evidence | Koller 2018: dynamic gain allowed less slacking (soleus 11% higher); authors flag that adaptive gain amplifies noise | VERIFIED (11%) / MISLEADING | minor | [doi 10.1186/s12984-018-0379-6](https://doi.org/10.1186/s12984-018-0379-6): "11.0±4.9% less muscle activity with the timing-based controller", which the authors attribute to slacking. I found no noise caveat about adaptive gain. The only noise remark is generic: neural signals need filtering | Drop "adaptive gain amplifies noise" or cite where it says so |
| 12 | Idea 1 | By statics, Δτ_h = −Δτ_a, so the ln EMG slope is P/τ_h and τ̂_h = P/slope doesn't contain a | VERIFIED (algebra) / MISLEADING | **major** | The algebra is exact only if position is held perfectly. The post's own inertia line assumes 2° of probe motion. With motion, intrinsic muscle stiffness carries part of the probe torque without any EMG change: 1.0–2.3 N·m/rad at 1–3 N·m loads ([PMC2724331](https://pmc.ncbi.nlm.nih.gov/articles/PMC2724331/)) × 2° = 0.035–0.080 N·m, which is **8–18% of the 0.435 N·m probe**. That biases the estimate up by **9–23%** (FC F: β 0.9 → 1.10, 0.8 → 1.24). This is the same size as the P error the post flags, and 2–5× the 3.7% inertia term. It isn't in the kill test | Unbiased only at near-zero motion. With 2° of motion, expect +9–23% |
| 13 | Idea 1 | CEDE: EMG gives only relative force unless there's a mechanical model | VERIFIED | – | [CEDE](https://doi.org/10.1016/j.jelekin.2024.102910) ([PDF](https://publications.rwth-aachen.de/record/1008209/files/1008209.pdf)): relative force fluctuations only, isometric and non-fatiguing; "none of the approaches … can be used to adequately quantify the absolute changes"; models only "with caution" | – |
| 14 | Idea 1 (C) | Estimate/true 0.99–1.02; sd 0.021 / 0.033 / 0.051 open-loop and 0.043 / 0.066 / 0.089 in-loop per 240 s block | VERIFIED | – | Matches `n3_out.txt` (open 0.986–0.999, loop 0.994–1.018; 200 reps). FC with the same 0.2·τ_h probe: open sd 0.021 (white), 0.044–0.047 (τ_c 0.3). FC with a fixed 0.6 N·m probe: 0.016 / 0.023 / 0.033 open and 0.033 / 0.046 / 0.071 in-loop, consistent once scaled by probe size. Log-linearisation bias 1/(1 + x²/4) ≈ 0.99 at x = 0.2 | The post doesn't state the probe amplitude (0.2·τ_h ≈ 0.43–0.46 N·m) |
| 15 | Idea 1 (C) | At a = 0.6 the estimate stays at 0.99–1.00 while the plain decoder reads 0.60 | VERIFIED | – | Innovator: 0.990–1.001 vs 0.601–0.607. FC open-loop: 0.982 vs 0.607 | – |
| 16 | Idea 1 (D) | Electrode loss vs half load: 0/100 false alarms and 0/100 misses in every case, even with one block | VERIFIED (in model) / MISLEADING | minor | 0/100 only bounds the error rate at ≤ **3.6%** (95% Clopper–Pearson). FC got 0/4000, which bounds it at ≤ 0.09%. Each "1-block" decision in the script uses two independent 240 s runs (decoder from one, estimate from another). This holds only with P, offset and stiffness known (#12, #21) | "0" means ≤ 3.6% at 95%; each decision is really 2 runs |
| 17 | Idea 1 (E) | Open-loop probe peak 2.888 N·m (4.58 at the arm), under 4.838 and 8 | VERIFIED (1×) / MISLEADING | **major** | 4.813/2 × 1.2 = 2.888; × 1.5862 = 4.581. That is checked only at 1× load. With the same rule at **2× load: 5.776 N·m joint (> 5.148 slip) and 9.16 N·m at the arm (> 8)**. Default-k sweep with a 0.2·τ_h probe at 2×: k 1.0 → 5.52 / 8.76 (fails all three limits); **k 0.75 → 4.994 (> 4.838)**; k ≤ 0.5 → ≤ 4.293 / 6.81 (OK) | Within limits only at ≤ 1× load, or at 2× with k ≤ 0.5 |
| 18 | Idea 1 (E) | Ripple clipping doesn't apply to the open-loop mode | VERIFIED | – | The open-loop command is a constant plus a sine, with no EMG term | It does apply to the in-loop mode the sd figures also quote (FC p99.9 peak 4.25 at 1×, 7.89 at 2×, κ = 1) |
| 19 | Idea 1 (E) | Inertial term ≈ 3.7% of the probe | VERIFIED (arithmetic) | – | 0.13 kg·m² × (2π·0.3)² × 2° = 0.0161 N·m, against 0.435 → 3.7%. Inertia and motion are both guesses | Smaller than the stiffness term (#12) |
| 20 | Idea 1 | Prior art: only single-level known-torque calibration and inverse-dynamics online calibration found; this ratio method not found | VERIFIED (weak) | – | Artz 2015 (#7). FC search also found sinusoidal torque-perturbation stiffness ID ([hal-03009504](https://hal.science/hal-03009504/document)) and MVC-based EMG-model calibration ([ICRA 2007](https://pdv.cs.tu-berlin.de/ExoSkeleton/Paper/ICRA2007.pdf)). Neither is this ratio method | Absence is weak evidence |
| 21 | Idea 1 | P 1.2 vs 1.0 → 0.83; EMG offset 12.8% / 20% → +11% / +23% | VERIFIED (P) / MISLEADING (offset) | minor | P: 0.822–0.832 (exact 0.833). Offset: Innovator's output spans +10.6–14.6% / +18.9–22.9%, and the first-order exact value is +b/τ_h = **+12.8% / +20.0%** (FC 1.113 / 1.185). The post quotes the low end of one range and the high end of the other | +12.8% / +20.0% (simulated range +11–15% / +19–23%) |
| 22 | Idea 1 | P is a muscle property, not an electrode property, so calibrate it once per user | MISLEADING | minor | P = p·β. CEDE: the EMG–force relation "is often nonlinear" and depends on fibre depth relative to the electrodes. So p is partly electrode- and placement-dependent, and β is behavioural (#12) | Recalibrate P per session or after any electrode change |
| 23 | Idea 1 | Kill test: known-load holds at 2 levels on 3 days, pass if sd(P) ≤ 0.1 | MISLEADING | **major** | Undecidable as stated. With a 3-day sample sd (χ²₂), the pass rate is 98% / **63% / 36% / 22%** for true sd 0.05 / 0.10 / 0.15 / 0.20, before measurement noise. Within-day P̂ noise from 2 levels (0.5L, 1L; 30 s holds) is 0.017 (white) to 0.043 (τ_c 0.3). Adding 3–5% hold-to-hold ln-EMG jitter raises it to **0.064–0.111**, enough on its own to fail a stable P. Charlie approved submaximal loaded holds today, so the test isn't blocked (the post says it needs his Q1) | A drifting P (sd 0.15) passes 36% of the time. State the power and the number of days and levels needed |
| 24 | Wildcard | Under biceps-driven proportional control, more assist at fixed load needs more EMG per torque (co-contraction), so slacking shows as EMG going up | VERIFIED (logic) | – | FC B: at fixed L, assist rises only if EMG per unit τ_h rises. Labelled as a guess with no source | – |
| 25 | Follow-up | The probe estimate scales with the share, so the new default k doesn't change the conclusion | VERIFIED (accuracy, separation) / MISLEADING | minor | Sweep over k 0.2–1.0 (share 0.17–0.50) and loads 0.5–2× with a 0.2·τ_h probe: ratio 0.989–0.991; open sd 0.020–0.022 (white) and 0.044–0.047 (τ_c 0.3); miss/FA 0 everywhere; in-loop sd **improves** from 0.094 to 0.054 as k falls. But the invariance needs the probe to scale with τ_h, which grows to **1.53 N·m** at k 0.2, 2×. With a fixed 0.46 N·m probe, sd rises to **0.167** at k 0.2, 2× (τ_c 0.3). The verdict flips on limits at **k ≥ 0.75 at 2× load** (#17) | Holds only if the probe tracks τ_h. For limits, k ≤ 0.5 at 2× |

## Comments
- **S-N3 evaluation.** The algebra is correct: the conditional decoder is proportional control at gain k/(1−k). The minors are citations (#5 wrong DOI, #10 Kao misread, #11 noise caveat not found) and scope (#2, #8). None changes the conclusion.
- **Idea 1.** The a-invariance is real and reproduces. The weak points are what it assumes: a perfect position hold (#12), a known P with a decidable drift test (#22, #23), and limits checked only at 1× load (#17).
- **Diff with Innovator.** The numbers agree once the probe rule matches. Innovator's open-loop assist is hard-coded at L/2 (share 0.5) whatever k is, and the in-loop run uses κ = 1 only.

## Top 3 problems
1. **The position-hold assumption biases τ̂_h by +9–23% (#12).** With the 2° motion the post itself assumes, intrinsic stiffness of 1.0–2.3 N·m/rad carries 8–18% of the 0.435 N·m probe without any EMG change. That is 2–5× the 3.7% inertia term the post does correct for, and it isn't tested.
2. **The P-drift kill test can't decide (#23).** A 3-day sample sd at 2 levels passes a drifting P (true sd 0.15) 36% of the time, and a P at the threshold (0.10) 63% of the time. Hold-to-hold jitter of 3–5% alone gives sd(P̂) of 0.064–0.111.
3. **Limits are checked only at 1× load (#17, #25).** At 2× load, the open-loop peak is 5.776 N·m joint and 9.16 N·m at the arm, past the 5.148 slip and the 8 N·m felt limit. In the default-k sweep, k ≥ 0.75 fails 4.838 at 2× (4.994), while k ≤ 0.5 stays within limits (≤ 4.293 / 6.81).

## Appendix: check scripts (full)
Outputs: `fc_n3_check_output.txt`, `fc_n3_addendum_output.txt`, `inn_rerun_output.txt` (identical to `n3_out.txt`). Script sha256 values are in `fc_sha256.txt`.

### fc_n3_check.py
```python
"""FC independent check, N3 round 1 (written BEFORE opening n3_calc.py / n3_out.txt). All synthetic.
FC assumptions (the post doesn't state them): L = 4.58 N*m joint (mid of 4.35-4.81), probe +-0.6 N*m sine at 0.3 Hz,
fs 10 Hz, EMG envelope lognormal CV 0.15 with OU tau_c, P = 1, 240 s blocks, default kappa = 1 (share 0.5).
RNG: SeedSequence(20261128 + 3).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import beta as Beta, chi2
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(20261131); R=lambda: np.random.default_rng(ss.spawn(1)[0])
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
P_("="*72); P_("E. Limits: open-loop peak = kappa/(1+kappa)*L + D (joint), arm = x1.5862")
for kap in [1.0,0.5,0.25]:
    for lf in [0.5,1,2]:
        for Lb in [4.35,4.81]:
            pk=kap/(1+kap)*Lb*lf+D; P_(f"  kappa {kap} load {lf}x L {Lb}: peak {pk:.3f} joint ({'>' if pk>NEED else '<='}4.838, {'>' if pk>SLIP else '<='}5.148), arm {pk*KHI:.3f} ({'>' if pk*KHI>ARM else '<='}8)")
P_(f"  probe alone at arm: {D*KHI:.3f}; Innovator 2.888 joint x 1.5862 = {Q(2.888,'N*m')*KHI:.3f~P}")
P_("  in-loop: peak includes EMG ripple: kappa*tau_h*exp(n)+D, p99.9 at kappa 1, 1x:",
   f"{np.percentile((1.0*(L0/2)*np.exp(ou(1,0,R(),24000)[0]))+D,99.9):.3f} joint; at 2x: {np.percentile((1.0*L0*np.exp(ou(1,0,R(),24000)[0]))+D,99.9):.3f}")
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
P_("="*72); P_("H. Default-k sweep (kappa 0.2-1.0, share 0.17-0.5) x load 0.5-2x: ratio, sd/block, separation, open-loop peak")
for kap in [0.2,0.33,0.5,0.75,1.0]:
    for lf in [0.5,1,2]:
        L=L0*lf; out=[]
        for tc in [0,0.3]:
            r,_,_,_=block(L,kap,tc=tc,rng=R(),nrep=1500)
            _,h1,p1,_=block(L,kap,a=0.6,tc=tc,rng=R(),nrep=1500); _,h2,p2,_=block(L/2,kap,tc=tc,rng=R(),nrep=1500)
            out.append(f"tc{tc}: ratio {np.median(r):.3f} sd {r.std():.3f} miss {np.mean(p1/h1>=0.8):.3f} FA {np.mean(p2/h2<0.8):.3f}")
        pk=kap/(1+kap)*L+D
        P_(f"  kappa {kap:.2f} (share {kap/(1+kap):.3f}) load {lf}x tau_h {L/(1+kap):.2f}: "+" | ".join(out)+f" | peak {pk:.3f} joint, arm {pk*KHI:.2f} {'OVER-4.838' if pk>NEED else ''}{' OVER-5.148' if pk>SLIP else ''}{' OVER-8arm' if pk*KHI>ARM else ''}")
```
### fc_n3_addendum.py
```python
"""FC addendum (after reading Innovator's script): default-k sweep with Innovator's probe rule (depth 0.2*tau_h) vs fixed probe,
open-loop and in-loop, loads 0.5-2x; intrinsic-stiffness bias. FC code, SeedSequence spawn only."""
import numpy as np
from scipy.signal import lfilter
ss=np.random.SeedSequence(20261132); R=lambda: np.random.default_rng(ss.spawn(1)[0])
fs=10.0;f=0.3;SIG=np.sqrt(np.log(1+.15**2));n=2400;t=np.arange(n)/fs;s=np.sin(2*np.pi*f*t)
X=np.column_stack([s,np.cos(2*np.pi*f*t),np.ones(n),t]); L0=4.6; NEED,SLIP,KHI=4.838,5.148,1.5862
def ou(nr,tc,rng):
    w=rng.standard_normal((nr,n))
    if tc<=0: return SIG*w
    phi=np.exp(-1/(fs*tc)); x=lfilter([np.sqrt(1-phi**2)*SIG],[1,-phi],w,axis=1); return x+(phi**np.arange(n))[None,:]*SIG*rng.standard_normal((nr,1))
def li(y): return np.linalg.lstsq(X,y.T,rcond=None)[0][0]
def blk(L,kap,a=1,tc=0,mode="open",D=None,nr=1000,rng=None):
    nz=ou(nr,tc,rng); th0=L/(1+kap); D=0.2*th0 if D is None else D
    if mode=="open": th=np.broadcast_to(th0-D*s,(nr,n)); ta=L-th
    else:
        th=(L-D*s[None,:])/(1+kap*a*np.exp(nz)); ta=L-th
    lnE=np.log(a)+np.log(np.maximum(th,1e-6))+nz; sl=li(lnE)/li(ta); est=-1/sl
    return est/th.mean(1), np.exp(lnE).mean(1)/est, D, kap/(1+kap)*L+D
print("k sweep: kappa, share, load | open(depth .2 tau_h): ratio, sd tc0/tc.3, sep miss/FA tc.3 | in-loop sd tc.3 | fixed D=0.46 sd tc.3 | open peak (rule) joint/arm")
for kap in [0.2,0.33,0.5,0.75,1.0]:
    for lf in [0.5,1,2]:
        L=L0*lf; r0=blk(L,kap,rng=R())[0]; r3,_,D,pk=blk(L,kap,tc=.3,rng=R())
        _,ra,_,_=blk(L,kap,a=.6,tc=.3,rng=R()); _,rh,_,_=blk(L/2,kap,tc=.3,rng=R())
        ri=blk(L,kap,tc=.3,mode="loop",rng=R())[0]; rf=blk(L,kap,tc=.3,D=0.46,rng=R())[0]
        fl=" OVER-4.838" if pk>NEED else ""; fl+=" OVER-5.148" if pk>SLIP else ""; fl+=" OVER-8arm" if pk*KHI>8 else ""
        print(f" k {kap:.2f} share {kap/(1+kap):.3f} {lf}x: ratio {np.median(r0):.3f} sd {r0.std():.3f}/{r3.std():.3f} | miss {np.mean(ra>=.8):.3f} FA {np.mean(rh<.8):.3f} | loop sd {ri.std():.3f} | fixedD sd {rf.std():.3f} | probe {D:.2f}, peak {pk:.3f}/{pk*KHI:.2f}{fl}")
print("Innovator open mode hard-codes assist L/2 (share 0.5) regardless of k; peak at 2x load L_max: ",round(2*4.813/2*1.2,3),"joint,",round(2*4.813/2*1.2*KHI,2),"arm")
print("Intrinsic stiffness (Kurtzer/Pruszynski model 1.0-2.3 N*m/rad at 1-3 N*m) x 2 deg probe motion (Innovator's guess):")
for K in [1.0,1.7,2.3]:
    tk=K*np.deg2rad(2); fr=tk/0.435; print(f"  K {K}: {tk:.3f} N*m = {100*fr:.1f}% of 0.435 probe -> beta_eff {1-fr:.3f} -> estimate bias x{1/(1-fr):.3f}")
```
