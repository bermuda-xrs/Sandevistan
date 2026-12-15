# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev L, 2026-11-15
**Change log (Rev K to Rev L, FC revK final round; text only, no design change):**
1. **Combination rule corrected.** "C at the §2c cap works only with D's basis" held only for one rate 40 with no STO. At k_hi 1.182 on the clamp basis: C + E works with one rate <= 36.79 and STO on all triggers; C + A works per path (e-stop <= 36.79, comm <= 38.69 with STO, EMG 39.21–121.7). C row and Combinations updated. §5c.
2. **G condition added.** "Covered" holds only if the clamp keeps actual torque <= 5.403 at the +5 % torque-constant tolerance (required spec: current clamp in firmware at 2.006 A). A torque command clamp converted with the nominal torque constant allows up to 5.673, giving 10.09° / 10.00° / 10.22° with the drive limit lost. G row, checklist. §5c.
3. **Drive-limit-lost column: note added.** With the primary limiter working, the start is capped at its forward slip maximum 5.690: B 10.10° / 10.00° / 10.24°, D 11.38° / 11.41° (EMG passes up to 73.65); A/E ceilings 26.32 / 27.68. The 6.304 start also needs a seized primary, and then E trips at <= 6.113. No conclusion changes. §5c.
4. "3 rates to set and test" listed as a con for B and D as well as A. §5c.
5. Rev K log, missing items: Rev K also added "3 rates to set and test" to A's Against, and "drive limit working" to the Deliv basis row.

**Change log (Rev J to Rev K, FC revJ round 3; D-2 framing only, no design change):**
1. **Option F and the hybrid basis removed.** With the drive limit working the start can sit at 5.403 for any command up to 6.304; at F's rates that gives e-stop 13.99°, comm 13.85°, EMG 11.51°. F's true worst case is B without B's ramp condition. Single-rate line and §3/§4 references updated. §5c.
2. D: a device at its deliverable maximum fails D's ceilings with no fault (e-stop 11.28°, comm 11.37°). C at k_hi 1.222: same caveat (10.80° / 10.36° at rate 40). §5c.
3. Combinations and exclusions stated; C at the §2c cap (k_hi 1.182) works only with D's basis. §5c.
4. Drive-limit-lost EMG added: D passes up to 69.55 N·m/s, fails above. §5c.
5. "Zero B9 margin" stated once for every option (every ceiling sits at exactly 10°). 6. D's rates and 2.544 N·m/s comm window listed. 7. D-1 interaction field added to every option. 8. G wording made neutral.
9. Catch-time Euler values noted as on the safe side. 10. Arm-side-rate note restored.
Rev J log, missing items: Rev J also extended the handoff checklist (drive-limit integrity, ramp start, fit envelope, clamp 5.403, STO step acceptability).

**Change log (Rev I to Rev J, FC revI round 2; D-2 framing only, no design change):**
1. "Single rate infeasible" qualified: true unless EMG and comm loss also trip STO at 150 ms; then one rate <= 25.63 passes T09 and B9 (EMG 5.064°). §5c, §5 #0.
2. Option B: comm window exists only if the ramp starts from the delivered 5.403; from the 6.304 command comm needs 30.40 (empty; 210.8 ms at 28.82). Drive-limit-lost drops 10.31 / 10.00 / 10.67°. Drive-limit integrity specs and the §3/§4 "not a safety channel" consequence added. §5c, §3, §4.
3. B9 start basis (assist / deliv / clamp / hybrid) made an explicit part of D-2. Options added: assist basis (D), STO on all triggers (E), hybrid start (F), command clamp 5.403 (G, touches D-1). §5c.
4. Option C numbers: e <= 17.84 mm (k_hi 1.102) or <= 38.75 mm (1.222); §2c cap 31.88 mm gives k_hi 1.182 (assist basis only); Rule B s_min and clamp interplay. All options now share the same fields, no pick. §5c.
5. Option A: STO step at cut-in (comm 3.715 N·m arm at 26.95) and STO timing (26.95 from onset, 27.26 from detection). §5c.
6. E-stop T09 relabelled: 149.7 ms is the ramp; STO at 150 ms is the backstop. §5c.
7. §6 B8 held-load column recomputed on the Rev I basis: 177.4 / 166.2 / 141.8 / 123.3 ms, all PASS.
8. §5 #3 flip points marked as at rate 40. 9. §4 row for D-2 rates; §0 B-A15 (B9 human model). 10. Catch-time sensitivity added to §5c.
Rev I log, missing items: Rev I also added §5 #0 (B9 open risk) and the handoff-checklist items (D-2 choice, B9 human model, comm-loss STO independence).

