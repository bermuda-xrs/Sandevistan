# FC report: Innovator T09-margin options (`innovator_T09_margin.md`, `t09_margin.py`)
Date 2026-11-15 (KST). Fact Checker. Method: FC's own pint/scipy script first (`/workspace/fc_check/innovator_T09/check_innovator_T09.py` + `extra_flips.py`, `extra2.py`; outputs `fc_out_innovator.json`, `fc_out_extra*.json`). After that, Innovator's script was run in the scratch copy `/tmp/inn1` (output `inn_run.txt`) and the two were diffed (`diff_innovator_T09.txt`). Inputs are Rev H: clamp 6.304 N·m at k_hi 1.5862 (D-1 Option 1, per doc/Seren), T_resid 0.5 N·m at the arm, t_det 50 ms (S8, assumed), comm 3 ms, STO 150 ms, catch at t_react 200 ms, b_h = 0, 1 ms tick. **Every drop value is synthetic model output. The human model is UNVERIFIED.**

## Bottom line
- **Every number in Innovator's report reproduces.** The diff is ≤0.001° on drops. On t_off the gap is ≤0.1 ms, which comes from the 0.1 ms Euler sampling.
- **No document in /workspace/exo requires one shared stop profile across triggers.** So nothing in the docs kills Option 1. The single 40 N·m/s is a design parameter (S4), and Rev B chose it "so e-stop drop passes".
- **New FC finding (MAJOR, affects the Rev H baseline): the B9 drop model ignores k.** In this model the device torque acts directly on the arm, but T09 and T_resid treat arm torque as k × device torque. Under the consistent convention, rate_dn 40 fails B9 on the e-stop path for any k ≥ 1.222. That includes the nominal k 1.266 (10.21°) and k_hi (11.46°). The comm path fails for k ≥ 1.306. FC missed this in the Rev H delta (which gave PASS WITH UNVERIFIED ITEMS).

