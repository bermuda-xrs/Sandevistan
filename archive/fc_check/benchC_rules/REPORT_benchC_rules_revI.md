# FC report: HE Rev I of S-N5 Bench C rules (round 1 of 3 for the Rev I fix)
Date 2026-11-15 (KST). Fact Checker. Scope: full check of `/workspace/exo/SN5_BenchC_rules.md` (= `_RevI.md`, byte-identical), `run_revI.txt` and `benchC_rules_out.json` `O["revI"]`. Rev H kept as `_RevH.md`.

Method:
1. FC's own script `check_benchC_rules_revI.py` is the Rev H script plus a new Rev I block: B9 on the device basis, arm = k·T, DOP853 integration, and the start caps as Rev I defines them. It re-runs the full check, not only the changed lines. All pre-Rev-I FC values reproduce `fc_out_revH.json` exactly (0 changes).
2. Added `check_revI_extra2.py`.
3. Only after that, HE's script was re-run in `/tmp/authA7`.
4. Diffs: `diff_revI.txt`. Outputs: `fc_out_revI.json`, `fc_out_revI_extra2.json`, `fc_run_revI.txt`.

All B9 drops are synthetic model output. **The human model is UNVERIFIED:** catch at exactly 200 ms, b_h = 0, constant hold torque.

## Verdict: **PASS WITH UNVERIFIED ITEMS**. D-2 needs 4 MAJOR fixes before it goes to Charlie.
- Every Rev I number reproduces: FC vs HE agree within 0.02 % (Euler vs DOP853).
- HE's rerun JSON and log are byte-identical to the shipped files.
- JSON revH → revI: only `revI` was added and nothing else changed. The script change is a pure append.
- Both cosmetic slips are fixed.
- No CRITICAL WRONG or UNSAFE item. Rev I reports the B9 failure at 40 N·m/s openly and leaves D-2 open.
- The MAJOR problems are all in how D-2 is framed:
  - The "single rate infeasible" headline is conditional and the condition isn't stated.
  - Option B's T09 window depends on an unstated firmware condition and contradicts HE's own JSON.
  - B's single-fault consequence is missing.
  - Options are missing (B9 start basis; STO on all triggers; hybrid start).
  - C's feasibility isn't computed even though it links to §2c.
  - Pros and cons are not comparable across options.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §5c | At k = 1 the sim reproduces 8.742° | VERIFIED | — | HE 8.741527, FC 8.741528 | — |
