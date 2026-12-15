# S-N5 Limiter placement vs Rules A/B: Bench Rev C rules check, Rev B, 2026-11-15
**Change log (Rev A to Rev B, FC round 1 of 3):**
1. (critical) The Rev A fix "force point >= 122 mm" is withdrawn. Rule B is re-derived two ways: with k(s) from the interface geometry, and with FC's conservative model (k_hi at every s). See §2.
2. (critical) Split forward/back-drive current limits are dropped as a safety means. Stall gives 9.217 N·m at the joint. Seized-limiter backup = REQUIRED (Seren assumption, reversible). Its required spec is in §3.
3. (major) Limiter location is stated consistently: **planetary output, before the capstan, on the actuator at x_act**. Motor shaft is infeasible. Elbow joint passes on torque but fails Rule A on mass. See §2b.
4. Rule A is computed for both readings, forearm COM (0.43 L_fa) and forearm midpoint (0.5 L_fa). Charlie picks.
5. Sweep extended: all mass ends, L_ua 0.283 m, x_act flip points. Current limit resized for Rule B. 100 mm framing corrected. "Nominal bound" wording fixed. k(s) table added. Item positions listed.

Script: `/workspace/exo/calc_SN5_benchC_rules.py` (Rev B block at the end). Output: `benchC_rules_out.json`. Rev A kept as `SN5_BenchC_rules_RevA.md`.

## 0. Assumptions
| ID | Value | Why | If wrong |
|---|---|---|---|
| B-A1 | L_ua = 0.326 m | Researchy reference, H 1.75 m | Swept 0.283 / 0.30 / 0.326 / 0.344 m. Flips are listed in §1. |
| B-A2 | Actuator + limiter CG x_act = 0.10 m proximal of elbow | No CAD or layout source. Motor and planetary sit on the upper-arm frame, which spans the upper cuff (60–240 mm) | Swept 0–0.20 m. The x_act where each case flips is in §1. Needs CAD. |
| B-A3 | Behrens 70 N (humerus) applied at the forearm force point | Seren: conservative | The forearm-specific value must be verified |
| B-A4 | Rule A reference point: COM 0.43 L_fa **or** midpoint 0.5 L_fa | Charlie's text says "midpoint"; Researchy used COM | Both computed. Only the Rev C act + 1.0 kg joint magnet changes verdict. |
| B-A5 | Backup torque-monitor tolerance ±5 % | Typical order; no source | Trip window in §3 |
| B-A6 | Seized-limiter backup REQUIRED | Seren assumption after FC #2 (reversible, logged) | — |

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
- 0.621 act + 0.48 kg magnet at planetary output: FAIL at x_act 0 (−0.03 at L_ua 0.326; −0.123 at 0.344). It passes for x_act >= 0.0027 m.
- 1.0 kg joint magnet turns PASS:
  - Rev C act: at L_ua 0.283 for x_act >= 0.10 (+0.038 at 0.10); at L_ua 0.30 for x_act >= 0.15; at L_ua 0.326 for x_act 0.20.
  - 0.485 act: at L_ua 0.283 or 0.30 with x_act 0.20.
  - 0.621 act: at L_ua 0.283 with x_act 0.20.
- Midpoint reading:
  - Rev C act + 1.0 kg joint turns FAIL for x_act < 0.0931 m, or at L_ua 0.344 with x_act <= 0.10.
  - 0.485 / 0.621 act + 1.0 kg joint turn PASS at L_ua 0.283–0.326 with large x_act (0.15–0.20).
- 2.5 kg joint magnet and the spring-wrap pair never pass. Their flip x_act is > 0.76 m, outside the arm.

## 2. Rule B: torque cap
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
- Geometry sensitivity (L_link and hB ±5 %): L_link −5 % with hB nominal or +5 % makes Rule B govern. T_cl drops to 5.846 / 5.598 and forward min to 4.774 / 4.571, which is < need: **FAIL**. All other combinations PASS. Required spec: L_link >= nominal 183.1 mm (minus tolerance only after CAD check).
- **FC conservative model** (k_hi = 1.586 at every s, arm cap 70·s): limiter forward min >= need needs s >= **134.3 mm**, or **141.3 mm** with a −5 % force-point position tolerance. At 122 mm the forward min is 4.396 (FAIL). At 100 mm it is **3.603 N·m (−25.5 %)**, not the −8.8 % Rev A implied.
- Which model governs depends on whether k_hi and the minimum force-point distance can occur together. The iface grid says no; CAD must confirm. If CAD doesn't confirm, the requirement is a carriage force point >= 141.3 mm (rail_lo raised).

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

**Backup required spec (no part chosen):**
| Requirement | Value |
|---|---|
| Function | With the primary limiter seized, keep joint torque <= 6.304 N·m (arm <= 10 N·m at k_hi, pinch <= 70 N) |
| No nuisance trip | Must not limit or trip below 4.838 N·m joint at its own minimum |
| Independence | Shares no part with the primary limiter or the drive's current loop or firmware (own sensing, own disconnect path) |
| Option M, mechanical second slip element in series at planetary output | Slip torque at its shaft 1.0837–1.1978 N·m (same window as primary, ±5 %) |
| Option E, independent joint-torque monitor + motor power disconnect | Trip set 5.093–6.004 N·m joint (window with ±5 % sensor tol). Response time not computed (open risk). |
| Mass at x_act, Rule A remaining, kg (COM / midpoint) | Act 0.27: 1.007/1.132 (primary 0.32), 0.847/0.972 (0.48). Act 0.485: 0.792/0.917, 0.632/0.757. Act 0.621: 0.656/0.781, 0.496/0.621 |
| Seize detection | Power-on slip self-test of the primary (bench test to add) |

## 4. Required specs
| Item | Required spec | Confidence |
|---|---|---|
| Primary limiter | Planetary output before capstan, at x_act. Slip at its shaft 1.0837–1.1978 N·m, ±5 %. Mass <= max in §1 | must be verified against datasheet |
| Seized-limiter backup | §3 table | must be verified |
| Drive current limit | Single limit, not a safety channel. Rule B sizing 2.006 A | must be verified against datasheet |
| Link / rail geometry | L_link >= 183.1 mm. If CAD rejects the iface k(s), carriage force point >= 141.3 mm | computed; CAD must verify |

## 5. Open risks (by impact)
1. k(s) model vs FC conservative model: a 134.3 / 141.3 mm rail limit is needed if CAD does not confirm the model.
2. Backup option E response time not computed.
3. L_link −5 % flips the assist to FAIL.
4. The 70 N value is for the humerus; the forearm value is unverified.
5. x_act has no source (CAD needed).
6. Rule A reading (COM vs midpoint): Charlie to confirm.
7. Bench B5 / B8 / B9 and the seized-limiter self-test are not yet folded into the bench plan.

**Verify checklist:** limiter and backup slip tolerance ±5 %, magnet limiter mass, monitor sensor tolerance, iface geometry in CAD, actuator CG, 70 N forearm applicability.

## 9. Appendix: calc script
`/workspace/exo/calc_SN5_benchC_rules.py` (imports calc_revC.py, calc_SN5.py). Full output: `benchC_rules_out.json`, log `run_revB.txt`.
