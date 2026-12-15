# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev C, 2026-11-15
**Change log (Rev B to Rev C, FC round 2 of 3):**
1. (critical) Option E is now fully specified:
   - It opens the motor phase lines outside the drive. A supply cut or STO would leave the diode back-drive path, so neither is used.
   - It has its own torque sensor, not encoder_ft.
   - Trip set window corrected to 5.080–5.989 N·m (sensor-gain convention).
   - Required response time written as a formula. The torque-rise rate is unknown, so E is marked unverified for timing. See §3.
2. (major) Governing Rule B spec = FC conservative model (Seren assumption): force point >= **141.3 mm** including −5 % position tolerance (134.3 mm nominal). k(s) is kept only as a note. The k_hi choice and the bin rule are stated. See §2.
3. (major) Option M is labelled **not acceptable as sole backup**: no diversity, a seized primary can't be detected, and it fails at η_cap,bd 0.90. Recommended: Option E.
4. (minor) L_ua 0.344 flip point added (x_act 0.0109 m). Exact L_link minimum 174.65 mm noted beside the 183.1 mm spec.

**Change log (Rev A to Rev B, FC round 1 of 3):**
1. (critical) The Rev A fix "force point >= 122 mm" is withdrawn. Rule B is re-derived two ways: with k(s) from the interface geometry, and with FC's conservative model (k_hi at every s). See §2.
2. (critical) Split forward/back-drive current limits are dropped as a safety means. Stall gives 9.217 N·m at the joint. Seized-limiter backup = REQUIRED (Seren assumption, reversible). Its required spec is in §3.
3. (major) Limiter location is stated consistently: **planetary output, before the capstan, on the actuator at x_act**. Motor shaft is infeasible. Elbow joint passes on torque but fails Rule A on mass. See §2b.
4. Rule A is computed for both readings, forearm COM (0.43 L_fa) and forearm midpoint (0.5 L_fa). Charlie picks.
5. Sweep extended: all mass ends, L_ua 0.283 m, x_act flip points. Current limit resized for Rule B. 100 mm framing corrected. "Nominal bound" wording fixed. k(s) table added. Item positions listed.

Script: `/workspace/exo/calc_SN5_benchC_rules.py` (Rev B block at the end). Output: `benchC_rules_out.json`. Rev A / Rev B kept as `SN5_BenchC_rules_RevA.md` / `SN5_BenchC_rules_RevB.md`.

## 0. Assumptions
| ID | Value | Why | If wrong |
|---|---|---|---|
| B-A1 | L_ua = 0.326 m | Researchy reference, H 1.75 m | Swept 0.283 / 0.30 / 0.326 / 0.344 m. Flips are listed in §1. |
| B-A2 | Actuator + limiter CG x_act = 0.10 m proximal of elbow | No CAD or layout source. Motor and planetary sit on the upper-arm frame, which spans the upper cuff (60–240 mm) | Swept 0–0.20 m. The x_act where each case flips is in §1. Needs CAD. |
| B-A3 | Behrens 70 N (humerus) applied at the forearm force point | Seren: conservative | The forearm-specific value must be verified |
| B-A4 | Rule A reference point: COM 0.43 L_fa **or** midpoint 0.5 L_fa | Charlie's text says "midpoint"; Researchy used COM | Both computed. Only the Rev C act + 1.0 kg joint magnet changes verdict. |
| B-A5 | Backup torque-monitor tolerance ±5 % | Typical order; no source | Trip window in §3 |
| B-A6 | Seized-limiter backup REQUIRED | Seren assumption after FC #2 (reversible, logged) | — |
| B-A7 | Rule B governed by FC conservative model (k_hi at every force point) | Seren assumption after FC r2 #6 (reversible, logged). Rev C interface capacity e_cap 69.5 mm (cited from EMG_Exo_Package_RevC.md, not this script) < 100 mm design offset, so 11.2 % of positions hit an end stop | If CAD shows no end-stop contact over the real offset envelope, k(s) may relax the force-point limit |
| B-A8 | Torque-rise rate at the joint with primary seized: 150 and 1500 N·m/s | Synthetic (FC r2); no measured or simulated value exists | Sets the Option E response time. Must be measured |