| 2 | §5c, log #1 | Rate 40, assist start: e-stop 10.21° (k 1.266) / 11.46° (k_hi), fails from k 1.222; comm 11.05°, fails from 1.306; EMG 5.541° PASS | VERIFIED | — | FC 10.2091 / 11.4641; flips 1.22240 / 1.30648; EMG 5.5408 | — |
| 3 | §5c | Clamp start: fails from k 1.102 (e-stop), 1.152 (comm); 14.39° / 13.76° at k_hi | VERIFIED | — | FC 1.10168 / 1.15214; 14.386 / 13.758 | — |
| 4 | §5c | Max rate at k_hi, assist / deliv / clamp: e-stop 30.83 / 26.64 / 25.63; comm 32.95 / 28.82 / 28.82; EMG ≥300 / 76.69 / 69.55 | VERIFIED | — | FC 30.825 / 26.639 / 25.634; 32.946 / 28.824 / 28.820; ∞ / 76.686 / 69.552. A k scan confirms the worst case is always k_hi (e-stop clamp: 40.07 / 32.83 / 28.70 / 26.40 / 25.63 at k 1.10 / 1.30 / 1.45 / 1.55 / 1.586) | EMG assist: never binds (300 is the search ceiling) |
| 5 | §5c | T09 at 40: e-stop 149.7 ms (STO), comm 152.7, EMG 199.73 | VERIFIED, one label slip | MINOR | e-stop ramp alone reaches 0.5 N·m arm at 149.73 ms, before STO at 150 | "149.7 ms (ramp; STO at 150 is the backstop)" |
| 6 | §5c, log #2 | Single rate infeasible (T09 ≥39.93 vs B9 ≤25.63) | VERIFIED only under an unstated condition | **MAJOR** | True with no STO on the EMG and comm paths. Infeasible on every start basis: allowed ≤30.83 (assist) / 26.64 (deliv) / 25.63 (clamp). **If all three triggers trip STO at 150 ms, T09 is met by STO on every path and one rate ≤25.63 passes B9** (EMG at 25.63 with STO: 5.06°). Hybrid start (row 15): allowed 39.91 vs needed 39.93, short by 0.04 % (knife-edge) | State: "infeasible unless EMG and comm loss also trip STO" |
| 7 | §5c | Comm window empty on the clamp basis (30.40 vs 28.82) | VERIFIED; basis-dependent | **MAJOR** (framing) | FC 30.401 vs 28.820. Open on the assist basis, which §5c itself calls "B9 as defined": 30.40–32.95. Open on the hybrid basis: 30.40–41.59. Faster comm detection can't open it (t_det 0 → 29.95 > 28.82) | Say the windows depend on the B9 start basis, and that the basis has not been decided (see #16) |
| 8 | §5c Opt A | Comm ≤26.95 with STO at 150 ms (T09 150 ms) | VERIFIED | — | FC 26.959, HE 26.954. STO timed from onset (HE code). If STO is timed 150 ms after detection (153 ms): 27.27, T09 153 ms, still PASS. Worst k = k_hi (k scan) | Doc should say STO is timed from onset; it rounds down, the safe side |
| 9 | §5c Opt A | EMG window 39.93–69.55; EMG 60 gives 149.8 ms and 8.951° | VERIFIED | — | FC 39.927 (worst k over 2001 k) / 69.552; 149.817 ms, 8.9509°. +1 ms tick moves the lower end to 40.19 | — |
| 10 | §5c Opt A | Cost/risk list | INCOMPLETE | MINOR | Not mentioned: at STO the remaining torque steps off. Comm at 26.95: device 6.304 − 26.95·0.147 = 2.34 N·m (3.72 arm at k_hi), the "not a step" concern in Package RevC L214 | Add the STO residual step |
| 11 | §5c Opt B | Per-path rates on the 5.403 start: e-stop ≤26.64; comm 25.83–28.82; EMG 33.92–76.69 | NUMBERS VERIFIED; comm/EMG lower bounds need an **unstated condition** | **MAJOR** | 25.83 / 33.92 assume T09 also starts at 5.403. Under D-1 the command is clamped at 6.304 and the ramp acts on the command (calc_SN5 L240–244), so the torque reaches 0.5 N·m arm at the clamp-start time. Then T09 needs 30.40 / 39.93 and **B's comm window is empty** (30.40 > 28.82). HE's own JSON agrees: `window.comm.window_deliv = false` uses T09 min 30.40. Comm at 28.82 from a 6.304 command: t_off 210.8 ms > 200 | State the condition: the ramp starts from the delivered torque (or the command clamp is ≤5.403). Otherwise comm 30.40 > 28.82 (empty) and EMG 39.93–76.69 |
| 12 | §5c Opt B | "Makes the 2.006 A drive limit a safety bound": consequences stated? | **NOT STATED** | **MAJOR** | Single fault, drive limit lost: the start can reach the 6.304 clamp. At B's max rates, B9 gives e-stop **10.31°**, comm **10.00°** and EMG **10.67°**, all at or over 10°. §3 L138 and §4 L243 say "not a safety channel" and would have to change | Add: single-fault drop numbers; drive-limit integrity, diagnostics and current-tolerance validation (5.403 already includes +5 %) as required specs; §3/§4 text change |
| 13 | §5c Opt C | Lower k_hi below 1.102 / 1.222 | FEASIBILITY NOT SHOWN | **MAJOR** (completeness) | k = s/d is set by the fitting offset envelope e, not the slider alone. FC geometry (L_link 183.1, hB 54): k_hi ≤1.102 / 1.152 / 1.222 / 1.306 needs e ≤17.84 / 26.57 / 38.75 / 53.29 mm (100 mm today). §2c's no-stop cap e ≤31.8 mm gives **k_hi 1.183**: passes the assist basis (1.222 / 1.306) but not the clamp basis. Rule B s_min falls with k_hi: 93.3 / 98.2 mm at 1.102 and 103.4 / 108.9 mm at 1.222 (nominal / with −5 %), so 141.3 mm no longer governs. All positions stay inside 141.3–250 mm for e ≤31.9 | Add the e limits, the link to §2c, and the cost: users with offsets above about 18–39 mm are excluded or must be refit. The D-1 clamp 6.304 was 10/k_hi; say whether it stays |
| 14 | §5c | Comparable pros/cons; no recommendation | NOT COMPARABLE; no recommending words found | **MAJOR** (neutrality) | A has 3 costs plus a worked PASS example (Innovator EMG 60). B has 1 cost. C is "not computed further". No option lists pros | Give each option the same fields: rates, T09 margin, B9 margin at k_hi, single-fault case, what changes, what must be validated |
| 15 | §5c | Missing options (other ways the comm window or a single rate could open) | **MISSING** | **MAJOR** | (a) B9 on the assist basis (the B9 definition): comm 30.40–32.95, e-stop ≤30.83, EMG ≥39.93 with no upper bound. (b) STO at 150 ms on all three triggers: one rate ≤25.63 works. (c) Hybrid start, where the command ramps from 6.304 while the drive holds actual torque at 5.403 (relies on the drive limit, like B): e-stop ≤39.91, comm ≤41.59, EMG ≤104.7, comm window 30.40–41.59 open. (d) Command clamp lowered to 5.403 (= deliverable max, no assist lost): gives the B numbers without relying on the drive limit, but changes D-1, which is Charlie's. (e) Faster comm detection: no (29.95 > 28.82) | List (a)–(d) neutrally, or say why each is excluded |
| 16 | §5c | B9 start basis | UNDECIDED, not flagged | **MAJOR** | §5c calls assist "B9 as defined" (also Rev H L300, "start torque 5.149"), but the windows and the infeasibility use the clamp basis ("same start as T09"). An actual device start of 6.304 at k_hi is only reachable if the drive limit is lost (deliverable ≤5.403). So the clamp basis is "drive limit lost + trigger" (e-stop may be pressed *because of* a drive fault). Who chose that basis is not recorded | Make the B9 start basis part of D-2, or record who decided it |
| 17 | §5 #3 | T09 flip points (0.274 ms at rate 40) | VERIFIED at rate 40; now conditional | MINOR | D-2 changes the EMG rate. At EMG 39.93 the margin is 0; at 60 it is 50.18 ms | Add "at rate 40; recompute after D-2" |
| 18 | §6 B8 | "t_off simulated, 90° hold" column 148.5 / 166.2 / 168.8 / 170.8 ms | **INCONSISTENT** with arm = k·T (old basis) | MINOR | Rev I basis (device start = min(5.149/k, caps)): **177.4 / 166.2 / 141.8 / 123.3 ms**. All still PASS | Recompute or label as old basis |
| 19 | §5 #6 double fault, P6, §3b E set point | Unaffected by the B9 basis | VERIFIED | — | Joint torques, k already applied (12.53 = 7.899·1.5862). No rate dependence | — |
| 20 | §5b D-1 | "Drive limit stays 2.006 A"; D-1 text consistent | HOLDS numerically under A, B and C; its role changes under B | MINOR | L262 note and L271 "B9: see §5c" are correct. Under B, "not a safety channel" (L138, L243) would no longer be true. D-1 was decided on the k = 1 premise (48.90), and the doc says it is superseded | Add: "under D-2 Option B the 2.006 A limit becomes safety-rated". Whether D-1 is revisited is for Charlie |
| 21 | Header | Cosmetic: B-A12 full stop in the Why column; "Rev A–G/H" file reference | FIXED | — | L35 "…no source. Valid only…" moved into the Why column. L17 "Rev A–H … _RevH.md". L19 "Rev A–H kept as … _RevH.md" | — |
| 22 | Whole doc | Unlisted changes | None of concern | MINOR | Diff RevH→RevI: title, change log, §5 #0 (new), L262 note, L271, §5c, handoff-checklist items, §6 B9, appendix. The checklist additions and §5 #0 aren't named in the log but follow from item 1 | Mention them in the log |
| 23 | §4 / §0 | Required spec or assumption rows for D-2 rates and the B9 human model | MISSING | MINOR | §4 has no rate_dn row. The human model is only in §5 #0 and the checklist | Add a §4 row "per-path ramp rates (D-2)" and a §0 assumption ID for the B9 human model |
| 24 | §5c | Human drop model | UNVERIFIED | MAJOR (open) | Every B9 number. Option A rates sit exactly at the limit (t_react flip 200.0 ms) | Bench T08–T10 per path at k 1.0 / 1.266 / 1.586, plus a reaction-time distribution and hold torque/b_h data |

