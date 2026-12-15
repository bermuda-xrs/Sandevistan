# S-N5 §5c comparison: option (b) vs option (iv), Rev R model
Rev A, 2026-11-17. Hardware Engineer. Model: calc_SN5_benchC_rules.py (Rev R), loaded unchanged. Script: calc_SN5_5c_compare_b_vs_iv.py, output SN5_5c_compare_out.json, md built from that json by make_SN5_5c_compare_md.py.

**Integrator basis.** Every degree figure is 0.1 ms Euler (the Rev R basis) unless tagged [0.01 ms], which is 0.01 ms Euler. This script has no converged (step → 0) run. Catch-time crossings are found to the 0.1 ms step.

## 1. Model and inputs
Arm at k_hi, clamp start. Euler step: a = (k·T(t) + T_h − G_arm·sin θ − b_h·ω)/J. T(t) = clamp torque, held until the path's detect delay t_d, then ramped down at rate r, then zeroed at STO. Drop = 90° − θ at the catch time t_c. The model has no motion after the catch, so the drop at t_c is the peak angle.

| Input | (b) | (iv) |
|---|---|---|
| Nominal rate, e-stop and comm (N·m/s) | 20.00 | 19.00 |
| Slow edge −5 % (N·m/s) | 19.00 | 18.05 |
| Fast edge +5 % (N·m/s) | 21.00 | 19.95 |
| EMG rate (N·m/s) | 50 ±5 % (unchanged) | 50 ±5 % (unchanged) |
| STO band (ms) | e-stop 148–160, comm 142–160 | same |

The EMG path has no STO under D-2 = A, so its angle does not depend on STO time and is the same under (b) and (iv). E-stop at 142 ms is outside its 148 ms band edge and is shown only because the brief asked for it.

## 2. One-table comparison (worst corner = fast rate +5 %)
| Item | (b) 20 ±5 % | (iv) 19 ±5 % |
|---|---|---|
| E-stop peak at STO 142 ms (outside band), 200 / 210 ms catch (°) | 8.967 / 10.622 | 8.664 / 10.291 |
| E-stop peak at STO 148 ms, 200 / 210 ms catch (°) | 8.674 / 10.276 | 8.357 / 9.928 |
| E-stop peak at STO 150 ms, 200 / 210 ms catch (°) | 8.585 / 10.170 | 8.264 / 9.817 |
| Comm peak at STO 142 ms, 200 / 210 ms catch (°) | 8.659 / 10.290 | 8.371 / 9.975 |
| Comm peak at STO 148 ms, 200 / 210 ms catch (°) | 8.360 / 9.937 | 8.059 / 9.606 |
| Comm peak at STO 150 ms, 200 / 210 ms catch (°) | 8.270 / 9.829 | 7.964 / 9.493 |
| EMG peak, 52.5 N·m/s, no STO, 200 / 210 ms catch (°) | 7.986 / 9.614 | same |
| 210 ms margin, E-stop, at 150 / 148 ms (°) | LOST / LOST | holds / holds |
| 210 ms margin, Comm, at 150 / 142 ms (°) | holds / LOST | holds / holds |
| 210 ms margin, EMG | holds | same |
| Worst 210 ms margin, 10° − drop [0.01 ms] (°) | e-stop -0.273, comm -0.287 | e-stop 0.074, comm 0.028 |
| B9 at 200 ms catch, worst corner (pass at ≤ 10°) | PASS, max 8.674° | PASS, max 8.371° |
| Catch time at which drop reaches 10°, worst corner, e-stop / comm (ms) | 208.3 / 208.2 | 210.4 / 210.1 |
| B-A15 catch −20 % (160 ms), worst (°) | 3.971 PASS | 3.779 PASS |
| B-A15 catch +20 % (240 ms), worst (°) | 16.194 FAIL | 15.799 FAIL |
| B-A15 hold torque −20 %, 200 ms catch, worst (°) | 8.877 PASS | 8.575 PASS |
| P10 STO step limit, slow edge at early STO, e-stop / comm (N·m arm) | 5.540 / 5.811 | 5.763 / 6.020 (+4.03 % / +3.60 %) |
| Nominal STO step at 150 ms, e-stop / comm (N·m arm) | 5.241 / 5.336 | 5.479 / 5.570 (+4.54 % / +4.37 %) |
| Design change needed | None. This is D-4 as it stands. | D-2 rate change, a full §5c / P9 / P10 rerun, and a full FC check |