## 1. Rule A: shoulder-load budget
M_sh_lim = m_ref·g·(L_ua + c·L_fa); M_el_lim = m_ref·g·c·L_fa (m_ref 1.5 kg, L_fa 0.27 m, L_ua 0.326 m).
| Reading | c | M_sh_lim | M_el_lim |
|---|---|---|---|
| Forearm COM | 0.43 | 6.503 N·m | 1.708 N·m |
| Forearm midpoint | 0.5 | 6.781 N·m | 1.986 N·m |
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

**Margin = M_sh_lim − M_sh (N·m), COM / midpoint:**
| Limiter (position) | kg | Act 0.27 | Act 0.485 | Act 0.621 |
|---|---|---|---|---|
| Magnet, planetary output (x_act) | 0.32 | +2.231 / +2.509 PASS | +1.755 / +2.033 PASS | +1.453 / +1.731 PASS |
| Magnet, planetary output (x_act) | 0.48 | +1.877 / +2.155 PASS | +1.40 / +1.678 PASS | +1.099 / +1.377 PASS |
| Magnet at joint | 1.0 | −0.256 FAIL / **+0.022 PASS** | −0.733 / −0.455 FAIL | −1.034 / −0.756 FAIL |
| Magnet at joint | 2.5 | −5.052 / −4.774 FAIL | −5.528 / −5.25 FAIL | −5.83 / −5.552 FAIL |
| Spring-wrap pair at joint | 2.136 | −3.888 / −3.61 FAIL | −4.365 / −4.087 FAIL | −4.666 / −4.388 FAIL |
Elbow moment is 0.494 N·m in every case, against 1.708 / 1.986: PASS.
Max limiter mass (COM / midpoint), kg: planetary output 1.327/1.452, 1.112/1.237, 0.976/1.101; at joint 0.920/1.007, 0.771/0.858, 0.676/0.763 (act 0.27 / 0.485 / 0.621).

**Sweep flips vs base (L_ua 0.326, x_act 0.10), COM reading:**
- 0.621 act + 0.48 kg magnet at planetary output: FAIL at x_act 0 (−0.03 at L_ua 0.326; −0.123 at 0.344). It passes for x_act >= 0.0027 m (L_ua 0.326) or >= 0.0109 m (L_ua 0.344).
- 1.0 kg joint magnet turns PASS:
  - Rev C act: at L_ua 0.283 for x_act >= 0.10 (+0.038 at 0.10); at L_ua 0.30 for x_act >= 0.15; at L_ua 0.326 for x_act 0.20.
  - 0.485 act: at L_ua 0.283 or 0.30 with x_act 0.20.
  - 0.621 act: at L_ua 0.283 with x_act 0.20.
- Midpoint reading:
  - Rev C act + 1.0 kg joint turns FAIL for x_act < 0.0931 m, or at L_ua 0.344 with x_act <= 0.10.
  - 0.485 / 0.621 act + 1.0 kg joint turn PASS at L_ua 0.283–0.326 with large x_act (0.15–0.20).
- 2.5 kg joint magnet and the spring-wrap pair never pass. Their flip x_act is > 0.76 m, outside the arm.

## 2. Rule B: torque cap
**Governing spec (B-A7): carriage force point >= 141.3 mm from the elbow, including −5 % position tolerance (134.3 mm nominal).**
Derivation: limiter forward min >= need, with T_cl = 70 N·s/k_hi:
s_min = need·spread·k_hi/70 N, where spread = (1+t_c)·brk/((1−t_c)·η_cap·η_cap,bd) = 1.2247.
s_min = 4.838 × 1.2247 × 1.5862 / 70 = 0.1343 m. With position tolerance: 0.1343/0.95 = 0.1413 m.
- k_hi: the unclipped 1.5862 (all offset positions, including the 11.2 % off-rail / end-stop cases) is used on purpose. Clipping to the rail drops end-stop cases where F = T_j/d doesn't hold. Clipped k_hi 1.5836 would raise T_cl by 0.0105 N·m (6.3147); the unclipped value is the safe side.
- The rail window is 100–250 mm, so the carriage travel or stop must keep the force point >= 141.3 mm (rail_lo raised, or a hard stop). The forearm cuff centre (175 mm) is unchanged.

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
| Elbow joint, after capstan | 5.704 N·m | 5.347 | PASS | FAIL except 1.0 kg magnet, midpoint reading, Rev C act |
Chosen: planetary output. Rev A's "upstream of gearbox" meant upstream of the capstan. Corrected here.

