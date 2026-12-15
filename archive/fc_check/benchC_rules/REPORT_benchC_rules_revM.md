# FC full check: S-N5 Bench C rules, Rev M (round 1 of 3 for this change)
Fact Checker, 2026-11-16 (KST). Files checked: /workspace/exo/SN5_BenchC_rules.md (identical to _RevM.md), run_revM.txt, run_revM.exit, benchC_rules_out.json O["revM"].
D-2 = Option A is Charlie's decision **per doc/Seren**. I have not seen it at source.

## Verdict: **FAIL**
There is one critical WRONG item, F1. The §4 STO-timing requirement and the P9 pass criterion bound STO from the wrong side. As written, an implementation that cuts STO immediately on comm loss passes, yet it fails B9 by about 24°.

Every computed number in Rev M reproduces. HE's rerun is byte-identical. The rate choice is presented honestly as a tradeoff, and both sides of it are marked unverified. Once F1 is fixed, the expected verdict is PASS WITH UNVERIFIED ITEMS.

## Method (in order)
1. **My own full check.** check_benchC_rules_revM.py is the Rev L script plus a REV M block. It uses DOP853 with rtol 1e-10, max_step 1e-4, and a tight rerun at 1e-12 / 1e-5. It runs with cwd /tmp/authA2_inputs. The input modules are identical to /workspace/exo. All Rev I–L FC values reproduce unchanged. Outputs: fc_run_revM.txt and fc_out_revM.json (key revM_fc).
   - check_revM_stotiming.py is a standalone cross-check of the STO-timing result.
2. **HE's script, rerun in /tmp/authA11.** The JSON, run_revM.txt and run_revM.exit ("0") are all **byte-identical** to the shipped files.
   - The JSON delta against Rev L is only the added /revM block. No earlier key changed.
   - numcheck_benchC.py reports 0 misses on RevM.md (a weak check, as noted in Rev L).
3. **Diff of RevL.md against RevM.md** (diff_revM.txt), checked hunk by hunk against change-log items 1–5. See the unlogged-changes row of the table.

## Verdict table
Values at k_hi 1.5862, clamp basis, 200 ms catch unless stated. FC = converged DOP853. HE = 0.1 ms Euler.

