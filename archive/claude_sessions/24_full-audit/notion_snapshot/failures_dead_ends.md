<!-- source: notion 40f891c1fe00811cad2edbfd143ef129 | title: Failures, mistakes and dead ends | url: https://app.notion.com/p/40f891c1fe00811cad2edbfd143ef129?pvs=204 | last_edited: 2026-12-09T20:14:17.184Z | fetched read-only 2026-12-12T16:01:03.406Z -->
# Failures, mistakes and dead ends

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/40f891c1fe00811cad2edbfd143ef129 as of 2026-12-09T20:14:17.184Z:
<page url="https://app.notion.com/p/40f891c1fe00811cad2edbfd143ef129" icon="🚧">
<ancestor-path></ancestor-path>
<properties>
{"title":"Failures, mistakes and dead ends"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"🚧"}</iconMetadata>
<content>
### 2026-12-10 — Outline r2 sizing sims set don SD 0 while the analysis plan (§5d) assumed 3, which overstated power (H2 at n=32: 0.79 vs 0.645). Lesson: every sim must use the same variance components as the analysis plan, plus a sensitivity row. Source: FC round 2, 2026-12-10.

### 2026-12-10 — Outline H1 'every session must pass the existing 68.67 ms gate' is infeasible: the gate only passes the 16×3 shape, and all-sessions-pass power is 0.40 at n=16. Lesson: hypotheses must test a pooled or per-session estimate sized by simulation, and every bound must be unit-checked (H2 compared ms/day to ms). Source: FC round 1, 2026-12-10.

### 2026-12-10 — Precedent report mis-cited 'Lotti 2020' (actual first author Missiroli) and stated an unverified ResearchGate claim; lesson: give DOI/PMID for every item and declare every abstract-only read.

### 2026-11-29 \~09:30 KST: Mistake: fixed-limiter lever span computed with slip minimum at both ends (FC fitting-trial r1 #27)

- What was tried: HE's feas\_RevW\_quick and Seren's option-2 example (lever 0.959–1.586) used the 5.148 N·m slip minimum at both ends, giving an allowed span of 1.65× (8 N·m).
- Why it's wrong: a fixed limiter can slip as high as 5.690 N·m (ratio 1.1053), and that maximum is what bounds the high-lever end against the 8 N·m arm cap. Correct allowed span is 1.496× (8 N·m) / 1.870× (10 N·m); with k\_hi 1.5862 the lowest k\_lo is 1.060 (8 N·m) or 0.848 (10 N·m). The 0.959 example fails.
- Lesson: in any fixed-limiter span check, use min slip at the low-lever (need) end and max slip at the high-lever (cap) end.

### 2026-11-29, Dead end: S-N5 "full lever range with one fixed limiter" (option 2 as framed)

