# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev D, 2026-11-15
**Change log (Rev C to Rev D, FC round 3 fixes; attempt 2, round 1 of 3):**
1. (critical) Phase switch: **all 3 phase lines switched**, each pole with its own weld detection (force-guided mirror contact per IEC 61810-3, or per-pole voltage sense). Weld table shows a single weld leaves 1 connected terminal (no loop) and is caught at the next power-on. 2-of-3 withdrawn. §3c.
2. (critical) Seize test redesigned: joint fixtured, test current 2.337 A at ±2 % test-mode torque accuracy, pass/fail by motor-vs-joint relative rotation, not by E. Healthy primary always slips (margin 0.184 N·m); seized max 6.113 <= 6.304 bound. §3d.
3. Blocking voltage >= **89.7 V** (Kt per peak phase amp); 81.0 V if Kt is line-line peak. Kt basis is a required datasheet field. §3c.
4. Winding: wye required; delta only with measured open-phase drag. Inductance, pole count, Kt basis required. DC break rating with L/R >= 3.33 ms (DC-5 class as cited). Turn-off energy table 0.1–2 mH. No RC across open contacts; TVS standoff >= 89.7 V. §3c.
5. Option E set point **5.991 N·m** with E sensor **±2 %** (was ±5 %): actual trip 5.873–6.113, 0.184 N·m above max healthy slip, 0.191 N·m below bound, t_resp <= 1.27 ms at 150 N·m/s. The Rev C set 5.534 sat inside the slip band and is withdrawn. §3b.
6. Torque-rise rate stays UNVERIFIED; measurement added to the bench plan (P4).
7. 141.3 mm stop: 29.1 % of offset positions sit on an end stop; capacity without a stop is 31.8 mm. CAD-required open item with the loads to check. §2c.
8. Bench plan §6 added: B5, B8, B9, power-on tests P1–P6. x_act and 70 N stay labelled.
9. Rule A: forearm COM (0.43 L_fa) governs, per Charlie; midpoint kept as a note.

Earlier change logs (Rev A–C): see `SN5_BenchC_rules_RevC.md`.

Script: `/workspace/exo/calc_SN5_benchC_rules.py` (Rev D block at the end, `O["revD"]`). Output `benchC_rules_out.json`, log `run_revD.txt`. Rev A/B/C kept as `SN5_BenchC_rules_RevA.md` / `_RevB.md` / `_RevC.md`.

## 0. Assumptions
| ID | Value | Why | If wrong |
|---|---|---|---|
| B-A1 | L_ua = 0.326 m | Researchy reference, H 1.75 m | Swept 0.283 / 0.30 / 0.326 / 0.344 m. Flips in §1. |
| B-A2 | Actuator + limiter CG x_act = 0.10 m proximal of elbow | No CAD source (UNVERIFIED, CAD needed) | Swept 0–0.20 m. Flip points in §1. |
| B-A3 | Behrens 70 N (humerus) applied at the forearm force point | Seren: conservative (UNVERIFIED for forearm) | Forearm value must be verified |
| B-A4 | Rule A reference = forearm COM 0.43 L_fa | Charlie decision, 2026-11-15 | Midpoint kept as note only |
| B-A5 | E torque sensor gain tolerance ±2 % (REQUIRED spec, was assumed ±5 %) | Needed so E trips above the healthy slip band | Sweep §3b: ±5 % leaves 0.007 N·m; above ±5.12 % no set point exists |
| B-A6 | Seized-limiter backup REQUIRED | Seren assumption after FC #2 | — |
| B-A7 | Rule B governed by FC conservative model | Seren assumption | §2c end-stop item |
| B-A8 | Torque-rise rate with primary seized: 150 and 1500 N·m/s | Synthetic; UNVERIFIED | Sets E response time; measured in P4 |
| B-A9 | Seize-test joint torque accuracy ±2 % (current, Kt, η combined, test mode) | Needed for a non-overlapping test window | Sweep §3d: ±5 % leaves 0.007 N·m each side |
| B-A10 | Phase inductance L_ll 0.1–2 mH | No datasheet; range swept | Above 2 mH, L/R > 3.33 ms: re-check DC category |
| B-A11 | Kt basis unknown (line-line peak or per peak phase amp) | Not in any source | Blocking spec uses the higher (89.7 V) |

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
- Fraction of offset positions on a stop = share of grid points with s_B < 141.3 mm or > 250 mm = **29.1 %** (25.2 % on the low stop). FC's finer grid gives 29.0 %.
- Interface capacity with no stop contact (bisection on e, all s_B in 141.3–250 mm) = **31.8 mm**, vs Rev C e_cap 69.5 mm (cited) and the 100 mm design offset.
- Consequence: on a stop, F = T_j/d and k = s/d do not hold. **Neither the k(s) model nor the conservative model is valid on the stop.** Rule B and the 10 N·m arm limit are unproven for 29.1 % of positions.
- No geometry in this package avoids it: at e 100 mm the force point spans 63.2–277.9 mm (214.7 mm), about twice the 108.7 mm window. CAD must either cut the offset envelope to ≤ 31.8 mm (fitting procedure) or prove the stop cases.

