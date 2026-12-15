# S-N5 Fitting-trial protocol Rev A — Fact Check, round 1 of 3 (Hardware Engineer)
Checked 2026-11-29 (KST) · Fact Checker Bot · src: /workspace/exo SN5_FittingTrial_Protocol_RevA.md (sha256 b2fe07c7…), calc_fittrial_RevA.py, fittrial_RevA_out.json, numcheck_fittrial_RevA.py, plus feas_RevW_quick.py · text-only protocol, no human testing · method: independent script first, then HE scripts unmodified in scratch, then diff · I check only; I fixed or edited nothing.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §3d | One-sided 95 % χ² bound: df 65, χ²lo 47.450, factor 1.1704, s_crit 5.981 mm; N_min 13; power and P(pass) tables; P = 50 % at 6.01 mm; 3.8e-07 at 10 mm; UB 11.70 mm | VERIFIED | — | mine: 47.450 / 1.1704 / 5.981; N_min 13 (power 0.8090); P(pass) 0.987 / 0.851 / 0.509 / 0.194 / 0.050 / 0.00152 / 3.81e-07; 6.012; 11.70 | — |
| 2 | §0, §3h | Sensitivity rows (conf 0.90/0.99, power 0.7/0.9, σ 3/5/6/7, limit 5/10, repeats 2/4/5) | VERIFIED | — | mine: N_min 10/21, 11/17, 7/32/137; s_crit 6.193/5.589, 6.300 (N 138), 4.288 (N 69), 8.544, 5.745/6.120/6.214; power 0.9871/0.5088/0.7952 | — |
| 3 | R-T1, A-T4 | 66 events from 22 subjects × 3 repeats are treated as independent (df = 65) | WRONG | major | Repeats are nested in subjects (and done by one operator who has palpated that elbow before). The effective df lies between 21 and 65, depending on the intraclass correlation (ICC). Monte Carlo at true total SD 7.0 mm under HE's rule: pass rate 0.0505 / 0.064 / 0.101 / 0.160 / 0.197 / 0.221 at ICC 0 / 0.25 / 0.5 / 0.75 / 0.9 / 1.0, against nominal 0.05 (up to 4.4×). HE flags this as "not computed" | Variance-components analysis (between-subject plus within-subject); conservative df = 21 gives s_crit 5.201 mm |
| 4 | A-T15, §5.3 | δs from a single operator at a single site stands for "the fitting procedure" | MISLEADING | major | δs at fitting is a property of fitters × subjects. [Brinckmann 2007](https://doi.org/10.1080/03093640600982354): the palpated-centre SD of 1.0 cm came from 4 CPOs × 5 trials on one subject (intra-observer range 0.3–1.2 cm), so between-operator variance is large. The plan does not sample it at all | ≥ 2–3 operators with operator as a variance component, or restrict the claim to "this operator" |
| 5 | A-T14, §6.1 | δs event = mean signed s error over the 14 angles | MISLEADING | major | A centre error is fixed in the upper-arm frame and projects onto the rail by angle. With an isotropic error of unit SD per axis, the event-mean SD is 0.774, while the RMS of the worst-angle \|projection\| is 1.394 (1.80× the event SD). An observed event SD of 5.981 mm therefore corresponds to a worst-angle RMS of about 10.8 mm. Rev V's band works per angle (k_m(θ) ≥ 1.045 at every angle) | Test the per-angle (worst-angle) error, or justify the averaging |
| 6 | R-T1, §1 | Pass rule SD < 7.0 mm | MISLEADING | major | The 7.0 mm in FC Rev V #28 is a worst-case bound on δs (k_acc,lo 1.0852), not an SD. Read as an SD, it is ±11.5 mm one-sided at 95 % (band 0.1305) or ±13.7 mm two-sided (0.1528). HE notes the ±13.7 mm | A worst-case 7.0 mm corresponds to an SD of about 4.26 mm (one-sided 95 %) |
| 7 | §2, MV1, MV5 | Reference (functional axis from skin-marker motion capture) gives the true centre within 2.33 mm (δs) and 1.02 mm (drift), including under load | UNVERIFIABLE | major | No method is shown to meet this. Upper-arm skin-marker soft-tissue artefact is large: [Cutti 2005](https://doi.org/10.1016/j.gaitpost.2004.04.001) measured it at 20–48 % of humeral axial rotation. Brinckmann's ~2 cm shift comes from the humerus moving inside the soft tissue, the same tissue the markers sit on. [Stokdijk 2000](https://doi.org/10.1016/S0021-9290(00)00079-8) (functional elbow axis, EM tracking) reports position-vector reliability lower than orientation, with no mm accuracy. A ground truth with < ±1 mm exists ([biplane X-ray model-based tracking, J Biomech Eng 2012](https://doi.org/10.1115/1.4007951)), but it uses ionising radiation. Without a validated reference, δs and drift cannot be measured | — |
| 8 | §3e, A-T5 | Success-run: 90/90 needs 22 subjects, 95/95 needs 59 | VERIFIED | — | ln(0.1)/ln(0.9) = 21.85 → 22; ln(0.05)/ln(0.95) = 58.40 → 59. Note: P(0 exceedances in 22 \| true fraction 0.90) = 0.098 and \| 0.95 = 0.32, so this is a pilot only (HE says so) | — |
| 9 | R-T2, §3c | Drift limit 0.0471 → 4.669 mm along the rail at d 99.12; 8.626 mm at d 183.14; 3.067 mm worst direction at d 105.60, k 1.2769; 0.0446 → 4.42 mm | VERIFIED | — | mine: 4.669 / 8.626 / 3.067 (same point) / 4.421. 0.0471 = 0.0378 + 0.0093 per FC Rev V #21 | — |
| 10 | A-T12, §3b–3c | Worst-direction screen Δk ≤ r·√(1+k²)/d treats Δs and Δd as orthogonal coordinates of a centre shift | MISLEADING | minor | In the Rev V model, Δd is tied to the perpendicular shift (∂k/∂e_x = 1/d, ∂k/∂e_y = −e_x(hB−e_y)/d³). The physical worst \|∇k\| is 0.01020/mm, giving a limit of 4.619 mm (7.622 mm in the fitted region k ≥ 1, e ≤ 31.85). The 3.067 mm screen is conservative but has no physical basis; it drives the 0.307 / 1.02 mm requirements. The per-sample Δk formula in §6 is consistent | Physical limit 4.62 mm (whole disc) |
| 11 | §3f, §4 | Drift under 2.419 / 4.838 N·m can be resolved: position resolution ≤ 0.307 mm, reference ≤ 1.02 mm | UNVERIFIABLE | major | The arithmetic is right (3.067/10, 3.067/3). The only instrument is "optical motion capture, UNVERIFIED". No uncertainty budget covers the loaded state (soft-tissue artefact, cuff compliance, marker occlusion) | — |
| 12 | §1, §3c, risk 1 | Conflict: δs 7.0 mm → Δk 0.0706 > 0.0471; band covers δs ≤ 3.245 mm; band 0.0850 for δs alone, 0.1321 with drift | VERIFIED | — | mine: 0.0706 / 3.245 / 0.0850 / 0.1321. The linear stack matches Rev V's worst-case method; RSS would give 0.0984 (information only; not valid for a safety bound). The conflict is real, and larger under the SD reading (#6): 0.1305 / 0.1528 | — |
| 13 | §3d, §3h, risks 2–3 | Can the protocol pass, given Brinckmann? | VERIFIED | — | δs: P(pass \| SD 10 mm) = 3.8e-07. Drift: a ~2 cm device-relative centre shift under biceps/triceps activation (Brinckmann 2007) gives Δk 0.109–0.20 (along the rail, d 183–99), 2.3–4.3× the 0.0471 limit, so the drift rule fails by construction if the finding transfers. HE discloses both. Expected outcome: FAIL on both criteria | — |
| 14 | §3b | "FC's lower figure (0.057) is not reproduced; its basis is not known" | MISLEADING | minor | The basis was stated in FC Rev V r1 top-3 #2: a 10 mm shift at d 175 mm = 0.0571 (and 20 mm at d 99 = 0.20). d 175 is inside the model range | 10 mm / 175 mm = 0.0571 |
| 15 | §3a | Geometry grid k 0.4138–1.5862, d 99.12–183.14; s/d at the lever ends 67.68/163.56 and 259.44/163.56 | VERIFIED | — | mine, same values | — |
| 16 | §3a | "Nominal 1.266" | MISLEADING | minor | Carried from FC Rev V #35: calc_SN5 L16 defines 1.266 as the Rev C k_hi_pass reference, not a nominal fitted lever | "Rev C reference 1.266" |
| 17 | §3g, A-T9/A-T10, R-T4 | Loads 2.419 / 4.838 N·m arm; tolerance 0.242; top + tolerance 5.080 (63.5 % of cap); warning 6.40; cap/need 1.6536; load table | VERIFIED | — | mine, all values | — |
| 18 | §3g, §2 | Consistency with the limiter/slip band and the full lever range | VERIFIED | — | The fixture has no limiter, and the trial applies only voluntary arm torque, so 5.148 N·m and the slip band do not enter. Joint-side references 11.693 / 3.050 are correct (4.838/k). Device torque at k 0.4138–1.5862 is not tested (stated) | — |
| 19 | §5.2 step 4, §4 MVC row, §4 torque stop, §7 | Maximal contraction (MVC) per angle and direction on "the same reaction axis", which carries a mechanical stop that "prevents any arm-side torque above 8 N·m" and a release-type e-stop; warning 6.40 stops the block | UNSAFE-INFEASIBLE | critical | Healthy adult isometric elbow MVC far exceeds 8 N·m ([Askew 1987](https://doi.org/10.1097/00003086-198709000-00035), as tabulated in [Shoulder Elbow 2018 SR](https://pmc.ncbi.nlm.nih.gov/articles/PMC5960876/)): female flexion 33.0 ± 7.8, extension 20.6 ± 6.0; male 71.1 ± 15.1 / 41.3 ± 10.7 N·m. P(MVC < 8) ≤ 1.8 % in every group. So every MVC trial is driven into the 8 N·m stop and abort. Either the MVC cannot be measured (step unexecutable), or a slip/release element yields under maximal effort. The forearm then accelerates at about (MVC − 8)/J ≈ 300–800 rad/s² (J ≈ 0.077 kg·m², indicative) before the subject reacts: a foreseeable injury mechanism. Not analysed | — |
| 20 | §4, §7 E-stop and stop | Either e-stop "releases the reaction load path" during a hold | UNVERIFIABLE | major | A sudden release during an isometric hold frees the limb at the held torque: about 63 rad/s² at 4.838 N·m, about 6 rad/s after 0.1 s (indicative J). There is no end-of-travel limit, padding or release-rate spec. Hazard not analysed | — |
| 21 | §7, A-T15, MV9 | Ethics, consent, screening and supervision are covered | UNVERIFIABLE | major | §7 is generic. Missing: a responsible qualified investigator and institution; jurisdiction (Korea: [Bioethics and Safety Act Art. 15](https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1025168733) requires prior institutional IRB review; [Art. 16(2)](https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=900407472) requires a legal representative's written consent for persons lacking capacity); who runs the sessions. The project owner is a high-school student, and the protocol does not say a minor must not run or take part (only "adult volunteers" in A-T15). Insurance/liability and the data-protection specifics are also missing. Maximal-effort testing is screened only in general terms | — |
| 22 | §3g | 112 contractions, 63.5 min, 2 sessions; cohort 2464 contractions, 66 events | VERIFIED | — | 14 × 2 × 2 × 2 = 112; 112 × 34 s = 63.5 min; 22 × 112 = 2464 | — |
| 23 | MV4, §2 fixture | A rigid device-equivalent fixture represents drift with the real cuff | UNVERIFIABLE | major | Drift is the quantity of interest, and it depends on cuff stiffness and strap tension. The fixture's "cuff stiffness within the Rev V cuff spec" refers to a spec that doesn't exist (Rev U/V give only cuff mass and position, no stiffness) | — |
| 24 | R-T3, A-T6 | Bias CI half-width 0.98 mm at σ 4 | VERIFIED | — | t(0.975, 65)·4/√66 = 0.983 | — |
| 25 | feas_RevW_quick | 11.69 N·m at 0.4138 = 2.27× 5.148; 8/1.5862 = 5.04 (10 → 6.30); span 3.83× vs allowed 1.65× (2.07×); arm 18.5 N·m at k_hi | VERIFIED | — | mine: 11.6925 / 2.2714; 5.0434 / 6.3043; 3.8336; 1.6536 / 2.0670; 18.547 | — |
| 26 | Seren note, §8 risk 4 | 0.959–1.586 = 1.6538× vs limit 1.6536× (1.6540 with 1.5862) | VERIFIED | — | mine 1.65381 / 1.65404 vs 1.65356; no margin | — |
| 27 | feas_RevW_quick, HE option 2 | Allowed lever span 1.65× (8 N·m) / 2.07× (10 N·m) for a fixed limiter | MISLEADING | major | Uses the slip minimum at both ends. A fixed limiter must deliver the need at its minimum slip (5.148) but is bounded at k_hi by its maximum slip (5.690, ratio 1.1053). Allowed span 1.496× (8 N·m) or 1.870× (10 N·m); lowest k_lo with k_hi 1.5862 is 1.060 or 0.848. Seren's example 0.959 fails under the 8 N·m basis | 1.496× / 1.870× |
| 28 | §9, reproducibility | Scripts reproduce the md, JSON and manifest | VERIFIED | — | HE calc / render / numcheck / feas run unmodified in scratch: exit 0; md, JSON, manifest and feas JSON byte-identical (sha256); "NUMCHECK PASS … 825 md numeric tokens"; /workspace/exo untouched (sha before = after) | — |

**Overall verdict: FAIL.** 1 critical UNSAFE-INFEASIBLE (#19). 10 major (1 WRONG, 4 MISLEADING, 5 UNVERIFIABLE). 3 minor MISLEADING. 14 VERIFIED. 28 rows.

The arithmetic is clean. Every number in the md that I recomputed matches, and the scripts reproduce byte for byte. The FAIL comes from the procedure. A step in it is unsafe as written, and the δs rule as designed can't measure the quantity Rev V uses. If the cited primary data apply, the trial is expected to fail both criteria (#13). HE disclosed that, and it is not counted against the protocol.

**Top 3 problems**
1. **The MVC step can't be run safely on the specified fixture (critical, #19, #20).** §5.2 step 4 asks for maximal contractions on the same reaction axis that carries the 8 N·m mechanical stop and the release-type e-stops. Healthy adult elbow MVC is 20–71 N·m on average (Askew 1987), and P(MVC < 8 N·m) is ≤ 1.8 % in every group. So every MVC trial runs into the stop. Either the MVC can't be measured, or the stop or slip element lets go under maximal effort. The forearm then accelerates at roughly 300–800 rad/s² before the subject can react. A release during normal holds is about 63 rad/s² at 4.838 N·m. None of this is analysed.
2. **The δs rule doesn't measure what Rev V needs (#3–#7).**
   - It treats 66 nested events as df = 65. At ICC 0.5–1.0, the false-pass rate at a true SD of 7.0 mm is 2.0–4.4× the nominal 5 %.
   - One operator means between-fitter variance is never sampled, and that is where Brinckmann's 1 cm SD comes from.
   - Averaging over the 14 angles shrinks the error: an event SD of 5.981 mm corresponds to a worst-angle RMS of about 10.8 mm.
   - 7.0 mm was a worst-case bound in FC Rev V, not an SD.
   - No ground-truth reference is shown to reach 2.33 mm, or 1.02 mm under load. Upper-arm skin-marker artefact is large (Cutti 2005). Without a validated reference, δs and drift can't be measured.
3. **HE's room post overstates the lever span a fixed limiter allows, which feeds Charlie's pending option 2 (#27).** The quick check uses the slip minimum at both lever ends. With the 5.148–5.690 slip band, the allowed span is 1.496× (8 N·m), not 1.65×, and 1.870× (10 N·m), not 2.07×. With k_hi = 1.5862, the lowest k_lo is 1.060 (8 N·m) or 0.848 (10 N·m). Seren's example k_lo of 0.959 fails on the 8 N·m basis. The basic "infeasible over 0.4138–1.5862" result stands either way (#25).

Also flagged:
- **Conflict.** HE's conflict numbers check out (0.0706 / 3.245 mm / 0.0850 / 0.1321), and the conflict is real. It is larger under the SD reading: 0.1305 one-sided (#12).
- **Drift screen.** The 3.067 mm screen is conservative but has no physical basis; the physical limit is 4.62 mm (#10).
- **Ethics and legal gaps.** §7 doesn't name an investigator, institution or jurisdiction. In Korea, the Bioethics and Safety Act Art. 15 requires prior IRB review, and Art. 16 sets consent rules. The protocol also doesn't say that a minor may not run or take part in the sessions (#21).

**Method and sources.** I copied the sources to src_he/ (sha256 in sha256_src_he.txt). My independent script is fc_fittrial_check.py (pint/numpy/scipy, no HE code imported). It covers the χ² bound, a nested-design Monte Carlo, the angle-averaging Monte Carlo, the success-run rule, the Rev V iface geometry with gradient, the band stack-ups, loads against MVC norms, and the feasibility span. I then ran HE's calc, render, numcheck and feas scripts unmodified in scratch/ through run_redirect.py. Sources:
- Brinckmann et al. 2007, Prosthet Orthot Int 31(1):36–44, https://doi.org/10.1080/03093640600982354
- Cutti et al. 2005, Gait Posture 21:341–349, https://doi.org/10.1016/j.gaitpost.2004.04.001
- Stokdijk et al. 2000, J Biomech 33:1139–1145, https://doi.org/10.1016/S0021-9290(00)00079-8
- Biplane X-ray model-based tracking, J Biomech Eng 2012, https://doi.org/10.1115/1.4007951
- Askew et al. 1987, Clin Orthop 222:261–266, https://doi.org/10.1097/00003086-198709000-00035, values via the Shoulder Elbow 2018 systematic review, https://pmc.ncbi.nlm.nih.gov/articles/PMC5960876/
- Korean Bioethics and Safety Act Art. 15/16 (law.go.kr, links in #21)

The release accelerations are indicative only (J ≈ 0.077 kg·m², Winter fractions, 80 kg). The ICC of real palpation repeats is unknown.

## Appendix: check script (fc_fittrial_check.py; output in fc_fittrial_check_output.txt)
```python
"""FC independent check: S-N5 Fitting-trial protocol Rev A (round 1). Own formulas; no HE code imported.
Inputs: Rev V/Rev U values (L_link 183.142 mm, hB 54 mm, e<=100 mm, d_basis 99.121 mm, GB_samp 0.00932), stated protocol numbers."""
import math
import numpy as np, pint
from scipy import stats
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
P = print
rng = np.random.default_rng(20261129)
L, hB, DB, GS, DD = 183.142, 54.0, 99.12113800799509, 0.009316, 0.5
need, cap, hard = Q(4.838036, "N*m"), Q(8, "N*m"), Q(10, "N*m")

P("== 1. chi-square SD upper bound")
lim, c = 7.0, 0.95
def fac(df): return math.sqrt(df/stats.chi2.ppf(1-c, df))
def scrit(N): return lim/fac(N-1)
def power(N, sig): return stats.chi2.cdf((N-1)*(scrit(N)/sig)**2, N-1)
P("df65 chi2_lo %.3f factor %.4f s_crit %.3f" % (stats.chi2.ppf(0.05, 65), fac(65), scrit(66)))
Nmin = next(N for N in range(3, 500) if power(N, 4.0) >= 0.8); P("N_min(sigma 4, power .8) %d power %.4f" % (Nmin, power(Nmin, 4.0)))
for N in (10, 13, 20, 30, 66, 100): P(" N %d factor %.4f UB@4 %.3f s_crit %.3f power %.4f" % (N, fac(N-1), 4*fac(N-1), scrit(N), power(N, 4.0)))
for sg in (3, 4, 5, 5.5, 6, 6.5, 7, 8, 10): P(" P(pass|sigma %.1f) %.3g" % (sg, power(66, sg)))
P("sigma at P=0.5: %.3f ; UB at obs 10: %.2f ; 1.96*7 = %.2f" % (brentq(lambda s: power(66, s)-0.5, 4, 9), 10*fac(65), 1.96*7))
P("df 21 (ICC->1, 22 subjects) factor %.4f s_crit %.3f ; df 65 s_crit %.3f" % (fac(21), lim/fac(21), scrit(66)))

P("== 1b. nested design (22 subjects x 3 repeats), true total SD 7.0 mm: actual pass rate of HE rule (nominal 0.05)")
def mc(icc, sT=7.0, ns=22, m=3, R=200000):
    sb, sw = sT*math.sqrt(icc), sT*math.sqrt(1-icc)
    b = rng.normal(0, sb, (R, ns, 1)); w = rng.normal(0, sw, (R, ns, m))
    x = (b+w).reshape(R, -1); s = x.std(axis=1, ddof=1)
    return (s <= scrit(ns*m)).mean(), np.sqrt((s**2).mean())
for icc in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0):
    pr, rms = mc(icc); P(" ICC %.2f pass rate %.4f (x%.1f nominal); rms pooled SD %.3f" % (icc, pr, pr/0.05, rms))
P(" single operator: between-operator variance not sampled (A-T15). Brinckmann 2007: SD 1.0 cm = 4 CPOs x 5 trials on ONE subject")

P("== 1c. event = mean of signed s error over 14 angles (A-T14): attenuation vs per-angle error")
th = np.radians([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130])
R = 200000; ex, ey = rng.normal(0, 1, R), rng.normal(0, 1, R)   # isotropic centre error, unit SD per axis, fixed in upper-arm frame
proj = ex[:, None]*np.cos(th)[None, :] + ey[:, None]*np.sin(th)[None, :]   # along-rail component at each flexion angle
P(" SD event-mean %.3f ; RMS of per-angle |proj| max %.3f ; per-angle SD (any one angle) 1.000 ; ratio max/mean-SD %.2f" % (
  proj.mean(1).std(), np.sqrt((np.abs(proj).max(1)**2).mean()), np.sqrt((np.abs(proj).max(1)**2).mean())/proj.mean(1).std()))
P(" -> an observed event-SD of 5.981 mm corresponds to a per-angle worst-case RMS of %.2f mm" % (5.981*np.sqrt((np.abs(proj).max(1)**2).mean())/proj.mean(1).std()))

P("== 2. drift: success-run and limits")
for p_, C in ((0.9, 0.9), (0.95, 0.95)): P(" p %.2f C %.2f n %.2f -> %d" % (p_, C, math.log(1-C)/math.log(p_), math.ceil(math.log(1-C)/math.log(p_))))
for pt in (0.95, 0.90, 0.80): P(" P(0 exceedances in 22 | true in-limit fraction %.2f) = %.4f" % (pt, pt**22))
G = 0.0471
P(" rail-only limit G*d_basis %.3f ; at d 183.14 %.3f ; at 135.24 %.3f ; with 0.0446 %.3f" % (G*DB, G*183.142, G*135.24, 0.0446*DB))
# HE screening: r*sqrt(1+k^2)/d ; physical: grad of k(ex,ey) in iface model
e_ = np.linspace(0, 100, 401)[:, None]; ph = np.radians(np.arange(0, 360, 0.5))[None, :]
EX, EY = e_*np.cos(ph), e_*np.sin(ph); D = np.sqrt(L**2-(hB-EY)**2); K = (EX+D)/D
he = np.sqrt(1+K**2)/D
dkdx = 1/D; dkdy = -EX*(hB-EY)/D**3; phys = np.sqrt(dkdx**2+dkdy**2)
i = np.unravel_index(he.argmax(), he.shape); j = np.unravel_index(phys.argmax(), phys.shape)
P(" HE screening worst sqrt(1+k^2)/d = %.5f /mm at d %.2f k %.4f -> limit %.3f mm" % (he.max(), D[i], K[i], G/he.max()))
P(" physical |grad k| worst = %.5f /mm at d %.2f k %.4f -> limit %.3f mm" % (phys.max(), D[j], K[j], G/phys.max()))
fit = (K >= 1.0) & (e_ <= 31.85)
P(" physical worst in fitted region (k>=1, e<=31.85) %.5f -> limit %.3f mm" % (phys[fit].max(), G/phys[fit].max()))
P(" Brinckmann ~20 mm shift: rail-only dk at d 99.12/183.14 = %.4f/%.4f (both > G); 10 mm at d 175 = %.4f (FC Rev V basis of 0.057)" % (20/DB, 20/183.142, 10/175))
P(" geometry grid: k range %.4f-%.4f d range %.2f-%.2f" % (K.min(), K.max(), D.min(), D.max()))
a = np.unravel_index(K.argmin(), K.shape); b = np.unravel_index(K.argmax(), K.shape)
P(" k_lo point s %.2f d %.2f ; k_hi point s %.2f d %.2f" % (K[a]*D[a], D[a], K[b]*D[b], D[b]))
P(" HE dk_conv 20mm worst-direction at k 1, d 99.12: %.4f ; at d 183.14: %.4f" % (20*math.sqrt(2)/DB, 20*math.sqrt(2)/183.142))

P("== 3. conflict")
P(" 7.0 mm -> dk %.4f ; covered by G %.3f mm ; band for 7.0 %.4f ; +drift linear %.4f ; RSS(7.5/d, drift)+samp %.4f" % (
  7/DB, (G-GS)*DB-DD, (7+DD)/DB+GS, (7+DD)/DB+GS+G, math.hypot((7+DD)/DB, G)+GS))
P(" if 7.0 is an SD: one-sided 95%% bound 1.645*7 = %.2f mm -> band %.4f ; 2-sided %.2f -> band %.4f" % (1.645*7, (1.645*7+DD)/DB+GS, 1.96*7, (1.96*7+DD)/DB+GS))
P(" Rev V FC feasibility threshold delta_s 7.0 mm was a worst-case bound (k_acc,lo 1.0852), not an SD")
P(" Brinckmann SD 10 mm as a worst-case bound (1.645 sigma) %.1f mm -> band %.4f" % (16.45, (16.45+DD)/DB+GS))

P("== 4. loads")
for f in (0.25, 0.5, 1.0, 1.25, 1.5, 1.65, 1.75): P(" %.2f x need = %.3f N*m, %.3f of cap" % (f, f*need.m, f*need.m/8))
P(" tol %.3f ; top+tol %.3f (%.1f%% cap) ; warn %.2f ; cap/need %.4f" % (0.05*need.m, 1.05*need.m, 100*1.05*need.m/8, 0.8*8, 8/need.m))
P(" protocol: 14*2*2*2 = %d contractions, %.1f min, cohort %d" % (112, 112*34/60, 22*112))
P(" resolution: 7/10 %.3f, 3.067/10 %.4f, 7/3 %.3f, 3.067/3 %.3f, torque %.4f" % (0.7, 0.3067, 7/3, 3.067/3, 0.0242))
# MVC vs 8 N*m stop: Askew 1987 (via Shoulder Elbow 2018 SR table): female dom flexion 33.0 (7.8), extension 20.6 (6.0) N*m
for nm, mu, sd in (("F flex", 33.0, 7.8), ("F ext", 20.6, 6.0), ("M flex", 71.1, 15.1), ("M ext", 41.3, 10.7)):
    P(" MVC %s mean %.1f SD %.1f -> P(MVC < 8 N*m) normal approx %.4f ; P(MVC<6.4) %.4f" % (nm, mu, sd, stats.norm.cdf((8-mu)/sd), stats.norm.cdf((6.4-mu)/sd)))
# sudden release indicative: forearm+hand of 80 kg male (Winter: 0.022 M, COM ~0.68 L_fa from elbow incl hand, L_fa 0.269)
m = 0.022*80; r = 0.682*0.269; J = m*r**2*1.3
P(" indicative release: J ~%.3f kg m^2 ; alpha at 4.838 N*m %.0f rad/s^2 ; omega after 0.1 s %.1f rad/s" % (J, need.m/J, need.m/J*0.1))

P("== 5. feasibility quick check")
klo, khi, sl = 0.4137713, 1.5862287, 5.147730
P(" joint need klo %.4f (%.4f x limiter) khi %.4f" % (need.m/klo, need.m/klo/sl, need.m/khi))
P(" 8/khi %.4f 10/khi %.4f span %.4f allowed %.4f / %.4f" % (8/khi, 10/khi, khi/klo, 8/need.m, 10/need.m))
P(" 1.586/0.959 %.5f ; 1.5862/0.959 %.5f vs %.5f ; arm at khi if L=need/klo %.3f" % (1.586/0.959, khi/0.959, 8/need.m, need.m/klo*khi))
P(" with slip band hi/lo %.4f: allowed span 8: %.4f, 10: %.4f" % (5.689596/sl, 8/need.m/(5.689596/sl), 10/need.m/(5.689596/sl)))

P("== 6. md sweep rows re-derived")
def sc(N, lim_=7.0, c_=0.95): return lim_/math.sqrt((N-1)/stats.chi2.ppf(1-c_, N-1))
def pw(N, sig, lim_=7.0, c_=0.95): return stats.chi2.cdf((N-1)*(sc(N, lim_, c_)/sig)**2, N-1)
def nmin(sig=4.0, lim_=7.0, c_=0.95, pwr=0.8):
    for N in range(3, 5000):
        if pw(N, sig, lim_, c_) >= pwr: return N
for cc in (0.90, 0.99): P(" conf %.2f N_min %d s_crit(66) %.3f" % (cc, nmin(c_=cc), sc(66, c_=cc)))
for pp in (0.7, 0.9): P(" power %.1f N_min %d" % (pp, nmin(pwr=pp)))
for sg in (3.0, 5.0, 6.0): P(" sigma %.1f N_min %s power(66) %.4f" % (sg, nmin(sig=sg), pw(66, sg)))
P(" sigma 6: s_crit(138) %.3f ; limit 5: N_min %d power(66) %.4f s_crit(69) %.3f s_crit(66) %.3f ; limit 10: N_min %d s_crit(66) %.3f" % (
  sc(138), nmin(lim_=5.0), pw(66, 4.0, 5.0), sc(69, 5.0), sc(66, 5.0), nmin(lim_=10.0), sc(66, 10.0)))
for n in (44, 88, 110): P(" events %d s_crit %.3f" % (n, sc(n)))
P(" bias CI half-width at sigma 4, N 66: %.3f mm" % (stats.t.ppf(0.975, 65)*4/math.sqrt(66)))
```