**Change log (Rev H to Rev I, FC innovator_T09 #1 MAJOR: B9 torque basis):**
1. **B9 basis fixed.** Rev H's B9 sim put device torque straight into the arm equation (k = 1), while T09 used arm = k × device. Rev I uses one basis for both: T = device joint torque, rate_dn acts on T, arm torque = k·T. **B9 at rate_dn 40 N·m/s now FAILS** for e-stop from k 1.222 and comm from k 1.306 (assist start); 1.102 and 1.152 from the clamp start. Rev H's "PASS at every k" is withdrawn. §6 B9, §5c.
2. **No single rate meets T09 and B9 unless EMG and comm loss also trip STO:** T09 needs >= 39.93 N·m/s (EMG, k_hi), B9 allows <= 25.63 N·m/s (e-stop, k_hi, clamp start). Options laid out, none picked: **D-2 (§5c), Charlie to decide.**
3. Cosmetic: B-A12 full stop moved into the Why column; file-reference line fixed.

**Change log (Rev G to Rev H, FC revG delta text fixes; no design change):**
1. T09 margin 0.274 ms is less than one 1 ms loop tick; flip points t_det +0.55 %, rate_dn −0.18 %, T_resid −3.5 %; ±5 % on any one flips it. §5 #3, §6 B8.
2. Open risk #6 reframed as double fault only (primary seized and E failed): 12.53 / 13.16 N·m arm at k_hi. Single fault stays <= 10.0 (<= 9.70 with E working). §5 #6.
3. B-A12 full stop added.

**Change log (Rev F to Rev G):** Rev F passed FC with unverified items. Rev G records Charlie's D-1 decision and folds in FC's a2r3 minor fixes.
1. **D-1 DECIDED** (Charlie, 2026-11-15 20:56 KST, relayed by Seren): Option 1. Start-torque clamp **6.304 N·m** at signal loss; drive current limit stays **2.006 A**. T09 worst 199.73 ms (margin 0.274 ms). 6.315 removed as a chosen value. §5b, §4, §6.
2. Seize gate: all-healthy-rejected limit is **4.05 %** (both sides of the gate), not 5.00 %. §3d ±4 % row 98.0 %, not 80.8 %. B-A9, §3d, §4, §5.
3. P1 voltage sense valid only with drive bus >= 4.3 V or drive side isolated (bridge diodes clamp to about 0.7 V at 0 V bus; 0.57–5.7 s to charge the bus at 0.75 mA). Mirror-contact option unaffected. B-A12, B-A14, §6.
4. P6 hold reaction 7.899 N·m (5 % applied once), source >= 9.479 N·m (9.953 kept as conservative). New open risk: if a separate 5 % current tolerance is real, drive-limit stall at k 1.266 reaches 10.50 N·m arm, above Rule B 10 N·m. §5, §6.
Earlier change logs (Rev A–J): see `SN5_BenchC_rules_RevK.md`, `_RevJ.md` … `_RevC.md`. Rule A at forearm COM: Charlie decision 2026-11-15 20:04 KST (per Seren; Notion log not checked by me).

Script: `/workspace/exo/calc_SN5_benchC_rules.py` (Rev I–L blocks at the end, `O["revI"]`–`O["revL"]`). Output `benchC_rules_out.json`, log `run_revL.txt`. Rev A–K kept as `SN5_BenchC_rules_RevA.md` … `_RevK.md`.

## 0. Assumptions
| ID | Value | Why | If wrong |
|---|---|---|---|
| B-A1 | L_ua = 0.326 m | Researchy reference, H 1.75 m | Swept 0.283 / 0.30 / 0.326 / 0.344 m. Flips in §1. |
| B-A2 | Actuator + limiter CG x_act = 0.10 m proximal of elbow | No CAD source (UNVERIFIED, CAD needed) | Swept 0–0.20 m. Flip points in §1. |
| B-A3 | Behrens 70 N (humerus) applied at the forearm force point | Seren: conservative (UNVERIFIED for forearm) | Forearm value must be verified |
| B-A4 | Rule A reference = forearm COM 0.43 L_fa | Charlie decision, 2026-11-15 | Midpoint kept as note only |
| B-A5 | E torque sensor gain tolerance ±2 %: **UNVERIFIED required spec** | Basis: window calc §3b (set between 5.690 and 6.304 with margin both ways). No component source | Sweep §3b: ±5 % leaves 0.007 N·m; above ±5.12 % no set point exists |
| B-A6 | Seized-limiter backup REQUIRED | Seren assumption after FC #2 | — |
| B-A7 | Rule B governed by FC conservative model | Seren assumption | §2c end-stop item |
| B-A8 | Torque-rise rate with primary seized: 150 and 1500 N·m/s | Synthetic; UNVERIFIED | Sets E response time; measured in P6 |
| B-A9 | Seize-test reading accuracy ±2 % (E sensor used as the test meter): **UNVERIFIED required spec** | Basis: slip gate §3d. Must come from calibration incl. temperature | Above ±3.10 % the healthy low end can read below the gate; above ±4.05 % every healthy unit can be rejected (either side of the gate); the gate interval exists up to ±8.09 % |
| B-A10 | Phase inductance L_ll 0.1–2 mH | No datasheet; range swept | Above 2 mH, L/R > 3.33 ms: re-check DC category |
| B-A11 | Kt basis unknown (line-line peak or per peak phase amp) | Not in any source | Blocking spec uses the higher (89.7 V) |
| B-A12 | P1 voltage sense: 5 V DC excitation, detect threshold 2.5 V, motor-side pull-down R_pd per terminal to a motor-side reference, source current >= 7.5 V/R_pd (0.75 mA at R_pd 10 kΩ example) | Low enough to make no torque; no source. Valid only with drive bus >= 4.3 V or the drive side isolated | A weaker source can read a weld as open; must verify incl. drive-node loading |
| B-A13 | P6 torque source margin 1.2 over the drive hold reaction 7.899 N·m (gives 9.479 N·m) | Engineering margin, no source | A smaller margin may stall the source before E trip is confirmed at the hold limit |
| B-A14 | Drive bus capacitance 100–1000 µF (for P1 charge time only) | No datasheet | Sets how long the P1 source takes to lift a 0 V bus to 4.3 V (0.57–5.7 s at 0.75 mA) |
| B-A15 | B9 human drop model: user catches at exactly 200 ms, b_h = 0, hold torque constant until the catch. **UNVERIFIED** | calc_SN5 S10; no human data | Catch 210 ms cuts the clamp-basis e-stop ceiling from 25.63 to 20.49 N·m/s; 250 ms to 3.050 (§5c). Every B9 verdict flips within a few ms of 200 ms |

## 1. Rule A: shoulder-load budget
M_sh_lim = m_ref·g·(L_ua + c·L_fa); M_el_lim = m_ref·g·c·L_fa (m_ref 1.5 kg, L_fa 0.27 m, L_ua 0.326 m).
| Reading | c | M_sh_lim | M_el_lim |
|---|---|---|---|
| **Forearm COM (governing, Charlie 2026-11-15)** | 0.43 | **6.503 N·m** | **1.708 N·m** |
| Forearm midpoint (note only) | 0.5 | 6.781 N·m | 1.986 N·m |
Lever: upper-arm item at d proximal gives (L_ua − d); forearm item at d distal gives (L_ua + d). Elbow-joint mass acts only through L_ua.

**Item positions (distance from the elbow axis):**
| Item | kg | Side | mm |
|---|---|---|---|
| capstan_joint | 0.15 | upper arm | 0 |
| encoder_ft | 0.05 | upper arm | 0 |
| link_upper | 0.0989 | upper arm | 91.6 (L_link/2) |
| upper cuff (area split of 0.30 kg) | 0.1636 | upper arm | 150 (60 + 180/2) |
| drive_emg_amp | 0.08 | upper arm | 150 |
| cabling | 0.05 | upper arm | 100 (x_act) |
| actuator | 0.27 / 0.485 / 0.621 | upper arm | 100 (x_act) |
| limiter at planetary output | per case | upper arm | 100 (x_act) |
| limiter at elbow joint | per case | upper arm | 0 |
| link_fore | 0.0989 | forearm | 91.6 |
| forearm cuff | 0.1364 | forearm | 175 |
| rail_carriage_pivot | 0.10 | forearm | 175 |
Base (without actuator and limiter): 0.928 kg, M_sh 2.964 N·m, M_el 0.494 N·m.

**Margin = M_sh_lim − M_sh (N·m), COM (governing) / midpoint (note):**
| Limiter (position) | kg | Act 0.27 | Act 0.485 | Act 0.621 |
|---|---|---|---|---|
| Magnet, planetary output (x_act) | 0.32 | +2.231 / +2.509 PASS | +1.755 / +2.033 PASS | +1.453 / +1.731 PASS |
| Magnet, planetary output (x_act) | 0.48 | +1.877 / +2.155 PASS | +1.40 / +1.678 PASS | +1.099 / +1.377 PASS |
| Magnet at joint | 1.0 | **−0.256 FAIL** / +0.022 (note) | −0.733 / −0.455 FAIL | −1.034 / −0.756 FAIL |
| Magnet at joint | 2.5 | −5.052 / −4.774 FAIL | −5.528 / −5.25 FAIL | −5.83 / −5.552 FAIL |
| Spring-wrap pair at joint | 2.136 | −3.888 / −3.61 FAIL | −4.365 / −4.087 FAIL | −4.666 / −4.388 FAIL |
Elbow moment is 0.494 N·m in every case, against 1.708 (COM): PASS.
**Verdict on COM:** magnet at planetary output PASS for all actuators; every joint-mounted limiter FAILS (1.0 kg magnet, 2.5 kg magnet, spring-wrap pair).
Max limiter mass (COM / midpoint), kg: planetary output 1.327/1.452, 1.112/1.237, 0.976/1.101; at joint 0.920/1.007, 0.771/0.858, 0.676/0.763 (act 0.27 / 0.485 / 0.621).

**Sweep flips vs base (L_ua 0.326, x_act 0.10), COM reading:**
- 0.621 act + 0.48 kg magnet at planetary output: FAIL at x_act 0 (−0.03 at L_ua 0.326; −0.123 at 0.344). It passes for x_act >= 0.0027 m (L_ua 0.326) or >= 0.0109 m (L_ua 0.344).
- 1.0 kg joint magnet turns PASS:
  - Rev C act: at L_ua 0.283 for x_act >= 0.10 (+0.038 at 0.10); at L_ua 0.30 for x_act >= 0.15; at L_ua 0.326 for x_act 0.20.
  - 0.485 act: at L_ua 0.283 or 0.30 with x_act 0.20.
  - 0.621 act: at L_ua 0.283 with x_act 0.20.
- Midpoint reading (note only, not governing):
  - Rev C act + 1.0 kg joint turns FAIL for x_act < 0.0931 m, or at L_ua 0.344 with x_act <= 0.10.
  - 0.485 / 0.621 act + 1.0 kg joint turn PASS at L_ua 0.283–0.326 with large x_act (0.15–0.20).
- 2.5 kg joint magnet and the spring-wrap pair never pass. Their flip x_act is > 0.76 m, outside the arm.
## 2. Rule B: torque cap
**Governing spec (B-A7): carriage force point >= 141.3 mm from the elbow, including −5 % position tolerance (134.3 mm nominal).**
Derivation: limiter forward min >= need, with T_cl = 70 N·s/k_hi:
s_min = need·spread·k_hi/70 N, where spread = (1+t_c)·brk/((1−t_c)·η_cap·η_cap,bd) = 1.2247.
s_min = 4.838 × 1.2247 × 1.5862 / 70 = 0.1343 m. With position tolerance: 0.1343/0.95 = 0.1413 m.
- k_hi: the unclipped 1.5862 (all offset positions, including the 11.2 % off-rail / end-stop cases) is used on purpose. Clipping to the rail drops end-stop cases where F = T_j/d doesn't hold. Clipped k_hi 1.5836 would raise T_cl by 0.0105 N·m (6.3147); the unclipped value is the safe side.
- The rail window is 100–250 mm, so the carriage travel or stop must keep the force point >= 141.3 mm (rail_lo raised, or a hard stop). The forearm cuff centre (175 mm) is unchanged. End-stop consequence: §2c.

**Note only, not governing (k(s) model):** CAD may later relax the limit above if it shows no end-stop contact over the real offset envelope.
Bin rule: interface grid of 41 radii × 721 angles over the e_src 100 mm disc. Points with s_B outside 100–250 mm are removed. Each row takes points within s ± 2.5 mm.
**k(s) from the interface model** (calc_revC.iface: e_src 100 mm, L_link 183.1 mm, hB 54 mm), clipped to the rail window 100–250 mm. k is the arm torque divided by the joint torque, k = s/d, where s is the force-point distance and d is the link lever. The pinch force at the force point is F = T_arm/s = T_j·k/s = T_j/d. So Rule B in joint terms is T_j <= 70 N·d.
| s (mm) | k_max | d_min (mm) | T_j bound = 70·d (N·m) |
|---|---|---|---|
| 100 | 1.0264 | 99.14 | 6.9401 |
| 110 | 1.1215 | 99.71 | 6.9797 |
| 120 | 1.1951 | 101.22 | 7.0854 |
| 134.3 | 1.2838 | 104.9 | 7.3427 |
| 150 | 1.3651 | 110.05 | 7.7037 |
| 175 | 1.4558 | 120.01 | 8.401 |
| 200 | 1.5224 | 130.68 | 9.1474 |
| 225 | 1.5634 | 143.19 | 10.0234 |
| 250 | 1.5836 | 156.77 | 10.9741 |
k_hi = 1.5862 occurs at s ≈ 259 mm, d 163.6 mm, **not** at 100 mm. Rev A's "k100 at carriage 100 mm" label was wrong: k100 means the 100 mm offset radius e_src.

T_cl_lim = min(cap 7.899, 10 N·m / k_hi = 6.304, 70 N·d_min = 6.940) = **6.304 N·m**. The 10 N·m hard arm limit governs, not Rule B. At T_cl_lim the worst pinch force is 63.59 N (< 70 N). Limiter forward min = 5.148 N·m vs need 4.838: PASS, +6.4 %.
- Geometry sensitivity (L_link and hB ±5 %): L_link −5 % with hB nominal or +5 % makes Rule B govern. T_cl drops to 5.846 / 5.598 and forward min to 4.774 / 4.571, which is < need: **FAIL**. All other combinations PASS. Required spec: L_link >= 183.1 mm (conservative). The exact minimum at hB nominal, e 100 mm, is 174.65 mm.
- **FC conservative model** (k_hi = 1.586 at every s, arm cap 70·s): limiter forward min >= need needs s >= **134.3 mm**, or **141.3 mm** with a −5 % force-point position tolerance. At 122 mm the forward min is 4.396 (FAIL). At 100 mm it is **3.603 N·m (−25.5 %)**, not the −8.8 % Rev A implied.
- This conservative model **governs** (see top of §2).

### 2b. Limiter location (one location, used everywhere)
| Location | Limiter forward min at T_cl_lim 6.304 | T_cl needed for need | Torque | Rule A |
|---|---|---|---|---|
| Motor shaft (before 6:1 planetary) | 3.901 N·m | 7.818 > 6.304 | FAIL at any s | — |
| **Planetary output, before capstan, at x_act** | 5.148 N·m | 5.925 | PASS | PASS (magnet 0.32–0.48 kg) |
| Elbow joint, after capstan | 5.704 N·m | 5.347 | PASS | FAIL on COM (governing), every mass case |
Chosen: planetary output. Rev A's "upstream of gearbox" meant upstream of the capstan. Corrected here.
### 2c. 141.3 mm force-point stop: end-stop exposure (CAD-required open item)
Grid: e_src 100 mm disc, 41 × 721 points, L_link 183.1 mm, hB 54 mm. Allowed force point 141.3–250 mm.
- Fraction of offset positions on a stop = share of grid points with s_B < 141.3 mm or > 250 mm = **29.0 %** on a converged 801 × 7201 grid (25.2 % on the low stop; 29.1 % on the 41 × 721 grid). Weighted evenly over the disc area: **42.6 %**. The polar count over-weights small offsets.
- Interface capacity with no stop contact (bisection on e, all s_B in 141.3–250 mm) = **31.9 mm** at FC's 141.3 mm stop (31.8 mm at the exact 141.33 mm stop), vs Rev C e_cap 69.5 mm (cited) and the 100 mm design offset.
- Consequence: on a stop, F = T_j/d and k = s/d do not hold. **Neither the k(s) model nor the conservative model is valid on the stop.** Rule B and the 10 N·m arm limit are unproven for 29.0 % of positions (42.6 % area-weighted).
- No geometry in this package avoids it: at e 100 mm the force point spans 63.2–277.9 mm (214.7 mm), about twice the 108.7 mm window. CAD must either cut the offset envelope to <= 31.8 mm (fitting procedure) or prove the stop cases.

**Loads CAD must check at the stop (all UNVERIFIED):**
| Load | Basis | Value |
|---|---|---|
| Link force into carriage at the stop | F = T_j/d_min = 6.304 N·m / 99.12 mm | 63.6 N (must verify; d on the stop is not modelled) |
| Along-rail stop reaction | link force component along rail, from CAD geometry | not computed |
| Stop impact | carriage mass × closing speed, from CAD + dynamics | not computed |
| Arm torque and cuff pinch on the stop | must be <= 10 N·m and <= 70 N | not computed |

## 3. Seized limiter: backup REQUIRED (B-A6)
- Drive current limit (Rule B sizing): I = cap/K_bd = 7.899 / 3.9375 = **2.006 A**. Not a safety channel (it would become one only under D-2 Option B, §5c). Driving at 2.006 A gives only 4.888–5.403 N·m (K_f·I·(1 ∓ 0.05)), so it can't always slip a healthy primary (slip 5.148–5.690). This is why the seize test uses a separate test current (§3d).
- Split forward/back-drive limits stay rejected (stall 9.217 N·m joint, Rev B).

**Backup required spec (no part chosen). Option E: independent torque monitor + 3-pole phase disconnect.**
| Requirement | Value |
|---|---|
| Function | Primary seized: joint torque <= 6.304 N·m both directions |
| No nuisance trip in driving | No trip below 5.690 N·m joint (max healthy slip); need is 4.838 |
| Independence | Own joint-torque sensor (not encoder_ft), own logic, own power. Shares nothing with the drive or the primary |

### 3b. Option E set point (sensor reads actual·(1 ± t_s), actual trip = set/(1 ∓ t_s))
Window: set >= S_max·(1 + t_s) and set <= T_b·(1 − t_s), S_max = 5.690 N·m (healthy primary, driving), T_b = 6.304 N·m. Set = window midpoint.
Feasible only if t_s < (T_b − S_max)/(T_b + S_max) = 0.0512.
| t_s | Window (N·m) | Set | Actual trip | Above S_max | Below T_b | t_resp 150 / 1500 N·m/s |
|---|---|---|---|---|---|---|
| ±1 % | 5.746–6.241 | 5.994 | 5.935–6.054 | 0.245 | 0.250 | 1.67 / 0.167 ms |
| **±2 % (required)** | **5.803–6.178** | **5.991** | **5.873–6.113** | **0.184** | **0.191** | **1.27 / 0.127 ms** |
| ±3 % | 5.860–6.115 | 5.988 | 5.813–6.173 | 0.124 | 0.131 | 0.876 / 0.0876 ms |
| ±4 % | 5.917–6.052 | 5.985 | 5.754–6.234 | 0.0649 | 0.0703 | 0.468 / 0.0468 ms |
| ±5 % | 5.974–5.989 | 5.982 | 5.697–6.296 | 0.0071 | 0.0079 | 0.0525 / 0.0053 ms |
- **Set point: 5.991 N·m at ±2 %.** Margin to need: 1.035 N·m.
- Rev C set 5.534 gave actual trip 5.271–5.826, inside the slip band 5.148–5.690 (overlap): withdrawn.
- t_resp <= (T_b − actual trip max)/(dT/dt) = 0.191/(dT/dt). Rise rate UNVERIFIED (B-A8); E is unverified for timing until P6 and P8.
- Back-drive: a healthy primary slips up to 6.304 N·m back-driven, so E can trip at 5.873–6.304 during hard back-drive. That is a safe-side nuisance trip (phases open). Logged in §5.
- **±2 % is an UNVERIFIED required spec (B-A5).** Basis: the window above. Above ±5.12 % no set point exists.

**E response chain, required spec (Rev E):** t_sense + t_logic + t_open <= (T_b − actual trip max)/(dT/dt) = 0.191 N·m / (dT/dt). t_open is the switch time from coil off to all 3 poles open and current zero. Basis: the bound is crossed if torque keeps rising past the trip point for longer than this.
| Total chain time (ms) | Allowed rise rate (N·m/s) |
|---|---|
| 1 | 191.2 |
| 2 | 95.61 |
| 5 | 38.24 |
| 10 | 19.12 |
| 20 | 9.561 |
- At the synthetic 150 / 1500 N·m/s the chain must finish in 1.27 / 0.127 ms. A force-guided relay with about 10 ms release (FC-cited G7SA class, reference only) covers only 19.12 N·m/s. So: either the measured rise rate (P6) is low enough for the switch fitted, or the switch must be faster (e.g. a solid-state stage ahead of the force-guided contacts; type not chosen here).
- Measured end to end: from applied torque crossing the set point (reference sensor) to phase current zero, so t_sense is included (P8). P6 peak <= 6.304 N·m is the governing pass; P8 chain time <= 0.191 / P6 rise rate is the supporting check.

### 3c. Phase disconnect (required spec)
- **All 3 phase lines** switched, between drive output and motor, outside the drive. Normally-open, open-never-short. Supply cut or STO not acceptable (bridge diode path, 116.6 N·m at 700 deg/s cited from SN5_Shield_RevB1.md §3.5a).
- **Per-pole weld detection:** force-guided mirror contact per pole (IEC 61810-3 type), or per-pole voltage sense. Drive enable is blocked unless every pole reads open while commanded open.

**Weld cases** (loop needs >= 2 motor terminals connected to the drive):
| Config | Welded poles | Connected terminals | Loop | Detected |
|---|---|---|---|---|
| 2-of-3 (rejected) | none | 1 | no | — |
| 2-of-3 | A or B | 2 | **yes** | yes, but already unsafe |
| 3-of-3 | none | 0 | no | — |
| 3-of-3 | A, B or C | 1 | no | yes (per-pole feedback) |
| 3-of-3 | any two | 2 | yes | yes |
| 3-of-3 | all three | 3 | yes | yes |
Single weld under 3-of-3: no loop, still safe, flagged at the next power-on check (P1), and the device does not enable. A second weld can only add to an already flagged fault. With 2 welds, the bridge diodes rectify above ω = V_bus/(Ke·N): 343.8 / 412.5 / 481.3 deg/s at 18.0 / 21.6 / 25.2 V.

**Blocking voltage:** V_block >= Ke·N·ω_max + V_bus,max, Ke = Kt (SI), ω_max 1066 deg/s, V_bus,max 25.2 V.
| Kt basis | Back-EMF (V) | V_block (V) |
|---|---|---|
| Line-line peak | 0.1 × 30 × 18.605 rad/s = 55.82 | 81.0 |
| Per peak phase amp (× 2/√3) | 64.45 | **89.7 (required)** |

**Winding:** wye (star), neutral not brought out. With 3 lines open a wye has no internal loop, so phase current = 0. Delta keeps an internal loop, so circulating zero-sequence current gives drag: delta only allowed if P5 shows open-phase drag <= 0.5 N·m arm at 1066 deg/s.
Required motor datasheet fields: winding type, L_ll, R_ll, pole pairs, Kt basis. Reference: motor speed at 1066 deg/s joint = 5330 rpm; electrical frequency 177.7 / 355.3 / 621.8 Hz for 2 / 4 / 7 pole pairs.

**Break duty** at I_break = 2.458 A (joint at bound, driving), R_ll 0.6 Ω:
| L_ll (mH) | ½·L·I² (mJ) | τ = L/R (ms) | DC category that covers it (FC-cited limits) |
|---|---|---|---|
| 0.1 | 0.302 | 0.167 | DC-1 (<= 1 ms) |
| 0.5 | 1.51 | 0.833 | DC-1 |
| 1.0 | 3.02 | 1.667 | DC-3 (<= 2 ms) |
| 2.0 | 6.041 | 3.333 | DC-5 (<= 7.5 ms) |
- Required: DC break rating at >= max(89.7 V, TVS V_C,max), >= 2.458 A, rated L/R >= 3.333 ms (DC-5 class or equivalent stated DC rating), turn-off energy >= 6.041 mJ per pole. Category limits are FC-cited (IEC 60947-4-1 via ABB catalogue): must be verified against the standard.
- **No loop-forming suppression:** no RC or capacitor across an open contact.
- **TVS (if fitted across a contact or line-line): bidirectional only.** Standoff >= 89.7 V. Switch blocking and break rating >= the TVS clamp V_C,max at peak pulse current. Example: a 90 V-standoff part clamps at about 146 V (FC-cited SMBJ90A class, reference only), so the switch needs >= 146 V, 1.629 × the 89.7 V back-EMF requirement.
- Why one-way fails (back-EMF onsets below on both Kt bases: per-phase is the 89.7 V blocking basis, line-line is the alternative):
  - Contact TVSs: two one-way parts across two open poles **in opposite orientation**, plus two drive bridge diodes, close a phase-to-phase loop through the bus at back-EMF >= V_bus + 4 × 0.7 V. Onset at 18 / 21.6 / 25.2 V: 344.0 / 403.6 / 463.1 deg/s per-phase basis (397.3 / 466.0 / 534.8 line-line). Same orientation needs reverse breakdown on one, so no low-speed loop.
  - Worse case: a one-way TVS line-line on the motor side conducts forward straight through the windings from about one diode drop, 11.58–13.37 deg/s. The open switch would not stop braking.
  - A bidirectional part blocks both ways up to its standoff, so it covers every case.

### 3d. Primary seize test (Rev E: ramp-to-slip with a slip gate)
- Setup: device doffed, joint locked in a fixture (no person). E armed. E sensor is the test meter (B-A9).
- **Drift gap (FC a2r1 #4):** back-drive slip = forward slip / (η_cap·η_cap,bd) = 1.108 × forward. Back-drive stays <= T_b only if actual forward slip <= T_b·η_cap·η_cap,bd = 5.690 N·m. A primary drifted to forward 5.690–6.113 slips under the Rev D fixed-current test (so passes) but back-drives at 6.304–6.773 N·m, up to 0.469 over the bound (arm 10.74 N·m at k_hi). Rev D did not catch it.
- **Fix: ramp to slip and gate the reading.** Ramp drive current slowly from 0. At the first measured relative rotation, record the E sensor reading R_slip. Stop.
  - Gate on the reading: need·(1 + t_s) <= R_slip <= 5.690·(1 − t_s). This guarantees actual slip >= need 4.838 (assist) and <= 5.690 (back-drive inside the bound).
  - Ramp ceiling: abort at 2.410 A: joint <= 6.304 at ±2 % drive torque/A (not a listed spec), <= 6.490 at the package ±5 %. Bench only, doffed; a working E trips at <= 6.113 first. No slip by then = seized.

| t_s | Gate on reading (N·m) | Healthy units that may be rejected (share of slip band) | Healthy low end 5.148 reads inside gate |
|---|---|---|---|
| ±1 % | 4.886–5.633 | actual > 5.577 (20.8 % of slip band) | yes |
| **±2 % (required)** | **4.935–5.576** | **actual > 5.466 (41.2 %)** | **yes** |
| ±3 % | 4.983–5.519 | actual > 5.358 (61.2 %) | yes |
| ±4 % | 5.032–5.462 | actual > 5.252 or < 5.241 (98.0 %) | no |
| ±5 % | 5.080–5.405 | 100 % (all healthy above ±4.05 %) | no |
- Result: **PASS** = slip with R_slip in gate and no E trip. **FAIL** (lockout) = no slip by 2.410 A (seized), R_slip > gate (drifted high, covers the drift gap), or R_slip < gate (too weak for need).
- Trade-off: P4 runs every session and after every E trip. A primary with actual slip 5.466–5.690 N·m (41.2 % of the slip band, not of units) can read above the gate on some sessions and lock out: a **per-session availability risk**, safe side. Tighter primary slip spread or sensor tolerance reduces it. E stays the second layer for drift between tests.
- Rev D fixed-current window (2.263–2.410 A at ±2 %, I_test 2.337 A) is replaced; 2.410 A remains the ramp abort.

## 4. Required specs
| Item | Required spec | Confidence |
|---|---|---|
| Primary limiter | Planetary output before capstan, at x_act. Slip at its shaft 1.0837–1.1978 N·m, ±5 %. Mass <= max in §1 (COM) | must be verified against datasheet |
| E torque sensor | Own joint-torque sensor, gain tolerance ±2 % incl. temperature, own power and logic. Basis §3b, §3d; E window infeasible above ±5.12 %, seize gate degrades above ±3.10 % | UNVERIFIED required spec; must be verified against datasheet |
| E trip set | 5.991 N·m joint (actual trip 5.873–6.113) | computed |
| E response chain | t_sense + t_logic + t_open <= 0.191 N·m / measured dT/dt (table §3b) | UNVERIFIED until P6 and P8 |
| Phase switch | 3 of 3 poles, normally-open, open-never-short, outside drive; per-pole weld feedback (mirror contact or voltage sense); block and break voltage >= max(89.7 V, TVS V_C,max), 146 V class with the reference TVS; DC break >= 2.458 A at rated L/R >= 3.333 ms, >= 6.041 mJ per pole; no RC across contacts | must be verified against datasheet |
| TVS (if fitted) | Bidirectional; standoff >= 89.7 V; V_C,max <= switch rating | must be verified against datasheet |
| Motor | Wye winding (delta only if P5 passes); datasheet must give L_ll, R_ll, pole pairs, Kt basis | must be verified against datasheet |
| Seize test | Ramp-to-slip, gate 4.935–5.576 N·m reading, abort 2.410 A; reading accuracy ±2 % (basis §3d, healthy low end can fail above ±3.10 %, all healthy can fail above ±4.05 %) | UNVERIFIED required spec; verify at bench |
| Drive current limit | 2.006 A (Rule B sizing), not a safety channel. **Must not be re-derived from the start-torque clamp** (D-1). Same 2.006 A under every D-2 option; under B it becomes a safety bound and then needs: limit independent of the control firmware, a diagnostic that detects its loss, and validation of the current tolerance (5.403 N·m already includes +5 %) | must be verified against datasheet |
| Per-path ramp rates (D-2) | Down-ramp rate per trigger (e-stop, comm loss, EMG loss) inside the D-2 window chosen in §5c; STO path per D-2 option | set by D-2 (Charlie); verify on bench B9/T09 |
| Start-torque clamp (D-1) | Joint torque command <= 6.304 N·m at signal-loss start (all k), plus Rule B 10/k | decided by Charlie; computed |
| Link / rail | Force point >= 141.3 mm (governing). L_link >= 183.1 mm (exact min 174.65 mm). End-stop cases per §2c | computed; CAD must verify |

## 5. Open risks (by impact)
0. **B9 fails at rate_dn 40 on the consistent basis (§5c, D-2 open).** E-stop 11.46° and comm 11.05° at k_hi (assist start); 14.39° and 13.76° from the clamp start. No single rate fixes it unless EMG and comm loss also trip STO (§5c Option E). Every B9 number is synthetic (human model with catch at 200 ms, b_h = 0; FC: UNVERIFIED).
1. **End stops (§2c):** 29.0 % of offset positions (42.6 % area-weighted) sit on a stop where neither model holds. Rule B and 10 N·m unproven there. CAD-required.
2. **E response chain:** rise rate unknown (B-A8). A force-guided relay alone covers only about 19.12 N·m/s. E unverified until P6 and P8.
3. **D-1 decided (§5b):** clamp 6.304 N·m. At rate 40 (recompute after D-2): T09 worst margin 0.274 ms at k 1.5862, less than one 1 ms loop tick. Flip points: t_det +0.55 %, rate_dn −0.18 %, T_resid −3.5 %; ±5 % on any one of them flips T09 to FAIL. The measured t_det, ramp rate and residual decide it on the bench.
4. **±2 % specs (B-A5, B-A9):** no component source; UNVERIFIED. E window infeasible above ±5.12 %; seize gate degrades above ±3.10 % and can reject every healthy unit above ±4.05 %.
5. **Seize-gate lockouts:** primaries with actual slip 5.466–5.690 N·m may lock out on some sessions (P4 every session). Availability risk (§3d).
6. **Double fault only (primary seized and E failed):** the drive-limit stall puts 7.899 N·m joint = 12.53 N·m arm at k_hi (13.16 N·m if a separate 5 % current tolerance is real), above Rule B 10 N·m. Any single fault stays <= 10.0 N·m arm (primary working, slip <= 6.304 joint), or <= 9.70 N·m with the primary seized and E working. The current-tolerance basis needs bench/datasheet verification.
7. Phase-switch DC rating, TVS clamp, inductance and Kt basis unknown; DC category limits FC-cited, not checked against the standard.
8. Healthy back-drive can trip E at 5.873–6.304 N·m (safe-side nuisance trip).
9. 70 N is the humerus value; forearm UNVERIFIED (B-A3).
10. x_act has no source (B-A2, CAD needed).

### 5b. D-1 DECIDED: T09 (EMG loss off by 200 ms) vs B9 (arm drop <= 10°)
Decision: Charlie, 2026-11-15 20:56 KST (relayed by Seren). **Option 1, start-torque clamp 6.304 N·m.**
- Why a decision was needed: no down-ramp rate meets both (T09 cap-start needs rate_dn >= 50.03 N·m/s; B9 e-stop allows <= 48.90 N·m/s). rate_dn stays 40 N·m/s. (Rev I: 48.90 was the k = 1 basis; superseded by §5c.)
- Clamp: joint torque command <= 6.304 N·m whenever signal loss can start (all k), plus Rule B 10/k. t_off = t_det + (min(6.304, 10/k) − T_resid/k)/rate_dn.

| k | Start torque (N·m) | t_off (ms) | Margin (ms) | Pass |
|---|---|---|---|---|
| 0.4138 | 6.304 | 177.4 | 22.6 | PASS |
| 1.0 | 6.304 | 195.1 | 4.893 | PASS |
| 1.266 | 6.304 | 197.7 | 2.267 | PASS |
| 1.5862 | 6.304 | 199.73 | 0.274 | PASS (worst over a dense k scan) |
- Cost: **no deliverable assist lost** while the drive current limit stays 2.006 A: deliverable forward is <= 5.403 N·m (drive limit; primary slip 5.148–5.690), below the clamp. Clamp is 1.466 N·m above need 4.838. B9: see §5c (Rev I: fails at rate_dn 40 on the consistent basis).
- Condition: the drive current limit is **not** re-derived from the clamp (that would give 1.604 A and forward 3.908–4.320 N·m, below need).
- Rejected: Option 2 (keep the 7.899 cap start; worst t_off 237.6 ms, residual 2.404 N·m arm at k 1.266 at 200 ms vs 0.5).

### 5c. D-2 OPEN: B9 on one torque basis (Rev I)
**Basis.** T = device joint torque. rate_dn acts on T. Arm torque = k·T. calc_SN5.py `fault()` L235–236 sets T0 = min(assist share of Mr·g, device caps) and Th = Mr·g − T0, and L245 uses T directly in the arm equation (arm = device, k = 1). L244 checks T·k <= T_resid (arm = k × device). So rate_dn is device-side, and the Rev H B9 input was device torque used as arm torque. Rev I sim: θ'' = (k·T + T_h − M_r·g·sin θ − b_h·ω)/J, T_h = M_r·g − k·T0, 0.1 ms Euler, catch at 200 ms, limit 10°. Check: at k = 1 it gives e-stop 8.742° (= Rev H).

Starts: **assist** T0 = min(5.149/k, 6.304, 7.899, 10/k) (B9 as defined); **deliv** T0 = min(5.403, 10/k) (drive limit 2.006 A); **clamp** T0 = min(6.304, 7.899, 10/k) (same start as T09).

**Drop at rate_dn 40 N·m/s (°), k = 0.4138 / 1.0 / 1.266 / 1.5862:**
| Path | Assist start | Clamp start | Fails from k (assist / clamp) |
|---|---|---|---|
| E-stop (STO 150 ms) | 3.760 / 8.742 / **10.21** / **11.46** | 3.760 / 9.079 / **11.49** / **14.39** | 1.222 / 1.102 |
| Comm loss (t_det 3 ms) | 3.596 / 8.387 / 9.819 / **11.05** | 3.596 / 8.682 / **10.99** / **13.76** | 1.306 / 1.152 |
| EMG loss (t_det 50 ms) | 1.601 / 3.857 / 4.733 / 5.541 | 1.601 / 3.868 / 4.896 / 6.134 | PASS all k |

**Max passing rate_dn for B9 (N·m/s), worst k (always k_hi):**
| Path | Assist | Deliv | Clamp | Clamp start at k = 1 |
|---|---|---|---|---|
| E-stop | 30.83 | 26.64 | **25.63** | 44.88 |
| Comm | 32.95 | 28.82 | **28.82** | 47.33 |
| EMG | >= 300 (search limit) | 76.69 | **69.55** | 220.1 |

**T09 at rate_dn 40 (clamp start, worst k):** e-stop 149.7 ms (ramp; STO at 150 ms is the backstop), comm 152.7 ms, EMG 199.73 ms (margin 0.274 ms). T09 min rate (clamp start): EMG 39.93, comm 30.40, e-stop none (STO). Deliv start: EMG 33.92, comm 25.83.

**B9 start basis (part of D-2, not decided).** Every window depends on it.
| Basis | Device torque when the fault starts | Fault case it represents |
|---|---|---|
| Assist | min(5.149/k, 6.304, 7.899, 10/k) | normal assist share at the 90° hold (B9 as first defined) |
| Deliv | min(5.403, 10/k) | most the drive can deliver at 2.006 A (+5 %), drive limit working |
| Clamp | min(6.304, 7.899, 10/k) | reachable only with the drive limit lost, then a trigger (an e-stop may be pressed because of that fault). 6.304 is an upper bound: with the primary working the start is <= 5.690 (its forward slip maximum); 6.304 also needs a seized primary, and then E trips at <= 6.113 |

**Windows (N·m/s; T09 min from the 6.304 command, B9 max at k_hi):**
| Basis | E-stop | Comm | EMG |
|---|---|---|---|
| Assist | <= 30.83 | 30.40–32.95 | >= 39.93 (B9 never binds) |
| Deliv | <= 26.64 | empty (30.40 > 28.82); 25.83–28.82 only if the ramp starts from the delivered 5.403 | 39.93–76.69 (33.92–76.69 if the ramp starts from 5.403) |
| Clamp | <= 25.63 | empty (30.40 > 28.82) | 39.93–69.55 |

Hybrid start (command 6.304, drive caps actual at 5.403) removed as a basis: with the drive limit working the actual start can be 5.403 at any command up to 6.304, and at the hybrid ceilings (e-stop 39.91, comm 41.59, EMG 104.7) the drops from a 5.403 start are 13.99° / 13.85° / 11.51°. Its worst case is the deliv basis.

**Single shared rate:** with no STO on EMG or comm loss it needs >= 39.93 and is allowed 30.83 / 26.64 / 25.63 (assist / deliv / clamp): infeasible on every basis. **With STO at 150 ms on all three triggers, one rate <= 25.63 passes both: T09 by STO at 150 ms, EMG drop 5.064° at 25.63.** Faster EMG detection can't rescue a single rate without STO (needs t_det <= −33.69 ms). The 2.006 A drive limit is the same under every option; it becomes a safety bound only under B.

**Options (none picked; D-2 for Charlie). Same fields for each. Rates N·m/s as e-stop / comm / EMG. "Drive limit lost" = single fault, start rises to the 6.304 clamp, drop at k_hi at the option's max rates (upper bound; see the note below the table for the 5.690 start with the primary working). Every ceiling below is the rate where the drop is exactly 10°, so every option has zero B9 margin at its ceiling; margin comes only from choosing a rate below it.**
| # | What | Rates | How T09 is met | Drive limit lost | D-1 interaction | What changes | Must validate | For | Against |
|---|---|---|---|---|---|---|---|---|---|
| A | Per-path rates, clamp basis, comm loss also trips STO (timed from onset) | <= 25.63 / <= 26.95 (27.26 if STO is 150 ms after detection) / 39.93–69.55 | e-stop and comm: STO at 150 ms; EMG: ramp (149.8 ms at 60) | covered (clamp basis) | clamp 6.304 and 2.006 A unchanged | 3 rates; comm watchdog trips STO; torque step at STO cut-in: e-stop 2.460 N·m device (3.902 arm), comm 2.342 (3.715 arm) at k_hi | STO path independent of comm; step acceptable to the user; B-A15 | no reliance on drive limit | STO torque step; 3 rates to set and test |
| B | Per-path rates, deliv basis, drive limit made safety-rated | <= 26.64 / empty from the 6.304 command (28.82 gives 210.8 ms), 25.83–28.82 only if the ramp starts from the delivered 5.403 / 39.93–76.69 (33.92–76.69 from 5.403) | ramp | e-stop 10.31°, comm 10.00°, EMG 10.67° (all at or over 10°) | clamp 6.304 unchanged; 2.006 A unchanged in value but becomes a safety bound (§3, §4 "not a safety channel" no longer true) | ramp start from delivered torque in firmware | drive-limit integrity, loss diagnostic, current tolerance (§4); B-A15 | no STO on comm/EMG | single fault at or over 10°; new safety function; comm window needs a firmware condition; 3 rates to set and test |
| C | Cut k_hi by limiting the fitting offset envelope e (100 mm today) | one rate 40 on the basis whose flip is met (rate-40 flips: assist 1.222 / 1.306, deliv 1.131 / 1.180, clamp 1.102 / 1.152, e-stop / comm). At the §2c cap (k_hi 1.182), clamp basis: with E one rate <= 36.79 (STO on all triggers); with A e-stop <= 36.79, comm <= 38.69 with STO (38.88 without; T09 comm min 29.85), EMG 39.21–121.7 | ramp: 196.3 ms at k_hi 1.102, 197.4 ms at 1.222 | covered only for k_hi <= 1.102 (clamp flip) | 10/k_hi 9.074 / 8.183 > 7.899, so the 6.304 clamp can stay; any change is Charlie's | k_hi <= 1.102 / 1.152 / 1.222 / 1.306 needs e <= 17.84 / 26.57 / 38.75 / 53.29 mm. §2c no-stop cap e <= 31.88 mm gives k_hi 1.182. Rule B s_min 93.28 / 98.19 mm at 1.102 and 103.4 / 108.9 mm at 1.222 (nominal / −5 %), so 141.3 mm no longer governs | fit envelope in CAD; every k-dependent number re-run; B-A15 | one rate; no new safety function | users with offsets above about 18–39 mm excluded or refit. At k_hi 1.222 (or the 1.182 §2c cap) one rate 40 with no STO passes only on the assist basis: a device at its deliverable maximum gives 10.80° / 10.36° at 1.222 and 10.45° / 10.02° at 1.182 (e-stop / comm, rate 40, no fault) |
| D | Accept the assist basis for B9 | <= 30.83 / 30.40–32.95 (window 2.544) / >= 39.93 | ramp; e-stop STO backstop | e-stop 11.59°, comm 11.43° (fail); EMG passes up to 69.55, fails above | clamp 6.304 and 2.006 A unchanged | 3 rates in firmware (e-stop, comm, EMG as listed); basis choice recorded | B-A15 | no new safety function | drive-limit fault not covered; with no fault, a device at its deliverable maximum fails D's ceilings (e-stop 11.28°, comm 11.37°); narrow comm window; 3 rates to set and test |
| E | STO at 150 ms on all three triggers, one rate | <= 25.63 on every path | STO at 150 ms on every path | covered (clamp basis) | clamp 6.304 and 2.006 A unchanged | EMG and comm loss both trip STO; step at cut-in at 25.63: e-stop 3.902, comm 4.024, EMG 5.935 N·m arm at k_hi | STO independent of comm and EMG chain; step acceptable; B-A15 | one rate; no reliance on drive limit | largest STO steps |
| G | Command clamp set to 5.403 (changes the D-1 value; Charlie's) | <= 26.64 / 25.83–28.82 / 33.92–76.69 | ramp from 5.403 | covered only if the clamp holds actual torque <= 5.403 at +5 % torque constant (required spec: current clamp in firmware at 2.006 A); a torque command clamp converted with the nominal torque constant allows up to 5.673 (8.999 arm at k_hi): 10.09° / 10.00° / 10.22° | clamp 6.304 → 5.403; 2.006 A unchanged, not re-derived (D-1 condition holds) | deliverable unchanged (cost 0.0 N·m); clamp 0.565 N·m above need 4.838 | clamp holds actual <= 5.403 at +5 % torque constant (current clamp at 2.006 A); B-A15 | B's windows without relying on the drive limit | D-1 value changes; comm window 25.83–28.82 |

**Drive limit lost with the primary limiter working (single fault):** forward joint torque is capped at the primary slip maximum 5.690 (9.025 arm at k_hi), so the column above (6.304 start) is an upper bound. At a 5.690 start: B 10.10° / 10.00° / 10.24° (e-stop / comm / EMG), D 11.38° / 11.41° (e-stop / comm), D's EMG passes up to 73.65; A/E ceilings would be 26.32 (e-stop) / 27.68 (comm with STO). No conclusion changes: B stays at or over 10°, D still fails, A/E/G stay covered.

**Combinations.** The B9 basis is one choice: A, E and G use the clamp basis (G's clamp is 5.403), B uses deliv, D uses assist; these bases are exclusive. A and E are exclusive (per-path rates with STO on comm vs one rate with STO on all). G can be combined with A or E (lower start, same STO paths; not computed). C can be combined with any basis. With one rate 40 and no STO, C at the §2c cap (k_hi 1.182) works only with D's basis (deliv flips at 1.131, clamp at 1.102 at rate 40), and C with the clamp basis needs e <= 17.84 mm. With A or E, C at the cap works on the clamp basis at those options' rates recomputed at k_hi 1.182: C + E one rate <= 36.79 with STO on all triggers; C + A e-stop <= 36.79, comm <= 38.69 with STO, EMG 39.21–121.7.

Not evaluated: an arm-side rate (device rate scaled by 1/k), since it needs k known at run time.

**Catch-time sensitivity (B-A15):** clamp-basis e-stop ceiling at k_hi is 37.64 / 25.63 / 20.49 / 3.050 N·m/s for a catch at 180 / 200 / 210 / 250 ms. Option A and E ceilings have zero margin at the 200 ms catch. These are 0.1 ms Euler values; they sit at or below FC's converged values, so they are on the safe side. B-A15 and the 200 ms catch remain UNVERIFIED.
Sensitivity: EMG t_det +20 % moves the clamp-basis EMG window to 42.78–93.00 (still open).

**Handoff checklist (every "must be verified"):** primary slip ±5 % and mass; E sensor ±2 % (UNVERIFIED spec); E chain time vs measured rise rate; phase switch block and break >= max(89.7 V, TVS V_C,max), DC break 2.458 A at rated L/R 3.333 ms, per-pole weld feedback, normally-open; TVS bidirectional and V_C,max; motor winding, L_ll, R_ll, pole pairs, Kt basis; open-phase drag <= 0.5 N·m arm; seize-test reading ±2 % (UNVERIFIED spec); P3 reference accuracy; P1 5 V excitation, R_pd and source current; P6 source margin (B-A13); DC category limits vs IEC 60947-4-1; end-stop loads in CAD; L_link and force-point stop in CAD; x_act; 70 N forearm; D-1 clamp 6.304 implemented in firmware and drive limit 2.006 A unchanged; drive current tolerance (one combined 5 % or separate); drive bus capacitance (B-A14); D-2 choice and per-path rates; B9 human model (catch time, hold torque, b_h); comm-loss STO path independence (A, E); drive-limit integrity, diagnostic and current tolerance (B); ramp start from delivered torque (B); fit envelope e (C); clamp 5.403 held as actual torque at +5 % torque constant, e.g. current clamp in firmware at 2.006 A (G); C combined with A or E: rates at the fitted k_hi (C); STO torque step acceptability (A, E).

## 6. Bench plan additions (Rev E, tests P1–P8)
**Power-on tests (every session before donning, and again after every E trip and before every re-enable):**
| Test | Method | Pass |
|---|---|---|
| P1 weld check | Drive disabled (gates off), joint at rest (back-EMF reads as a false weld above 41.35–47.75 deg/s). Command all 3 poles open. Mirror contact: read each. Voltage sense: motor-side pull-down R_pd per terminal to a motor-side reference; apply 5 V DC on the drive side of each pole with source current >= 7.5 V/R_pd (including drive-node loading); read the motor side. Voltage sense valid only with drive bus >= 4.3 V or the drive side isolated: at 0 V bus the high-side bridge diodes clamp the excitation to about 0.7 V (a weld reads open) until the source charges the bus (0.57 / 2.695 / 5.733 s for 100 / 470 / 1000 µF at 0.75 mA, B-A14). Mirror-contact option unaffected. Other sneak paths: TVS leakage, drive phase-sense dividers | every pole reads open (mirror) or motor side < 2.5 V; else no enable |
| P2 phase-open zero current | Poles open, drive commands current | measured phase current = 0 (within sensor noise) |
| P3 E sensor zero/span | Compare E sensor with a reference at 0 and at a span point near the trip, 5.991 N·m. Reference accuracy t_ref must be stated | agree within (2 % − t_ref): 1.8 / 1.5 / 1.0 % for t_ref 0.2 / 0.5 / 1 % |
| P4 seize test (§3d) | Joint fixtured, ramp to slip, abort 2.410 A | R_slip 4.935–5.576 N·m and no E trip; else lockout |

**Qualification tests (bench, once per build):**
| Test | Method | Pass |
|---|---|---|
| P5 open-phase drag | Poles open, back-drive at 700 and 1066 deg/s | drag <= 0.5 N·m arm |
| P6 E trip by back-drive (over-bound case) | Doffed, joint in a fixture, no person. Primary locked (seized surrogate), E armed, **drive energised and holding at its 2.006 A limit** (the hold is the reaction; idle drive gives none). External source >= 9.479 N·m (hold reaction 7.899 × 1.2, B-A13; 9.953 if a separate 5 % current tolerance applies) drives the joint at controlled dT/dt. Log rise rate (B-A8), torque at trip, time to i = 0, peak torque | **governing:** peak <= 6.304 N·m; trip at 5.873–6.113 |
| P7 E trip calibration | Ramp applied joint torque slowly | trip at 5.873–6.113 N·m |
| P8 switch break and chain time | Break 2.458 A at bus 25.2 V, motor-side back-EMF source; time from applied torque crossing the set point (reference sensor) to phase current zero | opens, no restrike, no loop current after open; chain time <= 0.191 / P6 rise rate |

**B5 abort current (drive side):** abort any powered joint-locked test if the drive reports current > T_b/(K_f·(1 + 0.02)) = **2.410 A**.

**B8 T09 (EMG loss, off by 200 ms) at the real arm k range** (grid k_lo 0.4138 to k_hi 1.5862). With the D-1 clamp, see §5b table (all PASS, worst 199.73 ms). Unclamped cap-start case kept for reference: t_off = t_det + (cap − T_resid/k)/rate_dn, t_det 50 ms, rate_dn 40 N·m/s, cap = min(7.899, 10/k):
| k | Cap (N·m) | t_off cap-start (ms) | Pass | rate_dn needed | t_off held load, Rev I basis, start min(5.149/k, caps) (ms) |
|---|---|---|---|---|---|
| 0.4138 | 7.899 | 217.3 | FAIL | 44.6 | 177.4 PASS |
| 1.0 | 7.899 | 235.0 | FAIL | 49.33 | 166.2 PASS |
| 1.266 | 7.899 | 237.6 | FAIL | 50.03 | 141.8 PASS |
| 1.5862 | 6.304 | 199.7 | PASS (0.274 ms) | 39.93 | 123.3 PASS |
Test T09 at k 1.0, 1.266 and 1.5862 from the 6.304 clamp; record the real t_off (pass <= 200 ms). Margin at k 1.5862 is 0.274 ms, less than one 1 ms loop tick; t_det +0.55 %, rate_dn −0.18 % or T_resid −3.5 % flips it, so measure t_det, rate_dn and T_resid at the bench.

**B9 arm drop (90° hold with payload, limit 10°), Rev I consistent basis:** at rate_dn 40 **FAIL** at k_hi: e-stop 11.46°, comm 11.05° (assist start); EMG 5.541° PASS. Rev H's "PASS at every k" (8.387 / 3.857 / 8.742°) was the k = 1 basis only. See §5c. Bench: dummy arm with payload at 90°, each path at k 1.0, 1.266 and 1.5862, at the D-2 rates; pass drop <= 10° at 200 ms.

Labels kept: x_act 0.10 m (UNVERIFIED, CAD), 70 N (humerus value, UNVERIFIED for forearm).

## 9. Appendix: calc script
`/workspace/exo/calc_SN5_benchC_rules.py` (imports calc_revC.py, calc_SN5.py; Rev D–L blocks at end; Rev F uses a local corrected copy of the fault sim, calc_SN5.py unchanged). Full output `benchC_rules_out.json` (`revD`–`revL`), log `run_revL.txt`. Number check: `numcheck_benchC.py`. Backups: `calc_SN5_benchC_rules_revC_bak.py`, `_revD_bak.py`, `_revE_bak.py`, `_revF_bak.py`, `_revG_bak.py`, `_revH_bak.py`, `_revI_bak.py`, `_revJ_bak.py`, `_revK_bak.py`, `_revL_bak.py`.