## Verdict per option
| Option | Verdict | Why |
|---|---|---|
| 1 Per-fault ramp rates (EMG 60) | **PASS WITH UNVERIFIED ITEMS** | All numbers verified. No doc requires a shared profile. The EMG path at 60 stays ≤10° even under the k-consistent model (6.79° at k_hi). Unverified: the human model and t_det 50 ms. Inherits the e-stop/comm k problem, which Option 1 does not change. |
| 2 Provisional ramp (10→40; combo 10→60) | **PASS WITH UNVERIFIED ITEMS** (one MAJOR framing correction) | Numbers verified. "0.49 N·m dip, under the 0.5 N·m transparency target" is MISLEADING. The dip is a device torque, which is 0.62–0.78 N·m at the arm (k 1.266–k_hi). T_resid is an off-state residual limit, not a dip requirement. "Suspect sample" is undefined and its rate is unknown. The 12.5 ms margin assumes the first suspect sample arrives at 1 ms. |
| 3 Concave ramp | **PASS WITH UNVERIFIED ITEMS** (numbers); not usable as a design without reaction-time data | 27.6 ms confirmed. It games the two point criteria (T09 looks only at t_off, B9 only at the drop at 200 ms). Innovator's own "rigged" reasons are partly contradicted by the model: see #4c. |

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1a | Finding | At 40 N·m/s: e-stop 8.74°, EMG 3.86° (3.87° from clamp) | VERIFIED | — | FC 8.7415 / 3.8571 / 3.8681 | — |
| 1b | Finding | B9 binds on the e-stop path | VERIFIED in package model, with a caveat | MINOR | Comm path is close: 8.387° at 40. Its limit is 52.26 (assist start) or **47.33** (clamp start). The e-stop limit at clamp start is **44.88**, not 48.90 | e-stop ≤44.88, comm ≤47.33 if the clamp start is used, as Innovator does for the EMG path |
| 1c | Finding | The 50 ms offset | VERIFIED as an assumption | — | Shield RevB1 L37: "S8 \| EMG loss detection \| 50 ms \| assumed". calc_SN5.py L35, L237 (t_det per kind: comm n_miss/f_loop, emg t_emg_det, estop 0) | 50 ms is assumed, not measured |
| 1d | Finding | B9 limit per path | VERIFIED: applies to each path separately | — | Rev H L300: "B9 arm drop … comm 8.387°, EMG 3.857°, e-stop 8.742°: PASS at every k". Shield RevB1 L63 and L267: "T08–T10 comm / EMG / e-stop \| … \| off by 200 ms; drop ≤ 10 deg" | Each path must meet ≤10° on its own. B9 does not require equal rates |
| 1e | Finding (FC) | Rev H "PASS at every k" (L300), and by extension Innovator's "B9 binds only e-stop" | **NOT ESTABLISHED / likely WRONG at k > 1.22** | **MAJOR** (CRITICAL if HE confirms the convention) | calc_SN5 L235 T0 = min(assist·Mr·g [arm], cap [device]). The dynamics use T unscaled, but L244 checks T·k ≤ T_resid. L16: k_ratio = "felt/device torque ratio". FC k-consistent run at rd 40 (assist share 5.149 at the arm): see the k table | e-stop drop 4.31 / 8.74 / **10.21** / **11.46°** at k 0.414 / 1 / 1.266 / 1.586. Comm 3.62 / 8.39 / 9.82 / **11.05°**. Max device rate_dn for e-stop B9: 118.2 / 48.90 / **38.62** / **30.83** |
| 2a | Opt 1 | r 60: t_off 149.82, margin 50.2, drop 5.65° | VERIFIED | — | FC 149.817 / 50.183 / 5.6450 | — |
| 2b | Opt 1 | r 80: 124.86 / 75.1 / 6.91° | VERIFIED | — | FC 124.863 / 75.137 / 6.9059 | — |
| 2c | Opt 1 | B9 allows up to 220 on the EMG path | VERIFIED (clamp start) | — | FC 220.077. The assist start never binds | — |
| 2d | Opt 1 | Margin >39 ms at t_det +20 % or rate −10 % | VERIFIED | — | 40.183 / 39.092. T_resid −50 %: 47.556; +1 tick: 49.183 | Flip points: t_det 100.18 ms (+100 %), rate 39.93 (−33.5 %) |
| 2e | Opt 1 | e-stop and comm stay ≤48.90 | VERIFIED for rd 40, but the bound is wrong | MINOR | See 1b and 1e | rd 40 passes in the package model. The bound is 44.88 / 47.33 at clamp start, or 30.83 (e-stop, device rate) at k_hi under the k-consistent model; comm at 40 flips at k 1.306 |
| 2f | Opt 1 | 250 ms no-catch: EMG r60 12.25°, e-stop r40 15.78° | VERIFIED | — | FC 12.254 / 15.782 | — |
| 2g | Opt 1 | EMG r60 stays under B9 with k | VERIFIED (FC extension) | — | k-consistent at k_hi: 6.79° (assist share). Clamp command with the 5.403 deliverable cap: 6.46° | — |
| 3a | Opt 2 | 10→40: margin 12.5, drop 5.16°, dip 0.49 | VERIFIED | — | FC 12.524 / 5.1574 / 0.490 (device) | — |
| 3b | Opt 2 | 20→40: 24.7 / 6.44° / 0.98 | VERIFIED | — | FC 24.774 / 6.4405 / 0.98 | — |
| 3c | Opt 2 | Combo 10→60: margin 58.3 | VERIFIED | — | FC 58.349, drop 6.832° | — |
| 3d | Opt 2 | "Dip under the 0.5 N·m transparency target" | **MISLEADING** | **MAJOR** | 0.49 is device torque. T_resid 0.5 is "at arm" (Shield RevB1 L63; calc_SN5 L244 checks T·k) | Arm dip 0.620 (k 1.266), **0.777 (k_hi)**, 1.55 for 20→40 at k_hi. For an arm dip ≤0.5 at k_hi, r_a ≤6.43. Also, no requirement on assist dips exists in the docs. T_resid is an off-state residual, so the comparison has no basis |
| 3e | Opt 2 | Margin 12.5 ms | VERIFIED only if the first suspect sample is at 1 ms | MAJOR (unverified assumption) | "Suspect sample" is defined nowhere in /workspace/exo. A flatline is not detectable from one sample | Margin vs first-suspect time: 1 ms 12.52, 10 ms 10.27, 25 ms 6.52, 40 ms 2.77, 49 ms 0.52. t_det flip at 66.7 ms |
| 3f | Opt 2 | False-alarm rate unknown | VERIFIED (author states it) | — | Innovator L24–25 | Needs a measured false-trigger rate from EMG recordings |
| 4a | Opt 3 | c 400 / cap 100: margin 27.6, drop 2.86°, 72 deg/s, 7.8° at 250 ms (9.7° at c 600) | VERIFIED | — | FC 27.637 / 2.8576 / 71.86 / 7.799. c 600: 50.091 / 3.931 / 9.698 | — |
| 4b | Opt 3 | Rigged: puts the fall just before the 200 ms catch; peak slope above the 48.9 rule | PARTLY VERIFIED | MINOR | Slope at t_off 97.9 N·m/s. It keeps torque high early and drops steeply late, so it meets two point criteria (T09 at t_off, B9 at t = 200 ms) without changing the onset | — |
| 4c | Opt 3 | "Same gaming problem"; late catch is worse | **PARTLY CONTRADICTED** | MINOR | In the model, concave is *more* tolerant of a late catch than Option 1: 7.80° vs 12.25° at 250 ms, and the t_react flip is 266 ms vs 235 ms (Opt 1 r60). The 48.9 limit is a linear e-stop-path B9 result, not a slope requirement, and Option 1 at 60 also exceeds it | What it really assumes: B9 checked only at the drop at 200 ms; no slope/jerk limit; t_det 50 ms (margin 0 at t_det 77.6 ms); exact quadratic profile tracking in firmware |
| 5a | Kill cond. | Any requirement for one shared stop profile | **NONE FOUND** | — | rg over /workspace/exo for profile / same ramp / all triggers / single stop / stop category / Cat 1 / SS1 / shared. Quotes below | — |
| 5b | Kill cond. | Standards impose it | NOT SUPPORTED by our docs | — | Package RevC L8 dropped IEC 60601-1 and IEC 80601-2-78 in favour of ISO 13482:2014. No doc cites ISO 13849 for stop profiles. IEC 60204-1, ISO 13482 and ISO 13849-1 are paywalled: UNVERIFIABLE | — |
| 5c | Opt 1 prior art | IEC 60204-1 categories; SS1 deceleration "within set limits" (IFA 7/2013e) | Quote VERIFIED; the inference is PARTLY SUPPORTED | MINOR | IFA Report 7/2013e (link opens, 200 OK), §3.1.1.2 quoting EN 61800-5-2: SS1 "initiates and controls the motor deceleration rate within set limits…". It defines SS1 per safety function. It does not say that graded per-fault responses are standard practice | Rephrase as "standards define stop functions per safety function; nothing requires one profile for all" |
| 6 | All | Human drop model | UNVERIFIED | MAJOR (open) | b_h = 0, constant hold torque, catch at exactly 200 ms, all assumed | See below |