## D-2 accuracy and neutrality (Charlie's decision, per doc/Seren; FC does not recommend)
- **A:** the numbers are right. Its cost/risk list is the fullest of the three. Missing: the STO residual step, and that STO is timed from onset.
- **B:** the numbers are right only if the ramp starts from the delivered torque. Under the D-1 command clamp (6.304), the comm window is empty, as HE's own JSON already shows. The single-fault consequence is not stated: drive limit lost → 10.31 / 10.00 / 10.67°. The status change of the drive limit is not stated either.
- **C:** it is feasible geometrically by cutting the fitting offset envelope. That links to §2c. But the doc gives no numbers.
- **Missing:** the assist basis, STO on all triggers, the hybrid start, and a command clamp of 5.403. And the B9 start basis is itself an undecided choice.

## Sensitivity (FC, synthetic)
- **k:** at rate 40, flips at 1.222 / 1.306 (assist), 1.102 / 1.152 (clamp), 1.131 / 1.180 (deliv). The max rate falls monotonically with k, so k_hi governs.
- **t_det (EMG):**
  - +1 ms tick: lower end 40.19.
  - +20 %: window 42.78–93.00 (still open).
  - +100 % (100 ms): window 59.89 and up; B9 never binds.
- **Catch time t_react** (biggest lever):
  - Option A ceilings (e-stop 25.63, comm 26.95) flip at 200.0 ms, so there is zero margin by construction.
  - EMG 60 flips at 206.1 ms. Rev H's e-stop 40 at k = 1 flips at 210.2 ms.
  - Max e-stop rate (clamp, k_hi) for a catch at 180 / 210 / 250 ms: 37.64 / 20.50 / 3.07 N·m/s. **Every verdict flips within a few ms of 200 ms.**