| # | Claim | Doc | FC | Verdict |
|---|---|---|---|---|
| 1 | E-stop, rate 20: drop / margin / T09 | 8.280° / 1.720° / 150 ms (STO) | 8.277° (tight 8.277) / 1.723° / 150.0 ms; ramp alone 299.5 ms | OK. Euler reads 0.003° high (safe side); see m1 |
| 2 | Comm, rate 20, STO 150 ms from onset | 7.979° | 7.976° | OK (m1) |
| 3 | EMG, rate 50: drop / T09 / margin; window 39.93–69.55 | 7.635° / 169.8 ms / 30.2 ms | 7.635° / 169.78 ms / 30.22 ms. Window 39.927–69.552, so 50 is inside: 10.07 above the floor and 19.55 below the ceiling | OK |
| 4 | EMG 50 at k_lo and at the worst-case k for T09 | (k_lo not stated) | Worst k for T09 is k_hi (169.8 ms). At k_lo: T09 151.9 ms, drop 1.99°. The drop is worst at k_hi on every path | OK |
| 5 | Drops at a 210 ms catch | 9.834 / 9.509 / 9.213° | 9.831 / 9.507 / 9.213° | OK |
| 6 | Catch time at which the drop reaches 10° (root-found, converged) | 211.0 / 212.9 / 214.6 ms | 211.02 / **213.01** / 214.63 ms (tight run agrees to 1e-5 ms) | OK. Comm rounds to 213.0. HE bisects on the 0.1 ms Euler grid, so the doc's 212.9 sits on the safe side (m1) |
| 7 | Ceilings at 200 / 210 ms catch | 25.63 / 26.95 / 69.55; 20.49 / 21.53 / 55.02 | 25.634 / 26.959 / 69.552; 20.502 / 21.542 / 55.022 | OK. All three chosen rates are below their 210 ms ceilings |
| 8 | STO step at 20 N·m/s, and at the ceilings | 5.241 / 5.336 N·m arm (device 3.304 / 3.364); 3.902 / 3.715 | 5.2413 / 5.3365 (3.3043 / 3.3643); 3.901 / 3.714 | OK. Direction is correct: a slower ramp leaves more torque at the cut, so the step is bigger. Step = (T0 − r·(t_STO − t_det))·k_hi |
| 9 | Comm with STO 150 ms after detection (153 ms from onset) | 7.846°; ceiling 27.26 | 7.844°; 27.267 | OK. Consistent: later STO means more ramp, a smaller drop and a higher ceiling |
| 10 | §4 / P9: "STO asserted <= 150 ms from comm-loss onset" | upper bound only | Drop **rises** as STO moves earlier. At rate 20: STO at 0 / 50 / 100 / 120 ms gives 33.98 / 20.26 / 11.98 / 9.93° (comm). The earliest STO that still passes B9 is **122.4 ms (e-stop) / 119.2 ms (comm)** with a 200 ms catch, and 147.0 / 141.8 ms with a 210 ms catch | **WRONG (critical): F1** |
| 11 | STO independent of comm (P9) | required; P9 also injects a hung comm logic | No path in the doc needs comm to *trigger* STO: e-stop goes through the E chain, comm loss through the watchdog, and EMG has no STO. But the spec doesn't say the comm-loss *detector* must itself be independent of the comm logic. P9 also requires "ramp at 20 before STO" in the hung-logic case, which is only possible if the ramp runs outside the hung logic | **UNCLEAR: F2** |
| 12 | Rate choice stated as a tradeoff (catch-time margin vs STO step), both unverified | §5c "Trade-off", #0, #11 | Honest. The direction is correct: with no ramp at all the drop is 2.15° but the step is 10.0 N·m arm. B-A15 is UNVERIFIED and step acceptability is UNVERIFIED (P10). No text calls the rates optimal or verified; "Why each rate" gives only round values below the 210 ms ceilings | OK |
| 13 | Human tolerance for an STO torque step | none claimed | The doc cites no source and claims no limit. I found no primary source giving one. IEC 80601-2-78 and ISO 13482 set risk-based requirements, not a fixed N·m step (from search summaries; I have not read the standards' full text) | **UNVERIFIABLE** (correctly marked UNVERIFIED in the doc) |
| 14 | M1–M3 folded in | change-log item 4 | M1: run_revM.txt is script output only and the exit code is in .exit (0). M2: numcheck is logged with its weakness stated. M3: "5.6896" is used and 73.65 is tied to the unrounded value | OK |
| 15 | Open risks #0 and #11 | present | Numbers match rows 1–8. #0 names catch time, hold and b_h. #11 marks step acceptability UNVERIFIED. Neither mentions the lower bound on STO timing (F1) | OK, but add F1 |
| 16 | Rejected-options note against Rev L B–G | one line each | All numbers match Rev L: B 10.31 / 10.00 / 10.67°; C 18–39 mm; D 11.59 / 11.43°, 11.28 / 11.37°, window 2.544; E 3.902 / 4.024 / 5.935; G "+5 % Kt" condition. Wording comes from Rev L's Against column. Tone is neutral, but only the cons are kept | OK (m3) |
| 17 | Nothing else changed | change-log items 1–5 | Unlogged: (a) §6 T09 test line gains "At the D-2 EMG rate 50: T09 worst 169.8 ms"; (b) §6 B9 test line gains the rates and expected drops; (c) the §5c Single-shared-rate paragraph loses the STO-on-all-triggers sentence and the 2.006 A sentence, and gains "Hence per-path rates"; (d) the §5c catch-time and EMG t_det sentences gain clauses about the chosen rates. All are consistent and none changes a number | MINOR (m2) |
| 18 | D-2 / D-1 attribution | "Charlie's decision, relayed by Seren" | Stated per doc/Seren, with the Notion log not checked (B-A16) | OK |

## Sensitivities at the chosen rates (FC; k_hi, clamp start, 200 ms catch)
| Factor | Result | Note |
|---|---|---|
| k | Worst drop is at k_hi on every path. At k_lo: 2.16 / 2.08 / 1.99° | OK |
| t_det | E-stop +10 ms: 7.31°. Comm 6 ms: 7.69°. EMG +20 % / +50 %: 6.23 / 4.44°, with T09 179.8 / 194.8 ms. EMG t_det can reach 80.2 ms before T09 fails | A later detection lowers the drop but eats into the T09 margin |
| Catch time | 180 / 210 / 220 / 250 ms → e-stop 5.68 / 9.83 / **11.55** / 17.73°; comm 5.43 / 9.51 / **11.21** / 17.31°; EMG 4.99 / 9.21 / **10.96** / 17.21° | Fails at 220 ms. B-A15 is UNVERIFIED |
| b_h (N·m·s/rad) | 0.5 / 1 / 2 lowers the drops (e-stop 7.74 / 7.26 / 6.44°) | b_h = 0 is the conservative case |
| Weaker human hold (new) | At k_hi the human carries only 0.297 N·m of the arm load. A hold deficit of **0.50 / 0.59 / 0.69 N·m arm** brings the drop to 10° | B9 margin is very sensitive to the "hold constant" assumption in B-A15; worth stating in #0 (m4) |
| Rate tolerance ±10 % | E-stop 7.67–8.89°, comm 7.39–8.56°, EMG 6.90–8.32°. EMG at −10 % gives T09 183.1 ms | OK |
| Drive limit lost, primary working (start 5.6896) | 8.07 / 7.77 / 7.56° | Lower than the clamp basis, so covered |
| Kt +5 % on a torque-command clamp (start 6.619, upper bound) | 8.38 / 8.08 / 7.65°; T09 150 / 150 / 176.1 ms; step 5.74 / 5.84 N·m arm | Doesn't bind as a single fault (the primary caps the start at 5.69), and passes anyway. The step bound in P10 would then be exceeded by about 0.5 N·m |
| Deliverable start 5.403 (no fault) | 7.97 / 7.67 / 7.50° | OK |

## Fix list
- **F1 (critical, WRONG): give STO a time window, not only an upper bound.** This applies to §4 (Comm watchdog → STO), P9, the change-log item 3 wording, and the e-stop STO timing (E chain, P6/P8).
  - Later STO lowers the B9 drop. Earlier STO raises both the drop and the step.
  - At rate 20, B9 needs t_STO ≥ 122.4 ms (e-stop) / 119.2 ms (comm) with a 200 ms catch, and ≥ 147.0 / 141.8 ms if the 210 ms catch margin the rates were chosen for is to hold.
  - The upper bound comes from T09 (≤ 200 ms including current decay), not from B9.
  - Suggested text: "STO asserted at 150 ms (−0 / +X ms) from onset; never before 147 ms (e-stop) / 142 ms (comm)". Alternatively, state the lower bound and add a P9 pass line: "STO not before …".
  - P10's step limit catches an early STO today only indirectly, and that limit may be relaxed after human acceptance.
- **F2 (major, clarity): independence of the watchdog and the ramp.** State that the comm-loss watchdog runs independently of the comm-handling logic (for example a hardware timer on frame arrival), since a hung comm logic can't detect its own loss.
  - State which controller runs the 20 N·m/s ramp in the hung-logic case.
  - If the ramp is lost, STO at 150 ms gives a 2.15° drop (B9 still passes) but a **10.0 N·m arm step**, about twice P10's 5.336 limit. P9 and P10 need a defined expectation for that case.
- **m1 (minor): quote converged values or label the Euler ones.** Converged values are 8.277 / 7.976° and a comm catch time of 213.0 ms; the doc quotes the 0.1 ms Euler values (8.280 / 7.979 / 212.9) to 3 decimals or 0.1 ms. These sit on the safe side by 0.003° and 0.06 ms, so either label them "0.1 ms Euler" or quote the converged values.
- **m2 (minor): log the four unlogged edits in row 17.**
- **m3 (minor, optional): add a pointer to the pros.** The rejected-options note keeps only the cons. Add "pros: see Rev L §5c options table" so the record stays neutral.
- **m4 (minor, optional): put the hold sensitivity in #0.** A 0.50 N·m arm hold deficit at k_hi uses up the e-stop B9 margin.

## Top 3 problems
1. **F1:** the STO timing spec is bounded from the wrong side. As written, an immediate STO (33.98° drop) passes §4 / P9.
2. **F2:** the spec doesn't require the comm watchdog itself to be independent of the comm logic, and the hung-logic case expects a ramp that hung logic can't deliver (10.0 N·m step if it is missing).
3. **The B9 margin rests entirely on B-A15 (UNVERIFIED).** It fails at a 220 ms catch or with a 0.5 N·m weaker hold. The chosen rates are stated honestly as unverified, but the margin is thin in human terms.

## Unverified items (carried over, plus Rev M additions)
- B-A15 human drop model, 200 ms catch, hold constant, b_h = 0: **UNVERIFIED**.
- STO torque step acceptability (5.241 / 5.336 N·m arm): **UNVERIFIABLE** from any cited source; needs human/clinical acceptance (P10).
- §2c end stops; E chain timing (P6/P8); the ±2 % specs; x_act; the 70 N forearm value: **UNVERIFIED** (unchanged).
- Comm watchdog timing and STO independence: required specs, not yet tested (P9).
- D-2 = Option A, and D-1: per doc/Seren.

## Files
- Report: /workspace/fc_check/benchC_rules/REPORT_benchC_rules_revM.md
- FC scripts: check_benchC_rules_revM.py (full check) and check_revM_stotiming.py (STO-timing cross-check)
- FC output: fc_run_revM.txt, fc_out_revM.json
- md diff: diff_revM.txt
- HE rerun: /tmp/authA11

## Appendix A: REV M block of check_benchC_rules_revM.py
(The full script is the Rev L script with its output paths renamed, plus this block. Run with python3 and cwd /tmp/authA2_inputs; it takes about 13 minutes.)
```python
# =====================================================================================
# REV M FULL CHECK (FC, 2026-11-15): D-2 = Option A (per doc/Seren), design rates 20 / 20 / 50 N*m/s
# Model as Rev I-L (FC DOP853): T device torque, ramp on T, arm = k*T, clamp start T0 = min(6.304, 7.899, 10/k)
# =====================================================================================
M = {}
RATES = {"estop": 20.0, "comm": 20.0, "emg": 50.0}
STO = {"estop": 0.15, "comm": 0.15, "emg": None}
def dropM(kind, r, k, T0, t_end=0.2, tdet=None, sto="dflt", bh=0.0, dTh=0.0, rtol=1e-10, mstep=1e-4):
    td = TD[kind] if tdet is None else tdet; s_ = STO[kind] if sto == "dflt" else sto
    Th = (Gm - k*T0) - dTh                         # human hold torque (constant until catch); dTh>0 = weaker hold (N*m arm). At k_hi the human share is only Gm-10 = 0.297
    def Tf(t):
        if s_ is not None and t >= s_: return 0.0
        return T0 if t < td else max(T0 - r*(t - td), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tf(t) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
    return math.degrees(math.pi/2 - sol.y[0, -1])
Tcl = lambda k: min(clamp, capB, 10/k); Tasf = lambda k: min(Tas/k, clamp, capB, 10/k)
def rmaxM(kind, k, T0, **kw):
    f = lambda r: dropM(kind, r, k, T0, **kw) - 10
    return float("inf") if f(400) <= 0 else brentq(f, 1.0, 400.0, xtol=1e-5)
def tcatch(kind, r, k, T0, **kw):
    f = lambda t: dropM(kind, r, k, T0, t_end=t, **kw) - 10
    return brentq(f, 0.2, 0.4, xtol=1e-7)
def t09M(kind, r, k, T0, tdet=None, sto="dflt"):
    td = TD[kind] if tdet is None else tdet; s_ = STO[kind] if sto == "dflt" else sto
    t = td + (T0 - 0.5/k)/r
    return min(t, s_) if s_ is not None else t
kscan = np.linspace(klo, khi, 241)
M["table"] = {}
for kd, r in RATES.items():
    row = {}
    row["drop200_clamp_khi"] = dropM(kd, r, khi, Tcl(khi)); row["drop200_assist_khi"] = dropM(kd, r, khi, Tasf(khi))
    row["drop200_clamp_khi_tight"] = dropM(kd, r, khi, Tcl(khi), rtol=1e-12, mstep=1e-5)
    dk = [dropM(kd, r, k, Tcl(k)) for k in kscan]; row["drop200_clamp_worstk"] = max(dk); row["k_worst"] = float(kscan[int(np.argmax(dk))])
    row["drop200_clamp_klo"] = dropM(kd, r, klo, Tcl(klo))
    row["drop210_clamp_khi"] = dropM(kd, r, khi, Tcl(khi), t_end=0.21)
    row["ceil200"] = rmaxM(kd, khi, Tcl(khi)); row["ceil210"] = rmaxM(kd, khi, Tcl(khi), t_end=0.21)
    row["tcatch10_ms"] = tcatch(kd, r, khi, Tcl(khi))*1e3
    row["tcatch10_ms_tight"] = brentq(lambda t: dropM(kd, r, khi, Tcl(khi), t_end=t, rtol=1e-12, mstep=1e-5) - 10, 0.2, 0.4, xtol=1e-8)*1e3
    t9 = [t09M(kd, r, k, Tcl(k)) for k in kscan]; row["T09_ms_worstk"] = max(t9)*1e3; row["T09_k_worst"] = float(kscan[int(np.argmax(t9))])
    row["T09_ms_ramp_only_khi"] = t09M(kd, r, khi, Tcl(khi), sto=None)*1e3
    if STO[kd] is not None:
        row["sto_step_dev"] = max(0.0, Tcl(khi) - r*(STO[kd] - TD[kd])); row["sto_step_arm"] = row["sto_step_dev"]*khi
        rc = row["ceil200"]; row["sto_step_arm_at_ceil"] = max(0.0, Tcl(khi) - rc*(STO[kd] - TD[kd]))*khi
    M["table"][kd] = row
M["emg_T09_floor_worstk"] = max((Tcl(k) - 0.5/k)/(0.2 - TD["emg"]) for k in kscan)
M["emg_T09_klo_ms"] = t09M("emg", 50, klo, Tcl(klo))*1e3
M["comm_drop_sto_from_det"] = dropM("comm", 20, khi, Tcl(khi), sto=0.153)
M["comm_ceil_sto_from_det"] = rmaxM("comm", khi, Tcl(khi), sto=0.153)
# STO timing: drop vs t_STO at rate 20 (earlier STO -> bigger step, bigger drop?) and earliest t_STO keeping drop <= 10
M["sto_time_scan"] = {kd: {f"{ts*1000:.0f}": dropM(kd, 20, khi, Tcl(khi), sto=ts) for ts in (0.0, 0.05, 0.10, 0.12, 0.13, 0.14, 0.145, 0.15, 0.153, 0.16, 0.18, 0.2)} for kd in ("estop", "comm")}
M["sto_earliest_ms"] = {kd: brentq(lambda ts: dropM(kd, 20, khi, Tcl(khi), sto=ts) - 10, 0.0, 0.15, xtol=1e-7)*1e3 for kd in ("estop", "comm")}
M["sto_step_vs_t"] = {kd: {f"{ts*1000:.0f}": max(0.0, Tcl(khi) - 20*(ts - TD[kd]))*khi for ts in (0.05, 0.10, 0.13, 0.15)} for kd in ("estop", "comm")}
# sensitivities at the chosen rates (k_hi, clamp start unless stated)
S = {}
S["tdet"] = {"estop_+10ms": dropM("estop", 20, khi, Tcl(khi), tdet=0.010), "comm_x2(6ms)": dropM("comm", 20, khi, Tcl(khi), tdet=0.006),
             "emg_+20%": dropM("emg", 50, khi, Tcl(khi), tdet=0.060), "emg_+50%": dropM("emg", 50, khi, Tcl(khi), tdet=0.075),
             "emg_T09_ms_+20%": max(t09M("emg", 50, k, Tcl(k), tdet=0.060) for k in kscan)*1e3,
             "emg_T09_ms_+50%": max(t09M("emg", 50, k, Tcl(k), tdet=0.075) for k in kscan)*1e3,
             "emg_tdet_max_T09_ms": (0.2 - max((Tcl(k) - 0.5/k)/50 for k in kscan))*1e3}
S["catch"] = {kd: {f"{tc*1000:.0f}": dropM(kd, r, khi, Tcl(khi), t_end=tc) for tc in (0.18, 0.2, 0.21, 0.22, 0.25)} for kd, r in RATES.items()}
S["bh"] = {kd: {f"{b}": dropM(kd, r, khi, Tcl(khi), bh=b) for b in (0.0, 0.5, 1.0, 2.0)} for kd, r in RATES.items()}
S["hold_human_share_khi"] = Gm - khi*Tcl(khi)
S["hold_deficit"] = {kd: {f"{h}": dropM(kd, r, khi, Tcl(khi), dTh=h) for h in (0.0, 0.1, 0.25, 0.5)} for kd, r in RATES.items()}
S["hold_deficit_at_10deg"] = {kd: brentq(lambda h: dropM(kd, r, khi, Tcl(khi), dTh=h) - 10, 0.0, 5.0, xtol=1e-6) for kd, r in RATES.items()}
S["rate_tol"] = {kd: {f"{f:+.0%}": dropM(kd, r*(1+f), khi, Tcl(khi)) for f in (-0.10, 0.10)} for kd, r in RATES.items()}
S["emg_rate_tol_T09_ms_-10%"] = max(t09M("emg", 45, k, Tcl(k)) for k in kscan)*1e3
# drive limit lost, primary working: start capped at slip max 5.6896 (below clamp at k_hi -> drops lower); Kt +5 % on a torque-command clamp (6.619) as double-fault upper bound
slip = 5.689596
S["slipcap"] = {kd: dropM(kd, r, khi, min(slip, Tcl(khi))) for kd, r in RATES.items()}
S["Kt+5_clamp_6.619"] = {kd: dropM(kd, r, khi, clamp*1.05) for kd, r in RATES.items()}
S["Kt+5_clamp_T09_ms"] = {kd: t09M(kd, r, khi, clamp*1.05)*1e3 for kd, r in RATES.items()}
S["Kt+5_sto_step_arm"] = {kd: max(0.0, clamp*1.05 - 20*(0.15 - TD[kd]))*khi for kd in ("estop", "comm")}
S["deliv_start_5.403"] = {kd: dropM(kd, r, khi, min(T_del, 10/khi)) for kd, r in RATES.items()}
M["sens"] = S
O["revM_fc"] = M
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revM.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVM", json.dumps(M, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))
```

## Appendix B: check_revM_stotiming.py (standalone STO-timing cross-check; constants rounded)
```python
import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J9=0.333137; Gm=1.050008*9.80665; khi=1.58623; T0=min(6.304,10/khi)
def drop(r,td,sto,te=0.2):
    Th=Gm-khi*T0
    def Tf(t):
        if sto is not None and t>=sto: return 0
        return T0 if t<td else max(T0-r*(t-td),0)
    s=solve_ivp(lambda t,y:[y[1],(khi*Tf(t)+Th-Gm*math.sin(y[0]))/J9],(0,te),[math.pi/2,0],method="DOP853",rtol=1e-10,atol=1e-12,max_step=1e-4)
    return math.degrees(math.pi/2-s.y[0,-1])
for ts in (0.0,0.05,0.1,0.13,0.14,0.15,0.153):
    print(ts, drop(20,0,ts), drop(20,0.003,ts))
print("earliest", brentq(lambda t:drop(20,0,t)-10,0,0.15), brentq(lambda t:drop(20,0.003,t)-10,0,0.15))
print(drop(50,0.05,None))
print("no ramp STO150", drop(0,0,0.15), "comm", drop(0,0.003,0.15))
print("no ramp STO150 catch at", brentq(lambda te: drop(1e-9,0,0.15,te)-10,0.15,0.4))
print("earliest@210", brentq(lambda t:drop(20,0,t,0.21)-10,0,0.15), brentq(lambda t:drop(20,0.003,t,0.21)-10,0,0.15))
for ts in (0.14,0.145):
    print("catch10 at sto",ts, brentq(lambda te: drop(20,0,ts,te)-10,0.18,0.4), brentq(lambda te: drop(20,0.003,ts,te)-10,0.18,0.4))
```
