# Default assist gain k proposal — Rev B — 2026-11-28

**Change log (Rev A to Rev B, after Fact Checker Bot round 1).**
- Joint need, slip and clamp are now checked across the full Rev U lever range 0.4138 to 1.5862, not only at k_hi. The Rev A claim that no cell saturates is removed (sections 3, 5, 6).
- Innovator's probe (0.2·τ_h, or a fixed 0.46 N·m) is in the limit checks. **The pick moves from k = 0.58 to k = 0.51.**
- The controller frame is now a required spec, with a fallback k = 0.36 (section 7).
- a ≤ 1.4 is labelled a simulation assumption. The sweep now runs to a = 2.0 (section 8).
- New section "S-N5 need basis (FC flag)": the 4.838 N·m need is an arm-side torque used as joint side. **High-impact S-N5 finding, needs Charlie's call.**
- Minor fixes: official B-A15 clamp-start is 208.37 ms / 8.37 ms margin; the 10 N·m ÷ k_hi = 6.304 N·m cite is Rev U §2 L206; the 7.67 N·m figure is HE-derived (4.838 × k_hi), not a Rev U number; share-law linearity and the soft 0.5 line are stated.

Rev A files are kept (`*_RevA.*`). This is a control-gain proposal, not a mechanical redesign. Every number is from `calc_default_k.py` (output `default_k_out.json`, formatted by `render_default_k_md.py`). Drop figures are SYNTHETIC (B-A15 model, worst D-4 cell: e-stop +5 %, STO 148 ms). The letter k below is the force-assist gain; the Rev U lever is written "lever" or k_hi.

**Recommendation: default k = 0.51, with a lever-compensated (arm-frame) controller as a required spec.** If the firmware cannot meet that spec, use k = 0.36. Both depend on a firmware limit: assist plus probe, in joint torque, held at or under 5.148 N·m. Lower k alone cannot protect lever values below 1 (section 6).

## 0 Assumptions

| Item | Value | Why | What changes if wrong |
|---|---|---|---|
| 1× reference load L | 4.727 N·m (arm side) | Package Winter fractions, 80 kg body, plus a 0.5 kg cup at the A4 payload offset. Forearm+hand alone is 3.011 N·m. Charlie allowed submaximal loaded holds. | Share does not depend on L until a limit bites. Sensitivities: FC forearm+hand 2.63–3.09 N·m; Innovator N3 cup 4.35–4.81 N·m (probe check uses 4.813). |
| Stability line | 0.5 | Team-cited (TBME 2013; arXiv 2611.03418). A soft, condition-specific guideline from proportional force-to-force studies, not a hard limit. UNVERIFIED here. | If it is 0.40, k must fall to 0.476 at a = 1.4 (no margin) or 0.385 with the margin. |
| Decoder scale a high | 1.4 | **SIMULATION ASSUMPTION.** N2 sims used a up to 1.4. No measured bound. FC cites a between-day biceps EMG CV of about 25 % (UNVERIFIED here). | See the a sweep (section 8). Per-session recalibration would narrow the range. |
| Share margin | 0.05 | ASSUMPTION: worst-case share at or under 0.45. | Dropping it allows k = 0.714 before the probe and lever checks. |
| Control law | κ = k·a; share = κ / (1 + κ) | Team N2/N3 model, linear EMG-to-torque map assumed. A curved map would raise share at high load and use up the margin. | A different law (S-N3 intent + torque estimate) is out of scope. |
| Controller frame | **Arm frame, lever-compensated** | Firmware commands arm torque and divides by the measured lever (the Rev U B9 start does this: T0 = 5.149 / lever, L386). A required spec. | If not met, use k = 0.36 (section 7). |
| Limits used | joint: need 4.838, slip min 5.148, clamp 6.304 N·m. Arm: 8 N·m felt operating, 10 N·m hard | Rev U. Joint demand = arm torque / lever (L192, L384). Steady assist is held at the slip minimum (conservative) and 8 N·m at the arm. | Section 2 shows the need itself is arm-side. |
| Design lever for the probe corner | 1 (aligned) | ASSUMPTION: the lowest listed lever where the S-N5 need still passes the limiter (0.940 is the exact limit). | Levers under 1 saturate regardless of k (section 6). |
| Cup-case drop inertia | Design J 0.333 kg·m² | ASSUMPTION, conservative. | Not computed for lower J. |

## 1 Requirements

- Charlie: default k lower than 1 (share 0.500 at a = 1).
- Stay inside S-N5 Rev U: joint need 4.838 N·m, limiter min slip 5.148 N·m, lever 0.4138–1.5862, L_link 183.1 mm, felt 8 N·m, clamp 6.304 N·m. No exact parts.
- Worst-case share under the 0.5 guideline, with margin, at a up to 1.4.
- Show share at 0.5×–2× load, per lever, and where each limit saturates it.
- Show B-A15 / S-N5 fault margins at the lower gain. Do not assert a safety improvement.

## 2 S-N5 need basis (FC flag)

**Question.** Is the 4.838 N·m need an arm (elbow) torque that Rev U then used as joint side, or is there a hidden ÷ lever step?

**Answer (decided in code, `calc_default_k.py`): arm side, no ÷ lever step.**
- `calc_SN5.py` l.141: Tc = 0.5·(J·α + Mr·g·sin θ), with J and Mr about the elbow, so Tc is an elbow torque. Its peak is at θ = 110°, where α = 0, so need = 0.5·G·sin θ. The script reproduces 4.838036 N·m from that formula exactly (assert in code).
- l.284: `As_need = n_Tc_max`. No division by the lever anywhere in the chain. In l.88 the device cap is 8 / k_ratio (joint side), yet Tc is fed to it as if it were device torque.
- Rev U L184–186, L206 and L241 then compare the same number with the joint-side limiter (5.148) and no-trip bound (5.690). Rev U's B9 start (L386) does divide: T0 = 5.149 / lever. So Rev U is inconsistent with itself. L384 itself notes calc_SN5 treats arm = device (lever 1).
- So the 4.838 N·m is right at lever 1 only. The joint need is 4.838 / lever.

