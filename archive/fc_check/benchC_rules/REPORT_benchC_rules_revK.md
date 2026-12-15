# FC report: HE Rev K of S-N5 Bench C rules (round 3 of 3, FINAL)
Date 2026-11-15 (KST). Fact Checker. Scope: `/workspace/exo/SN5_BenchC_rules.md` (= `_RevK.md`, byte-identical), `run_revK.txt`, `O["revK"]`.

Method:
1. FC's own full check first: `check_benchC_rules_revK.py`, which is the Rev J script plus a Rev K block, and `check_revK_extra.py`. All earlier FC values reproduce `fc_out_revJ.json` (0 changes).
2. Then HE's script was re-run in `/tmp/authA9`.
3. Diffs: `diff_revK.txt`. Outputs: `fc_out_revK.json`, `fc_out_revK_extra.json`, `fc_run_revK.txt`.

All B9 drops are synthetic. **The human model (B-A15, catch at exactly 200 ms) is UNVERIFIED, and the doc labels it so:** B-A15 row, §5c catch-time line "B-A15 and the 200 ms catch remain UNVERIFIED", and §5 #0.

## Verdict: **PASS WITH UNVERIFIED ITEMS**
- **Reruns and diffs:**
  - HE's rerun JSON and log are byte-identical to the shipped ones.
  - JSON revJ → revK only adds `revK`, and the script change is a pure append.
  - Rev J's md is unchanged since FC's review.
- **Fix list:** all 10 Rev J items are resolved, and every new number reproduces.
- **No CRITICAL WRONG or UNSAFE item remains.**
- **Two MAJOR open items, both accuracy problems in the D-2 framing that err on the conservative side:**
  1. The combination rule wrongly says C at the §2c cap works only with D.
  2. G's "covered" claim needs an implementation qualifier.
- **Three MINOR items.**

## Rev J fix-list resolution
| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | F and hybrid removed, reason in §5c; single-rate line and §3/§4 say B only | RESOLVED | §5c L332 removal note (13.99 / 13.85 / 11.51°, FC 13.987 / 13.848 / 11.512). Single-rate line lists assist / deliv / clamp only. §3 L159 "only under D-2 Option B"; §4 "under B". Checklist "(B)". Grep: "hybrid", 39.91, 41.59 and 104.7 appear only in the change logs (L3, L14) and the L332 removal note. "F" elsewhere is force or "Rev F" |
| 2 | D no-fault exposure; C caveat | RESOLVED | D Against: 11.28 / 11.37°. Converged at the exact ceilings (30.8254 / 32.9456): 11.2789 / 11.3745, so **11.28 / 11.37 are the correct roundings**. FC's Rev J 11.38 was computed at the rounded rate 32.95 (11.3759). HE's Euler 11.3745 agrees. C at 1.222: 10.80 / 10.36 (FC 10.8017 / 10.3583). At the cap (1.1824): 10.45 / 10.02 (FC 10.4528 / 10.0236) |
| 3 | Combinations | RESOLVED in form; **one rule WRONG** (row 1 below) | Deliv flips 1.131 / 1.180 (FC 1.13111 / 1.17965) |
| 4 | D drive-limit lost EMG | RESOLVED | "EMG passes up to 69.55, fails above" (FC 69.5525) |
| 5 | Zero B9 margin stated once for all | RESOLVED | Options header: "every option has zero B9 margin at its ceiling". Removed from A and E Against |
| 6 | D: 3 rates, 2.544 window | RESOLVED | FC 2.5444. "no new hardware or firmware path" removed |
| 7 | D-1 field on every option | RESOLVED; all accurate | A / D / E: 6.304 and 2.006 A unchanged. B: value unchanged, becomes a safety bound. C: 10/k_hi 9.074 / 8.183 > 7.899, clamp can stay. G: 6.304 → 5.403, 2.006 A not re-derived. All correct |
| 8 | G wording neutral | RESOLVED | "changes the D-1 value"; Against "D-1 value changes; comm window 25.83–28.82" |
| 9 | Euler catch-time values on the safe side | RESOLVED | "sit at or below FC's converged values": true (37.638 / 25.629 / 20.494 / 3.050 vs 37.639 / 25.634 / 20.502 / 3.068) |
| 10 | Arm-side-rate note restored; change log complete | RESOLVED, with 2 small unlisted edits (row 5) | §5c "Not evaluated: an arm-side rate…" is back. "Rev J log, missing items" line added |