- **b_h** (user damping, N·m·s/rad): 0 / 0.1 / 0.3 → e-stop max rate 25.63 / 26.10 / 27.06. b_h = 0 is the conservative case.
- **Rate:** EMG 60 −10 % (54) gives T09 160.9 ms (PASS). The Option A ceilings have no rate margin.
- **Start basis:** e-stop max rate 30.83 (assist) / 26.64 (deliv) / 25.63 (clamp) / 39.91 (hybrid). The windows depend on it more than on any other model input except t_react.

## Fix list (for HE, round 2)
1. §5c / change log #2: qualify "single rate infeasible": "unless EMG and comm loss also trip STO at 150 ms (then one rate ≤25.63 passes; FC)". (MAJOR)
2. §5c Opt B: state that the 25.83 / 33.92 lower bounds need the ramp to start from the delivered torque (or a command clamp ≤5.403). Otherwise comm is empty (30.40 > 28.82) and EMG is 39.93–76.69. Align with `window_deliv`. Add the single-fault drops (10.31 / 10.00 / 10.67°), the drive-limit integrity and validation needs, and the §3 L138 / §4 L243 consequence. (MAJOR)
3. §5c: make the B9 start basis (assist / deliv / clamp / hybrid) explicit as part of D-2, with what fault case each represents. Add the missing options (assist basis, STO on all triggers, hybrid start, command clamp 5.403 noted as touching D-1) or say why each is excluded. (MAJOR)
4. §5c Opt C: add the offset-envelope limits (e ≤17.8 / 38.8 mm for 1.102 / 1.222), the link to §2c (e ≤31.8 mm gives k_hi 1.183), the Rule B s_min change and the D-1 clamp interplay. Give A, B and C the same pros/cons fields. (MAJOR)
5. Opt A: add the STO residual step and say STO is timed from onset. (MINOR)
6. T09 e-stop "149.7 ms (STO)" → "(ramp; STO backstop)". (MINOR)
7. §6 B8 "simulated 90° hold" column: recompute on the Rev I basis (177.4 / 166.2 / 141.8 / 123.3 ms) or label it as the old basis. (MINOR)
8. §5 #3: say the flip points are at rate 40 and change with D-2. (MINOR)
9. §4: add a "per-path ramp rates (D-2)" row. §0: add an assumption ID for the B9 human model (catch 200 ms, b_h 0, constant hold; UNVERIFIED). (MINOR)
10. Change log: mention the §5 #0 and handoff-checklist additions. (MINOR)