| Lever | Joint need (N·m) | vs limiter min 5.148 | vs clamp 6.304 | Arm assist the limiter can pass (N·m) | s_min (L186, literal), with ÷0.95 |
|---|---|---|---|---|---|
| k_hi 1.5862 | 3.050 | PASS (+68.8 %) | PASS | 8.165 | 0.0846 m, 0.0891 m |
| nominal 1.266 | 3.822 | PASS (+34.7 %) | PASS | 6.517 | 0.1061 m, 0.1116 m |
| aligned 1 | 4.838 | PASS (+6.4 %) | PASS | 5.148 | 0.1343 m, 0.1413 m |
| k_lo 0.4138 | 11.693 | **FAIL** (-56.0 %) | **FAIL** | 2.130 | 0.3245 m, 0.3416 m (over the 250 mm rail window) |

Consequences, one line each:
- **Limiter min 5.148:** passes at k_hi, nominal and aligned; **fails below lever 0.940**. At k_lo the joint need is 11.693 N·m, so the limiter slips at 2.130 N·m at the arm against a 4.838 N·m need.
- **s_min (L186):** the quoted 0.1343 m is the lever-1 value. It scales as 1 / lever. It exceeds the 250 mm rail window below lever 0.565. Caveat: k = s/d (L192) ties the lever to s, so a self-consistent s_min needs a re-derivation in S-N5; not done here.
- **Clamp 6.304:** is under the joint need below lever 0.767; at k_lo the clamp lets only 2.609 N·m through at the arm. The 10 and 8 N·m felt limits are arm-side and are not affected.
- **Default k:** the stability pick uses no S-N5 number, so it stands. The Rev A cap (7.67 N·m arm, "need × k_hi") is withdrawn: the need is a minimum to deliver, not a command cap, and the 7.67 figure is HE-derived. Saturation is now per lever against the limiter minimum (section 6).

**High-impact finding for Charlie's call.** If the need is arm-side, Rev U's limiter sizing (5.148 N·m forward min) fails for lever 0.4138 to 0.940, which is 44.9 % of Rev U's own lever grid (30.2 % for the 6.304 N·m clamp). This needs a separate S-N5 revision. No S-N5 file was edited here. Whether normal use ever reaches those levers is a geometry question; if CAD keeps the lever at 1 or above, the sizing holds (aligned margin +6.4 %).

## 3 Calculations

Unsaturated share is κ / (1 + κ), κ = k·a. k for the 0.5 line at a = 1.4 is 0.714; for the 0.45 target it is 0.584. That stability pick, rounded down, is k = 0.58 (Rev A).

**Probe check (new).** Peak arm torque with the probe = L·(κ + 0.2) / (1 + κ). Joint = arm / lever. At the aligned lever, a = 1.4, 2× load, the joint peak equals the 5.148 N·m slip minimum at k = 0.540 (package L) and k = 0.514 (N3 high L 4.813). The 4.838 N·m need line is crossed at k = 0.456. With the fixed 0.46 N·m probe the crossings are k = 0.616 (need) and k = 0.703 (slip). The tighter of stability and probe wins: **k = 0.51**, rounded down.

At k = 0.51: share = 0.338 (a = 1) and 0.417 (a = 1.4); margin to 0.5 is 0.083. At k = 0.58 the margin was 0.052. At 1× and a = 1 the user keeps 0.662 of the load, against 0.500 at k = 1. Usefulness floor: at a = 0.6 the share is 0.234, against 0.375 at k = 1.

Probe check, joint peak (N·m) at 2× load, aligned lever, 0.2·τ_h probe, by load reference (limit 5.148):

| Load reference | L (N·m) | k = 0.58, a = 1.4 | k = 0.51, a = 1.4 | k = 0.58, a = 1 | k = 0.51, a = 1 |
|---|---|---|---|---|---|
| FC forearm+hand low | 2.630 | 2.938 | 2.805 | 2.597 | 2.473 |
| Package forearm+hand | 3.011 | 3.363 | 3.211 | 2.973 | 2.831 |
| FC forearm+hand high | 3.090 | 3.452 | 3.296 | 3.051 | 2.906 |
| N3 cup low | 4.350 | 4.859 | 4.639 | 4.295 | 4.091 |
| Package cup (1× ref.) | 4.727 | **5.280** | 5.041 | 4.667 | 4.445 |
| N3 cup high | 4.813 | **5.376** | 5.133 | 4.752 | 4.526 |

Bold is over the slip minimum. At k = 0.58 the probe pushes the aligned-lever joint peak over 5.148 N·m at a = 1.4 for the heavier references. At k = 0.51 no row is over. The arm-side peak stays under 8 N·m everywhere (largest 6.417 at k = 1; 5.133 at k = 0.51).

**Firmware spec (probe).** Hold assist plus probe, in joint torque, at or under 5.148 N·m (arm torque ≤ 5.148 × measured lever). Without it, any lever under 1 can push the sum over the limiter minimum at high load. With k = 0.51 the lowest lever whose 2×, a = 1.4 probe peak fits the minimum is 0.997 (N3 high L); without the probe it is 0.779. Innovator's probe-depth rule (set depth from the measured lever) is the same idea at the probe level.

## 4 B-A15 fault margins (SYNTHETIC)