## 3. Seized limiter: backup REQUIRED (B-A6)
- Drive current limit resized to the Rule B cap: I = cap/K_bd = 7.899 / K_bd = **2.006 A**, which gives a drive-only back-drive of 7.899 N·m (> 6.304). The old 1.6049 A belonged to the replaced 8 N·m cap and gives 6.319 (> 6.304).
- Split forward/back-drive limits are **unsafe**. With the forward limit 2.341 A and the arm resisting at stall, T_j = K_bd·I_f = 3.9375 × 2.341 = 9.217 N·m at the joint. That is 11.668 N·m at the arm (k_ratio) and 14.62 (k_hi), against the 10 N·m limit. Choosing a limit also needs the velocity sign. A limit inside the same drive is not an independent channel. Rev A's "feasible at nominal" is withdrawn.
- Rev A "nominal bound 6.304" wording corrected: 6.304 N·m = 10 N·m / k_hi, the hard-limit bound. It is the same for every force point inside the iface model.

**Backup required spec (no part chosen). Recommended: Option E.**
| Requirement | Value |
|---|---|
| Function | With the primary limiter seized, joint torque <= 6.304 N·m (arm <= 10 N·m at k_hi, pinch <= 70 N) in both drive and back-drive |
| No nuisance trip | No trip below 4.838 N·m joint |
| Independence | Own joint-torque sensor, **not** encoder_ft (which feeds the controller). Own logic and own power. Shares no part with the drive (bridge, current loop, firmware, STO) or the primary limiter |

**Option E: independent torque monitor + motor phase disconnect**
- **Where power is cut:** open the motor phase lines between the drive output and the motor, outside the drive. At least 2 of 3 lines (3 of 3 recommended). The switch must open, never short the phases.
  - A supply cut or the drive's STO is **not** acceptable. Both leave the bridge diodes connected to the motor, so back-drive still rectifies into the bus (116.6 N·m at 700 deg/s, cited from SN5_Shield_RevB1.md §3.5a). STO is also inside the drive.
- **Why this stops the torque path:**
  - With at least 2 of 3 lines open, at most one motor terminal still touches the drive. There is no closed loop through the bridge or its diodes, so phase current i = 0.
  - The motor torque term is then T_em = Kt·N·i/η_bd = 0 N·m at any speed, as long as the open switch blocks the back-EMF.
  - What remains is mechanical drag only.
- **Switch ratings:**
  - Blocks line voltage >= back-EMF Ke·N·ω: 36.65 V at 700 deg/s and 55.82 V at 1066 deg/s, plus a margin to be set with the switch datasheet.
  - Breaks phase current >= 2.458 A (joint torque at the bound, driving), or 1.681 A (back-driven), plus the rise during t_resp. That rise is not computed.
  - The inductive turn-off clamp must not form a closed phase loop after the turn-off transient. Must verify.
- **Fail-safe:** normally-open. Loss of monitor power, a sensor fault or a logic fault opens the phases.
- **Trip set window** (sensor reads actual·(1 ± 0.05)):
  - set >= need·1.05 = 5.080 N·m and set <= bound·0.95 = 5.989 N·m.
  - At the mid set 5.534 N·m, actual trip is 5.271–5.826 N·m.
