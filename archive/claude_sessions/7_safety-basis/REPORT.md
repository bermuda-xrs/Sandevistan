# Safety basis for D-2 / D-4: human-response numbers (analysis only), 2026-11-22 KST

**Scope.** I looked for primary literature or standards behind four human-response values that the design has used without a source: the 200 ms reaction time, the 200 ms catch, the 10° drop allowance and the B-A15 human model. For each one: what the source says, under which conditions, and whether our limits still hold.
- Nothing in the repo, the docs or the design was changed. Nothing was pushed. Figshare was not touched.
- Protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10 % miss cap, 1.0 s/12-SD baseline, 16×3 PLANNED_SHAPE) are not involved and were not changed.
- Sandevistan main 504c035 (`/workspace/sv-s2`) contains no safety values. Its only "drop"/"catch" hits are EMG-detector wording. The four values live in the exo design files cited below.

**Provenance.**
- Every model number comes from `safety_basis.py`. Its output is `safety_basis_out.json`, the printed log is `safety_basis_run.txt` and the exit code is in `safety_basis_run.exit` (0). Run: `python3 -E -P safety_basis.py`, ~31 s, 1 process. **All model numbers are SYNTHETIC**: model output, not human data.
- Project inputs are quoted from the project files with file:line.
- Literature claims are cited as [KEY] → Sources table at the end. The search trail, including what could not be obtained, is in `sources_log.md`, and raw API responses are in `lit_raw/`.

## 0. What the four items are (from the project files)

| Item | Where defined | Definition | Stated source |
|---|---|---|---|
| 200 ms reaction time | `exo/calc_SN5.py:38` (S10 `t_react=200 ms`, "user reaction time before taking the load"). Also `:37` (S9 `t_off_lim=200 ms`, "= t_react: off before user has reacted"), which is the **T09** limit | Device torque must be "off" (≤ 0.5 N·m at the arm) within 200 ms of loss onset, chosen so that it is off *before the user reacts* | "unsourced" (`exo/SN5_Shield_RevB1.md:38`) |
| 200 ms catch | B-A15 (`exo/SN5_BenchC_rules_RevU.md:132`) | The user's catch ends the B9 drop at exactly 200 ms after fault onset (instant arrest) | "calc_SN5 S10; no human data" |
| 10° drop allowance | `exo/calc_SN5.py:39` (S11 `drop_lim=10 deg`), the **B9** limit | Allowed arm drop during a fault ramp | none given in the file |
| B-A15 human model | `exo/SN5_BenchC_rules_RevU.md:132` ("B9 human drop model: user catches at exactly 200 ms, b_h = 0, hold torque constant until the catch. **UNVERIFIED**") | Three parts: (i) catch time 200 ms, (ii) relaxed elbow damping b_h = 0, (iii) user's hold torque = G − k·T0, constant until the catch | "no human data" |

- D-2 = Option A: per-path ramps of 20 / 20 / 50 N·m/s, with STO at 150 ms on e-stop and comm loss.
- D-4 = option (b): ±5 % ramp tolerance, accepting the lost 210 ms margin (RevU §5c, `:340`, `:363`).
- B9 is the check that makes both decisions depend on B-A15.

## 1. Reproduction check (SYNTHETIC)

`safety_basis.py` re-implements the Rev I+ B9 drop model (`drop_g` in `exo/calc_SN5_benchC_rules.py`).
- Inputs: the same `calc_SN5` arm model, plus k_hi, the clamp start and the rates/STO from `benchC_rules_out.json`.
- Settings: 0.1 ms Euler, b_h = 0, k_hi = 1.586, T0 = 6.304 N·m (device), J = 0.333 kg·m², G = 10.297 N·m.

| Path, k_hi | Drop at 200 ms catch (°) | Drop at 210 ms (°) | Catch at which drop = 10° (ms) | Shipped value (RevM / RevS JSON) |
|---|---|---|---|---|
| e-stop 20, STO 150 | 8.280 | 9.834 | 211.0 | 8.280 / 9.834 / 211.05 |
| comm 20, STO 150 | 7.979 | 9.509 | 213.0 | 7.979 / 9.509 / 212.95 |
| EMG 50 | 7.635 | 9.213 | 214.6 | 7.635 / 9.213 / 214.65 |
| e-stop 21 (+5 %), STO 148 | 8.674 | 10.276 | 208.35 | RevS (b) 208.35 |
| comm 21 (+5 %), STO 142 | 8.659 | 10.290 | 208.30 | RevS (b) 208.25 |