Same worst D-4 cell, instant catch. Operating rows use lever k_hi (conservative: the lever 1 row below is later).

| Start condition | Device T0 (N·m) | Hold (N·m) | Drop at 200 ms (°) | 10° time (ms) | Margin (ms) |
|---|---|---|---|---|---|
| **Clamp, modelled hold (official case)** | 6.304 | 0.297 | 8.671 | 208.37 | 8.37 |
| Clamp, relaxed hold (variant) | 6.304 | 0.000 | 9.689 | 201.90 | 1.90 |
| Operating, design 2 kg load, k = 1, a = 1.4 | 3.787 | 4.290 | 7.744 | 218.0 | 18.03 |
| Operating, k = 0.58, a = 1.4 | 2.909 | 5.683 | 7.406 | 223.1 | 23.11 |
| Operating, k = 0.51, a = 1.4 | 2.704 | 6.008 | 7.283 | 225.0 | 25.02 |
| Operating, k = 0.51, a = 1 | 2.193 | 6.819 | 6.794 | 232.9 | 32.86 |
| Operating, k = 0.51, a = 1.4, lever 1 | 4.289 | 6.008 | 5.001 | 251.8 | 51.79 |

The official clamp-start case is 208.37 ms, margin 8.37 ms (Rev U L459 basis). The relaxed hold (201.90 ms, margin 1.90 ms) is a variant, not the official case. A lower default k does not change either: a fault can still begin at the D-1 clamp. From a normal operating hold the lower gain leaves more human torque at onset and the 10° crossing moves later; that is a computed operating-start result, not a change to the acceptance case. Rev U's B9 start already divides arm assist by the lever (L386), so these rows are consistent with it.

## 5 Share tables across the lever range (0.5×–2×), k = 0.51

Cell = share (joint torque N·m). L and share are arm side; joint = arm / lever. `*` = share cut by the limiter minimum 5.148 N·m (or 8 N·m at the arm). Steady assist, no probe.

**a = 1 (decoder on scale)**

| Load | L (N·m) | k_hi 1.5862 | nominal 1.266 | aligned 1 | k_lo 0.4138 |
|---|---|---|---|---|---|
| 0.5× | 2.363 | 0.338 (0.503) | 0.338 (0.631) | 0.338 (0.798) | 0.338 (1.929) |
| 0.75× | 3.545 | 0.338 (0.755) | 0.338 (0.946) | 0.338 (1.197) | 0.338 (2.894) |
| 1× | 4.727 | 0.338 (1.006) | 0.338 (1.261) | 0.338 (1.596) | 0.338 (3.858) |
| 1.25× | 5.909 | 0.338 (1.258) | 0.338 (1.576) | 0.338 (1.996) | 0.338 (4.823) |
| 1.5× | 7.090 | 0.338 (1.510) | 0.338 (1.892) | 0.338 (2.395) | 0.300 (5.148)* |
| 2× | 9.454 | 0.338 (2.013) | 0.338 (2.522) | 0.338 (3.193) | 0.225 (5.148)* |

**a = 1.4 (simulation high)**

| Load | L (N·m) | k_hi 1.5862 | nominal 1.266 | aligned 1 | k_lo 0.4138 |
|---|---|---|---|---|---|
| 0.5× | 2.363 | 0.417 (0.621) | 0.417 (0.778) | 0.417 (0.985) | 0.417 (2.379) |
| 0.75× | 3.545 | 0.417 (0.931) | 0.417 (1.167) | 0.417 (1.477) | 0.417 (3.569) |
| 1× | 4.727 | 0.417 (1.241) | 0.417 (1.555) | 0.417 (1.969) | 0.417 (4.759) |
| 1.25× | 5.909 | 0.417 (1.552) | 0.417 (1.944) | 0.417 (2.461) | 0.360 (5.148)* |
| 1.5× | 7.090 | 0.417 (1.862) | 0.417 (2.333) | 0.417 (2.954) | 0.300 (5.148)* |
| 2× | 9.454 | 0.417 (2.483) | 0.417 (3.111) | 0.417 (3.938) | 0.225 (5.148)* |

At k_hi and the nominal lever nothing is cut inside 0.5×–2×. At lever 1 and k_lo the cut cells are marked; the limiter, not the stability pick, sets share there.

## 6 Where each lever saturates (limit crossing, load multiple of 1×)

Load multiple at which joint demand first exceeds the limiter minimum 5.148 N·m. **Bold** = inside 0.5×–2×. ‘probe’ = 0.2·τ_h overlay.

| k | a | probe | k_hi 1.5862 | nominal 1.266 | aligned 1 | k_lo 0.4138 |
|---|---|---|---|---|---|---|
| 1.00 | 1.0 | no | 3.45 | 2.76 | 2.18 | **0.90** |
| 0.58 | 1.0 | no | 4.71 | 3.76 | 2.97 | **1.23** |
| 0.58 | 1.0 | yes | 3.50 | 2.79 | 2.21 | **0.91** |
| 0.51 | 1.0 | no | 5.11 | 4.08 | 3.22 | **1.33** |
| 0.51 | 1.0 | yes | 3.67 | 2.93 | 2.32 | **0.96** |
| 1.00 | 1.4 | no | 2.96 | 2.36 | **1.87** | **0.77** |
| 0.58 | 1.4 | no | 3.85 | 3.08 | 2.43 | **1.01** |
| 0.58 | 1.4 | yes | 3.09 | 2.47 | **1.95** | **0.81** |
| 0.51 | 1.4 | no | 4.15 | 3.31 | 2.61 | **1.08** |
| 0.51 | 1.4 | yes | 3.24 | 2.59 | 2.04 | **0.85** |