- **Required response time** (sensor + logic + switch open, until i = 0): t_resp <= (6.304 − T_trip,actual,max)/(dT/dt).
  - Mid set, worst sensor reading: headroom 0.478 N·m → **3.19 ms at 150 N·m/s, 0.319 ms at 1500 N·m/s**.
  - Mid set, nominal reading (FC r2 basis): 0.770 N·m → 5.13 ms / 0.513 ms.
  - Top-of-window set: headroom 0 N·m → no time. The set point must not sit at the window top.
  - **The joint torque-rise rate with the primary seized is unknown (B-A8) and must be measured. Option E is UNVERIFIED for response time until then.**
- **Open-phase drag:** <= 0.5 N·m at the arm (Rev C transparency target). Must verify.
- **Latent-fault detection:**
  - Power-on test: command the phase switch open and confirm zero phase current, and that the monitor sensor zero/span agrees with encoder_ft within tolerance.
  - Primary-limiter seize test: at power-on, drive the joint against a fixture or hard stop with the backup monitor watching. The primary must slip below the E trip set. If E trips first, the primary is seized → fault.
- **Mass at x_act, Rule A remaining, kg (COM / midpoint):**
  - Act 0.27: 1.007 / 1.132 (primary 0.32), 0.847 / 0.972 (primary 0.48).
  - Act 0.485: 0.792 / 0.917, 0.632 / 0.757.
  - Act 0.621: 0.656 / 0.781, 0.496 / 0.621.

**Option M: second slip element in series, slip 1.0837–1.1978 N·m at its shaft. NOT ACCEPTABLE as sole backup:**
1. Same part type, same shaft and same environment, so there is no diversity and shared causes (contamination, corrosion, seizing) remain.
2. A power-on slip test can't tell which element slipped, so a seized primary stays latent.
3. At η_cap,bd 0.90 its back-drive max is 6.654 N·m > 6.304.
M could only be reconsidered with a different working principle, a per-element slip sensor, and a set point re-sized for η_cap,bd 0.90. None of these is designed here.

## 4. Required specs
| Item | Required spec | Confidence |
|---|---|---|
| Primary limiter | Planetary output before capstan, at x_act. Slip at its shaft 1.0837–1.1978 N·m, ±5 %. Mass <= max in §1 | must be verified against datasheet |
| Seized-limiter backup | Option E per §3: own sensor; phase-line open outside drive, ≥2 of 3, never short; blocks >= 55.82 V; trip set 5.080–5.989 N·m; t_resp per §3 formula | must be verified; response time UNVERIFIED (rise rate unknown) |
| Drive current limit | Single limit, not a safety channel. Rule B sizing 2.006 A | must be verified against datasheet |
| Link / rail geometry | Carriage force point >= 141.3 mm from the elbow (governing). L_link >= 183.1 mm (exact min 174.65 mm) | computed; CAD must verify |

## 5. Open risks (by impact)
1. Option E response time: the joint torque-rise rate with the primary seized is unknown. E is unverified until it is measured.
2. Phase-switch rating and turn-off clamp: not computed (needs datasheet and motor inductance).
3. The force point >= 141.3 mm needs the rail stop or travel changed. It is fit-checked only by numbers, not CAD.
4. Offset envelope: Rev C interface capacity 69.5 mm < 100 mm. CAD may relax the force-point limit.
5. The 70 N value is for the humerus; the forearm value is unverified.
6. x_act has no source (CAD needed).
7. Rule A reading (COM vs midpoint): Charlie to confirm.
8. Bench B5 / B8 / B9 and the power-on tests in §3 are not yet folded into the bench plan.

**Verify checklist:** primary slip tolerance ±5 %, magnet limiter mass, independent torque sensor tolerance ±5 %, phase switch (voltage, break current, open-not-short, normally-open), open-phase drag <= 0.5 N·m arm, torque-rise rate, iface geometry and end stops in CAD, actuator CG, 70 N forearm applicability.

## 9. Appendix: calc script
`/workspace/exo/calc_SN5_benchC_rules.py` (imports calc_revC.py, calc_SN5.py). Full output: `benchC_rules_out.json`, log `run_revC.txt`.