- The model matches the shipped numbers.
- The crossing-time differences of ≤ 0.05 ms come from interpolation versus bisection; that is within one 0.1 ms step.
- Source: `safety_basis_out.json` keys `validation` and `validation_ref`.

## 2. Findings per item

### 2.1 "200 ms reaction time" (S10, and T09's "off before the user has reacted")

**What the literature says.**
- [PRU09] studied step-torque perturbations at the elbow. The abstract gives the response epochs after perturbation onset: short-latency stretch response "R1: 20–45 ms", long-latency "R2: 50–75 ms; R3: 75–105 ms", "early voluntary corrections (120–180 ms)".
- [HUG82] (abstract): with passive (unexpected) unloading of a forearm held in elbow flexion against 0.5 or 1.0 kg, biceps EMG fell "starting 50–80 ms after weight lift".
- [CK79] (abstract): electromechanical delay from EMG onset to measurable tension in the elbow flexors was 49.5 ms (eccentric), 53.9 ms (isometric) and 55.5 ms (concentric). There were 14 subjects, responding maximally to a visual stimulus from relaxed muscle.
- [LM89] (abstract, ball catching with vision): anticipatory EMG began "about 130 msec" after ball release. This was a visually cued, expected event, not an unexpected support loss.
- **No source was found that gives 200 ms as a human reaction time for this situation.** The standards (ISO 13482, ISO/TS 15066, IEC 80601-2-78) could not be read; see 2.5.

**Conditions of those sources.**
- [PRU09] (Methods, quoted verbatim from the PMC page):
  - "eight subjects", "neurologically unimpaired".
  - KINARM exoskeleton supporting the arm "in the horizontal plane", shoulder 45° and elbow 90°.
  - Background load ±1/±2/±3 N·m. Step of 1.25 or 2.5 N·m after "a random hold time of 1–4 s".
  - Subjects were instructed to "return to the displayed spatial target … quickly", with feedback on returning "within 500 ms".
  - So these were attentive, preloaded, practised subjects with no gravity load on the forearm.
- [HUG82]: seated, elbow flexed, load lifted off.

**Does our limit hold?**
- **The T09 rationale does not hold as written.** Stretch-reflex EMG starts at 20–45 ms and voluntary EMG at 120–180 ms [PRU09], so the user is already responding well before 200 ms.
- The device turns off at 150 / 150 / 169.8 ms (e-stop / comm / EMG; `T09_off_ms`, RevM table). That falls inside or after the 120–180 ms voluntary window, so user and device torque overlap.
- In the B9 model the overlap only helps: the human adds torque. But nothing has modelled an over-response, such as a flexion overshoot once the device torque is gone. Not analysed.
- **T09 = 200 ms is still a valid device requirement. It just has no human-reaction basis.** Reword it as a design requirement, not "before the user reacts".
- With the EMG-to-force delay added [CK79], voluntary force can begin at **169.5–235.5 ms** (`vol_force_onset_ms`). The model arm has then dropped 3.88–4.84° at 169.5 ms and 14.0–15.2° at 235.5 ms (`drop_at_vol_force_onset`, all paths and corners; SYNTHETIC).
  - This ignores reflex torque, which starts earlier but has no size data for this load.

### 2.2 "200 ms catch" (B-A15 part (i))

**What the literature says.**
- The closest primary data are the elbow kinematics in [PRU09] (Results, "Behavior and kinematics"). Times are "relative to perturbation onset" (Fig. 3 legend).
- Reversal times: "1 Nm BG: 193 ± 16 ms; 3 Nm BG: 170 ± 22 ms". Time of maximal excursion: "small/1.25 Nm: 178 ± 22 ms; large/2.5 Nm: 184 ± 15 ms".
- What "±" denotes for these times is **not stated**. The displacement values in the same paragraph are labelled "means ± SD".
- Maximal elbow excursion was "5.1 ± 1.1°" (1.25 N·m) and "12.2 ± 2.2°" (2.5 N·m).
- Joint reversal (velocity zero) is the end of the arrest. That is the quantity RevU row 14 names for the bench measurement ("catch time from drop onset to arrest complete").

