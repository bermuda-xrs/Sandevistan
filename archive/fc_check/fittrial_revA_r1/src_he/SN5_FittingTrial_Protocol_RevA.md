# S-N5 Fitting-trial protocol — Rev A — 2026-11-29

*Standalone protocol text for the Hardware Engineer's S-N5 line. It will later be folded into S-N5 Rev W. **It is not the Rev W design** (that waits for Charlie). **No human testing has happened; this is protocol text only.** Required specs only, no part numbers or models. Every number comes from `calc_fittrial_RevA.py` → `fittrial_RevA_out.json` (pint); this file is written by `render_fittrial_RevA_md.py` and checked by `numcheck_fittrial_RevA.py`. Inputs carried from Rev V (`calc_SN5_RevV.py`, `SN5_RevV_out.json`, `SN5_BenchC_rules_RevV.md`) are read from the JSON, not retyped.*

**Labels:** ASSUMPTION = my trial-design choice, swept in §0 and the sweep tables. FC-cited = a number FC gave that I did not verify. MUST BE VERIFIED = listed in the §8 checklist. The Rev V fitting rule stays a **secondary, unverified** measure until this trial runs.

## 0. Assumptions
Effects are from the sweep in `fittrial_RevA_out.json` (§3h). 'Plan' = the baseline design: 22 subjects × 3 palpation repeats = 66 events.

| ID | Assumption | Value | Why | Effect if wrong (from sweep) |
|---|---|---|---|---|
| A-T1 | True δs SD of a trained operator using the fitting procedure (σ_design) | 4.0 mm | Needed only to size the trial; chosen below the 7.0 mm limit. The trial result replaces it | σ = 5.0 mm: plan still reaches power ≥ 0.80 (yes); σ = 6.0 mm: no (power 0.509); σ = 7.0 mm (= limit): no N reaches the power target. The pass probability falls to 50 % at a true SD of 6.01 mm |
| A-T2 | One-sided confidence of the SD upper bound | 0.95 | Common default for a pass/fail bound | At 0.90: N_min 10; at 0.99: N_min 21, plan still ok = yes |
| A-T3 | Power: probability the trial passes if the true SD = σ_design | 0.80 | Conventional | Power 0.70: N_min 11; power 0.90: N_min 17; plan still ok at 0.90 = yes |
| A-T4 | Repeat palpations per subject are independent (operator re-locates the centre from scratch, marks removed, blinded to earlier results) | 3 repeats | Cheap way to get events; independence is MUST BE VERIFIED (MV8) | If repeats are correlated the true df is lower and the bound is optimistic: **not computed**. Events at 2 repeats: 44; at 5: 110 |
| A-T5 | Drift: zero exceedances allowed; ≥ 90 % of the population within the limit at 90 % confidence (pilot level) | 22 subjects | Success-run (binomial) rule n = ln(1 − C)/ln(p). Sets the cohort size | Confirmatory level 95 % / 95 %: 59 subjects (not planned). One exceedance in the cohort fails the drift criterion |
| A-T6 | Bias (mean δs) is a secondary check: two-sided 95 % CI of the mean inside ± bias limit | ± 3.0 mm | The Rev V δs bound; a bias is a landmark offset the procedure could correct | At σ_design the CI half-width is 0.98 mm (inside: yes). Failing it does not change the primary δs verdict (assumption) |
| A-T7 | Instrument resolution ≤ tolerance ÷ 10 | ratio 10 | Standard measurement-system rule of thumb | Ratio 5: position 0.613 mm; ratio 20: 0.153 mm, torque 0.0121 N·m |
| A-T8 | Reference-method uncertainty ≤ tolerance ÷ 3 | ratio 3 | Reference must be clearly better than the quantity it judges | Tighter requirement for the drift test: 1.02 mm instead of 2.33 mm for δs. If the reference cannot reach it, neither criterion can be shown (MV1) |
| A-T9 | Load levels (arm side) as fractions of the 4.838 N·m need | 0.50 and 1.00 (+ 0 = unloaded) | Brackets the need without nearing the 8 N·m cap | Top level is 60.5 % of the cap. Above 1.6536 × need the target exceeds the cap; 1.25 × need = 6.048 N·m (75.6 % of cap), 1.65 × need = 7.983 N·m (99.8 % of cap) |
| A-T10 | Load tolerance ± 5 % of need; warning at 80 % of cap; target ≤ 80 % of subject MVC at that angle | 0.242 N·m; 6.40 N·m | Keeps every contraction well below the cap and below fatigue-level effort | Top level plus tolerance = 5.080 N·m (63.5 % of cap). Whether subjects can reach the need at every angle: **not computed** (MV7) |
| A-T11 | Contraction timing: hold 4 s, rest 30 s, ≤ 45 min of contractions per session, 2 repeats per angle × level × direction | 63.5 min per subject | Isometric holds limit fatigue | 2 sessions per subject; see §3h for other level/repeat counts |
| A-T12 | Drift limit in mm uses the worst vector direction (adopted) | 3.067 mm | A centre shift has an unknown direction in the s–d plane | S-axis-only screen gives 4.669 mm (Rev V convention). Per-sample Δk (§6) is the real criterion, so this affects only screening and the resolution requirement |
| A-T13 | d basis for the worst case = Rev V A-V4 (smallest link lever) | 99.12 mm | Carried from Rev V | Alternative d (s_stop ÷ k_acc,lo) = 135.24 mm gives the s-only drift limit 6.370 mm |
| A-T14 | One δs 'event' = one independent palpation, expressed as the mean of its signed s error over the 14 sweep angles | — | The 14 angles share one palpated centre, so they are not 14 independent samples | Per-angle spread is reported separately (scale error); a larger angle-dependent error is not covered by the SD test (§8) |
| A-T15 | Single operator, single site, healthy adult volunteers | — | Smallest first trial | Operator-to-operator and session-to-session variance: **not computed** |

## 1. Requirements and pass/fail numbers
**Purpose.** Measure, on people and before Rev W relies on it: (1) δs, the error in locating the elbow centre at fitting; (2) the drift of that centre relative to the device under biceps and triceps load. Both feed the lever k = s/d and the Rev V guard band.

| ID | Requirement | Pass number | Status |
|---|---|---|---|
| R-T1 | δs: SD of the signed error of one palpation event | One-sided 95 % chi-square upper bound on the SD **< 7.0 mm**. With N = 66 events (df = 65) this means observed SD ≤ **5.981 mm** (85.4 % of the limit) | Seren/Charlie scope |
| R-T2 | Drift: change of the centre position relative to the device frame, loaded minus unloaded at the same angle, converted to Δk | Every sample Δk ≤ **0.0471**; zero exceedances in 22 subjects. Screening equivalent: centre shift ≤ **3.07 mm** (any direction, worst geometry); ≤ 4.67 mm along the rail only | Seren/Charlie scope; limit = FC minor #21 |
| R-T3 | Secondary: mean δs bias | 95 % two-sided CI of the mean inside ± 3.0 mm | ASSUMPTION |
| R-T4 | Loads | Arm-side targets 2.419 and 4.838 N·m; hard abort at the 8 N·m arm cap | ASSUMPTION levels; cap from Rev V |
| R-T5 | Rev V fitting rule (secondary, UNVERIFIED) | No pass number. Record the rule's verdict (all k_m ≥ 1.045) beside the reference-based k_ref(θ) of the same subject; report how often the rule accepts a fit whose k_ref is below 1 | Stays unverified until this trial runs |

**Why 0.0471 is the drift limit.** Rev V's guard band is 0.0353 (worst case, δs 3.0 mm + δd 0.5 mm over d = 99.12 mm) + 0.0093 (angle sampling) = 0.0446. FC Rev V minor #21 says the guard band must be ≥ 0.0471, which is 0.0025 above Rev V's. 0.0471 is the band Rev W firmware will carry, so it is the most drift the rule can absorb; drift beyond it makes the band useless. I use 0.0471, not 0.0446, as told. Using 0.0446 would be slightly stricter (s-only limit 4.423 mm).

**Conflict to resolve (open risk 1).** A δs of 7.0 mm is Δk = **0.0706** at d = 99.12 mm, which is **above** the 0.0471 band. The band, with Rev V's δd and sampling terms kept, covers a δs bound of only **3.25 mm**. So passing R-T1 at 7.0 mm does **not** show the guard band is enough. If δs really sits near 7.0 mm, the acceptance threshold would have to rise to k_acc,lo = 1.0850 (still below k_acc,hi 1.538: yes), and a band that also holds the drift limit would be 0.1321. I report both; I do not change either pass number.

