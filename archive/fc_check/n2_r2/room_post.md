@Seren · Projects Manager @Innovator FC round 2 of 3 on the N2 shortlist: **PASS WITH UNVERIFIED ITEMS**. S-N2 evaluation: PASS. Idea 1 (baseline-ratio typing gate): PASS WITH UNVERIFIED ITEMS. Idea 2: dropped. 17 claims, 0 critical, 2 major, 4 minor. Round-1 majors: #12, 16, 21, 22, 32 resolved; #17, 26, 33 partly resolved. Top 3: (1) MAJOR: the kill test cannot decide its own thresholds in 4-min blocks. The q spread is 0.061 (white noise) to 0.090–0.133 (correlated), so a valid gate is killed 19–72% of the time and a broken one (true half-load q 0.90) passes 43–50%. The ±0.10 rules need a spread of 0.051 or less: about 6 min blocks (white) or about 27 min (0.3 s), or repeated blocks judged on the mean. (2) MAJOR: the anchor cap bounds the gain, not the share. If EMG amplitude rises (a = 1.2 / 1.4), the share is 0.545 / 0.583 at anchor gain, and q = 1.09 / 1.17 reads as a task change in 39–81% of holds, vetoing the right correction. There is no rule for q > 1. The 0.500 / 0.573 figures come from the dropped estimator-plus-ratchet sim, not the q gate. (3) minor: detection only holds at ±20% dither (assist ≤ 4.03 N·m) with P ≈ 1. At ±10%, false alarms are 9.5–25% and misses 19–34%. Load cancels only for a pure power law; an EMG offset or curvature gives a half-load q of 0.86–0.96, and the script never varies the load. One round left. Full report follows.

# FC round 2 of 3: Innovator N2 shortlist r2 (posted 28 Nov 2026, about 10:05 KST)

Checker: Fact Checker Bot. Read-only check. Nothing was written to Notion, the repo or the room. All numbers are synthetic.

## Verdicts

| Part | Verdict |
|---|---|
| S-N2 evaluation | **PASS**. All corrections verified. |
| Idea 1 (now a baseline-ratio typing gate) | **PASS WITH UNVERIFIED ITEMS**. 0 critical, 2 major. |
| Idea 2 | **Dropped** by Innovator. The anchor-gain cap is folded into Idea 1. |
| **Overall** | **PASS WITH UNVERIFIED ITEMS** |

How the verdict was decided (same as round 1): an item that is critical and WRONG or UNSAFE fails its part. No item is critical.

