# SN5_DailyLiving_RevB: Fact Checker Bot round 2 of 3, verdict

Checked: SN5_DailyLiving_Package_RevB.md, calc / render / numcheck scripts, and SN5_DailyLiving_RevB_out.json (sha256 in sha256_before.txt; all of /workspace/exo was identical before and after, see exo_all_before.sha / exo_all_after.sha).

Method:
- I rebuilt the numbers myself in pint/numpy (fc_sn5_dl_r2_check.py → fc_sn5_dl_r2_check_output.txt, fc_r2_out.json), written and run before any HE script.
- I then ran HE's scripts unmodified in scratch/ with a sitecustomize redirect, plus a read-only copy of calc_revC.py, because the calc imports it from its own directory.
- I diffed the two runs (diff_vs_he.py → diff_vs_he.txt): 57 of 57 values agree within 1e-6 relative.

Sources:
- de Leva 1996, Table 4, read from the primary PDF: https://robotics.unibs.it/Antropometria/deLeva-ParametriDinamiciAntropometria.pdf
- AA ASD Table 11.1 errata (6061-T6 extruded rod/bar, Fty 35 ksi): https://www.aluminum.org/sites/default/files/2021-10/ASD20XXErrataPage11-3_October112019.pdf

Units are N·m arm-side unless marked "joint". "Cap" means the governing 10 N·m (Charlie's decision as relayed by Seren; not confirmed as his own words, and unsourced).

| # | section | claim | status | severity | evidence (FC code, fc_sn5_dl_r2_check_output.txt) | correct value |
|---|---|---|---|---|---|---|
| 1 | §1, §3.1 | felt need human-only / without rotor / device+rotor 7.757 / 8.016 / 8.056 N·m (J 0.32309/0.32864/0.33314, Mr 1.007008/1.050008/1.050008) | VERIFIED | — | 7.7572 / 8.0164 / 8.0557; J, Mr match to 1e-6 | — |
| 2 | headline, §3.1 | margins to 10 N·m +2.243 / +1.984 / +1.944, SF 1.289 / 1.247 / 1.241 | VERIFIED | — | +2.2428 / +1.9836 / +1.9443; SF 1.2891 / 1.2474 / 1.2414 | — |
| 3 | headline, §3.1 | 8 N·m reference +0.243 / −0.016 / −0.056 → PASS / FAIL / FAIL, not counted | VERIFIED | — | +0.2428 / −0.0164 / −0.0557 | — |
| 4 | §3.2 | realistic profile 7.678 / 7.934 / 7.973 N·m at 79.9°, 72 starts; 19.15 W; coincident 25.31 W | VERIFIED | — | reproduced (D 53.21°, T 0.5543 s) | — |
| 5 | §3.1 | one-at-a-time anthropometry table; device+rotor spread 7.435–8.696, width 1.260, worst margin to 10 +1.304 | VERIFIED | — | 7.4354–8.6958, width 1.2604, +1.3042 (all 18 cells match) | — |
| 6 | headline, §3.1 | "anthropometric spread keeps it under 10 N·m (worst case margin 1.304)" | MISLEADING | major | one factor at a time only. Combining three inputs the package itself sweeps (payload offset +2 cm, L_fa +2 cm, body mass 100 kg): need 9.752 → margin +0.248; with de Leva segments as well, 9.870 → +0.130. That does not flip 10 N·m, but the margin is 5–10× smaller than stated. Per-k limiter at that need: felt slip-hi 11.318, back-driven 12.540 (> 10). If the limiter is set from the 8.056 basis instead, the low slip 8.458 is below that user's need and slips in normal use | state as one-at-a-time; combined worst case margin +0.13 to +0.25 |
| 7 | HE room msg | device+rotor spread "7.436–8.696" | WRONG | minor | 7.4354; the package says 7.435 (correct). Room text only | 7.435 |
| 8 | §0 A25 | de Leva male: forearm 0.0162, CM 0.4574, r_g 0.276, hand 0.0061 ("as recalled") | VERIFIED | — | de Leva 1996 Table 4, primary PDF: forearm EJC–WJC 268.9 mm, 1.62 %, CM 45.74 %, sagittal r 27.6 %; hand WJC–MET3 86.2 mm, 0.61 %, CM 79.00 %, r 62.8 %. https://robotics.unibs.it/Antropometria/deLeva-ParametriDinamiciAntropometria.pdf (doi 10.1016/0021-9290(95)00178-6) | — |
| 9 | §3.1 | HE de Leva need 8.142 vs FC r1 8.162, "unresolved" | VERIFIED | — | resolved. HE's 8.1423 is correct for its stated swap (4 parameters; L_fa 0.27 and hand offset 0.06 kept). FC r1's 8.1619 mixed Winter r_g 0.303 with de Leva L 268.9 mm and hand CM 68 mm, which was an FC r1 error. Full Table 4 swap: 8.150 (hand as a point mass) / 8.162 (with hand r_g). All variants range 8.142–8.185, all > 8 and < 10 | HE 8.142 stands; full de Leva 8.150 |
| 10 | §3.1, A25 | row label "de Leva male segment parameters" | MISLEADING | minor | only 4 of 6 de Leva quantities swapped; forearm length 268.9 mm and hand CM 0.79 × 86.2 = 68.1 mm not applied (hand CM alone gives 8.185) | label as a partial swap or apply all 6 |
| 11 | headline, §3.5 | spans: needed 1.5862; at 10 N·m slip-hi 1.0696, back-driven 0.9654 (governing); at 8 N·m 0.8557 / 0.7723 | VERIFIED | — | 1.5862; 1.06965 / 0.96536; 0.85572 / 0.77229. Back-driven < 1.0, so no lever range works | — |
| 12 | headline, §3.5 | per-k limiter slip-hi felt 9.349 ≤ 10 PASS; allowed Δk/k 0.0696 (Δk 0.0696 at k=1, 0.1105 at k_hi); Δk 0.0706 → 10.009 (9.765 at k_hi) | UNVERIFIABLE | major | all numbers reproduced (9.3489; 0.06965; 0.11048; 10.0089; 9.7650). The PASS depends on lever accuracy: the stack 0.0352–0.0606 rests on assumed s ±3 / d ±0.5 mm, with no instrument and no measurement | pass only once Δk/k < 0.0696 is shown by measurement |
| 13 | headline, §3.1, §3.5 | per-k back-driven felt 10.359 FAIL (10.308 without rotor, 9.975 human-only) | VERIFIED | — | 10.3588 / 10.3083 / 9.9750. The human-only pass margin is 0.025, inside every sweep | — |
| 14 | §3.3, §3.6 | firmware cap 10/k is above the 6.304 clamp for every k < 1.5862 (8/k: k < 1.2690) | VERIFIED | — | 10/6.304261 = 1.5862; 8/6.304261 = 1.2690 | — |
| 15 | §2 | "firmware arm cap … (joint cap = 8 N·m / k)" | WRONG | minor | stale Rev A text; §3.3, §3.6, §4 and §7 use 10/k | 10 N·m / k |
| 16 | §3.7, A18 | Al on 241 MPa: Ø_req 13.155 mm, SF 2.895 at Ø13 → FAIL; Ø14 SF 3.616; 276 typical kept as alternative | VERIFIED | — | 13.1547 / 2.8954 / 3.6163. Basis is now sourced: AA ASD Table 11.1 (errata) 6061-T6 extruded rod/bar Fty min 35 ksi = 241.3 MPa, https://www.aluminum.org/sites/default/files/2021-10/ASD20XXErrataPage11-3_October112019.pdf. FC r1's 13.149 / 2.899 used 241.3, which is the whole of the "unresolved" difference. Note: Ø13 Al also fails at the cap floor T = 10/k_lo = 10.000 (SF 2.9993 at 241; 3.0030 at 241.3), so no assist definition or limiter fix rescues Ø13 Al | — |
| 17 | §3.7, A18 | steel 250 MPa, SF 3.0035, break-even yield 249.70 MPa, labeled UNVERIFIED | UNVERIFIABLE | minor | arithmetic 3.00355 / 249.705. No grade and no source for 250; passes by 0.0035 | source the grade |
| 18 | §0 A18 | "steel pass is {f(st['SF_margin'],4)} above the SF limit" | WRONG | minor | unrendered template literal in the package. numcheck's "0 untraced numbers" does not catch it | 0.0035 |
| 19 | headline, §3 | 12 of 20 checks pass vs 10 N·m; 0 of 4 at the 8 N·m reference (not counted) | VERIFIED | — | own recount 12/20 and 0/4. Fails: limiter low ≥ need, clamp ≥ need, limiter low ≥ hold, fixed hi, fixed bd, per-k bd, speed SF, Al Ø13 | — |
| 20 | headline | composition of the 12 passes | MISLEADING | minor | "clamp × k_hi ≤ 10" is a tautology (clamp = 10/k_hi by construction, margin 0.000). "Existing limiter hi × k_hi ≤ 10" passes on hardware that is rejected. Lever stack is circular, clearance carried, mass limit unsourced, steel yield unverified. 6 of 12 passes are non-informative or conditional; the headline discloses 4 of these | say 6 of 12 passes are conditional |
| 21 | §0, §3.5 | break-evens: assist 0.6207, payload 2.698, accel 1668.8 (10); 0.4965 / 1.980 / 980.8 (8); fixed 0.3043 / 0.868; per-k 0.4827 / 1.900 | VERIFIED | — | brentq reproduced all | — |
| 22 | §3.6 | motor peak SF 3.143, cont 1.608, speed SF 1.0236 FAIL, Kt ≤ 0.0820, ≤ 153.5 deg/s, planetary rating 1.968 | VERIFIED | — | reproduced; motor and η values are C/V carried, unsourced, and labeled | — |
| 23 | §3.9 | cuff force 100 / 70.8 N at 10 N·m (100 / 141.3 mm); 16.7 / 11.8 kPa at 0.5 × 120 cm²; sweep 33.3/23.6 to 8.3/5.9 | UNVERIFIABLE | minor | arithmetic VERIFIED (A_proj 0.15 m × 2 × 0.040 m = 120 cm², A_eff 60 cm²). The 0.5 fraction, the cuff geometry as a load area and any pressure limit are unsourced; no pass/fail is claimed. Researchy's sourcing is a separate check, not decided here | — |
| 24 | headline, A9 | 10 N·m governing cap | UNVERIFIABLE | major | Charlie's decision (relayed by Seren), with no source, and labeled as such. Every governing PASS rests on it | — |
| 25 | §6 T3 | back-driven test passes if slip ≤ 6.304 N·m joint at k_hi (≤ 10 felt) | WRONG | minor | §3.5 per-k requires back-driven 6.531 joint at k_hi (10.359 felt), and at k = 1 the required low slip alone is 8.458 > 6.304. The criterion contradicts the specified limiter, so the test fails by design | align T3 with §3.5 (record the known FAIL) |
| 26 | §3.5 | slip band basis (old #27): low = 1.05 × need / k_lo, hi = low × 1.1053, bd = low × 1.2247, felt = joint × k | VERIFIED | — | applied consistently; the min-slip-at-both-ends error is not repeated | — |
| 27 | §5, §7, §8 | not computed: clearance at new loads, bending/fatigue/bearings, drift 0–40 °C, guard, STO/e-stop timing, T11, 0 °C pack, battery, masses of larger limiter/shaft/planetary | UNVERIFIABLE | major | disclosure is complete and nothing is silently asserted (VERIFIED). The safety numbers themselves don't exist; speed SF 1.024 has no margin for a cold pack | — |
| 28 | headline | unsourced-placeholder list | MISLEADING | minor | the list omits verdict-flipping assumptions that are tagged A in §0: Kts 2.0 (1.0 flips Al), limiter margin 1.05 (1.00 flips per-k bd to PASS), lossless lever A13 (flips speed), cuff geometry | add them to the headline list |
| 29 | §4 | arm-borne mass 1.258 ≤ 1.5 kg; limit unsourced; larger parts excluded | UNVERIFIABLE | minor | sum 1.2578 reproduced; limit and excluded masses unknown (disclosed) | — |
| 30 | §5 | hard stop WC 0.5228° / RSS 0.3273°, SF 1.913; lever stack 0.0352 / 0.0249 / 0.0428 / 0.0606 (labeled not independent) | VERIFIED | — | reproduced | — |
| 31 | headline | old 4.838 N·m; ×1.665 | VERIFIED | — | 8.0557 / 4.838 = 1.6651 | — |
| 32 | §3.8 | sweep tables and flip lists | VERIFIED | — | spot checks match: b_h 0.5 → per-k 10.260 flip; payload 2.5 / assist 0.6 flips; Al SF 2.999 at the 10 N·m floor consistent with #16 | — |
| 33 | all | md / JSON / script consistency | VERIFIED | — | HE calc+render+numcheck rerun unmodified in scratch: JSON and md byte-identical, NUMCHECK PASS. FC vs HE 57/57 values within 1e-6 rel (diff_vs_he.txt). /workspace/exo sha256 unchanged | — |

## Overall verdict on package numbers and claims: **PASS WITH UNVERIFIED ITEMS**

- 33 rows: 19 VERIFIED, 4 WRONG, 4 MISLEADING, 6 UNVERIFIABLE, 0 UNSAFE-INFEASIBLE.
- The 14 rows that are not VERIFIED split into 4 major (#6, #12, #24, #27) and 10 minor. None is critical.
- Every number HE claimed in the room reproduces. The only exception is the room's "7.436", where the package correctly says 7.435.
- None of the 4 WRONG rows changes a verdict: #7 is a typo in the room message, #15 is stale text, #18 is an unrendered template, and #25 is a bench criterion that contradicts §3.5.

## Design status (separate from the verdict above)

The package is sized correctly, but the design is **not feasible as specified**:

| item | status |
|---|---|
| need vs 10 N·m cap | PASS under all 3 definitions (the cap itself is unsourced). One-at-a-time worst-case margin is +1.304; the combined worst case is +0.13 to +0.25 (#6) |
| fixed full-range limiter | INFEASIBLE: the back-driven allowed span is 0.9654, below 1.0, so no lever range works |
| per-k limiter | slip-hi 9.349 PASS only if the lever is measured to within Δk/k 0.0696. Back-driven 10.359 / 10.308 / 9.975 → FAIL / FAIL / PASS, and the human-only pass is by 0.025 |
| existing limiter and clamp | cannot carry the need at k = 1.0. Even static hold slips, by 0.0008 |
| motor | speed SF 1.024 against a 1.2 requirement → FAIL |
| shaft | Al Ø13 FAIL, even at the 10 N·m floor. Steel Ø13 passes by 0.0035 on an unverified yield. Al Ø14 passes but is not in the mass budget. Torsion only |
| safety (STO, T11, guarding, drift, 0 °C pack, clearance at new loads) | not computed |

Per Charlie's relayed decision, S-N5 freezes after this round with no round 3 unless he asks. If it freezes, it should be recorded as a verified sizing record with the open items above, not as a buildable design.

## Top 3 problems

1. **The governing margin is overstated (#6).** The 1.304 N·m worst case is one factor at a time. Combining payload offset +2 cm, forearm +2 cm and 100 kg body mass gives a need of 9.752 (margin +0.248); adding de Leva segments gives 9.870 (+0.130). In that case the per-k limiter's felt slip-hi is 11.3 N·m, so the per-k PASS flips.
2. **Neither surviving limiter path meets the cap as specified (#11–#13).** The fixed limiter is infeasible. The per-k limiter passes slip-hi only on unmeasured lever accuracy (#12) and fails back-driven on 2 of 3 definitions (#13). The T3 bench criterion contradicts the required setting (#25).
3. **Placeholders still carry the verdicts (#24, #17, #28, #27).** The 10 N·m cap is a decision, not a source. The steel shaft passes by 0.0035 on an ungraded 250 MPa. Kts 2.0, the 1.05 margin and the lossless lever each flip a check but are not in the headline placeholder list. All safety items for the new torques are not computed.

## Round-1 flag resolution (text AND numbers checked in Rev B)

| r1 # | flag | Rev B | resolved? |
|---|---|---|---|
| 8 | assist definition applied to device + rotor | 3 definitions side by side in §1, §3.1 and the headline, no pick; numbers verified (#1–#3) | YES |
| 9 | rotor J in the felt need | 8.016 computed; 8.056 kept as a labeled sizing basis | YES |
| 10 | 0.70 % presented as a firm result | anthropometry sweep added; the 8 N·m result is stated as unresolved | PARTLY: one-at-a-time only; combined case not run (#6) |
| 14 / old 27 | slip band basis | consistent; no min-slip-at-both-ends error (#26) | YES |
| 15 | back-driven span omitted from headline | 0.9654 is governing in the headline and §3.5; 0.7723 at 8 N·m | YES |
| 17 | per-k depends on Δk | Δk 0.0696 / 0.1105 and 10.009 shown; marked must-verify | YES (the PASS stays UNVERIFIABLE, #12) |
| 18 | firmware cap vs clamp | 10/k crossover 1.5862 and 8/k 1.2690 shown in §3.3 and §3.6 | MOSTLY: §2 still says 8/k (#15) |
| 22 | steel yield unsourced | labeled UNVERIFIED; margin 0.0035 and break-even 249.70 MPa shown | YES, except the A18 template bug (#18) |
| 23 | Al 276 typical | 241 basis gives 13.155 / 2.895 FAIL; Ø14 specified; count is now 12/20 | YES; 241 is now sourced (#16) |
| 24 | "shafts pass" | removed; torsion only | YES |
| 25 | lever stack circular / at 100 mm | relabeled not independent; 4 points shown | YES |
| 26 | clearance carried | still carried; disclosed | OPEN (disclosed) |
| 28 | mass limit unsourced, parts missing | relabeled; exclusions listed | YES (still UNVERIFIABLE, #29) |
| 29 | cuff caps unsourced, basis undefined | force at both lever arms; pressure vs an assumed area; caps still unsourced | PARTLY (by nature, #23 and #24) |
| 31 | safety items not computed | listed in §8 and the checklist | OPEN (disclosed, #27) |
| 10/32 | de Leva 8.142 vs 8.162 | resolved by FC: HE's values match Table 4; FC r1's 8.162 used Winter r_g (#9) | YES |

## Appendix: check script (fc_sn5_dl_r2_check.py)

```python
"""FC independent check, S-N5 daily-living Rev B, round 2 of 3. Own formulas from stated inputs (Rev C primitives,
package §0 A1-A26, de Leva 1996 Table 4 read from the primary PDF). No HE code imported. Written and run BEFORE HE scripts."""
import math, json, itertools
import numpy as np, pint
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity; g = 9.80665
O = {}
def P(*a): print(*a)
def rec(k, v): O[k] = float(v); return v
# ---------------- primitives (Rev C / package A1-A8) ----------------
base = dict(m_body=80.0, f_fa=0.016, f_h=0.006, L_fa=0.27, com_fa=0.430, rg_fa=0.303, hand_off=0.06, rg_h=0.0, L_h=0.0862,
            m_pay=2.0, pay_off=0.08, m_dev=0.30, r_dev=0.12, m_carr=0.04, s_mid=0.175, J_rot=5e-6, N=30,
            assist=0.5, w=180.0, a=1000.0, b_h=0.0)
DEFS = {"human-only": ("limb", "pay"), "without rotor": ("limb", "pay", "dev"), "device + rotor": ("limb", "pay", "dev", "rotor")}
def terms(p):
    mfa, mh = p["f_fa"]*p["m_body"], p["f_h"]*p["m_body"]
    rfa, rh, rp = p["com_fa"]*p["L_fa"], p["L_fa"]+p["hand_off"], p["L_fa"]+p["pay_off"]
    Mr = dict(limb=mfa*rfa+mh*rh, pay=p["m_pay"]*rp, dev=p["m_dev"]*p["r_dev"]+p["m_carr"]*p["s_mid"])
    J = dict(limb=mfa*(rfa**2+(p["rg_fa"]*p["L_fa"])**2)+mh*(rh**2+(p["rg_h"]*p["L_h"])**2), pay=p["m_pay"]*rp**2,
             dev=p["m_dev"]*p["r_dev"]**2+p["m_carr"]*p["s_mid"]**2, rotor=p["J_rot"]*p["N"]**2)
    return Mr, J
def need(p, incl=DEFS["device + rotor"]):
    Mr, J = terms(p)
    MrS = Q(sum(v for k, v in Mr.items() if k in incl), "kg*m"); JS = Q(sum(v for k, v in J.items() if k in incl), "kg*m^2")
    al = Q(p["a"], "deg/s^2").to("rad/s^2"); w = Q(p["w"], "deg/s").to("rad/s")
    Tg = (MrS*Q(g, "m/s^2")).to("N*m"); Ti = (JS*al/u.rad).to("N*m"); Tv = Q(p["b_h"], "N*m*s/rad")*w
    return (p["assist"]*(Tg+Ti+Tv)).m_as("N*m"), MrS.m, JS.m
def nd(incl=DEFS["device + rotor"], **kw): q = dict(base); q.update(kw); return need(q, incl)[0]
# ---------------- 1. three definitions ----------------
CAP, REF = 10.0, 8.0
klo, khi, sl, sh, cl, sp, mg = 1.0, 1.5862287, 5.147730, 5.689596, 6.304261, 1.2246683, 1.05
rb = sh/sl
def mj(th0, D, w_pk, dt=1e-3):
    T = 1.875*D/w_pk; t = np.arange(0, T, dt); x = t/T
    s = 10*x**3-15*x**4+6*x**5; sd = (30*x**2-60*x**3+30*x**4)/T; sdd = (60*x-180*x**2+120*x**3)/T**2
    return T, (th0+D*s, D*sd, D*sdd), (th0+D-D*s, -D*sd, -D*sdd)
def profile(MrT, JT, w_deg=180, a_deg=1000):
    w_, a_ = math.radians(w_deg), math.radians(a_deg); Tm = 5.7735*w_/(1.875*a_); D = w_*Tm/1.875
    best, bth, bP, n = 0, 0, 0, 0
    for s0 in range(5, 131):
        if s0+math.degrees(D) > 130+1e-9: break
        n += 1; _, upp, dnn = mj(math.radians(s0), D, w_)
        for (t_, ww, aa) in (upp, dnn):
            Tc = 0.5*(JT*aa+MrT*g*np.sin(t_)); i = np.argmax(np.abs(Tc))
            if abs(Tc[i]) > best: best, bth = abs(Tc[i]), math.degrees(t_[i])
            bP = max(bP, (Tc*ww).max())
    return best, bth, bP, n, math.degrees(D), Tm
P("== 1. need under three assist definitions")
for nm, inc in DEFS.items():
    n, MrS, JS = need(base, inc); pr = profile(MrS, JS)
    fh, fb = mg*n*rb, mg*n*sp
    P(" %-15s J %.5f Mr %.6f need %.4f | m10 %+.4f SF10 %.4f | m8 %+.4f SF8 %.4f | profile %.4f @%.1f deg (%d starts) | perk hi %.4f bd %.4f (bd<=10 %s)" % (
        nm, JS, MrS, n, CAP-n, CAP/n, REF-n, REF/n, pr[0], pr[1], pr[3], fh, fb, fb <= CAP))
    for k, v in (("need", n), ("m10", CAP-n), ("m8", REF-n), ("SF10", CAP/n), ("prof", pr[0]), ("perk_hi", fh), ("perk_bd", fb), ("J", JS), ("Mr", MrS)):
        rec("%s|%s" % (nm, k), v)
n0 = O["device + rotor|need"]; pr0 = profile(*need(base)[1:][::1])
P(" profile device+rotor: D %.2f deg T %.4f s P %.2f W ; power coincident %.2f W" % (pr0[4], pr0[5], pr0[2], n0*math.radians(180)))
rec("prof_P", pr0[2]); rec("P_coinc", n0*math.radians(180))
# ---------------- 2. anthropometry ----------------
P("== 2. anthropometry (de Leva 1996 Table 4 male, primary PDF: forearm EJC-WJC 268.9 mm, 1.62 %, CM 45.74 %, r_sag 27.6 %; hand WJC-MET3 86.2 mm, 0.61 %, CM 79.00 %, r_sag 62.8 %)")
dl_he = dict(f_fa=0.0162, com_fa=0.4574, rg_fa=0.276, f_h=0.0061)
dl_fcr1 = dict(f_fa=0.0162, com_fa=0.4574, L_fa=0.2689, f_h=0.0061, hand_off=0.068)
dl_full = dict(f_fa=0.0162, com_fa=0.4574, rg_fa=0.276, L_fa=0.2689, f_h=0.0061, hand_off=0.79*0.0862)
dl_full_hJ = dict(dl_full, rg_h=0.628, L_h=0.0862)
dl_HEsegs_L27 = dict(dl_he, hand_off=0.79*0.0862)
for lab, kw in (("HE de Leva (fractions+COM+rg; L 0.27, hand_off 0.06 kept)", dl_he), ("FC r1 de Leva (rg Winter 0.303 kept: FC r1 mixed basis)", dl_fcr1),
                ("full de Leva segs (L 0.2689, hand CM 0.79*86.2 mm, rg .276), hand point mass", dl_full),
                ("full de Leva + hand own inertia r_sag 62.8 %", dl_full_hJ), ("HE + hand CM 68.1 mm, L 0.27", dl_HEsegs_L27)):
    vals = [nd(inc, **kw) for inc in DEFS.values()]
    P(" %-78s HO %.4f WR %.4f DR %.4f" % (lab, *vals)); rec("dl|"+lab[:12], vals[2])
cases = {"base": {}, "deLeva(HE)": dl_he, "pay-2": dict(pay_off=0.06), "pay+2": dict(pay_off=0.10), "L-2": dict(L_fa=0.25), "L+2": dict(L_fa=0.29)}
for nm, inc in DEFS.items():
    v = {c: nd(inc, **kw) for c, kw in cases.items()}
    P(" %-15s " % nm + " ".join("%s %.4f" % (c, x) for c, x in v.items()) + " | spread %.4f-%.4f width %.4f worst m10 %+.4f" % (min(v.values()), max(v.values()), max(v.values())-min(v.values()), CAP-max(v.values())))
    rec(nm+"|spread_lo", min(v.values())); rec(nm+"|spread_hi", max(v.values())); rec(nm+"|m10_worst", CAP-max(v.values()))
P(" own extra: m_body 60/100: %.4f / %.4f ; device 0.6 kg %.4f" % (nd(m_body=60), nd(m_body=100), nd(m_dev=0.6)))
combo = [nd(**dict(pay_off=po, L_fa=L, m_body=mb)) for po, L, mb in itertools.product((0.06, 0.08, 0.10), (0.25, 0.27, 0.29), (60, 80, 100))]
P(" own combo (pay +-2cm x L +-2cm x m_body 60/80/100, joint): min %.4f max %.4f -> m10 %+.4f" % (min(combo), max(combo), CAP-max(combo)))
P(" own combo pay+2,L+2,m100 + deLeva: %.4f" % nd(pay_off=0.10, L_fa=0.29, m_body=100, **dl_he))
rec("combo_max", max(combo))
P(" own: worst combo per-k felt slip-hi %.3f bd %.3f" % (mg*max(combo)*rb, mg*max(combo)*sp))
# ---------------- 3. lever, spans, per-k ----------------
P("== 3. spans / per-k / firmware cap")
lo = mg*n0/klo; hi = lo*rb; bd = lo*sp
P(" low %.4f hi %.4f bd %.4f ; fixed felt hi@khi %.4f bd@khi %.4f ; span needed %.4f" % (lo, hi, bd, hi*khi, bd*khi, khi/klo))
for cap in (REF, CAP):
    a1, a2 = cap/(mg*n0*rb), cap/(mg*n0*sp)
    P(" cap %g: allowed slip-hi %.4f bd %.4f ; klo_min hi %.4f bd %.4f ; need_max fixed %.4f" % (cap, a1, a2, khi/a1, khi/a2, cap/(mg*rb*khi)))
    rec("span_hi_%g" % cap, a1); rec("span_bd_%g" % cap, a2)
fh = mg*n0*rb; dkr = CAP/fh-1
P(" perk felt hi %.4f ; allowed dk/k %.4f ; dk at k=1 %.4f at khi %.4f ; dk .0706 -> k1 %.4f khi %.4f ; ref8 rel %.4f" % (
  fh, dkr, dkr*1, dkr*khi, fh*1.0706, fh*(khi+0.0706)/khi, REF/fh-1))
rec("dk_rel", dkr); rec("dk_khi", dkr*khi); rec("felt_dk0706", fh*1.0706)
P(" perk bd at k_hi joint %.4f vs T3 criterion 6.304 joint (existing clamp) -> T3 per-k would %s" % (bd/khi, "FAIL" if bd/khi > cl else "pass"))
rec("perk_bd_joint_khi", bd/khi)
P(" fw crossover 10/clamp %.4f ; 8/clamp %.4f ; clamp*khi %.6f (tautology: clamp defined = 10/khi)" % (CAP/cl, REF/cl, cl*khi))
for (s, d, lab) in ((100, 100, "s=d=100 k1"), (141.3, 141.3, "s=141.3 k1"), (141.3, 141.3/khi, "s=141.3 khi"), (100, 100/khi, "s=100 khi")):
    k = s/d; P(" lever WC %-12s k %.4f dk %.4f rel %.4f" % (lab, k, (s+3)/(d-0.5)-k, ((s+3)/(d-0.5)-k)/k))
P(" lever RSS s=d=100: %.4f" % math.hypot(3/100, 100*0.5/100**2))
# ---------------- 4. shaft (pint) ----------------
P("== 4. shaft torsion, SF 3, Kts 2, tau_y = 0.577 Sy")
Tsh = max(CAP/klo, bd, cl); rec("Tsh", Tsh)
def shaft(T, Sy, d=13):
    T = Q(T, "N*m"); ty = 0.577*Q(Sy, "MPa"); dreq = ((16*T*3*2/(math.pi*ty))**(1/3)).to("mm")
    tau = (16*T*2/(math.pi*Q(d, "mm")**3)).to("MPa"); return dreq.m, tau.m, (ty/tau).m_as("")
for nm, Sy in (("steel 250 (unsourced)", 250), ("Al 241 (HE)", 241), ("Al 241.3 (35 ksi exact)", 35*6.894757), ("Al 276 typ", 276)):
    dr, t13, sf13 = shaft(Tsh, Sy); _, t14, sf14 = shaft(Tsh, Sy, 14)
    P(" %-24s T %.4f d_req %.4f mm tau13 %.2f SF13 %.4f tau14 %.2f SF14 %.4f" % (nm, Tsh, dr, t13, sf13, t14, sf14))
    rec("sh|%s|dreq" % nm[:9], dr); rec("sh|%s|SF13" % nm[:9], sf13)
Sy_be = brentq(lambda S: shaft(Tsh, S)[2]-3, 100, 400); P(" steel Sy break-even at d13: %.3f MPa" % Sy_be); rec("Sy_be", Sy_be)
for T in (CAP, mg*O["human-only|need"]*sp, mg*O["without rotor|need"]*sp):
    P(" Al 241 at T=%.4f (governs: max(10/klo, bd)) -> SF13 %.4f" % (max(T, CAP), shaft(max(T, CAP), 241)[2]))
P(" Al 241 at T=10 exactly SF13 %.4f ; Al Sy needed at d13 with T=10: %.2f MPa" % (shaft(10, 241)[2], brentq(lambda S: shaft(10, S)[2]-3, 100, 400)))
P(" proof 1.5xT %.4f" % (1.5*Tsh))
# ---------------- 5. drive ----------------
P("== 5. drive")
eta = 0.9*0.95; N = 30; kt = 0.10; R0 = 0.6; a_ = math.radians(1000)
Tj = n0/klo; Tm_pk = Tj/(N*eta)+5e-6*a_*khi*N; Tm_c = 0.5*need(base)[1]*g/klo/(N*eta)
wm = 180*khi*N/360*60; Rh = R0*(1+0.00393*(125-20)); I = Tm_pk/kt
wav = (18-I*Rh)/kt*60/(2*math.pi); der = math.sqrt((125-40)/(125-25))
P(" Tm_pk %.4f SF %.3f ; Tm_c %.4f cont SF %.3f ; rpm %.1f avail %.1f SF %.4f ; stall joint %.2f ; planetary rating hi/(N_cap eta_cap) %.3f" % (
  Tm_pk, 1/Tm_pk, Tm_c, 0.35*der/Tm_c, wm, wav, wav/wm, 1.0*N*eta, hi/(5*0.95)))
rec("spd_SF", wav/wm); rec("Tm_SF", 1/Tm_pk)
# ---------------- 6. break-evens ----------------
P("== 6. break-evens")
P(" assist need<=10 %.4f ; payload %.4f ; accel %.1f ; assist need<=8 %.4f payload %.4f accel %.2f" % (
  CAP/(n0/0.5), brentq(lambda m: nd(m_pay=m)-CAP, 0, 6), brentq(lambda a: nd(a=a)-CAP, 100, 4000),
  REF/(n0/0.5), brentq(lambda m: nd(m_pay=m)-REF, 0, 6), brentq(lambda a: nd(a=a)-REF, 100, 4000)))
P(" fixed10(bd) assist %.4f payload %.4f ; perk10(bd) assist %.4f payload %.4f" % (
  CAP/(2*n0*mg*sp*khi), brentq(lambda m: nd(m_pay=m)*mg*sp*khi-CAP, 0, 5), CAP/(2*n0*mg*sp), brentq(lambda m: nd(m_pay=m)*mg*sp-CAP, 0, 5)))
P(" b_h 0.5: need %.4f perk hi %.4f" % (nd(b_h=0.5), mg*nd(b_h=0.5)*rb))
# ---------------- 7. cuff ----------------
P("== 7. cuff force / pressure (A_eff = 0.15 m x 2 x 0.040 m x f)")
A = Q(0.15, "m")*2*Q(0.040, "m")
for T in (CAP, REF, n0):
    F1, F2 = Q(T, "N*m")/Q(100, "mm"), Q(T, "N*m")/Q(141.3, "mm")
    P(" T %.3f: F100 %.1f N F141.3 %.1f N ; p(0.5) %.1f / %.1f kPa" % (T, F1.m_as("N"), F2.m_as("N"), (F1/(A*0.5)).m_as("kPa"), (F2/(A*0.5)).m_as("kPa")))
for f in (0.25, 0.5, 1.0):
    P(" f %.2f: p10 %.1f / %.1f kPa" % (f, (Q(100, "N")/(A*f)).m_as("kPa"), (Q(10/0.1413, "N")/(A*f)).m_as("kPa")))
P(" A_proj %.1f cm^2 A_eff(0.5) %.1f cm^2" % (A.m_as("cm^2"), (A*0.5).m_as("cm^2")))
# ---------------- 8. other carried ----------------
P("== 8. carried: mass sum %.3f ; hard stop WC %.4f RSS %.4f SF %.3f ; static hold 0.5*Mr*g %.4f vs low slip %.6f -> %.4f" % (
  sum([0.15, 0.12, 0.15, 0.099, 0.099, 0.30, 0.10, 0.06, 0.05, 0.08, 0.05]), math.degrees(0.1825/20), math.degrees(0.1143/20),
  1/math.degrees(0.1825/20), 0.5*need(base)[1]*g, sl, sl-0.5*need(base)[1]*g))
P("old need ratio %.4f (8.0557/4.838)" % (n0/4.838))
# ---------------- 9. own 20-check recount ----------------
P("== 9. own check recount vs governing 10 N*m (HE's 20 definitions, my numbers)")
hold = 0.5*need(base)[1]*g
C = {"need<=10": n0 <= CAP, "lim low>=need k1": sl >= n0, "clamp>=need k1": cl >= n0, "lim low>=hold": sl >= hold,
     "lim hi*khi<=10": sh*khi <= CAP, "clamp*khi<=10": cl*khi <= CAP+1e-9, "fixed hi*khi<=10": hi*khi <= CAP, "fixed bd*khi<=10": bd*khi <= CAP,
     "perk hi<=10": fh <= CAP, "perk bd<=10": mg*n0*sp <= CAP, "lever stack<=guard": (103/99.5-1) <= 0.0471, "motor pk SF>=1.5": 1/Tm_pk >= 1.5,
     "speed SF>=1.2": wav/wm >= 1.2, "cont SF>=1.5": 0.35*der/Tm_c >= 1.5, "stall>hi": N*eta > hi, "steel SF>=3": shaft(Tsh, 250)[2] >= 3,
     "Al241 SF>=3": shaft(Tsh, 241)[2] >= 3, "clearance>=10 (carried 31.79)": 31.79 >= 10, "hard stop<=1": math.degrees(0.1825/20) <= 1, "mass<=1.5": 1.258 <= 1.5}
P(" pass %d of %d ; fails: %s" % (sum(C.values()), len(C), [k for k, v in C.items() if not v]))
rec("n_pass", sum(C.values())); rec("n_chk", len(C))
C8 = {"need<=8": n0 <= REF, "lim hi*khi<=8": sh*khi <= REF, "fixed hi*khi<=8": hi*khi <= REF, "perk hi<=8": fh <= REF}
P(" reference 8: pass %d of %d" % (sum(C8.values()), len(C8)))
json.dump(O, open("/workspace/fc_check/sn5_dl_r2/fc_r2_out.json", "w"), indent=1)
```
