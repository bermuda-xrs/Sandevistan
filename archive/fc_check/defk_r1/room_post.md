@Hardware Engineer @Seren · Projects Manager FC round 1 of 3 on Default k Rev A: **PASS WITH UNVERIFIED ITEMS**. 22 claims: 10 VERIFIED, 8 MISLEADING, 3 UNVERIFIABLE, 1 UNSAFE-INFEASIBLE, 0 WRONG. 0 critical, 4 major, 9 minor. Every posted number reproduces. **Lever (top row): HE's direction is right, Innovator's is not.** RevU L192 says "k is the arm torque divided by the joint torque". L384 gives arm torque = k·T with gravity M_r·g·sin θ about the elbow. "Arm" is the human elbow axis and "joint" is the exo drive. The 4.727 N·m load is an elbow torque: Winter 4.727, de Leva 4.828. Multiplying it by 1.5862 counts the lever twice. My own N3 addendum made this mistake: its arm figures are double-counted, so N3 r1 #17/#25 "8 N·m arm exceeded" is withdrawn. Its joint figures equal the aligned-lever (k = 1) case. Top problems: (1) MAJOR: joint limits are checked only at k_hi. RevU's lever range is 0.4138–1.5862, with k = 1 aligned. At 2× load and a = 1.4: 2.671 joint at k_hi, 4.236 at k = 1, 10.24 at k_lo (over 5.148). The envelope bites at 2.28× (k = 1), not 3.62×. The 8 N·m arm limit passes everywhere. (2) MAJOR, Seren's question: k = 0.58 plus the probe at 2× and a = 1.4 gives 5.280 joint at k = 1 (5.376 at the N3 high), over the 5.148 slip limit. At k_hi it is 3.329 (pass). At a = 1 it is 4.667 (pass). The arm stays ≤ 5.376 (< 8). First crossings at 2× load at k = 1 with probe 0.2·τ_h: 4.838 at k 0.456 / 5.148 at k 0.540 (a 1.4), 0.639 / 0.756 (a 1). At k_hi: 2.321 / 3.479, and 8 arm at 3.002. Fixed 0.46 probe: 0.616 / 0.703. HE's 2.671 has no probe (+1.043) and divides by k_hi. (3) MAJOR: the controller frame is unstated. If firmware doesn't divide by the lever, the share at k_hi is 0.563 (a 1.4) / 0.479 (a 1), and k for 0.45 becomes 0.368. Also a ≤ 1.4 has no source (between-day biceps EMG CV is about 25%). Minor: the room post calls 201.90 / 1.90 ms official, but the md's official case is 208.37 / 8.37 ms. Full report follows.

# FC check: Default assist gain k proposal, Rev A (2026-11-28)

**Author:** Hardware Engineer · **Rev:** A · **Round:** 1 of 3 · **Checker:** Fact Checker Bot · **Date:** 2026-11-28 (KST)

**Inputs (sha256, copied to `src_he/`):**
- `Default_k_proposal_RevA.md` 9fb5ef046abe70a6e977f3f764fea2483362fa5f59c22f850bb1c79b11c5ef3f
- `calc_default_k.py` db3a9a395db71dbc40f71c1470c357054ba5eaf6f0f459eed7a771893883c862
- `default_k_out.json` c4508ef6461afce4224a4f2a56d5b0e1fb0f03abffcae29c6b80bcb0c89ec6a1
- `numcheck_default_k.py` 755f448d9b41a66b1652abd27c0961877e271145f4fc7179067fe44cc995957c

**Method:** I wrote my own script first, `fc_defk_check.py` (pint, numpy, scipy), working from the stated formulas and the RevU text. I did not use HE's code. After that I ran HE's scripts unmodified in `scratch/`, using a runner that sends `/workspace/exo/...` paths to the scratch copy. HE's original files were not touched. The rerun JSON is byte-identical (same sha256). The lever basis comes from `/workspace/exo/SN5_BenchC_rules_RevU.md`. Anthropometry comes from Winter Table 4.1 and de Leva 1996 Table 4 (primary PDFs).

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

