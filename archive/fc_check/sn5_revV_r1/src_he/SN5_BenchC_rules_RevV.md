# S-N5 Bench C rules — Rev V — 2026-11-28

*Change log (Rev U to Rev V). Scope: the need-basis fix, Charlie's fitting rule (option 1) and the lever-measurement procedure. Nothing else changed:*
1. **Need basis (FC round 2 on default-k Rev B).** The 4.838 N·m need (calc_SN5 l.141, Tc = 0.5·(J·α + M_r·g·sin θ)) is torque about the elbow, so it is **arm side**. Joint need = 4.838 N·m / lever. Rev U L184–186, L206 and L241 compared it with joint-side limits as if lever = 1. Those items, and every other Rev U item that did the same (L207, L208, L212–216, L254, L314, L324, L377, L378), are restated on the right basis in §3d. B9 at L386 already divided by the lever and is unchanged.
2. **Fitting rule (Charlie, option 1, logged by Seren).** The fitted lever k = s/d must be ≥ 1 at every elbow angle in the range of motion (5–130°). Levers below 1 are out of scope and must not be fitted. A companion upper check (true k ≤ k_hi = 1.5862) is added so the Rev U clamp basis (6.304 N·m = 10 N·m / k_hi) stays valid. That check changes no value.
3. **Lever measurement at fitting (new required spec, §6 F1–F5).** Geometric sweep of s and d at 14 angles. Acceptance: min measured k ≥ **1.045** and max measured k ≤ **1.538**. A firmware lever parameter k_fw and a joint limit ≤ 5.148 N·m are defined.
4. **Unchanged:** every part, the limiter slip band, the 6.304 N·m clamp, the 5.991 N·m E set point, the seize gate, the 141.3 mm force-point stop, L_link ≥ 183.1 mm, the ramp rates, the STO bands and decisions D-1, D-2 and D-4. **Option 2 (the full-range S-N5 revision) is NOT done.** No part is resized. Rev U files are unchanged; Rev V is new files only.
5. Layout follows the package order 0–9. Rev U content not restated here carries over unchanged by reference (section map in §9).

## 0. Assumptions
| ID | Assumption | Value | Status |
|---|---|---|---|
| A-V1 | Lever model = Rev U interface model (calc_revC.iface): device-axis offset e in a disc ≤ 100 mm, L_link 183.1 mm, hB 54 mm. Elbow flexion rotates the offset in the forearm frame 1:1 (fixed anatomical hinge) | k = s/d, F = T_j/d (Rev U L192) | UNVERIFIED. The real elbow axis migrates; CAD and a fitting trial must confirm |
| A-V2 | s measurement error (elbow-axis landmark plus rail scale), worst-case bound | ±3.0 mm | ASSUMPTION, no instrument chosen. Swept 0.5–10.0 mm (§3i) |
| A-V3 | d measurement error (device axis to link pivot, device geometry), worst-case bound | ±0.5 mm | ASSUMPTION. Swept 0.1–2.0 mm |
| A-V4 | d used for the fixed guard band = smallest link lever on the Rev U grid | 99.12 mm | Conservative; alternative 135.2 mm in §3i |
| A-V5 | Sweep step 10°, end points taken against the 5° / 130° hard stops; interior angle error ±2° | effective step 14° | ASSUMPTION |
| A-V6 | Functional cross-check: force gauge ±1 %, test force 20 N, E sensor ±2 % (Rev U B-A5) | §3h | UNVERIFIED, no instrument spec |
| A-V7 | Default k 0.51, probe 0.2·τ_h or a fixed 0.46 N·m, a = 1 and 1.4 (simulation assumption), 1× loads: package 4.727 N·m and N3 high 4.813 N·m, plus 2× | from default-k Rev B | carried; a ≤ 1.4 unsourced |
| A-V8 | Controller works in the arm frame with lever compensation (default-k Rev B FC item 16) | linear | UNVERIFIED (carried) |
Every Rev U assumption (B-A1 to B-A15) carries over unchanged.

## 1. Requirements
| ID | Requirement | Pass/fail | Status |
|---|---|---|---|
| R-V1 | **Fitting rule:** true lever k(θ) ≥ 1 at every θ in 5–130° | F1: every measured k_m ≥ 1.045 | new (Charlie, option 1) |
| R-V2 | True lever k(θ) ≤ k_hi 1.5862 (keeps the clamp = 10/k_hi basis) | F2: every k_m ≤ 1.538 | new check, no value change |
| R-V3 | No end-stop contact during the sweep (Rev U §2c: k = s/d does not hold on a stop) | F2: every s_m in 144.3–247.0 mm | new check |
| R-V4 | Limiter forward min ≥ joint need: 5.148 ≥ 4.838/k | PASS over k = 1 to 1.5862; min margin 0.310 N·m (+6.4 %) at k = 1 | computed |
| R-V5 | Clamp ≥ joint need: 6.304 ≥ 4.838/k | PASS; min margin 1.466 N·m at k = 1 | computed |
| R-V6 | Firmware: joint torque command (assist + probe) ≤ 5.148 N·m; in arm terms ≤ 5.148·k_fw | F3 | required spec (answers default-k Rev B FC item 18) |
| R-V7 | Scope: levers below 1 are not fitted; option 2 is not done; no part, limiter or clamp value changes | — | Charlie's decision |

## 2. Concept
- k = s/d, where s is the force-point distance from the elbow axis and d the link lever (Rev U L192). Since s = x_D + d, **k = 1 + x_D/d**, where x_D is the along-rail position of the device axis relative to the elbow axis (positive = distal). The fitting rule k ≥ 1 is the same as **the device axis sits on the distal side of the elbow axis at every angle**.
- In the forearm frame the offset rotates with the elbow over 125°. It can stay distal only if its direction lies in a 55° sector (a half-turn minus 125°).
- With the measurement guard band (§3g) the offset must be large enough, not just distal. Model result (A-V1, 1° angle grid, 0.5 mm offset grid, 0.5° direction grid, true k checked against 1.045 and 1.538, s inside 141.3–250 mm): **e ≥ 17.5 mm**. At the Rev U no-stop interface capacity of 31.8 mm the allowed direction sector is **27.0°**. The widest sector is 43.0° at e = 67.5 mm, which is beyond that capacity, and no direction works above e = 72.5 mm.
- **A perfectly aligned device (e = 0) gives k = 1 exactly and cannot pass acceptance**, because no measurement can show k ≥ 1 with a guard band. So fitting needs a deliberate distal offset. This is a fitting procedure, not a part change. It is UNVERIFIED until CAD and a fitting trial confirm it (open risk 1).
- Firmware gets the measured lever table and k_fw (§3g). The joint limit (5.148 N·m) is applied to the joint command, so it holds at any true lever.

## 3. Calculations
All values from `calc_SN5_RevV.py` → `SN5_RevV_out.json`. Lever grid: 1001 points from 1 to 1.5862.

### 3a. Joint need, limiter and clamp over the fitted range
Inputs: need N_arm = 4.838 N·m (arm), limiter forward min T_slip = 5.148 N·m (joint), clamp T_cl = 6.304 N·m (joint), arm limits 8 / 10 N·m.
Formulas: N_j = N_arm/k [N·m]. Limiter margin = T_slip − N_j [N·m] and T_slip/N_j − 1 [%]. Clamp margin = T_cl − N_j. Arm equivalents: T_slip·k and T_cl·k against N_arm; T_cl·k against 10 N·m.
| Lever k | Joint need (N·m) | Limiter margin (N·m / %) | Clamp margin (N·m / %) | Arm: limiter T_slip·k (margin) | Arm: clamp T_cl·k (margin to need / to 10 N·m) | Pass |
|---|---|---|---|---|---|---|
| 1 | 4.838 | 0.310 / +6.4 % | 1.466 / +30.3 % | 5.148 (0.310) | 6.304 (1.466 / 3.696) | PASS |
| 1.266 | 3.822 | 1.326 / +34.7 % | 2.483 / +65.0 % | 6.517 (1.679) | 7.981 (3.143 / 2.019) | PASS |
| 1.5862 | 3.050 | 2.098 / +68.8 % | 3.254 / +106.7 % | 8.165 (3.327) | 10.000 (5.162 / 0.000) | PASS |
- **Minimum lever where each check passes:** limiter k ≥ N_arm/T_slip = **0.9398**; clamp k ≥ N_arm/T_cl = **0.7674**. Both are below 1, so **neither fails anywhere in 1 to 1.5862** (checked over the whole lever grid). The clamp stays ≤ 10 N·m arm over the grid, reaching it exactly at k_hi.
- Note (not a need item; no change): at k above 1.5541 the limiter slip in arm terms exceeds the 8 N·m operating limit (8.165 N·m at k_hi). The 8 N·m limit is a firmware/controller limit, not a limiter one.