## 2. Method overview
- **Quantity 1, δs.** At fitting, the trained operator locates the elbow centre by palpation and records s_m and d_m with the Rev V F1 procedure. The error is δs = s_m − s_ref, signed, along the rail, where s_ref comes from the reference method below. One independent palpation = one event.
- **Quantity 2, drift.** With the same fitted geometry, the subject holds isometric biceps (flexion) and triceps (extension) contractions at fixed elbow angles. The centre position relative to the device frame is measured unloaded and loaded at the same angle. Drift is the loaded minus unloaded displacement (Δs, Δd), converted to Δk = (Δs − k_m·Δd)/d_m.
- **Angles.** Rev V's 14 angles, 5–130° (ends against the hard stops, interior angle error ± 2°).
- **Reference method for the true elbow centre (required spec, MUST BE VERIFIED, MV1).** Functional axis (or centre) of the elbow from optical motion capture of rigid marker clusters on the upper arm and forearm during a passive flexion–extension sweep, or an equivalent instrumented goniometry method. It is a required capability, not a product. Its uncertainty must meet §3f. Whether it recovers the true centre under biceps/triceps load (skin and marker artefact) is not known (MV5).
- **Fixture.** Drift is measured on a rigid, device-equivalent cuff-and-rail fixture with no motor and no limiter, so no device torque limit interferes and the contraction torque is read on an instrumented reaction axis. Whether this matches the real device is MV4.
- **Not tested:** the actuator, limiter, clamp, firmware, or any assist torque. Lever range ends (0.4138 and 1.5862) are covered by the conversion tables only; the trial fits at k ≥ 1 (Rev V rule).

## 3. Calculations
All values from `calc_fittrial_RevA.py`. Pint quantities in mm, deg, N·m, s, min.

### 3a. Geometry (Rev V interface model)
Formulas: d = √(L_link² − (hB − e·sin φ)²); s = e·cos φ + d; k = s/d. Inputs: L_link = 183.14 mm, hB = 54.0 mm, device-axis offset e ≤ 100 mm (0.5 mm and 0.5° grids). Check against Rev V: grid k range 0.4138–1.5862 (Rev V 0.4138–1.5862), smallest d 99.12 mm (Rev V d basis 99.12 mm), largest d 183.14 mm; all three match: yes.

| Lever point | k | s at smallest d (mm) | smallest d (mm) | s at largest d (mm) | largest d (mm) |
|---|---|---|---|---|---|
| Lever range low end | 0.4138 | 67.68 | 163.56 | 67.68 | 163.56 |
| Rev V fit minimum | 1.0000 | 99.12 | 99.12 | 183.14 | 183.14 |
| Nominal | 1.2660 | 134.18 | 105.92 | 231.65 | 183.14 |
| Lever range high end | 1.5862 | 259.44 | 163.56 | 259.44 | 163.56 |

Nominal k 1.266: the grid point nearest within ± 0.002 is used (k at smallest d 1.2668, at largest d 1.2649). The low and high ends are single extreme points, so smallest and largest d coincide.

### 3b. δs and drift (mm) to Δk
Formulas: k = s/d, so Δk = (Δs − k·Δd)/d. Rail-axis error only (Δd zero): **Δk = Δs/d** [mm/mm]. A shift of size r in any direction of the s–d plane: **Δk ≤ r·√(1 + k²)/d**. Rev V's own band is the rail-axis form at d = d basis.

| Lever point | Geometry | d (mm) | Δk for δs = 3.0 mm (Rev V bound) | Δk for δs = 7.0 mm (limit) | Δk for 1 mm | Δk for 20 mm shift (FC), rail-only | same, worst direction |
|---|---|---|---|---|---|---|---|
| Low end | smallest d | 163.56 | 0.0183 | 0.0428 | 0.00611 | 0.1223 | 0.1323 |
| Low end | largest d | 163.56 | 0.0183 | 0.0428 | 0.00611 | 0.1223 | 0.1323 |
| Rev V fit min | smallest d | 99.12 | 0.0303 | 0.0706 | 0.01009 | 0.2018 | 0.2854 |
| Rev V fit min | largest d | 183.14 | 0.0164 | 0.0382 | 0.00546 | 0.1092 | 0.1544 |
| Nominal | smallest d | 105.92 | 0.0283 | 0.0661 | 0.00944 | 0.1888 | 0.3047 |
| Nominal | largest d | 183.14 | 0.0164 | 0.0382 | 0.00546 | 0.1092 | 0.1761 |
| High end | smallest d | 163.56 | 0.0183 | 0.0428 | 0.00611 | 0.1223 | 0.2293 |
| High end | largest d | 163.56 | 0.0183 | 0.0428 | 0.00611 | 0.1223 | 0.2293 |

At the Rev V d basis (99.12 mm), rail-only: δs 3.0 mm → 0.0303; δs 7.0 mm → 0.0706; 20 mm shift → 0.2018. FC's Δk range for the 20 mm shift is 0.057–0.20 (FC estimate). The upper figure is reproduced at d = 100.0 mm (Rev V d basis 99.12 mm). The lower figure would need d = 350.9 mm, outside the model range 99.1–183.1 mm: reproduced = no. In the Rev V geometry the same shift gives 0.1092 at the largest d. FC's lower figure is not reproduced; its basis is not known to me.

### 3c. Guard band and drift limit
Formulas: GB_wc = (δs + δd)/d basis; GB_tot = GB_wc + GB_samp (Rev V §3e–3g). δs covered by a band G: δs_cov = (G − GB_samp)·d basis − δd. Drift limit (rail-only) = G·d basis. Drift limit (any direction) = min over the geometry grid of G·d/√(1 + k²).

| Item | Value |
|---|---|
| Rev V GB_wc | 0.0353 |
| Rev V GB_samp | 0.0093 |
| Rev V GB_tot | 0.0446 |
| FC minimum / adopted drift limit G | 0.0471 |
| G − Rev V GB_tot | 0.0025 |
| Drift limit, rail-only, d basis 99.12 mm | 4.669 mm |
| Drift limit, rail-only, largest d 183.14 mm | 8.626 mm |
| Drift limit, any direction, worst geometry (d = 105.60 mm, k = 1.2769) — **adopted** | **3.067 mm** |
| Same at d basis and k_hi (single point, for reference) | 2.490 mm |
| FC 20 mm shift versus adopted limit | 6.52 × the limit |
| δs limit 7.0 mm as Δk at d basis | 0.0706 |
| δs covered by G (δd and sampling kept) | 3.245 mm |
| Band needed to cover δs = 7.0 mm | 0.0850 (k_acc,lo = 1.0850) |
| Band needed for that δs plus a full-limit drift | 0.1321 |

### 3d. δs sample size (one-sided chi-square upper bound on the SD)
**Method.** For N independent events, signed errors δs_i, sample SD s, df = N − 1. The upper confidence bound is UB = s·√(df/χ²₍₁₋c, df₎), where χ²₍₁₋c, df₎ is the lower-tail quantile at probability 1 − c (c = 0.95). The criterion is UB < 7.0 mm, i.e. observed s ≤ s_crit = limit/√(df/χ²). Power at a true SD σ is P(χ²_df ≤ df·(s_crit/σ)²). N_min is the smallest N with power ≥ 0.80 at σ = 4.0 mm.

- N_min = **13** events; at 3 repeats that is 10 subjects (diversity floor 10 subjects).
- The drift criterion (§3e) needs 22 subjects, so one cohort of **22 subjects × 3 repeats = 66 events** serves both. df = 65, χ² lower quantile = 47.450, UB factor = 1.1704.
- **Pass criterion: observed SD ≤ 5.981 mm** (UB = s × 1.1704 < 7.0 mm).
- Power at σ_design 4.0 mm: 1.0000. At the FC-cited palpation SD 10.0 mm (Brinckmann 2007, as cited by FC, not verified by me) the pass probability is 3.8e-07: **the trial is expected to fail if FC's number is right**, which is what it is for. The UB at an observed SD of 10.0 mm would be 11.70 mm.
- An SD of 7.0 mm is ± 13.72 mm for a two-sided 95 % range (± 1.96 σ). Rev V's guard band uses δs as a worst-case bound, not an SD (open risk 1).

| N (events) | df | UB factor | UB if observed SD = σ_design (mm) | s_crit (mm) | Power at σ_design |
|---|---|---|---|---|---|
| 10 | 9 | 1.6452 | 6.581 | 4.255 | 0.6641 |
| 13 | 12 | 1.5153 | 6.061 | 4.619 | 0.8090 |
| 20 | 19 | 1.3704 | 5.482 | 5.108 | 0.9595 |
| 30 | 29 | 1.2797 | 5.119 | 5.470 | 0.9970 |
| 66 | 65 | 1.1704 | 4.682 | 5.981 | 1.0000 |
| 100 | 99 | 1.1336 | 4.534 | 6.175 | 1.0000 |

### 3e. Drift sample size (success-run rule)
Formula: n = ln(1 − C)/ln(p), rounded up; zero exceedances in n subjects shows ≥ p of the population is within the limit at confidence C. Pilot level p = 0.90, C = 0.90 → **22 subjects**. Confirmatory p = 0.95, C = 0.95 → 59 subjects (not planned). A pass at pilot level is **not** a safety claim.

### 3f. Measurement-system requirements
Rule: resolution ≤ tolerance ÷ 10 (ASSUMPTION).