**Loads CAD must check at the stop (all UNVERIFIED):**
| Load | Basis | Value |
|---|---|---|
| Link force into carriage at the stop | F = T_j/d_min = 6.304 N·m / 99.12 mm | 63.6 N (must verify; d on the stop is not modelled) |
| Along-rail stop reaction | link force component along rail, from CAD geometry | not computed |
| Stop impact | carriage mass × closing speed, from CAD + dynamics | not computed |
| Arm torque and cuff pinch on the stop | must be <= 10 N·m and <= 70 N | not computed |

## 3. Seized limiter: backup REQUIRED (B-A6)
- Drive current limit (Rule B sizing): I = cap/K_bd = 7.899 / 3.9375 = **2.006 A**. Not a safety channel. Driving at 2.006 A gives only 4.888–5.403 N·m (K_f·I·(1 ∓ 0.05)), so it can't always slip a healthy primary (slip 5.148–5.690). This is why the seize test uses a separate test current (§3d).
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
- t_resp <= (T_b − actual trip max)/(dT/dt) = 0.191/(dT/dt). Rise rate UNVERIFIED (B-A8); E is unverified for timing until P4.
- Back-drive: a healthy primary slips up to 6.304 N·m back-driven, so E can trip at 5.873–6.304 during hard back-drive. That is a safe-side nuisance trip (phases open). Logged in §5.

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
- Required: DC break rating at >= 89.7 V, >= 2.458 A, τ >= 3.333 ms (DC-5 class or equivalent stated DC rating), turn-off energy >= 6.041 mJ per pole. Category limits are FC-cited (IEC 60947-4-1 via ABB catalogue): must be verified against the standard.
- **No loop-forming suppression:** no RC or capacitor across an open contact. Any TVS clamp: standoff >= 89.7 V so it never conducts at back-EMF + bus. Absorber across the motor side only if it can't close a phase loop below 89.7 V.