### 3b. Default k 0.51 plus probe, joint peak against the limiter
Formulas (default-k Rev B, arm-frame controller): κ = k·a, share = κ/(1+κ), τ_a = share·L, τ_h = L − τ_a. Probe D = 0.2·τ_h (frac) or 0.46 N·m (fixed). Arm peak = τ_a + D. Joint peak = arm peak / lever. Min lever = arm peak / T_slip. k = 0.51.
| Load ref (1×, N·m) | Load | a | Probe | Share | Arm peak (N·m) | Joint peak at k 1 / 1.266 / 1.5862 (N·m) | Margin at k 1 (N·m) | Min lever | Pass in fitted range |
|---|---|---|---|---|---|---|---|---|---|
| package 4.727 | 1× | 1.0 | frac | 0.338 | 2.223 | 2.223 / 1.756 / 1.401 | 2.9252 | 0.432 | PASS |
| package 4.727 | 1× | 1.0 | fixed | 0.338 | 2.056 | 2.056 / 1.624 / 1.296 | 3.0912 | 0.399 | PASS |
| package 4.727 | 1× | 1.4 | frac | 0.417 | 2.521 | 2.521 / 1.991 / 1.589 | 2.6271 | 0.490 | PASS |
| package 4.727 | 1× | 1.4 | fixed | 0.417 | 2.429 | 2.429 / 1.919 / 1.531 | 2.7187 | 0.472 | PASS |
| package 4.727 | 2× | 1.0 | frac | 0.338 | 4.445 | 4.445 / 3.511 / 2.802 | 0.7026 | 0.864 | PASS |
| package 4.727 | 2× | 1.0 | fixed | 0.338 | 3.653 | 3.653 / 2.885 / 2.303 | 1.4947 | 0.710 | PASS |
| package 4.727 | 2× | 1.4 | frac | 0.417 | 5.041 | 5.041 / 3.982 / 3.178 | 0.1065 | 0.979 | PASS |
| package 4.727 | 2× | 1.4 | fixed | 0.417 | 4.398 | 4.398 / 3.474 / 2.773 | 0.7496 | 0.854 | PASS |
| N3 high 4.813 | 1× | 1.0 | frac | 0.338 | 2.263 | 2.263 / 1.788 / 1.427 | 2.8847 | 0.440 | PASS |
| N3 high 4.813 | 1× | 1.0 | fixed | 0.338 | 2.086 | 2.086 / 1.647 / 1.315 | 3.0621 | 0.405 | PASS |
| N3 high 4.813 | 1× | 1.4 | frac | 0.417 | 2.567 | 2.567 / 2.027 / 1.618 | 2.5812 | 0.499 | PASS |
| N3 high 4.813 | 1× | 1.4 | fixed | 0.417 | 2.465 | 2.465 / 1.947 / 1.554 | 2.6828 | 0.479 | PASS |
| N3 high 4.813 | 2× | 1.0 | frac | 0.338 | 4.526 | 4.526 / 3.575 / 2.853 | 0.6216 | 0.879 | PASS |
| N3 high 4.813 | 2× | 1.0 | fixed | 0.338 | 3.711 | 3.711 / 2.931 / 2.340 | 1.4366 | 0.721 | PASS |
| N3 high 4.813 | 2× | 1.4 | frac | 0.417 | 5.133 | 5.133 / 4.055 / 3.236 | 0.0146 | 0.997 | PASS |
| N3 high 4.813 | 2× | 1.4 | fixed | 0.417 | 4.470 | 4.470 / 3.531 / 2.818 | 0.6778 | 0.868 | PASS |
- **All 16 cases PASS at every fitted lever.** The worst is N3 high, 2×, a 1.4, frac probe: joint peak 5.133 N·m at k = 1 against 5.148, margin 0.0146 N·m (0.28 %). Its min lever is **0.997**, just below 1. The fitting rule closes default-k Rev B's "pick alone protects only levers ≥ 0.979 / 0.997" finding. The margin at k = 1 is still thin (§3i).
- Share is set by k and a only (arm frame): 0.338 at a 1 and 0.417 at a 1.4. The user keeps 1 − share. Largest arm peak 5.133 N·m, below the 8 N·m operating limit.

### 3c. Rule B force-point minimum s_min (Rev U L184–186), re-derived
Inputs: spread = 1.2247, F_pinch = 70 N, k_hi = 1.5862, position tolerance factor 0.95, rail window 100–250 mm.
| Model | Formula | k = 1 | k = 1.266 | k = 1.5862 | With −5 % tolerance (k = 1 / 1.266 / 1.5862) |
|---|---|---|---|---|---|
| Rev U literal | N·spread·k_hi/F with N = 4.838 read as joint | 134.3 mm | — | — | 141.3 mm |
| Conservative (pinch at k_hi everywhere), joint need at lever k | (N_arm/k)·spread·k_hi/F | 134.3 mm | 106.1 mm | 84.6 mm | 141.3 / 111.6 / 89.1 mm |
| Self-consistent, k = s/d tied to s: T_cl,B = 70 N·d = 70 N·s/k, need N_arm/k, so k cancels | N_arm·spread/F | 84.6 mm | 84.6 mm | 84.6 mm | 89.1 mm (any k) |
- The Rev U number is exactly the k = 1 corner of the conservative model. Under the fitting rule it is the worst case, so **the 141.3 mm stop stays valid and is not changed**. Its margin over the conservative k = 1 value is 0.0 mm (it sits on the boundary), and 52.2 mm over the self-consistent value. Every value is inside the 250 mm rail window. For reference, default-k Rev B's lever-k_lo value (341.6 mm) was over the rail; that lever is now out of scope.
- Relaxing the stop toward 89.1 mm is option-2 territory and is **not done**.

### 3d. Rev U items that used the need as joint torque
| Rev U item | Rev U statement | Correct basis | Fixed by the fitting rule? | New numbers at k = 1 / 1.266 / 1.5862 | Min lever to pass |
|---|---|---|---|---|---|
| L184–186 s_min | 134.3 / 141.3 mm | (N_arm/k)·spread·k_hi/F | Yes; k = 1 is the worst case | 141.3 / 111.6 / 89.1 mm (with tolerance) | — (stop unchanged) |
| L206 limiter vs need | 5.148 vs 4.838, +6.4 % | T_slip vs N_arm/k | Yes | +6.4 % / +34.7 % / +68.8 % | 0.9398 |
| L207 L_link −5 % (hB nominal / +5 %) | forward min 4.774 / 4.571 < need: FAIL | fwd min vs N_arm/k | **No, not by the rule alone.** Still fails for k from 1 to 1.0135 / 1.0584. Held by the unchanged L_link ≥ 183.1 mm spec | -1.3 % / +24.9 % / +56.5 %; -5.5 % / +19.6 % / +49.9 % | 1.0135 / 1.0584 |
| L208 conservative model at s 122 / 100 mm | 4.396 / 3.603 < need | fwd min vs N_arm/k | n/a: both positions are behind the 141.3 mm stop | pass from k 1.1005 / 1.3426 | 1.1005 / 1.3426 |
| L212–216 "T_cl needed for need" | motor shaft 7.818, planetary 5.925, joint 5.347 | T_cl needed = (Rev U value)/k vs 6.304 | Yes for planetary (chosen) and joint; motor shaft still fails for k < 1.2401 | planetary 5.925 / 4.680 / 3.735; motor shaft 7.818 / 6.175 / 4.928 | planetary 0.9398, joint 0.8482, motor shaft 1.2401. Placement unchanged |
| L241 / L254 E no-nuisance margin | "need is 4.838"; margin 1.035 | actual trip min 5.873 − N_arm/k | Yes | 1.035 / 2.052 / 2.823 N·m | — |
| L314 / L324 seize gate low edge | 4.935 = need·(1 + t_s), guarantees slip ≥ 4.838 | guarantee 4.838 vs joint need N_arm/k | Yes; the gate is now conservative by the factor k. Gate value unchanged | joint need 4.838 / 3.822 / 3.050 | — |
| L377 clamp above need | 1.466 | T_cl − N_arm/k | Yes | 1.466 / 2.483 / 3.254 N·m | 0.7674 |
| L378 drive limit re-derived from clamp | forward 3.908–4.320 < need | vs N_arm/k | The Rev U condition stands: not re-derived. It would still be short for k < 1.2379 (low end) / 1.1200 (high end) | — | 1.2379 / 1.1200 |
| B-A15 catch timing 208.37 ms / 8.37 ms margin | clamp start | T0 = clamp 6.304 N·m, T_h = G − k_hi·T0 = 0.297 N·m | **Not need-dependent**: no change | unchanged | — |
| B9 L386 assist start | T0 = min(5.149/k, …) | 5.149 = 0.5·G = 5.1485 N·m arm, divided by k | Already correct, unchanged. Rows at k_lo are now out of scope | joint 5.1485 / 4.067 / 3.246 | — |
- Note on B9: at k = 1 the assist-start joint torque 5.1485 N·m is 0.0008 N·m above the limiter minimum 5.1477. B9 on that basis may start a hair above the slip point. D-2 uses the clamp start, so no B9 result changes.