## 3. Peak angles, full grid (°, 0.1 ms Euler, 200 / 210 ms catch)
| Option | Path | Rate | STO 142 | STO 148 | STO 150 | STO 160 |
|---|---|---|---|---|---|---|
| (b) | estop | slow 19.00 | 8.390 / 9.991 | 8.070 / 9.614 | 7.974 / 9.498 | 7.561 / 8.994 |
| (b) | estop | nom 20.00 | 8.679 / 10.307 | 8.372 / 9.945 | 8.280 / 9.834 | 7.886 / 9.353 |
| (b) | estop | fast 21.00 | 8.967 / 10.622 | 8.674 / 10.276 | 8.585 / 10.170 | 8.210 / 9.712 |
| (b) | comm | slow 19.00 | 8.111 / 9.690 | 7.786 / 9.307 | 7.688 / 9.190 | 7.268 / 8.677 |
| (b) | comm | nom 20.00 | 8.385 / 9.990 | 8.073 / 9.622 | 7.979 / 9.509 | 7.577 / 9.019 |
| (b) | comm | fast 21.00 | 8.659 / 10.290 | 8.360 / 9.937 | 8.270 / 9.829 | 7.887 / 9.362 |
| (iv) | estop | slow 18.05 | 8.116 / 9.691 | 7.784 / 9.299 | 7.683 / 9.179 | 7.252 / 8.652 |
| (iv) | estop | nom 19.00 | 8.390 / 9.991 | 8.070 / 9.614 | 7.974 / 9.498 | 7.561 / 8.994 |
| (iv) | estop | fast 19.95 | 8.664 / 10.291 | 8.357 / 9.928 | 8.264 / 9.817 | 7.869 / 9.335 |
| (iv) | comm | slow 18.05 | 7.851 / 9.405 | 7.514 / 9.008 | 7.412 / 8.886 | 6.974 / 8.351 |
| (iv) | comm | nom 19.00 | 8.111 / 9.690 | 7.786 / 9.307 | 7.688 / 9.190 | 7.268 / 8.677 |
| (iv) | comm | fast 19.95 | 8.371 / 9.975 | 8.059 / 9.606 | 7.964 / 9.493 | 7.562 / 9.002 |
| both | EMG | 47.5 / 50 / 52.5 | no STO: 7.272 / 8.793, 7.635 / 9.213, 7.986 / 9.614 | | | |

## 4. B-A15 sensitivity (±20 %)
B-A15 is UNVERIFIED. Its parameters are: catch time t_c = 200 ms, human hold torque T_h = G_arm − k·T_0 held constant until the catch, and human damping b_h = 0. The sweep varies **one parameter at a time**, with the other at nominal, at the worst corner (fast rate, early STO edge). b_h is 0, so ±20 % leaves it at 0. It is not swept and stays an open item.

| Parameter | Value | (b) e-stop / comm (°) | (iv) e-stop / comm (°) | EMG 52.5 (°) |
|---|---|---|---|---|
| t_c | 160 ms (−20 %) | 3.971 / 3.838 | 3.779 / 3.661 | 3.177 |
| t_c | 200 ms | 8.674 / 8.659 | 8.357 / 8.371 | 7.986 |
| t_c | 210 ms | 10.276 / 10.290 | 9.928 / 9.975 | 9.614 |
| t_c | 240 ms (+20 %) | 16.092 / 16.194 | 15.653 / 15.799 | 15.512 |
| T_h × 0.8 | t_c 200 ms | 8.877 / 8.862 | 8.561 / 8.575 | 8.189 |
| T_h × 0.8 | t_c 210 ms | 10.500 / 10.514 | 10.152 / 10.200 | — |
| T_h × 1.0 | t_c 200 ms | 8.674 / 8.659 | 8.357 / 8.371 | 7.986 |
| T_h × 1.0 | t_c 210 ms | 10.276 / 10.290 | 9.928 / 9.975 | — |
| T_h × 1.2 | t_c 200 ms | 8.470 / 8.455 | 8.153 / 8.167 | 7.782 |
| T_h × 1.2 | t_c 210 ms | 10.051 / 10.066 | 9.704 / 9.751 | — |

**10° crossings, worst corner.**