Reading: at k_hi and the nominal lever the limiter minimum is not reached inside 0.5×–2× for the picks. At lever 1 the Rev A pick 0.58 with the probe bites inside the range at a = 1.4. At k_lo it bites inside the range for every k with a = 1.4: no gain choice fixes that, only the firmware limit (section 3) and the S-N5 revision (section 2). The need line 4.838 N·m bites sooner: at lever 1, k = 1, a = 1.4 it is crossed at 1.75×, at k_lo at 0.73×. The 8 N·m felt limit at the arm is reached, with the probe at a = 1.4, at 3.17× (k = 0.51).

## 7 Controller frame (required spec) and fallback

**Required spec.** The firmware works in the arm frame: it estimates the human arm torque, commands arm assist κ·τ̂_h, and divides by the measured lever to get the joint command. All shares above assume this. It is the same convention as the Rev U B9 start (L386).

**If the firmware instead commands joint torque k·a·τ̂_h without knowing the lever,** the effective gain is k·a·lever and the share rises with the lever. Shares at a = 1.4 (a = 1 in brackets):

| k | k_hi 1.5862 | nominal 1.266 | aligned 1 | k_lo 0.4138 |
|---|---|---|---|---|
| 0.58 | 0.563 (0.479) | 0.507 (0.423) | 0.448 (0.367) | 0.251 (0.194) |
| 0.51 | 0.531 (0.447) | 0.475 (0.392) | 0.417 (0.338) | 0.228 (0.174) |
| 0.36 | 0.444 (0.363) | 0.390 (0.313) | 0.335 (0.265) | 0.173 (0.130) |

Uncompensated, k = 0.58 and k = 0.51 both pass the 0.5 line at a = 1 but not at a = 1.4 and lever k_hi. **Fallback: k = 0.36** (exact 0.368 for the 0.45 target at k_hi, a = 1.4). It also keeps the aligned-lever joint peak (2×, probe, a = 1.4) at 4.425 N·m, under 5.148. This frame is UNVERIFIED: Rev U and calc_SN5 do not state it for the share law. Open Risk 2.

## 8 Sensitivity of the pick to a (simulation assumption a ≤ 1.4)

Share = κ / (1 + κ), arm frame, steady assist.

| a | k = 1.00 | k = 0.58 | k = 0.51 |
|---|---|---|---|
| 0.6 | 0.375 | 0.258 | 0.234 |
| 1.0 | 0.500 | 0.367 | 0.338 |
| 1.2 | 0.545 | 0.410 | 0.380 |
| 1.4 | 0.583 | 0.448 | 0.417 |
| 1.5 | 0.600 | 0.465 | 0.433 |
| 1.6 | 0.615 | 0.481 | 0.449 |
| 1.8 | 0.643 | 0.511 | 0.479 |
| 2.0 | 0.667 | 0.537 | 0.505 |

Crossing values of a: k = 0.51 reaches 0.45 at a = 1.604 and 0.5 at a = 1.961. k = 0.58 (Rev A): 1.411 and 1.724. k = 1: 0.818 and 1.000. A k = 0.71 pick holds 0.45 only up to a = 1.152. With a 1 ± 25 % between-day change, a = 1.25 is inside the k = 0.51 range. Per-session recalibration is recommended to keep a bounded; no within-session drift data exists.

## 9 Open risks and handoff

1. **S-N5 need basis (high impact).** Section 2: the limiter and clamp sizing fail below lever 0.940 / 0.767 if the need is arm-side. Needs a separate S-N5 revision and Charlie's call. Owner: Seren / Charlie.
2. **Controller frame.** Arm-frame, lever-compensated firmware is a required spec and is UNVERIFIED. Fallback k = 0.36. Owner: firmware.
3. The 0.5 share guideline is team-cited and UNVERIFIED. At 0.40 the pick falls to 0.385.
4. a ≤ 1.4 is a simulation assumption (section 8).
5. Probe depth and the firmware joint-torque limit (5.148 N·m) are required specs; the real lever in use is a geometry question for CAD.
6. Official B-A15 still starts from the 6.304 N·m clamp. Lower default k does not change D-1, D-2 or the 1.90 ms relaxed-hold margin.
7. Winter fractions, 80 kg and the cup moment arm are package assumptions (must be verified).
8. A different assistance law (S-N3) would need its own k; not computed.

Handoff: Fact Checker Bot checks Rev B (round 2 of 3). Charlie to accept k = 0.51 and the two required specs, and to decide the S-N5 revision. Do not change D-1 from this note.

**What flips the recommendation.** Back toward k = 0.58: only if the probe is dropped (without it, k = 0.58 fits the slip minimum down to lever 0.838, N3 high load, 2×, a = 1.4). Down to k = 0.36: if the firmware is not lever-compensated. Lower again: if the share guideline is under 0.45, or a can exceed 1.60 (the 0.45 target) in use.

## Appendix: calc script

Full text of `/workspace/exo/calc_default_k.py` follows. `render_default_k_md.py` only formats its JSON output.