### 3e. Lever measurement: stack-up
Measured k_m = s_m/d_m, true s ∈ s_m ± δs, d ∈ d_m ± δd. Worst case for the low edge: k_true,min = (s_m − δs)/(d_m + δd) ≥ 1 ⇔ **k_m ≥ 1 + (δs + δd)/d_m**. Fixed form with d_m ≥ d_basis = 99.12 mm:
- Worst case: GB_wc = (δs + δd)/d_basis = (3.0 + 0.5) mm / 99.12 mm = **0.0353**.
- RSS: GB_rss = √(δs² + δd²)/d_basis = **0.0307** (information only; acceptance uses worst case because this is a safety boundary).
- Upper edge (k_true ≤ k_hi): k_m ≤ k_hi − (δs + k_hi·δd)/d_basis; GB_hi,wc = 0.0383 (RSS 0.0313).
- Per-point form (allowed instead of the fixed threshold): accept a point if k_m ≥ 1 + (δs + δd)/d_m + GB_samp.

### 3f. Angle sampling guard band
k(θ) between samples can dip below the lowest sample by at most max|k''|·Δθ²/8. max|k''| over the full 100 mm offset disc (A-V1, 0.1° grid) = 1.2482 per rad² (0.1800 within the 31.8 mm no-stop capacity). Effective step Δθ = step + 2·angle error = 14°.
- GB_samp = 1.2482 × (14° in rad)²/8 = **0.0093**. Simulated worst shortfall at the 10° plan with no angle error: 0.0014 (the bound is conservative).
- Sample angles (14): 5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130°.

### 3g. Acceptance thresholds and firmware lever
- **Low acceptance:** k_acc,lo = 1 + GB_wc + GB_samp = 1.0446, rounded up to **1.045**. (RSS version 1.0400, information only.)
- **High acceptance:** k_acc,hi = k_hi − GB_hi,wc − GB_samp = 1.5386, rounded down to **1.538**. (RSS 1.5456.)
- **Firmware lever:** k_fw = k_m,min − GB_tot, GB_tot = GB_wc + GB_samp = 0.0446. This is a guaranteed lower bound on the true lever over the ROM, and k_fw ≥ 1 whenever F1 passes. At k_m,min = 1.045: k_fw = 1.0004, arm-frame cap 5.148·k_fw = 5.150 N·m. At a nominal k_m,min of 1.266: k_fw = 1.2214, cap 6.287 N·m.
- **Joint limit:** joint torque command (assist + probe) ≤ 5.148 N·m, applied after the arm-to-joint conversion. Then arm torque = k_true·joint ≤ 5.148·k_true, and the joint never exceeds 5.148 at any true lever. In arm terms the cap is 5.148·k_fw. The need (4.838 N·m arm) and the worst probe peak (5.133 N·m arm) both fit under the cap at the threshold.
- **Frame conversion must use the per-angle lever table k_m(θ), not k_fw.** Using a single k_fw for the arm-to-joint conversion raises the effective gain by k_true/k_fw. At a true lever of k_hi over k_fw = 1, the share at k 0.51 becomes 0.531 at a 1.4 (above the 0.5 guideline) and 0.447 at a 1. Lever compensation itself stays default-k Rev B FC item 16 (UNVERIFIED).
- Command vs actual torque: drive torque/A tolerance ±5 % (Rev U) means a 5.148 N·m command can produce 4.890–5.405 N·m. Above 5.148 the limiter can slip, so assist is lost (safe side). See open risk 7.

### 3h. Functional cross-check (optional, UNVERIFIED)
On a dummy-arm fixture set to the fitted geometry from F1 (elbow-axis to device-axis offset reproduced), with the joint locked as in the seize-test fixture (Rev U §3d). No person in the device. Apply a known rail-normal force F = 20 N at the force point. Read joint torque T_j on the E sensor. k_func = F·s_m/T_j. Uncertainty at k ≈ 1: worst case = gauge 1 % + E sensor 2 % + δs/s_stop = **5.12 %** (RSS 3.08 %). Pass: k_func ≥ 1.051 at the F1 minimum angle, and |k_func − k_m|/k_m ≤ 8.65 % (cross-check plus geometric worst cases). Max joint torque in the test is F·d_max = 3.663 N·m (d_max 183.1 mm), below 5.148. Arm torque ≤ 5.0 N·m. UNVERIFIED: no force-gauge spec, the E sensor ±2 % is itself an unverified required spec, and carriage friction is not modelled. **It does not replace F1.**

### 3i. Sensitivity (flags where a pass flips to fail)
| Assumption (base) | Swept | Flip point | Effect |
|---|---|---|---|
| Need N_arm (4.838) | −10 % to +10 % | limiter at k = 1 fails above 5.148 N·m (+6.4 %); clamp above 6.304 (+30.3 %) | 1.0338 min lever at +10 %: **FAIL band 1 to 1.0338** |
| Limiter min T_slip (5.148) | −10 % to +5 % | fails at k = 1 below 4.838 (-6.0 %) | at −10 % min lever 1.0443: **FAIL band** |
| a (1.4) | 1.0–2.0 | probe check (N3 high, 2×, frac) fails at k = 1 above a = **1.411** | a 1.5: min lever 1.022; a 2.0: 1.129 (**FAIL band**) |
| Load multiple (2×) | 1×–2.5× | fails above **2.006×** | 2.5×: min lever 1.246 |
| Probe fraction (0.2) | 0.1–0.3 | fails above **0.2026** | 0.25: min lever 1.052 |
| Fixed probe (0.46 N·m) | — | fails above 1.138 N·m | no flip near base |
| 1× load, frac probe, a 1.4 | — | fails at k = 1 above **4.827 N·m** (N3 high is 4.813) | thin |
| Body mass (80 kg, package load) | 60–100 kg | fails above **82.65 kg** | 90 kg: min lever 1.057 |
| Default k (0.51) | — | fails above k = 0.5140 | carried from default-k Rev B |
| δs (±3.0 mm) | 0.5–10 mm | k_acc,lo 1.020 → 1.116; a nominal-lever fit fails acceptance above δs = **24.9 mm** | availability, not safety (threshold rises) |
| δd (±0.5 mm) | 0.1–2 mm | k_acc,lo 1.041 → 1.060 | no flip |
| Sweep step (10°) | 5–25° | k_acc,lo 1.040 → 1.076; GB_samp 0.0038 → 0.0400 | no flip; threshold rises |
| Angle error (±2°) | 0–5° | k_acc,lo 1.041 → 1.055 | no flip |
| d basis (99.12 mm) | 135.2 mm (stop/k_acc) | k_acc,lo 1.036 | less conservative; not adopted |
| Position tolerance factor (0.95) | 0.90–1.00 | conservative s_min at k = 1 exceeds the stop below **0.95** (boundary now); self-consistent below 0.599 | 142.8 mm at 0.94: **conservative model FAIL**; self-consistent 90.0 mm PASS |
| L_link (≥ 183.1 mm spec) | −5 % | limiter FAILS for k from 1 to 1.0135 / 1.0584 | held by the unchanged L_link spec (CAD) |
| Frame conversion with k_fw instead of k_m(θ) | — | share 0.531 at a 1.4 | over the 0.5 guideline: **flag** |
**Flags (pass → fail):** a > 1.411; load multiple > 2.006×; probe fraction > 0.2026; 1× load > 4.827 N·m; body mass > 82.65 kg (all on the probe check at k = 1; the firmware limit then clips assist). Need +6.4 % or limiter −6.0 %. Position tolerance worse than −5 % (conservative model). L_link −5 %. k_fw used for frame conversion.

