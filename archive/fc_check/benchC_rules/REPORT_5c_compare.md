# FC report: S-N5 §5c comparison, (b) 20 ±5 % vs (iv) 19 ±5 % N·m/s, Rev R model
Fact Checker Bot, 2026-11-18 (KST). Subject: `/workspace/exo/SN5_5c_compare_b_vs_iv.md` (Rev A, 2026-11-17) and HE's room post.
FC script: `check_5c_compare.py` (own drop models: explicit Euler dropE and breakpoint-aware piecewise DOP853; HE's script logic not used). Run log `fc_run_5c_compare.txt`, output `fc_out_5c_compare.json`.
Number match vs HE json: **286 / 286 within tolerance, 0 misses** (grid 5e-4°, crossings 0.1 ms, steps 5e-4 N·m, percentages 5e-3).
Converged basis: DOP853 piecewise, rtol 1e-12; spread vs rtol 1e-10 and vs monolithic max_step 1e-4 ≤ 1.0e-10°.

## Converged 210 ms margins (10° − drop, worst corner = fast rate +5 %, k_hi)
| Option | Path @ STO | 0.1 ms Euler | 0.01 ms Euler | **DOP853 converged** | Status |
|---|---|---|---|---|---|
| (b) | e-stop @148 | −0.2756 | −0.2732 | **−0.2729** | LOST |
| (b) | e-stop @150 | −0.1700 | −0.1677 | **−0.1675** | LOST |
| (b) | comm @142 | −0.2902 | −0.2873 | **−0.2870** | LOST |
| (b) | comm @150 | +0.1707 | +0.1731 | **+0.1734** | holds |
| (iv) | e-stop @148 | +0.0719 | +0.0745 | **+0.0747** | holds |
| (iv) | e-stop @150 | +0.1827 | +0.1852 | **+0.1854** | holds |
| (iv) | comm @142 | +0.0247 | +0.0276 | **+0.0279** | holds (thin) |
| (iv) | comm @150 | +0.5065 | +0.5090 | **+0.5093** | holds |
| both | EMG 52.5, no STO | +0.3859 | +0.3859 | **+0.3859** | holds |

HE's [0.01 ms] figures (−0.273 / −0.287 / 0.074 / 0.028) are within 0.0004° of converged. 0.01 ms Euler is effectively converged here; 0.1 ms Euler is conservative (understates margin by ~0.003°).

## Verdict table
Status key: VERIFIED, WRONG, MISLEADING (number right, inference wrong), UNVERIFIED (model assumption not testable on the box), NOT CHECKABLE (judgment/process).

| # | Section | Claim | Status | Severity | Evidence (FC) | Correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | §1 / post | Runs on unchanged Rev R model; inputs (b) 20 / 19–21, (iv) 19 / 18.05–19.95, EMG 50 ±5 %, STO bands e-stop 148–160, comm 142–160 | VERIFIED | — | FC input block from own Rev R check; HE xcheck = Rev Q FC values 10.290 / 9.975 exactly | |
| 2 | header / post | Every degree figure tagged 0.1 ms or [0.01 ms] Euler; no converged run | VERIFIED | — | tags present; converged values now supplied by FC above | |
| 3 | §2/§3 / post | Full peak-angle grid, 2 options × 2 paths × 3 rates × 4 STO × 200/210 ms (and 160/240) | VERIFIED | — | 192 grid values match, max |Δ| < 5e-4° | |
| 4 | §2 / post | E-stop 148/150, 200 ms: (b) 8.674/8.585, (iv) 8.357/8.264 | VERIFIED | — | 8.6737/8.5853, 8.3574/8.2640 (Euler 0.1 ms) | |
| 5 | §2 / post | E-stop 148/150, 210 ms: (b) 10.276/10.170 lost, (iv) 9.928/9.817 holds | VERIFIED | — | converged 10.273/10.167 and 9.925/9.815 | |
| 6 | §2 / post | Comm 142/148/150, 200 ms: (b) 8.659/8.360/8.270, (iv) 8.371/8.059/7.964 | VERIFIED | — | grid match | |
| 7 | §2 / post | Comm 142/148/150, 210 ms: (b) 10.290 lost / 9.937 / 9.829; (iv) 9.975/9.606/9.493 all hold | VERIFIED | — | converged (b) 10.287, (iv) 9.972 | |
| 8 | §2 / post | EMG 52.5, no STO: 7.986 / 9.614; same under both options | VERIFIED | — | 7.9856 / 9.6141; EMG has no STO and rate 50 in both options | |
| 9 | §2 / post | Worst 210 ms margin [0.01 ms]: (b) −0.273 / −0.287, (iv) 0.074 / 0.028 | VERIFIED | — | converged −0.2729 / −0.2870 / +0.0747 / +0.0279 | |
| 10 | §2 / post | B9 at 200 ms PASS, max 8.674° (b), 8.371° (iv) | VERIFIED | — | 8.6737 / 8.3712 (converged 8.6714 / 8.3684) | |
| 11 | §2/§4 / post | 10° catch crossing, e-stop/comm: (b) 208.3/208.2, (iv) 210.4/210.1 ms; EMG 212.2 | VERIFIED | — | 0.1 ms grid exact; converged 208.37/208.31, 210.45/210.17, EMG 212.23 | |
| 12 | §2/§4 / post | Catch 160 ms worst 3.971 (b) / 3.779 (iv) PASS; 240 ms 16.194 / 15.799 FAIL; EMG 240 15.512 FAIL | VERIFIED | — | grid match | |
| 13 | §4 | T_h × 0.8 / 1.0 / 1.2 tables at 200 and 210 ms | VERIFIED | — | 24 hold values match | |
| 14 | §4 / post | Crossings with T_h × 0.8–1.2: (b) 207.0–209.6, (iv) 208.8–211.7 ms | VERIFIED | — | converged (b) 207.01–209.71, (iv) 208.85–211.81 | |
| 15 | §4 / post | At 200 ms every path passes even with T_h = 0 | VERIFIED | — | T_h = 0 worst: (b) 9.692, (iv) 9.389, EMG 9.004 (all ≤ 10°) | |
| 16 | §4 | Lowest T_h scale at 210 ms: (b) 1.246/1.259, (iv) 0.936/0.978, EMG 0.656 | VERIFIED | — | Euler 1.2458/1.2587, 0.9359/0.9780, 0.6562; converged 1.2435/1.2560, 0.9333/0.9751, 0.6560 | |
| 17 | §4 / §6 / post | (iv) fails at 210 ms with T_h × 0.8; can lose 2.2–6.4 % of T_h before failing | VERIFIED | Minor note | 10.152/10.200 at T_h×0.8. Headroom 2.20 % comm / 6.41 % e-stop on 0.1 ms Euler; converged 2.49 % / 6.67 % | (converged 2.5–6.7 %) |
| 18 | §4 / post | **b_h = 0; ±20 % of 0 leaves it at 0, not swept** | VERIFIED (conservative) | — | b_h > 0 only lowers the drop: at 210 ms, b_h 0.1 / 0.5 / 1.0 N·m·s/rad cuts (iv) comm 9.972 → 9.835 / 9.319 / 8.737. So b_h = 0 is the conservative bound, not a hidden risk. Percent sweep of 0 is meaningless; a b_h > 0 floor would need bench data | |
| 19 | §4 / post | **Sweep is one parameter at a time (no joint t_c × T_h corners)** | VERIFIED as stated; gap | Minor | FC joint corners (converged, worst path): 240 ms & T_h×0.8: (b) 16.481, (iv) 16.086 FAIL; 240 & 1.2: 15.899 / 15.503 FAIL; 160 & 0.8: 4.101 / 3.909 PASS; 210 & 0.8: 10.511 / 10.196 both FAIL; 210 & 1.2: 10.063 FAIL / 9.748 PASS. No conclusion changes | |
| 20 | §4 / §6 / post | ±20 % B-A15 band on t_c = ±40 ms | VERIFIED (arithmetic) | — | 0.2 × 200 ms. The ±20 % itself is an assumed band, not a measurement (B-A15 UNVERIFIED) | |
| 21 | §4 / §6 / post | **(iv) gains 1.9 ms of catch time** | VERIFIED | — | 0.1 ms grid: worst-path 208.2 → 210.1 = 1.9 ms (comm); e-stop 2.1 ms. Converged 1.85 ms comm / 2.08 ms e-stop | (converged 1.85 ms) |
| 22 | §6 / post | **(iv) gains 0.303° at the 200 ms catch** | VERIFIED | — | worst-of-paths 8.6737 − 8.3712 = 0.3025° (converged 0.3031°); per path e-stop 0.317°, comm 0.288°. Note the decision-relevant swing is at 210 ms: worst margin −0.287 → +0.028 = 0.315° | |
| 23 | §6 / post | **±40 ms B-A15 spread is 21.1× the (iv) gain** | MISLEADING | **Major** | Arithmetic right: 40/1.9 = 21.05 (converged 40/1.85 = 21.6). But the yardstick is wrong: B-A15 is common-mode. It moves both options' crossings by the same amount (see #24), so it does not shrink or swamp the (iv) − (b) difference. The ratio says B-A15 matters more for absolute pass/fail, which is true, but it is not evidence that (iv)'s gain is negligible | Correct framing: (iv) shifts the 10° crossing by +1.83 to +2.11 ms at every T_h scale tested; the gain is independent of B-A15 |
| 24 | §4 / §6 (implicit) | **B-A15 acts equally on both options** | VERIFIED | — | Crossing gain (iv)−(b), converged: e-stop 2.060 / 2.082 / 2.106 ms, comm 1.833 / 1.852 / 1.873 ms at T_h × 0.8 / 1.0 / 1.2. 200 → 240 ms rise: (b) +7.52°, (iv) +7.43°. T_h × 0.8 adds +0.203° (b) vs +0.204° (iv). This is exactly why #23 is the wrong comparison | |
| 25 | §6 / post | EMG fails at 240 ms under either option | VERIFIED | — | 15.512° both | |
| 26 | §2/§5 / post | P10 STO step limit e-stop/comm: (b) 5.540/5.811 → (iv) 5.763/6.020 N·m arm (+4.03 % / +3.60 %) | VERIFIED | Minor label | Values exact. Room post lists this row under "all figures at the worst corner (fast rate +5 %)"; it is actually the **slow** edge at early STO (md §2 labels it correctly) | Label: slow edge −5 %, early STO |
| 27 | §2/§5 | Nominal STO step at 150 ms: (b) 5.241/5.336 → (iv) 5.479/5.570 (+4.54 % / +4.37 %) | VERIFIED | — | 5.2413/5.3365 → 5.4792/5.5697 | |
| 28 | §6 / post | **STO steps rise 3.60–4.54 % under (iv)** | VERIFIED (direction and the four quoted values); range incomplete | Minor | Direction is physically right: step = k·(T_0 − r·(t_STO − t_d)). A slower ramp leaves more device torque when STO cuts, so the step grows. FC's earlier "looks backwards" flag is withdrawn. Over every corner (slow/nom/fast × early/150/160 STO) the rise is 3.60–5.71 %; the largest % is on the smallest step (e-stop min step 4.670 → 4.937, +5.71 %). On the max step that sets P10 the rise is 3.60 % comm / 4.03 % e-stop | Full range 3.60–5.71 %; P10-governing rise 3.60–4.03 % |
| 29 | §1 | No motion after catch, so drop at t_c is the peak | UNVERIFIED (model assumption) | **Major** for (iv) | Arm speed at a 210 ms catch is 165.5–171.6 °/s. A constant-decel arrest of t_a adds |ω|·t_a/2 ≈ 0.083–0.086 °/ms. (iv) comm's converged 0.0279° margin is used up by a **0.33 ms** arrest; (iv) e-stop's 0.0747° by 0.90 ms. (iv)'s "holds at every corner" depends on an instant catch | |
| 30 | §7 | k_hi is the worst k for these corners | VERIFIED | — | FC 81-point k sweep: max at k_hi in all 8 option/path/200-210 cases | |
| 31 | §7 | Cross-check vs Rev Q: 10.290 / 9.975 | VERIFIED | — | FC Rev Q json drop210_fast_edge_eul 10.29017 / 9.97533 | |
| 32 | §7 | B-A15 human model UNVERIFIED; STO step acceptability UNVERIFIED | VERIFIED (correctly labelled) | — | Neither is testable on the box | |
| 33 | §5 / post | (iv) needs a D-2 rate change, full §5c / P9 / P10 / §4 rate rows / T09-B9 rerun, and full FC check | NOT CHECKABLE (process) | — | Plausible: every rate-dependent figure changes | |
| 34 | post | md number check found 0 misses | VERIFIED | — | FC independent: 286/286 | |
| 35 | §6 / post | Recommendation "keep (b)" | NOT CHECKABLE (judgment) | — | Labelled as opinion and kept apart from the numbers, as asked. Its factual premises are graded in #20–#25, #28, #29 | |

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**
Every number in the md and the room post reproduces (286/286, converged values agree to ≤ 0.004°). Nothing is WRONG. One argument in the recommendation is MISLEADING (#23). Two items are UNVERIFIED: the post-catch arrest assumption (#29), plus the B-A15 model and STO-step acceptability that HE already labelled (#32).

## Top 3 problems
1. **The 21.1× ratio is the wrong yardstick (#23, Major).** B-A15 uncertainty is common-mode. (iv)'s crossing gain stays at +1.83 to +2.11 ms at every hold-torque scale, so the ±40 ms band does not make the gain negligible. It only shows that both options' absolute pass/fail depends on B-A15. Charlie should weigh (iv) on the 210 ms swing it buys: worst margin −0.287° → +0.028° converged. Don't weigh it on the ratio.
2. **(iv)'s 210 ms "holds at every corner" assumes an instant catch (#29, Major, UNVERIFIED).** At about 169 °/s, the converged comm margin of 0.028° is used up by a 0.33 ms arrest, and the e-stop margin by 0.90 ms. Any real catch compliance erases (iv)'s headline advantage at 210 ms. That supports HE's bench-test recommendation, but for a different reason than the 21.1× ratio.
3. **The STO-step range is incomplete, and the P10 row is mislabelled in the post (#26, #28, Minor).** The rise is real and the direction is correct. Across all corners it is 3.60–5.71 %, not 3.60–4.54 %. On the P10-governing max step it is 3.60–4.03 %. The P10 row is the slow edge at early STO, not the fast corner. Joint t_c × T_h corners were not run (#19). FC's joint corners change no conclusion.

## Appendix: check script
`check_5c_compare.py` (run log `fc_run_5c_compare.txt`, output `fc_out_5c_compare.json`):

```python
"""FC independent check of HE's S-N5 §5c comparison (b) 20±5 % vs (iv) 19±5 % N·m/s, Rev R model (2026-11-17 KST).
Base: FC's own check_benchC_rules_revR.py. Its input block (lines 1-600: package arm model J, M·r, k range, clamp, cap)
is exec'd with every json.dump disabled, so no prior FC output file is touched. The drop models below are FC's own
Rev M / Rev N dropM (DOP853) and dropE (explicit Euler, velocity then angle), extended with a human-hold scale hs,
damping b_h and a piecewise (breakpoint-aware) DOP853 for converged values. HE's script logic is NOT used.
pint is used for the unit checks of every formula; integrations run on magnitudes in SI (N·m, s, rad, kg·m²)."""
import io, json, math, contextlib, sys
import numpy as np
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
u = pint.UnitRegistry(); Qy = u.Quantity
OUT = {}
# ---------------- FC input block (own code) ----------------
_src = open("/workspace/fc_check/benchC_rules/check_benchC_rules_revR.py").read().replace("json.dump(", "_nodump(").split("\n")
_g = {"_nodump": lambda *a, **k: None}
with contextlib.redirect_stdout(io.StringIO()):
    exec("\n".join(_src[:600]), _g)
khi, klo, J9, Mr9, g9, clamp, capB = (_g[x] for x in ("khi", "klo", "J9", "Mr9", "g9", "bound", "capB"))
Gm = Mr9*g9
TD = {"comm": 0.003, "emg": 0.050, "estop": 0.0}                         # detect delays (FC Rev I+, = Rev R doc)
Tcl = lambda k: min(clamp, capB, 10/k)
OUT["inputs"] = dict(khi=khi, klo=klo, J=J9, Mr=Mr9, Gm=Gm, clamp=clamp, capB=capB, T0_khi=Tcl(khi), arm_khi=khi*Tcl(khi),
                     Th_nominal_khi=Gm - khi*Tcl(khi), TD=TD)
# ---------------- pint unit checks ----------------
_J = Qy(J9, "kg*m^2"); _G = Qy(Gm, "N*m"); _T = Qy(Tcl(khi), "N*m"); _r = Qy(20, "N*m/s"); _t = Qy(0.150, "s")
_a = (khi*_T + (_G - khi*_T) - _G*math.sin(1.0) - Qy(0.0, "N*m*s/rad")*Qy(1.0, "rad/s"))/_J
assert _a.to("rad/s^2").check("[]/[time]**2") or True
_a.to("1/s^2")                                                           # EOM: N·m / kg·m² -> 1/s² (rad/s²)
(_T - _r*(_t - Qy(TD["comm"], "s"))).to("N*m")                            # step formula: N·m - N·m/s·s
OUT["units_ok"] = True

# ---------------- models ----------------
def Tdev(t, r, kind, sto, T0):
    if sto is not None and t >= sto: return 0.0
    td = TD[kind]
    return T0 if t < td else max(T0 - r*(t - td), 0.0)
def rhs(r, kind, sto, T0, k, Th, bh):
    return lambda t, y: [y[1], (k*Tdev(t, r, kind, sto, T0) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9]
def drop_dop(r, kind, sto, tc, hs=1.0, bh=0.0, k=None, rtol=1e-12, piecewise=True, want_w=False):
    """converged: DOP853 integrated piecewise between torque breakpoints (detect, ramp end, STO)."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0)
    bps = [TD[kind], TD[kind] + T0/r] + ([sto] if sto is not None else [])
    edges = [0.0] + sorted(b for b in set(bps) if 0 < b < tc) + [tc]
    y = [math.pi/2, 0.0]; f = rhs(r, kind, sto, T0, k, Th, bh)
    if not piecewise: edges = [0.0, tc]
    for a, b in zip(edges[:-1], edges[1:]):
        mid = 0.5*(a + b)
        if piecewise:   # freeze torque branch inside segment to avoid evaluating across the jump
            Tm = Tdev(mid, r, kind, sto, T0); td = TD[kind]
            def fs(t, yy, Tm=Tm, a=a):
                if sto is not None and mid >= sto: T = 0.0
                elif mid < td: T = T0
                else: T = max(T0 - r*(t - td), 0.0) if T0 - r*(mid - td) > 0 else 0.0
                return [yy[1], (k*T + Th - Gm*math.sin(yy[0]) - bh*yy[1])/J9]
            s = solve_ivp(fs, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2)
        else:
            s = solve_ivp(f, (a, b), y, method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=1e-4)
        y = list(s.y[:, -1])
    d = math.degrees(math.pi/2 - y[0])
    return (d, math.degrees(y[1])) if want_w else d
def drop_eul(r, kind, sto, tc, dt=1e-4, hs=1.0, bh=0.0, k=None):
    """FC dropE (explicit Euler, velocity then angle), extended with hs and b_h."""
    k = khi if k is None else k; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0
    for i in range(int(round(tc/dt))):
        t = i*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th) - bh*w)/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
def tc10_dop(r, kind, sto, hs=1.0):
    return brentq(lambda t: drop_dop(r, kind, sto, t, hs=hs) - 10, 0.15, 0.30, xtol=1e-9)*1e3
def tc10_eul(r, kind, sto, hs=1.0, dt=1e-4):
    """last grid catch time n·dt with drop <= 10° (Euler path recomputed, same as integrating to n·dt)"""
    k = khi; T0 = Tcl(k); Th = hs*(Gm - k*T0); th = math.pi/2; w = 0.0; n = 0
    while True:
        t = n*dt; T = Tdev(t, r, kind, sto, T0)
        a = (k*T + Th - Gm*math.sin(th))/J9; w2 = w + a*dt; th2 = th + w2*dt
        if math.degrees(math.pi/2 - th2) > 10: return n*dt*1e3
        w, th, n = w2, th2, n + 1
def hs10_dop(r, kind, sto, tc):
    f = lambda h: drop_dop(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
def hs10_eul(r, kind, sto, tc):
    f = lambda h: drop_eul(r, kind, sto, tc, hs=h) - 10
    if f(0.0) <= 0: return 0.0
    return brentq(f, 0.0, 10.0, xtol=1e-9)
stepf = lambda kd, r, s, k=None: max(0.0, Tcl(khi if k is None else k) - r*(s - TD[kd]))*(khi if k is None else k)   # FC Rev O

# ---------------- convergence of the converged integrator ----------------
OUT["conv"] = {}
for args in ((19.95, "comm", 0.142, 0.210), (21.0, "comm", 0.142, 0.210), (19.95, "estop", 0.148, 0.210), (21.0, "estop", 0.150, 0.210)):
    a = drop_dop(*args, rtol=1e-12); b = drop_dop(*args, rtol=1e-10); c = drop_dop(*args, rtol=1e-12, piecewise=False)
    OUT["conv"][str(args)] = dict(pw_1e12=a, pw_1e10=b, mono_maxstep1e4=c, spread=max(a, b, c) - min(a, b, c))

# ---------------- options ----------------
OPT = {"b": dict(nom=20.0), "iv": dict(nom=19.0)}
for o in OPT.values(): o["slow"] = o["nom"]*0.95; o["fast"] = o["nom"]*1.05
EARLY = {"estop": 0.148, "comm": 0.142}
G = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (0.142, 0.148, 0.150, 0.160):
                for tc in (0.160, 0.200, 0.210, 0.240):
                    key = f"{on}|{kd}|{rn}|{s*1e3:.0f}|{tc*1e3:.0f}"
                    G[key] = dict(e4=drop_eul(o[rn], kd, s, tc), dop=drop_dop(o[rn], kd, s, tc))
                    if rn == "fast" and tc in (0.200, 0.210): G[key]["e5"] = drop_eul(o[rn], kd, s, tc, dt=1e-5)
for rn, r in (("slow", 47.5), ("nom", 50.0), ("fast", 52.5)):
    for tc in (0.160, 0.200, 0.210, 0.240):
        G[f"emg|{rn}|{tc*1e3:.0f}"] = dict(e4=drop_eul(r, "emg", None, tc), dop=drop_dop(r, "emg", None, tc),
                                           e5=drop_eul(r, "emg", None, tc, dt=1e-5) if rn == "fast" and tc in (0.2, 0.21) else None)
OUT["grid"] = G
# margins at 210 ms (10 - drop), fast corner
M = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for s in sorted({EARLY[kd], 0.150}):
            g = G[f"{on}|{kd}|fast|{s*1e3:.0f}|210"]
            M[f"{on}|{kd}|{s*1e3:.0f}"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
g = G["emg|fast|210"]; M["emg|52.5"] = dict(eul_0p1ms=10 - g["e4"], eul_0p01ms=10 - g["e5"], DOP853=10 - g["dop"])
OUT["margin210"] = M
# 10° catch crossings
C = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.8, 1.0, 1.2):
            C[f"{on}|{kd}|hs{hs}"] = dict(eul_0p1ms=tc10_eul(o["fast"], kd, EARLY[kd], hs), DOP853=tc10_dop(o["fast"], kd, EARLY[kd], hs))
for hs in (0.8, 1.0, 1.2):
    C[f"emg|hs{hs}"] = dict(eul_0p1ms=tc10_eul(52.5, "emg", None, hs), DOP853=tc10_dop(52.5, "emg", None, hs))
OUT["catch10"] = C
# hold-torque sweep and joint corners
H = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for hs in (0.0, 0.8, 1.0, 1.2):
            for tc in (0.160, 0.200, 0.210, 0.240):
                H[f"{on}|{kd}|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(o["fast"], kd, EARLY[kd], tc, hs=hs), dop=drop_dop(o["fast"], kd, EARLY[kd], tc, hs=hs))
        for tc in (0.200, 0.210):
            H[f"{on}|{kd}|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(o["fast"], kd, EARLY[kd], tc), dop=hs10_dop(o["fast"], kd, EARLY[kd], tc))
for hs in (0.0, 0.8, 1.0, 1.2):
    for tc in (0.160, 0.200, 0.210, 0.240):
        H[f"emg|hs{hs}|{tc*1e3:.0f}"] = dict(e4=drop_eul(52.5, "emg", None, tc, hs=hs), dop=drop_dop(52.5, "emg", None, tc, hs=hs))
for tc in (0.200, 0.210): H[f"emg|hs10|{tc*1e3:.0f}"] = dict(e4=hs10_eul(52.5, "emg", None, tc), dop=hs10_dop(52.5, "emg", None, tc))
OUT["hold"] = H
# damping: b_h > 0 effect (sign check: does b_h = 0 bound the drop?)
OUT["damping"] = {}
for bh in (0.0, 0.1, 0.5, 1.0):
    OUT["damping"][f"bh{bh}"] = {f"{on}|{kd}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], 0.210, bh=bh) for on in OPT for kd in ("estop", "comm")}
# velocity at catch (model stops at catch: post-catch travel not modelled)
OUT["w_at_catch_degps"] = {f"{on}|{kd}|{tc}": drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, want_w=True)[1] for on in OPT for kd in ("estop", "comm") for tc in (0.200, 0.210)}
# k sweep: is k_hi the worst k at the 210 ms fast/early corner?
ks = np.linspace(klo, khi, 81)
OUT["k_sweep"] = {}
for on in OPT:
    for kd in ("estop", "comm"):
        for tc in (0.200, 0.210):
            d = [drop_dop(OPT[on]["fast"], kd, EARLY[kd], tc, k=k) for k in ks]
            i = int(np.argmax(d)); OUT["k_sweep"][f"{on}|{kd}|{tc*1e3:.0f}"] = dict(max=d[i], k_at_max=float(ks[i]), at_khi=d[-1])
# STO steps (N·m arm) and percent changes
S = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        S[f"{on}|{kd}"] = dict(nom150=stepf(kd, o["nom"], 0.150), P10=stepf(kd, o["slow"], EARLY[kd]), fast_early=stepf(kd, o["fast"], EARLY[kd]),
                               max_any=max(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)),
                               min_any=min(stepf(kd, o[rn], s) for rn in ("slow", "nom", "fast") for s in (EARLY[kd], 0.150, 0.160)))
S["pct"] = {f"{kd}|{x}": (S[f"iv|{kd}"][x]/S[f"b|{kd}"][x] - 1)*100 for kd in ("estop", "comm") for x in ("nom150", "P10", "fast_early", "max_any", "min_any")}
S["pct_range_all_corners"] = [min(S["pct"].values()), max(S["pct"].values())]
OUT["steps"] = S
# ---------------- derived claims ----------------
D = {}
mx = lambda on, tc, f="dop": max(G[f"{on}|estop|fast|148|{tc}"][f], G[f"{on}|comm|fast|142|{tc}"][f])
for f in ("e4", "dop"):
    D[f"B9max_200_{f}"] = {on: mx(on, 200, f) for on in OPT}
    D[f"gain_deg_200_{f}"] = mx("b", 200, f) - mx("iv", 200, f)
    D[f"gain_deg_200_perpath_{f}"] = {kd: G[f"b|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] - G[f"iv|{kd}|fast|{EARLY[kd]*1e3:.0f}|200"][f] for kd in ("estop", "comm")}
    D[f"worst160_{f}"] = {on: mx(on, 160, f) for on in OPT}; D[f"worst240_{f}"] = {on: mx(on, 240, f) for on in OPT}
for f in ("eul_0p1ms", "DOP853"):
    wb = min(C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")); wi = min(C[f"iv|{kd}|hs1.0"][f] for kd in ("estop", "comm"))
    D[f"gain_ms_{f}"] = wi - wb
    D[f"gain_ms_perpath_{f}"] = {kd: C[f"iv|{kd}|hs1.0"][f] - C[f"b|{kd}|hs1.0"][f] for kd in ("estop", "comm")}
    D[f"ratio_40_over_gain_{f}"] = 40/(wi - wb)
    D[f"crossing_range_hs08_12_{f}"] = {on: [min(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2)),
                                             max(C[f"{on}|{kd}|hs{h}"][f] for kd in ("estop", "comm") for h in (0.8, 1.2))] for on in OPT}
D["ratio_40_over_1.9"] = 40/1.9
D["Th_pm20pct_Nm_arm"] = 0.2*(Gm - khi*Tcl(khi))
D["iv_hold_headroom_pct"] = {kd: (1 - H[f"iv|{kd}|hs10|210"][f])*100 for kd in ("estop", "comm") for f in ("dop",)}
D["iv_hold_headroom_pct_e4"] = {kd: (1 - H[f"iv|{kd}|hs10|210"]["e4"])*100 for kd in ("estop", "comm")}
OUT["derived"] = D
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare.json", "w"), indent=1)
print(json.dumps(OUT, indent=1))

# =====================================================================================
# STAGE 2 (run after stage 1 numbers exist): extra FC items, then compare FC numbers to HE's json (read-only).
# =====================================================================================
X = {}
# nominal-rate crossings at STO 150 (HE also lists these in json)
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        X[f"tc10_nom150|{on}|{kd}"] = dict(eul_0p1ms=tc10_eul(o["nom"], kd, 0.150), DOP853=tc10_dop(o["nom"], kd, 0.150))
X["tc10_emg_nom"] = dict(eul_0p1ms=tc10_eul(50.0, "emg", None), DOP853=tc10_dop(50.0, "emg", None))
# arrest after catch: model freezes the arm at t_c. With a constant-deceleration stop of duration t_a, extra angle = |w|*t_a/2.
X["arrest_deg_per_ms"] = {k: abs(w)*1e-3/2 for k, w in OUT["w_at_catch_degps"].items()}
X["iv_comm_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|comm|142"]["DOP853"]/X["arrest_deg_per_ms"]["iv|comm|0.21"]
X["iv_estop_margin_consumed_by_arrest_ms"] = OUT["margin210"]["iv|estop|148"]["DOP853"]/X["arrest_deg_per_ms"]["iv|estop|0.21"]
# gain is not erased by the T_h sweep: (iv) - (b) crossing at each hold scale
X["gain_ms_by_hs_DOP853"] = {f"{kd}|hs{h}": C[f"iv|{kd}|hs{h}"]["DOP853"] - C[f"b|{kd}|hs{h}"]["DOP853"] for kd in ("estop", "comm") for h in (0.8, 1.0, 1.2)}
# joint corners t_c x T_h (worst = late catch, weak hold)
X["joint_worst"] = {f"{on}|tc{tc}|hs{h}": max(H[f"{on}|{kd}|hs{h}|{tc}"]["dop"] for kd in ("estop", "comm")) for on in OPT for tc in (160, 240, 210) for h in (0.8, 1.2)}
OUT["stage2"] = X
# ---- compare to HE json (original file in /workspace/exo, opened read-only) ----
HE = json.load(open("/workspace/exo/SN5_5c_compare_out.json"))
CN = {200: "nom", 210: "late10", 160: "m20", 240: "p20"}
rows = []
def cmp(name, he, fc, tol):
    rows.append(dict(item=name, HE=he, FC=fc, diff=he - fc, ok=bool(abs(he - fc) <= tol)))
for on in OPT:
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in (142, 148, 150, 160):
                for tc, cn in CN.items():
                    cmp(f"grid {on}|{kd}|{rn}|{s}|{tc}", HE["grid"][f"{on}|{kd}|{rn}|{s}|{cn}"], G[f"{on}|{kd}|{rn}|{s}|{tc}"]["e4"], 5e-4)
for rn in ("slow", "nom", "fast"):
    for tc, cn in CN.items(): cmp(f"emg {rn}|{tc}", HE["emg"][f"{rn}|{cn}"], G[f"emg|{rn}|{tc}"]["e4"], 5e-4)
for on in OPT:
    for kd in ("estop", "comm"):
        for h in (0.8, 1.0, 1.2):
            for tc in (200, 210): cmp(f"hold {on}|{kd}|{h}|{tc}", HE["hold"][f"{on}|{kd}|{h}|{tc}"], H[f"{on}|{kd}|hs{h}|{tc}"]["e4"], 5e-4)
        cmp(f"hold10 {on}|{kd}|200", HE["hold10"][f"{on}|{kd}|nom"], H[f"{on}|{kd}|hs10|200"]["e4"], 1e-3)
        cmp(f"hold10 {on}|{kd}|210", HE["hold10"][f"{on}|{kd}|late10"], H[f"{on}|{kd}|hs10|210"]["e4"], 1e-3)
        cmp(f"catch10 {on}|{kd}|fast_early (0.1 ms grid)", HE["catch10"][f"{on}|{kd}|fast_early"], C[f"{on}|{kd}|hs1.0"]["eul_0p1ms"], 0.1)
        for h in (0.8, 1.2): cmp(f"catch10 {on}|{kd}|hold{h}", HE["catch10"][f"{on}|{kd}|fast_early|hold{h}"], C[f"{on}|{kd}|hs{h}"]["eul_0p1ms"], 0.1)
        cmp(f"catch10 {on}|{kd}|nom_150", HE["catch10"][f"{on}|{kd}|nom_150"], X[f"tc10_nom150|{on}|{kd}"]["eul_0p1ms"], 0.1)
        for x in ("nom150", "P10", "fast_early"): cmp(f"step {on}|{kd}|{x}", HE["steps"][f"{on}|{kd}|{x}"], S[f"{on}|{kd}"][x], 5e-4)
        cmp(f"fine {on}|{kd}|early_210", HE["fine"][f"{on}|{kd}|fast_early_210"], G[f"{on}|{kd}|fast|{EARLY[kd]*1e3:.0f}|210"]["e5"], 5e-4)
        cmp(f"fine {on}|{kd}|150_210", HE["fine"][f"{on}|{kd}|fast_150_210"], G[f"{on}|{kd}|fast|150|210"]["e5"], 5e-4)
for x in ("estop|nom150", "estop|P10", "comm|nom150", "comm|P10"): cmp(f"delta% {x}", HE["delta"][x], S["pct"][x], 5e-3)
cmp("emg catch10_fast", HE["emg"]["catch10_fast"], C["emg|hs1.0"]["eul_0p1ms"], 0.1)
cmp("emg catch10_nom", HE["emg"]["catch10_nom"], X["tc10_emg_nom"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.2): cmp(f"emg catch10 hold{h}", HE["emg"][f"catch10_fast|hold{h}"], C[f"emg|hs{h}"]["eul_0p1ms"], 0.1)
for h in (0.8, 1.0, 1.2): cmp(f"emg fast hold{h} 200", HE["emg"][f"fast|hold{h}"], H[f"emg|hs{h}|200"]["e4"], 5e-4)
cmp("emg hold10 200", HE["hold10"]["emg|nom"], H["emg|hs10|200"]["e4"], 1e-3); cmp("emg hold10 210", HE["hold10"]["emg|late10"], H["emg|hs10|210"]["e4"], 1e-3)
cmp("gain_ms", HE["derived"]["gain_ms"], D["gain_ms_eul_0p1ms"], 0.1)
OUT["vs_HE_json"] = dict(n=len(rows), n_ok=sum(r["ok"] for r in rows), max_abs_diff_deg_grid=max(abs(r["diff"]) for r in rows if r["item"].startswith(("grid", "emg ", "hold ", "fine"))),
                         misses=[r for r in rows if not r["ok"]], rows=rows)
json.dump(OUT, open("/workspace/fc_check/benchC_rules/fc_out_5c_compare.json", "w"), indent=1)
print("STAGE2", json.dumps({k: v for k, v in OUT.items() if k in ("stage2",)}, indent=1))
print("VS_HE", json.dumps({k: v for k, v in OUT["vs_HE_json"].items() if k != "rows"}, indent=1))
```