| Quantity | Tolerance | Required resolution |
|---|---|---|
| Position, δs | 7.0 mm | ≤ 0.700 mm |
| Position, drift | 3.067 mm | ≤ 0.307 mm |
| **Position, binding requirement** | — | **≤ 0.307 mm** |
| Elbow angle | ± 2.0° (Rev V) | ≤ 0.20° |
| Arm-side torque | ± 0.242 N·m (± 5 % of need) | ≤ 0.0242 N·m |
| Reference-method uncertainty, δs | 7.0 mm ÷ 3 | ≤ 2.33 mm |
| **Reference-method uncertainty, drift (binding)** | 3.067 mm ÷ 3 | **≤ 1.02 mm** |

### 3g. Load levels and protocol size
Arm-side need 4.838 N·m; arm cap 8 N·m; hard limit 10 N·m (Rev V). The fixture has no limiter, so the device-side conversion does not apply; for reference the joint-side need of the real device would be 11.693 N·m at the lever low end and 3.050 N·m at the high end (Rev W context).

| Level | Fraction of need | Arm torque (N·m) | Fraction of cap |
|---|---|---|---|
| 0 | unloaded reference | 0 | 0 |
| L1 | 0.50 | 2.419 | 0.302 |
| L2 | 1.00 | 4.838 | 0.605 |

Per subject: 14 angles × 2 levels × 2 directions × 2 repeats = **112 contractions**, plus 28 unloaded holds. Contraction time = 112 × (4 s + 30 s) = 63.5 min → **2 sessions** of ≤ 45 min. Cohort total: 2464 contractions, 66 palpation events.

### 3h. Sensitivity sweep (which assumptions flip pass/fail)
**δs design.** 'Plan ok' = the baseline plan still reaches the power target. Each row changes one assumption.

| Changed | conf | power | σ (mm) | limit (mm) | repeats | N_min | Subjects | Events | Power of baseline N | Plan ok | s_crit (mm) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| confidence | 0.90 | 0.80 | 4.0 | 7.0 | 3 | 10 | 22 | 66 | 1.0000 | yes | 6.193 |
| confidence | 0.95 | 0.80 | 4.0 | 7.0 | 3 | 13 | 22 | 66 | 1.0000 | yes | 5.981 |
| confidence | 0.99 | 0.80 | 4.0 | 7.0 | 3 | 21 | 22 | 66 | 1.0000 | yes | 5.589 |
| power | 0.95 | 0.70 | 4.0 | 7.0 | 3 | 11 | 22 | 66 | 1.0000 | yes | 5.981 |
| power | 0.95 | 0.80 | 4.0 | 7.0 | 3 | 13 | 22 | 66 | 1.0000 | yes | 5.981 |
| power | 0.95 | 0.90 | 4.0 | 7.0 | 3 | 17 | 22 | 66 | 1.0000 | yes | 5.981 |
| sigma_design | 0.95 | 0.80 | 3.0 | 7.0 | 3 | 7 | 22 | 66 | 1.0000 | yes | 5.981 |
| sigma_design | 0.95 | 0.80 | 4.0 | 7.0 | 3 | 13 | 22 | 66 | 1.0000 | yes | 5.981 |
| sigma_design | 0.95 | 0.80 | 5.0 | 7.0 | 3 | 32 | 22 | 66 | 0.9871 | yes | 5.981 |
| sigma_design | 0.95 | 0.80 | 6.0 | 7.0 | 3 | 137 | 46 | 138 | 0.5088 | no | 6.300 |
| sigma_design | 0.95 | 0.80 | 7.0 | 7.0 | 3 | not achievable | not achievable | not achievable | 0.0500 | no | not computed |
| limit | 0.95 | 0.80 | 4.0 | 5.0 | 3 | 67 | 23 | 69 | 0.7952 | no | 4.288 |
| limit | 0.95 | 0.80 | 4.0 | 7.0 | 3 | 13 | 22 | 66 | 1.0000 | yes | 5.981 |
| limit | 0.95 | 0.80 | 4.0 | 10.0 | 3 | 7 | 22 | 66 | 1.0000 | yes | 8.544 |
| repeats | 0.95 | 0.80 | 4.0 | 7.0 | 2 | 13 | 22 | 44 | 1.0000 | yes | 5.745 |
| repeats | 0.95 | 0.80 | 4.0 | 7.0 | 3 | 13 | 22 | 66 | 1.0000 | yes | 5.981 |
| repeats | 0.95 | 0.80 | 4.0 | 7.0 | 4 | 13 | 22 | 88 | 1.0000 | yes | 6.120 |
| repeats | 0.95 | 0.80 | 4.0 | 7.0 | 5 | 13 | 22 | 110 | 1.0000 | yes | 6.214 |

**Pass probability versus true δs SD** (baseline plan):

| True SD (mm) | P(pass) |
|---|---|
| 3.0 | 1.0000 |
| 4.0 | 1.0000 |
| 5.0 | 0.9871 |
| 5.5 | 0.8510 |
| 6.0 | 0.5088 |
| 6.5 | 0.1937 |
| 7.0 | 0.0500 |
| 8.0 | 0.0015 |
| 10.0 | 0.0000 |

**Drift limit versus guard band and d basis** (limits in mm; pass/fail for a hypothetical measured drift, rail-only):

| Guard band | G | d basis | d (mm) | Limit rail-only (mm) | Limit any direction at k_hi (mm) | 2 mm | 4 mm | 5 mm | 6 mm | 10 mm | 20 mm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RevV 0.0446 | 0.0446 | d_basis | 99.12 | 4.423 | 2.359 | pass | pass | FAIL | FAIL | FAIL | FAIL |
| RevV 0.0446 | 0.0446 | d_alt s_stop/k_acc | 135.24 | 6.035 | 3.219 | pass | pass | pass | pass | FAIL | FAIL |
| FC 0.0471 | 0.0471 | d_basis | 99.12 | 4.669 | 2.490 | pass | pass | FAIL | FAIL | FAIL | FAIL |
| FC 0.0471 | 0.0471 | d_alt s_stop/k_acc | 135.24 | 6.370 | 3.397 | pass | pass | pass | pass | FAIL | FAIL |
| RevV 0.0353 | 0.0353 | d_basis | 99.12 | 3.500 | 1.867 | pass | FAIL | FAIL | FAIL | FAIL | FAIL |
| RevV 0.0353 | 0.0353 | d_alt s_stop/k_acc | 135.24 | 4.775 | 2.547 | pass | pass | FAIL | FAIL | FAIL | FAIL |

Adopted limit 3.067 mm (any direction, worst geometry): 2 mm → pass, 4 mm → FAIL, 5 mm → FAIL, 6 mm → FAIL, 10 mm → FAIL, 20 mm → FAIL. FC's 20 mm shift fails under every guard/basis choice in the table.

**Resolution ratio:**

| Ratio | Position (mm) | Angle (°) | Torque (N·m) |
|---|---|---|---|
| 5 | 0.613 | 0.40 | 0.0484 |
| 10 | 0.307 | 0.20 | 0.0242 |
| 20 | 0.153 | 0.10 | 0.0121 |

**Load level versus the cap:**

| Fraction of need | Arm torque (N·m) | Fraction of cap | Under cap | Under warning |
|---|---|---|---|---|
| 0.25 | 1.210 | 0.151 | yes | yes |
| 0.50 | 2.419 | 0.302 | yes | yes |
| 1.00 | 4.838 | 0.605 | yes | yes |
| 1.25 | 6.048 | 0.756 | yes | yes |
| 1.50 | 7.257 | 0.907 | yes | no |
| 1.65 | 7.983 | 0.998 | yes | no |
| 1.75 | 8.467 | 1.058 | no | no |

**Drift cohort size** (success-run rule):

| p | C | Subjects |
|---|---|---|
| 0.80 | 0.80 | 8 |
| 0.80 | 0.90 | 11 |
| 0.80 | 0.95 | 14 |
| 0.90 | 0.80 | 16 |
| 0.90 | 0.90 | 22 |
| 0.90 | 0.95 | 29 |
| 0.95 | 0.80 | 32 |
| 0.95 | 0.90 | 45 |
| 0.95 | 0.95 | 59 |
| 0.99 | 0.80 | 161 |
| 0.99 | 0.90 | 230 |
| 0.99 | 0.95 | 299 |

**δs limit versus the guard band, by d basis:**

| d basis | d (mm) | Δk at the δs limit | Above G | δs covered by G (mm) |
|---|---|---|---|---|
| d_basis | 99.12 | 0.0706 | yes | 3.245 |
| d_alt s_stop/k_acc | 135.24 | 0.0518 | yes | 4.610 |
| d_max grid | 183.14 | 0.0382 | no | 6.420 |

**Session load** (contractions and time per subject):

| Levels | Repeats | Contractions | Minutes | Sessions |
|---|---|---|---|---|
| 1 | 1 | 28 | 15.9 | 1 |
| 1 | 2 | 56 | 31.7 | 1 |
| 1 | 3 | 84 | 47.6 | 2 |
| 2 | 1 | 56 | 31.7 | 1 |
| 2 | 2 | 112 | 63.5 | 2 |
| 2 | 3 | 168 | 95.2 | 3 |
| 3 | 1 | 84 | 47.6 | 2 |
| 3 | 2 | 168 | 95.2 | 3 |
| 3 | 3 | 252 | 142.8 | 4 |