- <b>Tried:</b> revise S-N5 so a fixed limiter/clamp covers lever 0.4138–1.5862 (Charlie's option 3, track a).
- <b>Why it fails (Hardware Engineer, feas\_RevW\_</b>[<b>quick.py</b>](http://quick.py)<b>):</b> need at the joint is 4.838/k and the 8 N·m arm cap allows at most 8/k, so a fixed joint limiter works only over a lever span of 8/4.838 = 1.65× (2.07× at the 10 N·m clamp). The full range spans 3.83×. At lever 0.4138 the need is 11.69 N·m; at 1.5862 the joint cap is 5.04 N·m. No part size fixes this.
- <b>Lesson:</b> any S-N5 fix must either narrow the lever span to ≤ 1.65× by geometry, set the limit per fit, or drop the mechanical backstop. Don't re-propose "resize the limiter for the full range".

### 2026-11-28, N4 (cross-user transfer, S-N4): dead ends (Innovator, FC r2 PASS WITH UNVERIFIED ITEMS)

- <b>S-N4 as written:</b> FAIL. Meta sets NC/NC-SA (repeats 2026-10-31 dead end); NinaPro DB4/DB5 CC BY-ND (trained-model use is a legal question) and datasets hold blocks pretraining; N=1 leaves 0 training subjects; LDA/RF are classifiers (fair baseline is regression; Clancy 2012 4.65% MVC in 52 s); scale 6,527 vs 27 people; cross-subject pretraining gives no gain (Raftery & Farina, preprint). Lesson: cross-user transfer has no viable data or subjects in this project.
- <b>Idea 1, keep P across donnings + 1-hold gain refit:</b> nearest miss, not adopted. Powered kill test needs 114–342 min (does not fit a session); valid only same-day (between-day ICC 0.27–0.61); saving 2.5–6.0 min, break-even 30–42 same-day re-donnings. N3 per-session P recalibration stays. Lesson: size kill tests with a power term and match test scope (same-day vs across days) to the claim.
- <b>Wildcard leave-one-arm-out:</b> dropped, informs no pending decision.
- <b>Killed:</b> cumulant gain anchor (error sd 8.5–20.5%, bias to −34%); λ̂ as control signal (CV 1524%); population prior (\< 1 hold); cross-joint transfer (prior art, Wang/Clancy 2024).
- Lesson: %MVC for Charlie uses the male basis (\~47.7–75.5 N·m), not the female 32.4.

### 2026-11-28 \~17:04 KST: S-N5 4.838 N·m need used on the wrong side of the lever (RevU)

- <b>What happened:</b> calc\_[SN5.py](http://SN5.py) L141 computes the 4.838 need about the elbow (arm side, model where arm = device), but RevU L184–186, L206, L241 compare it with joint-side limits without ÷lever (L386 does divide). FC's default-k r1 also called it joint-side. Found by HE (Rev B), confirmed by FC r2.
- <b>Impact:</b> joint need = 4.838/lever; 5.148 limiter is short for lever \< 0.940 (44.9% of the lever interval), 6.304 clamp short below 0.767.
- <b>Lesson:</b> every torque number must carry its frame (arm or joint) from the script that produced it; check the frame at the source, not where it's used.

### 2026-11-28 \~16:49 KST: limits checked only at k\_hi (HE default-k Rev A, Innovator N3 r2)

- <b>Tried:</b> checking joint limits (4.838 need, 5.148 slip) by dividing arm torque by k\_hi = 1.5862 only. Innovator then claimed "every case passes".
- <b>Why it failed:</b> the lever runs 0.4138–1.5862 (RevU l.503; aligned = 1, nominal 1.266). ÷k\_hi gives the <i>smallest</i> joint torque. At lever 1, gain 0.58 + probe at 2×, a 1.4 = 5.280–5.376 joint, over 5.148. At k\_lo the assist alone is 8.4–10.4 joint. Flagged by FC (default-k r1 #14/#21, N3 r2 #10); Innovator retracted.
- <b>Lesson:</b> joint-side checks must sweep the whole lever range, with low k as the conservative end.

### 2026-11-28, mistake: lever counted twice (Innovator, N3 rounds 1–2)

Tried: multiplying the elbow gravity load (4.35–4.81 N·m) by k\_hi 1.5862 to get arm-side torque. Why it failed: Rev U defines arm = k\_hi × joint, and gravity is already arm-side (§2c clamp, B-A15 equation). This produced false limit failures at k = 0.58 and a 0.099 probe cap, both withdrawn. Lesson: felt limits (8/10) and gravity are arm-side; the 4.838 need and 5.148 slip are joint-side; convert arm→joint by dividing by k\_hi.

### 2026-11-28, N3 dead ends (Innovator round 1, pending FC)

- <b>Conditional decoder intent = f(EMG, τ\_assist, kinematics) (S-N3 part 1):</b> it reduces algebraically to proportional control at gain k/(1−k), and motor-current error enters at that gain. Lesson: there's nothing to learn about the τ\_a coefficient; the scale problem stays.
- <b>EMG decline over time as a slacking signal (S-N3 part 2):</b> on a fixed-load hold, human torque is fixed by physics, so falling EMG reflects learning, co-contraction or electrode loss. Lesson: don't lower assist on falling EMG; that punishes efficiency (the same flaw as the N2 q gate).
- <b>Known-load sweep calibration:</b> already exists (Atz 2015, MAHI Exo-II); not novel.

### 2026-11-22 13:39 KST, ML ramp-model onset estimator (S3) KILLED

- Tried: whitened ML ramp fit as a row-12 gate method, 1000 studies per cell, 20 cells (2 shapes × rise 10/20/30/40/80 ms × SNR 3/5). All numbers synthetic. Branch research/ml-ramp-onset, not pushed.
- Why it failed: 12 of 20 cells have a false-pass rate at 68.67 ms whose one-sided 95% Clopper-Pearson lower bound is above 0.05. All 10 exponential cells fail. Worst cell: exponential, 80 ms, SNR 3, 145/1000 = 0.145 (0.124–0.168).
- Lesson: don't propose an ML-ramp gate method again without a new idea that addresses exponential bursts. This kill is not a verdict on Staude's published methods.

<b>2026-11-22 08:40 KST — Session 5 (causal detectors, b3bb31f0) stopped with no deliverable.</b> Claude killed its background smoke-test shells after 10 min; no scripts or REPORT. Lesson: run smoke tests in the foreground / set CLAUDE\_CODE\_PRINT\_BG\_WAIT\_CEILING\_MS=0. Sessions 1, 2, 4 also hit a second usage-limit stop and were resumed 08:26.

### 2026-11-22 02:25 KST: numpy seed-list bug in the row-12 simulator (found by FC)

- What happened: <code>default_rng([seed,i,0])</code> equals <code>default_rng([seed,i])</code> because numpy drops trailing zeros from seed lists. The session offset ended up perfectly correlated with the subject offset, so subject-mean SD was 10.57 ms instead of 8.91 ms. That understated power and inflated the subject counts (21–23 / 30–31 instead of about 17 / 25). FC's own earlier simulator had the same bug.
- Lesson: never end a seed list with 0 or another value that can be dropped. Use SeedSequence.spawn or nonzero, distinct seed components. Check the realised variance components against the design in every sim.

### 2026-11-22 00:16 KST, Rise-time bias correction (Innovator) failed its own kill test in sim (SYNTHETIC; FC check pending)

- Tried: correct each trial's onset lead by bias = −0.109×rise\_est + 0.51 ms, with rise estimated from the trial's 10–90% envelope (40 Hz cutoff). Engineer Bot ran the sim (session d4309345) at row 12 / 1.6x, gate 68.67 ms, 200 studies per cell.
- Why it failed: power rises to 0.745–0.915, but the false-pass rate at a true lead of exactly 68.67 ms is 0.19 / 0.145 / 0.085 / 0.08 / 0.06 at 10 / 20 / 30 / 40 / 80 ms rise, against a nominal 0.05. The envelope rise estimate reads high at short rises (+17.8 ms at 10 ms, +12.4 ms at 20 ms, SD 16–21 ms), so the correction over-adds lead. No cutoff tried (20, 40 or 80 Hz) reached both 0.8 power and a false pass of 0.05 or less at 10–20 ms. This meets the kill condition Innovator set (false passes not near nominal), as CP warned.
- Lesson: a correction fitted on the true parameter must be tested with the parameter estimated from the same noisy signal the device sees. Test false passes at the gate boundary, not just power.
- Not dead: ramp-model estimators (AGLR-ramp or ML), a gate change, and more trials (about 21–23 subjects at 10 ms rise, about 30–31 at 20 ms) remain options.

### 2026-11-22 00:05 KST, Figshare 403s were self-inflicted (Engineer Bot)

- What: earlier dataset downloads failed with 403. The root cause was the download script sending a spoofed Chrome User-Agent, which tripped figshare's AWS WAF JavaScript challenge. An honest plain request gets a 302 to the file. Some files (HS01, ST01, two Rojas text files) still returned 403 on one honest try.
- Lesson: never spoof a browser User-Agent. Use one honest request with no retry loop, and fall back to Charlie's browser download.

### 2026-11-16 02:12 KST, Innovator Idea 2 (voltage-mode ramp + matched shorted-phase damping at \~40 N·m/s) FAILED fact-check

- Tried: raise ramp rates to \~40 N·m/s and rely on shorted-winding damping to slow the arm so the 10° drop limit (B9) still holds (Innovator, /workspace/exo/innovator\_margin\_[revO.md](http://revO.md)).
- Why it failed (Fact Checker Bot, REPORT\_innovator\_margin\_[revO.md](http://revO.md)): B9 then depends entirely on the damping, which has no integrity spec, diagnostic or test. If the damping is lost, the drop is 14.36 / 14.00°. The worst STO step is 1.466 N·m, not 0.975, which breaks its own ≤1.0 spec. A 1 ms break-before-make gap gives 7.7–8.7 N·m. A damping of 3.7 isn't achievable as described. On the 6.304 basis, Option E opens the phases within 5–14 ms (14.35°).
- Lesson: any margin that rests on a passive mechanism (damping, braking) needs that mechanism treated as a safety function, with integrity, a diagnostic and a test, and it must still pass B9 when it's lost. Switching-gap transients must be modelled, not assumed zero.
- Not dead: Idea 1 (resistor short at STO, damping 2.0, catch 232.8 / 235.8 ms) passed with unverified items, but needs Charlie to re-rule T09 and is still Charlie's call.

### 2026-11-15 21:57 KST, Option F (hybrid start) proposed by Fact Checker without checking; invalid

- Tried: FC's Rev I report suggested a hybrid start option (command from 6.304, drive capping at 5.403; e-stop ≤39.91, comm 30.40–41.59). HE added it to Rev J as Option F.
- Why it failed: the ceilings hold only if the command at fault onset is exactly 6.304. With a 5.403 start the drops exceed 10° (13.99/13.85/11.51°); at the worst case F reduces to B without B's ramp condition.
- Lesson: an option suggested by the checker is a claim too. Verify it at the worst-case start before it goes into a decision for Charlie.

### 2026-11-15 21:16 KST, Possible B9 torque-basis flaw missed through Rev F–H checks (Fact Checker Bot self-report)

- What: calc\_SN5 B9 sim uses device torque directly in arm dynamics (lines 235, 244) while torque-off checks use torque × k. If arm torque = k × device torque, the 40 N·m/s ramp fails B9 at high k (e-stop from k 1.222, comm from k 1.306); Rev H's 'PASS at every k' would be wrong.
- Why missed: author and checker both reused the sim's torque basis without checking it against the k convention.
- Lesson: every sim must state the torque basis (device vs arm) per input, and checks must confirm the same basis across all criteria. Status: unconfirmed pending Hardware Engineer.
- Also: Innovator option 2 compared a device-side torque dip to an arm-side residual limit (basis mismatch). Same lesson.
- 2026-11-15 20:04 KST, Seren mistake: the phrase "forearm midpoint" in Rev C rule A was Seren's wording in the 19:14 option card Charlie picked, not Charlie's. Researchy's reference moment (6.41 / 1.62 N·m) puts the 1.5 kg at the forearm centre of mass (0.43 L from the elbow). Seren's task to Hardware Engineer said "forearm midpoint (forearm COM, 0.43 L)", mixing two different points. That caused the COM-vs-midpoint ambiguity Fact Checker flagged. Lesson: use one precise term (with the number) in option cards.
- 2026-11-15 \~19:57 KST, S-N5 Bench Rev C rules check FAILED its 3-round limit (Hardware Engineer author, Fact Checker Bot verdicts). What was tried: R1 122 mm spec plus split current limits (both wrong or unsafe). R2 Option E as an undefined power cut (supply/STO leaves the diode path). R3 phase-line opening allowing 2 of 3 poles (an undetectable weld restores 116.6 N·m back-drive). Dead ends: split forward/back-drive current limits as a safety channel; supply cut or STO as the backup; Option M (same-type series slip) as sole backup; 2-of-3 phase switching without weld detection; relying on the k(s) model without CAD. Lessons: a backup must be outside the drive, cut all paths including the diodes, and have a detectable failure. Set points need explicit margins against both the slip band and response time. Report: /workspace/fc\_check/benchC\_rules/REPORT\_benchC\_rules\_[r3.md](http://r3.md).

Failures, mistakes and dead ends. Newest first.

- 2026-11-15 \~18:43, Fact Checker Bot / Seren: CORRECTION to the 2026-11-15 bias-split entry below. The ±11 ms was traceable after all (FC check\_[pr1.py](http://pr1.py) section 4, raw outputs now in /workspace/fc\_check/bias11/). "Sign" meant the sign of the mean lead error, not electrode polarity; FC's round-2 wording was loose. The polarity split tested the wrong hypothesis. The bias reproduces on main 608a151 and moves with EMG burst rise time and SNR (+10.41 ms at 10 ms rise, −10.75 ms at SNR 3; synthetic). Lesson: when a finding's label is ambiguous, ask its author for the definition and script before designing a test around it.
- 2026-11-15, Engineer Bot / Seren: Bias-split stability test for margin option C, run on existing data: CAN'T TELL. Tried: split round-2 onset-lead error by EMG polarity, subject and session (branch analysis/emg-polarity-bias, commit 3e9c27b). Why it failed: no recorded round-2 per-trial data exists; the ±11 ms figure is only a summary line from Fact Checker round 2 on PR #2 head 507dc9a (itself on synthetic draws, old detector), with no definition of "sign". Also, [detect.py:381](http://detect.py:381) rectifies with abs(), so EMG polarity cannot affect detection in the code (480/480 paired trials identical). Synthetic-only result (u = 0.172 ms) would understate option C's guard band >10x. Lesson: before sizing a correction, confirm the bias being corrected has traceable per-trial data and a definition; don't run stability tests on a summary number.
- 2026-11-11, Researchy, Critique Panel, Fact Checker Bot: Dry friction clutch set at the cap. The spread of ±20% stock and 2.5× breakaway is far wider than the 1.19× allowed band, and back-drive pushes it to 8.87–9.92 N·m at the arm. Lesson: a clutch at the cap needs a sourced slip spread and breakaway that fit the allowed band, including back-drive.
- 2026-11-11, Innovator / Fact Checker Bot: Blocking diode with no brake chopper as the main S-N5 fix. Tried: diode between battery and bus so back-drive only raises the bus (Innovator). Why it failed: 1.48 J of bus headroom versus 5.09 J of runaway energy means the overvoltage trip drops the velocity brake in about 49 ms; the charging torque reaches 11.25 N·m at 1000 rad/s²; and ODrive says to use a supply diode only with a brake resistor. Lesson: any bus-blocking scheme needs a full energy budget and a defined overvoltage behavior. It is not dead as a second layer with d-axis braking (unverified).
- 2026-11-11, Fact Checker Bot: 7.90 N·m joint back-drive cap (R1 option). It gives 10.001 N·m at the arm, over the 10 N·m hard limit (FC code recheck, 2026-11-11). Lesson: R1 options must keep back-driven torque at the arm ≤ 10 N·m.
- 2026-11-11, Fact Checker Bot: S-N5 Rev A: the drive current limit alone is not a hard torque cap (FC round 1, 2026-11-11). Above the diode-onset speed (\~363–432°/s for Rev C's motor and bus), back-EMF drives uncontrolled current through the inverter diodes, giving tens of N·m. Lesson: a hard cap needs a physical speed limit, a higher bus voltage, or a mechanical limit independent of the drive.
- 2026-11-11, Innovator: Voltage-limited supply as the S-N5 hard torque cap: fails when back-driven, since back-EMF adds to the bus voltage and torque can reach 2× stall. Innovator withdrew the idea himself. Lesson: a voltage limit bounds speed, not torque; the hard cap needs a current limit. Kept as a speed limit and damping layer.
- 2026-11-11, Fact Checker Bot (logged late from room backlog): PR #2 ([https://github.com/bermuda-xrs/Sandevistan/pull/2](https://github.com/bermuda-xrs/Sandevistan/pull/2), head 507dc9a) round 2 of 3 FAIL, critical. The IMU onset detector's template-fitting approach does not fix bias in general: out-of-family motion is detected from 49 ms early to 271 ms late (late velocity peak +142.8 ms; slow creep then a fast move +271.3 ms; cosine ramp −42.3 ms; linear ramp −49.3 ms). EMG path sign bias about ±11 ms exceeds the 6 ms margin. Lesson: a detector fitted to synthetic templates cannot be cleared on those same families; only recorded elbow motion with a known onset settles the bias. Round 3 is held until that data exists.
- 2026-11-03, Innovator: marks the relaxed reflex probe AT RISK (own mistake), not a confirmed dead end. Healthy relaxed arms often show no stretch reflex even above 300 deg/s ([https://pmc.ncbi.nlm.nih.gov/articles/PMC5260515/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5260515/)); a clean 20–50 ms biceps response needs a 5–22% MVC hold, which Charlie dropped, and a 5% hold adds 2.45–3.6 N·m and pushes the probe over the cap. Proposed alternative: a biceps tendon tapper (unchecked). Cheapest test: 1 subject, 20 taps plus 20 probes at 3° / 87 deg/s, against sham.
- 2026-10-31, Probe in the \[REOPENED 2026-10-31, Innovator: with gravity removed it is 8.87 N·m, under the cap; open pending Rev C and a measured MVC\] 10% MVC hold posture: out on this hardware; every cell exceeds the 10 N·m cap once the hold is added (Hardware Engineer; MVC value assumed). Probe runs relaxed only.
- 2026-10-31, Innovator self-killed candidates on prior art (already published/known): exo self-labeling EMG from joint sensors; EMG-predicted drag cancellation; co-contraction stiffness estimation; motor-as-vibrotactile feedback; EMG sampling synced to motor PWM; stochastic-resonance noise for weak EMG. Wildcard (faint-EMG decoding) BLOCKED, not killed: its test used Meta non-commercial data; needs own recordings.
- 2026-10-31, Rev B FAIL round 2 (Fact Checker Bot): misalignment still unresolved; Rev C is the last round before escalation to Charlie.
- 2026-10-31, Probe cells 0.5°/20, 2°/40, 1°/20 ms ruled out (min-jerk torque over cap; 20 ms below loop bandwidth). Lesson: size probe steps with the real motion profile, all loads, and control bandwidth.
- 2026-10-31, Meta sEMG datasets (generic-neuromotor-interface, emg2pose, emg2qwerty): ruled out. Non-commercial licenses (Researchy, verified by Fact Checker Bot) and Charlie's no-non-commercial rule. Lesson: check license before planning around any dataset.
- 2026-10-31, Rev A elbow package FAIL round 1 (Fact Checker Bot): misalignment, planetary rating, transparency with forearm mass, upper cuff pressure. Lesson: count device mass in transparency and use measured misalignment ranges.
- 2026-10-31: Researchy's "50-140 ms" EMG-lead target failed fact-check (no source for 50 ms; mixed measures). Lesson: never set a test threshold from a blended range; report each sourced value with what it measures. Do not use 50-140 ms as the onset-test pass bar.
</content>
</page>