**Conditions.** Same as 2.1. Four differences matter here:
1. **Perturbation shape.** [PRU09] used a step. Ours is a ramp: the arm-side deficit reaches 1.25 N·m only at 39.6 ms and 2.5 N·m at 79.0 ms (e-stop nominal; `t_deficit_reaches_ms`). Slow-onset loads are harder to detect: [HM83] (abstract) finds elbow detection is best between 2 and 80 °/s, and our arm moves at only 5.5 °/s at 45 ms (`milestones`).
2. **Size.** Our deficit reaches 10.0 N·m at the arm after STO, **4.0×** the largest [PRU09] step (`max_deficit_over_2p5`).
3. **Gravity and inertia.** [PRU09] was in the horizontal plane. Ours is vertical, with a payload (J = 0.333 kg·m²).
4. **Readiness.** [PRU09] subjects were instructed, preloaded and practised. A user hit by an unexpected fault is not.
- Items 1 and 4 both point toward *later* catches than [PRU09]. Their size is not quantified by any source found.
- Age: [DD06] (abstract, visual RT, n = 7,130) reports that simple RT "shows little slowing until around 50" while choice RT "slows throughout the adult age range". There are no proprioceptive or elbow data for older users.

**Does our limit hold? (SYNTHETIC; catch times from [PRU09], ± read as SD)**

| [PRU09] statistic | Catch (ms) | e-stop nom | comm nom | EMG nom | e-stop worst corner | comm worst corner |
|---|---|---|---|---|---|---|
| Reversal, 1 N·m BG, mean | 193 | 7.293° | 7.009° | 6.633° | 7.653° | 7.618° |
| … mean + 1 SD | 209 | 9.671° | 9.349° | 9.047° | **10.108°** | **10.119°** |
| … mean + 1.645 SD | 219.3 | **11.435°** | **11.089°** | **10.835°** | **11.921°** | **11.963°** |
| Reversal, 3 N·m BG, mean + 2 SD | 214 | **10.503°** | **10.169°** | 9.891° | **10.964°** | **10.990°** |
| Max excursion, 1.25 N·m, mean + 1.645 SD | 214.2 | **10.536°** | **10.201°** | 9.924° | **10.997°** | **11.024°** |
| Max excursion, 2.5 N·m, mean + 1.645 SD | 208.7 | 9.618° | 9.297° | 8.994° | **10.054°** | **10.064°** |

- Bold = above the 10° limit. The full grid is in `lit_catch`. "Worst corner" means +5 % rate at the early STO edge, the D-4 (b) corner.
- At the **mean** catch time of every [PRU09] condition (170–193 ms), all paths pass.
- 200 ms is above every mean. But it is below mean + 1 SD for the 1 N·m reversal (209 ms) and equal to mean + 1 SD for the 1.25 N·m excursion (200 ms).
- **200 ms is a typical value for attentive young adults, not a bound.**

Share of catches later than each path's 10° crossing, assuming normal catch times (an assumption; `P_catch_after_10deg_crossing`):

| Interpretation of ± | Range over the four [PRU09] statistics, all paths and corners |
|---|---|
| ± is SD | 2.1–17.0 % |
| ± is SE, so SD = SE·√8 (`if_pm_is_SE`) | 23.5–36.8 % |