| Crossing | (b) e-stop / comm | (iv) e-stop / comm | EMG 52.5 |
|---|---|---|---|
| t_c at 10°, T_h nominal (ms) | 208.3 / 208.2 | 210.4 / 210.1 | 212.2 |
| t_c at 10°, T_h × 0.8 (ms) | 207.0 / 206.9 | 209.0 / 208.8 | 210.9 |
| t_c at 10°, T_h × 1.2 (ms) | 209.6 / 209.6 | 211.7 / 211.4 | 213.5 |
| Lowest T_h scale that keeps ≤ 10°, t_c 200 ms | passes at T_h = 0 / passes at T_h = 0 | passes at T_h = 0 / passes at T_h = 0 | passes at T_h = 0 |
| Lowest T_h scale that keeps ≤ 10°, t_c 210 ms | 1.246 / 1.259 | 0.936 / 0.978 | 0.656 |

At a 200 ms catch, B9 passes on every path even with no human hold torque (scale searched over 0–3). At 210 ms, (b) needs more hold torque than nominal, and (iv) can lose 2.2–6.4 % of it before failing.

Both options fail B9 if the catch is 20 % slow (240 ms), and so does EMG, which does not depend on the option. (iv) moves the worst-corner 10° crossing by only about 1.9 ms. The ±20 % B-A15 band is ±40 ms.

## 5. What (iv) would change
- D-2 / D-4 rates: e-stop and comm go from 20 to 19.00 N·m/s nominal, ±5 % (18.05–19.95). EMG stays at 50 N·m/s.
- P10 STO step limit: e-stop 5.540 → 5.763, comm 5.811 → 6.020 N·m arm.
- Nominal STO step at 150 ms: e-stop 5.241 → 5.479, comm 5.336 → 5.570 N·m arm. STO step acceptability is still UNVERIFIED.
- Rerun needed: §5c, P9, P10, the rate rows in §4, and the T09 / B9 test numbers. Then a full FC check, not a text-only check.
- STO bands, B9 limit and catch model stay as they are.

## 6. Recommendation (engineering opinion, not a computed result; Charlie decides)
Keep (b). (iv) buys a small margin: 1.9 ms of catch time and 0.303° at the 200 ms catch. It also restores the 210 ms margin on every corner. That margin is thin, though: comm keeps only 0.028° [0.01 ms], and it is lost again at T_h × 0.8. The B-A15 uncertainty (±40 ms at ±20 %) is 21.1 times bigger than what (iv) gains, and EMG fails at 240 ms either way. The cost of (iv) is real: STO steps go up 3.60–4.54 % and it needs a full rerun and recheck. Better next step: test B-A15 (catch time and hold torque) on the bench.

Choose (iv) instead if Charlie wants the 210 ms late-catch margin to hold at every band corner as a stated rule. Then accept the larger STO step and the rerun.

## 7. Open risks
1. B-A15 human model UNVERIFIED (catch time, hold torque, b_h = 0). This dominates both options.
2. STO step acceptability UNVERIFIED (higher under (iv)).
3. Results are at k_hi only. Item 4 matches Rev Q's max over the full k sweep, so k_hi is the worst case for these corners.
4. Cross-check against Rev Q: (b) comm 142 / 210 = 10.290 vs 10.290; (iv) comm = 9.975 vs 9.975.