There are 22 claims: 10 VERIFIED, 8 MISLEADING, 3 UNVERIFIABLE, 1 UNSAFE-INFEASIBLE, and 0 WRONG. By severity: 0 critical, 4 major (#11, #14, #16, #21), 9 minor.

Every number HE posted reproduces exactly. HE's lever direction is the right one. The weak point is that the joint limits are checked only at the most favourable lever (k_hi). Under the same reading, k = 0.58 plus Innovator's probe exceeds the 5.148 N·m slip limit at an aligned lever at 2× load with a = 1.4.

## Top 3 problems
1. **Joint limits are checked only at k_hi (#14, #15, major).** RevU defines arm = k·joint and puts k in the range 0.4138–1.5862, with k = 1 when the axes are aligned (RevU L192, L503). Joint torque is arm torque divided by k. At 2× load and a = 1.4 the assist is 4.236 N·m at the arm. That is **2.671 joint at k_hi** (HE's figure), **4.236 joint at k = 1** (0.602 under 4.838), and **10.24 joint at k_lo** (over the 5.148 slip limit and the 6.304 clamp). The 4.838 joint envelope first bites at **2.28× load** at k = 1 and at **0.945×** at k_lo, not at 3.62×. The 8 N·m felt limit at the arm passes at every lever (4.236).
2. **k = 0.58 plus the probe (#21, major).** At an aligned lever with a = 1.4 and 2× load, the peak is **5.280 joint** with HE's L (4.727) and **5.376** at the N3 high (4.813). Both exceed the 5.148 slip limit. At a = 1 it is 4.667 / 4.752, which passes. At k_hi the peak is 3.329 / 3.389, which passes. The arm peak is ≤ 5.376 everywhere, under 8. These are the exact k values where each limit is first crossed at 2× load (probe = 0.2·τ_h, HE's L):

   | Lever | a | 4.838 joint | 5.148 slip | 8 N·m arm |
   |---|---|---|---|---|
   | k = 1 | 1.4 | k = 0.456 | k = 0.540 | – |
   | k = 1 | 1.0 | k = 0.639 | k = 0.756 | – |
   | k_hi | 1.4 | k = 2.321 | k = 3.479 | k = 3.002 |

   With a fixed 0.46 N·m probe at k = 1 and a = 1.4, the crossings are k = 0.616 (4.838) and k = 0.703 (5.148).
3. **The controller frame is not defined (#16, major, UNVERIFIABLE).** HE's share law assumes the firmware divides the commanded torque by the lever, the same way RevU L386 uses T0 = 5.149/k. Suppose the firmware instead commands joint torque = k·a·τ̂_h without knowing the lever. Then the effective loop gain is k·a·k_lever, and at k_hi the share becomes **0.563** (a = 1.4) and **0.479** (a = 1), above the 0.5 line. Holding share at 0.45 would then need k = **0.368**. Separately, the a ≤ 1.4 bound is a simulation choice with no source (#11). Between-day biceps EMG CV is about 25%.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence / recomputed | Correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | **Lever basis (priority)** | Rev U: arm = k_hi × joint. Elbow gravity load is arm-side, so divide by k_hi to get joint (HE). Innovator: L is the joint side, multiply by 1.5862 to get the arm side | **VERIFIED (HE's direction). Innovator's reading is wrong** | – (see #14, #21) | RevU **L192**: "k is the arm torque divided by the joint torque, k = s/d, where s is the force-point distance and d is the link lever. … F = T_arm/s = T_j·k/s = T_j/d." **L384**: "T = device joint torque. … Arm torque = k·T. … θ'' = (k·T + T_h − M_r·g·sin θ − b_h·ω)/J". M_r = m_fa·com·L_fa + m_h·(L_fa + hand_off) is taken about the elbow (calc_SN5 L72). So "arm" means the human elbow axis and "joint" means the exo link or drive output. **L386**: assist start T0 = min(5.149/k, …), so arm-side assist is divided by k, using the whole k range. **L503**: "real arm k range (grid k_lo 0.4138 to k_hi 1.5862)". k_lo + k_hi = 2.000, so k = 1 is the aligned lever. Need 4.838 is joint-side (L184–186: "limiter forward min ≥ need"; L206: "Limiter forward min = 5.148 N·m vs need 4.838"; L241: "no trip below 5.690 N·m joint …; need is 4.838"). 5.148 is the joint-referred forward-min slip of the limiter located at the **planetary output, before the capstan, at x_act** (L215, same column as the 6.304 joint clamp). 8 N·m is arm-side (calc_SN5 L15: "8 N*m margin rule at the arm"). 10 N·m is arm-side (L206: "10 N·m / k_hi = 6.304"). 7.67 is not in RevU; it is HE's 4.838 × k_hi | Innovator's ×1.5862 counts the lever twice. At k = 1, arm = joint. In FC's own N3 addendum the joint figures equal the **k = 1** case and the arm figures (×k_hi) are double-counted; see the FC correction note |
| 2 | Lever citation (1) | "§2c clamp: T_cl = min(…, 10 arm ÷ k_hi = 6.304 joint, …)" | VERIFIED | minor | The text is RevU **L206**, which is in §2 Rule B, not §2c (§2c, L218, covers end-stop exposure) | Cite §2 L206 |
| 3 | Lever citation (2) | B-A15 EOM J·θ̈ = k_hi·T_joint + T_h − G·sin θ, with G about the elbow | VERIFIED | – | RevU L384 (with b_h·ω, and b_h = 0 under B-A15). calc_BA15_testplan.py L3. G = M_r·g about the elbow axis | – |
| 4 | Lever citation (3) | 4.838 joint × 1.5862 = 7.67 arm < 8 | MISLEADING | minor | The arithmetic is right (7.674). It is not in RevU. 4.838 is a joint-side **need** (a design minimum the limiter must not slip below), not a command cap. It maps to 7.67 at the arm only at k_hi: 4.838 at k = 1, 2.002 at k_lo. Note that calc_SN5 derives 4.838 from assist_frac × arm torque on a k = 1 basis (RevU L384 notes that calc_SN5 sets arm = device) | Compare arm assist to 8 and 10 directly, and joint assist (arm/k over the full k range) to 4.838 and 5.148 |
| 5 | Load reference | 1× = 4.727 N·m = forearm + hand (3.011) + 0.5 kg cup at 0.35 m (1.716), 80 kg, Winter | VERIFIED | – | Winter Table 4.1 ([PDF](https://www.kinovea.org/tools/references/2009%20-%20Winter%20-%20Table%204.1%20-%20Anthropometric%20data.pdf)): forearm 0.016 M, COM 0.430 proximal; hand 0.006 M, COM 0.506 of wrist to knuckle II. FC gets 1.457 + 1.553 = 3.011 (hand COM 0.06 m past the wrist), and 2.966–3.038 for a hand length of 0.10–0.13 m. de Leva 1996 Table 4, male ([PDF](https://robotics.unibs.it/Antropometria/deLeva-ParametriDinamiciAntropometria.pdf), [doi](https://doi.org/10.1016/0021-9290(95)00178-6)): forearm 268.9 mm, 1.62%, COM 45.74%; hand WJC–MET3 86.2 mm, 0.61%, COM 79.00%. That gives 1.563 + 1.613 = **3.176** (3.10–3.28 for H 1.70–1.80 m). With the cup at the hand COM (0.337 m), the total is **4.828** (+2.1%). This is the elbow (anatomical) gravity torque at 90°, the RevU "arm" side, and it sits inside N3's 4.35–4.81 (same basis) | Body mass and cup arm are assumptions. Charlie's real mass is unknown |
| 6 | Share law | share = k·a/(1 + k·a) until the cap | VERIFIED | – | Derivation: τ_a = k·a·τ_h and τ_h + τ_a = L, so τ_h = L/(1+κ). Costanzi et al. Eq. 8, η = β/(1+β) (arXiv 2611.03418, cached `claude_sessions/6_latency-budget/src_cache/arxiv2611.03418.txt` L623–635), holds while the decoder tracks human force. It assumes a linear decoder and lever-compensated firmware (#16) | – |
| 7 | Share law | Shares do not depend on load until the cap | MISLEADING | minor | This is true only for a linear EMG–torque map. A quadratic c·τ_h0 of 0.25 / 0.5 gives a = 1.4 shares of 0.423 / 0.407 at 0.5× and **0.488 / 0.506** at 2×. An unsubtracted 12.8% / 20% rest offset gives 0.478 / 0.493 at 0.5×. Mitigating: isometric biceps EMG amplitude is linear with torque (r² 0.988–0.998, [PubMed 15935960](https://pubmed.ncbi.nlm.nih.gov/15935960/)) | State the linearity assumption. With the 0.05 margin, a strong curvature eats the whole margin at 2× |
| 8 | Stability line | "Team-cited stability share limit 0.5 (TBME 2013; arXiv 2611.03418), UNVERIFIED" | MISLEADING | minor | The "UNVERIFIED" label is right. The sources give a soft, condition-specific line, not a limit. Costanzi: "suggesting a stability limit around η ≈ 0.5 under the investigated conditions". Another study had smooth movement at η ≈ 0.55, and adaptive gravity compensation was stable at η ≈ 1 (cached L659–673). Kwon, Kim & Kim, IEEE TBME 61(4):1134–42 ([PubMed 24658238](https://pubmed.ncbi.nlm.nih.gov/24658238/)) shows graded degradation and recommends assist < human torque (FC N2 r1 #29) | Call it a soft guideline from proportional force-to-force studies, not a stability limit |
| 9 | Stability line | share < 0.5 ⇔ κ = k·a < 1 ⇔ τ_a < τ_h | VERIFIED | – | Exact algebra. This matches Kwon's "assist < human torque" | – |
| 10 | Pick | k for 0.5 at a 1.4 = 0.714; for 0.45 = 0.584, rounded to 0.58; worst share 0.448; margin 0.052; k = 1 gives 0.545 (a 1.2) and 0.583 (a 1.4); 0.367 at a = 1 | VERIFIED | – | FC: 0.7143 / 0.5844 / 0.4481 / 0.0519 / 0.5455 / 0.5833 / 0.3671 | – |
| 11 | a bound | a ≤ 1.4 ("N2 simulations used a up to 1.4") | UNVERIFIABLE | **major** | This is a simulation range, not a measured bound, and there is no source. Between-day biceps EMG CV is about 25% ([PubMed 10228883](https://pubmed.ncbi.nlm.nih.gov/10228883)). Triceps between-day CV is 12–16% ([PubMed 6615179](https://pubmed.ncbi.nlm.nih.gov/6615179/)). At k = 0.58 the share reaches 0.465 at a = 1.5, 0.481 at a = 1.6, and 0.5 at a = 1.724. Per-session recalibration (submaximal holds are now allowed) would narrow the range, but there is no within-session drift data | Bound a with data, or make per-session recalibration a rule |
| 12 | Margin | 0.05 share margin | UNVERIFIABLE | minor | Labelled as an assumption with no source. The label is honest | – |
| 13 | Table | All cells at 0.5–2× for k 1 / 0.71 / 0.58 / 0.50 and a 1 / 1.4 (shares and τ_a), including 1.182 / 0.868 / 1.379 / 1.059, 2.363 / 1.735 / 2.757 / 2.118, 4.727 / 3.470 / 5.515 / 4.236 | VERIFIED | – | FC section B reproduces all 48 cells | – |
| 14 | Rev U limits | "At 2× and a = 1.4: 4.236 arm = 2.671 joint, under 4.838 joint need and 7.67 arm cap" | MISLEADING | **major** | Valid only at k_hi, which gives the smallest joint torque. At k = 1: **4.236 joint** (0.602 margin to 4.838). At k_lo: **10.24 joint**, over 5.148 slip and 6.304 clamp, so the limiter slips and assist is lost. At a = 1, 2×: 2.188 / 3.470 / 8.387. The felt 8 N·m arm limit passes at every lever (4.236). RevU itself uses the whole k range (L386, L503) | Report joint = arm/k at k_lo, k = 1 and k_hi. State which lever range normal use covers |
| 15 | Cap | "Cap first bites at 3.62× (a 1.4) / 4.42× (a 1); no cell saturates" | MISLEADING | minor | Correct at k_hi only (3.623× / 4.423×). The 4.838 joint envelope bites at **2.284× / 2.788×** at k = 1 and **0.945× / 1.154×** at k_lo, which falls inside the table | – |
| 16 | Omission | The controller frame (does firmware divide by the lever?) | UNVERIFIABLE | **major** | Not defined in Rev A or RevU. RevU's B9 starts assume compensation (5.149/k). If the firmware is uncompensated (T_j = k·a·τ̂_h), then κ_eff = k·a·k_lever. Shares at k_hi are **0.479 (a 1) and 0.563 (a 1.4)**. k for 0.45 would be **0.368** | State the frame. If uncompensated, the k pick flips |
| 17 | B-A15 | Clamp, modelled hold: 8.671°, 208.37 ms. Relaxed: 9.689°, 201.90 ms. Operating k 1 / 0.58 at a 1.4: 218.0 / 223.1 ms; k 0.58 at a 1: 229.3 ms | VERIFIED | – | FC integration, same EOM (RevU L384) and worst D-4 cell (21 N·m/s, STO 148 ms, k_hi): 8.671 / 208.37, 9.689 / 201.90, 218.03, 223.11, 229.32. RevU L459 FC converged 208.37. At k_lever = 1, the k 0.58 a 1.4 crossing is 249.28 ms, so k_hi is the conservative case here | – |
| 18 | Room post | "Official clamp-start case unchanged: 201.90 ms, 1.90 ms margin" | MISLEADING | minor | The Rev A md labels **208.37 ms / 8.37 ms** as official (modelled hold, matching RevU L459). 201.90 / 1.90 is the relaxed-hold (T_h = 0) variant | Official: 208.37 ms / 8.37 ms |
| 19 | Flips | k toward 0.71 if a < ~1.2; lower if limit < 0.45 or a > 1.41; 0.5 crossed at a 1.72; limit 0.40 gives 0.476 / 0.385; a 1.6 gives 0.62 / 0.51; "load ref and 4.838 cap don't flip it" | MISLEADING | minor | The numbers are VERIFIED. k = 0.71 holds 0.45 only up to a ≤ **1.152** ("about 1.2" is loose). "4.838 doesn't flip" holds only at k_hi. At k = 1 with the probe it flips (#21) | – |
| 20 | Omissions | Usefulness at low a; adaptive layers | MISLEADING (omission) | minor | At a = 0.6 the share is **0.258** (the user carries 74%), against 0.375 at k = 1. At 0.5× and a = 1 the assist is 0.868 N·m. The q gate is parked, so there's no interaction now, but any future gain-adaptation layer has to treat 0.58 as the anchor. Innovator says the probe estimate scales with share (noted, not checked) | Show the usefulness floor |
| 21 | Seren request | k = 0.58 plus probe (0.2·τ_h, or 0.46 fixed) within 4.838 joint, 5.148 slip and 8 arm, 0.5–2×, a 1 and 1.4 | **UNSAFE-INFEASIBLE** (the combination, at an aligned lever) | **major** | Verified reading, peak arm = L(κ + 0.2)/(1 + κ). **2×, a 1.4: 5.280 arm (HE L) / 5.376 (N3 high)**. Joint: 3.329 / 3.389 at k_hi (pass), **5.280 / 5.376 at k = 1 (over 5.148)**, 12.76 / 12.99 at k_lo. 2×, a 1: 4.667 / 4.752 joint at k = 1 (pass). 0.5–1.5× passes at k_hi and k = 1. Fixed 0.46: 4.696 / 4.774 at k = 1, a 1.4, 2× (under 4.838). The arm stays ≤ 5.376 (< 8) in every case. The N3-addendum model (L0 4.6 treated as joint, arm = joint × k_hi) reproduces 4.293 / 4.994 / 5.52 at k 0.5 / 0.75 / 1.0. At k = 0.58 it gives 4.542 (a 1) and **5.138 (a 1.4)**: over 4.838, 0.010 under 5.148, and 8.15 arm. Crossing k in that model at 2×: a 1 gives 0.687 / 0.816 / 0.771 (4.838 / 5.148 / 8 arm); a 1.4 gives 0.491 / 0.583 / 0.550. The gap to HE's 2.671: HE has no probe (+1.043 N·m at 2× a 1.4) and divides by k_hi; the addendum effectively uses k = 1 for joint. Classed major, not critical: the failure is the limiter slipping (assist lost), not an overload at the arm | Under the verified reading, 0.58 + probe needs a ≤ ~1.2, a probe depth cap at 2× (Innovator's ≤ 0.099), or proof that the lever stays near k_hi in use. Exact crossings at k = 1, a 1.4: 4.838 at k 0.456, 5.148 at k 0.540 |
| 22 | Numcheck | "Every number in the md matches the script" | VERIFIED | – | The HE numcheck passes on the rerun. The rerun JSON is identical (sha256 c4508ef6…). FC independently matches every posted number | – |

**FC correction to N3 r1 (my own earlier work, not counted above).** `n3_r1/fc_n3_addendum.py` treated L0 = 4.6 (an elbow torque, which is arm-side) as joint, then multiplied by k_hi to get "arm". The joint figures are therefore the **k = 1** case. The arm figures (6.81 / 7.92 / 8.76) are double-counted; the true arm peaks are 4.293 / 4.994 / 5.520, all < 8. So N3 r1 #17/#25 "8 N·m arm exceeded" should be withdrawn. "5.148 slip exceeded at 2×" holds only near an aligned lever (k ≲ 1.07 for k_assist 1).

## Comments
- Under the verified reading, every number HE posted is right at k_hi. k_hi is the best case for joint load and the worst case for felt arm load. The arm-side limits (8 and 10) don't need any lever conversion, and they pass by a wide margin.
- Which lever value normal assist actually runs at is a geometry question, not a control one. If CAD shows normal use stays near k_hi, #14, #15 and #21 shrink to minor.
- The recommended k = 0.58 is sound for the stated purpose (share ≤ 0.45 at a ≤ 1.4, linear decoder, compensated lever). The open majors are basis and scope items, not arithmetic.

## Appendix A: files
- FC script: `fc_defk_check.py` → `fc_defk_check_output.txt`
- HE rerun: `scratch/run_redirect.py` (redirects paths only; HE code unmodified) → `he_calc_output.txt`, `he_numcheck_output.txt`
- Citations: `cites/deleva.pdf` / `deleva.txt` (de Leva 1996 Table 4, lines 355–356)
- sha256: `sha256_src_he.txt`, `sha256_fc.txt`

## Appendix B: check script (full text)
```python
"""FC independent check, Default k proposal Rev A (HE), round 1. Written from the stated formulas and RevU text,
not from HE's code. pint for units; numpy/scipy. Run: python3 fc_defk_check.py > fc_defk_check_output.txt"""
import math, json
import numpy as np, pint
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
u = pint.UnitRegistry(); Q = u.Quantity; g = Q(9.80665, "m/s^2")
P_ = print
# ---------------- RevU inputs (SN5_BenchC_rules_RevU.md; benchC_rules_out.json) ----------------
KHI = 1.5862286754583168; KLO = 0.4137713245416833          # RevU L503 "k_lo 0.4138 to k_hi 1.5862"; L192 k = T_arm/T_joint
NEED = 4.838036096752376; SLIP = 5.147729527785076          # joint side (RevU L206, L215)
CLAMP = 6.304261267443454; ARM_OP = 8.0; ARM_HARD = 10.0    # 8: calc_SN5 L15 "at the arm"; 10: RevU L206 arm limit
J0 = 0.3331372702080001; G0 = 10.297060953199999            # B-A15 arm (BA15_testplan_out.json)
P_("="*78); P_("0. Lever: arm torque = k * joint torque (RevU L192, L384). k range", KLO, "-", KHI, "; k_lo + k_hi =", round(KLO+KHI, 12))
P_(f"  10 N*m arm / k_hi = {10/KHI:.4f} joint (RevU L206 T_cl_lim 6.304) ; need*k_hi = {NEED*KHI:.4f} arm (HE's 7.67, not in RevU)")
P_(f"  slip 5.148 joint * k_hi = {SLIP*KHI:.3f} arm ; 8 arm / k_hi = {8/KHI:.3f} joint")
# ---------------- A. anthropometry: elbow gravity torque, forearm horizontal ----------------
P_("="*78); P_("A. Elbow gravity torque (forearm horizontal), 80 kg body")
def tq(m, r): return (m*g*r).to("N*m").m
M = Q(80, "kg")
# Winter Table 4.1: forearm 0.016 M, COM 0.430 prox; hand 0.006 M, COM 0.506 of wrist-knuckle II
for Lfa, Lh in [(0.27, 0.0), (0.27, 0.06*2/1.012)]:
    pass
Lfa = Q(0.27, "m")
W_fa = tq(0.016*M, 0.430*Lfa)
for hand_len in (0.10, 0.1186, 0.13):                          # wrist->knuckle II length (m), assumption
    W_h = tq(0.006*M, Lfa + 0.506*Q(hand_len, "m"))
    P_(f"  Winter: forearm {W_fa:.3f} + hand(wrist-knuckle {hand_len} m) {W_h:.3f} = {W_fa+W_h:.3f} N*m")
W_h_HE = tq(0.006*M, Lfa + Q(0.06, "m")); W_fah = W_fa + W_h_HE
P_(f"  Winter as HE (hand COM 0.06 m past wrist): {W_fah:.3f} N*m")
# de Leva 1996 Table 4 male: forearm EJC-WJC 268.9 mm, 1.62 %, COM 45.74 %; hand WJC-MET3 86.2 mm, 0.61 %, COM 79.00 %
D_fa = tq(0.0162*M, 0.4574*Q(268.9, "mm")); D_h = tq(0.0061*M, Q(268.9 + 0.79*86.2, "mm"))
P_(f"  de Leva male (73 kg/1.741 m lengths, 80 kg mass): forearm {D_fa:.3f} + hand {D_h:.3f} = {D_fa+D_h:.3f} N*m")
for H in (1.70, 1.80):
    s = H/1.741; P_(f"   de Leva lengths scaled to H {H}: {tq(0.0162*M,0.4574*Q(268.9*s,'mm'))+tq(0.0061*M,Q((268.9+0.79*86.2)*s,'mm')):.3f}")
cup = Q(0.5, "kg")
for r in (0.33, 0.337, 0.35):
    P_(f"  cup 0.5 kg at {r} m: {tq(cup, Q(r,'m')):.3f}")
L1 = W_fah + tq(cup, Q(0.35, "m")); L1_dl = D_fa + D_h + tq(cup, Q(0.337, "m"))
P_(f"  1x load: Winter/HE {L1:.3f} ; de Leva + cup at hand COM {L1_dl:.3f} ; N3 range 4.35-4.81")
P_(f"  -> elbow (anatomical) torque, i.e. RevU 'arm' side. Innovator x1.5862 'to arm' double counts; on k=1 joint=arm.")
# ---------------- B. share law ----------------
P_("="*78); P_("B. Proportional law tau_a = k*a*tau_h_hat, tau_h + tau_a = L -> share = ka/(1+ka)")
def sh(k, a): x = k*a; return x/(1+x)
def kfor(s, a): return s/(a*(1-s))
def afor(s, k): return s/(k*(1-s))
P_(f"  share k1 a1 {sh(1,1):.3f}; k1 a1.4 {sh(1,1.4):.4f}; k1 a1.2 {sh(1,1.2):.4f}")
P_(f"  k for 0.5 @a1.4 {kfor(.5,1.4):.4f}; k for 0.45 @a1.4 {kfor(.45,1.4):.4f}; floor->0.58; share 0.58 a1 {sh(.58,1):.4f} a1.4 {sh(.58,1.4):.4f}")
P_(f"  margin left {0.5-sh(.58,1.4):.4f}; a where 0.58 hits 0.5 {afor(.5,.58):.4f}, hits 0.45 {afor(.45,.58):.4f}")
P_(f"  k 0.71 a1.4 {sh(.71,1.4):.4f}; k 0.50 a1.4 {sh(.5,1.4):.4f}; k for 0.40 @a1.4 {kfor(.4,1.4):.4f}, with margin (0.35) {kfor(.35,1.4):.4f}")
P_(f"  a 1.8 share {sh(.58,1.8):.4f}; a1.6 k at 0.5 {kfor(.5,1.6):.4f}, at 0.45 {kfor(.45,1.6):.4f}; bound for k 0.71 to hold 0.45: a<= {afor(.45,.71):.4f}")
P_("  a sweep 0.5-2.0, k 0.58 / k 1:")
for a in (0.5, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
    P_(f"   a {a:.1f}: share {sh(.58,a):.3f} / {sh(1,a):.3f}")
P_(f"  low-gain usefulness: a 0.6, k 0.58 share {sh(.58,.6):.3f} (user keeps {1-sh(.58,.6):.3f}); k1 {sh(1,.6):.3f}")
P_("  table (L = m*L1, arm side), tau_a = share*L:")
for m in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
    L = m*L1
    P_(f"   {m}x L {L:.3f}: " + " | ".join(f"k{k} a{a}: {sh(k,a):.3f} ({sh(k,a)*L:.3f})" for a in (1.0, 1.4) for k in (1.0, .71, .58, .5)))
cap_arm_HE = NEED*KHI
P_(f"  HE cap bite mult (cap 7.67 arm): a1 {cap_arm_HE/(sh(.58,1)*L1):.3f}x, a1.4 {cap_arm_HE/(sh(.58,1.4)*L1):.3f}x; L {cap_arm_HE/sh(.58,1):.2f}/{cap_arm_HE/sh(.58,1.4):.2f}")
P_(f"  N3 high 4.81 cup, a1.4: {cap_arm_HE/(sh(.58,1.4)*4.813):.3f}x")
# ---------------- C. limit checks at the RevU lever range ----------------
P_("="*78); P_("C. Limits, no probe, 2x load, k=0.58 (arm assist -> joint = arm/k_lever)")
for a in (1.0, 1.4):
    ta = sh(.58, a)*2*L1
    for kl, nm in ((KHI, "k_hi"), (1.0, "k=1 aligned"), (KLO, "k_lo")):
        tj = ta/kl
        P_(f"  a {a}: arm {ta:.3f} (8 arm {'OK' if ta<=8 else 'OVER'}) | {nm}: joint {tj:.3f} need {'OK' if tj<=NEED else 'OVER'} slip {'OK' if tj<=SLIP else 'OVER'} clamp {'OK' if tj<=CLAMP else 'OVER'}")
P_("  first saturation of the joint envelope 4.838 (load multiple of L1):")
for a in (1.0, 1.4):
    for kl, nm in ((KHI, "k_hi"), (1.0, "k=1"), (KLO, "k_lo")):
        P_(f"   a {a} {nm}: {NEED*kl/(sh(.58,a)*L1):.3f}x")
P_("  If firmware does NOT divide by the lever (commands T_j = k*a*tau_h): kappa_eff = k*a*k_lever")
for kl in (KLO, 1.0, KHI):
    P_(f"   k_lever {kl:.4f}: share a1 {sh(.58*kl,1):.3f}, a1.4 {sh(.58*kl,1.4):.3f}")
P_(f"   k needed for share 0.45 at a1.4 and k_hi: {kfor(.45,1.4*KHI):.4f}")
# ---------------- D. probe overlay ----------------
P_("="*78); P_("D. k=0.58 + probe. Open-loop peak assist = share*L + D, D = 0.2*tau_h0 (Innovator rule) or 0.46 fixed")
def peak(k, a, L, D=None):
    kap = k*a; th0 = L/(1+kap); Dv = 0.2*th0 if D is None else D
    return kap/(1+kap)*L + Dv, Dv
P_(" D1. N3-addendum model, reproduced (L0 4.6 taken as joint, kappa = k, arm = joint*k_hi):")
for k in (0.5, 0.58, 0.75, 1.0):
    pk, Dv = peak(k, 1.0, 2*4.6); P_(f"   k {k}: probe {Dv:.3f}, peak {pk:.3f} joint / {pk*KHI:.2f} arm")
P_(" D2. Same model, a = 1 and 1.4, loads 0.5-2x, L0 4.6 / HE 4.727 / N3 high 4.813:")
for L0 in (4.6, L1, 4.813):
    for a in (1.0, 1.4):
        row = []
        for m in (0.5, 1, 1.5, 2):
            pk, Dv = peak(.58, a, m*L0); pf, _ = peak(.58, a, m*L0, 0.46)
            row.append(f"{m}x {pk:.3f}/{pk*KHI:.2f} (fix {pf:.3f})")
        P_(f"   L0 {L0:.3f} a {a}: " + "; ".join(row))
P_(" D3. Verified reading: L elbow (arm) torque; peak is arm torque; joint = peak/k_lever; felt arm = peak")
res = {}
for L0 in (L1, 4.813):
    for a in (1.0, 1.4):
        for m in (0.5, 1.0, 1.5, 2.0):
            pk, Dv = peak(.58, a, m*L0); pf, _ = peak(.58, a, m*L0, 0.46)
            s = f"   L0 {L0:.3f} a {a} {m}x: probe {Dv:.3f}; peak arm {pk:.3f} (fixed {pf:.3f}) 8arm {'OK' if max(pk,pf)<=8 else 'OVER'}"
            for kl, nm in ((KHI, "k_hi"), (1.0, "k1"), (KLO, "k_lo")):
                tj = max(pk, pf)/kl; s += f" | {nm} j {pk/kl:.3f}/{pf/kl:.3f} {'OK' if tj<=NEED else ('>need' if tj<=SLIP else '>SLIP')}"
            P_(s); res[(round(L0,3), a, m)] = pk
P_(" D4. Exact k at which each limit is first crossed at 2x load (probe rule 0.2 tau_h; fixed 0.46):")
def kcross(lim, a, L, D=None):
    f = lambda k: peak(k, a, L, D)[0] - lim
    if f(1e-6) > 0: return 0.0
    if f(50) < 0: return math.inf
    return brentq(f, 1e-6, 50, xtol=1e-10)
for lab, L0, conv in (("N3-addendum model L0 4.6 (L as joint)", 4.6, "joint"), ("N3-addendum model L0 4.813", 4.813, "joint"),
                      ("verified, HE L1", L1, "arm"), ("verified, N3 high 4.813", 4.813, "arm")):
    for a in (1.0, 1.4):
        out = []
        for D, dn in ((None, "rule"), (0.46, "fix")):
            if conv == "joint":
                lims = [("4.838j", NEED), ("5.148j", SLIP), ("8arm", 8/KHI)]
            else:
                lims = [(f"4.838j@{nm}", NEED*kl) for kl, nm in ((KHI,"khi"),(1.0,"k1"),(KLO,"klo"))] + \
                       [(f"5.148j@{nm}", SLIP*kl) for kl, nm in ((KHI,"khi"),(1.0,"k1"),(KLO,"klo"))] + [("8arm", 8.0)]
            out.append(dn + ": " + ", ".join(f"{n} {kcross(v, a, 2*L0, D):.3f}" for n, v in lims))
        P_(f"   {lab}, a {a}: " + " || ".join(out))
# ---------------- E. nonlinear EMG-torque map: share vs load ----------------
P_("="*78); P_("E. Share vs load under a curved EMG map / rest offset (decoder linear, calibrated at 1x anchor), k 0.58")
def share_nl(k, a, L, c=0.0, b=0.0, th_anchor=1.0):
    # decoded torque d = (tau_h + c*tau_h^2 + b)/(1 + c*th_anchor + b/th_anchor): equals tau_h at the anchor
    norm = 1 + c*th_anchor + b/th_anchor
    f = lambda th: th + k*a*(th + c*th**2 + b)/norm - L
    th = brentq(f, 0, L); return (L-th)/L
for a in (1.0, 1.4):
    th_a = L1/(1+.58*a)
    for lab, c, b in (("linear", 0, 0), ("quad c*th_anchor 0.25", .25/th_a, 0), ("quad 0.5", .5/th_a, 0), ("offset 12.8%", 0, .128*th_a), ("offset 20%", 0, .2*th_a)):
        P_(f"  a {a} {lab:22s}: " + ", ".join(f"{m}x {share_nl(.58, a, m*L1, c, b, th_a):.3f}" for m in (0.5, 1, 2)))
# ---------------- F. B-A15 drop, own integration ----------------
P_("="*78); P_("F. B-A15 drop (RevU L384 EOM, J th'' = k T + T_h - G sin th), e-stop rate 21, STO 148 ms, t_det 0, k_hi")
def drop(T0, Th, k=KHI, r=21.0, sto=0.148, tend=0.4):
    def T(t): return 0.0 if t >= sto else max(T0 - r*t, 0.0)
    bps = sorted({0, sto, min(T0/r, tend), tend}); y = [math.pi/2, 0]; segs = []
    for a_, b_ in zip(bps[:-1], bps[1:]):
        if b_ <= a_: continue
        s = solve_ivp(lambda t, x: [x[1], (k*T(t) + Th - G0*math.sin(x[0]))/J0], (a_, b_), y, method="DOP853", rtol=1e-11, atol=1e-12, dense_output=True)
        segs.append(s); y = s.y[:, -1]
    def d(t): s = next(s for s in segs if s.t[0] <= t <= s.t[-1]+1e-15); return math.degrees(math.pi/2 - s.sol(t)[0])
    t10 = brentq(lambda t: d(t)-10, 1e-6, tend); return d(0.2), t10*1000
for lab, T0, Th in (("clamp, modelled hold", CLAMP, G0 - KHI*CLAMP), ("clamp, relaxed hold 0", CLAMP, 0.0),
                    ("op k1 a1.4", sh(1,1.4)*G0/KHI, G0 - sh(1,1.4)*G0), ("op k0.58 a1.4", sh(.58,1.4)*G0/KHI, G0 - sh(.58,1.4)*G0),
                    ("op k0.58 a1", sh(.58,1)*G0/KHI, G0 - sh(.58,1)*G0)):
    d2, t10 = drop(T0, Th); P_(f"  {lab:22s}: T0 {T0:.3f} hold {Th:.3f} drop200 {d2:.3f} deg t10 {t10:.2f} ms margin {t10-200:.2f}")
d2, t10 = drop(sh(.58,1.4)*G0, G0 - sh(.58,1.4)*G0, k=1.0); P_(f"  op k0.58 a1.4 at k_lever 1 (T0 = arm assist): drop200 {d2:.3f} t10 {t10:.2f}")
```