## Verdict table (open items and checks)
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §5c Combinations | "C at the §2c cap (k_hi 1.182) works only with D's basis" | **WRONG as stated** (true only for C's own single rate 40 without STO) | **MAJOR** | FC at k 1.1824, clamp basis: e-stop ceiling 36.79, comm 38.88 (38.69 with STO), EMG T09 min 39.21. So **C + E** (one rate ≤36.79 with STO on all triggers) and **C + A** (per-path: e-stop ≤36.79, comm ≤38.69 with STO, EMG ≥39.21) both work at the cap. The rule wrongly excludes valid combinations | "C at the §2c cap with one rate 40 and no STO works only on D's basis. With A or E, the cap works at those options' rates recomputed at k 1.182 (e-stop ≤36.79, comm+STO ≤38.69; FC)" |
| 2 | §5c G | Drive limit lost: "covered (clamp = 5.403)" | CONDITIONAL; condition unstated | **MAJOR** | 5.403 is the deliverable at the +5 % torque-constant tolerance. A firmware *torque* clamp of 5.403 converted with nominal Kt gives up to 5.673 actual when the drive limit is lost. At G's ceilings that drops 10.09° (e-stop), 10.00° (comm), 10.22° (EMG) | Add the condition: "clamp applied so actual ≤5.403 at +5 % Kt (e.g. as a 2.006 A current clamp in firmware). Otherwise drive-limit-lost drops 10.09 / 10.00 / 10.22°". Add it to G's "Must validate" |
| 3 | §5c basis table, "Drive limit lost" column | Clamp start 6.304 is "reachable only with the drive limit lost, then a trigger" | **INACCURATE but conservative** | MINOR | With the drive limit lost and the primary limiter working, forward joint torque is capped at the primary slip maximum, 5.690 (§3: slip 5.148–5.690). Reaching 6.304 also needs the primary seized, and then E trips at ≤6.113 (§3b). Drops at a 5.690 start: B 10.10 / 10.00 / 10.24° (doc 10.31 / 10.00 / 10.67); D 11.38 / 11.41° (doc 11.59 / 11.43). A/E ceilings would be 26.32 / 27.68 (doc 25.63 / 26.95). **No conclusion flips:** B is still at or over 10°, D still fails, A/E/G stay covered. Tolerance on the 6.304 command is moot for the same reason | Note: "6.304 is an upper bound. With the primary working, the drive-limit-lost start is ≤5.690 (single fault); 6.304 needs a primary seize as well, where E trips first." Or recompute the column at 5.690 |
| 4 | §5c A vs B/D | Against "3 rates to set and test" listed for A only | ASYMMETRIC | MINOR (neutrality) | B and D also need 3 per-path rates (D lists them under What changes; B lists none) | List it for A, B and D alike, or for none |
| 5 | Change log | Unlisted edits | 2 small | MINOR | (a) A's Against gained "3 rates to set and test" (row 4). (b) The Deliv basis row gained "drive limit working". Both consistent, neither logged | Log them |
| 6 | §5c A–E, G | Numbers | VERIFIED | — | All unchanged from Rev J (FC-verified) or new and verified above | — |
| 7 | §5c | Same fields, comparable depth, neutral, no pick | VERIFIED, apart from rows 1, 2 and 4 | — | 10 shared columns including D-1. No recommending words. "For/Against" are balanced, 1–3 items each | — |
| 8 | Whole doc | Other numbers vs JSON | VERIFIED | — | MD diff touches only the logged §5c / §3 / §4 / checklist / header lines. JSON outside `revK` is unchanged. Earlier numbers were FC-verified in rounds Rev G to Rev J | — |
| 9 | B-A15, §5c | Human model and 200 ms catch labelled UNVERIFIED | VERIFIED | MAJOR (open, by nature) | B-A15 row, §5c, §5 #0 | Bench T08–T10 per path at k 1.0 / 1.266 / 1.586, reaction-time distribution, hold torque / b_h |

## Combination logic check
- **Bases are exclusive:** correct. One B9 start definition at a time.
- **A and E exclusive:** acceptable. A superset ("STO on all triggers with per-path rates") is not listed, but it adds nothing over E's one rate.
- **G + A / G + E:** valid. A lower start only helps (not computed).
- **G + B:** correctly excluded, because G gives B's windows without the drive-limit reliance.
- **G + D:** adds nothing, since D's exposure is at the deliverable maximum, which equals G's clamp. Not listed, which is fine.
- **C + any basis:** valid. But "at the cap only with D" is wrong (row 1): C + A and C + E work at the cap.
- **C + G:** valid, not stated; covered by "C with any basis".

## Remaining open problems (for Seren / Charlie; FC makes no D-2 pick)
1. Combination rule: C at the §2c cap also works with A or E (MAJOR, row 1).
2. G's "covered" claim needs the clamp implemented so actual ≤5.403 at +5 % Kt (MAJOR, row 2).
3. The drive-limit-lost column uses 6.304, which overstates the single fault because the primary caps it at 5.690. This is conservative and changes no conclusion (MINOR, row 3).
4. "3 rates" Against only on A (MINOR); two unlogged edits (MINOR).
5. Open by nature: the B9 human model (B-A15), with zero margin at every option's ceiling at a 200 ms catch.
6. Carried over from earlier rounds, outside D-2: end-stop cases (§2c), E chain timing (P6/P8), the ±2 % specs, x_act, the 70 N forearm value, and the T09 0.274 ms margin at rate 40 (it changes with D-2).

## Top 3 problems
1. **The combination rule wrongly limits C at the §2c cap to D's basis.** C + E (one rate ≤36.79 with STO) and C + A also work at k_hi 1.182.
2. **G's drive-limit-lost "covered" depends on how the 5.403 clamp is implemented.** A nominal-Kt torque clamp allows 5.673 actual, which drops 10.09 / 10.00 / 10.22°.
3. **The B9 human model is UNVERIFIED.** Every option sits at exactly 10° at its ceiling for a 200 ms catch, and a 210 ms catch cuts the e-stop ceiling by about 20 %.

FC disclosure: rows 2 and 3 (primary-slip cap, Kt tolerance on the clamp) are new FC findings that FC could have raised in Rev I/J. Both are conservative-side or implementation conditions, and neither is a Rev K regression. No HE files edited, no messages sent.

## Appendix: check script
Full script: `/workspace/fc_check/benchC_rules/check_benchC_rules_revK.py`. It is the Rev J script (which contains every earlier round) plus the Rev K block; run with cwd `/tmp/authA2_inputs`. Reproduced below: the Rev K block and `check_revK_extra.py`. Earlier blocks are in the Rev I and Rev J reports.
```python
# REV K CHECK (FC, 2026-11-15, final round): D no-fault exposure, C caveat, combinations, D window, torque-constant tolerance
# =====================================================================================
K = {}
def drop_T0(kind, rd, k, T0, t_end=0.2, rtol=1e-10, mstep=1e-4, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto; Th = Gm - k*T0
    def Tf(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*Tf(t) + Th - Gm*math.sin(y[0]))/J9], (0, t_end), [math.pi/2, 0.0],
                  method="DOP853", rtol=rtol, atol=rtol*1e-2, max_step=mstep)
    return math.degrees(math.pi/2 - s.y[0, -1])
def drop_T0_euler(kind, rd, k, T0, dt):
    td = TD[kind]; Th = Gm - k*T0; th = math.pi/2; w = 0.0
    for i in range(int(round(0.2/dt))):
        t = i*dt; T = T0 if t < td else max(T0 - rd*(t - td), 0.0)
        if kind == "estop" and t >= 0.15: T = 0.0
        a = (k*T + Th - Gm*math.sin(th))/J9; w += a*dt; th += w*dt
    return math.degrees(math.pi/2 - th)
Td_hi = min(T_del, 10/khi)
rA_e, rA_c = I["rmax_khi"]["assist"]["estop"], I["rmax_khi"]["assist"]["comm"]
K["D_nofault_deliv"] = {}
for nm, kd, r in (("estop_exact", "estop", rA_e), ("estop_30.83", "estop", 30.83), ("comm_exact", "comm", rA_c), ("comm_32.95", "comm", 32.95)):
    K["D_nofault_deliv"][nm] = dict(rate=r, dop_1e8=drop_T0(kd, r, khi, Td_hi, rtol=1e-8), dop_1e10=drop_T0(kd, r, khi, Td_hi),
                                    dop_1e12_1e5=drop_T0(kd, r, khi, Td_hi, rtol=1e-12, mstep=1e-5),
                                    eul_1e4=drop_T0_euler(kd, r, khi, Td_hi, 1e-4), eul_1e5=drop_T0_euler(kd, r, khi, Td_hi, 1e-5))
K["D_comm_window"] = rA_c - I["T09_rmin"]["clamp"]["comm"]
for kk in (1.222, 1.182, 1.1824419221566396):
    K[f"C_deliv_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(T_del, 10/kk)) for kd in ("estop", "comm")}
    K[f"C_clamp_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(clamp, capB, 10/kk)) for kd in ("estop", "comm")}
    K[f"C_assist_rd40_k{kk:.4f}"] = {kd: drop_T0(kd, 40.0, kk, min(Tas/kk, clamp, capB, 10/kk)) for kd in ("estop", "comm", "emg")}
    K[f"C_emg_clamp_rd40_k{kk:.4f}"] = drop_T0("emg", 40.0, kk, min(clamp, capB, 10/kk))
K["deliv_flips_rd40"] = I["kflip40"]["deliv"]
# C at the 2c cap combined with clamp basis (A/E-type rates): ceilings at k 1.1824 (not in doc; informs 'works only with D')
kc_ = 1.1824419221566396
def rmax_T0(kind, k, T0, sto=None):
    f = lambda r: drop_T0(kind, r, k, T0, sto=sto) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1.0, 300.0, xtol=1e-4)
K["C_cap_clamp_rmax"] = {"estop": rmax_T0("estop", kc_, min(clamp, capB, 10/kc_)), "comm": rmax_T0("comm", kc_, min(clamp, capB, 10/kc_)),
                         "comm_sto": rmax_T0("comm", kc_, min(clamp, capB, 10/kc_), sto=0.15)}
K["C_cap_T09_rmin_emg_clamp"] = (min(clamp, capB, 10/kc_) - 0.5/kc_)/0.15
# torque-constant tolerance on a firmware TORQUE clamp (actual = command x (1 +/- 0.05)) when the drive limit is lost
tolK = 0.05
K["clamp_actual_hi"] = clamp*(1 + tolK); K["clamp_arm_hi_khi"] = clamp*(1 + tolK)*khi
K["clamp_tol_rmax_khi"] = {"estop": rmax_T0("estop", khi, clamp*(1 + tolK)), "comm_sto": rmax_T0("comm", khi, clamp*(1 + tolK), sto=0.15)}
K["AE_lost_tol_drops"] = {"estop_25.63": drop_T0("estop", 25.63, khi, clamp*(1 + tolK)), "comm_sto_26.95": drop_T0("comm", 26.95, khi, clamp*(1 + tolK), sto=0.15),
                          "emg_sto_25.63": drop_T0("emg", 25.63, khi, clamp*(1 + tolK), sto=0.15)}
K["G_lost_tol_drops"] = {kd: drop_T0(kd, I["rmax_khi"]["deliv"][kd], khi, T_del*(1 + tolK)) for kd in ("estop", "comm", "emg")}
O["revK_fc"] = K
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revK.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVK", json.dumps(K, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ---------------- check_revK_extra.py ----------------
# FC Rev K extra: drive limit lost with the PRIMARY LIMITER WORKING -> forward joint torque capped by primary slip max 5.690
import math, json, importlib, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g
khi = 1.5862289756909156; S_max = 5.690; S_min = 5.148
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, T0, k=khi, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto; Th = Gm - k*T0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, 0.2), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
def rmax(kind, T0, sto=None):
    f = lambda r: drop(kind, r, T0, sto=sto) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1, 300, xtol=1e-4)
o = {"start": S_max, "arm_khi": S_max*khi}
o["ceil_slipmax"] = {"estop": rmax("estop", S_max), "comm": rmax("comm", S_max), "comm_sto": rmax("comm", S_max, sto=0.15), "emg": rmax("emg", S_max)}
o["B_lost_slipcap"] = {"estop_26.64": drop("estop", 26.64, S_max), "comm_28.82": drop("comm", 28.82, S_max), "emg_76.69": drop("emg", 76.69, S_max)}
o["D_lost_slipcap"] = {"estop_30.83": drop("estop", 30.83, S_max), "comm_32.95": drop("comm", 32.95, S_max)}
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revK_extra.json", "w"), indent=1); print(json.dumps(o, indent=1))
```