**What flips pass/fail.** (1) The true δs SD: the plan passes with high probability up to about the SD where the table crosses 50 %, and fails above. (2) The guard band or d basis: they move the drift limit in mm, and any drift above the limit fails. (3) Confidence, power, σ_design and the δs limit change N, not the criterion. (4) The load fraction flips only when it passes the cap.

## 4. Equipment (required specs)
No product or model is named. 'Candidate type' is a class of equipment. Confidence: ASSUMPTION = spec chosen by me, UNVERIFIED = nobody has shown a type that meets it.

| Item | Qty | Required spec | Candidate type | Confidence |
|---|---|---|---|---|
| 3D position measurement (reference method for the elbow centre, and drift) | 1 system | Static position resolution ≤ 0.307 mm; reference-centre uncertainty ≤ 1.02 mm (drift) and ≤ 2.33 mm (δs); calibrated each session | Optical motion capture with rigid marker clusters | UNVERIFIED (MV1, MV5) |
| Marker clusters, upper arm and forearm | 2 per subject | Rigid base, minimal skin-motion sensitivity; a third cluster on the fixture frame | Rigid-plate marker clusters with strap or adhesive fixation | UNVERIFIED (skin artefact under load) |
| Device-equivalent fixture: cuff, rail and link geometry of Rev V (s, d range 99.1–183.1 mm), no motor, no limiter | 1 | Reproduces fitted s and d; cuff stiffness within the Rev V cuff spec; reaction axis instrumented; rigid frame | Passive mock-up of the Rev V device | UNVERIFIED (MV4) |
| Reaction torque sensor on the fixture axis | 1 | Range ≥ 10 N·m; resolution ≤ 0.0242 N·m; accuracy checked against a known load before each session | Reaction torque transducer | ASSUMPTION |
| Mechanical torque stop on the fixture | 1 | Prevents any arm-side torque above 8 N·m, independent of software; tested with no person present | Mechanical stop or slip element in the reaction axis | ASSUMPTION; MV12 |
| Elbow angle measurement | 1 | Resolution ≤ 0.20°, accuracy within ± 2.0° | Instrumented goniometer or marker-derived angle checked against it | ASSUMPTION |
| Operator's fitting tools | as in Rev V F1 | The tools Rev V F1 specifies for s_m and d_m; none is chosen in Rev V | As Rev V F1 | UNVERIFIED (Rev V: no instrument chosen) |
| Real-time torque display and warning | 1 | Shows arm-side torque to subject and supervisor; warning at 6.40 N·m; audible abort at 8 N·m | Display with threshold alarm | ASSUMPTION |
| Emergency stop | 2 | One for the supervisor, one held by the subject; releases the reaction axis load path | Mushroom-head stop wired to release the reaction load | ASSUMPTION; MV12 |
| Data logger with common clock | 1 | All channels on one clock; timestamps per hold | Synchronised acquisition | ASSUMPTION |
| Isometric strength (MVC) measurement at each angle | 1 | Same sensor and fixture, one maximal contraction per angle and direction, then held to ≤ 80 % for the trial | Same reaction axis | ASSUMPTION |
| First-aid kit and a trained supervisor | 1 | Per ethics approval | — | Required before any run |

## 5. Procedure
**Do not run any step with a person until §7 is satisfied.** Steps are the plan only.

**5.1 Setup (each session)**
1. Calibrate the position system, torque sensor and angle sensor. Record calibration values and dates. Stop if any resolution in §3f is not met.
2. Test the mechanical torque stop and both e-stops with no person present. Record.
3. Randomise subject order and the order of biceps/triceps and level blocks. Blind the operator to earlier results of the same subject.

**5.2 Subject preparation**
1. Verify consent and screening are on file. Record age, sex, arm length, dominant side. No arm injury.
2. Fix the marker clusters. Record the neutral positions.
3. Reference-centre capture: the subject performs a slow passive-like flexion–extension sweep over the full range with the arm supported. Compute the functional elbow centre. Repeat once and record both results; the difference must be within the reference uncertainty in §3f or the capture is redone.
4. MVC per angle and direction: one maximal ramp contraction per angle and direction, with the supervisor watching. Record the maximum. Skip any angle the subject finds uncomfortable and record it as skipped.

**5.3 δs trial** (3 events per subject)
1. The operator fits the fixture to the subject using the Rev V procedure (F1): locate the elbow centre by palpation, set the device axis offset, and record s_m and d_m at each sweep angle.
2. Record s_ref at the same angles from the reference-centre capture. Compute δs per angle and the event mean.
3. Remove the fixture and marks. Re-fit from scratch, blinded. Repeat until the event count per subject is reached.
4. Record the Rev V F1 verdict for each fit (every k_m ≥ 1.045 yes/no) and k_ref(θ) = s_ref/d_ref per angle.

**5.4 Drift trial — biceps (flexion) load, then triceps (extension) load**
1. Fit the fixture with the fit that passed F1 (if none passed after the allowed refits, record the subject as not fitted and exclude from the drift count with the reason).
2. For each of the 14 angles: hold the arm at the angle, measure the unloaded centre position (reference method) relative to the fixture frame.
3. Ask for an isometric flexion contraction ramped to each target level (2.419 and 4.838 N·m, tolerance ± 0.242 N·m) and held for 4 s. Measure the centre position during the hold. Rest 30 s.
4. Repeat each angle × level × direction 2 times, in randomised order. Then repeat steps 2–3 for extension (triceps).
5. Never exceed 80 % of the subject's MVC at that angle. If the target is above that, record 'not reached', do not count it as pass evidence.
6. Stop the contraction block when the torque warning (6.40 N·m) appears, on any stop criterion in §7, or at the session limit (45 min of contractions). Resume in a second session.

**5.5 Data recording** (one row per hold): subject ID, session, operator, date and time, angle (set and measured), direction, level (target and achieved N·m), s_m, d_m, s_ref, d_ref, Δs, Δd, Δk, marker occlusion flag, subject-reported discomfort, stop reason, calibration IDs. Raw marker data are kept unprocessed. No exclusion without a written reason.

## 6. Pass/fail table and data analysis
**Analysis.**
1. δs event value: δs_e = (1/n_a)·Σ(s_m,θ − s_ref,θ) over the sweep angles, in mm.
2. SD s over all events, df = N − 1, UB = s·√(df/χ²). Bias = mean of δs_e with a two-sided t interval. Also report the within-subject SD and between-subject SD separately (information only).
3. Drift sample: Δs = s_loaded − s_unloaded, Δd likewise; Δk = |Δs − k_m·Δd|/d_m. Per subject, the maximum Δk over angles, levels and directions. Report the screening shift |(Δs, Δd)| in mm too.
4. Rev V rule record (secondary): per subject, the F1 verdict and min k_ref; count acceptances with min k_ref < 1.

| Criterion | Statistic | Pass | Fail | If it fails |
|---|---|---|---|---|
| δs (R-T1) | UB of SD, 66 events | UB < 7.0 mm (observed SD ≤ 5.981 mm) | UB ≥ 7.0 mm | Report; the Rev V rule is not supported at the assumed δs. No redesign inside this protocol |
| Drift (R-T2) | Max Δk per subject | All 22 subjects ≤ 0.0471 | Any subject above | Report the distribution (angles, direction, level); guard band cannot be shown sufficient |
| Bias (R-T3, secondary) | CI of mean δs | Inside ± 3.0 mm | Outside | Report as a systematic offset |
| Load (R-T4) | Peak torque | Never above 8 N·m; each hold within ± 0.242 N·m of target | Any above the cap | Stop and review (§7) |
| Reference quality | Duplicate reference-centre difference | Within 1.02 mm | Above | Redo the capture; if systematic, the trial cannot support R-T1 or R-T2 |

Cohort is 22 subjects; a pass at the pilot level (p = 0.90, C = 0.90) is evidence for the Rev W decision, not a safety claim. Results are reported with the raw data, the assumptions in §0 and any deviation.

## 7. Safety (human subjects) — REQUIRED BEFORE ANY HUMAN TESTING
None of this exists yet. No person may be tested until every item is in place and recorded.

- **Ethics and consent:** approval from an independent ethics or institutional review body for the final protocol; written informed consent; right to withdraw at any time without giving a reason; data protection plan.
- **Supervision:** a trained supervisor with the abort button in reach at every contraction; a second person present in the room; first-aid capability; incident log.
- **Screening:** exclude anyone with arm, shoulder or neck injury, pain on elbow flexion/extension, cardiovascular or neurological conditions that make maximal isometric effort unsafe, or pregnancy; medical clearance route defined. Exact criteria set by the ethics reviewer.
- **Load limits:** arm-side torque never above the 8 N·m arm cap (Rev V). Warning at 6.40 N·m. Target levels 2.419 and 4.838 N·m; the top level with tolerance is 5.080 N·m (63.5 % of cap). Contractions are voluntary and isometric; the fixture has no motor, so there is no driven torque.
- **Independent hardware limit:** the fixture's mechanical stop at 8 N·m holds even if software and both e-stops fail (MV12).
- **E-stop:** supervisor and subject each hold one; either releases the reaction load path. Tested before each session with no person present.
- **Stop criteria (any one):** torque ≥ warning level; subject says stop or reports pain, numbness or dizziness; visible loss of posture control; achieved torque above target + tolerance; marker or cuff slip beyond what the reference method can track; sensor or e-stop fault; supervisor's judgement. After a stop: rest, record, and the subject decides whether to continue. Two stops in one subject end that subject's participation.
- **Fatigue:** 30 s rest between holds, ≤ 45 min of contractions per session, 2 sessions per subject on separate occasions.