## Claim 5: document quotes (exact text, file:line)
- `SN5_Shield_RevB1.md:34`: "S4 | rate_up / rate_dn / rate_cut | 150 / 40 / 1000 N·m/s | latency, fault drop at b_h = 0 | … rate_dn 50: estop_drop. rate_dn 150: estop_drop, comm_drop". A design parameter with sensitivity notes, not a requirement.
- `SN5_Shield_RevB1.md:316`: "rate_dn=Q(40, "N*m/s"),        # S4 (Rev B: 50 -> 40 so e-stop drop passes at b_h = 0) ramp-down rate on signal/comm/e-stop (Cat 1 style)". One parameter, chosen for the e-stop drop.
- `SN5_Shield_RevB1.md:63`: "Signal/comm loss | ≤ 0.50 N·m at arm within 200 ms; drop ≤ 10 deg".
- `SN5_Shield_RevB1.md:267`: "T08–T10 comm / EMG / e-stop | dummy arm, payload, 90 deg | off by 200 ms; drop ≤ 10 deg". Separate tests per trigger, same limits.
- `SN5_Shield_RevB1.md:272`: "E-stop: Cat 1 style ramp 40 N·m/s, STO at 150 ms." Applies to the e-stop only.
- `SN5_Shield_RevA.md:30`: "S16 | e-stop hardware STO backstop | 150 ms | Cat 1 style stop". `SN5_Shield_RevA.md:212`: "E-stop: latching, Cat 1 style ramp at 50 N·m/s with STO forced at 150 ms".
- `EMG_Exo_Package_RevC.md:214`: "Fault behavior: EMG loss, encoder fault, watchdog timeout → ramp to zero at 33.3 N⋅m/s, not a step, so a held load returns gradually." One rate for several faults. This is a design statement from an older package and was superseded by S4.
- `SN5_BenchC_rules.md:256` (Rev H): "no down-ramp rate meets both (T09 cap-start needs rate_dn >= 50.03 N·m/s; B9 e-stop allows <= 48.90 N·m/s). rate_dn stays 40 N·m/s." `:300`: per-path B9 values with a single limit of 10°.
- `EMG_Exo_Package_RevC.md:8`: "Standards: ISO 13482:2014 (non-medical physical assistance exoskeleton) is the reference; IEC 60601-1 and IEC 80601-2-78 dropped."
- Conclusion: every "single rate" statement is a design choice (one S4 parameter, Cat 1 style), and none is a requirement. Moving to per-fault rates changes S4 and the Rev H rule text, which is a decision for Charlie per the doc process. No requirement blocks it. Primary-source check of the standards: IEC 60204-1 §9.2.2 stop categories, ISO 13482 and ISO 13849-1 are paywalled (UNVERIFIABLE). The IFA report (open) defines stop functions per safety function: https://dguv.de/medien/ifa/en/pub/rep/pdf/reports2013/ifar0713e/rep0713engl.pdf

