# N1/N7 OFFLINE outline: long-term benchmark + onset evaluation, EMG elbow exo (force assist only)

Session 20A, written 2026-12-10; revised in round 2 the same day (see the last section). This is an offline plan only. Nobody is tested, no dataset is downloaded, and there is no sizing, torque or actuator work.

**Tags.** Every item is tagged **[can write now]** (it can be drafted, coded or simulated as SYNTHETIC with no device, people or new data) or **[needs device / ethics / dataset]** (it needs the built exo, an approved human protocol, or recorded data).

**Citations.** [P#] means item # in `/workspace/n1n7_precedents/pubmed_abstracts.txt`. Only the abstracts were available, so every [P#] claim rests on the abstract alone and goes no further than it. Following the Fact Checker's round-1 verdict, the sources FC itself read only as an abstract (Rainoldi, Waris, Vidovic, Kyranou, Lenzi, Lobo-Prat) are also marked "abstract only" at each citation. Anything outside that folder is tagged **[NEW, UNVERIFIED]**, even when FC has checked its metadata. **ASSUMPTION** marks a planning choice that has no source.

**Protected values.** These are reused unchanged from COMMON_RULES: the 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, the 2000/150 Hz defaults and the 16x3 PLANNED_SHAPE. The outline gives no new numeric thresholds. Every open threshold is listed as a decision for Charlie.

**Dead ends I checked (`/workspace/exo-failures.md`) and kept out of this plan:**
- ML-ramp onset estimator
- rise-time bias correction
- the 50–140 ms lead target
- relying on the template-fitted IMU detector without recorded motion that has a known onset
- Meta datasets
- figshare downloads

---

## 0. Scope and claim being tested [can write now]
- **Claim:** EMG onset leads the joint-angle/IMU onset. The lead is measured with the live causal filters, and it stays stable across days, donning cycles, fatigue and sweat on a force-assist elbow exo. [can write now]
- **Out of scope:** torque sizing, actuator choice, safety-limit work, position control, and any pattern recognition or ML decoder. [can write now]
- **Precedents for proportional-EMG elbow assist without heavy calibration:**
  - Lenzi 2012: users adapted almost at once and kept accuracy while effort went down [P1, abstract only]
  - Bhat 2026: proportional controller [P13]
  - Lobo-Prat 2016: active elbow support with a discrete position-tracking task [P5, abstract only]

  [can write now]

## 1. Session schedule (≥5 sessions over ≥2 weeks)
- **Design:** at least 5 sessions over at least 2 weeks. Example spacing is days 1, 3, 5, 8, 15, with an optional day 22 (ASSUMPTION; the spacing is a proposal). [can write now]
- **Precedents for multi-day spacing:**
  - Akataki 1999: 8 sessions over 3 weeks, 2-day rests; between-day EMG CV about 25% vs within-day about 10%; between-day ICC about 0.80 [P12]
  - Vidovic 2016: 5 days offline, 3 days online [P6, abstract only]
  - Waris 2018: 7 days; between-day classification error of hand motions grows with the gap in days [P17, abstract only]
  - Ison 2016: multi-day learning without recalibration [P19]
  - Russell 2024: day-to-day fatigue variability, with a learning effect 1 week later [P9]

  [can write now]
- **Unequal gaps on purpose:** gaps of 1, 2, 3 and 7 days let lead drift be regressed on the gap (Δdays), following Waris 2018 [P17, abstract only]. [can write now]
- **Same time of day and the same operator at every session.** Log room temperature and humidity (ASSUMPTION: these drive sweat). [can write now]
- **Fixed order within a session** (ASSUMPTION):
  1. Don electrodes and run the placement check
  2. Rest baseline
  3. Transparent block
  4. Assist block
  5. Re-don block (§2)
  6. Sweat block
  7. Fatigue block (always last)

  Fatigue goes last because Rainoldi 1999 found 5 min rest may not be enough after a 50–70% MVC contraction [P21, abstract only]. [can write now]
- **Avoid eccentric or damaging exercise.** Guilhem 2013 showed that eccentric elbow-flexor exercise lowers maximal isometric torque (about −31% to −33%) and EMG over the following days [P10]. That would confound later sessions. [can write now]
- **Participants:** how many, and the inclusion rules, depend on ethics approval. No one is tested before that. [needs device / ethics / dataset]

## 2. Electrode placement and re-donning protocol
- **Placement standard:** SENIAM placement for the biceps brachii (and triceps, if used). The SENIAM recommendations (Hermens et al. 2000, *J Electromyogr Kinesiol*) are **[NEW, UNVERIFIED]**: they are not in the precedents folder, and the exact SENIAM site text has to be checked before use. [can write now]
- **SENIAM specifics are UNVERIFIED:** Ag/AgCl electrodes, 20 mm inter-electrode distance, and orientation parallel to the fibres. FC found the cited SENIAM PDF is only a table of contents. It names skin preparation, posture, location, placement/fixation and connection testing, but none of these specifics. Do not fix them in the SOP until the SENIAM recommendation pages or the Hermens 2000 full text are read. [needs device / ethics / dataset] (source access)
- **Marker outline** (ASSUMPTION; the protocol design is unsourced):
  1. **Session 1:** after SENIAM landmarking, trace each electrode outline and its centre cross with a skin-safe marker. Photograph it with a ruler in frame. Record the landmark-to-electrode distances. [can write now] (execution: [needs device / ethics / dataset])
  2. **Each later session:** re-trace any faded outline, place the electrodes inside the outline, photograph again, and log the visible offset in mm. [needs device / ethics / dataset]
  3. **Skin prep:** use the same steps and log them each time. [can write now]
- **Within-session re-don block:** doff and re-don twice, with no recalibration. This separates re-donning effects from between-day effects. Hwang 2017 found donning/doffing still hurt online control, and the size of the shift (about 1 cm) did not track the loss well [P2]. So log the offset, but do not assume it predicts the lead change. [can write now]
- **Why placement matters:**
  - electrode displacement is a named drift cause [P3, abstract only]
  - placement effects across days are reported by Qiu 2025 [P8] (HD gesture context; only an analogy here)

  [can write now]
- **Precedents excluded on FC's advice:**
  - The ResearchGate elbow-angle AR item is Sommer et al., EMBC 2018 **[NEW, UNVERIFIED]**. Its claim that a day-1 model failed on day 2 is UNVERIFIED (the abstract reports a successful validation), so nothing in this plan relies on it.
  - MyoPro home-use study **[NEW, UNVERIFIED]**: it has no daily self-donning and no EMG signal analysis. It is not a precedent for re-donning or for signal drift.

  [can write now]
- **Calibration rule:** the 1.0 s / 12-SD baseline is re-estimated at every don. No other per-session calibration is allowed, so stability is not hidden by recalibration. Vidovic 2016 found that adapting a classifier with a <1 min calibration set kept accuracy up across days, while accuracy fell without adaptation [P6, abstract only]. So recalibrating each day would hide the drift this plan is meant to measure (this inference is ours, not the paper's). [can write now]

## 3. Fatigue and sweat blocks
- **Sweat block:** do the tracking task after an approved warm-up or warm-room step (method TBD by ethics; ASSUMPTION). Measure skin impedance before and after, if the hardware allows. Vidovic 2016 names sweating as a cause of covariate shift [P6, abstract only]. [needs device / ethics / dataset]
- **Fatigue block:** repeat the tracking task until a rating-of-fatigue stop, or for a fixed number of trials (the stop rule needs ethics approval). Mark it as fatigued using EMG fatigue indicators:
  - mean spectral frequency (MNF) and conduction velocity decrease over a sustained contraction (Rainoldi 1999 reports how repeatable that decrement is [P21, abstract only])
  - fatigue-related increase in EMG RMS amplitude (Russell 2024 [P9])

  Russell 2024 also found day-to-day variability in fatigue responses [P9]. Kyranou 2018 lists fatigue as a drift cause [P3, abstract only]. [needs device / ethics / dataset]
- **Analysis plan:** report the onset lead separately for the fresh, sweat and fatigued blocks. Do not pool them. This follows the failures log: never blend measures into one range. [can write now]
- **Fatigue vs learning:** Russell 2024 suggests a learning effect across days [P9]. So use block × session interaction terms to separate fatigue from learning. [can write now]

## 4. Task: 1-D elbow reach/tracking, driven by assist torque
- **Task:** a single-DoF elbow flexion/extension target task. A screen shows a target angle (step targets for reach, plus a slow smooth trajectory for tracking). The participant moves; the exo adds proportional-EMG assist (protected proportional mode). Precedents:
  - Lobo-Prat 2016: discrete position tracking [P5, abstract only]
  - Hwang 2017 and Shehata 2017: target acquisition [P2], [P18]

  [can write now]
- **Not a reach/tracking precedent:** the paper Researchy's post called "Lotti 2020" is Missiroli et al. 2020 (Front Robot AI, doi 10.3389/frobt.2020.595844) **[NEW, UNVERIFIED]**. It is a weighted elbow LIFTING task (plus an isometric task), not reach/tracking, so it is not used to justify this task design. [can write now]
- **Conditions, alternated in counterbalanced blocks inside every session:**
  - **Transparent baseline:** zero or minimal assist. The exo only follows, so measured interaction is the reference. No assist torque value is set here; that is hardware's job. [can write now]
  - **Assist:** proportional EMG assist using the existing controller, with no gain retuning across days. [needs device / ethics / dataset]
- **Required by the onset metric:** step-target trials begin after a random hold (ASSUMPTION). This gives a clear rest-to-move onset, and the rest window feeds the 1.0 s baseline. [can write now]
- **Trial count per block:** to be fixed by simulation. Bellumori 2011 found reliability rose with more trials (ICC >0.7 at >50 pulses; 0.8–0.92 at 100–125). That was RFD-SF, a different measure, so use it only as an analogy for trial count [P11]. [can write now] (SYNTHETIC sim; see §7)
- **Learning check:** Lenzi 2012 [P1, abstract only] and Ison 2016 [P19] report fast or ongoing adaptation. Fit performance against session number and trial number. [can write now]

## 5. Metrics
### 5a. Onset lead (primary)
- **Definition:** lead = t_onset(IMU/joint angle) − t_onset(EMG) per trial, in ms. Positive means EMG is first. [can write now]
- **Live causal filters only:**
  - Both onsets come from the same causal filter chain the device runs live, at the protected 2000/150 Hz defaults, with the 1.0 s/12-SD baseline and 30 ms hold.
  - Offline zero-phase filtering (filtfilt) is not used for the primary metric. It may be reported only as a secondary comparison, labelled as such.

  [can write now]
- **Replay check:** offline replay of the logged raw streams through the causal chain must reproduce the onsets logged live, sample for sample. [can write now] (code) / [needs device / ethics / dataset] (logs)
- **IMU baseline bias is unresolved.** PR #2 round 2 showed the template-fitted IMU detector was biased from −49 to +271 ms on out-of-family motion. Round 3 is held until recorded elbow motion with a known onset exists (failures log). Two mitigations:
  - record a reference onset (encoder or motion capture) alongside the IMU, so the IMU onset bias is measured per session
  - report the lead against both the encoder and the IMU

  [needs device / ethics / dataset]
- **Misses:** a trial with no onset found, or one outside the window, counts as a miss. The protected 10% miss cap applies per session. [can write now]
- **Gate:** each session is checked against the protected 68.67 ms gate with the existing gate method. As the failures log requires, false passes must be checked at the gate boundary (true lead = 68.67 ms), not just power. [can write now]

### 5b. Stability of lead across days: how it is measured
- **Model:** a per-trial mixed model, lead ~ condition × block + (1 | subject) + (1 | subject:session) + (1 | subject:session:don). Report:
  - the variance parts (between-day, between-don, within-session)
  - the ICC across sessions
  - the slope of the per-session mean lead against Δdays (as in Waris 2018 [P17, abstract only])

  Akataki 1999 is the ICC/CV precedent for between-day EMG repeatability [P12]. [can write now]
- **Reporting units:** report each session and don separately, and report the change from session 1 with a 95% CI. [can write now]
- **Seeds in any SYNTHETIC simulation of this model:** use SeedSequence.spawn, and check the realised variance parts against the design (failures log, numpy seed-list bug). [can write now]

### 5c. What counts as "holding" (decision for Charlie; no new threshold is invented here)
- **H1:** every session (≥5) passes the protected 68.67 ms gate with the existing method, and every session stays within the 10% miss cap. [can write now]
- **H2:** no meaningful drift. The 90% CI of the slope against Δdays and of each session-vs-session-1 change sits inside an equivalence bound ±E. **E is an open decision for Charlie.** The protected 6 ms margin is one candidate (ASSUMPTION that it fits this use). [can write now]
- **H3:** H1 and H2 still hold within the re-don, sweat and fatigue blocks, each judged separately. If a block fails, report which one; do not average it away. [can write now]
- **The bias has to be traceable** per trial, with a written definition, before any correction is considered. This follows the failures-log lesson on the ±11 ms bias. [can write now]

### 5d. Secondary metrics
- **Tracking performance**, transparent vs assist: RMS angle error, time to target, overshoot, path efficiency. Hwang 2017 used 7 online metrics [P2]. [can write now]
- **Effort:** biceps RMS/ARV normalised to the session's MVC. Lenzi 2012 found reduced effort with unchanged accuracy [P1, abstract only]. MVC trials need ethics approval. [needs device / ethics / dataset]
- **EMG amplitude repeatability across days:** ICC and CV, compared against Akataki 1999 [P12] and Rainoldi 1999 [P21, abstract only]. [can write now]
- **Interaction quality in transparent mode:** residual interaction force or torque. This is only logged, with no sizing. [needs device / ethics / dataset]
- **User ratings:** fatigue and controllability, as in Lobo-Prat 2016 [P5, abstract only] and Vidovic 2016 [P6, abstract only]. [needs device / ethics / dataset]

## 6. Data and logging
- **What is logged:**
  - raw EMG
  - raw IMU or encoder data
  - live-computed onsets
  - assist command
  - condition, block, don ID and session ID
  - placement photos
  - room conditions

  All of it carries one time base. [can write now] (schema) / [needs device / ethics / dataset] (data)
- **No external datasets:** no ULTRA-MoCap, no figshare, no non-commercial data. Only our own recordings will settle the IMU onset bias. [can write now]
- **Other precedent sources:** README.md lists a Mendeley set (kg8zc294sh, CC BY 4.0) and the Suguru55 GitHub repo (Apache-2.0) as sources Researchy looked at. Their content was not in the folder, so nothing here is drawn from them, and they must not be downloaded under this task. [can write now]
- **Public single-session elbow sets** (from FC verdict row 30; cite as single-session references only; NO downloads):
  - Zenodo 11209324: 17 subjects, elbow EMG + angle + torque tracking, CC BY-SA 4.0. **Licence NEEDS DECISION.** **[NEW, UNVERIFIED]**
  - Zenodo 7946782: 10 subjects, biceps/triceps EMG + elbow angle, CC BY 4.0, FIT. **[NEW, UNVERIFIED]**

  Neither has multiple days or re-donning, so neither can test the stability across days in §5b. At most, they could later be used to dry-run the causal replay harness, if Charlie approves the licence and a download. [needs device / ethics / dataset]

## 7. Offline work that can start now (SYNTHETIC only)
- **Analysis code:** the mixed-model and equivalence pipeline for §5b–5c, run on SYNTHETIC data. [can write now]
- **Gate-boundary false-pass check:** simulate a true lead of exactly 68.67 ms with between-day and between-don variance added. This sets the trials per block and checks that H1/H2 are not lenient. [can write now]
- **Causal-chain replay harness** (§5a). [can write now]
- **Paperwork:** the ethics protocol draft (consent, stop rules for fatigue and sweat, skin-marker use) and the marker-outline SOP with a photo template. [can write now] (drafting) / [needs device / ethics / dataset] (approval)

## 8. Open items for Charlie
1. Equivalence bound E for H2 (is the 6 ms margin the candidate?).
2. Whether the session spacing and count (5 or 6 sessions over 2–3 weeks) are acceptable.
3. Fatigue and sweat induction methods and their stop rules (ethics).
4. Reference onset sensor (encoder vs motion capture) to measure the IMU bias.
5. Confirm the exact SENIAM text ([NEW, UNVERIFIED]), including Ag/AgCl, 20 mm inter-electrode distance and orientation parallel to the fibres, before the SOP is final.
6. Licence decision on Zenodo 11209324 (CC BY-SA 4.0), and whether either Zenodo set may ever be downloaded (not under this task).

## Round 2 changes (from CORRECTIONS.md / FC verdict `N1N7_precedents_r1_verdict.md`)
1. **"Lotti 2020" → Missiroli et al. 2020, lifting task:** r1 did not cite it. r2 adds a §4 note that it is a weighted lifting task, not a reach/tracking precedent, tagged [NEW, UNVERIFIED].
2. **Sommer et al., EMBC 2018 (day-1 → day-2 failure UNVERIFIED):** r1 did not cite it. r2 adds a §2 note that nothing relies on it.
3. **MyoPro (no daily self-donning, no EMG signal analysis):** r1 did not cite it. r2 adds a §2 note excluding it as a re-donning or drift precedent.
4. **SENIAM specifics UNVERIFIED:** §2 now marks Ag/AgCl, 20 mm inter-electrode distance and parallel-to-fibres orientation as UNVERIFIED (the cited PDF is a table of contents only). Open item 5 is extended to match.
5. **Abstract-only reads:**
   - Every citation of Rainoldi, Waris, Vidovic, Kyranou, Lenzi and Lobo-Prat now reads "[P#, abstract only]".
   - Hashemi, Young and Hargrove are not cited.
   - Claims were trimmed back to the abstract: Waris is now hand-motion classification error; the Vidovic "recalibration masks drift" claim is now the abstract's result plus a labelled inference; and the RMS-increase fatigue indicator now comes from Russell [P9], not Rainoldi.
6. **Public single-session sets:** §6 adds Zenodo 11209324 (CC BY-SA, licence NEEDS DECISION) and Zenodo 7946782 (CC BY 4.0, FIT), both as single-session references only, with no downloads. Open item 6 is added.

Unchanged: the TASK.md rules, the protected values, the [can write now] / [needs device / ethics / dataset] tags on every item, and no testing, downloads, sizing or git.
