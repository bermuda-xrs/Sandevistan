# S-N5 Bench C rules Rev V — Fact Check, round 1 of 3 (Hardware Engineer)
Checked 2026-11-28 (KST) · Fact Checker Bot · src: /workspace/exo Rev V files (sha256 in /workspace/fc_check/sn5_revV_r1/sha256_src_he.txt; md 793c1b1a…) · scope: need-basis fix, fitting rule (option 1, lever ≥ 1 over 5–130°), lever-measurement procedure · method: independent script first, then HE scripts unmodified in scratch, then diff · I check only; I fixed or edited nothing.

**Overall verdict: PASS WITH UNVERIFIED ITEMS.** 0 critical; 10 major (9 UNVERIFIABLE, 1 MISLEADING); 4 minor (2 WRONG, 2 MISLEADING); 23 VERIFIED. 37 rows.

Every Rev V number I recomputed matches. The open problem is the measurement and in-use basis that the fitting rule depends on, not the arithmetic. I classed fitting-rule feasibility (#28) as UNVERIFIABLE, not UNSAFE-INFEASIBLE. It is infeasible only if δs > 7.0 mm, δs is unmeasured, and the fail action is "do not fit", so there is no safety hazard. If δs is shown to be > 7.0 mm, #28 becomes UNSAFE-INFEASIBLE (critical) and the verdict becomes FAIL.

**Top 3 problems**
1. **The measurement basis does not hold up.** δs ±3.0 mm (A-V2) has no source, and a primary source contradicts it. Brinckmann et al. 2007 (Prosthet Orthot Int 31(1):36–44, doi:10.1080/03093640600982354) found that palpating the elbow centre of rotation has an SD of 1.0 cm (4 CPOs × 5 trials). The fitting window depends entirely on δs. Inside the 31.8 mm no-stop envelope, the sector closes when δs > 7.0 mm (k_acc,lo 1.085). At δs = 10 mm the minimum offset is e ≥ 43 mm (outside the envelope, contrary to Rev U L223). At δs = 20 mm no offset direction works at all. Open risk 2 describes the 10 mm case only as "threshold 1.116 / nominal fit fails above 24.9 mm". It does not say the window closes.
2. **The lever drifts in use, and this is not computed.** Brinckmann 2007: "activation of the biceps or triceps shifts that centre by around 2 cm, due to a displacement of the humerus within the orthotic component on the upper arm." An along-rail shift of 10–20 mm changes k by 0.057–0.114 at d 175 mm and 0.10–0.20 at d 99 mm. The guard band is 0.0446. Assist is applied exactly while the muscles are active, so a fit that passes F1 relaxed (true k ≥ 1) can fall below 1, and below the 0.9398 limiter-vs-need lever, during use. F5 repeats the check only at donning. Also unspecified: who measures, with which instrument, and the basis for the uncertainty.
3. **The k = 1 pass rides on a 0.28 % probe margin.** The margin is 0.0146 N·m at k = 1 (min lever 0.9972). It flips at a > 1.411 (a ≤ 1.4 is unsourced), at 1× load > 4.827 N·m, and at body mass > 82.65 kg. The 1× load from de Leva (1996) plus the cup that I computed in FC defk r1 (4.828 N·m) already flips it: peak 5.1491 against 5.1477 N·m, min lever 1.0003. The consequence is that the firmware clips assist (no slip, so not a safety issue). The controller-frame item (default-k r2 #16, A-V8) is still UNVERIFIED.

**Verdict table** (k = lever s/d; joint = arm/k; "mine" = fc_sn5_revV_check.py output)

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | Change log 1, §3a | Need 4.838 N·m is arm side; joint need = 4.838/k | VERIFIED | — | calc_SN5 l.141; FC defk r2 #1 | — |
| 2 | §3a | k 1/1.266/1.5862: need 4.838/3.822/3.050; limiter margin 0.310/1.326/2.098; clamp margin 1.466/2.483/3.254; arm 5.148/6.517/8.165 and 6.304/7.981/10.000 | VERIFIED | — | mine: 0.3097/1.3262/2.0977; 1.4662/2.4827/3.2542 | — |
| 3 | §3a | Min lever: limiter 0.9398, clamp 0.7674; no fail over the 1001-point grid from 1 to 1.5862; clamp arm torque = 10 at k_hi; arm slip > 8 above k 1.5541 | VERIFIED | — | mine: grid min margins 0.3097/1.4662; 8/5.1477 = 1.5541 | — |
| 4 | §3b | k 0.51 + probe, all 16 cases; worst N3 high 2× a 1.4 frac: 5.133/4.055/3.236 N·m, margin 0.0146 | VERIFIED | — | mine: 5.1331/4.055/3.236, margin 0.0146; all 16 rows match | — |
| 5 | §3b | Worst-case min lever 0.997 (< 1), closing the r2 "≥ 0.979/0.997" finding | VERIFIED | — | mine 0.9972 (pkg 0.9793). The fitting rule's true k ≥ 1 sits only 0.3 % above it | — |
| 6 | §3b, §3i, r2 open item | The k = 1 pass is robust enough (r2: 0.3 % pick margin) | UNVERIFIABLE | major | Margin 0.28 %. Flips at a 1.411 (unsourced), 1× load 4.827. de Leva + cup 1× load 4.828 (FC defk r1) gives peak 5.1491 > 5.1477, min lever 1.0003. Consequence: firmware clip, not slip | Pass at k = 1 not demonstrated for de Leva anthropometry or a > 1.411 |
| 7 | §3i | Flips: a > 1.411; load > 2.006×; probe > 0.2026; 1× load > 4.827; body mass > 82.65 kg; fixed probe > 1.138; need +6.4 %; slip −6.0 %; listed min levers | VERIFIED | — | mine: 1.4110, 2.0057, 0.2026, 4.8267, 82.652 kg, 1.1378, +6.40 %, −6.02 %; 1.0224/1.1294/1.2465/1.0517/1.0573/1.0338/1.0443 | — |
| 8 | §3c | s_min: Rev U 134.3/141.3; conservative 106.1/111.6 and 84.6/89.1; self-consistent 84.6/89.1 (k cancels) | VERIFIED | — | mine: 134.26/141.33, 106.05/111.63, 84.64/89.10. Self-consistent derivation: rail force = (N/k)·spread/(s/k) | — |
| 9 | §3c | 141.3 mm stop at 0.0 mm margin; tolerance flips 0.95 (conservative) / 0.599 (self-consistent); 142.8 mm at 0.94 | VERIFIED | — | mine: margin −0.0000 mm; 0.9500/0.5989; 142.83/90.05. The stop has no margin on the conservative model | — |
| 10 | §3d | L184–186 handled (k = 1 is the worst case; stop unchanged) | VERIFIED | — | #8, #9 | — |
| 11 | §3d | L206 limiter vs need +6.4/+34.7/+68.8 %, min lever 0.9398 | VERIFIED | — | mine | — |
| 12 | §3d, §8 risk 5 | L207 L_link −5 %: fails for k from 1 to 1.0135/1.0584; held by L_link ≥ 183.1 mm | VERIFIED | — | 4.838/4.7738 = 1.0135, /4.5712 = 1.0584; margins −1.3/+24.9/+56.5 and −5.5/+19.6/+49.9 %. Coverage is valid only as a one-sided ≥ spec; the CAD is unverified (HE says so) | — |
| 13 | §3d | L208 1.1005/1.3426; L212–216 motor shaft 1.2401, planetary 0.9398, joint 0.8482; L378 short below 1.2379/1.1200 (condition stands) | VERIFIED | — | mine | — |
| 14 | §3d | L241/L254 E no-nuisance margin 1.035/2.052/2.823 | VERIFIED | — | 5.8733 − 4.838/k | — |
| 15 | §3d | L314/L324 seize gate unchanged and conservative by a factor of k | VERIFIED | — | guarantee 4.838 ≥ 4.838/k for k ≥ 1 | — |
| 16 | §3d | L377 clamp margin 1.466/2.483/3.254, min lever 0.7674 | VERIFIED | — | mine | — |
| 17 | §3d | B9 note: 0.5·G = 5.1485 is 0.0008 above the slip minimum 5.1477 | VERIFIED | — | mine 5.14853 − 5.14773 = 0.00080 | — |
| 18 | §3e | GB_wc = 3.5/99.12 = 0.0353 (RSS 0.0307, hi 0.0383); k_m ≥ 1 + (δs+δd)/d_m is exact at k_true = 1; d_basis 99.12 is conservative | VERIFIED | — | mine 0.03531/0.03068/0.03827. Physical d_min = √(183.14² − 154²) = 99.12. At the low edge, d_m ≥ 144.3/1.045 = 138.1 mm, so the GB needed is only 0.0253 | — |
| 19 | §3f | max\|k''\| 1.2482 (0.1800 at 31.8 mm); GB_samp 0.0093 at 14°; simulated dip 0.0014 | VERIFIED | — | mine 1.2482/0.1800; 0.00932. Dense 0.1° sweep, 60 e × 360 φ: dip 0.00144 (no jitter), 0.00224 (random ±2°), both < 0.0093 | — |
| 20 | §3g, §5 | k_acc 1.0446 → 1.045 and 1.5386 → 1.538; s band 144.3–247.0 mm | VERIFIED | — | mine 1.04463/1.53865; 141.33 + 3 / 250 − 3 | — |
| 21 | §3g | "k_fw = k_m,min − 0.0446 is a guaranteed lower bound on the true lever" | WRONG | minor | Exact stack-up is k_m − (δs + k_m·δd)/(d_m + δd). At admissible d_m 99.12 and k_m 1.538 it needs 0.0378, not 0.0353 (shortfall 0.0025). k_fw ≥ 1 at k_m,min 1.045 still holds; the joint limit is unaffected | GB_tot ≥ 0.0471 (0.0378 + 0.0093) for a bound valid at all k_m |
| 22 | §3g, §8 risk 4 | k_fw used for the frame conversion: share 0.531 (a 1.4), 0.447 (a 1) | VERIFIED | — | mine 0.5311/0.4472 | — |
| 23 | §3g, risk 7 | ±5 % torque: a 5.148 command can give 5.405 N·m; "safe side" | VERIFIED | — | 5.4051 is inside the healthy slip band 5.148–5.690. Rev U L377 drive forward ≤ 5.403; clamp 6.304·k ≤ 10 for k ≤ k_hi. Not UNSAFE against the 10 N·m limit. Repeated limiter slip (wear) is not assessed. Arm 5.405 × 1.538 = 8.31 > 8 (see #24) | — |
| 24 | R-V6, §3a note | Firmware spec is only a joint limit (≤ 5.148); the 8 N·m arm operating limit "is a firmware/controller limit" | MISLEADING | minor | No 8 N·m arm cap is in R-V6/F3. Arm = 5.148 × 1.538 = 7.92 nominal; 8.31 with +5 %; 8.52 at the true upper k (1.538 + 0.038). The 10 N·m hard limit holds | Add an arm ≤ 8 N·m firmware cap, or state that 8 is not enforced |
| 25 | §2 | e = 0 gives k = 1 exactly; half-plane sector 55°; e ≥ 17.5 mm; 27.0° at 31.8 mm; max 43.0° at 67.5; none above 72.5 | VERIFIED | — | Own model (iface geometry, φ grid 0.5°, θ grid 1°): 17.5 / 27.0 / 43.0 @ 67.5 / 72.5; e = 0 gives k ≡ 1. Valid within A-V1 only | — |
| 26 | A-V1, risk 1 | Fixed anatomical hinge, offset rotates 1:1 with the device frame | UNVERIFIABLE | major | Bone level: instant-centre locus 2–3 mm (Fischer; Morrey & Chao 1976, JBJS 58:501; An & Morrey) supports a near-uniaxial hinge. Device relative to bone: Brinckmann 2007, centre shifts about 2 cm with muscle activation, so the model does not hold in use. CAD and a trial are open | — |
| 27 | A-V2/A-V3/A-V5, §4 | δs ±3.0 mm including the anatomical elbow-axis landmark; δd ±0.5; angle ±2° | MISLEADING | major | Unsourced. Brinckmann 2007: palpated-centre SD 1.0 cm, intra-observer range 0.3–1.2 cm. A functional circle-fit method in the same study reached < 0.25 mm digitiser error plus ±1 mm skin transfer, so ±3 mm is plausible only with a functional measurement method, not palpation. No method is specified | Specify the method; until then δs ≈ 10 mm (1 SD palpation) |
| 28 | §2, §8 risk 2 | The fitting rule is feasible (fitting procedure, not a part change) | UNVERIFIABLE | major | mine: the sector at e ≤ 31.8 mm closes for δs > 7.0 mm. δs 5 → 14°; 10 → 0° (needs e ≥ 43 mm, sector ≤ 26°); 20 → no direction. Risk 2 omits that the window closes. INFEASIBLE if δs > 7.0 mm | Feasible only for δs ≤ 7.0 mm (A-V1) |
| 29 | Omission (risk 10 partial) | Lever drift during use, soft-tissue/cuff migration | UNVERIFIABLE | major | Not computed. A 2 cm shift (Brinckmann 2007) gives Δk 0.057–0.20 vs GB_tot 0.0446. F5 runs at donning only; there is no in-use check | — |
| 30 | Omission | Who measures; measurement tools; uncertainty basis | UNVERIFIABLE | major | Not stated in §4/§6. F0 checks the instrument against a gauge artefact but not the anatomical landmark, which dominates δs | — |
| 31 | Omission (risk 10) | Share of the population that can be fitted (sector 27° at ≤ 31.8 mm); population above the 82.65 kg flip | UNVERIFIABLE | major | Not computed (disclosed) | — |
| 32 | §3h | Cross-check: u = 5.12 % (RSS 3.08 %), k_func ≥ 1.051, agreement 8.65 %, F·d_max 3.663 N·m | WRONG | minor | 5.12/3.08/8.65/3.663 reproduce. The threshold 1 + u is first order; a worst-case k_true ≥ 1 needs k_func ≥ 1/(1 − u) = 1.054 (exact product 1.0525). Optional test; F1 governs | 1.054 |
| 33 | default-k r2 #16, A-V8 | Arm-frame controller with lever compensation | UNVERIFIABLE | major | Still UNVERIFIED (carried) | open |
| 34 | default-k r2 #18, R-V6 | Measured-lever source for the firmware limit | UNVERIFIABLE | major | Partly resolved: procedure F1–F3 and the k_m table are defined. The accuracy basis is unsourced (#27), and in-use drift is not covered (#29) | open |
| 35 | default-k r2 carried, §5 | "Lever range 1 to 1.5862; nominal 1.266" | MISLEADING | minor | calc_SN5 L16: 1.266 = "slider free at e=46.3 mm (Rev C k_hi_pass)", not a nominal fitted lever. ("44.9 % of grid" is not repeated in Rev V, so that item is resolved) | "Rev C k_hi_pass reference 1.266" |
| 36 | Firmware/test spec | E sensor ±2 %, drive torque/A ±5 %, limiter slip ±5 %, force gauge ±1 % | UNVERIFIABLE | major | No datasheet or instrument (carried from Rev U, plus A-V6) | open |
| 37 | §9, reproducibility | Scripts reproduce the md and JSON | VERIFIED | — | HE calc/render/numcheck run unmodified in scratch: exit 0; md and JSON byte-identical to src_he (sha256); numcheck "840 body number tokens match … 44 independent re-derivations agree". /workspace/exo untouched (sha before = after) | — |

**Method and sources.** I copied the Rev V files and their inputs into src_he/ and recorded sha256 in sha256_src_he.txt. My independent script is fc_sn5_revV_check.py (pint/numpy/scipy). It uses its own formulas and imports no Rev V code. Inputs come from benchC_rules_out.json and default_k_out.json, and the geometry is re-implemented from the calc_revC.iface definition. I then ran HE's scripts unmodified in scratch/ through run_redirect.py. Primary sources: Brinckmann P. et al., Prosthet Orthot Int 2007;31(1):36–44; Morrey B.F. & Chao E.Y., JBJS Am 1976;58(4):501–508; de Leva P., J Biomech 1996 (FC defk r1). Out of scope for this check: Rev U content carried by reference; whether option 2 is needed.

## Appendix: check script (fc_sn5_revV_check.py; output in fc_sn5_revV_check_output.txt)
```python
"""FC independent check, S-N5 Rev V round 1. Own formulas; inputs from Rev U / default-k Rev B JSON copies in src_he/.
No HE Rev V code imported."""
import json, math
import numpy as np, pint
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
SRC = "/workspace/fc_check/sn5_revV_r1/src_he/"
RU = json.load(open(SRC+"benchC_rules_out.json")); RB = json.load(open(SRC+"default_k_out.json"))
I = RB["inputs"]
def P(*a): print(*a)
N = Q(I["T_need"], "N*m"); TS = Q(I["T_slip_lo"], "N*m"); TC = Q(I["T_clamp"], "N*m")
KHI = I["k_hi"]; P("inputs need %.6f slip %.6f clamp %.6f k_hi %.6f" % (N.m, TS.m, TC.m, KHI))
P("== 3a")
for k in (1.0, 1.266, KHI):
    nj = N/k
    P("k %.4f Nj %.4f lim %.4f (%.1f%%) clamp %.4f (%.1f%%) arm lim %.4f arm cl %.4f (to10 %.4f)" % (
        k, nj.m, (TS-nj).m, 100*(TS/nj-1).m, (TC-nj).m, 100*(TC/nj-1).m, (TS*k).m, (TC*k).m, 10-(TC*k).m))
P("min lever limiter %.4f clamp %.4f ; arm slip>8 above k %.4f" % ((N/TS).m, (N/TC).m, 8/TS.m))
kg = np.linspace(1, KHI, 1001); P("grid min lim margin %.4f clamp %.4f, max clamp arm %.4f" % ((TS.m-N.m/kg).min(), (TC.m-N.m/kg).min(), (TC.m*kg).max()))
P("== 3b probe (k_def 0.51)")
kd = 0.51; slip = TS.m
def sh(a): x = kd*a; return x/(1+x)
def peak(L, a, frac=0.2, fixed=None):
    s = sh(a); ta = s*L; return ta + (fixed if fixed is not None else frac*(L-ta))
Lp, L3 = I["L_ref"], I["L_N3_hi_exact"]
for nm, L1 in (("pkg", Lp), ("N3", L3)):
    for m in (1, 2):
        for a in (1.0, 1.4):
            for pr in ("frac", "fixed"):
                pk = peak(m*L1, a, fixed=0.46 if pr == "fixed" else None)
                P("%s %dx a%.1f %-5s share %.3f arm %.4f joint %.3f/%.3f/%.3f margin %.4f minlev %.4f" % (
                    nm, m, a, pr, sh(a), pk, pk, pk/1.266, pk/KHI, slip-pk, pk/slip))
P("== flips (N3 high 2x a1.4 frac at k=1)")
fa = brentq(lambda a: peak(2*L3, a)-slip, 1, 3); P("a flip %.4f" % fa)
P("load mult flip %.4f" % brentq(lambda m: peak(m*L3, 1.4)-slip, 1, 3))
P("1x load flip %.4f" % brentq(lambda L: peak(2*L, 1.4)-slip, 3, 6))
P("probe frac flip %.4f" % brentq(lambda f: peak(2*L3, 1.4, frac=f)-slip, 0, 1))
P("fixed probe flip %.4f" % brentq(lambda D: peak(2*L3, 1.4, fixed=D)-slip, 0, 3))
L1f = brentq(lambda L: peak(2*L, 1.4)-slip, 3, 6)
P("body mass flip %.3f kg (L = G_fah*m/80 + G_cup)" % (80*(L1f-I["G_cup"])/I["G_fah"]))
for a in (1.5, 2.0): P("a %.1f minlev %.4f" % (a, peak(2*L3, a)/slip))
P("2.5x minlev %.4f ; probe .25 minlev %.4f ; 90kg minlev %.4f" % (peak(2.5*L3, 1.4)/slip, peak(2*L3, 1.4, 0.25)/slip,
  peak(2*(I["G_fah"]*90/80+I["G_cup"]), 1.4)/slip))
P("need +10%% minlev %.4f ; slip -10%% minlev %.4f ; need flip %+.2f%% ; slip flip %+.2f%%" % (1.1*N.m/slip, N.m/(0.9*slip), 100*(slip/N.m-1), 100*(N.m/slip-1)))
LdL = 4.828  # FC r1 de Leva 1996 male + 0.5 kg cup 1x load (defk_r1 fc output)
P("de Leva+cup 1x load 4.828: peak %.4f vs slip %.4f -> minlev %.4f" % (peak(2*LdL, 1.4), slip, peak(2*LdL, 1.4)/slip))
P("== 3c s_min")
sp, F = I["spread"], 70.0
for k in (1, 1.266, KHI):
    c = N.m/k*sp*KHI/F*1000; P("k %.4f cons %.2f /0.95 %.2f ; selfcons %.2f /0.95 %.2f" % (k, c, c/0.95, N.m*sp/F*1000, N.m*sp/F*1000/0.95))
stop = RU["revD"]["stop_mm"]; c1 = N.m*sp*KHI/F*1000
P("stop %.4f; margin cons k1 %.4f mm; over selfcons %.2f; tol flip cons %.4f selfcons %.4f; at .94 %.2f / %.2f" % (
  stop, stop-c1/0.95, stop-N.m*sp/F*1000/0.95, c1/stop, N.m*sp/F*1000/stop, c1/0.94, N.m*sp/F*1000/0.94))
P("== 3d")
for g in RU["revB"]["geom_sens"]:
    if not g["fwd_PASS"]: P("L207 fL %.2f fh %.2f fwd %.4f -> fail k<%.4f; margins k1/1.266/khi %+.1f/%+.1f/%+.1f %%" % (
        g["fL"], g["fh"], g["fwd_min"], N.m/g["fwd_min"], *[100*(g["fwd_min"]/(N.m/k)-1) for k in (1, 1.266, KHI)]))
P("L208 s122 %.4f s100 %.4f" % (N.m/RU["revB"]["cons_s122_fwd_min"], N.m/RU["revB"]["cons_s100_fwd_min"]))
pl = RU["revB"]["placement"]
for kk, v in pl.items(): P("L212 %s Tcl_needed %.4f -> min lever %.4f" % (kk, v["T_cl_needed"], v["T_cl_needed"]/TC.m))
E = RU["revD"]["E"]; P("L241 E margin k1/1.266/khi %.4f %.4f %.4f" % tuple(E["act_min"]-N.m/k for k in (1, 1.266, KHI)))
fw = RU["revF"]["fwd_at_I_from_clamp"]; P("L378 short below k %.4f / %.4f" % (N.m/fw[0], N.m/fw[2]))
G = I["G_design"]; P("B9 0.5G %.5f vs slip %.5f diff %.5f" % (G/2, slip, G/2-slip))
P("== 3e/3f/3g measurement")
ds, dd, db = 3.0, 0.5, RU["revD"]["d_min_all_mm"]
gwc = (ds+dd)/db; grss = math.hypot(ds, dd)/db; ghi = (ds+KHI*dd)/db
P("d_basis %.3f GBwc %.5f rss %.5f GBhi %.5f" % (db, gwc, grss, ghi))
L_ = RB["inputs"]["L_link_mm"]; hB = 54.0
P("L_link %.3f hB %.1f; physical d_min over 100mm disc %.3f" % (L_, hB, math.sqrt(L_**2-(hB+100)**2)))
def kfun(e, psi):
    ey = e*np.sin(psi); d = np.sqrt(L_**2-(hB-ey)**2); s = e*np.cos(psi)+d; return s/d, s, d
# max |k''| analytic-numeric over disc
psi = np.radians(np.arange(0, 360, 0.05))
def kpp_max(emax):
    best = 0
    for e in np.linspace(0, emax, 201):
        k, _, _ = kfun(e, psi); h = psi[1]-psi[0]
        kpp = (np.roll(k, -1)-2*k+np.roll(k, 1))/h**2; best = max(best, np.abs(kpp).max())
    return best
ecap = RU["revD"]["e_cap_no_stop_mm"]
M100, Mcap = kpp_max(100.0), kpp_max(ecap); P("max|k''| e<=100 %.4f ; e<=%.2f %.4f" % (M100, ecap, Mcap))
gs = M100*math.radians(14)**2/8; P("GB_samp %.5f ; with cap value %.5f" % (gs, Mcap*math.radians(14)**2/8))
klo = 1+gwc+gs; khiacc = KHI-ghi-gs; P("k_acc lo %.5f hi %.5f ; GB_tot %.5f ; k_fw at 1.045 %.4f cap %.4f ; at 1.266 %.4f cap %.3f" % (
   klo, khiacc, gwc+gs, 1.045-(gwc+gs), slip*(1.045-(gwc+gs)), 1.266-(gwc+gs), slip*(1.266-(gwc+gs))))
# k_fw general lower bound check: true >= (s-ds)/(d+dd) = k - (ds + k dd)/(d+dd)
worst = 0
for d in np.linspace(db, L_, 300):
    for km in np.linspace(1.045, 1.538, 300):
        if km*d < stop+ds or km*d > 250-ds: continue
        worst = max(worst, (ds+km*dd)/(d+dd))
P("max needed stack-up GB for k_fw bound over admissible (d,k_m) %.5f vs used GBwc %.5f -> shortfall %.5f" % (worst, gwc, worst-gwc))
P("low-edge at exactly true=1 needs k_m >= 1+(ds+dd)/d_m: worst d_m with s>=144.3 & k_m~1.045 -> d_m>=%.1f, GB %.4f" % ((stop+ds)/1.045, (ds+dd)/((stop+ds)/1.045)))
P("s pass band %.1f - %.1f" % (stop+ds, 250-ds))
# dense inter-sample dip
samp = np.radians([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130]); thf = np.radians(np.arange(5, 130.0001, 0.1))
def dip(emax, jit=0.0, rng=None):
    w = 0
    for e in np.linspace(1, emax, 60):
        for p0 in np.radians(np.arange(0, 360, 1.0)):
            kt = kfun(e, p0+thf)[0].min()
            sm = samp.copy()
            if jit: sm[1:-1] += np.radians(rng.uniform(-jit, jit, len(sm)-2))
            ks = kfun(e, p0+sm)[0].min(); w = max(w, ks-kt)
    return w
rng = np.random.default_rng(1)
P("worst dense inter-sample dip: e<=100 no jitter %.5f ; e<=%.1f %.5f ; e<=100 jitter ±2deg %.5f" % (dip(100), ecap, dip(ecap), dip(100, 2.0, rng)))
# worst-case adversarial ±2: spacing 14 deg max -> bound check with spacing 14 directly
P("== §2 fitting window (true k in [klo_acc, 1.538], s in [stop,250], theta 5..130 1deg, phi 0.5deg)")
th1 = np.radians(np.arange(5, 130.0001, 1.0)); ph = np.radians(np.arange(0, 360, 0.5))
def sector(e, lo=1.045, hi=1.538):
    k, s, d = kfun(e, ph[:, None]+th1[None, :])
    ok = ((k >= lo) & (k <= hi) & (s >= stop) & (s <= 250)).all(axis=1); return ok.sum()*0.5
es = np.arange(0, 100.01, 0.5); secs = np.array([sector(e) for e in es])
P("min e with nonempty sector %.1f ; sector at cap %.2f mm = %.1f deg ; max sector %.1f at e %.1f ; none above %.1f" % (
  es[secs > 0].min(), ecap, sector(ecap), secs.max(), es[secs.argmax()], es[secs > 0].max()))
P("e=0 k range", kfun(0.0, ph)[0].min(), kfun(0.0, ph)[0].max(), " ; halfplane sector 180-125 = 55")
for dsx in (5.0, 10.0, 20.0):
    lo = 1+(dsx+dd)/db+gs; hi = KHI-(dsx+KHI*dd)/db-gs; s2 = np.array([sector(e, lo, hi) for e in es])
    P("ds %.0f mm: k_acc lo %.4f hi %.4f ; min e %s ; sector at cap %.1f deg ; max sector %.1f" % (
      dsx, lo, hi, es[s2 > 0].min() if (s2 > 0).any() else "none", sector(ecap, lo, hi), s2.max()))
# axis shift sensitivity: Brinckmann 2007 ~20 mm CR shift under biceps/triceps activation
P("Delta k per 10/20 mm along-rail axis shift at d 175: %.4f / %.4f ; at d 99.12: %.4f / %.4f" % (10/175, 20/175, 10/db, 20/db))
P("== 3g frame + tolerance")
for a in (1.0, 1.4):
    x = kd*a*KHI/1.0; P("k_fw=1 true k_hi a %.1f share %.4f" % (a, x/(1+x)))
P("+5%% torque %.4f ; F3 E bound %.4f ; arm at 1.538 nominal %.3f +5%% %.3f ; true-k upper (1.538+%.4f) +5%% %.3f" % (
  slip*1.05, slip*1.05*1.02, slip*1.538, slip*1.05*1.538, ghi, slip*1.05*(1.538+ghi)))
P("drive-limited forward max (Rev U L377) 5.403 ; slip hi %.3f ; arm at slip hi x k_hi %.3f" % (I["T_slip_hi"], I["T_slip_hi"]*KHI))
P("== 3h")
uw = 0.01+0.02+ds/stop; P("u_wc %.4f rss %.4f ; 1+u %.4f vs 1/(1-u) %.4f ; exact mult %.4f ; agree %.4f ; F*dmax %.3f" % (
  uw, math.sqrt(0.01**2+0.02**2+(ds/stop)**2), 1+uw, 1/(1-uw), 1.01*(1+ds/stop)/0.98, uw+gwc, 20*L_/1000))
P("== 3i δs sweep")
for dsx in (0.5, 10.0): P("ds %.1f k_acc_lo %.4f" % (dsx, 1+(dsx+dd)/db+gs))
P("nominal 1.266 fit fails above ds %.2f mm" % (brentq(lambda x: 1+(x+dd)/db+gs-1.266, 0, 100)))
for st in (5, 25): P("step %d GBsamp %.4f k_acc %.4f" % (st, M100*math.radians(st+4)**2/8, 1+gwc+M100*math.radians(st+4)**2/8))
P("d basis 135.2: k_acc %.4f" % (1+(ds+dd)/135.2+gs))
P("== feasibility break: largest ds with nonempty sector at e<=cap")
f = lambda x: sector(ecap, 1+(x+dd)/db+gs, KHI-(x+KHI*dd)/db-gs)
lo_, hi_ = 3.0, 10.0
for _ in range(30):
    mid = (lo_+hi_)/2
    if f(mid) > 0: lo_ = mid
    else: hi_ = mid
P("sector at cap vanishes at ds ~ %.2f mm (k_acc_lo %.4f)" % (lo_, 1+(lo_+dd)/db+gs))
P("ds 7.5: k_acc_lo %.4f sector at cap %.1f" % (1+(7.5+dd)/db+gs, f(7.5)))
```