### 3d. Primary seize test (redesigned)
- Setup: device doffed, joint locked in a fixture (no person). E armed.
- Test current window (driving, joint locked): I >= S_max/(K_f·(1 − i)) and I <= T_b/(K_f·(1 + i)), K_f = 2.565 N·m/A, i = test-mode torque accuracy.
| i | I window (A) | I_test | Joint torque at I_test | Above S_max | Below T_b |
|---|---|---|---|---|---|
| ±1 % | 2.241–2.433 | 2.337 | 5.935–6.054 | 0.245 | 0.250 |
| **±2 % (required)** | **2.263–2.410** | **2.337** | **5.873–6.113** | **0.184** | **0.191** |
| ±3 % | 2.287–2.386 | 2.336 | 5.813–6.173 | 0.124 | 0.131 |
| ±4 % | 2.311–2.363 | 2.337 | 5.754–6.234 | 0.0649 | 0.0703 |
| ±5 % | 2.335–2.341 | 2.338 | 5.697–6.296 | 0.0071 | 0.0079 |
- At ±5 % (drive tolerance as in Rev C) the window is only 2.335–2.341 A: not usable. Required: test-mode joint-torque accuracy ±2 % (current, Kt, η combined), set by calibration on the bench.
- Procedure: ramp to I_test = 2.337 A, hold, measure motor angle vs joint angle.
  - **PASS (healthy):** relative rotation >= the slip threshold (value set by encoder resolution, must be set at bench) and E did not trip. Healthy max slip 5.690 < applied 5.873, so a healthy primary always slips, and 5.690 < E actual trip min 5.873, so E never trips on a healthy unit.
  - **FAIL (seized):** no relative rotation (E may or may not trip; applied 5.873–6.113 overlaps E 5.873–6.113, so E is not the discriminator). Device locks out.
  - Seized worst torque 6.113 <= 6.304 bound: the test itself stays inside the bound.

## 4. Required specs
| Item | Required spec | Confidence |
|---|---|---|
| Primary limiter | Planetary output before capstan, at x_act. Slip at its shaft 1.0837–1.1978 N·m, ±5 %. Mass <= max in §1 (COM) | must be verified against datasheet |
| E torque sensor | Own joint-torque sensor, gain tolerance ±2 %, own power and logic | must be verified against datasheet |
| E trip set | 5.991 N·m joint (actual trip 5.873–6.113) | computed; t_resp UNVERIFIED |
| E response time | t_resp <= 0.191 N·m / measured dT/dt (1.27 ms at 150, 0.127 ms at 1500 N·m/s) | UNVERIFIED until P4 |
| Phase switch | 3 of 3 poles, normally-open, open-never-short, outside drive; per-pole weld feedback (mirror contact or voltage sense); block >= 89.7 V; DC break >= 2.458 A at τ >= 3.333 ms, >= 6.041 mJ per pole; no RC across contacts; TVS standoff >= 89.7 V | must be verified against datasheet |
| Motor | Wye winding (delta only if P5 passes); datasheet must give L_ll, R_ll, pole pairs, Kt basis | must be verified against datasheet |
| Seize-test mode | Joint torque accuracy ±2 %, I_test 2.337 A, drive-side abort 2.410 A | must be verified at bench |
| Drive current limit | 2.006 A (Rule B sizing), not a safety channel | must be verified against datasheet |
| Link / rail | Force point >= 141.3 mm (governing). L_link >= 183.1 mm (exact min 174.65 mm). End-stop cases per §2c | computed; CAD must verify |

## 5. Open risks (by impact)
1. **End stops (§2c):** 29.1 % of offset positions sit on a stop where neither model holds. Rule B and 10 N·m unproven there. CAD-required.
2. **E response time:** rise rate unknown (B-A8). E unverified until P4.
3. **T09 vs B9 conflict (§6):** starting from the cap, t_off exceeds 200 ms for k <= 1.266 (235.0 ms at k 1.0). Raising rate_dn to 50.03 N·m/s fixes T09 but e-stop drop becomes 10.16° > 10°. Needs a decision (cap at loss onset, or limit start torque); not changed here.
4. **Tight tolerances:** E sensor and seize-test torque both need ±2 %. Above ±5.12 % no window exists.
5. Phase-switch DC rating, inductance and Kt basis unknown; DC category limits are FC-cited, not checked against the standard.
6. Healthy back-drive can trip E at 5.873–6.304 N·m (safe-side nuisance trip).
7. 70 N is the humerus value; forearm UNVERIFIED (B-A3).
8. x_act has no source (B-A2, CAD needed).