**D-4 consequence.**
- RevU row 14 switches (b) → (iv) or escalates based on the **maximum over ≥ 10 trials**, against window crossings at 208.31 / 210.16 ms (0.01 ms Euler; `D4_window_ms`).
- If catch times were i.i.d. normal with the [PRU09] mean and SD (an illustration; the paper's spread is between subjects), a 10-trial maximum would exceed:
  - the (iv) crossing in 29.2–78.3 % of subjects;
  - the (b) crossing in 34.1–84.3 % (`P_max10_above`).
- So the bench T2 test is likely to escalate rather than confirm (b). **The D-2 rates and D-4 (b) are not shown safe by the literature.** They pass only when the catch is at or near the mean of an attentive cohort.

### 2.3 "10° drop allowance" (S11 / B9)

- **No source found.**
  - No paper and no readable standard clause gives an allowed arm drop on loss of assist (`sources_log.md`: two Europe PMC queries plus web search).
  - The standards were not readable (2.5).
- The only related number found is the [PRU09] maximal elbow excursion, 5.1° / 12.2° for 1.25 / 2.5 N·m steps. That describes how far attentive subjects' elbows moved in a lab task. **It is not a harm or tolerance threshold**, so it neither supports nor refutes 10°.
- **Status:** 10° is a design acceptance criterion with no human-safety basis. It should be labelled that way. What a drop actually risks (speed at arrest, end stops, cuff loads) would need its own risk-assessment argument.
- For scale (SYNTHETIC, `milestones`): at the 200 ms catch the e-stop arm is moving at 146.9 °/s (worst corner 151.6 °/s).

### 2.4 B-A15 human model as a whole

| Part | Source found | Direction of error | Verdict |
|---|---|---|---|
| (i) catch at 200 ms | [PRU09] means 170–193 ms; spread 15–22 ms, type of ± not stated (2.2) | **Not conservative.** 200 ms is at about the mean to mean + 1 SD of an attentive, step-perturbed, horizontal-plane cohort. Ramp onset and unprepared users push later | **Does not hold as a bound**; UNVERIFIED |
| (ii) b_h = 0 | No numeric source obtained. [Hayes & Hatze 1977] exists, but no abstract or numbers could be retrieved | Conservative: positive passive damping only slows the drop. The project's own sweep (b_h 0.1 and 0.5) showed no flip (`exo/SN5_Shield_RevB1.md:39`) | Holds as a conservative bound (no source needed for that direction) |
| (iii) hold torque constant until the catch | No direct source. Stretch responses start at 20–45 ms (R1) [PRU09], and the fault stretches the elbow flexors | Probably conservative for a user who is holding: reflexes add torque before 200 ms. **Not conservative** if the user is relaxed, distracted or fatigued (hold falls). RevU risk #0: a hold 0.502 N·m (arm) weaker than modelled reaches 10° (`exo/SN5_BenchC_rules_RevU.md:351`) | Unverified; direction depends on user state |
| (iv) instant arrest at the catch time | [PRU09] reversal = arrest complete, the same quantity as RevU row 14 | Consistent if the bench measures reversal (as RevU requires) | OK as defined |

### 2.5 Standards (ISO 13482, ISO/TS 15066, IEC 80601-2-78)

- **None of the three standards' clause text could be read.** ISO OBP and the ANSI/BSI preview returned 403, and the IEC preview held no text.
- So **I cannot say whether any of them gives a reaction time, stopping time or drop limit.** No clause is cited.
- What secondary or official sources say:
  - [IEC-PG]: IEC 80601-2-78:2019 covers medical robots for rehabilitation, assessment, compensation or alleviation. The page lists personal care robots under ISO 13482 as excluded.
  - [MAS23] (Introduction / literature review): exoskeletons used as physical assistant robots are "restrain-type physical assistant robots" under ISO 13482:2014. The standard's clause 5.3 covers "any power failure of the device that could lead to an unexpected shutdown".
  - [MAS23] Table 2: 6 of 63 respondents rated "unintended shutdown" severe, 20 moderate, 37 minor.
  - [BES21] ("Regulatory Background"): ISO 13482 and ISO/TS 15066 can be used for rehabilitation robots although medical robots are out of their scope.
  - [BES21]: the ISO/TS 15066 limit values come from pain-onset experiments on accidental contacts. Those are contact limits, not human response times.
  - [BES21] ("Other Hazards…"): for power failure, "Features such as a 'graceful collapse' can reduce the injury risk". No number is given.
- Project context: the team has listed ISO 13482 as the candidate standard and IEC 80601-2-78 as not applicable to healthy users (`exo-progress-log-final.md:85`, `:97`). Clause-level checking is still owed.

## 3. Conclusions

1. **All four values remain unsourced.** No primary source or readable standard gives 200 ms reaction, 200 ms catch or 10°.
2. **The 200 ms reaction-time rationale for T09 is contradicted.** Human responses begin at 20–105 ms (reflex) and 120–180 ms (voluntary EMG) [PRU09]. T09 itself can stand as a device requirement.
3. **The 200 ms catch is a central value, not a bound.**
   - B9 at the D-2 rates passes at the [PRU09] means (170–193 ms).
   - It fails once the catch is later than 208.3 ms at the D-4 worst corner, or 211.0–214.6 ms at the nominal rates (SYNTHETIC).
   - Under the RevU max-of-10 statistic, the bench test would probably exceed the (iv) crossing, triggering escalation, if real catches resemble [PRU09] (illustration under stated assumptions).
4. **No limit is changed here (analysis only).** Charlie decides (via Seren) whether to act before the bench B-A15 test. Two suggestions for that test:
   - Use the real ramp fault, unannounced, in the vertical plane with payload, and include older users.
   - Measure the hold-torque change as well as catch time.
5. The ISO 13482 / IEC 80601-2-78 / ISO/TS 15066 clause texts need to be bought or accessed before any standards claim can be made.

## Sources
| Key | Citation | Location used |
|---|---|---|
| PRU09 | Pruszynski JA, Kurtzer I, Lillicrap TP, Scott SH (2009). Temporal evolution of "automatic gain-scaling". J Neurophysiol 102(2):992–1003. doi:10.1152/jn.00085.2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC2724331/ | Abstract (epochs). Methods: Subjects, Apparatus, Protocol. Results: "Behavior and kinematics" ¶1–2 (reversal and excursion times, excursion degrees). Fig. 3 legend (time reference). No page numbers available (PMC HTML) |
| HUG82 | Hugon M, Massion J, Wiesendanger M (1982). Anticipatory postural changes induced by active unloading and comparison with passive unloading in man. Pflügers Arch 393:292–296. doi:10.1007/BF00581412 | Abstract only |
| CK79 | Cavanagh PR, Komi PV (1979). Electromechanical delay in human skeletal muscle under concentric and eccentric contractions. Eur J Appl Physiol 42:159–163. doi:10.1007/BF00431022 | Abstract only |
| LM89 | Lacquaniti F, Maioli C (1989). The role of preparation in tuning anticipatory and reflex responses during catching. J Neurosci 9(1):134–148. doi:10.1523/JNEUROSCI.09-01-00134.1989 | Abstract only |
| HM83 | Hall LA, McCloskey DI (1983). Detections of movements imposed on finger, elbow and shoulder joints. J Physiol 335:519–533. doi:10.1113/jphysiol.1983.sp014548 | Abstract only (velocity range; the elbow threshold in degrees was not in the abstract) |
| DD06 | Der G, Deary IJ (2006). Age and sex differences in reaction time in adulthood. Psychol Aging 21:62–73. doi:10.1037/0882-7974.21.1.62 | Abstract only |
| MAS23 | Massardi S, Pinto-Fernandez D, Babič J, et al. (2023). Relevance of hazards in exoskeleton applications: a survey-based enquiry. J NeuroEng Rehabil 20:68. doi:10.1186/s12984-023-01191-y | Introduction / literature review (ISO 13482 clause list); Results, Table 2 |
| BES21 | Bessler J, Prange-Lasonder GB, Schaake L, et al. (2021). Safety assessment of rehabilitation robots: a review identifying safety skills and current knowledge gaps. Front Robot AI 8:602878. doi:10.3389/frobt.2021.602878 | Sections "Regulatory Background", "State of the Art for Ensuring Safety of Collaborative Robots", "Other Hazards Arising From Usage of Rehabilitation Robotics" |
| IEC-PG | IEC webstore, IEC 80601-2-78:2019 publication page. https://webstore.iec.ch/publication/33594 | Scope and exclusions summary (no clause text) |

Not obtained (no claims made): ISO 13482:2014, ISO/TS 15066:2016 and IEC 80601-2-78:2019 clause texts; numbers from Hayes & Hatze 1977 (doi:10.1007/BF00430956); any source for a 10° drop allowance. See `sources_log.md`.