## Appendix: scripts
### calc_SN5_5c_compare_b_vs_iv.py
```python
"""S-N5 §5c: option (b) vs option (iv), side by side, on the Rev R model.
Loads calc_SN5_benchC_rules.py (Rev R) into a namespace, then reuses its drop model (drop_g), clamp start (c_clamp), STO step (stp)."""
import runpy, json, math, numpy as np
import pint
U = pint.UnitRegistry(); Q = U.Quantity
N = runpy.run_path("calc_SN5_benchC_rules.py", run_name="revR_model")
drop_g, c_clamp, stp, kH = N["drop_g"], N["c_clamp"], N["stp"], N["kH"]
G_arm, J_I, bI, TD, tr0 = N["G_arm"], N["J_I"], N["bI"], N["TD"], N["tr_I"]
dt0 = N["dtI"]; dlim = N["dlim"]; RQ = N["RQ"]
assert abs(tr0 - 0.200) < 1e-12 and abs(dlim - 10.0) < 1e-12

# ---------- parameter block ----------
OPT = {"b":  {"nom": 20.0, "tol": 0.05},          # D-4 (b): 20 N·m/s ±5 %, both STO paths
       "iv": {"nom": float(N["rIV"]), "tol": 0.05}}  # (iv): 19 N·m/s ±5 %
for o in OPT.values(): o["slow"] = o["nom"]*(1 - o["tol"]); o["fast"] = o["nom"]*(1 + o["tol"])
R_EMG = 50.0                                       # EMG loss rate, same in both options (D-2)
STO_MS = [142.0, 148.0, 150.0, 160.0]              # asked: 142/148/150; 160 = late band edge
BAND = {"estop": (148.0, 160.0), "comm": (142.0, 160.0)}
CATCH = {"nom": 0.200, "late10": 0.210, "m20": 0.160, "p20": 0.240}   # B-A15 catch time and ±20 %
HOLD_SCALE = [0.8, 1.0, 1.2]                       # B-A15 human hold torque ±20 %
k = kH; c0 = c_clamp(kH)

def drop_h(r, kind, sto, tr, hs=1.0, dt=dt0):
    """Same Euler model as drop_g, with the human hold torque scaled by hs (hs = 1 reproduces drop_g)."""
    td = TD[kind]; Ta0 = c0; Th = hs*(G_arm - k*Ta0); th = np.full_like(k, math.pi/2); w = np.zeros_like(k)
    for i in range(int(round(tr/dt))):
        t = i*dt; c = c0 if t < td else np.maximum(c0 - r*(t - td), 0.0); T = c
        if sto is not None and t >= sto: T = np.zeros_like(k)
        a = (k*T + Th - G_arm*np.sin(th) - bI*w)/J_I; w = w + a*dt; th = th + w*dt
    return float(np.degrees(math.pi/2 - th)[0])

def catch_at_10(r, kind, sto, hs=1.0, lo=0.15, hi=0.40, it=30):
    for _ in range(it):
        m = (lo + hi)/2
        if drop_h(r, kind, sto, m, hs) <= dlim: lo = m
        else: hi = m
    return lo

# self-check: drop_h == drop_g at hs = 1
_chk = float(drop_g(kH, 21.0, "comm", c_clamp(kH), sto=0.142, tr=0.21)[0])
assert abs(drop_h(21.0, "comm", 0.142, 0.21) - _chk) < 1e-9, (_chk,)

R = {"opts": OPT, "grid": {}, "emg": {}, "catch10": {}, "hold": {}, "steps": {}, "fine": {}}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            for s in STO_MS:
                for cn, tc in CATCH.items():
                    R["grid"][f"{on}|{kd}|{rn}|{s:.0f}|{cn}"] = drop_h(o[rn], kd, s/1000, tc)
        # catch time at which the drop reaches 10° (worst corner: fast rate, early band edge; and nominal at 150)
        R["catch10"][f"{on}|{kd}|fast_early"] = catch_at_10(o["fast"], kd, BAND[kd][0]/1000)*1000
        R["catch10"][f"{on}|{kd}|nom_150"] = catch_at_10(o["nom"], kd, 0.150)*1000
        for hs in HOLD_SCALE:
            R["hold"][f"{on}|{kd}|{hs}|200"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.200, hs)
            R["hold"][f"{on}|{kd}|{hs}|210"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.210, hs)
        # STO torque step (N·m arm): nominal at 150 ms; P10 limit = slow rate at early edge; fast edge step
        R["steps"][f"{on}|{kd}|nom150"] = float(stp(kd, o["nom"], 0.150))
        R["steps"][f"{on}|{kd}|P10"] = float(stp(kd, o["slow"], BAND[kd][0]/1000))
        R["steps"][f"{on}|{kd}|fast_early"] = float(stp(kd, o["fast"], BAND[kd][0]/1000))
        # 0.01 ms values on the 210 ms worst corner
        R["fine"][f"{on}|{kd}|fast_early_210"] = drop_h(o["fast"], kd, BAND[kd][0]/1000, 0.210, dt=dt0/10)
        R["fine"][f"{on}|{kd}|fast_150_210"] = drop_h(o["fast"], kd, 0.150, 0.210, dt=dt0/10)
# EMG: no STO on the EMG path (D-2 = A); rate 50 ±5 %, same for (b) and (iv)
for rn, r in (("slow", R_EMG*0.95), ("nom", R_EMG), ("fast", R_EMG*1.05)):
    for cn, tc in CATCH.items(): R["emg"][f"{rn}|{cn}"] = drop_h(r, "emg", None, tc)
    for hs in HOLD_SCALE: R["emg"][f"{rn}|hold{hs}"] = drop_h(r, "emg", None, 0.200, hs)
R["emg"]["catch10_fast"] = catch_at_10(R_EMG*1.05, "emg", None)*1000
R["emg"]["catch10_nom"] = catch_at_10(R_EMG, "emg", None)*1000
# derived: (iv) vs (b) changes, cross-check with Rev Q/R values
R["delta"] = {f"{kd}|{x}": (R["steps"][f"iv|{kd}|{x}"]/R["steps"][f"b|{kd}|{x}"] - 1)*100 for kd in ("estop", "comm") for x in ("nom150", "P10")}
R["xcheck"] = {"b_comm_142_210": R["grid"]["b|comm|fast|142|late10"], "revQ_b_comm": RQ["opts"]["b"]["comm_drop210_fast_early"],
               "iv_comm_142_210": R["grid"]["iv|comm|fast|142|late10"], "revQ_iv_comm": RQ["opts"]["iv"]["comm_drop210_fast_early"],
               "iv_comm_fine_margin": 10 - R["fine"]["iv|comm|fast_early_210"]}

# ---------- B-A15 crossing values (one parameter at a time, other held at nominal) ----------
def hold_at_10(r, kind, sto, tr, lo=0.0, hi=3.0, it=30):
    """Hold-torque scale hs at which the drop reaches 10° (drop falls as hs rises). Returns hs_min that still passes."""
    for _ in range(it):
        m = (lo + hi)/2
        if drop_h(r, kind, sto, tr, m) <= dlim: hi = m
        else: lo = m
    return hi
R["hold10"] = {}
for on, o in OPT.items():
    for kd in ("estop", "comm"):
        for cn in ("nom", "late10"):
            R["hold10"][f"{on}|{kd}|{cn}"] = hold_at_10(o["fast"], kd, BAND[kd][0]/1000, CATCH[cn])
        for hs in (0.8, 1.2):
            R["catch10"][f"{on}|{kd}|fast_early|hold{hs}"] = catch_at_10(o["fast"], kd, BAND[kd][0]/1000, hs)*1000
for cn in ("nom", "late10"): R["hold10"][f"emg|{cn}"] = hold_at_10(R_EMG*1.05, "emg", None, CATCH[cn])
for hs in (0.8, 1.2): R["emg"][f"catch10_fast|hold{hs}"] = catch_at_10(R_EMG*1.05, "emg", None, hs)*1000
json.dump(R, open("SN5_5c_compare_out.json", "w"), indent=1)
print("CMP", json.dumps(R, indent=1))
```
### make_SN5_5c_compare_md.py
```python
import json, datetime
R = json.load(open("SN5_5c_compare_out.json")); G = R["grid"]; O = R["opts"]
f3 = lambda x: f"{x:.3f}"; f1 = lambda x: f"{x:.1f}"; f2 = lambda x: f"{x:.2f}"
def g(o, kd, rn, s, cn): return G[f"{o}|{kd}|{rn}|{s}|{cn}"]
def st(x): return "holds" if x <= 10 else "LOST"
L = []; A = L.append
A("# S-N5 §5c comparison: option (b) vs option (iv), Rev R model")
A("Rev A, 2026-11-17. Hardware Engineer. Model: calc_SN5_benchC_rules.py (Rev R), loaded unchanged. Script: calc_SN5_5c_compare_b_vs_iv.py, output SN5_5c_compare_out.json, md built from that json by make_SN5_5c_compare_md.py.")
A("")
A("**Integrator basis.** Every degree figure is 0.1 ms Euler (the Rev R basis) unless tagged [0.01 ms], which is 0.01 ms Euler. This script has no converged (step → 0) run. Catch-time crossings are found to the 0.1 ms step.")
A("")
A("## 1. Model and inputs")
A("Arm at k_hi, clamp start. Euler step: a = (k·T(t) + T_h − G_arm·sin θ − b_h·ω)/J. T(t) = clamp torque, held until the path's detect delay t_d, then ramped down at rate r, then zeroed at STO. Drop = 90° − θ at the catch time t_c. The model has no motion after the catch, so the drop at t_c is the peak angle.")
A("")
A("| Input | (b) | (iv) |")
A("|---|---|---|")
for kd, nm in (("nom", "Nominal rate, e-stop and comm (N·m/s)"), ("slow", "Slow edge −5 % (N·m/s)"), ("fast", "Fast edge +5 % (N·m/s)")):
    A(f"| {nm} | {f2(O['b'][kd])} | {f2(O['iv'][kd])} |")
A("| EMG rate (N·m/s) | 50 ±5 % (unchanged) | 50 ±5 % (unchanged) |")
A("| STO band (ms) | e-stop 148–160, comm 142–160 | same |")
A("")
A("The EMG path has no STO under D-2 = A, so its angle does not depend on STO time and is the same under (b) and (iv). E-stop at 142 ms is outside its 148 ms band edge and is shown only because the brief asked for it.")
A("")
A("## 2. One-table comparison (worst corner = fast rate +5 %)")
A("| Item | (b) 20 ±5 % | (iv) 19 ±5 % |")
A("|---|---|---|")
for kd, nm in (("estop", "E-stop"), ("comm", "Comm")):
    for s in ("142", "148", "150"):
        tag = " (outside band)" if (kd == "estop" and s == "142") else ""
        A(f"| {nm} peak at STO {s} ms{tag}, 200 / 210 ms catch (°) | {f3(g('b',kd,'fast',s,'nom'))} / {f3(g('b',kd,'fast',s,'late10'))} | {f3(g('iv',kd,'fast',s,'nom'))} / {f3(g('iv',kd,'fast',s,'late10'))} |")
E = R["emg"]
A(f"| EMG peak, 52.5 N·m/s, no STO, 200 / 210 ms catch (°) | {f3(E['fast|nom'])} / {f3(E['fast|late10'])} | same |")
for kd, nm in (("estop", "E-stop"), ("comm", "Comm")):
    lo = "148" if kd == "estop" else "142"
    A(f"| 210 ms margin, {nm}, at 150 / {lo} ms (°) | {st(g('b',kd,'fast','150','late10'))} / {st(g('b',kd,'fast',lo,'late10'))} | {st(g('iv',kd,'fast','150','late10'))} / {st(g('iv',kd,'fast',lo,'late10'))} |")
A(f"| 210 ms margin, EMG | {st(E['fast|late10'])} | same |")
Fn = R["fine"]
A(f"| Worst 210 ms margin, 10° − drop [0.01 ms] (°) | e-stop {f3(10-Fn['b|estop|fast_early_210'])}, comm {f3(10-Fn['b|comm|fast_early_210'])} | e-stop {f3(10-Fn['iv|estop|fast_early_210'])}, comm {f3(10-Fn['iv|comm|fast_early_210'])} |")
A(f"| B9 at 200 ms catch, worst corner (pass at ≤ 10°) | PASS, max {f3(max(g('b','estop','fast','148','nom'), g('b','comm','fast','142','nom')))}° | PASS, max {f3(max(g('iv','estop','fast','148','nom'), g('iv','comm','fast','142','nom')))}° |")
C = R["catch10"]
A(f"| Catch time at which drop reaches 10°, worst corner, e-stop / comm (ms) | {f1(C['b|estop|fast_early'])} / {f1(C['b|comm|fast_early'])} | {f1(C['iv|estop|fast_early'])} / {f1(C['iv|comm|fast_early'])} |")
A(f"| B-A15 catch −20 % (160 ms), worst (°) | {f3(max(g('b','estop','fast','148','m20'), g('b','comm','fast','142','m20')))} PASS | {f3(max(g('iv','estop','fast','148','m20'), g('iv','comm','fast','142','m20')))} PASS |")
A(f"| B-A15 catch +20 % (240 ms), worst (°) | {f3(max(g('b','estop','fast','148','p20'), g('b','comm','fast','142','p20')))} FAIL | {f3(max(g('iv','estop','fast','148','p20'), g('iv','comm','fast','142','p20')))} FAIL |")
H = R["hold"]
A(f"| B-A15 hold torque −20 %, 200 ms catch, worst (°) | {f3(max(H['b|estop|0.8|200'], H['b|comm|0.8|200']))} PASS | {f3(max(H['iv|estop|0.8|200'], H['iv|comm|0.8|200']))} PASS |")
S = R["steps"]; D = R["delta"]
A(f"| P10 STO step limit, slow edge at early STO, e-stop / comm (N·m arm) | {f3(S['b|estop|P10'])} / {f3(S['b|comm|P10'])} | {f3(S['iv|estop|P10'])} / {f3(S['iv|comm|P10'])} (+{f2(D['estop|P10'])} % / +{f2(D['comm|P10'])} %) |")
A(f"| Nominal STO step at 150 ms, e-stop / comm (N·m arm) | {f3(S['b|estop|nom150'])} / {f3(S['b|comm|nom150'])} | {f3(S['iv|estop|nom150'])} / {f3(S['iv|comm|nom150'])} (+{f2(D['estop|nom150'])} % / +{f2(D['comm|nom150'])} %) |")
A("| Design change needed | None. This is D-4 as it stands. | D-2 rate change, a full §5c / P9 / P10 rerun, and a full FC check |")
A("")
A("## 3. Peak angles, full grid (°, 0.1 ms Euler, 200 / 210 ms catch)")
A("| Option | Path | Rate | STO 142 | STO 148 | STO 150 | STO 160 |")
A("|---|---|---|---|---|---|---|")
for o in ("b", "iv"):
    for kd in ("estop", "comm"):
        for rn in ("slow", "nom", "fast"):
            cells = " | ".join(f"{f3(g(o,kd,rn,s,'nom'))} / {f3(g(o,kd,rn,s,'late10'))}" for s in ("142", "148", "150", "160"))
            A(f"| ({o}) | {kd} | {rn} {f2(O[o][rn])} | {cells} |")
A(f"| both | EMG | 47.5 / 50 / 52.5 | no STO: {f3(E['slow|nom'])} / {f3(E['slow|late10'])}, {f3(E['nom|nom'])} / {f3(E['nom|late10'])}, {f3(E['fast|nom'])} / {f3(E['fast|late10'])} | | | |")
A("")
A("## 4. B-A15 sensitivity (±20 %)")
A("B-A15 is UNVERIFIED. Its parameters are: catch time t_c = 200 ms, human hold torque T_h = G_arm − k·T_0 held constant until the catch, and human damping b_h = 0. The sweep varies **one parameter at a time**, with the other at nominal, at the worst corner (fast rate, early STO edge). b_h is 0, so ±20 % leaves it at 0. It is not swept and stays an open item.")
A("")
A("| Parameter | Value | (b) e-stop / comm (°) | (iv) e-stop / comm (°) | EMG 52.5 (°) |")
A("|---|---|---|---|---|")
for cn, lab in (("m20", "160 ms (−20 %)"), ("nom", "200 ms"), ("late10", "210 ms"), ("p20", "240 ms (+20 %)")):
    A(f"| t_c | {lab} | {f3(g('b','estop','fast','148',cn))} / {f3(g('b','comm','fast','142',cn))} | {f3(g('iv','estop','fast','148',cn))} / {f3(g('iv','comm','fast','142',cn))} | {f3(E['fast|'+cn])} |")
for hs in ("0.8", "1.0", "1.2"):
    for tc in ("200", "210"):
        A(f"| T_h × {hs} | t_c {tc} ms | {f3(H[f'b|estop|{hs}|{tc}'])} / {f3(H[f'b|comm|{hs}|{tc}'])} | {f3(H[f'iv|estop|{hs}|{tc}'])} / {f3(H[f'iv|comm|{hs}|{tc}'])} | {f3(E['fast|hold'+hs]) if tc=='200' else '—'} |")
A("")
A("**10° crossings, worst corner.**")
A("")
A("| Crossing | (b) e-stop / comm | (iv) e-stop / comm | EMG 52.5 |")
A("|---|---|---|---|")
A(f"| t_c at 10°, T_h nominal (ms) | {f1(C['b|estop|fast_early'])} / {f1(C['b|comm|fast_early'])} | {f1(C['iv|estop|fast_early'])} / {f1(C['iv|comm|fast_early'])} | {f1(E['catch10_fast'])} |")
for hs in ("0.8", "1.2"):
    A(f"| t_c at 10°, T_h × {hs} (ms) | {f1(C[f'b|estop|fast_early|hold{hs}'])} / {f1(C[f'b|comm|fast_early|hold{hs}'])} | {f1(C[f'iv|estop|fast_early|hold{hs}'])} / {f1(C[f'iv|comm|fast_early|hold{hs}'])} | {f1(E[f'catch10_fast|hold{hs}'])} |")
H10 = R["hold10"]
hz = lambda x: "passes at T_h = 0" if x < 1e-6 else f3(x)
for cn, lab in (("nom", "200"), ("late10", "210")):
    A(f"| Lowest T_h scale that keeps ≤ 10°, t_c {lab} ms | {hz(H10[f'b|estop|{cn}'])} / {hz(H10[f'b|comm|{cn}'])} | {hz(H10[f'iv|estop|{cn}'])} / {hz(H10[f'iv|comm|{cn}'])} | {hz(H10[f'emg|{cn}'])} |")
A("")
hd = sorted([(1-H10['iv|estop|late10'])*100, (1-H10['iv|comm|late10'])*100])
A(f"At a 200 ms catch, B9 passes on every path even with no human hold torque (scale searched over 0–3). At 210 ms, (b) needs more hold torque than nominal, and (iv) can lose {f1(hd[0])}–{f1(hd[1])} % of it before failing.")
A("")
A(f"Both options fail B9 if the catch is 20 % slow (240 ms), and so does EMG, which does not depend on the option. (iv) moves the worst-corner 10° crossing by only about {f1(min(C['iv|estop|fast_early'],C['iv|comm|fast_early'])-min(C['b|estop|fast_early'],C['b|comm|fast_early']))} ms. The ±20 % B-A15 band is ±40 ms.")
A("")
A("## 5. What (iv) would change")
A(f"- D-2 / D-4 rates: e-stop and comm go from 20 to {f2(O['iv']['nom'])} N·m/s nominal, ±5 % ({f2(O['iv']['slow'])}–{f2(O['iv']['fast'])}). EMG stays at 50 N·m/s.")
A(f"- P10 STO step limit: e-stop {f3(S['b|estop|P10'])} → {f3(S['iv|estop|P10'])}, comm {f3(S['b|comm|P10'])} → {f3(S['iv|comm|P10'])} N·m arm.")
A(f"- Nominal STO step at 150 ms: e-stop {f3(S['b|estop|nom150'])} → {f3(S['iv|estop|nom150'])}, comm {f3(S['b|comm|nom150'])} → {f3(S['iv|comm|nom150'])} N·m arm. STO step acceptability is still UNVERIFIED.")
A("- Rerun needed: §5c, P9, P10, the rate rows in §4, and the T09 / B9 test numbers. Then a full FC check, not a text-only check.")
A("- STO bands, B9 limit and catch model stay as they are.")
A("")
A("## 6. Recommendation (engineering opinion, not a computed result; Charlie decides)")
gain_ms = min(C['iv|estop|fast_early'],C['iv|comm|fast_early'])-min(C['b|estop|fast_early'],C['b|comm|fast_early'])
gain_deg = max(g('b','estop','fast','148','nom'), g('b','comm','fast','142','nom')) - max(g('iv','estop','fast','148','nom'), g('iv','comm','fast','142','nom'))
ratio = 40.0/gain_ms
A(f"Keep (b). (iv) buys a small margin: {f1(gain_ms)} ms of catch time and {f3(gain_deg)}° at the 200 ms catch. It also restores the 210 ms margin on every corner. That margin is thin, though: comm keeps only {f3(10-Fn['iv|comm|fast_early_210'])}° [0.01 ms], and it is lost again at T_h × 0.8. The B-A15 uncertainty (±40 ms at ±20 %) is {f1(ratio)} times bigger than what (iv) gains, and EMG fails at 240 ms either way. The cost of (iv) is real: STO steps go up {f2(min(D.values()))}–{f2(max(D.values()))} % and it needs a full rerun and recheck. Better next step: test B-A15 (catch time and hold torque) on the bench.")
A("")
A("Choose (iv) instead if Charlie wants the 210 ms late-catch margin to hold at every band corner as a stated rule. Then accept the larger STO step and the rerun.")
A("")
A("## 7. Open risks")
A("1. B-A15 human model UNVERIFIED (catch time, hold torque, b_h = 0). This dominates both options.")
A("2. STO step acceptability UNVERIFIED (higher under (iv)).")
A("3. Results are at k_hi only. Item 4 matches Rev Q's max over the full k sweep, so k_hi is the worst case for these corners.")
X = R["xcheck"]
A(f"4. Cross-check against Rev Q: (b) comm 142 / 210 = {f3(X['b_comm_142_210'])} vs {f3(X['revQ_b_comm'])}; (iv) comm = {f3(X['iv_comm_142_210'])} vs {f3(X['revQ_iv_comm'])}.")
A("")
A("## Appendix: scripts")
A("### calc_SN5_5c_compare_b_vs_iv.py"); A("```python"); A(open("calc_SN5_5c_compare_b_vs_iv.py").read().rstrip()); A("```")
A("### make_SN5_5c_compare_md.py"); A("```python"); A(open("make_SN5_5c_compare_md.py").read().rstrip()); A("```")
R["derived"] = dict(emg_rates=[47.5, 50.0, 52.5], hold_scales=[0.8, 1.0, 1.2],
    margin_fine={k: 10 - v for k, v in Fn.items()}, gain_ms=gain_ms, gain_deg=gain_deg, ratio=ratio, iv_hold_headroom_pct=hd)
json.dump(R, open("SN5_5c_compare_out.json", "w"), indent=1)
open("SN5_5c_compare_b_vs_iv.md", "w").write("\n".join(L) + "\n")
```
