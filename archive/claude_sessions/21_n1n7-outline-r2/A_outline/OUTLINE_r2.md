# N1/N7 OFFLINE outline r2: onset-lead go/no-go first, cross-day drift later (EMG elbow exo, force assist only)

Session 21, 2026-12-10. Revises session 20's `A_outline/OUTLINE.md` against the Critique Panel (04:50) and Fact Checker round 1 (`/workspace/fc_check/n1n7_outline_r1/N1N7_outline_r1_verdict.md`). Every numbered fix is mapped in `../CHANGES.md`. Offline plan only: nobody is tested, nothing is downloaded, no sizing, no torque/drive/arm modelling, no device work, no git.

**Tags.** **[can write now]** = drafting, code or SYNTHETIC sim with no device, people or new data. **[needs device / ethics / dataset]** = needs the built exo, an approved human protocol, or recorded data.

**Citations.** [P#] = item # in `/workspace/n1n7_precedents/pubmed_abstracts.txt` (abstracts only). Rainoldi, Waris, Vidovic, Kyranou, Lenzi and Lobo-Prat carry "abstract only" (Researchy `REV2_corrections.md` row 32). **[NEW, UNVERIFIED]** = outside that folder. **ASSUMPTION** = planning choice with no source. Code facts cite `/workspace/main_ref/src/emg_onset_lead/<file>` (read-only).

**Numbers.** Every simulated number is **SYNTHETIC** (design SDs subject/session/trial 8/6/10 ms from `stats.py`; no recorded data). Sources are marked:
- **[ours §N]** = `scripts/r2_check.py` → `results/r2_out.txt` section N (fixed seeds, `SeedSequence(2112102026).spawn`; realised SDs 7.98/5.99 vs design 8/6, subject–session corr +0.003, §0).
- **[FC §N]** = FC's `fc_outline_check.py` → `fc_out.txt` section N.
- **[row12]** = `/workspace/sv-followups/docs/row12_power_sim.md` (fixed seeds, 250 studies/cell, 16×3×10).

**Protected values, unchanged:** 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16×3 PLANNED_SHAPE. No new numeric threshold is set; every open one is a **decision for Charlie** (§8). "74.67 ms" below is just 68.67 + the protected 6 ms margin, the true lead the project's power figures use [row12].

**Dead ends checked (`/workspace/exo-failures.md`) and kept out:** ML-ramp onset estimator; rise-time bias correction; the 50–140 ms lead target; relying on the template-fitted IMU detector without recorded motion of known onset; Meta datasets; figshare downloads; torque/arm-model desk work (see §8 item 9).

---

## 0. Scope and claim [can write now]
- **Claim, in two stages:**
  - **Stage 1 (go/no-go):** in a single session, the causal EMG onset leads the kinematic onset by more than the protected 68.67 ms gate, under a lead definition Charlie picks (§5a).
  - **Stage 2 (later, separate study):** that lead stays stable across days, re-donning, fatigue and sweat.
- **Out of scope:** torque sizing, actuator choice, torque/drive/arm modelling, safety-limit work, position control, pattern recognition/ML decoders.
- **Precedents for proportional-EMG elbow assist:**
  - Lenzi 2012: users adapted almost at once; effort fell, accuracy held [P1, abstract only].
  - Lobo-Prat 2016: active elbow support, discrete position-tracking task [P5, abstract only].
  - Bhat 2026 [P13] is **not** a low-calibration assist precedent: it is an **offline, per-participant trained neural-network torque regression** (abstract: 35% / 16% of models reached R² > 0.5 / > 0.7). Cited only as context for per-user model training.
- **Prerequisite before any assist block (FC omission):** the device-safety work (B9, 10 N·m cap) must be signed off separately. This outline does not touch it. [needs device / ethics / dataset]

## 1. Study structure
### 1a. Stage 1: single-session go/no-go on the lead [can write now] (running it: [needs device / ethics / dataset])
- **Why first:** if the lead does not clear the gate in one session, the multi-day study adds nothing (COMPARISON pt 2, accepted). Stage 2 is planned only after a GO.
- **Test (proposal, ASSUMPTION):** one session per subject; subject-mean lead; one-sided 95% t lower bound > 68.67 ms (same t-on-subject-means logic as `LeadStats.summarize`, applied to one session). 10% miss cap applies.
- **Power and false-stop rate, true lead 74.67 ms, SYNTHETIC [ours §3]** (FC got 0.70 at n=16, T=10 [FC §3]):

  | Subjects n | Trials/session T | P(GO) | False stop | False GO at true 68.67 |
  |---|---|---|---|---|
  | 16 | 10 | 0.700 | 0.300 | 0.053 |
  | 16 | 40 | 0.731 | 0.269 | 0.053 |
  | 24 | 10 | 0.853 | 0.147 | 0.046 |
  | 24 | 20 | 0.871 | 0.129 | 0.053 |
  | 32 | 10 | 0.937 | 0.063 | 0.049 |
  | 32 | 20 | 0.949 | 0.051 | 0.044 |

  More trials barely help (16×10 → 16×40: 0.70 → 0.73) because subject (8 ms) and session (6 ms) SD dominate. Power ≥ 0.8 needs ≥ 24 subjects at these SDs.
- **Conflict with the protected shape:** `LeadStats.summarize` passes only the 16×3 PLANNED_SHAPE; it returns `passed = False` for 16×1 and 16×5 even at a ~120 ms lead [FC §3c; `stats.py` `shape_ok`]. So a single-session go/no-go cannot use the existing gate as coded, and n = 24/32 is not the protected shape. Options for Charlie (§8 item 2):
  - **(i)** Stage 1 = session 1 of the protected 16×3 run, screened with the per-session test above at n = 16 (power 0.70, false stop 0.30), then sessions 2–3 complete the protected gate (16×3×10 power 0.836 at 10 ms rise, 0.668 at 20 ms [row12]).
  - **(ii)** Same, but session 1 can only stop for **futility** (one-sided 95% *upper* bound < 68.67): P(stop) = 0.000 at true 74.67, 0.048 at 68.67, 0.516 at 64.00, 0.938 at 60.00 (n = 16, T = 10) [ours §3b]. GO/NO-GO is then the protected 16×3 gate.
  - **(iii)** A separate, larger screening cohort (n = 24 → 0.85; n = 32 → 0.94), outside the protected gate.
- **These powers assume the 10 ms-rise / step-task best case** (§4); slow onsets cut power sharply [row12].

### 1b. Stage 2: cross-day drift study (later, only after a GO) [can write now] (running it: [needs device / ethics / dataset])
- **Design:** ≥5 sessions over ≥2 weeks. Example days 1, 3, 5, 8, 15 (optional 22) (ASSUMPTION). **Consecutive gaps are 2, 2, 3, 7 days** (+7 with day 22); from session 1: 2, 4, 7, 14 days [FC §1]. Unequal gaps let lead drift be regressed on elapsed days (cf. Waris 2018, who used all pairs of 7 consecutive days [P17, abstract only]).
- **Precedents for multi-day spacing:** Akataki 1999, 8 sessions over 3 weeks, 2-day rests; EMG amplitude CV ~10% within vs ~25% between days, between-day ICC ~0.80 [P12] (isometric amplitude, not onset timing); Vidovic 2016, 5 days offline / 3 online [P6, abstract only]; Ison 2016, multi-day learning without recalibration [P19]; Russell 2024, day-to-day fatigue variability and a possible learning effect at 1 week [P9].
- **Same time of day, same operator; log room temperature and humidity** (ASSUMPTION: they drive sweat).
- **Sample size for Stage 2 is set by H2 power (§5c), not by Stage 1.**

### 1c. Block order within a session (fix for the fixed-order confound) [can write now]
- r1 fixed the order (re-don after assist; fatigue always last), so re-don and fatigue were confounded with time-in-session and prior blocks [FC row 18].
- **r2 order (ASSUMPTION):**
  1. Don + placement check, rest baseline.
  2. **Counterbalanced core** (Latin square across subjects and sessions): transparent, assist, re-don-then-fresh. Each block includes the rest windows for FAR (§5b) and the slow/self-paced trials (§4).
  3. **Fresh reference block** (short, transparent) immediately before the end blocks: separates time-in-session from fatigue.
  4. **Sweat block** then **fatigue block, always last.** Fatigue cannot be counterbalanced within a session because recovery is uncertain: 5 min rest may not suffice after 50–70% MVC (Rainoldi 1999 [P21, abstract only]).
- **Stated limit:** fatigue (and sweat, which precedes it) remain confounded with time-in-session. The model adds a trial-index / time-in-session covariate and the fresh-reference contrast, but this reduces the confound; it does not remove it. A clean separation would need fatigue on separate visits (option for Charlie, §8 item 6).
- **Avoid eccentric/damaging exercise:** Guilhem 2013, eccentric elbow-flexor exercise cut max isometric torque about −31% to −33% and reduced EMG over following days [P10].
- **Participants:** number and inclusion depend on ethics approval; no one is tested before that. [needs device / ethics / dataset]

## 2. Electrode placement and re-donning
- **Placement standard:** SENIAM for biceps (and triceps if used); Hermens et al. 2000, *J Electromyogr Kinesiol* 10, doi 10.1016/S1050-6411(00)00027-4 **[NEW, UNVERIFIED]**. Only a table of contents was read (REV2 row 13): Ag/AgCl, 20 mm IED and parallel-to-fibres orientation are **UNVERIFIED**; do not fix them in the SOP until the text is read. [needs device / ethics / dataset] (source access)
- **Marker outline (ASSUMPTION):** session 1 trace outline + centre cross, photo with ruler, landmark distances [can write now]; each later session re-trace, place inside outline, photo, log offset in mm [needs device / ethics / dataset]; same logged skin prep each time [can write now].
- **Within-session re-don block:** doff/re-don twice, no recalibration beyond the per-trial baseline below. Hwang 2017: donning/doffing still hurt online control, and the ~1 cm shift was not well associated with the loss [P2], so log the offset but do not assume it predicts the lead change.
- **Why placement matters:** displacement is a named drift cause (Kyranou 2018 [P3, abstract only]); inter-day placement effects in HD gesture work (Qiu 2025 [P8], analogy only).
- **Excluded precedents:** Sommer et al., EMBC 2018 (doi 10.1109/EMBC.2018.8512512) **[NEW, UNVERIFIED]**: day-1→day-2 failure claim not in the abstract, not relied on. MyoPro (doi 10.1016/j.arrct.2023.100279) **[NEW, UNVERIFIED]**: stroke, 18 analysed, no EMG analysis; not a re-donning or drift precedent.
- **Calibration rule (corrected, from `detect.py`):**
  - The **1.0 s baseline (`baseline_s`) is re-estimated at the start of every trial**, not once per don.
  - **12 is `rest_ratio`**, a rest-validity check (`BaselineRest.at_rest`: the trial is rejected if the baseline window already contains movement). It is not the onset threshold.
  - **The onset threshold is baseline mean + k·SD held 30 ms, with k = 6 for EMG (`EmgParams.k`) and k = 5 for IMU (`ImuParams.k`).**
  - No other per-session or per-day calibration (no gain or k retuning). Vidovic 2016: adapting with a <1 min calibration set kept accuracy up across days (>92% vs 75% without) [P6, abstract only]; recalibrating each day would hide drift (our inference, not the paper's).
  - Per-trial renormalisation does **not** remove drift in burst shape: detector bias moves with rise time and SNR (+10.41 ms at 10 ms rise, −10.75 ms at SNR 3, synthetic; exo-failures.md). So Stage 2 is still needed.

## 3. Fatigue and sweat blocks (Stage 2)
- **Sweat block:** tracking task after an approved warm-up/warm-room step (method TBD by ethics; ASSUMPTION); skin impedance before/after if hardware allows. Vidovic 2016 names sweating as a covariate-shift cause [P6, abstract only]. [needs device / ethics / dataset]
- **Fatigue block:** repeat until a rated-fatigue stop or a fixed trial count (stop rule needs ethics). Fatigue markers: MNF and conduction velocity decrement (Rainoldi 1999 repeatability [P21, abstract only]); fatigue-related EMG RMS increase (Russell 2024 [P9]). Kyranou 2018 lists fatigue as a drift cause [P3, abstract only]. [needs device / ethics / dataset]
- **Analysis:** report lead separately for fresh, fresh-reference, sweat and fatigued blocks; never pool (failures log: no blended ranges). [can write now]
- **Fatigue vs learning:** block × session terms **plus** a time-in-session covariate and the fresh-reference contrast (§1c). The limit in §1c applies. [can write now]

## 4. Task: 1-D elbow reach/tracking with assist
- **Task:** single-DoF elbow flexion/extension to on-screen targets; exo adds protected proportional-EMG assist. Precedents: Lobo-Prat 2016 [P5, abstract only]; Hwang 2017 [P2] and Shehata 2017 [P18] (target acquisition). Missiroli et al. 2020 (doi 10.3389/frobt.2020.595844) **[NEW, UNVERIFIED]** is a weighted lifting task, not a reach/tracking precedent. [can write now]
- **The step task flatters the detector.** Fixed-seed power at true lead 74.67 ms (16×3×10) is **0.836 at 10 ms rise vs 0.668 / 0.400 / 0.236 / 0.012 at 20 / 30 / 40 / 80 ms** [row12]. Mean lead error goes from −0.25 to −7.96 ms over that range [row12]. Cued step trials give sharp reaction-time bursts, the best case.
- **Conditions (counterbalanced, §1c):**
  - **Cued step trials** after a random hold (ASSUMPTION): clear rest-to-move onset; the rest window feeds the per-trial baseline. [can write now]
  - **NEW: slow-onset / self-paced trials.** (a) Self-paced: the participant starts when they choose within a window, no go-cue. (b) Slow-onset: follow a slow smooth target ramp from rest. These produce slower EMG rise times. [can write now] (running: [needs device / ethics / dataset])
  - **Transparent baseline** (exo follows; no assist value set here) and **assist** (existing controller, no gain retuning across days). [needs device / ethics / dataset]
  - **Catch trials** in assist blocks (assist withheld), sized in §5e.
- **Reporting:** lead and gate result **per condition** (step vs self-paced vs slow-onset); never pooled into one number. Which condition the go/no-go is judged on (step only, slow only, or all) is **Charlie's decision** (§8 item 3). If only step trials pass, the result is stated as a best case.
- **Trial counts:** set by §1a/§5 sims, not by Bellumori 2011 (ICC > 0.7 at > 50 pulses, 0.8–0.92 at 100–125; RFD-SF, analogy only [P11]).
- **Learning check:** fit performance vs session and trial number (Lenzi 2012 [P1, abstract only]; Ison 2016 [P19]). [can write now]

## 5. Metrics
### 5a. Onset lead (primary): two candidate definitions; Charlie picks [can write now]
- **Lead = t_onset(kinematic) − t_onset(EMG)** per trial (ms; positive = EMG first). Both onsets from the same causal chain the device runs live (protected 2000/150 Hz defaults, 30 ms hold); offline zero-phase filtering only as a labelled secondary.
- **The EMG timestamp is not yet defined. Both candidates are written out; this outline does not pick one.**

  | | **Def A: back-dated onset (offline analysis)** | **Def B: hold-confirmed (real-time gate)** |
  |---|---|---|
  | EMG time used | `OnsetResult.onset_s`: `RampOnset` change-point estimate on the band-passed signal, computed after a `refine_s` = 0.1 s wait, back-dated to the burst start (`detect.py`) | `OnsetResult.trigger_s`: the time the 30 ms threshold hold is met, i.e. the earliest a live controller knows a burst is underway (`detect.py`) |
  | What it answers | When the burst physiologically starts | When the device can act on it |
  | Code path | `latency.py` proportional mode (shipped): required lead = 68.67 ms (18.67 IMU path + 50 ms t_win/2); confirmation delay ignored | `latency.py` `triggered=True`: required = 68.67 + measured confirmation delay (`trigger_s` − back-dated `onset_s`) |
  | True lead needed to clear 68.67 ms | 68.67 (74.67 with the 6 ms margin) | **98.67 ms** (+30 ms hold), or **126.91 ms** if the 8 Hz 2nd-order envelope group delay (28.24 ms at 0.5 Hz) is also counted [FC §4; ours §1]. With the 6 ms margin: 104.67 / 132.91 [ours §1] |
  | At a true lead of 74.67 ms | Usable 74.67 | Usable 44.67 (−hold) or 16.43 (−hold −envelope delay) [FC §4; ours §1] |

  - Def B figures assume the kinematic side is the back-dated IMU onset and the whole confirmation delay is hold (+ envelope delay). In code the confirmation delay is *measured* per trial, so real values may differ. ASSUMPTION.
  - FC's 98.67 / 126.91 ms are the two hold-confirmed variants; they bracket Def B.
  - **Decision for Charlie (§8 item 1):** Def A or Def B, and which is used for the go/no-go. Def A is what the shipped proportional gate uses; Def B is binding for any triggered architecture (OPINION_r2 Idea 3).
- **Replay check:** offline replay of logged raw streams through the causal chain must reproduce the live onsets sample for sample (`detect.py`: causal `sosfilt` with carried state; results do not depend on chunking). [can write now] (code) / [needs device / ethics / dataset] (logs)
- **IMU baseline bias unresolved:** template-fitted IMU detector −49 to +271 ms on out-of-family motion (PR #2 r2, failures log). Record a reference onset (encoder or mocap) and report lead against both encoder and IMU. [needs device / ethics / dataset]
- **Misses:** no onset or out-of-window = miss; protected 10% miss cap. **Gate-boundary false passes** (true lead 68.67) are always checked, not just power (failures log). [can write now]

### 5b. False-alarm rate (NEW) and comparison at matched FAR [can write now] (data: [needs device / ethics / dataset])
- **Why:** k trades false onsets against detection (`detect.py`: k = 5 gave ~2/1000 baseline false alarms on synthetic EMG noise, hence k = 6; the `short_burst_peak` comment records 0.016/h → 0.008/h false onsets at 1.5× → 1.6×, synthetic). A lead can come from threshold settings rather than physiology [FC row 28].
- **Metric:** for **each** detector (EMG, IMU, and the encoder reference), false onsets per minute in (a) rest windows (random pre-trial holds and a dedicated rest period) and (b) non-target arm motion (e.g. a scripted non-elbow movement; ASSUMPTION), each per session and condition.
- **Matched-FAR comparison (secondary analysis only):** replay logged streams offline through the causal chain while sweeping each detector's k; plot paired lead (EMG − IMU, same trial) against FAR; report the lead at matched FAR. The deployed k = 6 / 5 and all protected values are unchanged; the sweep is analysis, not a retune.
- **Primary report** still uses the deployed k, with FAR shown next to it.

### 5c. What counts as "holding" (thresholds are Charlie's; no new values set)
- **H1 (lead clears the gate). Replaces r1's "every session passes".** r1's rule cannot pass as coded (shape check, §1a) and is badly underpowered even on a per-session bound. Candidate tests, all at true lead 74.67 ms, K = 5 sessions, T = 10, shared subject effects, SYNTHETIC [ours §2; FC §3 agrees: 0.40 / 0.81]:

  | Test | n = 16 | n = 32 | False pass at true 68.67 (n = 16 / 32) |
  |---|---|---|---|
  | r1 rule: every one of 5 sessions passes a per-session t bound | P(all 5) = 0.404 | 0.801 | 0.002 / 0.004 (all 5) |
  | **H1-S per-session estimate:** each session's subject-mean bound, reported per session (power per session) | 0.708 | 0.935 | 0.051 / 0.052 (per session) |
  | **H1-P pooled estimate:** one t bound on subject means across all 5 sessions | 0.854 | 0.986 | 0.052 / 0.052 |
  | Protected 16×3 gate (`LeadStats`, 16×3×10) | 0.836 (10 ms rise), 0.668 (20 ms) [row12] | not the protected shape | 0.048 / 0.024 [row12] |

  - **Hold-confirmed lead (Def B):** at true lead 74.67 measured hold-confirmed (usable 44.67 or 16.43 ms), every H1 variant has power 0.000 at n = 16 and 32 [ours §2]. At true leads 104.67 / 132.91 the powers return to the Def A values (n = 16: P(all 5) 0.401 / 0.401, pooled 0.846 / 0.850) [ours §2], i.e. Def B needs about 30–58 ms more true lead for the same power.
  - **Note:** the existing `LeadStats` gate only passes the 16×3 shape (`stats.py` `shape_ok`; FC §3c), so H1-S and H1-P need either a new analysis function or a `planned=` argument (code exists as a parameter; using it is a deviation from PLANNED_SHAPE and is Charlie's call, §8 item 2).
  - **Recommendation (not a decision):** H1-P as the Stage 2 lead test, with H1-S reported per session for transparency; misses ≤ 10% per session regardless.
- **H2 (no meaningful drift). Units fixed.**
  - r1 compared a slope (ms/day) with E (ms); as written it passed 100% even at 0.5 ms/day = 7 ms over 14 d [FC §6].
  - **r2:** bound the **drift over the study span**: the 90% CI of (population mean slope × 14 d) must lie inside ±E ms. Equivalently, the slope CI inside ±E/14 ms/day (= ±0.429 ms/day if E = 6) [ours §4]. Plus: each session-vs-session-1 change, 90% CI inside ±E (TOST, α = 0.05).
  - **Level: population** (mean across subjects). Per-subject equivalence is not feasible at these SDs: per-subject session-change SD is 9.59 ms, P(|change| < 6) = 0.47 per session [FC §6]; per-subject |slope × span| < 6 in only ~51% of subjects even at zero drift [ours §4]. Per-subject slopes are reported descriptively only.
  - **Power (SYNTHETIC, E = 6 used only as a placeholder) [ours §4]:**

    | True drift | n = 16: span CI / changes / both | n = 32: span CI / changes / both |
    |---|---|---|
    | 0 ms/day | 0.679 / 0.140 / 0.131 | 0.973 / 0.786 / 0.783 |
    | 0.25 ms/day (3.5 ms/14 d) | 0.272 / 0.060 / 0.051 | 0.472 / 0.355 / 0.316 |
    | 0.50 ms/day (7.0 ms/14 d) | 0.021 / 0.005 / 0.004 | 0.010 / 0.011 / 0.005 |

    FC: P(H2) at zero drift 0.12 (n = 16), 0.79 (n = 32) [FC §6]. H2 at n = 16 is underpowered; Stage 2 needs ~32 subjects at these SDs if E = 6.
  - **E stays Charlie's decision** (§8 item 4). The 6 ms margin is only one candidate.
- **H3:** H1 and H2 within re-don, sweat, fatigue and each task condition (§4), each judged separately; report failures by block. [can write now]
- **Bias traceability:** per-trial data and a written definition before any correction is considered (failures log, ±11 ms lesson). [can write now]

### 5d. Stability model (Stage 2) [can write now]
- Per-trial mixed model: lead ~ condition × block + time_in_session + (1 | subject) + (1 | subject:session) + (1 | subject:session:don). Report variance parts, ICC across sessions (design ICC 8²/(8²+6²) = 0.64 [FC row 3]), drift over the span with 95% CI, and change from session 1.
- **Known weakness:** with 3 dons per session the don component is weakly identified; one synthetic fit (16×5×3×10) did not converge and gave don SD 1.85 vs design 3 [FC §7]. The §7 sim must check convergence and recovery before this model is relied on.
- **Seeds:** `SeedSequence.spawn`; check realised variance parts against the design in every sim (failures log, seed-list bug).

### 5e. Catch trials (assist-induced adaptation) [can write now] (running: [needs device / ethics / dataset])
- r1 had none; COMPARISON proposed 10–20% of step trials. At 10 step trials per block that is **1–2 catch trials**, giving an early-vs-late minimum detectable difference (80% power, α = 0.05, trial SD 10 ms) of **28–40 ms per subject and 7–10 ms pooled at n = 16** [FC §8; ours §5], wider than the 6 ms margin.
- **Sizing (SYNTHETIC, trial noise only, so optimistic) [ours §5]:**

  | Catch trials per half-session per subject | MDD per subject | Pooled n = 16 | Pooled n = 32 |
  |---|---|---|---|
  | 4 | 19.8 ms | 5.0 ms | 3.5 ms |
  | 8 | 14.0 ms | 3.5 ms | 2.5 ms |
  | 16 | 9.9 ms | 2.5 ms | 1.8 ms |

- **Proposal (ASSUMPTION):** ≥ 8 catch trials per half-session per subject (e.g. 2 assist blocks × 40 step trials × 20% catch = 16 per session, 8 per half), analysed **pooled across subjects**; per-subject adaptation is not claimed. Catch-trial term added to the §5d model. Exact rate and block length: Charlie (§8 item 5).

### 5f. Secondary metrics
- Tracking performance, transparent vs assist (RMS angle error, time to target, overshoot, path efficiency; Hwang 2017 used 7 online metrics [P2]). [can write now]
- Effort: biceps RMS/ARV normalised to session MVC (Lenzi 2012 [P1, abstract only]); MVC trials need ethics. [needs device / ethics / dataset]
- EMG amplitude repeatability (ICC, CV) vs Akataki 1999 [P12] and Rainoldi 1999 [P21, abstract only]. [can write now]
- Transparent-mode residual interaction force (logged only, no sizing); user ratings (Lobo-Prat 2016 [P5, abstract only]; Vidovic 2016 [P6, abstract only]). [needs device / ethics / dataset]

## 6. Data and logging
- **Log:** raw EMG; raw IMU/encoder; live onsets with **both** `onset_s` and `trigger_s` (so Def A and Def B can both be computed); detector FAR events; assist command; condition, block, don, session, catch-trial flag, time-in-session; placement photos; room conditions. One time base. [can write now] (schema) / [needs device / ethics / dataset] (data)
- **No external datasets** (no ULTRA-MoCap, figshare or non-commercial data). Only our own recordings settle the IMU onset bias. [can write now]
- **Sources Researchy looked at (nothing drawn from them; no downloads):** Mendeley kg8zc294sh (Croskery, Chan & Graham; CC BY 4.0); **Suguru55 GitHub repo (Apache-2.0 per Researchy README): licence NEEDS DECISION** (Charlie has not cleared it for use). [can write now]
- **Public elbow sets (cite only, NO downloads):** Zenodo 11209324 (17 subjects, EMG + angle + torque tracking, CC BY-SA 4.0, **licence NEEDS DECISION**) and Zenodo 7946782 (10 subjects, sEMG + IMU elbow angle, CC BY 4.0, FIT) **[NEW, UNVERIFIED]**. Session count is not stated in either record (REV2 row 30), so neither is assumed to support the cross-day test. At most, a later replay-harness dry run if Charlie approves. [needs device / ethics / dataset]

## 7. Offline work that can start now (SYNTHETIC only)
- **Already run for this revision** (`scripts/r2_check.py` → `results/r2_out.txt`, fixed seeds): lead-definition arithmetic (§1), H1 alternatives incl. P(all sessions pass) with shared subject effects at true 74.67 and at the hold-confirmed leads (§2), go/no-go power and futility option (§3, §3b), H2 with span-bounded drift (§4), catch-trial MDD (§5). Key results, all SYNTHETIC:
  - P(all 5 sessions pass) at true 74.67 ms, shared subject effects: **0.404 (n = 16), 0.801 (n = 32)** [ours §2]; FC 0.40 / 0.81 [FC §3]. Under independence it would be 0.17 at n = 16 [FC §3].
  - Hold-confirmed (Def B) at true 74.67: **0.000** at n = 16 and 32; at true 104.67 / 132.91: 0.401 / 0.401 (n = 16), 0.804 / 0.803 (n = 32) [ours §2].
  - Protected 16×3×10 gate: **0.836 / 0.668** at 10 / 20 ms rise (fixed-seed [row12]; replaces the pre-fix 0.65 / 0.47 from PR #4 r3, 40 studies/cell).
- **Still to do [can write now]:**
  - Mixed-model + equivalence pipeline for §5c–5d, with convergence and variance-recovery checks.
  - Slow-onset sim: add self-paced/slow-ramp bursts (rise 30–80 ms and exponential shapes) to the generator, report power and boundary false pass per condition. No ramp-model or rise-correction method (dead ends).
  - FAR sim: rest and non-target-motion segments with IMU noise and bias drift; k sweep; lead vs FAR (§5b).
  - Causal replay harness (§5a), outputting `onset_s` and `trigger_s`.
  - Paperwork drafts: ethics protocol (consent, fatigue/sweat stop rules, skin markers), marker-outline SOP. [can write now] (drafting) / [needs device / ethics / dataset] (approval)

## 8. Open decisions for Charlie
1. **Lead timestamp:** Def A (back-dated `onset_s`, offline/proportional gate) or Def B (hold-confirmed `trigger_s`, real-time/triggered gate; needs ~98.67–126.91 ms true lead). Not picked here.
2. **Go/no-go form and size:** option (i) per-session screen at n = 16 (power 0.70), (ii) futility-only stop + protected 16×3 gate, or (iii) separate n = 24/32 cohort; and whether H1-S/H1-P may run outside the 16×3 shape.
3. **Which task condition the go/no-go is judged on** (step, self-paced, slow-onset, or all).
4. **E for H2** (6 ms margin is one candidate), at the population level over the 14-day span; and Stage 2 sample size (~32 at these SDs).
5. Catch-trial rate and block length (§5e).
6. Fatigue/sweat: accept the stated time-in-session confound, or move fatigue to separate visits (§1c); induction methods and stop rules (ethics).
7. Reference onset sensor (encoder vs mocap) for the IMU bias.
8. SENIAM text check (Ag/AgCl, 20 mm IED, orientation); licences: Suguru55 (NEEDS DECISION), Zenodo 11209324 (NEEDS DECISION); whether either Zenodo set may ever be downloaded (not under this task).
9. **Parked question (from OPINION_r2, not a task):** is lead in ms the right figure of merit, or should benefit be judged in assist delivered? Any answer needs torque work, which is outside these limits.