**Handoff checklist (every "must be verified"):** primary slip ±5 % and mass; E sensor ±2 %; E t_resp vs measured rise rate; phase switch block 89.7 V, DC break 2.458 A at τ 3.333 ms, per-pole weld feedback, normally-open; motor winding, L_ll, R_ll, pole pairs, Kt basis; open-phase drag <= 0.5 N·m arm; seize-test torque accuracy ±2 %; DC category limits vs IEC 60947-4-1; end-stop loads in CAD; L_link and force-point stop in CAD; x_act; 70 N forearm.

## 6. Bench plan additions (Rev D)
**Power-on tests (every session, before donning):**
| Test | Method | Pass |
|---|---|---|
| P1 weld check | Command all 3 poles open; read each pole's feedback | all 3 read open, else no enable |
| P2 phase-open zero current | Poles open, drive commands current | measured phase current = 0 (within sensor noise) |
| P3 E sensor zero/span | Compare E sensor with encoder_ft at 0 and a known load | agree within ±2 % |
| P4 seize test (§3d) | Joint fixtured, I_test 2.337 A | relative rotation >= threshold and no E trip; else lockout |

**Qualification tests (bench, once per build):**
| Test | Method | Pass |
|---|---|---|
| P5 open-phase drag | Poles open, back-drive at 700 and 1066 deg/s | drag <= 0.5 N·m arm |
| P6 torque-rise rate (B-A8) | Primary locked (seized surrogate), fixture, drive steps to 2.006 A; log dT/dt and E sensor-to-open time | measured t_resp <= 0.191 N·m / measured dT/dt |
| P7 E trip calibration | Ramp applied joint torque | trip at 5.873–6.113 N·m |
| P8 switch break | Break 2.458 A at bus 25.2 V, motor-side back-EMF source | opens, no restrike, no loop current after open |

**B5 abort current (drive side):** abort any powered joint-locked test if the drive reports current > T_b/(K_f·(1 + 0.02)) = **2.410 A** (joint torque could exceed 6.304 N·m above this).

**B8 T09 (EMG loss, off by 200 ms) at the real arm k range** (grid k_lo 0.4138 to k_hi 1.5862). Cap-start case: t_off = t_det + (cap − T_resid/k)/rate_dn, t_det 50 ms, rate_dn 40 N·m/s, cap = min(7.899, 10/k):
| k | Cap (N·m) | t_off cap-start (ms) | Pass | rate_dn needed | t_off simulated, 90° hold (ms) |
|---|---|---|---|---|---|
| 0.4138 | 7.899 | 217.3 | FAIL | 44.6 | 148.5 PASS |
| 1.0 | 7.899 | 235.0 | FAIL | 49.33 | 166.2 PASS |
| 1.266 | 7.899 | 237.6 | FAIL | 50.03 | 168.8 PASS |
| 1.5862 | 6.304 | 199.7 | PASS (0.274 ms) | 39.93 | 170.8 PASS |
Test T09 at k 1.0 and k 1.266 from the cap even though it is expected to FAIL; record the real t_off.

**B9 arm drop (90° hold with payload, start torque 5.149 N·m, limit 10°):** comm 8.399°, EMG 3.872°, e-stop 8.765°: PASS at every k (the start torque is set by the assist share, not k). At rate_dn 50.03 N·m/s: comm 9.761°, EMG 4.705°, e-stop **10.16° FAIL**. See §5 item 3.

Labels kept: x_act 0.10 m (UNVERIFIED, CAD), 70 N (humerus value, UNVERIFIED for forearm).

## 9. Appendix: calc script
`/workspace/exo/calc_SN5_benchC_rules.py` (imports calc_revC.py, calc_SN5.py; Rev D block at end). Full output `benchC_rules_out.json` (`revD`), log `run_revD.txt`. Rev C script backup: `calc_SN5_benchC_rules_revC_bak.py`.