## 4. BOM (required specs only; no parts, no models)
| Item | Required spec | Status |
|---|---|---|
| s measurement (elbow axis to force point, along the rail) | worst-case error ≤ ±3.0 mm including the anatomical elbow-axis landmark | ASSUMPTION; must be verified with the chosen method |
| d measurement (device axis to link pivot, along the rail) | worst-case error ≤ ±0.5 mm | ASSUMPTION |
| Elbow angle reference | end samples against the 5° / 130° hard stops; interior angle ±2° | ASSUMPTION |
| Firmware lever store | holds the 14-point k_m(θ) table, k_m,min, GB_tot and k_fw; read-back verified | required spec |
| Firmware joint limit | joint command (assist + probe) ≤ 5.148 N·m, lever-independent; arm-frame form ≤ 5.148·k_fw | required spec (default-k Rev B FC item 18) |
| Functional cross-check (optional) | force gauge ±1 %, E sensor (Rev U ±2 %) | UNVERIFIED |
Every Rev U §4 item carries over unchanged.

## 5. Interfaces and dimensions
- Rail window 100–250 mm; force-point stop 141.3 mm (unchanged). Allowed measured s during the sweep: 144.3–247.0 mm (stop and rail end, each with δs).
- L_link ≥ 183.1 mm, hB 54 mm (unchanged). Lever range 1 to 1.5862; nominal 1.266. Levers below 1 (down to Rev U's 0.4138) are out of scope.
- Fitting offset (model, A-V1): distal, e ≥ 17.5 mm; direction sector 27.0° at e = 31.8 mm.
- Firmware interface: k_m(θ_i) at 14 angles; k_m,min; GB_tot = 0.0446; k_fw = k_m,min − GB_tot; joint limit 5.148 N·m.

## 6. Assembly and test plan (fitting)
| Test | Procedure | Pass | Fail action |
|---|---|---|---|
| F0 Instrument check | Check the s and d means against a gauge artefact | errors within ±3.0 / ±0.5 mm | do not fit |
| F1 Lever sweep (low edge) | Donned, relaxed arm. At each of the 14 angles (5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 130°) record s_m and d_m; k_m = s_m/d_m | **every k_m ≥ 1.045** | move the device axis distally (offset sector §2) and repeat; **never fit if any k_m < 1.045** |
| F2 Upper edge and stops | Same sweep | every k_m ≤ 1.538; every s_m in 144.3–247.0 mm; no carriage stop contact | refit; do not fit |
| F3 Firmware | Write the k_m table, k_m,min and k_fw; read back. Doffed, joint locked: command an arm demand of 8 N·m | read-back identical; k_fw ≥ 1; logged joint command ≤ 5.148 N·m; E reading ≤ 5.513 N·m (5.148·(1 + 0.05)·(1 + 0.02)) | do not enable |
| F4 Functional cross-check (optional, UNVERIFIED) | §3h | k_func ≥ 1.051; agreement ≤ 8.65 % | investigate; F1 still governs |
| F5 Re-don | Repeat F1–F3 at every donning and after any cuff or strap change | as F1–F3 | do not enable |
Every Rev U bench test (P1–P11, T09, B9) carries over unchanged. Rows at k_lo are now out of scope.

## 7. Safety
- **Levers below 1 must not be fitted.** That region is out of scope (option 2 not done). With true k < 0.9398 the limiter cannot deliver the joint need; with k < 0.7674 the clamp cannot either.
- The acceptance threshold 1.045 makes sure a measurement or sampling error cannot pass a true lever below 1 under assumptions A-V1 to A-V5. If those assumptions are wrong, the guarantee is void (open risks 1 and 2).
- The joint limit (5.148 N·m) is applied to the joint command and holds at any true lever. The probe-check margin at k = 1 is 0.0146 N·m. If an assumption flips it (§3i), the limit clips assist instead of slipping the limiter.
- The clamp 6.304 N·m stays ≤ 10 N·m arm only while true k ≤ k_hi; F2 enforces this.
- Rev U §5 safety content (E, phase disconnect, STO, D-1, D-2, D-4) is unchanged.

## 8. Open risks and handoff checklist
**New open risks (Rev V):**
1. **A-V1 lever model (UNVERIFIED).** The fitting window (e ≥ 17.5 mm, 27.0° sector at 31.8 mm) and max|k''| rest on a fixed-hinge, 1:1 offset rotation. Elbow-axis migration: not computed. Needs CAD plus a fitting trial.
2. **δs ±3.0 mm is unsourced.** It is dominated by locating the anatomical elbow axis. At 10 mm the threshold is 1.116; a nominal-lever fit stops passing above 24.9 mm.
3. **Probe-check margin at k = 1 is 0.0146 N·m (0.28 %).** It flips at a > 1.411, 1× load > 4.827 N·m, body mass > 82.65 kg, probe > 0.2026·τ_h or load > 2.006×. Consequence: the firmware limit clips assist.
4. **Frame conversion:** k_fw used instead of k_m(θ) gives share 0.531 at a 1.4. Lever compensation is default-k Rev B FC item 16 (UNVERIFIED).
5. **L_link −5 %** makes the limiter fail for k from 1 to 1.0584. It is held only by the Rev U L_link ≥ 183.1 mm spec (CAD).
6. **Conservative s_min at k = 1 equals the stop** (141.3 mm, margin 0.0 mm). A position tolerance worse than −5 % fails that model; the self-consistent value (89.1 mm) passes.
7. **Command vs actual torque ±5 %:** a 5.148 N·m command can give up to 5.405 N·m, which can slip the limiter (assist loss, safe side). Bench/datasheet verification needed.
8. **Functional cross-check unverified** (no instrument spec).
9. **Upper acceptance 1.538 < k_hi:** true levers between 1.538 and 1.5862 cannot be accepted (availability only).
10. **Not computed:** the share of users who can be fitted inside the offset sector; elbow-axis migration effect on k(θ); whether the cuff can hold the required distal offset across sessions.
Rev U open risks 0–13 carry over unchanged.

**Handoff checklist:**
- [ ] Fact Checker: reproduce §3a (min levers 0.9398 / 0.7674), §3b (worst 5.133 N·m, min lever 0.997), §3c, §3d, the §3e–3g thresholds (1.045 / 1.538) and the §3i flips.
- [ ] Seren: log the fitting rule spec, F1–F5 and open risks 1–10. Rev U stays the reference for unchanged content.
- [ ] Engineer Bot (when tasked): firmware fields from §5; joint limit 5.148 N·m on the joint command; frame conversion with k_m(θ).
- [ ] CAD (open): confirm the fitting window e ≥ 17.5 mm within the no-stop envelope; L_link ≥ 183.1 mm.
- [ ] Charlie: nothing to decide in Rev V. Option 2 stays not approved.

## 9. Appendix: calc script
Files: `calc_SN5_RevV.py` (this revision; imports `calc_SN5.py` read-only, reads `benchC_rules_out.json` and `default_k_out.json`; `calc_SN5_benchC_rules.py` is not imported because importing it rewrites its JSON). Output `SN5_RevV_out.json`, log `run_RevV.txt`, exit code `run_RevV.exit`. Renderer `render_SN5_RevV_md.py`. Number check `numcheck_SN5_RevV.py`.
Rev U section map: Rev U §1 (Rule A) and §2 (Rule B) → Rev V §3c/§3d plus Rev U unchanged; Rev U §3 (seize backup) → §3d (L241, L254, L314, L324); Rev U §4 (required specs) → §4; Rev U §5, §5b, §5c → §7/§8 plus Rev U unchanged; Rev U test list → §6.

```python
"""S-N5 Bench C rules, Rev V calc script, 2026-11-28 (Hardware Engineer).
Scope: need-basis fix only (FC round 2 on default-k Rev B) + Charlie's option 1 fitting rule (fitted lever k = s/d >= 1
over the whole range of motion) + the lever-measurement procedure. No part, limiter or clamp value is changed.
Option 2 (full-range S-N5 revision) is NOT done.

Sources (read-only):
  calc_SN5.py            imported (need As_need, clamp T_cl_lim, limiter forward min cl_fwd_min_j, k100, geometry via calc_revC)
  benchC_rules_out.json  read (Rev U outputs). calc_SN5_benchC_rules.py is NOT imported: importing it rewrites that JSON.
  default_k_out.json     read (default-k Rev B outputs: k 0.51, probe models, load references, B-A15 clamp drop)
Basis: arm torque = lever x joint torque (Rev U L192, L384). calc_SN5 l.141 need is arm side, so joint need = need / lever.
Run: python3 calc_SN5_RevV.py  -> SN5_RevV_out.json ; then python3 render_SN5_RevV_md.py ; python3 numcheck_SN5_RevV.py
"""
import json, math
from pathlib import Path
import numpy as np
import calc_SN5 as S          # read-only import; never edited

u, Q = S.u, S.Q
ROOT = Path("/workspace/exo")
RU = json.loads((ROOT / "benchC_rules_out.json").read_text())     # Rev U outputs
RB = json.loads((ROOT / "default_k_out.json").read_text())        # default-k Rev B outputs

# =============================== PARAMETER BLOCK ===============================
P = dict(
    # ---- S-N5 Rev U values (calc_SN5 import; cross-checked against the JSONs below)
    T_need_arm=Q(S.R["As_need"], "N*m"),          # calc_SN5 l.141 Tc = 0.5*(J*alpha + Mr*g*sin th): ARM side (FC r2)
    T_slip_lo=Q(S.R["cl_fwd_min_j"], "N*m"),      # limiter forward slip minimum, JOINT side
    T_slip_hi=Q(RU["revD"]["prim_fwd_slip_hi"], "N*m"),
    T_clamp=Q(S.R["T_cl_lim"], "N*m"),            # D-1 clamp = 10 N*m arm / k_hi, JOINT side (Rev U L206)
    T_arm_hard=S.P["T_arm_hard"].to("N*m"),       # 10 N*m, ARM side
    T_arm_op=S.P["T_arm_op"].to("N*m"),           # 8 N*m, ARM side
    k_hi=S.k100, k_lo=RU["revD"]["k_lo"], k_nom=S.P["k_ratio"],
    k_fit_min=1.0,                                # Charlie, option 1: fitted lever >= 1 everywhere in the ROM
    F_pinch=Q(RB["inputs"]["F_pinch"], "N"),      # Rule B 70 N (B-A3, humerus value)
    spread=RU["revC"]["spread_planet"],           # (1+t_c)*brk/((1-t_c)*eta_cap*eta_cap,bd) = 1.2247
    s_tol=RB["inputs"]["s_tol"],                  # -5 % force-point position tolerance (Rev U L186)
    rail_lo=Q(100, "mm"), rail_hi=Q(RU["revD"]["rail_hi_mm"], "mm"), s_stop=Q(RU["revD"]["stop_mm"], "mm"),
    L_link=S.R0["L_link"].to("mm"), hB=S.R0["hB"].to("mm"), e_env=S.P0["e_src"].to("mm"),
    e_cap_nostop=Q(RU["revD"]["e_cap_no_stop_mm"], "mm"),
    rom_lo=S.P["rom_hard_lo"].to("deg"), rom_hi=S.P["rom_hard_hi"].to("deg"),
    d_min_all=Q(RU["revD"]["d_min_all_mm"], "mm"),   # smallest link lever on the e_src 100 mm grid (Rev U §2c)
    # ---- Rev U items that used 4.838 joint-side (values carried, not recomputed)
    E_act_min=Q(RU["revD"]["E"]["act_min"], "N*m"), E_set=Q(RU["revD"]["E"]["set"], "N*m"),
    gate_lo=Q(RU["revE"]["slip_gate_req"]["gate_lo"], "N*m"), t_s=RU["revD"]["t_s_req"],
    geom_fwd=[(g["fL"], g["fh"], g["fwd_min"]) for g in RU["revB"]["geom_sens"] if not g["fwd_PASS"]],
    cons_s122=Q(RU["revB"]["cons_s122_fwd_min"], "N*m"), cons_s100=Q(RU["revB"]["cons_s100_fwd_min"], "N*m"),
    placement=RU["revB"]["placement"],
    fwd_I_clamp=[RU["revF"]["fwd_at_I_from_clamp"][0], RU["revF"]["fwd_at_I_from_clamp"][2]],
    G_design=Q(RB["inputs"]["G_design"], "N*m"),      # package + 2 kg payload at 90 deg, ARM side (Rev U L384)
    BA15=RB["drop"]["clamp_hold"],                    # 208.37 ms / 8.37 ms (clamp start, k_hi)
    # ---- default-k Rev B values
    k_def=RB["k"]["recommended"], k_probe_exact=RB["k"]["k_probe_exact"],
    probe_frac=RB["inputs"]["probe_frac"], probe_fixed=Q(RB["inputs"]["probe_fixed"], "N*m"),
    a_set=(1.0, RB["inputs"]["a_hi"]), mults=(1.0, 2.0),
    L_refs={"package": Q(RB["inputs"]["L_ref"], "N*m"), "N3_high": Q(RB["inputs"]["L_N3_hi_exact"], "N*m")},
    G_fah=Q(RB["inputs"]["G_fah"], "N*m"), G_cup=Q(RB["inputs"]["G_cup"], "N*m"), m_body=Q(RB["inputs"]["m_body"], "kg"),
    share_lim=RB["inputs"]["share_lim"],
    # ---- lever-measurement ASSUMPTIONS (no instrument chosen; sensitivity-swept below)
    ds=Q(3.0, "mm"),          # ASSUMPTION: s error bound (anatomical elbow-axis landmark + rail scale), worst case
    dd=Q(0.5, "mm"),          # ASSUMPTION: d error bound (device-axis to link-pivot, device geometry), worst case
    step=Q(10, "deg"),        # sweep step; end points taken at the 5 / 130 deg hard stops
    ang_tol=Q(2, "deg"),      # ASSUMPTION: interior sample angle error (widens the effective step)
    f_gauge=0.01,             # ASSUMPTION: functional cross-check force gauge error (no instrument spec)
    F_test=Q(20, "N"),        # ASSUMPTION: functional cross-check test force at the force point
    grid_e_step=Q(0.5, "mm"), grid_phi_step=Q(0.5, "deg"), grid_th_step=Q(1, "deg"), fine_phi_step=Q(0.1, "deg"),
    n_lever_grid=1001,
)
SWEEP = dict(
    ds_mm=[0.5, 1.0, 2.0, 3.0, 5.0, 7.5, 10.0], dd_mm=[0.1, 0.5, 1.0, 2.0], step_deg=[5, 10, 15, 20, 25],
    ang_tol_deg=[0, 2, 5], d_basis_mm=["d_min_all", "s_stop/k_acc"],
    T_need_pct=[-10, -5, 5, 6, 10], T_slip_pct=[-10, -6, -5, 5], a=[1.0, 1.2, 1.4, 1.5, 1.6, 1.8, 2.0],
    mult=[1.0, 1.5, 2.0, 2.05, 2.5], probe_frac=[0.1, 0.2, 0.25, 0.3], m_body_kg=[60, 70, 80, 82, 90, 100],
    s_tol=[0.90, 0.94, 0.95, 0.96, 1.0],
)
# ==============================================================================

need = P["T_need_arm"].m_as("N*m"); slip = P["T_slip_lo"].m_as("N*m"); clamp = P["T_clamp"].m_as("N*m")
arm_hard = P["T_arm_hard"].m_as("N*m"); arm_op = P["T_arm_op"].m_as("N*m")
k_hi, k_lo, k_nom, k1 = P["k_hi"], P["k_lo"], P["k_nom"], P["k_fit_min"]
F = P["F_pinch"].m_as("N"); spread = P["spread"]; s_tol = P["s_tol"]
L_mm, hB_mm = P["L_link"].m_as("mm"), P["hB"].m_as("mm")
stop_mm, rail_hi_mm = P["s_stop"].m_as("mm"), P["rail_hi"].m_as("mm")

# cross-checks against the carried JSONs (fail loudly if any source drifted)
assert abs(need - RB["inputs"]["T_need"]) < 1e-9 and abs(slip - RB["inputs"]["T_slip_lo"]) < 1e-9
assert abs(clamp - RB["inputs"]["T_clamp"]) < 1e-9 and abs(clamp - arm_hard / k_hi) < 1e-9
assert abs(k_hi - RU["revD"]["k_hi"]) < 1e-12 and abs(slip - clamp / spread) < 1e-9
assert abs(need - 0.5 * P["G_design"].m_as("N*m") * math.sin(math.radians(110))) < 1e-9

KEY = (("lever_1", k1), ("nominal", k_nom), ("k_hi", k_hi))
LG = np.linspace(k1, k_hi, P["n_lever_grid"])

# ---------------- 3a. joint need, limiter, clamp over lever 1 .. k_hi ----------------
def need_row(k):
    nj = need / k
    return dict(lever=k, joint_need=nj, lim_margin=slip - nj, lim_margin_pct=100 * (slip / nj - 1), lim_pass=bool(nj <= slip),
                clamp_margin=clamp - nj, clamp_margin_pct=100 * (clamp / nj - 1), clamp_pass=bool(nj <= clamp),
                arm_lim=slip * k, arm_lim_margin=slip * k - need, arm_clamp=clamp * k, arm_clamp_margin=clamp * k - need,
                arm_clamp_vs_hard=arm_hard - clamp * k, arm_lim_over_op=bool(slip * k > arm_op))
need_tab = {nm: need_row(k) for nm, k in KEY}
nj_grid = need / LG
grid_need = dict(lim_all_pass=bool(np.all(nj_grid <= slip)), clamp_all_pass=bool(np.all(nj_grid <= clamp)),
                 lim_margin_min=float(np.min(slip - nj_grid)), clamp_margin_min=float(np.min(clamp - nj_grid)),
                 arm_hard_ok=bool(np.all(clamp * LG <= arm_hard + 1e-12)))
lever_min = dict(limiter=need / slip, clamp=need / clamp)
arm_lim_over_op_from = arm_op / slip      # lever above which limiter slip (arm side) exceeds 8 N*m (Rev U, unchanged)

# ---------------- 3b. default k 0.51 + probe ----------------
def share_u(k, a): x = k * a; return x / (1 + x)
def demand(L, k, a, probe):
    sh = share_u(k, a); ta = sh * L; th = L - ta
    D = 0.0 if probe == "none" else (P["probe_frac"] * th if probe == "frac" else P["probe_fixed"].m_as("N*m"))
    return sh, ta, D, ta + D
kd = P["k_def"]
probe_rows = []
for ref, Lq in P["L_refs"].items():
    for m in P["mults"]:
        for a in P["a_set"]:
            for pr in ("frac", "fixed"):
                L = m * Lq.m_as("N*m"); sh, ta, D, pk = demand(L, kd, a, pr)
                row = dict(ref=ref, L1=Lq.m_as("N*m"), mult=m, L=L, a=a, probe=pr, share=sh, user_share=1 - sh, arm_assist=ta,
                           probe_Nm=D, arm_peak=pk, share_with_probe=pk / L, lever_min=pk / slip, arm_peak_vs_op=arm_op - pk)
                for nm, k in KEY:
                    row[f"joint_{nm}"] = pk / k; row[f"margin_{nm}"] = slip - pk / k
                row["pass_all"] = bool(pk / k1 <= slip)
                row["joint_assist_lever_1"] = ta / k1
                probe_rows.append(row)
# reproduce Rev B lever-1 2x peaks
for ref_json, ref in (("package_cup", "package"), ("N3_cup_hi", "N3_high")):
    for a in P["a_set"]:
        for pr in ("frac", "fixed"):
            r = next(x for x in probe_rows if x["ref"] == ref and x["mult"] == 2.0 and x["a"] == a and x["probe"] == pr)
            assert abs(r["joint_lever_1"] - RB["probe_peaks"][ref_json][f"{kd:.2f}"][str(a)][pr]["joint_peak"]) < 1e-9
worst_probe = max(probe_rows, key=lambda r: r["lever_min"])
probe_summary = dict(all_pass=all(r["pass_all"] for r in probe_rows), worst_lever_min=worst_probe["lever_min"],
                     worst_case=f'{worst_probe["ref"]} {worst_probe["mult"]}x a {worst_probe["a"]} {worst_probe["probe"]}',
                     worst_margin_lever_1=worst_probe["margin_lever_1"], worst_margin_pct=100 * worst_probe["margin_lever_1"] / slip,
                     worst_joint_lever_1=worst_probe["joint_lever_1"],
                     max_arm_peak=max(r["arm_peak"] for r in probe_rows),
                     share_a={str(a): share_u(kd, a) for a in P["a_set"]})

# ---------------- 3c. Rule B s_min re-derivation (Rev U L184-186) ----------------
s_min_RevU = need * spread * k_hi / F                  # literal Rev U (equals the lever-1 corner of the conservative model)
s_min_cons = {nm: need * spread * k_hi / (F * k) for nm, k in KEY}   # conservative model (pinch at k_hi), joint need at lever k
s_min_sc = need * spread / F                           # self-consistent: T_cl,B = 70 N*d = 70 N*s/k, joint need = need/k -> k cancels
smin = dict(RevU_m=s_min_RevU, RevU_tol_mm=1e3 * s_min_RevU / s_tol,
            cons_mm={nm: 1e3 * v for nm, v in s_min_cons.items()}, cons_tol_mm={nm: 1e3 * v / s_tol for nm, v in s_min_cons.items()},
            sc_mm=1e3 * s_min_sc, sc_tol_mm=1e3 * s_min_sc / s_tol,
            stop_mm=stop_mm, rail_hi_mm=rail_hi_mm,
            stop_minus_cons_lever1_mm=stop_mm - 1e3 * s_min_cons["lever_1"] / s_tol,
            stop_minus_sc_mm=stop_mm - 1e3 * s_min_sc / s_tol,
            all_within_rail=bool(max(1e3 * v / s_tol for v in s_min_cons.values()) <= rail_hi_mm and 1e3 * s_min_sc / s_tol <= rail_hi_mm),
            all_below_stop=bool(max(1e3 * v / s_tol for v in s_min_cons.values()) <= stop_mm + 1e-9),
            RevB_k_lo_tol_mm=1e3 * RB["need_basis"]["by_lever"]["k_lo"]["s_min_tol"])
assert abs(s_min_RevU - RU["revC"]["s_gov_nom_m"]) < 1e-12

# ---------------- 3d. Rev U items that used 4.838 joint-side ----------------
def at_levers(fn): return {nm: fn(k) for nm, k in KEY}
pl = P["placement"]
items = {}
items["L184_186_s_min"] = dict(fixed=True, lever1=1e3 * s_min_cons["lever_1"] / s_tol, nominal=1e3 * s_min_cons["nominal"] / s_tol,
                               k_hi=1e3 * s_min_cons["k_hi"] / s_tol, sc=1e3 * s_min_sc / s_tol)
items["L206_fwd_vs_need"] = dict(fixed=True, margin_pct=at_levers(lambda k: 100 * (slip * k / need - 1)), lever_min=need / slip)
g_lo = {f'{fL}|{fh}': dict(fwd=fw, lever_min=need / fw, margin_pct=at_levers(lambda k, fw=fw: 100 * (fw * k / need - 1))) for fL, fh, fw in P["geom_fwd"]}
items["L207_geom"] = dict(fixed=False, cases=g_lo, note="held by the unchanged L_link >= 183.1 mm spec")
items["L208_cons"] = dict(fixed="n/a (positions behind the 141.3 mm stop)",
                          s_pos_mm=[122, 100], s122=dict(fwd=P["cons_s122"].m_as("N*m"), lever_min=need / P["cons_s122"].m_as("N*m")),
                          s100=dict(fwd=P["cons_s100"].m_as("N*m"), lever_min=need / P["cons_s100"].m_as("N*m")))
items["L212_216_placement"] = {nm: dict(fwd=v["fwd_min"], Tcl_needed_RevU=v["T_cl_needed"],
                                        Tcl_needed=at_levers(lambda k, v=v: v["T_cl_needed"] / k),
                                        lever_min=v["T_cl_needed"] / clamp) for nm, v in pl.items()}
Ea = P["E_act_min"].m_as("N*m")
items["L241_254_E"] = dict(fixed=True, margin=at_levers(lambda k: Ea - need / k), RevU=RU["revD"]["E"]["margin_above_need"])
items["L314_324_gate"] = dict(fixed=True, gate_lo=P["gate_lo"].m_as("N*m"), guaranteed=need,
                              ratio=at_levers(lambda k: need / (need / k)), joint_need=at_levers(lambda k: need / k))
items["L377_clamp"] = dict(fixed=True, margin=at_levers(lambda k: clamp - need / k), RevU=RU["revG"]["clamp_margin_need"])
fl, fh_ = P["fwd_I_clamp"]
items["L378_drive"] = dict(fixed="condition stands", fwd_lo=fl, fwd_hi=fh_, lever_min_lo=need / fl, lever_min_hi=need / fh_)
ba = P["BA15"]; Gd = P["G_design"].m_as("N*m")
items["BA15_timing"] = dict(need_dependent=False, t10=ba["t10"], margin=ba["margin"], T0=ba["T0"], Th=ba["Th"],
                            T0_is_clamp=bool(abs(ba["T0"] - clamp) < 1e-12), Th_check=bool(abs(ba["Th"] - (Gd - k_hi * clamp)) < 1e-9))
assist_arm = 0.5 * Gd
items["B9_L386"] = dict(correct=True, assist_arm=assist_arm, joint=at_levers(lambda k: assist_arm / k),
                        lever1_over_slip=assist_arm - slip, RevU_T0=RU["revD"]["B9_drop"][0]["comm_T0"])
assert abs(assist_arm - RU["revD"]["B9_drop"][0]["comm_T0"]) < 1e-9

# ---------------- 3e. geometry: k(theta) from the Rev U interface model ----------------
def kgeo(e, phi):
    ex, ey = e * np.cos(phi), e * np.sin(phi)
    d = np.sqrt(L_mm ** 2 - (hB_mm - ey) ** 2); s = ex + d
    return s / d, s, d
# k'' and k' wrt elbow angle (theta shifts phi 1:1), worst over the full disc
phis = np.radians(np.arange(0, 360, P["fine_phi_step"].m_as("deg"))); h = phis[1] - phis[0]
def curv(e_max):
    M2 = 0.0; M1 = 0.0
    for e in np.linspace(0, e_max, 101):
        k, _, _ = kgeo(e, phis)
        k2 = (np.roll(k, -1) - 2 * k + np.roll(k, 1)) / h ** 2; k1d = (np.roll(k, -1) - np.roll(k, 1)) / (2 * h)
        M2 = max(M2, float(np.max(np.abs(k2)))); M1 = max(M1, float(np.max(np.abs(k1d))))
    return M2, M1
M2_env, M1_env = curv(P["e_env"].m_as("mm")); M2_cap, M1_cap = curv(P["e_cap_nostop"].m_as("mm"))
rom = (P["rom_lo"].m_as("deg"), P["rom_hi"].m_as("deg"))
def sample_angles(step):
    a = list(np.arange(rom[0], rom[1], step)); a.append(rom[1]); return np.array(a)
def gb_samp(step_deg, tol_deg, M2=M2_env):
    D = math.radians(step_deg + 2 * tol_deg); return M2 * D ** 2 / 8
# simulated worst shortfall (no angle error) at the chosen step, e <= e_env
def sim_shortfall(step_deg, e_max):
    th_f = np.radians(np.arange(rom[0], rom[1] + 1e-9, 0.1)); th_s = np.radians(sample_angles(step_deg))
    worst = 0.0
    for e in np.linspace(0, e_max, 51):
        for p0 in np.radians(np.arange(0, 360, 1.0)):
            kf, _, _ = kgeo(e, p0 - th_f); ks, _, _ = kgeo(e, p0 - th_s)
            worst = max(worst, float(ks.min() - kf.min()))
    return worst

# ---------------- 3f. measurement stack-up and acceptance ----------------
ds, dd = P["ds"].m_as("mm"), P["dd"].m_as("mm"); dbase = P["d_min_all"].m_as("mm")
def stack(ds_, dd_, db, step_deg, tol_deg, M2=M2_env):
    gwc = (ds_ + dd_) / db; grss = math.hypot(ds_, dd_) / db
    gwc_hi = (ds_ + k_hi * dd_) / db; grss_hi = math.hypot(ds_, k_hi * dd_) / db
    gs = gb_samp(step_deg, tol_deg, M2)
    lo = 1 + gwc + gs; hi = k_hi - gwc_hi - gs
    return dict(gb_wc=gwc, gb_rss=grss, gb_samp=gs, gb_tot=gwc + gs, k_acc_lo_exact=lo, k_acc_lo=math.ceil(lo * 1000 - 1e-9) / 1000,
                k_acc_lo_rss=1 + grss + gs, gb_hi_wc=gwc_hi, gb_hi_rss=grss_hi, k_acc_hi_exact=hi, k_acc_hi=math.floor(hi * 1000 + 1e-9) / 1000,
                k_acc_hi_rss=k_hi - grss_hi - gs, feasible=bool(lo < hi), nominal_passes=bool(math.ceil(lo * 1000 - 1e-9) / 1000 <= k_nom))
step, atol = P["step"].m_as("deg"), P["ang_tol"].m_as("deg")
ACC = stack(ds, dd, dbase, step, atol)
ACC["n_angles"] = len(sample_angles(step)); ACC["angles"] = [float(x) for x in sample_angles(step)]
ACC["M2_env"], ACC["M1_env"], ACC["M2_cap"], ACC["M1_cap"] = M2_env, M1_env, M2_cap, M1_cap
ACC["step_eff"] = step + 2 * atol
ACC["sim_shortfall"] = sim_shortfall(step, P["e_env"].m_as("mm"))
ACC["s_window_lo"] = stop_mm + ds; ACC["s_window_hi"] = rail_hi_mm - ds
ACC["d_basis"] = dbase
# per-point form: k_m >= 1 + (ds + dd)/d_m ; firmware lower bound
GBt = ACC["gb_tot"]
fw = dict(k_fw_formula="k_fw = k_m,min - gb_tot", gb_tot=GBt,
          at_threshold=dict(k_m_min=ACC["k_acc_lo"], k_fw=ACC["k_acc_lo"] - GBt, arm_cap=slip * (ACC["k_acc_lo"] - GBt)),
          at_nominal=dict(k_m_min=k_nom, k_fw=k_nom - GBt, arm_cap=slip * (k_nom - GBt)),
          need_fits_at_threshold=bool(slip * (ACC["k_acc_lo"] - GBt) >= need),
          probe_worst_fits=bool(slip * (ACC["k_acc_lo"] - GBt) >= worst_probe["arm_peak"]),
          share_if_kfw_used_for_frame={str(a): share_u(kd * k_hi / k1, a) for a in P["a_set"]},
          i_tol=S.P["i_tol"], act_hi=slip * (1 + S.P["i_tol"]), act_lo=slip * (1 - S.P["i_tol"]),
          read_hi=slip * (1 + S.P["i_tol"]) * (1 + P["t_s"]))
# functional cross-check (UNVERIFIED)
d_max_env = max(float(kgeo(e, phis)[2].max()) for e in np.linspace(0, P["e_env"].m_as("mm"), 101))
Ft = P["F_test"].m_as("N"); fg = P["f_gauge"]; ts = P["t_s"]
rel_wc = fg + ts + ds / stop_mm; rel_rss = math.sqrt(fg ** 2 + ts ** 2 + (ds / stop_mm) ** 2)
func = dict(F_test=Ft, f_gauge=fg, t_s=ts, rel_wc=rel_wc, rel_rss=rel_rss, k_func_acc=1 + rel_wc,
            d_max=d_max_env, Tj_max=Ft * 1e-3 * d_max_env, Tj_max_ok=bool(Ft * 1e-3 * d_max_env <= slip),
            arm_test_max=Ft * 1e-3 * rail_hi_mm, agree_tol=rel_wc + ACC["gb_wc"],
            pct=dict(rel_wc=100 * rel_wc, rel_rss=100 * rel_rss, agree=100 * (rel_wc + ACC["gb_wc"])))

# ---------------- 2. concept: fitting window (where k >= k_acc_lo over the whole ROM) ----------------
th = np.radians(np.arange(rom[0], rom[1] + 1e-9, P["grid_th_step"].m_as("deg")))
p0s = np.radians(np.arange(0, 360, P["grid_phi_step"].m_as("deg")))
def window(e):
    k, s, d = kgeo(e, p0s[:, None] - th[None, :])
    ok = (k.min(1) >= ACC["k_acc_lo"]) & (k.max(1) <= ACC["k_acc_hi"]) & (s.min(1) >= stop_mm) & (s.max(1) <= rail_hi_mm)
    return int(ok.sum()) * P["grid_phi_step"].m_as("deg")
es = np.arange(0, P["e_env"].m_as("mm") + 1e-9, P["grid_e_step"].m_as("mm"))
wins = [window(e) for e in es]
feas = [e for e, w in zip(es, wins) if w > 0]
ex_need_d = {"d_at_e0": math.sqrt(L_mm ** 2 - hB_mm ** 2)}
concept = dict(e_min=float(feas[0]) if feas else None, e_max=float(feas[-1]) if feas else None,
               sector_at_cap=window(P["e_cap_nostop"].m_as("mm")), sector_at_env=window(P["e_env"].m_as("mm")),
               sector_max=float(max(wins)), e_at_sector_max=float(es[int(np.argmax(wins))]),
               rom_span=rom[1] - rom[0], halfplane_sector=180 - (rom[1] - rom[0]),
               cos_half=math.cos(math.radians((rom[1] - rom[0]) / 2)), k_e0=1.0, s_e0=ex_need_d["d_at_e0"],
               e0_fails=bool(1.0 < ACC["k_acc_lo"]))

# ---------------- 3g. sensitivity ----------------
sens = {}
# measurement
sens["ds"] = {str(x): stack(x, dd, dbase, step, atol) for x in SWEEP["ds_mm"]}
sens["dd"] = {str(x): stack(ds, x, dbase, step, atol) for x in SWEEP["dd_mm"]}
sens["step"] = {str(x): stack(ds, dd, dbase, x, atol) for x in SWEEP["step_deg"]}
sens["ang_tol"] = {str(x): stack(ds, dd, dbase, step, x) for x in SWEEP["ang_tol_deg"]}
db_alt = stop_mm / ACC["k_acc_lo"]
sens["d_basis"] = {"d_min_all": stack(ds, dd, dbase, step, atol), "s_stop/k_acc": dict(d=db_alt, **stack(ds, dd, db_alt, step, atol))}
ds_flip_nominal = (k_nom - 1 - gb_samp(step, atol)) * dbase - dd      # ds at which the nominal 1.266 fit fails acceptance
# need / slip
sens["T_need"] = {str(p): dict(need=need * (1 + p / 100), lim_lever1=bool(need * (1 + p / 100) <= slip),
                               lever_min=need * (1 + p / 100) / slip) for p in SWEEP["T_need_pct"]}
sens["T_slip"] = {str(p): dict(slip=slip * (1 + p / 100), lim_lever1=bool(need <= slip * (1 + p / 100)),
                               lever_min=need / (slip * (1 + p / 100))) for p in SWEEP["T_slip_pct"]}
flip = dict(T_need_lim=slip, T_need_lim_pct=100 * (slip / need - 1), T_need_clamp=clamp, T_need_clamp_pct=100 * (clamp / need - 1),
            T_slip=need, T_slip_pct=100 * (need / slip - 1))
# probe check flips at lever 1, 2x, a 1.4, frac probe (Rev B worst cell)
a_hi = P["a_set"][1]; pf = P["probe_frac"]; LN3 = P["L_refs"]["N3_high"].m_as("N*m"); Lpk = P["L_refs"]["package"].m_as("N*m")
def peak(L, k=kd, a=a_hi, p=pf, mult=2.0):
    kap = k * a; return mult * L * (kap + p) / (1 + kap)
sens["a"] = {str(a): dict(peak=peak(LN3, a=a), pass_lever1=bool(peak(LN3, a=a) <= slip), lever_min=peak(LN3, a=a) / slip,
                          share=share_u(kd, a)) for a in SWEEP["a"]}
sens["mult"] = {str(m): dict(peak=peak(LN3, mult=m), pass_lever1=bool(peak(LN3, mult=m) <= slip), lever_min=peak(LN3, mult=m) / slip) for m in SWEEP["mult"]}
sens["probe_frac"] = {str(p): dict(peak=peak(LN3, p=p), pass_lever1=bool(peak(LN3, p=p) <= slip), lever_min=peak(LN3, p=p) / slip) for p in SWEEP["probe_frac"]}
Gf, Gc, mb = P["G_fah"].m_as("N*m"), P["G_cup"].m_as("N*m"), P["m_body"].m_as("kg")
sens["m_body"] = {str(m): dict(L=Gf * m / mb + Gc, peak=peak(Gf * m / mb + Gc), pass_lever1=bool(peak(Gf * m / mb + Gc) <= slip),
                               lever_min=peak(Gf * m / mb + Gc) / slip) for m in SWEEP["m_body_kg"]}
r_ = slip / (2 * LN3); kap_flip = (r_ - pf) / (1 - r_)
sh_N3 = share_u(kd, a_hi)
flip.update(a=kap_flip / kd, mult=slip / (LN3 * (kd * a_hi + pf) / (1 + kd * a_hi)),
            probe_frac=(slip - 2 * LN3 * sh_N3) / (2 * LN3 * (1 - sh_N3)),
            probe_fixed=slip - 2 * LN3 * sh_N3,
            L1x_frac=slip / (2 * (sh_N3 + pf * (1 - sh_N3))),
            m_body=mb * (slip / (2 * (sh_N3 + pf * (1 - sh_N3))) - Gc) / Gf,
            k=P["k_probe_exact"], ds_nominal=ds_flip_nominal,
            s_tol_cons=s_min_RevU * 1e3 / stop_mm, s_tol_sc=s_min_sc * 1e3 / stop_mm)
sens["s_tol"] = {str(t): dict(cons_lever1_mm=1e3 * s_min_cons["lever_1"] / t, cons_ok=bool(1e3 * s_min_cons["lever_1"] / t <= stop_mm + 1e-9),
                              sc_mm=1e3 * s_min_sc / t, sc_ok=bool(1e3 * s_min_sc / t <= stop_mm)) for t in SWEEP["s_tol"]}
flags = []
if flip["L1x_frac"] - LN3 < 0.05: flags.append("probe check: 1x load flip close to N3 high")
for k_, v in sens["a"].items():
    if not v["pass_lever1"]: flags.append(f"a {k_}")

O = dict(
    meta=dict(rev="V", date="2026-11-28", option1="fitted lever >= 1 over ROM", option2_done=False, parts_changed=False,
              cited=dict(fc_items=[1, 7, 16, 18], rev_u_open_risks=[0, 13], rev_u_lines=[184, 185, 186, 192, 206, 207, 208, 212, 216, 241, 254, 314, 324, 377, 378, 384, 386])),
    inputs=dict(need=need, slip=slip, slip_hi=P["T_slip_hi"].m_as("N*m"), clamp=clamp, arm_hard=arm_hard, arm_op=arm_op,
                k_hi=k_hi, k_lo=k_lo, k_nom=k_nom, k_fit_min=k1, F_pinch=F, spread=spread, s_tol=s_tol,
                rail_lo=P["rail_lo"].m_as("mm"), rail_hi=rail_hi_mm, stop=stop_mm, L_link=L_mm, hB=hB_mm,
                e_env=P["e_env"].m_as("mm"), e_cap=P["e_cap_nostop"].m_as("mm"), rom_lo=rom[0], rom_hi=rom[1], d_min_all=dbase,
                E_act_min=Ea, E_set=P["E_set"].m_as("N*m"), t_s=ts, gate_lo=P["gate_lo"].m_as("N*m"), G_design=Gd,
                k_def=kd, probe_frac=pf, probe_fixed=P["probe_fixed"].m_as("N*m"), a_set=list(P["a_set"]), mults=list(P["mults"]),
                L_package=Lpk, L_N3_high=LN3, G_fah=Gf, G_cup=Gc, m_body=mb, share_lim=P["share_lim"],
                ds=ds, dd=dd, step=step, ang_tol=atol, f_gauge=fg, F_test=Ft, n_lever_grid=P["n_lever_grid"],
                grid_e_step=P["grid_e_step"].m_as("mm"), grid_phi_step=P["grid_phi_step"].m_as("deg"),
                grid_th_step=P["grid_th_step"].m_as("deg"), fine_phi_step=P["fine_phi_step"].m_as("deg"),
                arm_lim_over_op_from=arm_lim_over_op_from),
    need_tab=need_tab, grid_need=grid_need, lever_min=lever_min, probe_rows=probe_rows, probe_summary=probe_summary,
    smin=smin, items=items, acc=ACC, fw=fw, func=func, concept=concept, sens=sens, flip=flip, flags=flags, sweep_def=SWEEP,
)
(ROOT / "SN5_RevV_out.json").write_text(json.dumps(O, indent=1, default=str))
if __name__ == "__main__":
    print("need_tab", json.dumps(need_tab, indent=1)); print("lever_min", lever_min, "grid", grid_need)
    print("probe", json.dumps(probe_summary, indent=1)); print("smin", json.dumps(smin, indent=1))
    print("acc", json.dumps({k: v for k, v in ACC.items() if k != "angles"}, indent=1)); print("fw", fw); print("func", func)
    print("concept", concept); print("flip", json.dumps(flip, indent=1)); print("flags", flags)
```