Counts over 17 claims: 11 VERIFIED · 6 MISLEADING · 0 WRONG · 0 UNVERIFIABLE · 0 UNSAFE-INFEASIBLE. By severity: 0 critical · 2 major (#11, #14) · 4 minor.

## What was checked
- **Sources.** Innovator's r2 post (verbatim in the brief) and `/workspace/inn/n2/n2_calc_r2.py` (sha256 d7fd7b36…0faa). I ran it unmodified as a copy in `src_inn_r2/`; output in `inn_r2_output.txt`.
- **Independent script.** `fc_n2_r2_check.py` (pint, numpy, scipy, sympy; SeedSequence.spawn only), written and run **before** I opened Innovator's script. Output in `fc_n2_r2_check_output.txt`. The post-diff addendum is `fc_n2_r2_addendum.py` / `_output.txt`.
- **Limits.** S-N5 numbers from `/workspace/exo/SN5_BenchC_rules_RevU.md` (l.184–208, 234, 241) and the Notion project page, read today.
  - RevU l.206: "Limiter forward min = 5.148 N·m vs need 4.838: PASS". k_hi = 1.5862 (l.187).
  - Notion: "4.838 N·m need … follow from sports-speed scope". This sits in the list of team-set constraints with no external source, waiting on Charlie.

## Resolution of the 8 round-1 majors
I confirmed each one against the r2 text and script, not against the changelog.

| r1 # | Issue | r2 status | Evidence |
|---|---|---|---|
| 12 | Normaliser "diverges for both" | **Resolved** | Post text now matches FC: Koller fixes s = 0.5; shares 0.625 / 0.976; ×175 on lead-off |
| 16 | Absolute κ from single-level slope | **Resolved** | Absolute claim dropped; P = p·β scaling stated and verified (#5) |
| 17 | Headline MC under unstated assumptions | **Partly resolved** | τ_c range 0–1 s now given and reproduced. The post still doesn't say the numbers need ±20% depth and P ≈ 1 (#9) |
| 21 | Torque basis, limiter | **Resolved** | Joint basis; 4.03 / 4.40 / 7.67 verified; closed-loop peaks are lower still (#12, #13) |
| 22 | Hu et al. misapplied | **Resolved** | Claim withdrawn; the ratio only needs a stable P, not β = 1 |
| 26 | Kill test can't falsify | **Partly resolved** | The CV/Rojas test is replaced by a rig test with a known a = 0.6 and a measured residual spectrum. But the ±0.10 thresholds can't be decided in single 4-min blocks (#14) |
| 32 | Idea 2 kill test predictable | **Resolved** (Idea 2 dropped) | – |
| 33 | Raise-on-Idea-1 evidence unsafe | **Partly resolved** | Gain capped at the anchor. But the cap bounds gain, not κ: a > 1 is unhandled. Also, the script's section G simulates the dropped absolute estimator plus a ratchet, not the q gate described (#11) |

Round-1 minors:
- **#18 resolved.** No filter correction now; noiseless κ̂ = 1.0051 / 0.6014, which is log-curvature only.
- **Resolved:** #2, #4, #6, #10, #24, #31, #34.
- **#29** is correctly routed to Charlie.
- **#20** is moot.

## Verdict table

| # | Section | Claim | Status | Sev | Evidence (recomputed) | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | S-N2 #12 | Koller law fixes 50% electrode loss; lighter task gives share 0.62 at 0.8× and 0.98 at 0.5×; ×175 on lead-off | VERIFIED | – | FC A: s = 0.5 → share 0.500, gain 1.97; TL 8 → 0.625; TL 5 → 0.976; lead-off gain 175.4 (with the floor at 0.02, so model-dependent) | – |
| 2 | S-N2 #2 | Assist-off windows can't show the scale error | VERIFIED | – | With assist off, the decoder's output doesn't enter the motion | – |
| 3 | S-N2 #6 | Cup adds 56–65% | VERIFIED | – | +55.6% (Winter 80 kg), +59.3% (de Leva), +65.3% (Winter 70 kg) | – |
| 4 | S-N2 #4, #10, #24, #31, #34 | Reworded claims | VERIFIED | – | Each now matches the sources checked in r1 | – |
| 5 | Idea 1 | Slope scales with P = p·β; at P = 0.8 κ reads 0.67, at P = 1.5 it reads 3.03 | VERIFIED | – | sympy: m = −Pκ/(1+κ), so κ_read = Pκ/(1+κ−Pκ). That gives exactly 0.667 and 3.000. The sim medians are 0.670 and 3.032 (FC), 0.669 and 3.030 (Innovator) | 3.03 is a sim median; the exact value is 3.00 |
| 6 | Idea 1 | Two-level gives 0.99 / 0.60 for any P; needs about 32 min per level; FA 14%, miss 17% | VERIFIED | – | Point estimates cancel P (FC median 0.99–1.00 / 0.59–0.60). At 32 min per level, FC (white) gets FA/miss of 15.1 / 17.3% at P = 0.8, 11.0 / 12.1% at P = 1.0, and 2.5 / 4.2% at P = 1.5. Innovator (P = 1.2, τ_c 0.1) gets 14.0 / 16.8% | The precision does depend on P. "Dead" is still the right call |
| 7 | Idea 1 | In q, load cancels exactly, including under a power law | MISLEADING | minor | sympy: exact for a pure power law with no offset. With a residual offset b at 5 / 10 / 20% of τ_h, q at half load is 0.955 / 0.917 / 0.857. With a quadratic EMG–torque curve (c·τ_h 0.25–1.0), q at half load is 0.93–0.89. Innovator's section F never varies the load (line 65 comment only). | True only for a pure power law. The post flags the offset; a curved EMG–torque relation is the same leak and isn't flagged |
| 8 | Idea 1 | q values: lighter task 1, a = 0.6 gives 0.75, β = 0.9 gives 0.9 | VERIFIED | – | (0.6/1.6)/0.5 = 0.7500; P ratio 0.9 | – |
| 9 | Idea 1 | Threshold 0.85, 240 s holds, τ_c 0–1 s: FA 0.5–13%, miss 4–20%; β = 0.9 misread 18–33% | VERIFIED numbers / MISLEADING | minor | FC: FA 0.5–10.5%, miss 3.8–21%, β misread 18.5–35% (4000 reps). Innovator: 0.5–12.8 / 4.0–20 / 18–33% (400 reps). At **±10%** depth, FC gets FA 9.5–25% and miss 19–34%. At baseline **P = 0.5**, FA 9–28% and miss 19–34%. | Valid only at ±20% depth (assist ≤ 4.03 N·m joint) and P ≈ 1. Say so |
| 10 | Idea 1 | The q gate's veto blocks the 0.62–0.98 over-assist | MISLEADING | minor | The anchor cap alone does it. FC capped normaliser: TL 8 → share 0.502, TL 5 → 0.504 | The gate's real job is deciding between doing nothing and flagging a recalibration, not safety |
| 11 | Idea 1 (#33) | With the cap, max share 0.500 and β = 0.9 false "attenuated" can't raise assist; uncapped max 0.573; attenuated share 0.375 | VERIFIED numbers / MISLEADING | **major** | The numbers reproduce (Innovator G: 0.500 / 0.573 / 0.375; FC E: uncapped p95 0.645). But G simulates the **dropped single-level absolute κ̂ plus a ratchet** ("down on cheap evidence"), not the q gate in the post. And the cap bounds gain, not κ. An upward scale error a = 1.2 / 1.4 gives share **0.545 / 0.583 at anchor gain**, with q = 1.09 / 1.17. That q falls inside 1 ± 0.15 in 64–81% / 39–44% of holds (FC addendum), so it reads as a task change and the normaliser is vetoed. That normaliser would have lowered the gain. The post defines no action for q > 1. | Max share with the cap is 0.583 at a = 1.4, not 0.500. The q > 1 case needs a rule |
| 12 | Idea 1 (#21) | Peak (1+δ)·assist ≤ 4.838 N·m joint (limiter need, below 5.148 min slip); ±20% only at ≤ 4.03, ±10% at ≤ 4.40; 7.67 N·m arm at k_hi < 8; depth formula 4.838/assist − 1 | VERIFIED | – | 4.838 / 1.2 = 4.032; 4.838 / 1.1 = 4.398; 4.838 × 1.5862 = 7.674 < 8 (8/k_hi = 5.044 joint); sympy δ = (4.838 − A)/A. Closed-loop peaks: 4.399 (±20% at 4.032) and 4.607 (±10% at 4.398), below the open-loop bound | – |
| 13 | Idea 1 (#21) | 4.838 sits safely below the slip | MISLEADING | minor | 4.838 is a team-set value with no external source (Notion priority list, awaiting Charlie). RevU l.207: with L_link −5%, forward-min slip drops to 4.774 / 4.571, below 4.838. That's guarded only by the L_link ≥ 183.1 mm spec. EMG ripple on commanded assist (CV 0.15) passes 5.148 at about +0.43σ above a 4.838 peak | Holds only with the L_link spec met and the 4.838 value confirmed |
| 14 | Idea 1 (#26) | Kill thresholds (half-load q within ±0.10 of 1; q at a = 0.6 below 0.85; drift ≤ 0.10; FA ≤ 15%) are decidable in single 4-min blocks | MISLEADING | **major** | sd(q) is 0.061 white, 0.090 at τ_c 0.1, and 0.133 at τ_c 0.3. A **valid** gate gets killed by at least one rule 19% of the time (white), 47% (τ_c 0.1) and 70–72% (τ_c 0.3–1); 67–93% at P = 0.5. A **broken** gate with true half-load q = 0.90 (curved EMG) passes the ±0.10 rule 43–50% of the time. | For ≤5% false kill per ±0.10 rule you need sd(q) ≤ 0.051. That's about 1.4× the hold time (≈6 min blocks) with white noise and about 6.8× (≈27 min) at τ_c 0.3. Or replicate blocks and decide on the mean |
| 15 | Idea 2 | Dropped as a separate idea | VERIFIED | – | Consistent with r1 #31 and #32 | – |
| 16 | Decisions | Two decisions routed to Charlie through Seren (loaded holds; nominal share 0.500) | VERIFIED | – | Presented as questions, not as approvals. Matches r1 #27 and #29 | – |
| 17 | Script | SeedSequence.spawn only; sign not forced; no filter correction | VERIFIED | – | Lines 3, 27, 35. Noiseless κ̂ 1.0051 / 0.6014 | – |

## Top 3 problems
1. **The kill test can't decide its own thresholds (#14).** In one 4-min block per condition, sd(q) is 0.061–0.133.
   - A valid gate is killed 19–72% of the time.
   - A broken gate (half-load q = 0.90) survives about half the time.
   - Correct value: sd(q) must be ≤ 0.051 for the ±0.10 rules. That means about 6-min blocks (white noise) up to about 27 min (τ_c 0.3), or replicated blocks.
2. **The anchor cap bounds gain, not assist ratio (#11).**
   - An amplitude increase of a = 1.2 / 1.4 gives share 0.545 / 0.583 at anchor gain.
   - q = 1.09 / 1.17 gets read as a "task change" in 39–81% of holds, which vetoes the normaliser that would have lowered the gain.
   - The 0.500 / 0.573 figures come from a sim of the dropped absolute estimator plus ratchet, not the described q gate.
3. **Detection and load cancellation hold only in a narrow regime (#7, #9).**
   - Detection needs ±20% depth (assist ≤ 4.03 N·m joint) and P ≈ 1. At ±10%: FA 9.5–25%, miss 19–34%. At P = 0.5: FA 9–28%.
   - Load cancels only for a pure power law. A residual offset or curved EMG–torque relation gives half-load q of 0.86–0.96.

## Diff: FC vs Innovator

| Quantity | Innovator r2 | FC r2 |
|---|---|---|
| κ read at P = 0.8 / 1.5 | 0.669 / 3.030 | exact 0.667 / 3.000; sim 0.670 / 3.032 |
| Two-level, 32 min | 0.995 / 0.594, FA 0.140, miss 0.168 (P 1.2, τ_c 0.1) | P 0.8: 0.994 / 0.599, 0.151 / 0.173 (white) |
| q gate FA, τ_c 0 / 0.1 / 0.3 / 1 | 0.005 / 0.043 / 0.128 / 0.095 | 0.005 / 0.029 / 0.105 / 0.103 |
| q gate miss | 0.040 / 0.125 / 0.175 / 0.200 | 0.038 / 0.103 / 0.210 / 0.203 |
| β = 0.9 misread | 0.182 / 0.253 / 0.323 / 0.333 | 0.185 / 0.267 / 0.352 / 0.335 |
| Cap shares | 0.500 / 0.573 / 0.375 | capped 0.500; uncapped 0.550 noiseless, p95 0.645; attenuated 0.375; a = 1.4 → 0.583 |
| Limits | 4.032 / 4.398 / 7.67 | 4.0317 / 4.3982 / 7.674; closed-loop 4.399 / 4.607 |
| S-N2 | +56–65%, 0.62 / 0.98, ×175 | +55.6–65.3%, 0.625 / 0.976, ×175.4 |

All differences are inside Monte Carlo noise (400 vs 4000 reps) or come from the different P and τ_c settings shown.

## Appendix: check scripts (fc_n2_r2_check.py, then fc_n2_r2_addendum.py)

```python
"""FC independent check, N2 shortlist ROUND 2 (written before opening n2_calc_r2.py). All synthetic.
Seeds: np.random.SeedSequence(20261128_2).spawn only."""
import numpy as np, sympy as sp, pint
from scipy.signal import lfilter
from scipy.stats import norm
u = pint.UnitRegistry(); Q = u.Quantity; g = Q(9.80665, "m/s^2")
ss = np.random.SeedSequence(202611282)
print("="*72); print("A. S-N2 corrected numbers")
T_cup = (Q(0.5,"kg")*g*Q(0.3507,"m")).to("N*m")
BM=Q(73.0,"kg"); Lfa=Q(0.2689,"m"); Lh=Q(0.0862,"m")
dl = (0.0162*BM*g*0.4574*Lfa + 0.0061*BM*g*(Lfa+0.79*Lh)).to("N*m")
w70 = (0.022*Q(70,"kg")*g*0.682*Q(0.146*1.75,"m")).to("N*m"); w80=(0.022*Q(80,"kg")*g*0.682*Q(0.146*1.80,"m")).to("N*m")
for lab,b in [("Winter 80kg",w80),("de Leva 73kg",dl),("Winter 70kg",w70)]:
    print(f"cup {T_cup:.3f~P} / {lab} {b:.3f~P} = +{100*(T_cup/b).m:.1f}%")
def norm_loop(TL, s, k=1.0, tref=5.0, alpha=0.05, n=400, floor=0.02, gcap=None):
    r = 5.0
    for i in range(n):
        gn = tref/r
        if gcap is not None: gn = min(gn, gcap)
        th = TL/(1+k*gn*s); e = s*th + floor
        if TL - k*gn*e < 0: th=0.0; e=floor
        ta = k*gn*e; r = (1-alpha)*r + alpha*e
    return th, ta, ta/TL, gn
for lab,TL,s in [("s=0.5",10,.5),("lead-off s=0.001",10,.001),("TL 8",8,1),("TL 5",5,1)]:
    th,ta,sh,gn = norm_loop(TL,s); thc,tac,shc,gnc = norm_loop(TL,s,gcap=1.0)
    print(f"{lab:18s} uncapped share {sh:.3f} gain {gn:7.2f} | anchor-capped(g<=1) share {shc:.3f} gain {gnc:.2f}")

print("="*72); print("B. Slope scaling P=p*beta, two-level, baseline ratio (sympy)")
kap,P,TL,b,s,d,a,k = sp.symbols('kappa P tau_L b s d a k', positive=True)
m = sp.diff(P*sp.log(TL/(1+kap*(1+d))) + sp.log(s), d).subs(d,0); m = sp.simplify(m)
print("power-law slope m =", m, "| has TL?", m.has(TL), "has s?", m.has(s))
kh = sp.simplify(-m.subs(P,1)/(1+m.subs(P,1)))  # naive inversion assuming P=1
khP = sp.simplify((-m/(1+m)))
for Pv in [0.8, 1.5]:
    print(f"  P={Pv}: kappa_read at true 1 = {float(khP.subs({P:Pv,kap:1})):.4f}")
# offset b with power law: e = s*(tau_h^P' ... ) use linear+offset form general: e = s*(tau_h^p + b)
p_ = sp.symbols('p', positive=True)
th = TL/(1+kap*(1+d))
mb = sp.simplify(sp.diff(sp.log(s*(th**p_ + b)), d).subs(d,0))
q_light = sp.simplify(mb.subs(TL, TL/2)/mb)
print("offset b: q(half load) =", q_light, "-> =1 only if b=0")
for bv in [0.05, 0.1, 0.2]:
    print(f"  p=1, b={bv}*tau_h(base) (tau_L=10,kappa=1 so tau_h=5): q_half = {float(q_light.subs({p_:1, b:bv*5, TL:10, kap:1})):.3f}")
# polynomial EMG e = s*(tau + c*tau^2): local elasticity changes with load
c = sp.symbols('c', positive=True)
mp = sp.simplify(sp.diff(sp.log(s*(th + c*th**2)), d).subs(d,0))
qp = sp.simplify(mp.subs(TL, TL/2)/mp)
for x in [0.25, 0.5, 1.0]:   # x = c*tau_h at baseline
    print(f"  quadratic EMG, c*tau_h={x}: q_half = {float(qp.subs({kap:1, TL:10, c:x/5})):.3f}")
# expected q values
qa = (0.6/1.6)/(1/2); print(f"q(a=0.6)={qa:.4f}; q(beta=0.9)=0.9; q(lighter, pure power law, b=0)=1")

print("="*72); print("C. Joint-basis limits")
need=Q(4.838,"N*m"); slip_min=Q(5.148,"N*m"); khi=1.5862
for dl_ in [0.2, 0.1]:
    print(f"delta {dl_}: assist_max = {(need/(1+dl_)):.4f~P}")
print(f"need x k_hi = {(need*khi):.3f~P} (< 8 N.m felt: {(need*khi).m<8}); slip_min x k_hi = {(slip_min*khi):.3f~P}; 8/k_hi = {8/khi:.3f} N.m joint")
for A in [4.032, 4.398]:
    for dl_ in [0.2,0.1]:
        # closed loop: kappa=1 -> TL = 2A ; assist(d)=kappa(1+d)TL/(1+kappa(1+d))
        TLv=2*A; pk=(1+dl_)*TLv/(2+dl_)
        print(f"  assist {A}, delta {dl_}: open-loop peak {(1+dl_)*A:.3f}, closed-loop peak {pk:.3f} N.m joint")
Asym, dsym = sp.symbols('A delta', positive=True)
print("depth formula from (1+delta)A = 4.838:", sp.solve(sp.Eq((1+dsym)*Asym, 4.838), dsym))
print("Geometry-sensitivity forward-min (RevU l.207) 4.774 / 4.571 N.m < 4.838 -> bound not below slip there")
print(f"EMG ripple on assist, CV 0.15: 4.838*(1+0.15) = {4.838*1.15:.3f} N.m (> 5.148 slip min at ~{(5.148/4.838-1)/0.15:.2f} sigma)")

print("="*72); print("D. Monte Carlo: slope, two-level, q gate (fs 10 Hz, CV 0.15, OU tau_c)")
fs=10.0; f=0.3
def slopes(kappa, Pv, T, delta, tau_c, cv, nrep, rng):
    n=int(T*fs); t=np.arange(n)/fs; dsig=delta*np.sin(2*np.pi*f*t)
    sig = Pv*(-np.log(1+kappa*(1+dsig)))
    sigma=np.sqrt(np.log(1+cv**2)); w=rng.standard_normal((nrep,n))
    if tau_c>0:
        phi=np.exp(-1/(fs*tau_c)); noise=lfilter([np.sqrt(1-phi**2)*sigma],[1,-phi],w,axis=1)
        noise += (sigma - np.sqrt(1-phi**2)*sigma)*0  # stationary approx after burn-in
        # burn-in fix: start state
        noise = noise + (phi**np.arange(n))[None,:]*sigma*rng.standard_normal((nrep,1))
    else: noise=sigma*w
    y=sig[None,:]+noise; y=y-y.mean(1,keepdims=True)
    return (y@dsig)/(dsig@dsig)
def kread(mv): return -mv/(1+mv)
rng=lambda: np.random.default_rng(ss.spawn(1)[0])
N=4000
print("single level, P read (240 s, d .2, white):")
for Pv in [0.8,1.5]:
    mm=slopes(1.0,Pv,240,.2,0,.15,N,rng()); print(f"  P={Pv}: median kappa_read {np.median(kread(mm)):.3f}")
print("two-level estimator (assumed levels k1=1.0, k2=0.5; a from slope ratio), d .2, white, threshold a<0.8:")
def two_level(a_true, Pv, T, tau_c=0, nrep=N):
    m1=slopes(1.0*a_true,Pv,T,.2,tau_c,.15,nrep,rng()); m2=slopes(0.5*a_true,Pv,T,.2,tau_c,.15,nrep,rng())
    r=m1/m2; k1,k2=1.0,0.5
    return (k1/k2 - r)/(k1*(r-1))
for T in [240, 960, 1920]:
    for Pv in [0.8,1.0,1.5]:
        e1=two_level(1.0,Pv,T); e6=two_level(0.6,Pv,T)
        print(f"  T/level {T/60:4.0f} min P={Pv}: median a(1.0) {np.median(e1):.3f} a(0.6) {np.median(e6):.3f}  FA {np.mean(e1<0.8):.3f} miss {np.mean(e6>=0.8):.3f}")
print("q gate, threshold 0.85, 240 s holds, d .2, CV .15, baseline P=1 (and P=0.5):")
res={}
for Pb in [1.0, 0.5]:
  for tc in [0,0.1,0.3,1.0]:
    mb=slopes(1.0,Pb,240,.2,tc,.15,N,rng())
    q1=slopes(1.0,Pb,240,.2,tc,.15,N,rng())/mb          # lighter task / no change (load cancels)
    q6=slopes(0.6,Pb,240,.2,tc,.15,N,rng())/mb          # attenuation a=0.6
    qb=slopes(1.0,0.9*Pb,240,.2,tc,.15,N,rng())/mb      # beta drop to 0.9
    qr=slopes(1.0,Pb,240,.2,tc,.15,N,rng())/mb          # repeated baseline
    fa=np.mean(q1<0.85); miss=np.mean(q6>=0.85); bmis=np.mean(qb<0.85)
    k1=np.mean(np.abs(q1-1)>0.10); k2=np.mean(q6>=0.85); k3=np.mean(np.abs(qr-1)>0.10)
    kill_any=np.mean((np.abs(q1-1)>0.10)|(q6>=0.85)|(np.abs(qr-1)>0.10))
    res[(Pb,tc)]=(fa,miss,bmis,k1,k2,k3,kill_any,np.std(q1))
    print(f"  P={Pb} tau_c={tc:3.1f}: FA {fa:.3f} miss {miss:.3f} beta0.9->att {bmis:.3f} | sd(q) {np.std(q1):.3f} | kill-test false kills: half-load {k1:.3f} a0.6 {k2:.3f} drift {k3:.3f} ANY {kill_any:.3f}")
print("Kill test power against a broken idea (true q_half = 0.90, e.g. quadratic EMG): P(pass |q-1|<=0.10):")
for tc in [0,0.3,1.0]:
    mb=slopes(1.0,1.0,240,.2,tc,.15,N,rng()); qh=slopes(1.0,0.9,240,.2,tc,.15,N,rng())/mb
    print(f"  tau_c {tc}: P(pass) {np.mean(np.abs(qh-1)<=0.10):.3f}")
print("q gate at delta 0.1 (operating point 4.03-4.40 N.m), tau_c 0 / 0.3:")
for tc in [0,0.3]:
    mb=slopes(1.0,1.0,240,.1,tc,.15,N,rng()); q1=slopes(1.0,1.0,240,.1,tc,.15,N,rng())/mb; q6=slopes(0.6,1.0,240,.1,tc,.15,N,rng())/mb
    print(f"  tau_c {tc}: FA {np.mean(q1<0.85):.3f} miss {np.mean(q6>=0.85):.3f}")
print("Analytic check (white): sd(m)=sigma/(delta*sqrt(n/2)) =", np.sqrt(np.log(1.0225))/(0.2*np.sqrt(2400/2)))

print("="*72); print("E. Anchor cap vs beta=0.9 misread (my interpretation: gain set to 1/a_est from q, a_est from q*0.5=a/(1+a))")
mb=slopes(1.0,1.0,240,.2,0.3,.15,N,rng()); qb=slopes(1.0,0.9,240,.2,0.3,.15,N,rng())/mb
x=np.clip(qb*0.5,1e-3,0.999); a_est=x/(1-x); gain=1/a_est
sh_nocap=gain/(1+gain); sh_cap=np.minimum(gain,1.0)/(1+np.minimum(gain,1.0))
print(f"  noiseless: q 0.9 -> a_est {0.45/0.55:.3f} -> gain {0.55/0.45:.3f} -> share {(0.55/0.45)/(1+0.55/0.45):.3f}")
print(f"  MC tau_c .3: uncapped share median {np.median(sh_nocap):.3f} p95 {np.percentile(sh_nocap,95):.3f} max {sh_nocap.max():.3f}; capped max {sh_cap.max():.3f}")
print(f"  true attenuation a=0.6 with cap g<=1: share {0.6/1.6:.3f}")
```

```python
"""Addendum (after diff): upward scale error a=1.4 vs anchor cap and q gate. SeedSequence.spawn only."""
import numpy as np, importlib.util
spec=importlib.util.spec_from_file_location("m","fc_n2_r2_check.py")
src=open("fc_n2_r2_check.py").read().split('print("="*72); print("D.')[1]
exec_ns={}
exec('import numpy as np\nfrom scipy.signal import lfilter\nss=np.random.SeedSequence(2026112803)\nprint("D.'+src.split('print("q gate, threshold')[0].split('N=4000')[0], exec_ns)
slopes=exec_ns['slopes']; ss=np.random.SeedSequence(2026112803)
for a in [1.2,1.4]:
    q=(a/(1+a))/0.5; print(f"a={a}: kappa at anchor gain {a}, share {a/(1+a):.3f} (cap g<=1 does not bound kappa); exact q={q:.3f}")
    for tc in [0,0.3]:
        mb=slopes(1.0,1.0,240,.2,tc,.15,4000,np.random.default_rng(ss.spawn(1)[0])); qn=slopes(a,1.0,240,.2,tc,.15,4000,np.random.default_rng(ss.spawn(1)[0]))/mb
        print(f"   tau_c {tc}: P(q within 1+-0.15, i.e. read as 'task change'/no action) {np.mean(np.abs(qn-1)<=0.15):.3f}; P(q<0.85) {np.mean(qn<0.85):.3f}")
```