## k-consistency table (FC, rd = device rate, arm torque = k·device, arm assist share 5.149 N·m, synthetic)
| k | e-stop @40 | comm @40 | EMG @40 | EMG @60 | max e-stop rd for 10° |
|---|---|---|---|---|---|
| 0.414 | 4.31° | 3.62° | 1.60° | 2.40° | 118.2 |
| 1.000 | 8.74° | 8.39° | 3.86° | 5.35° | 48.90 |
| 1.266 | **10.21°** | 9.82° | 4.73° | 6.13° | 38.62 |
| 1.586 | **11.46°** | **11.05°** | 5.54° | 6.79° | 30.83 |
B9 flips at k 1.222 (e-stop) and k 1.306 (comm). HE needs to state whether rate_dn is a device-side or arm-side rate. If it is device-side, as T09's T·k check implies, then Rev H B9 does not pass at nominal k.

## Sensitivity (package model; flips flagged)
- t_react (catch time), drop in degrees:

| Case | 150 ms | 200 ms | 250 ms | 300 ms | Flip at |
|---|---|---|---|---|---|
| e-stop r40 | 3.86 | 8.74 | 15.78 | 24.86 | **210.2 ms** |
| EMG r60 clamp | 1.72 | 5.65 | 12.25 | 21.46 | **235.0 ms** |

- Other t_react flip points: EMG r80 223.4, Option 2 (10→40) 242.3, Option 3 (c400) 266.4, comm r40 213.2 ms. **Every option, and the baseline, flips B9 within +5 % to +33 % of t_react.**
- T09 Option 1 (r60): flips at t_det 100.2 ms or rate 39.93. Option 2: t_det 66.7 ms. Option 3: t_det 77.6 ms. Baseline: 0.55 % (from the Rev H check).
- k: see the table above (flip at 1.222).
- Start torque: the clamp start lowers the B9 limits (e-stop 44.88, comm 47.33). The deliverable cap of 5.403 gives e-stop 47.52 and comm 50.58.

## Human drop model: UNVERIFIED. What's needed
To verify it: (1) bench T08–T10 on the dummy arm with payload at 90° (Shield L267), measuring drop vs time for each path and rate; (2) a human-subject reaction-time distribution for an unexpected assist loss at the elbow, using the 95th percentile, not 200 ms; (3) the subject's hold torque and damping during the event (b_h, and whether hold torque stays constant); (4) EMG recordings to get the false-suspect rate for Option 2. Until then, every drop value and every option verdict that rests on B9 is synthetic.

## Top 3 problems
1. **B9 model k inconsistency (MAJOR, Rev H baseline; FC missed it earlier).** At k ≥ 1.222, e-stop rd 40 exceeds 10° (10.21° at k 1.266, 11.46° at k_hi). The comm path flips at 1.306. Option 1's "keep e-stop/comm ≤48.90" inherits this. The device-side bound is 30.83 at k_hi.
2. **Option 2 dip framing (MAJOR).** The 0.49 N·m device dip is 0.62–0.78 N·m at the arm. It is compared against T_resid, an off-state residual limit rather than a dip requirement. "Suspect sample" is undefined, and the margin falls to 0.5 ms if suspicion arises late (49 ms).
3. **Every B9 verdict rests on an unverified catch at exactly 200 ms.** The baseline e-stop flips at 210 ms, and all options flip between 223 and 266 ms. Smaller related point: the "≤48.90" e-stop/comm bound mixes start cases. The clamp start gives 44.88 / 47.33, the same start Innovator uses for the EMG path.

Notes: Innovator's script `maxrate` returns 2000 at the assist start because that is its bisection ceiling (FC: never binds). This is harmless. FC files are in `/workspace/fc_check/innovator_T09/`. No author files were edited and no messages were sent.

