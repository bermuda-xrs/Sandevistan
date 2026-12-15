# FC report: HE Rev J of S-N5 Bench C rules (round 2 of 3 for the Rev I fix)
Date 2026-11-15 (KST). Fact Checker. Scope: `/workspace/exo/SN5_BenchC_rules.md` (= `_RevJ.md`, byte-identical), `run_revJ.txt`, `O["revJ"]`.

Method:
1. FC's own full check comes first: `check_benchC_rules_revJ.py`, which is the Rev I script + extra2 + a Rev J block, plus `check_revJ_extra.py`. All earlier FC values reproduce `fc_out_revI.json` (0 changes).
2. Then HE's script was re-run in `/tmp/authA8`.
3. Diffs: `diff_revJ.txt`. Outputs: `fc_out_revJ.json`, `fc_out_revJ_extra.json`, `fc_run_revJ.txt`.

All B9 drops are synthetic. **The human model is UNVERIFIED (B-A15).**

## Verdict: **FAIL**: one CRITICAL WRONG item (Option F). **FC caused it.**
- **Option F (hybrid start) is wrong.** Its ceilings (e-stop ≤39.91, comm ≤41.59, EMG ≤104.7) hold *only* if the torque command at fault onset sits exactly at the 6.304 clamp. With the drive limit working and any lower command, the same rates exceed 10°. Examples:
  - at the B9 assist share (device 3.246): e-stop 11.45°, comm 11.24°;
  - with the device at its deliverable 5.403: e-stop **13.99°**, comm **13.85°**, EMG **11.51°**.

  So the worst case with the drive limit working is the deliverable start. F collapses to B's numbers *without* B's ramp-from-delivered condition: e-stop ≤26.64, comm empty (30.40 > 28.82), EMG 39.93–76.69. **FC disclosure:** FC proposed this hybrid basis as a "missing option" in the Rev I report (fix #3, row 15) without scanning the command value. HE implemented FC's error. The FC Rev I numbers 39.91 / 41.59 / 104.7 were right only for a command of 6.304.
- Everything else checks out:
  - Every other Rev J number reproduces.
  - HE's JSON and log are byte-identical to the shipped ones.
  - JSON revI → revJ only adds `revJ`. The script change is a pure append.
  - All 10 FC fix-list items and the catch-time note are addressed.
  - The catch-time gap is pure integration error.

## Fix-list resolution (FC Rev I items)
| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | "Single rate infeasible" qualified with STO on all triggers | RESOLVED | Change log #2, §5 #0, §5c "Single shared rate" |
| 2 | B: ramp-start condition, single-fault drops, drive-limit validation, §3/§4 consequence | RESOLVED | §5c B row; §3 L150 "would become one only under D-2 Option B or F"; §4 drive-limit row |
| 3 | B9 start basis explicit; missing options added or excluded | RESOLVED in form; **F is wrong** (CRITICAL, above). D's "not covered" statement is incomplete (row 4) | §5c basis table, options D–G |
| 4 | C numbers + §2c link; same fields for options | RESOLVED; depth still uneven (rows 6–9) | §5c C row; 9 shared columns |
| 5 | A: STO step and onset timing | RESOLVED | A row: 3.902 / 3.715 N·m arm; 26.95 onset / 27.26 detection |
| 6 | e-stop 149.7 ms label | RESOLVED | "ramp; STO at 150 ms is the backstop" |
| 7 | B8 column | RESOLVED (recomputed) | 177.4 / 166.2 / 141.8 / 123.3, FC identical |
| 8 | §5 #3 at rate 40 | RESOLVED | "At rate 40 (recompute after D-2)" |
| 9 | §4 rate row; §0 human-model assumption | RESOLVED | §4 "Per-path ramp rates (D-2)"; B-A15 |
| 10 | Change log names §5 #0 and the checklist additions | RESOLVED for Rev I; repeats for Rev J (row 12) | "Rev I log, missing items" line |
| — | Catch-time note | RESOLVED | B-A15 and §5c catch-time line; values are 0.1 ms Euler (row 11) |

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §5c F, basis table "Hybrid" | F: e-stop ≤39.91, comm 30.40–41.59, EMG 39.93–104.7 with the drive limit working | **WRONG** | **CRITICAL** | `check_revJ_extra.py`: actual = min(command, 5.403), command at onset scanned 3.246–6.304. At 39.91 the e-stop drop is 11.45 / 12.68 / 13.72 / **13.99** / 13.05 / 11.25 / 10.42 / 9.999° for command 3.246 / 4.0 / 5.0 / 5.403 / 5.6 / 6.0 / 6.2 / 6.304. Comm at 41.59 peaks at 13.85°, EMG at 104.7 peaks at 11.51°. Only a command of exactly 6.304 passes | Worst case with the drive limit working = deliv start: e-stop ≤26.64, comm empty (T09 30.40 > B9 28.82), EMG 39.93–76.69. With that, F adds nothing beyond B and should be removed, or restated with these numbers. The basis-table row "Hybrid … drive limit working" is not a worst case |
| 2 | §5c E | One rate ≤25.63 passes with STO on all triggers; EMG 5.064° | VERIFIED | — | FC 25.634 (converged), EMG 5.061° (HE Euler 5.064), comm with STO 9.614°. k scan: the worst case is k_hi. Covers the clamp start, so it covers every command value | — |
| 3 | §5c B | Start condition; drive-limit-lost drops 10.31 / 10.00 / 10.67°; 210.8 ms | VERIFIED | — | FC 10.307 / 10.001 / 10.668; 210.81 ms | — |
| 4 | §5c D | Assist basis: ≤30.83 / 30.40–32.95 / ≥39.93; drive-limit lost 11.59 / 11.43°; "Against: drive-limit fault not covered" | NUMBERS VERIFIED; **"not covered" understated** | **MAJOR** | With **no fault**, a device at its deliverable 5.403 at the hold gives e-stop **11.28°** at 30.83 and comm **11.38°** at 32.95. Any command above the assist share (3.246 device at k_hi) fails at D's ceilings | Against: "torques above the assist share are not covered, even with no fault (up to 11.28 / 11.38° at the deliverable max)". The same applies to C at k_hi 1.222 (assist basis) |
| 5 | §5c | Combinations | **NOT STATED** | **MAJOR** | C at the §2c cap (k_hi 1.182) passes only on the assist basis, so it needs D's basis choice. E or A could be combined with C or G. The doc doesn't say whether options are exclusive or combinable | Add a line on which options combine (e.g. C + D, C + E) and which are exclusive |
| 6 | §5c D, F | "Drive limit lost" field | INCOMPLETE | MINOR | B lists EMG, but D and F do not. F EMG at 104.7, drive limit lost: **12.60°**. D: EMG fails above 69.55 (no upper bound stated) | Add EMG to D and F |
| 7 | §5c A, E | "Zero B9 margin" listed under Against for A and E only | ASYMMETRIC | MINOR (neutrality) | Every option's upper window end is a 10° ceiling by construction (B, D, G too). A lower rate gives margin in every option | List it for all options or none |
| 8 | §5c D | "What changes: no hardware change"; "For: no new hardware or firmware path" | INACCURATE | MINOR (neutrality) | D still needs per-path rates in firmware (comm 30.40–32.95, which is 2.54 wide). G's "narrow comm window" (2.99 wide) is listed but D's narrower one isn't | "3 rates in firmware; narrow comm window (2.54)" |
| 9 | §5c | Interaction with D-1 stated per option | PARTLY | MINOR | A, B and E say "D-1 unchanged". C says the clamp can stay. G touches D-1. D and F give no explicit D-1 statement. The global line says 2.006 A is the same in every option | Add a D-1 column (clamp / drive limit) |
| 10 | §5c G | "reverses D-1 value"; "smaller margin to need" | WORDING | MINOR | "Reverses" is loaded; "changes" is neutral. Clamp − need 0.565 is right, but the assist actually delivered is unchanged (4.888–5.403 at 2.006 A ≥ need 4.838) in every option | "changes the D-1 value 6.304 → 5.403; delivered assist unchanged" |
| 11 | §5c, B-A15 | Catch-time ceilings 37.64 / 25.63 / 20.49 / 3.050; the gap is Euler vs DOP853 | VERIFIED, pure integration error | MINOR (note) | Convergence (`catch_convergence`): Euler dt 1e-4 / 5e-5 / 1e-5 / 2e-6 → 3.0503 / 3.0590 / 3.0659 / 3.0673. Richardson 3.067643 = DOP853 (rtol 1e-8 to 1e-12) 3.067643. At 210 ms Euler converges to 20.501699 = DOP853. FC's Euler at 1e-4 reproduces HE to 1e-5, so it is the same scheme | Converged: 37.64 / 25.63 / **20.50 / 3.068**. HE's values are low by 0.04 % / 0.57 %, which is the safe side. Note that the converged figures are higher |
| 12 | Change log | Unlisted changes | 2 found | MINOR | (a) Deleted: "Not evaluated: an arm-side rate (device rate scaled by 1/k), since it needs k known at run time." That was the stated exclusion of one option, and it is now gone. (b) The new Rev J handoff-checklist items (drive-limit integrity, ramp start, fit envelope, clamp 5.403, STO step) are not in the log | Restore the arm-side-rate exclusion; list the checklist additions |
| 13 | §5c C | e ≤17.84 (1.102) / ≤38.75 (1.222); §2c cap 31.88 → k_hi 1.182; T09 196.3 / 197.4; 10/k; s_min | VERIFIED | — | FC 17.841 / 38.754; e-cap 31.875 at the 141.3 mm stop, k_hi 1.18247; 196.26 / 197.38 ms | Gap to FC 31.8: FC's Rev I figure was the cap at the exact 141.33 mm stop (31.847, truncated). 31.88 is the 141.3 mm value; FC's 1.183 was computed at 31.9. Both are right for their stop. §2c's "31.9 (31.8 at 141.33)" agrees with these after rounding |
| 14 | §5c A | Steps 3.715 (comm) / 3.902 (e-stop) N·m arm; 26.95 onset / 27.26 detection | VERIFIED | — | FC 3.7149 at 26.954 (3.716 at 26.95) / 3.9017; 26.959 / 27.267 converged (HE Euler 26.954 / 27.262, safe side) | FC's earlier 27.27 = converged; 27.26 = Euler |
| 15 | §5c E | Steps 3.902 / 4.024 / 5.935 N·m arm at 25.63 | VERIFIED | — | FC 3.902 / 4.024 / 5.934 | — |
| 16 | §5c G | ≤26.64 / 25.83–28.82 / 33.92–76.69; cost 0; margin 0.565 | VERIFIED | — | FC identical. The T09 minimum is worst at k_hi (k scan) | — |
| 17 | §6 B8, B-A15 | Hold column; B-A15 covers the human model | VERIFIED | — | FC 177.40 / 166.21 / 141.80 / 123.26 | — |
| 18 | Whole doc | Non-D-2 content | UNCHANGED | — | MD diff and JSON diff touch only the logged areas plus row 12 | — |
| 19 | All B9 | Human drop model | UNVERIFIED | MAJOR (open) | B-A15. Option A/E ceilings flip at a 200.0 ms catch | Bench T08–T10, reaction-time distribution, hold torque/b_h |

## D-2 option audit (accuracy, layout, neutrality, completeness; Charlie's decision per doc/Seren, no pick)
| Option | Numbers | Same fields / depth | Neutral wording | D-1 interaction stated | Gaps |
|---|---|---|---|---|---|
| A | OK | yes | "zero margin" listed only here and in E | yes | — |
| B | OK | yes | OK | yes | — |
| C | OK | yes | OK | yes | combination with D at the §2c cap not stated |
| D | OK | firmware change omitted | "no new firmware path" favours D | no | no-fault case above the assist share (11.28 / 11.38°); EMG drive-lost |
| E | OK | yes | "zero margin" (see A) | yes | — |
| F | **WRONG** (command-at-clamp only) | yes | — | no | collapses to the deliv basis; EMG drive-lost 12.60° |
| G | OK | yes | "reverses", "smaller margin to need" | yes (touches D-1) | — |

Not stated anywhere: combinations, and the arm-side-rate exclusion (deleted). No recommendation found.

## Fix list (for HE, round 3)
1. **Option F and the "Hybrid" basis row (CRITICAL):** remove them, or restate. With the drive limit working, the worst command is the deliverable 5.403, giving e-stop ≤26.64, comm empty (30.40 > 28.82) and EMG 39.93–76.69, i.e. B's numbers without the ramp-from-delivered condition. Update the single-rate line ("hybrid short by 39.91 vs 39.93") and the §3 L150 / §4 references to F.
2. **D (MAJOR):** add to Against: "torques above the assist share are not covered even with no fault: 11.28° e-stop / 11.38° comm at the deliverable max". Same caveat for C at k_hi 1.222.
3. **Combinations (MAJOR):** state which options can combine (e.g. C at the §2c cap needs D's basis; A/E can combine with C or G) and which are exclusive.
4. D and F "drive limit lost": add EMG (F 12.60°; D fails above 69.55). (MINOR)
5. "Zero B9 margin at the ceiling": apply to all options or none. (MINOR)
6. D: "What changes" add "3 rates in firmware; comm window 2.54 wide"; drop "no new firmware path". (MINOR)
7. Add a D-1 interaction field (clamp / drive limit) for every option, D and F included. (MINOR)
8. G wording: "changes" instead of "reverses"; note the delivered assist is unchanged. (MINOR)
9. Catch-time: optionally quote the converged values (20.50 / 3.068) or note that the Euler values are the lower, safe side. (MINOR)
10. Change log: restore or explain the deleted arm-side-rate exclusion; list the Rev J checklist additions. (MINOR)

## Top 3 problems
1. **Option F is wrong (CRITICAL; FC's own Rev I error).** Its windows assume the command sits exactly at 6.304 at fault onset. At any lower command, including the B9 assist share, the same rates give 11.45–13.99° with no fault.
2. **D understates what it doesn't cover (MAJOR).** It fails B9 with no fault whenever torque is above the assist share: 11.28 / 11.38° at the deliverable max.
3. **Combinations are not stated (MAJOR).** C at the §2c cap only works together with D's basis. Plus the open human model (B-A15): A/E ceilings have zero margin at a 200 ms catch.

FC disclosure: the hybrid-basis error originated in FC's Rev I report (row 15 and fix #3). HE implemented it as asked. No HE files edited, no messages sent.

## Appendix: check script
Full script: `/workspace/fc_check/benchC_rules/check_benchC_rules_revJ.py`. It is the Rev I script (which includes the Rev H script) with extra2 merged and a Rev J block; run with cwd `/tmp/authA2_inputs`. Reproduced below: the Rev J block and `check_revJ_extra.py`. The Rev I block is reproduced in REPORT_benchC_rules_revI.md.
```python
# REV J CHECK (FC, 2026-11-15): D-2 framing. Same model; new option numbers, convergence of the catch-time ceilings.
# =====================================================================================
Jx = {}
c0 = T0_of("clamp", khi)
# E: one rate <= 25.63 with STO 150 on all paths
for r in (25.63, I["rmax_khi"]["clamp"]["estop"], 25.6285):
    Jx[f"E_emg_drop_sto150_at_{r:.4f}"] = drop_k("emg", r, khi, "clamp", sto=0.15)
    Jx[f"E_comm_drop_sto150_at_{r:.4f}"] = drop_k("comm", r, khi, "clamp", sto=0.15)
Jx["E_emg_sto_kscan_max_drop_at_25.63"] = max(drop_k("emg", 25.63, k, "clamp", sto=0.15) for k in (1.0, 1.266, 1.45, khi))
Jx["E_comm_sto_kscan_max_drop_at_25.63"] = max(drop_k("comm", 25.63, k, "clamp", sto=0.15) for k in (1.0, 1.266, 1.45, khi))
def step_arm(kind, r, k=khi):
    td = TD[kind]; Tdev = max(c0 - r*(0.15 - td), 0.0); return Tdev, Tdev*k
Jx["steps_at_25.63"] = {kd: step_arm(kd, 25.63) for kd in ("estop", "comm", "emg")}
Jx["stepA_comm_at_26.95"] = step_arm("comm", 26.95); Jx["stepA_comm_at_26.954"] = step_arm("comm", 26.954)
Jx["A_comm_rmax_sto153"] = I["optA_comm_rmax_sto153"]
# drive limit lost (clamp start) drops at each option's max rates
Jx["B_lost"] = {kd: drop_k(kd, I["rmax_khi"]["deliv"][kd], khi, "clamp") for kd in ("estop", "comm", "emg")}
Jx["D_lost"] = {kd: drop_k(kd, I["rmax_khi"]["assist"][kd], khi, "clamp") for kd in ("estop", "comm")}
Jx["D_lost_emg_rate_limit_clamp"] = I["rmax_khi"]["clamp"]["emg"]
Jx["F_lost"] = {"estop": drop_k("estop", X["hyb_rmax_estop"], khi, "clamp"), "comm": drop_k("comm", X["hyb_rmax_comm"], khi, "clamp"),
                "emg": drop_k("emg", X["hyb_rmax_emg"], khi, "clamp")}
# C: T09 at rate 40 with lowered k_hi (clamp 6.304); 10/k; e-cap and k at the cap
for kh in (1.102, 1.222):
    Jx[f"C_T09_ms_khi_{kh}"] = (0.05 + (min(clamp, capB, 10/kh) - 0.5/kh)/40)*1e3
    Jx[f"C_10_over_k_{kh}"] = 10/kh
    ks2 = np.linspace(klo, kh, 4001); Jx[f"C_T09_worst_ms_khi_{kh}"] = max((0.05 + (min(clamp, capB, 10/k) - 0.5/k)/40)*1e3 for k in ks2)
Jx["C_ecap_analytic_141.3"] = brentq(lambda e: slo(e) - 141.3, 1, 100)
Jx["C_ecap_analytic_141.33"] = brentq(lambda e: slo(e) - 141.33, 1, 100)
Jx["C_shi_at_ecap"] = shi(Jx["C_ecap_analytic_141.3"])
for e in (31.8, 31.848, 31.88, 31.9):
    Jx[f"C_khi_at_e_{e}"] = kmax_e(e)[1]
# G: deliverable start = clamp 5.403; T09 min worst over k; clamp-need margin
Jx["G_T09_rmin_emg_worstk"] = max((min(T_del, 10/k) - 0.5/k)/0.15 for k in ks_)
Jx["G_T09_rmin_comm_worstk"] = max((min(T_del, 10/k) - 0.5/k)/0.197 for k in ks_)
Jx["G_clamp_minus_need"] = T_del - need_m
Jx["G_fwd_min_at_2.006A"] = T_del/1.05*0.95
# catch-time convergence: FC DOP853 (rtol, max_step) and HE-style semi-implicit Euler (dt)
def rmax_tr(tr, rtol, mstep):
    def d(r):
        T0 = c0; Th = Gm - khi*T0
        Tf = lambda t: 0.0 if t >= 0.15 else max(T0 - r*t, 0.0)
        s = solve_ivp(lambda t, y: [y[1], (khi*Tf(t) + Th - Gm*math.sin(y[0]))/J9], (0, tr), [math.pi/2, 0.0],
                      method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
        return math.degrees(math.pi/2 - s.y[0, -1]) - 10
    return brentq(d, 0.5, 60, xtol=1e-6)
def rmax_euler(tr, dt):
    def d(r):
        T0 = c0; Th = Gm - khi*T0; th = math.pi/2; w = 0.0
        for i in range(int(round(tr/dt))):
            t = i*dt; T = 0.0 if t >= 0.15 else max(T0 - r*t, 0.0)
            a = (khi*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
        return math.degrees(math.pi/2 - th) - 10
    return brentq(d, 0.5, 60, xtol=1e-6)
CV = {}
for tr in (0.18, 0.2, 0.21, 0.25):
    CV[f"{tr}"] = dict(dop_1e8_1e4=rmax_tr(tr, 1e-8, 1e-4), dop_1e10_1e4=rmax_tr(tr, 1e-10, 1e-4), dop_1e12_1e5=rmax_tr(tr, 1e-12, 1e-5),
                       eul_1e4=rmax_euler(tr, 1e-4), eul_5e5=rmax_euler(tr, 5e-5), eul_1e5=rmax_euler(tr, 1e-5), eul_2e6=rmax_euler(tr, 2e-6))
    e1, e2 = CV[f"{tr}"]["eul_1e5"], CV[f"{tr}"]["eul_2e6"]
    CV[f"{tr}"]["eul_richardson"] = e2 + (e2 - e1)/4      # first-order: err ~ dt, dt ratio 5
Jx["catch_convergence"] = CV
O["revJ_fc"] = Jx
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revJ.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVJ", json.dumps(Jx, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ---------------- check_revJ_extra.py ----------------
# FC Rev J extra: hybrid (Option F) and assist (Option D) ceilings vs the command value at fault onset (drive limit WORKING)
import math, json, importlib, sys
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g
clamp = 6.304260074207942; khi = 1.5862289756909156; Tdel = 5.402843601895734
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, Tc0, k=khi, t_end=0.2):
    """Command starts at Tc0 and ramps at rd from t_det; actual = min(cmd, Tdel) (drive limit working)."""
    td = TD[kind]; sto = 0.15 if kind == "estop" else None; Ta0 = min(Tc0, Tdel); Th = Gm - k*Ta0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        c = Tc0 if t < td else max(Tc0 - rd*(t - td), 0.0); return min(c, Tdel)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
o = {}
cmds = [3.2460, 4.0, 4.5, 5.0, 5.403, 5.6, 5.8, 6.0, 6.2, clamp]
o["F_estop_39.91_vs_cmd"] = {f"{c:.3f}": drop("estop", 39.91, c) for c in cmds}
o["F_comm_41.59_vs_cmd"] = {f"{c:.3f}": drop("comm", 41.59, c) for c in cmds}
o["F_emg_104.7_vs_cmd"] = {f"{c:.3f}": drop("emg", 104.7, c) for c in cmds}
o["D_estop_30.83_vs_cmd"] = {f"{c:.3f}": drop("estop", 30.83, c) for c in cmds}
o["D_comm_32.95_vs_cmd"] = {f"{c:.3f}": drop("comm", 32.95, c) for c in cmds}
o["assist_start_dev_khi"] = 0.5*Gm/khi
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revJ_extra.json", "w"), indent=1); print(json.dumps(o, indent=1))
```