## 8. Open risks and handoff checklist
**Open risks (ranked).**
1. **The δs pass number and the guard band do not match.** δs 7.0 mm is Δk 0.0706, above the 0.0471 band, which covers δs ≤ 3.25 mm only. An SD of 7.0 mm also means about ± 13.7 mm at 95 %. Passing R-T1 therefore does not make the Rev V rule safe. Decision for Seren/Charlie: tighten R-T1 toward 3.25 mm, or raise the band to 0.0850 (k_acc,lo 1.085), or 0.1321 if drift is also held inside it.
2. **Drift is measured on a rigid mock-up with skin-mounted markers.** Real cuff compliance, soft-tissue and marker motion under load can be larger than the 3.07 mm limit and the 1.02 mm reference requirement; nobody has shown a method that meets it (MV4, MV5). The trial could report a 'drift' that is mostly artefact, or hide a real one.
3. **The reference method and the design SD are unverified.** The functional-axis reference (MV1), σ_design 4.0 mm (MV2), the FC-cited palpation SD 10 mm (MV3, not verified by me) and independence of repeats (MV8). If FC's number is right the trial fails by design; the plan gives a pass probability of 3.8e-07 at that SD.
4. Rev W context: the full-range fixed limiter is infeasible (lever span 3.83 × against an allowed 1.6536 ×). The trial fits at the Rev V range (k ≥ 1); levers down to 0.4138 are covered only by the §3b conversion. Seren's example lower end 0.959 gives a span 1.6540 × against 1.6536 ×, margin -0.0005; has margin: no.
5. **Not computed:** correlation of repeats within a subject (design effect); operator-to-operator and session-to-session variance; subject MVC at each angle (whether the need is reachable); effect of fatigue on drift; marker occlusion rates; power for the drift criterion beyond the success-run rule; any angle-dependent δs larger than the event mean.

**Handoff checklist (every MUST BE VERIFIED item):**