```python
"""Default force-assist gain k proposal, Rev B, 2026-11-28.
Every number in Default_k_proposal_RevB.md comes from this script via default_k_out.json (pint parameter block).
Proportional control in the ARM frame: kappa = k*a, tau_h = L/(1+kappa), tau_a = kappa*L/(1+kappa), share = kappa/(1+kappa).
Arm torque = lever * joint torque (Rev U L192, L384). Joint demand = arm torque / lever, checked at lever = k_hi, nominal, 1, k_lo.
SYNTHETIC drop numbers use the B-A15 model. Rev B changes vs Rev A: see change log in the md.
Run: python3 calc_default_k.py   (then python3 render_default_k_md.py, python3 numcheck_default_k.py)
Writes default_k_out.json."""
import json, math
import pint
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

u = pint.UnitRegistry(); Q = u.Quantity

# =============================== PARAMETER BLOCK ===============================
P = dict(
    # --- S-N5 Rev U limits (exo/benchC_rules_out.json, calc_revC, calc_SN5)
    k_hi=1.5862286754583168,                    # Rev U lever, arm = lever*joint (revD.k_hi); not the assist gain
    k_lo=0.4137713245416833,                    # Rev U lever grid low end (revD.k_lo, Rev U L503)
    k_nom=1.266,                                # calc_SN5 k_ratio (Rev C k_hi_pass), nominal lever
    k_aligned=1.0,                              # lever 1: arm = joint (k_lo + k_hi = 2)
    T_need=Q(4.838036096752376, "N*m"),         # S-N5 "need" (calc_SN5 As_need = n_Tc_max)
    T_slip_lo=Q(5.147729527785076, "N*m"),      # limiter forward min, joint side (revD.prim_fwd_slip_lo)
    T_slip_hi=Q(5.690, "N*m"),                  # Rev U L241 max healthy slip, joint side
    T_arm_op=Q(8.0, "N*m"),                     # felt operating limit at the arm (calc_SN5 L15)
    T_arm_hard=Q(10.0, "N*m"),                  # felt hard limit at the arm (Rev U L206)
    T_clamp=Q(6.304261267443454, "N*m"),        # D-1 clamp, joint side = 10 / k_hi (Rev U §2 L206)
    L_link=Q(0.18314202139323463, "m"),         # Rev U L_link (183.1 mm)
    F_pinch=Q(70.0, "N"), s_rail_max=Q(0.25, "m"), s_tol=0.95,   # Rev U L184-186, L192 (rail window 100-250 mm)
    # --- calc_SN5 need chain (l.141: Tc = assist_frac*(J*alpha + Mr*g*sin th)); used to reproduce 4.838
    assist_frac=0.5, theta_b=Q(110, "deg"),
    # --- package arm geometry (calc_revC), used to compute the 1x reference
    m_body=Q(80, "kg"), f_forearm=0.016, f_hand=0.006,   # A1, A2 Winter fractions (must verify)
    L_fa=Q(0.27, "m"), com_fa=0.430, hand_off=Q(0.06, "m"),
    pay_off=Q(0.08, "m"), m_cup=Q(0.5, "kg"),            # N3 cup; payload offset as package A4
    m_dev_fa=Q(0.30, "kg"), r_dev_fa=Q(0.12, "m"),
    m_carr=Q(0.04, "kg"), s_mid=Q(175, "mm"),
    g=Q(9.80665, "m/s^2"),
    # --- cited load ranges (not recomputed): FC de Leva/Winter; Innovator N3 cup
    L_fah_FC=(Q(2.63, "N*m"), Q(3.09, "N*m")),           # FC, forearm+hand gravity
    L_cup_N3=(Q(4.35, "N*m"), Q(4.81, "N*m")),           # Innovator N3: 2.632+1.720 to 3.093+1.720
    L_cup_N3_hi_exact=Q(4.813, "N*m"),                   # FC r1 N3 high used for the probe check (4.813)
    # --- control / stability (ASSUMPTIONS where marked)
    share_lim=0.5,          # soft share guideline; team-cited (TBME 2013 / arXiv 2611.03418), UNVERIFIED, not a hard limit
    a_hi=1.4,               # SIMULATION ASSUMPTION: N2 sims used a up to 1.4. No measured source.
    a_grid=(0.6, 1.0, 1.2, 1.4, 1.5, 1.6, 1.8, 2.0),   # Rev B: sweep extended to 2.0 (FC #11)
    share_margin=0.05,      # ASSUMPTION: keep worst-case share this far below share_lim
    k_round=0.01,           # default k rounded down to this step
    load_mult=(0.5, 0.75, 1.0, 1.25, 1.5, 2.0),
    # --- probe overlay (Innovator N3 idea 1)
    probe_frac=0.2,         # probe = 0.2 * tau_h (human torque without the probe)
    probe_fixed=Q(0.46, "N*m"),   # Innovator alternative: fixed 0.46 N*m
    lever_design=1.0,       # ASSUMPTION: aligned lever is the design corner (lowest listed lever where the S-N5 need passes the limiter)
    # --- B-A15 drop model inputs (BA15_testplan_out.json / Rev U L384)
    J=Q(0.3331372702080001, "kg*m^2"),
    G_design=Q(10.297060953199999, "N*m"),      # design arm: package + 2 kg payload, at 90 deg
    t_catch=Q(200, "ms"), drop_lim=Q(10, "deg"),
    rate_b=Q(21.0, "N*m/s"), sto_b=Q(148, "ms"),  # worst D-4 cell
    t_end=Q(0.40, "s"),
    cv_biceps=0.25,         # FC-cited between-day biceps EMG CV (PubMed 10228883), context for a, UNVERIFIED here
)
# ==============================================================================

def G_seg(m, r): return (m*r*P["g"]).to("N*m")

m_fa = P["f_forearm"]*P["m_body"]; m_h = P["f_hand"]*P["m_body"]
G_fah = (G_seg(m_fa, P["com_fa"]*P["L_fa"]) + G_seg(m_h, P["L_fa"]+P["hand_off"])).to("N*m")
G_cup = G_seg(P["m_cup"], P["L_fa"]+P["pay_off"]).to("N*m")
G_dev = G_seg(P["m_dev_fa"], P["r_dev_fa"]) + G_seg(P["m_carr"], P["s_mid"])
L_ref = (G_fah + G_cup).to("N*m")                 # 1x reference: forearm+hand+cup (user load, arm side)

k_hi, k_lo, k_nom, k_al = P["k_hi"], P["k_lo"], P["k_nom"], P["k_aligned"]
T_need = P["T_need"].m_as("N*m"); T_slip = P["T_slip_lo"].m_as("N*m"); T_slip_hi = P["T_slip_hi"].m_as("N*m")
T_clamp = P["T_clamp"].m_as("N*m"); T_arm_op = P["T_arm_op"].m_as("N*m"); T_arm_hard = P["T_arm_hard"].m_as("N*m")
L1 = L_ref.m_as("N*m"); Gdes = P["G_design"].m_as("N*m")
share_tgt = P["share_lim"] - P["share_margin"]
a_hi = P["a_hi"]; pf = P["probe_frac"]; pfix = P["probe_fixed"].m_as("N*m")
LEVERS = (("k_hi", k_hi), ("nominal", k_nom), ("aligned", k_al), ("k_lo", k_lo))

def k_for(share, a): return share / (a * (1.0 - share))
def a_for(share, k): return share / (k * (1.0 - share))
def share_unsat(k, a): x = k*a; return x/(1.0+x)
def floor_k(x): return math.floor(x/P["k_round"] + 1e-9) * P["k_round"]

def demand(L, k, a, lever, probe=None):
    """Arm-frame controller: arm assist = share*L; joint = arm/lever. Probe rides on top of the assist."""
    sh = share_unsat(k, a); ta = sh*L; th = L - ta
    D = 0.0 if probe is None else (pf*th if probe == "frac" else pfix)
    return dict(share=sh, arm_assist=ta, probe=D, arm_peak=ta+D, joint_peak=(ta+D)/lever, joint_assist=ta/lever)

def steady(L, k, a, lever):
    """Assist without probe, held to the joint slip minimum and the 8 N*m felt limit."""
    sh = share_unsat(k, a); ta_id = sh*L
    cap_slip = T_slip*lever; cap = min(cap_slip, T_arm_op)
    ta = min(ta_id, cap)
    return dict(share=ta/L, arm=ta, joint=ta/lever, ideal=ta_id, ideal_joint=ta_id/lever,
                sat=bool(ta_id > cap + 1e-12), binder=("slip" if cap_slip <= T_arm_op else "felt8"))

def mult_sat(k, a, lever, limit, probe=False, L=None):
    """Load multiple of L1 at which joint demand first exceeds `limit` (joint N*m). frac probe if probe."""
    kp = k*a; f = (kp + (pf if probe else 0.0)) / (1.0 + kp)
    return limit*lever/(f*L1)

# ---------------- need basis (S-N5), decided in code ----------------
G = Gdes; thb = P["theta_b"].m_as("rad")
need_recalc = P["assist_frac"] * G * math.sin(thb)        # inertial term is 0 at the end of the min-jerk move
assert abs(need_recalc - T_need) < 1e-9, (need_recalc, T_need)
spread = T_clamp / T_slip                                  # Rev U spread_planet 1.2247 (limiter forward min = clamp/spread)
need_basis = {}
for nm, lv in LEVERS:
    nj = T_need/lv
    sm = nj*spread*k_hi/P["F_pinch"].m_as("N")
    need_basis[nm] = dict(lever=lv, joint_need=nj, margin_slip=T_slip/nj - 1.0, pass_slip=bool(nj <= T_slip),
                          pass_clamp=bool(nj <= T_clamp), arm_deliverable_slip=T_slip*lv, arm_deliverable_clamp=T_clamp*lv,
                          s_min=sm, s_min_tol=sm/P["s_tol"], s_min_over_rail=bool(sm/P["s_tol"] > P["s_rail_max"].m_as("m")))
lever_min_slip = T_need/T_slip
lever_min_clamp = T_need/T_clamp
frac_grid_fail_slip = (lever_min_slip - k_lo)/(k_hi - k_lo)
frac_grid_fail_clamp = (lever_min_clamp - k_lo)/(k_hi - k_lo)
s_min_RevU = T_need*spread*k_hi/P["F_pinch"].m_as("N")    # Rev U L186 literal (0.1343 m)
lever_rail = s_min_RevU/P["s_tol"]/P["s_rail_max"].m_as("m")   # s_min/0.95 exceeds the 250 mm rail window below this lever

# ---------------- pick k ----------------
k_stab_exact = k_for(share_tgt, a_hi)                      # 0.45 at a_hi, arm frame
k_bound = k_for(P["share_lim"], a_hi)
k_stab = floor_k(k_stab_exact)
def probe_cross(Lref, probe="frac", a=a_hi, lever=P["lever_design"], limit=T_slip, mult=2.0):
    f = lambda k: demand(mult*Lref, k, a, lever, probe)["joint_peak"] - limit
    return brentq(f, 1e-4, 5.0, xtol=1e-13)
refs = {
    "FC_fah_lo": P["L_fah_FC"][0].m_as("N*m"), "package_fah": G_fah.m_as("N*m"), "FC_fah_hi": P["L_fah_FC"][1].m_as("N*m"),
    "N3_cup_lo": P["L_cup_N3"][0].m_as("N*m"), "package_cup": L1, "N3_cup_hi": P["L_cup_N3_hi_exact"].m_as("N*m"),
}
kx_pkg_slip = probe_cross(L1); kx_pkg_need = probe_cross(L1, limit=T_need)
kx_n3_slip = probe_cross(refs["N3_cup_hi"])
kx_fixed_slip = probe_cross(L1, "fixed"); kx_fixed_need = probe_cross(L1, "fixed", limit=T_need)
kx_pkg_slip_a1 = probe_cross(L1, a=1.0)
k_probe_exact = min(kx_pkg_slip, kx_n3_slip)
k_rec = floor_k(min(k_stab_exact, k_probe_exact))
assert k_rec < k_stab
KS = (1.0, k_stab, k_rec)         # k = 1 (current), Rev A pick, Rev B pick

# ---------------- share tables across the lever range (steady assist, k_rec) ----------------
mults = list(P["load_mult"])
tab = {}
for a in (1.0, a_hi):
    tab[str(a)] = {nm: [dict(mult=m, L=m*L1, **steady(m*L1, k_rec, a, lv)) for m in mults] for nm, lv in LEVERS}
# where each lever saturates (multiple of L1 where joint demand first exceeds slip min), k = 1 / Rev A / Rev B, a = 1, 1.4
satm = {}
for k in KS:
    for a in (1.0, a_hi):
        for probe in (False, True):
            satm[f"{k:.2f}|a{a}|probe{int(probe)}"] = {nm: dict(slip=mult_sat(k, a, lv, T_slip, probe), need=mult_sat(k, a, lv, T_need, probe),
                                                              clamp=mult_sat(k, a, lv, T_clamp, probe)) for nm, lv in LEVERS}
# arm felt-limit multiple (8 N*m) for 0.58 and k_rec, a_hi with probe
felt_mult = {f"{k:.2f}": mult_sat(k, a_hi, 1.0, T_arm_op, True) for k in KS}
# probe peaks at 2x, lever design, a in (1, a_hi), per load reference, for Rev A and Rev B picks
probe_peaks = {}
for name, Lr in refs.items():
    probe_peaks[name] = {f"{k:.2f}": {str(a): dict(frac=demand(2*Lr, k, a, k_al, "frac"), fixed=demand(2*Lr, k, a, k_al, "fixed"))
                                      for a in (1.0, a_hi)} for k in KS}
# probe peaks per lever at 2x package, a_hi, k_rec and Rev A pick
probe_lever = {f"{k:.2f}": {nm: demand(2*L1, k, a_hi, lv, "frac") for nm, lv in LEVERS} for k in KS}
# lowest lever where the 2x, a_hi, probe peak fits the slip minimum, for k_rec (N3 high load)
lever_min_probe = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0, "frac")["arm_peak"]/T_slip for k in KS}
lever_min_noprobe = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0)["arm_peak"]/T_slip for k in KS}
# max arm peak anywhere (felt-limit check), 2x N3 high, a_hi, probe, per k
arm_peak_max = {f"{k:.2f}": demand(2*refs["N3_cup_hi"], k, a_hi, 1.0, "frac")["arm_peak"] for k in KS}

# ---------------- a sweep and thresholds ----------------
sweep = {f"{k:.2f}": {str(a): share_unsat(k, a) for a in P["a_grid"]} for k in KS}
a_cross = {f"{k:.2f}": dict(a050=a_for(0.50, k), a045=a_for(share_tgt, k)) for k in KS}
a_cross["0.71"] = dict(a050=a_for(0.50, 0.71), a045=a_for(share_tgt, 0.71))
sens_thr = {f"{t:.2f}": dict(k_bound=k_for(t, a_hi), k_margin=k_for(t - P["share_margin"], a_hi)) for t in (0.40, 0.45, 0.50)}
cv = P["cv_biceps"]; a_cv_hi = 1.0*(1+cv)

# ---------------- controller frame (#16) ----------------
k_fb_exact = k_for(share_tgt, a_hi*k_hi)                  # uncompensated firmware: kappa_eff = k*a*lever, worst lever k_hi
k_fb = floor_k(k_fb_exact)
frame = {}
for k in (k_stab, k_rec, k_fb):
    frame[f"{k:.2f}"] = {nm: {str(a): share_unsat(k*lv, a) for a in (1.0, a_hi)} for nm, lv in LEVERS}
fb_probe = {nm: demand(2*L1, k_fb*lv, a_hi, lv, "frac")["joint_peak"] for nm, lv in LEVERS}   # joint peak, uncompensated, at 2x

# ---------------- B-A15 drop (SYNTHETIC), worst D-4 cell ----------------
J = P["J"].m_as("kg*m^2"); rate = P["rate_b"].m_as("N*m/s"); sto = P["sto_b"].m_as("s"); tc = P["t_catch"].m_as("s")
dlim = P["drop_lim"].m_as("deg")
def drop_at(T0, Th, lever):
    tend = P["t_end"].m_as("s")
    def T(t): return 0.0 if t >= sto else max(T0 - rate*t, 0.0)
    bps = sorted({0.0, tend, sto, T0/rate}); bps = [b for b in bps if 0 <= b <= tend]; y = [math.pi/2, 0.0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        f = lambda t, x: [x[1], (lever*T(t) + Th - Gdes*math.sin(x[0]))/J]
        s = solve_ivp(f, (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    d = lambda t: math.degrees(math.pi/2 - next(s for s in segs if s.t[0] <= t <= s.t[-1] + 1e-15).sol(t)[0])
    x = None if d(tend) < dlim else brentq(lambda t: d(t) - dlim, 1e-9, tend, xtol=1e-13)
    return dict(drop200=d(tc), t10=None if x is None else x*1e3, margin=None if x is None else x*1e3 - tc*1e3, T0=T0, Th=Th, lever=lever)
Th_clamp = Gdes - k_hi*T_clamp
drop = {"clamp_hold": drop_at(T_clamp, Th_clamp, k_hi), "clamp_relaxed": drop_at(T_clamp, 0.0, k_hi)}
for label, k, a, lv in (("k1_ahi", 1.0, a_hi, k_hi), ("krecA_ahi", k_stab, a_hi, k_hi), ("krec_ahi", k_rec, a_hi, k_hi),
                        ("krec_a1", k_rec, 1.0, k_hi), ("krec_ahi_lever1", k_rec, a_hi, k_al)):
    r = steady(Gdes, k, a, lv)
    drop[f"op_{label}"] = dict(**drop_at(r["arm"]/lv, Gdes - r["arm"], lv), share=r["share"], k=k, a=a)

R = dict(
    SYNTHETIC_drops=True,
    inputs=dict(k_hi=k_hi, k_lo=k_lo, k_nom=k_nom, k_aligned=k_al, T_need=T_need, T_slip_lo=T_slip, T_slip_hi=T_slip_hi,
                T_arm_op=T_arm_op, T_arm_hard=T_arm_hard, T_clamp=T_clamp, L_link_mm=P["L_link"].m_as("mm"),
                G_fah=G_fah.m_as("N*m"), G_cup=G_cup.m_as("N*m"), L_ref=L1, G_dev=G_dev.to("N*m").m_as("N*m"),
                share_lim=P["share_lim"], share_margin=P["share_margin"], share_tgt=share_tgt, a_hi=a_hi,
                k_round=P["k_round"], probe_frac=pf, probe_fixed=pfix, lever_design=P["lever_design"],
                L_fah_FC=[x.m_as("N*m") for x in P["L_fah_FC"]], L_cup_N3=[x.m_as("N*m") for x in P["L_cup_N3"]],
                L_N3_hi_exact=refs["N3_cup_hi"], m_cup=P["m_cup"].m_as("kg"), m_body=P["m_body"].m_as("kg"),
                G_design=Gdes, J=J, rate_b=rate, sto_b_ms=sto*1e3, t_catch_ms=tc*1e3, drop_lim=dlim, Th_clamp=Th_clamp,
                kT_clamp=k_hi*T_clamp, cap_arm_HE_derived=T_need*k_hi, ten_over_khi=T_arm_hard/k_hi, cv_biceps=cv, cv_pct=cv*100,
                F_pinch=P["F_pinch"].m_as("N"), s_rail_max_mm=P["s_rail_max"].m_as("m")*1e3, s_tol=P["s_tol"],
                theta_b_deg=P["theta_b"].m_as("deg"), assist_frac=P["assist_frac"], spread=spread),
    k=dict(bound_exact=k_bound, stab_exact=k_stab_exact, stab=k_stab, probe_exact_pkg=kx_pkg_slip, probe_exact_n3=kx_n3_slip,
           probe_exact_pkg_need=kx_pkg_need, probe_fixed_slip=kx_fixed_slip, probe_fixed_need=kx_fixed_need,
           probe_exact_pkg_a1=kx_pkg_slip_a1, recommended=k_rec, current=1.0, fallback_uncomp=k_fb, fallback_exact=k_fb_exact,
           k_probe_exact=k_probe_exact),
    need_basis=dict(recalc=need_recalc, by_lever=need_basis, lever_min_slip=lever_min_slip, lever_min_clamp=lever_min_clamp,
                    frac_grid_fail_slip=frac_grid_fail_slip, frac_grid_fail_clamp=frac_grid_fail_clamp,
                    s_min_RevU=s_min_RevU, lever_rail=lever_rail),
    table=tab, satm=satm, felt_mult=felt_mult, probe_peaks=probe_peaks, probe_lever=probe_lever,
    lever_min_probe=lever_min_probe, lever_min_noprobe=lever_min_noprobe, arm_peak_max=arm_peak_max,
    sweep=sweep, a_cross=a_cross, sens_thr=sens_thr, a_cv_hi=a_cv_hi,
    frame=frame, fb_probe=fb_probe, drop=drop,
    share_unsat={f"{k:.2f}": {str(a): share_unsat(k, a) for a in P["a_grid"]} for k in KS},
    a_grid=list(P["a_grid"]), load_mult=list(mults), KS=list(KS),
    levers={nm: lv for nm, lv in LEVERS},
)
R["pct"] = dict(margin_slip={nm: 100*v["margin_slip"] for nm, v in need_basis.items()},
                frac_grid_fail_slip=100*frac_grid_fail_slip, frac_grid_fail_clamp=100*frac_grid_fail_clamp,
                share_k_rec_a1=100*share_unsat(k_rec, 1.0), share_k_rec_ahi=100*share_unsat(k_rec, a_hi),
                user_share_k_rec_a1=1.0 - share_unsat(k_rec, 1.0), user_share_k1_a1=1.0 - share_unsat(1.0, 1.0),
                user_share_k_rec_a06=1.0 - share_unsat(k_rec, 0.6), margin_to_lim_k_rec=P["share_lim"] - share_unsat(k_rec, a_hi),
                margin_to_lim_k_stab=P["share_lim"] - share_unsat(k_stab, a_hi))
json.dump(R, open("/workspace/exo/default_k_out.json", "w"), indent=1)
print("k_stab", k_stab, "k_probe_exact", k_probe_exact, "k_rec", k_rec, "k_fb", k_fb)
print("need_recalc", need_recalc, "lever_min_slip", lever_min_slip, "lever_min_clamp", lever_min_clamp)
for nm, v in need_basis.items(): print(nm, {kk: (round(x, 4) if isinstance(x, float) else x) for kk, x in v.items()})
print("kx", kx_pkg_slip, kx_pkg_need, kx_n3_slip, kx_fixed_slip, kx_fixed_need)
print("a_cross", a_cross)
for k, v in drop.items(): print(k, {kk: (round(x, 3) if isinstance(x, float) else x) for kk, x in v.items()})
print("lever_min_probe", lever_min_probe, "arm_peak_max", arm_peak_max)
```