## Top 3 problems
1. **The "single rate infeasible" and "comm window empty" headlines depend on choices the doc doesn't flag.** One is that comm and EMG loss don't trip STO: with STO on all three, one rate ≤25.63 works. The other is the B9 start basis: the assist basis ("B9 as defined") opens comm at 30.40–32.95, and the hybrid start opens it at 30.40–41.59. The clamp basis is only reachable if the drive limit is lost.
2. **Option B's comm window (25.83–28.82) needs an unstated firmware condition.** It only holds if the ramp starts from the delivered 5.403 rather than the 6.304 command. HE's own JSON marks it closed (`window_deliv = false`). A single drive-limit fault puts B at 10.31 / 10.00 / 10.67°, which is not stated.
3. **Every B9 number rests on the unverified catch at exactly 200 ms.** The Option A ceilings have zero margin to it. A 210 ms catch cuts the e-stop ceiling from 25.63 to 20.50 N·m/s. Bench T08–T10 and reaction-time data are needed.

FC disclosure: FC's innovator_T09 k-consistent table used an uncapped assist start at k_lo (4.31°). Rev I caps the start at the clamp (3.760°), which is more correct. Both PASS. No HE files were edited, no messages sent.

## Appendix: check script
Full FC script: `/workspace/fc_check/benchC_rules/check_benchC_rules_revI.py`. Lines 1–784 are the Rev H script with output paths redirected; it re-runs every earlier check. The Rev I block and `check_revI_extra2.py` are reproduced below. Run with cwd `/tmp/authA2_inputs`.
```python
# =====================================================================================
# REV I FULL CHECK (FC, 2026-11-15): B9 on one torque basis. T = device joint torque, rate acts on T, arm = k*T.
# FC model written from FC innovator_T09 k-consistent model; device start caps per Rev I definition.
# =====================================================================================
I = {}
T_del = B["deliverable_fwd_max"]                     # 5.403 N*m device (2.006 A, +5 %)
Gm = Mr9*g9; Tas = T0_9                              # arm gravity torque 10.297; arm assist share 5.149
def T0_of(start, k):
    if start == "assist": return min(Tas/k, clamp, capB, 10/k)
    if start == "deliv":  return min(T_del, 10/k)
    if start == "clamp":  return min(clamp, capB, 10/k)
TD = {"comm": 0.003, "emg": 0.050, "estop": 0.0}
def drop_k(kind, rd, k, start="assist", t_end=0.2, tdet=None, sto=None, bh=0.0, prof=None):
    td = TD[kind] if tdet is None else tdet
    if sto is None: sto = 0.15 if kind == "estop" else None
    T0 = T0_of(start, k); Th = Gm - k*T0
    def Tdev(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tdev(t) + Th - Gm*math.sin(y[0]) - bh*y[1])/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
def rmax_k(kind, k, start, hi=300.0, **kw):
    f = lambda r: drop_k(kind, r, k, start, **kw) - 10.0
    if f(hi) <= 0: return float("inf")
    if f(1.0) > 0: return 0.0
    return brentq(f, 1.0, hi, xtol=1e-4)
kset = (klo, 1.0, 1.266, khi)
I["k1_estop_assist"] = drop_k("estop", 40, 1.0, "assist")
I["drop40"] = {st: {kd: [drop_k(kd, 40, k, st) for k in kset] for kd in ("estop", "comm", "emg")} for st in ("assist", "clamp", "deliv")}
I["kflip40"] = {st: {kd: brentq(lambda k: drop_k(kd, 40, k, st) - 10, 1.0, khi, xtol=1e-6) for kd in ("estop", "comm")} for st in ("assist", "clamp", "deliv")}
I["rmax_khi"] = {st: {kd: rmax_k(kd, khi, st) for kd in ("estop", "comm", "emg")} for st in ("assist", "deliv", "clamp")}
I["rmax_k1_clamp"] = {kd: rmax_k(kd, 1.0, "clamp", hi=400) for kd in ("estop", "comm", "emg")}
# worst k check: max rate over a k scan (clamp start, e-stop & comm)
I["rmax_kscan_clamp"] = {f"{k:.3f}": {kd: rmax_k(kd, k, "clamp") for kd in ("estop", "comm")} for k in (1.1, 1.3, 1.45, 1.55, khi)}
# T09 (arm residual T*k <= 0.5) at worst k, clamp start
def t09(kind, rd, start="clamp", k=khi, tdet=None, sto=None):
    td = TD[kind] if tdet is None else tdet
    t = td + (T0_of(start, k) - 0.5/k)/rd
    s = 0.15 if kind == "estop" else sto
    return min(t, s) if s is not None else t
I["T09_40_ms"] = {kd: t09(kd, 40)*1e3 for kd in ("estop", "comm", "emg")}
I["T09_40_estop_ramp_only_ms"] = (T0_of("clamp", khi) - 0.5/khi)/40*1e3
def rmin09(kind, start="clamp", k=khi, tdet=None):
    td = TD[kind] if tdet is None else tdet; return (T0_of(start, k) - 0.5/k)/(0.2 - td)
I["T09_rmin"] = {st: {kd: rmin09(kd, st) for kd in ("comm", "emg")} for st in ("clamp", "deliv", "assist")}
# T09 rmin worst over k (clamp): scan
ks_ = np.linspace(klo, khi, 2001)
I["T09_rmin_emg_clamp_worstk"] = max(rmin09("emg", "clamp", k) for k in ks_)
I["T09_rmin_comm_clamp_worstk"] = max(rmin09("comm", "clamp", k) for k in ks_)
I["single_rate_tdet_needed_ms"] = (0.2 - (T0_of("clamp", khi) - 0.5/khi)/I["rmax_khi"]["clamp"]["estop"])*1e3
# windows per basis (T09 min from clamp start = D-1 start for T09 in every case)
W = {}
for st in ("assist", "deliv", "clamp"):
    W[st] = dict(estop=[0, I["rmax_khi"][st]["estop"]],
                 comm=[I["T09_rmin"]["clamp"]["comm"], I["rmax_khi"][st]["comm"]],
                 comm_T09_same_start=[I["T09_rmin"][st]["comm"], I["rmax_khi"][st]["comm"]],
                 emg=[I["T09_rmin"]["clamp"]["emg"], I["rmax_khi"][st]["emg"]],
                 emg_T09_same_start=[I["T09_rmin"][st]["emg"], I["rmax_khi"][st]["emg"]])
I["windows"] = W
# Option A: comm with STO backstop at 150 ms from onset, or 150 ms after detection (153 ms)
I["optA_comm_rmax_sto150"] = rmax_k("comm", khi, "clamp", sto=0.150)
I["optA_comm_rmax_sto153"] = rmax_k("comm", khi, "clamp", sto=0.153)
I["optA_comm_rmax_sto150_kscan"] = {f"{k:.3f}": rmax_k("comm", k, "clamp", sto=0.150) for k in (1.3, 1.45, 1.55, khi)}
I["optA_emg60"] = dict(t_off_ms=t09("emg", 60)*1e3, drop_clamp_khi=drop_k("emg", 60, khi, "clamp"),
                       drop_deliv_khi=drop_k("emg", 60, khi, "deliv"), drop_assist_khi=drop_k("emg", 60, khi, "assist"))
I["optA_emg_lo_hi"] = [I["T09_rmin"]["clamp"]["emg"], I["rmax_khi"]["clamp"]["emg"]]
I["optA_emg_lo_plus_tick"] = rmin09("emg", tdet=0.051)
# Option B: single fault = drive current limit lost -> start can reach the firmware clamp (clamp-start drops at B max rates)
I["optB_singlefault_drops"] = {kd: drop_k(kd, I["rmax_khi"]["deliv"][kd], khi, "clamp") for kd in ("estop", "comm")}
I["optB_singlefault_emg_at_deliv_max"] = drop_k("emg", I["rmax_khi"]["deliv"]["emg"], khi, "clamp")
# Option C: reduce k_hi. k over positions with force point in [141.3, 250] for offset envelope e; e for target k
def kmax_e(e, lo=141.3, hi=250.0):
    ex, ey, sB, d = geo(e, L0, hB0, 201, 1801); k_ = sB/d; m_ = (sB >= lo) & (sB <= hi)
    return float(np.nanmax(np.where(m_, k_, np.nan))), float(np.nanmax(k_))
I["optC_kmax_e100_window"], I["optC_kmax_e100_all"] = kmax_e(100.0)
I["optC_k_e0"] = kmax_e(0.0001)[1]
for tgt in (1.102, 1.152, 1.222, 1.306):
    I[f"optC_e_for_kall_le_{tgt}"] = brentq(lambda e: kmax_e(e)[1] - tgt, 0.01, 100.0, xtol=1e-3)
I["optC_ecap_nostop_141.3"] = 31.9   # FC Rev G e_cap (all s in 141.3-250), reference
I["optC_kmax_at_ecap31.9"] = kmax_e(31.9)[1]
for tgt in (1.102, 1.222):
    s_min = need_m*spread_lim*tgt/70; I[f"optC_RuleB_smin_mm_at_khi_{tgt}"] = [s_min*1e3, s_min/0.95*1e3]
# Missing-option check: assist basis (B9 as defined) per-path windows
I["assist_basis_comm_window"] = W["assist"]["comm"]
I["single_rate_any_basis"] = {st: [I["T09_rmin"]["clamp"]["emg"], min(I["rmax_khi"][st]["estop"], I["rmax_khi"][st]["comm"])] for st in ("assist", "deliv", "clamp")}
# Sensitivity
S = {}
S["emg_tdet+20"] = [rmin09("emg", tdet=0.060), rmax_k("emg", khi, "clamp", tdet=0.060)]
S["emg_tdet+100"] = [rmin09("emg", tdet=0.100), rmax_k("emg", khi, "clamp", tdet=0.100, hi=400)]
S["t_react_flip_ms"] = {}
for nm, kd, r, st, kw in (("estop_25.63_clamp", "estop", 25.63, "clamp", {}), ("comm_26.95_sto_clamp", "comm", 26.95, "clamp", {"sto": 0.15}),
                          ("emg_60_clamp", "emg", 60.0, "clamp", {}), ("estop_40_assist_k1", "estop", 40.0, "assist", {})):
    kk = 1.0 if nm.endswith("k1") else khi
    S["t_react_flip_ms"][nm] = brentq(lambda tr: drop_k(kd, r, kk, st, t_end=tr, **kw) - 10, 0.12, 0.35, xtol=1e-6)*1e3
S["t_react_rmax_estop_clamp"] = {f"{tr}": rmax_k("estop", khi, "clamp", t_end=tr) for tr in (0.18, 0.21, 0.25)}
S["bh_rmax_estop_clamp"] = {f"{bh}": rmax_k("estop", khi, "clamp", bh=bh) for bh in (0.1, 0.3)}
S["rate_EMG60_minus10_T09_ms"] = t09("emg", 54)*1e3
I["sens"] = S
O["revI"] = I
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revI.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVI", json.dumps(I, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ---- Rev I extras: hybrid start (command ramps from the 6.304 clamp, actual torque limited to 5.403 by the drive) ----
X = {}
def drop_hyb(kind, rd, k, t_end=0.2, sto=None):
    td = TD[kind]; sto = 0.15 if (kind == "estop" and sto is None) else sto
    Tc0 = T0_of("clamp", k); Ta0 = min(Tc0, T_del); Th = Gm - k*Ta0
    def Tact(t):
        if sto is not None and t >= sto: return 0.0
        c = Tc0 if t < td else max(Tc0 - rd*(t - td), 0.0)
        return min(c, T_del)
    sol = solve_ivp(lambda t, y: [y[1], (k*Tact(t) + Th - Gm*math.sin(y[0]))/J9], (0, t_end), [math.pi/2, 0.0],
                    method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - sol.y[0, -1])
for kd in ("estop", "comm", "emg"):
    f = lambda r: drop_hyb(kd, r, khi) - 10
    X[f"hyb_rmax_{kd}"] = brentq(f, 1.0, 300.0, xtol=1e-4) if f(300.0) > 0 else float("inf")
X["hyb_T09_rmin_comm"] = I["T09_rmin"]["clamp"]["comm"]; X["hyb_T09_rmin_emg"] = I["T09_rmin"]["clamp"]["emg"]
# B8 'simulated 90 deg hold' t_off on the Rev I basis (device start = assist share/k, capped), rate 40, t_det 50 ms
X["B8_heldload_toff_ms_revI"] = {f"{k:.4f}": (0.05 + (T0_of("assist", k) - 0.5/k)/40)*1e3 for k in kset}
X["B8_heldload_toff_ms_oldbasis"] = {f"{k:.4f}": (0.05 + (min(Tas, capB, 10/k) - 0.5/k)/40)*1e3 for k in kset}
O["revI_x"] = X
json.dump(O, open("/workspace/fc_check/benchC_rules/fc_out_revI.json", "w"), indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))
print("REVIX", json.dumps(X, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o)))

# ---------------- check_revI_extra2.py ----------------
# FC Rev I extra: STO on all paths (single rate), faster comm detection. Same model as check_benchC_rules_revI.py
import math, json, importlib, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0, "/tmp/authA2_inputs"); S5 = importlib.import_module("calc_SN5")
J, Mr = S5.arm_model(S5.P, True); g = 9.80665; Gm = Mr*g; Tas = 0.5*Gm
clamp = 6.304260074207942; khi = 1.5862289756909156; capB = 7.899
TD = {"comm": 0.003, "emg": 0.05, "estop": 0.0}
def drop(kind, rd, k=khi, T0=None, sto=None, t_end=0.2):
    T0 = min(clamp, capB, 10/k) if T0 is None else T0; td = TD[kind]; Th = Gm - k*T0
    def T(t):
        if sto is not None and t >= sto: return 0.0
        return T0 if t < td else max(T0 - rd*(t - td), 0.0)
    s = solve_ivp(lambda t, y: [y[1], (k*T(t) + Th - Gm*math.sin(y[0]))/J], (0, t_end), [math.pi/2, 0], method="DOP853", rtol=1e-10, atol=1e-12, max_step=1e-4)
    return math.degrees(math.pi/2 - s.y[0, -1])
def rmax(kind, **kw):
    f = lambda r: drop(kind, r, **kw) - 10
    return float("inf") if f(300) <= 0 else brentq(f, 1, 300, xtol=1e-4)
o = {}
o["check_estop40_clamp_khi"] = drop("estop", 40, sto=0.15)
o["emg_sto150_rmax_clamp_khi"] = rmax("emg", sto=0.15)
o["emg_sto150_drop_at_25.63"] = drop("emg", 25.63, sto=0.15)
o["single_rate_all_STO150_allow"] = min(rmax("estop", sto=0.15), rmax("comm", sto=0.15), o["emg_sto150_rmax_clamp_khi"])
o["comm_T09_rmin_tdet0"] = (clamp - 0.5/khi)/0.2
o["emg_drop_sto150_rd0"] = drop("emg", 0.0, sto=0.15)
json.dump(o, open("/workspace/fc_check/benchC_rules/fc_out_revI_extra2.json", "w"), indent=1); print(json.dumps(o, indent=1))
```