## Appendix: FC check script (`/workspace/fc_check/innovator_T09/check_innovator_T09.py`)
```python
"""FC independent check of Innovator T09-margin options (2026-11-15). Own model; inputs from Rev H package.
Arm model inputs J, Mr from calc_SN5.arm_model (package values). Integrator: scipy DOP853 rtol 1e-11 with max_step 1e-4,
piecewise torque profile. Two drop models:
  'pkg'  : package/HE/Innovator convention: device torque T enters arm dynamics directly (implicitly k = 1).
  'cons' : consistent convention: arm torque = k * device torque (k = felt/device ratio, as in T09 and Rule B).
"""
import sys, math, json, importlib
import numpy as np, pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Q = u.Quantity
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True)
g = Q(9.80665, "m/s^2")
G = (Q(Mr, "kg*m")*g).to("N*m").m
T_assist = S5.P0["assist_frac"]*G                       # 5.1485 N*m (package: device share at the 90 deg hold)
clamp = 6.304260074207942; k_hi = 1.5862289756909156; k_lo = 0.41377102430908425; k_ratio = 1.266
Tres = Q(0.5, "N*m").m; t_det = Q(50, "ms").to("s").m; t_lim = Q(200, "ms").to("s").m; t_sto = Q(150, "ms").to("s").m
t_react = Q(200, "ms").to("s").m; t_comm = 3/1000; tick = 1e-3
T_deliv = 2.565*2.0060683567792570*1.05                 # max deliverable forward device torque at 2.006 A, +5 %
R = {"inputs": dict(J=J, Mr=Mr, G=G, T_assist=T_assist, clamp=clamp, k_hi=k_hi, T_deliv=T_deliv)}

def lin(r): return lambda T0, s: T0 - r*s
def two(ra, rb, s_sw): return lambda T0, s: T0 - ra*s if s < s_sw else T0 - ra*s_sw - rb*(s - s_sw)
def concave(rmax, c):
    s1 = rmax/(2*c)
    return lambda T0, s: T0 - c*s*s if s < s1 else T0 - c*s1*s1 - rmax*(s - s1)

def drop(T0, prof, td, sto=False, t_end=t_react, model="pkg", k=1.0, deliv=None):
    """Arm drop (deg) at t_end from a 90 deg hold; user holds G - T_arm(0) constant (b_h = 0)."""
    kk = 1.0 if model == "pkg" else k
    def Tdev(t):
        c = T0 if t < td else max(prof(T0, t - td), 0.0)
        if sto and t >= t_sto: c = 0.0
        return min(c, deliv) if deliv is not None else c
    Th = G - kk*Tdev(0.0)
    sol = solve_ivp(lambda t, y: [y[1], (kk*Tdev(t) + Th - G*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-11, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1]), math.degrees(-sol.y[1, -1])

def toff_prof(T0, prof, td, k=k_hi, t_max=0.5):
    """First time device torque*k <= T_resid (bisection on the profile)."""
    f = lambda t: max(prof(T0, t - td), 0.0)*k - Tres if t >= td else T0*k - Tres
    return brentq(f, td, t_max)
def toff_lin(td, r, T0=clamp, k=k_hi, Tr=Tres): return td + (min(T0, 10/k) - Tr/k)/r

def rmax_b9(T0, td, sto, model="pkg", k=1.0, lim=10.0, hi=400.0):
    f = lambda r: drop(T0, lin(r), td, sto, model=model, k=k)[0] - lim
    return brentq(f, 5.0, hi, xtol=1e-5) if f(hi) > 0 else float("inf")

# ---- claim 1: per-path drops at 40 (package model), and the 50 ms offset ----
c1 = {}
for nm, T0 in (("assist", T_assist), ("clamp", clamp)):
    c1[nm] = {kd: drop(T0, lin(40), td, sto)[0] for kd, td, sto in (("estop", 0.0, True), ("emg", t_det, False), ("comm", t_comm, False))}
c1["estop_rmax_assist"] = rmax_b9(T_assist, 0.0, True)
R["claim1"] = c1
# ---- claim 2: option 1 ----
o1 = {}
o1["emg_rmax_assist"] = rmax_b9(T_assist, t_det, False)
o1["emg_rmax_clamp"] = rmax_b9(clamp, t_det, False)
o1["comm_rmax_assist"] = rmax_b9(T_assist, t_comm, False)
for r in (60, 80):
    t = toff_lin(t_det, r)
    o1[f"r{r}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3,
                       drop_assist=drop(T_assist, lin(r), t_det)[0], drop_clamp=drop(clamp, lin(r), t_det)[0],
                       drop250_clamp=drop(clamp, lin(r), t_det, t_end=0.25)[0])
o1["sens_r60"] = {"t_det+20%": (t_lim - toff_lin(t_det*1.2, 60))*1e3, "rate-10%": (t_lim - toff_lin(t_det, 54))*1e3,
                  "Tres-50%": (t_lim - toff_lin(t_det, 60, Tr=0.25))*1e3, "+1 tick": (t_lim - toff_lin(t_det + tick, 60))*1e3,
                  "t_det+100%": (t_lim - toff_lin(t_det*2, 60))*1e3, "rate-30%": (t_lim - toff_lin(t_det, 42))*1e3}
o1["estop_r40_drop250_assist"] = drop(T_assist, lin(40), 0.0, True, t_end=0.25)[0]
R["opt1"] = o1
# ---- claim 3: option 2 (provisional ramp from first suspect sample at 1 ms) ----
o2 = {}
s_sw = t_det - tick
for ra, rb in ((10, 40), (20, 40), (10, 60)):
    p = two(ra, rb, s_sw); t = toff_prof(clamp, p, tick)
    o2[f"{ra}_{rb}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3,
                           drop=max(drop(T_assist, p, tick)[0], drop(clamp, p, tick)[0]),
                           dip_dev=ra*s_sw, dip_arm_khi=ra*s_sw*k_hi, dip_arm_k1266=ra*s_sw*k_ratio)
o2["dip_vs_Tres_arm_khi_over"] = o2["10_40"]["dip_arm_khi"] - Tres
o2["max_ra_dip_arm_le_0.5_khi"] = Tres/(s_sw*k_hi)
R["opt2"] = o2
# ---- claim 4: option 3 concave ----
o3 = {}
for rmax, c in ((100, 400), (150, 600)):
    p = concave(rmax, c); t = toff_prof(clamp, p, t_det)
    d200, w200 = drop(clamp, p, t_det); dA = drop(T_assist, p, t_det)[0]
    o3[f"c{c}_r{rmax}"] = dict(t_off_ms=t*1e3, margin_ms=(t_lim - t)*1e3, drop200=max(d200, dA), w200=w200,
                              drop250=drop(clamp, p, t_det, t_end=0.25)[0],
                              peak_slope_at_toff=min(2*c*(t - t_det), rmax))
R["opt3"] = o3
# ---- FC finding: B9 k-consistency (arm torque = k * device torque) ----
kc = {}
for k in (k_lo, 1.0, k_ratio, k_hi):
    T0d = T_assist/k                                   # arm-level assist share 5.149 -> device start
    kc[f"{k:.4f}"] = dict(estop_r40=drop(T0d, lin(40), 0.0, True, model="cons", k=k)[0],
                          comm_r40=drop(T0d, lin(40), t_comm, False, model="cons", k=k)[0],
                          emg_r40=drop(T0d, lin(40), t_det, False, model="cons", k=k)[0],
                          emg_r60=drop(T0d, lin(60), t_det, False, model="cons", k=k)[0],
                          estop_rmax=rmax_b9(T0d, 0.0, True, model="cons", k=k),
                          emg_rmax=rmax_b9(T0d, t_det, False, model="cons", k=k))
kc["emg_r60_clamp_cmd_deliv_khi"] = drop(clamp, lin(60), t_det, False, model="cons", k=k_hi, deliv=T_deliv)[0]
kc["estop_rmax_khi_equiv"] = 48.896183439/k_hi
R["k_consistency"] = kc
# ---- sensitivity of human model (package model, option 1 r=60 EMG, and e-stop r=40) ----
sv = {}
for tr in (0.15, 0.2, 0.25, 0.3):
    sv[f"t_react{tr}"] = dict(estop_r40=drop(T_assist, lin(40), 0.0, True, t_end=tr)[0],
                              emg_r60_clamp=drop(clamp, lin(60), t_det, t_end=tr)[0],
                              emg_r40_clamp=drop(clamp, lin(40), t_det, t_end=tr)[0])
R["sens_human"] = sv
json.dump(R, open("fc_out_innovator.json", "w"), indent=1)
print(json.dumps(R, indent=1))
```

Extras: `extra_flips.py` (flip points, clamp-start limits, k flips), `extra2.py` (Option 2 first-suspect sweep, t_det flips), and a deliverable-start check (e-stop 47.52, comm 50.58, e-stop@40 8.84°).