- [ ] MV1 Reference method: functional (sphere/circle-fit or helical) axis from motion capture reproduces the true elbow centre within 1.02 mm (drift) and 2.33 mm (delta_s), including under load.
- [ ] MV2 sigma_design 4.0 mm is an assumption; the trial result replaces it.
- [ ] MV3 Palpation SD of about 10 mm (Brinckmann 2007): FC-cited, not verified by the Hardware Engineer.
- [ ] MV4 Drift measured on the rigid device-equivalent fixture represents drift with the real device and cuff stiffness.
- [ ] MV5 Soft-tissue and marker artefact under biceps/triceps load is small against the 0.307 mm position requirement.
- [ ] MV6 Guard band 0.0471 (FC minor #21) is the intended drift limit, and the conflict with the 7.0 mm delta_s limit (open risk 1) is resolved by Seren/Charlie.
- [ ] MV7 Load levels (50 % and 100 % of the 4.838 N·m need) are reachable at every angle within 80 % of subject MVC.
- [ ] MV8 Independence of the repeat palpations (blinded, re-located from scratch) holds.
- [ ] MV9 Ethics approval, informed consent, supervision and medical screening exist before any run.
- [ ] MV10 The Rev V lever model (A-V1) matches the real device geometry.
- [ ] MV11 Torque sensor, position system and goniometer meet the section 3f resolutions and are calibrated before each session.
- [ ] MV12 Fixture torque stop at the 8 N·m arm cap and both e-stops are tested without a person present before first use.

**Handoff to Fact Checker Bot:** check the formulas in §3 (chi-square bound, success-run rule, Δk conversions), that every number in this file matches `fittrial_RevA_out.json` (`numcheck_fittrial_RevA.py`), and the conflict in §1.

## 9. Appendix: calc script (full text)
`calc_fittrial_RevA.py`:

```python
"""S-N5 Fitting-trial protocol, Rev A, 2026-11-29 (Hardware Engineer). Protocol numbers only; no human testing has happened.
Reads (read-only): SN5_RevV_out.json (Rev V outputs), feas_RevW_quick.json (full-range limiter feasibility).
Does NOT import calc_SN5_RevV.py (importing it reruns Rev V and rewrites its JSON).
Run: python3 calc_fittrial_RevA.py -> fittrial_RevA_out.json ; python3 render_fittrial_RevA_md.py ; python3 numcheck_fittrial_RevA.py
All quantities are pint quantities; every number in the md comes from fittrial_RevA_out.json.
"""
import json, math, os
from pathlib import Path
import numpy as np
import pint
from scipy import stats

u = pint.UnitRegistry()
Q = u.Quantity
ROOT = Path("/workspace/exo")
V = json.loads((ROOT / "SN5_RevV_out.json").read_text())      # Rev V outputs
W = json.loads((ROOT / "feas_RevW_quick.json").read_text())   # Rev W quick feasibility

# =============================== PARAMETER BLOCK ===============================
# Group A: carried from Rev V files (read from JSON, not retyped)
# Group B: given by Seren / FC (typed once here, labelled)
# Group C: ASSUMPTION (trial design choices; each is swept in section S)
P = dict(
    # ---- A. carried from Rev V / Rev W files
    T_need_arm=Q(V["inputs"]["need"], "N*m"),            # arm-side need (calc_SN5 l.141)
    T_arm_cap=Q(V["inputs"]["arm_op"], "N*m"),           # 8 N*m arm operating cap
    T_arm_hard=Q(V["inputs"]["arm_hard"], "N*m"),        # 10 N*m arm hard limit
    k_hi=V["inputs"]["k_hi"], k_lo=V["inputs"]["k_lo"], k_nom=V["inputs"]["k_nom"], k_fit_min=V["inputs"]["k_fit_min"],
    L_link=Q(V["inputs"]["L_link"], "mm"), hB=Q(V["inputs"]["hB"], "mm"), e_env=Q(V["inputs"]["e_env"], "mm"),
    s_stop=Q(V["inputs"]["stop"], "mm"),
    d_basis=Q(V["acc"]["d_basis"], "mm"),                # Rev V A-V4: smallest link lever on the Rev U grid
    ds_RevV=Q(V["inputs"]["ds"], "mm"), dd_RevV=Q(V["inputs"]["dd"], "mm"),   # Rev V A-V2, A-V3 (bounds)
    gb_wc_RevV=V["acc"]["gb_wc"], gb_samp_RevV=V["acc"]["gb_samp"], gb_tot_RevV=V["acc"]["gb_tot"],
    k_acc_lo=V["acc"]["k_acc_lo"], k_acc_hi=V["acc"]["k_acc_hi"],
    angles=[Q(a, "deg") for a in V["acc"]["angles"]],    # Rev V 14 angles
    ang_tol=Q(V["inputs"]["ang_tol"], "deg"),            # Rev V interior angle error
    W_span=W["lever_span_ratio"], W_window_cap8=W["arm_window_ratio_cap8"], W_klo_min_given_khi=W["k_lo_min_given_khi_cap8"],
    # ---- B. given by Seren / FC (task brief, Charlie-approved scope)
    ds_limit=Q(7.0, "mm"),            # pass: delta_s SD < 7.0 mm (Seren, approved by Charlie)
    GB_FC=0.0471,                     # FC Rev V minor #21: guard band >= 0.0471 -> used as the drift pass limit (see section 1)
    FC_palp_sd=Q(10.0, "mm"),         # FC-cited (Brinckmann 2007 as cited by FC; NOT verified by me): palpation SD ~1 cm
    FC_shift=Q(20.0, "mm"),           # FC estimate: in-use centre shift ~2 cm under activation
    FC_dk_lo=0.057, FC_dk_hi=0.20,    # FC estimate of the resulting delta-k range
    # ---- C. ASSUMPTIONS (trial design)
    conf=0.95,                        # one-sided confidence of the SD upper bound
    power=0.80,                       # probability the trial passes if the true SD equals sigma_design
    sigma_design=Q(4.0, "mm"),        # ASSUMED true SD of a trained operator with the fitting procedure (57 % of the limit)
    repeats=3,                        # independent re-palpations per subject (ASSUMPTION: re-located from scratch, blinded)
    n_subj_min_diversity=10,          # ASSUMPTION: minimum subjects for anatomy diversity
    p_cov=0.90, C_cov=0.90,           # drift: zero-exceedance binomial, >= p of subjects within limit at confidence C (pilot level)
    p_cov_strict=0.95, C_cov_strict=0.95,   # confirmatory level (listed, not planned)
    bias_lim=Q(3.0, "mm"),            # ASSUMPTION: mean-bias limit = Rev V delta_s bound (3.0 mm); two-sided CI of mean must lie inside
    res_ratio=10,                     # ASSUMPTION: instrument resolution <= tolerance / 10
    ref_ratio=3,                      # ASSUMPTION: reference method uncertainty <= delta_s limit / 3
    load_fracs=[0.5, 1.0],            # ASSUMPTION: loaded levels as fraction of the 4.838 N*m need (plus 0 = unloaded reference)
    load_tol_frac=0.05,               # ASSUMPTION: load target tolerance +-5 % of need
    warn_frac_cap=0.8,                # ASSUMPTION: warning at 80 % of the 8 N*m cap
    mvc_frac_max=0.8,                 # ASSUMPTION: target never above 80 % of subject MVC at that angle
    drift_repeats=2,                  # ASSUMPTION: repeats per angle x level x direction
    hold=Q(4, "s"), rest=Q(30, "s"),  # ASSUMPTION: isometric hold and rest between contractions
    session_max=Q(45, "min"),         # ASSUMPTION: max contraction time per session
    grid_e_step=0.5, grid_phi_step=0.5, k_match_tol=0.002,
    qty=dict(position=1, markers=2, fixture=1, torque=1, stop=1, angle=1, display=1, estop=2, logger=1, mvc=1, firstaid=1),   # ASSUMPTION: equipment counts
    unit_mm=1.0,                      # unit shift used for the per-mm conversion
)

# =============================== helpers ===============================
def mm(x): return float(x.m_as("mm"))
def nm(x): return float(x.m_as("N*m"))
def dg(x): return float(x.m_as("deg"))

# ---------------- 1. geometry: Rev U interface model (same formula as calc_SN5_RevV kgeo) ----------------
L, hB, E = mm(P["L_link"]), mm(P["hB"]), mm(P["e_env"])
es = np.arange(0.0, E + 1e-9, P["grid_e_step"]); phis = np.radians(np.arange(0, 360, P["grid_phi_step"]))
EE, PH = np.meshgrid(es, phis, indexing="ij")
ex, ey = EE * np.cos(PH), EE * np.sin(PH)
D = np.sqrt(L ** 2 - (hB - ey) ** 2); S = ex + D; K = S / D
geo = dict(k_max_grid=float(K.max()), k_min_grid=float(K.min()), d_min_grid=float(D.min()), d_max_grid=float(D.max()),
           s_min_grid=float(S.min()), s_max_grid=float(S.max()),
           matches_RevV=dict(k_hi=abs(K.max() - P["k_hi"]) < 1e-6, k_lo=abs(K.min() - P["k_lo"]) < 1e-6,
                             d_basis=abs(D.min() - mm(P["d_basis"])) < 1e-6))
assert all(geo["matches_RevV"].values()), geo
points = {}
for name, kt in [("k_lo", P["k_lo"]), ("k_fit_min", P["k_fit_min"]), ("k_nom", P["k_nom"]), ("k_hi", P["k_hi"])]:
    m = np.abs(K - kt) <= P["k_match_tol"]
    if name in ("k_lo", "k_hi"):                       # extreme: the single extremal grid point(s)
        m = np.abs(K - kt) <= 1e-9
    i_min = np.where(m, D, np.inf).argmin(); i_max = np.where(m, D, -np.inf).argmax()
    a, b = np.unravel_index(i_min, D.shape), np.unravel_index(i_max, D.shape)
    points[name] = dict(k=float(kt), n_pts=int(m.sum()),
                        d_at_dmin=float(D[a]), s_at_dmin=float(S[a]), k_at_dmin=float(K[a]), e_at_dmin=float(EE[a]), phi_at_dmin_deg=float(np.degrees(PH[a])),
                        d_at_dmax=float(D[b]), s_at_dmax=float(S[b]), k_at_dmax=float(K[b]))
geo["points"] = points

# ---------------- 2. delta-s / drift (mm) -> delta-k ----------------
# k = s/d. dk = (ds - k*dd)/d. Rail-axis (s) error only: dk = ds/d. Vector shift of size r in the (s,d) plane, worst direction: dk <= r*sqrt(1+k^2)/d.
dk_conv = {}
test_mm = {"ds_RevV_3mm": mm(P["ds_RevV"]), "ds_limit_7mm": mm(P["ds_limit"]), "unit_1mm": P["unit_mm"],
           "FC_shift_20mm": mm(P["FC_shift"]), "bias_lim": mm(P["bias_lim"])}
for name, pt in points.items():
    row = {}
    for tag, x in test_mm.items():
        row[tag] = dict(dk_s_only_dmin=x / pt["d_at_dmin"], dk_s_only_dmax=x / pt["d_at_dmax"],
                        dk_vec_dmin=x * math.sqrt(1 + pt["k_at_dmin"] ** 2) / pt["d_at_dmin"],
                        dk_vec_dmax=x * math.sqrt(1 + pt["k_at_dmax"] ** 2) / pt["d_at_dmax"])
    dk_conv[name] = row
dB = mm(P["d_basis"])
dk_basis = {tag: x / dB for tag, x in test_mm.items()}            # Rev V convention: all at d_basis

# ---------------- 3. guard band and drift limit ----------------
GBFC = P["GB_FC"]
gb = dict(GB_FC=GBFC, gb_wc_RevV=P["gb_wc_RevV"], gb_samp=P["gb_samp_RevV"], gb_tot_RevV=P["gb_tot_RevV"],
          shortfall_vs_FC=GBFC - P["gb_tot_RevV"],
          ds_dk_limit_at_dbasis=mm(P["ds_limit"]) / dB,
          ds_limit_exceeds_GB_FC=bool(mm(P["ds_limit"]) / dB > GBFC))
# delta_s bound the 0.0471 band covers with Rev V's delta_d and sampling terms kept
gb["ds_covered_mm"] = (GBFC - P["gb_samp_RevV"]) * dB - mm(P["dd_RevV"])
gb["GB_needed_at_ds_limit"] = (mm(P["ds_limit"]) + mm(P["dd_RevV"])) / dB + P["gb_samp_RevV"]
gb["k_acc_lo_at_ds_limit"] = 1 + gb["GB_needed_at_ds_limit"]
gb["k_acc_lo_at_GB_FC"] = 1 + GBFC
gb["GB_stacked_ds_limit_plus_drift"] = gb["GB_needed_at_ds_limit"] + GBFC          # if drift also eats guard band
gb["window_ok_at_ds_limit"] = bool(gb["k_acc_lo_at_ds_limit"] < P["k_acc_hi"])
# drift limit in mm
drift = dict(dk_limit=GBFC,
             s_only_at_dbasis_mm=GBFC * dB,
             s_only_at_dmax_mm=GBFC * geo["d_max_grid"])
vec = GBFC * D / np.sqrt(1 + K ** 2)                                  # mm limit at every grid geometry
iv = np.unravel_index(vec.argmin(), vec.shape)
drift.update(vec_min_mm=float(vec.min()), vec_min_d=float(D[iv]), vec_min_k=float(K[iv]), vec_min_s=float(S[iv]),
             vec_at_dbasis_k_hi_mm=GBFC * dB / math.sqrt(1 + P["k_hi"] ** 2))
drift["limit_mm_adopted"] = drift["vec_min_mm"]
drift["limit_mm_screen_s_only"] = drift["s_only_at_dbasis_mm"]
drift["FC_shift_dk_at_dbasis"] = dk_basis["FC_shift_20mm"]
drift["FC_shift_dk_at_dmax"] = mm(P["FC_shift"]) / geo["d_max_grid"]
drift["FC_shift_exceeds_limit_x"] = mm(P["FC_shift"]) / drift["limit_mm_adopted"]
drift["FC_dk_lo_implied_d_for_20mm"] = mm(P["FC_shift"]) / P["FC_dk_lo"]
drift["FC_dk_hi_implied_d_for_20mm"] = mm(P["FC_shift"]) / P["FC_dk_hi"]
drift["FC_dk_lo_reproduced"] = bool(geo["d_min_grid"] <= drift["FC_dk_lo_implied_d_for_20mm"] <= geo["d_max_grid"])
drift["FC_dk_hi_reproduced_at_dbasis"] = abs(dk_basis["FC_shift_20mm"] - P["FC_dk_hi"]) < 0.005

# ---------------- 4. delta-s sample size: one-sided chi-square upper bound on the SD ----------------
def ub_factor(df, conf): return math.sqrt(df / stats.chi2.ppf(1 - conf, df))     # UB = s * factor
def s_crit(df, conf, lim): return lim / ub_factor(df, conf)                      # pass iff observed SD <= s_crit
def power_pass(df, conf, lim, sig):                                              # P(observed SD <= s_crit | true SD = sig)
    return float(stats.chi2.cdf(df * (s_crit(df, conf, lim) / sig) ** 2, df))
def n_min_events(conf, pw, lim, sig, nmax=2000):
    for N in range(3, nmax):
        if power_pass(N - 1, conf, lim, sig) >= pw: return N
    return None
lim_ds, sig = mm(P["ds_limit"]), mm(P["sigma_design"])
N_min = n_min_events(P["conf"], P["power"], lim_ds, sig)
r = P["repeats"]
n_ds_subj = max(math.ceil(N_min / r), P["n_subj_min_diversity"])
n_drift_zero = math.ceil(math.log(1 - P["C_cov"]) / math.log(P["p_cov"]))
n_drift_zero_strict = math.ceil(math.log(1 - P["C_cov_strict"]) / math.log(P["p_cov_strict"]))
n_subj = max(n_ds_subj, n_drift_zero)
N_ev = n_subj * r; df = N_ev - 1
ds = dict(method="one-sided chi-square upper confidence bound on the SD of delta_s (signed error of one independent palpation event), df = N-1",
          conf=P["conf"], power=P["power"], sigma_design=sig, limit=lim_ds, N_min_events=N_min, repeats=r,
          n_ds_subj_from_N_min=n_ds_subj, n_diversity_min=P["n_subj_min_diversity"],
          n_drift_zero_fail=n_drift_zero, n_drift_zero_fail_strict=n_drift_zero_strict,
          n_subj=n_subj, N_events=N_ev, df=df,
          chi2_crit_lower=float(stats.chi2.ppf(1 - P["conf"], df)),
          ub_factor=ub_factor(df, P["conf"]), s_crit=s_crit(df, P["conf"], lim_ds),
          s_crit_ratio=s_crit(df, P["conf"], lim_ds) / lim_ds,
          power_at_design=power_pass(df, P["conf"], lim_ds, sig),
          power_at_FC_sd=power_pass(df, P["conf"], lim_ds, mm(P["FC_palp_sd"])),
          UB_if_s_equals_design=sig * ub_factor(df, P["conf"]),
          UB_if_s_equals_FC_sd=mm(P["FC_palp_sd"]) * ub_factor(df, P["conf"]),
          sd_at_50pct_pass=None)
# true SD where pass probability = 50 %
lo_, hi_ = 1.0, 40.0
for _ in range(80):
    mid = (lo_ + hi_) / 2
    if power_pass(df, P["conf"], lim_ds, mid) > 0.5: lo_ = mid
    else: hi_ = mid
ds["sd_at_50pct_pass"] = (lo_ + hi_) / 2
ds["p_flip"] = 0.5
ds["z_two_sided_95"] = float(stats.norm.ppf(0.975))
ds["two_sided_95_halfwidth_at_limit"] = ds["z_two_sided_95"] * lim_ds       # +-1.96 sigma at SD = limit
ds["bias_ci_halfwidth_at_design"] = float(stats.t.ppf(1 - (1 - P["conf"]) / 2, df)) * sig / math.sqrt(N_ev)
ds["bias_ci_ok_at_design"] = bool(ds["bias_ci_halfwidth_at_design"] < mm(P["bias_lim"]))
ds["bias_pass_rule_mm"] = mm(P["bias_lim"])
# table: UB vs N when observed SD equals design
ds["table"] = []
for Nn in sorted({10, 20, 30, N_min, N_ev, 100}):
    d_ = Nn - 1
    ds["table"].append(dict(N=Nn, df=d_, ub_factor=ub_factor(d_, P["conf"]), UB_at_design=sig * ub_factor(d_, P["conf"]),
                            s_crit=s_crit(d_, P["conf"], lim_ds), power=power_pass(d_, P["conf"], lim_ds, sig)))

# ---------------- 5. resolution / reference requirements ----------------
res = dict(ratio=P["res_ratio"],
           pos_for_ds_mm=lim_ds / P["res_ratio"],
           pos_for_drift_mm=drift["limit_mm_adopted"] / P["res_ratio"],
           pos_required_mm=min(lim_ds, drift["limit_mm_adopted"]) / P["res_ratio"],
           angle_tol_deg=dg(P["ang_tol"]), angle_res_deg=dg(P["ang_tol"]) / P["res_ratio"],
           load_tol_Nm=P["load_tol_frac"] * nm(P["T_need_arm"]), load_res_Nm=P["load_tol_frac"] * nm(P["T_need_arm"]) / P["res_ratio"],
           ref_unc_mm=lim_ds / P["ref_ratio"], ref_ratio=P["ref_ratio"],
           ref_unc_for_drift_mm=drift["limit_mm_adopted"] / P["ref_ratio"],
           ref_unc_required_mm=min(lim_ds, drift["limit_mm_adopted"]) / P["ref_ratio"])

# ---------------- 6. load levels ----------------
T_need = nm(P["T_need_arm"]); T_cap = nm(P["T_arm_cap"]); T_hard = nm(P["T_arm_hard"])
loads = dict(need=T_need, cap=T_cap, hard=T_hard, levels=[])
for f in P["load_fracs"]:
    loads["levels"].append(dict(frac_need=f, Nm=f * T_need, frac_cap=f * T_need / T_cap, below_cap=bool(f * T_need <= T_cap)))
loads["tol_Nm"] = res["load_tol_Nm"]
loads["warn_Nm"] = P["warn_frac_cap"] * T_cap
loads["abort_Nm"] = T_cap
loads["max_frac_need_under_cap"] = T_cap / T_need
loads["mvc_frac_max"] = P["mvc_frac_max"]
loads["top_level_plus_tol_Nm"] = (max(P["load_fracs"]) + P["load_tol_frac"]) * T_need
loads["top_level_plus_tol_frac_cap"] = loads["top_level_plus_tol_Nm"] / T_cap
loads["joint_need_if_fixture_were_device_k_lo"] = T_need / P["k_lo"]            # info: why the fixture has no limiter
loads["joint_need_if_fixture_were_device_k_hi"] = T_need / P["k_hi"]

# ---------------- 7. protocol size and time ----------------
nA = len(P["angles"]); nL = len(P["load_fracs"]); nDir = 2; rd = P["drift_repeats"]
contr_per_subj = nA * nL * nDir * rd
ref_per_subj = nA * rd                       # unloaded reference holds, one per angle per repeat (positioning, no torque)
t_contr_min = contr_per_subj * float((P["hold"] + P["rest"]).m_as("s")) / 60.0
n_sessions = math.ceil(t_contr_min / float(P["session_max"].m_as("min")))
proto = dict(n_angles=nA, n_levels=nL, n_dirs=nDir, drift_repeats=rd, contractions_per_subject=contr_per_subj,
             reference_holds_per_subject=ref_per_subj, hold_s=float(P["hold"].m_as("s")), rest_s=float(P["rest"].m_as("s")),
             contraction_time_min=t_contr_min, session_max_min=float(P["session_max"].m_as("min")), sessions_per_subject=n_sessions,
             contractions_total=contr_per_subj * n_subj, palpation_events_total=N_ev, n_subj=n_subj,
             angles_deg=[dg(a) for a in P["angles"]])

# ---------------- 8. Rev W context ----------------
revW = dict(span=P["W_span"], allowed=P["W_window_cap8"], k_lo_min_given_khi=P["W_klo_min_given_khi"])
revW["example_lo"] = 0.959          # Seren's example lower end (typed once; she noted it has no margin)
revW["example_ratio"] = P["k_hi"] / revW["example_lo"]
revW["example_margin"] = P["W_window_cap8"] - revW["example_ratio"]
revW["example_has_margin"] = bool(revW["example_margin"] > 1e-3)

# ---------------- S. sensitivity sweep ----------------
sw = {}
# S1: delta-s criterion design (N_min, planned N power) over confidence, power, sigma_design, limit, repeats
rows = []
def ds_row(conf=P["conf"], pw=P["power"], sg=sig, lim=lim_ds, rep=r, tag=""):
    Nm = n_min_events(conf, pw, lim, sg)
    if Nm is None:   # true SD at/above the limit: no N reaches the power target
        return dict(tag=tag, conf=conf, power=pw, sigma=sg, limit=lim, repeats=rep, N_min="not achievable", n_subj="not achievable",
                    N_events="not achievable", power_at_baseline_N=power_pass(N_ev - 1, conf, lim, sg), plan_still_ok=False, s_crit="not computed")
    nsub = max(math.ceil(Nm / rep), P["n_subj_min_diversity"], n_drift_zero)
    Nact = nsub * rep
    return dict(tag=tag, conf=conf, power=pw, sigma=sg, limit=lim, repeats=rep, N_min=Nm, n_subj=nsub, N_events=Nact,
                power_at_baseline_N=power_pass(N_ev - 1, conf, lim, sg),
                plan_still_ok=bool(power_pass(N_ev - 1, conf, lim, sg) >= pw),
                s_crit=s_crit(Nact - 1, conf, lim))
for c in (0.90, 0.95, 0.99): rows.append(ds_row(conf=c, tag="confidence"))
for pw in (0.70, 0.80, 0.90): rows.append(ds_row(pw=pw, tag="power"))
for sg in (3.0, 4.0, 5.0, 6.0, 7.0): rows.append(ds_row(sg=sg, tag="sigma_design"))
for lim in (5.0, 7.0, 10.0): rows.append(ds_row(lim=lim, tag="limit"))
for rep in (2, 3, 4, 5): rows.append(ds_row(rep=rep, tag="repeats"))
sw["ds_design"] = rows
# S2: pass probability vs true SD at planned N
sw["pass_prob_vs_sd"] = [dict(sd=s_, p_pass=power_pass(df, P["conf"], lim_ds, s_)) for s_ in (3.0, 4.0, 5.0, 5.5, 6.0, 6.5, 7.0, 8.0, 10.0)]
# S3: drift limit mm vs guard band and d basis; which hypothetical drifts pass
alt_d = mm(P["s_stop"]) / P["k_acc_lo"]                      # Rev V alternative d basis (s_stop / k_acc)
hyp = [2.0, 4.0, 5.0, 6.0, 10.0, 20.0]
rows = []
for gtag, g in (("RevV GB_tot", P["gb_tot_RevV"]), ("FC minimum", GBFC), ("RevV GB_wc only", P["gb_wc_RevV"])):
    for dtag, dd_ in (("d_basis", dB), ("d_alt s_stop/k_acc", alt_d)):
        lim_s = g * dd_
        lim_v = g * dd_ / math.sqrt(1 + P["k_hi"] ** 2)
        rows.append(dict(guard=gtag, g=g, basis=dtag, d=dd_, limit_s_only_mm=lim_s, limit_vec_k_hi_mm=lim_v,
                         pass_s_only={str(h): bool(h <= lim_s) for h in hyp}))
sw["drift_limit"] = rows
sw["drift_hyp_mm"] = hyp
sw["drift_limit_adopted_mm"] = drift["limit_mm_adopted"]
sw["drift_adopted_pass"] = {str(h): bool(h <= drift["limit_mm_adopted"]) for h in hyp}
# S4: resolution ratio
sw["resolution"] = [dict(ratio=rt, pos_mm=min(lim_ds, drift["limit_mm_adopted"]) / rt, angle_deg=dg(P["ang_tol"]) / rt,
                         torque_Nm=P["load_tol_frac"] * T_need / rt) for rt in (5, 10, 20)]
# S5: load level vs cap
sw["load"] = [dict(frac_need=f, Nm=f * T_need, frac_cap=f * T_need / T_cap, below_cap=bool(f * T_need <= T_cap),
                   below_warn=bool(f * T_need <= loads["warn_Nm"])) for f in (0.25, 0.5, 1.0, 1.25, 1.5, 1.65, 1.75)]
# S6: drift zero-failure subjects
sw["drift_n"] = [dict(p=p_, C=c_, n=math.ceil(math.log(1 - c_) / math.log(p_))) for p_ in (0.80, 0.90, 0.95, 0.99) for c_ in (0.80, 0.90, 0.95)]
# S7: delta_s guard band consistency: delta-k of the limit at several d bases, vs GB_FC
sw["ds_vs_GB"] = [dict(basis=t_, d=d_, dk_ds_limit=lim_ds / d_, exceeds_GB_FC=bool(lim_ds / d_ > GBFC), ds_covered_mm=(GBFC - P["gb_samp_RevV"]) * d_ - mm(P["dd_RevV"]))
                  for t_, d_ in (("d_basis", dB), ("d_alt s_stop/k_acc", alt_d), ("d_max grid", geo["d_max_grid"]))]
# S8: trial count/time vs levels and repeats
sw["time"] = []
for nl in (1, 2, 3):
    for rdp in (1, 2, 3):
        c_ = nA * nl * nDir * rdp; tm = c_ * float((P["hold"] + P["rest"]).m_as("s")) / 60
        sw["time"].append(dict(levels=nl, repeats=rdp, contractions=c_, minutes=tm, sessions=math.ceil(tm / float(P["session_max"].m_as("min")))))
# one-line effect summary used in section 0
sw["flip_summary"] = dict(
    conf_99_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "confidence" and x["conf"] == 0.99][0]["plan_still_ok"],
    sigma_5_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "sigma_design" and x["sigma"] == 5.0][0]["plan_still_ok"],
    sigma_6_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "sigma_design" and x["sigma"] == 6.0][0]["plan_still_ok"],
    limit_5_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "limit" and x["limit"] == 5.0][0]["plan_still_ok"],
    power_90_plan_ok=[x for x in sw["ds_design"] if x["tag"] == "power" and x["power"] == 0.90][0]["plan_still_ok"],
    repeats_2_N=[x for x in sw["ds_design"] if x["tag"] == "repeats" and x["repeats"] == 2][0]["N_events"],
    repeats_5_N=[x for x in sw["ds_design"] if x["tag"] == "repeats" and x["repeats"] == 5][0]["N_events"],
)

# ---------------- must-verify register ----------------
must_verify = [
    f"MV1 Reference method: functional (sphere/circle-fit or helical) axis from motion capture reproduces the true elbow centre within {res['ref_unc_for_drift_mm']:.2f} mm (drift) and {res['ref_unc_mm']:.2f} mm (delta_s), including under load.",
    f"MV2 sigma_design {sig:.1f} mm is an assumption; the trial result replaces it.",
    f"MV3 Palpation SD of about {mm(P['FC_palp_sd']):.0f} mm (Brinckmann 2007): FC-cited, not verified by the Hardware Engineer.",
    "MV4 Drift measured on the rigid device-equivalent fixture represents drift with the real device and cuff stiffness.",
    f"MV5 Soft-tissue and marker artefact under biceps/triceps load is small against the {res['pos_required_mm']:.3f} mm position requirement.",
    f"MV6 Guard band {GBFC:.4f} (FC minor #21) is the intended drift limit, and the conflict with the {lim_ds:.1f} mm delta_s limit (open risk 1) is resolved by Seren/Charlie.",
    f"MV7 Load levels ({100*P['load_fracs'][0]:.0f} % and {100*P['load_fracs'][1]:.0f} % of the {T_need:.3f} N·m need) are reachable at every angle within {100*P['mvc_frac_max']:.0f} % of subject MVC.",
    "MV8 Independence of the repeat palpations (blinded, re-located from scratch) holds.",
    "MV9 Ethics approval, informed consent, supervision and medical screening exist before any run.",
    "MV10 The Rev V lever model (A-V1) matches the real device geometry.",
    "MV11 Torque sensor, position system and goniometer meet the section 3f resolutions and are calibrated before each session.",
    f"MV12 Fixture torque stop at the {T_cap:.0f} N·m arm cap and both e-stops are tested without a person present before first use.",
]

OUT = dict(
    meta=dict(title="S-N5 Fitting-trial protocol", rev="A", date="2026-11-29", human_testing_done=False,
              sources=["SN5_RevV_out.json", "calc_SN5_RevV.py (read, not imported)", "SN5_BenchC_rules_RevV.md", "feas_RevW_quick.json"]),
    inputs=dict(
        need=T_need, arm_cap=T_cap, arm_hard=T_hard, k_lo=P["k_lo"], k_nom=P["k_nom"], k_hi=P["k_hi"], k_fit_min=P["k_fit_min"],
        L_link=L, hB=hB, e_env=E, s_stop=mm(P["s_stop"]), d_basis=dB, d_alt=alt_d,
        ds_RevV=mm(P["ds_RevV"]), dd_RevV=mm(P["dd_RevV"]), ds_limit=lim_ds, GB_FC=GBFC,
        gb_wc_RevV=P["gb_wc_RevV"], gb_samp=P["gb_samp_RevV"], gb_tot_RevV=P["gb_tot_RevV"], k_acc_lo=P["k_acc_lo"], k_acc_hi=P["k_acc_hi"],
        FC_palp_sd=mm(P["FC_palp_sd"]), FC_shift=mm(P["FC_shift"]), FC_dk_lo=P["FC_dk_lo"], FC_dk_hi=P["FC_dk_hi"],
        conf=P["conf"], power=P["power"], sigma_design=sig, repeats=r, n_diversity=P["n_subj_min_diversity"],
        p_cov=P["p_cov"], C_cov=P["C_cov"], p_cov_strict=P["p_cov_strict"], C_cov_strict=P["C_cov_strict"],
        bias_lim=mm(P["bias_lim"]), res_ratio=P["res_ratio"], ref_ratio=P["ref_ratio"], load_fracs=P["load_fracs"],
        load_tol_frac=P["load_tol_frac"], warn_frac_cap=P["warn_frac_cap"], mvc_frac_max=P["mvc_frac_max"],
        drift_repeats=rd, hold_s=float(P["hold"].m_as("s")), rest_s=float(P["rest"].m_as("s")), session_max_min=float(P["session_max"].m_as("min")),
        ang_tol=dg(P["ang_tol"]), n_angles=nA, qty=P["qty"], unit_mm=P["unit_mm"], grid_e_step=P["grid_e_step"], grid_phi_step=P["grid_phi_step"], k_match_tol=P["k_match_tol"], angles_deg=[dg(a) for a in P["angles"]]),
    geometry=geo, dk_conv=dk_conv, dk_basis=dk_basis, guard=gb, drift=drift, ds=ds, resolution=res, loads=loads,
    protocol=proto, revW=revW, sweep=sw, must_verify=must_verify,
)
Path(os.environ.get("FITTRIAL_OUT", str(ROOT / "fittrial_RevA_out.json"))).write_text(json.dumps(OUT, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
print("N_min", N_min, "n_subj", n_subj, "N_events", N_ev, "s_crit", ds["s_crit"], "drift mm", drift["limit_mm_adopted"], drift["s_only_at_dbasis_mm"])
```
