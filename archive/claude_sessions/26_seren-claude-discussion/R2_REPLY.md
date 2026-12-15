# Session 26, round 2: final answers

I made no edits and ran nothing; I only used Read, Grep and Glob.

## 1. E
Agreed. The tests run in a fixed order: first the end-of-span lower bound must be above 68.67, and only then the one-sided decline must be under E. E is Charlie's call, set before Stage 2. Nothing more to add.

## 2. Is `planned=(22,1)` only a parameter? Yes for the pass/fail decision, with two labelling gaps

- **`planned` is an argument, not hard-coded.** `summarize(..., planned: tuple[int, int] = PLANNED_SHAPE, ...)` (`stats.py:113`). The 16×3 default lives only in the constants (`stats.py:11-13`), which stay as they are. The test that pins them (`test_harness.py:300-302`) is unaffected. There's a precedent: row12 already calls it with `planned=(n, 3)` (`row12_power_sim.py:255`).
- **`shape_ok` accepts (22,1).** It checks that there are 22 subjects and that each has exactly 1 session (`stats.py:175-176`). The pass rule is still lower bound, shape and misses together (`stats.py:179-181`).
- **The maths works with one session per subject.**
  - With only one session, each subject's own bound uses that subject's trials (`stats.py:153,158`), but that is for reporting only.
  - The gating bound is the t-test on the subject means (`stats.py:159`), which is the same test r3 used for Stage 1.
  - The bootstrap also works with one session per subject (`stats.py:106`).
- **Gap 1, wrong labels in the output.** `min_days: 3` and `electrodes_redonned_between_sessions: True` are written into every output whatever `planned` is (`stats.py:193-194`). A (22,1) result would therefore claim 3 days and re-donning, which is false. These are labels only and don't affect the pass (audit F15). **Fix:** the analysis plan states that these fields don't apply. If Charlie wants the code fixed instead, that's a small PR with a Fact Checker check (`project_page.md:113`).
- **Gap 2, the CLI ignores `planned`.** The CLI never passes it (`cli.py:77`), so a CLI run always gates on 16×3. The CLI only runs synthetic data anyway (`cli.py:70`). The real (iii) analysis must call `LeadStats.summarize(results, planned=(22,1))` directly.

**Verdict:** this doesn't block (iii). The only things to add are the deviation note and the label note in the pre-dated analysis plan.

## 3. Self-paced rule

**(a) What Stage 2 does differently under "GO (best case only)":** both fixed-order tests (end-of-span, then decline) are run on the self-paced trials, and step results are reported as secondary.

**(b) Yes. The false-veto rate comes from the same simulated studies at true lead 74.67 ms, so it needs no extra session.** The run:

- **Code:**
  - Detectors, k = 6, `short_burst_peak` 1.6 and the 68.67 gate are all unchanged.
  - No rise-time correction (it's a dead end, `charlie_todo_guide.md:140`).
  - Scoring uses `LeadStats.summarize`.
- **Burst shapes:**
  - **Linear ramp:** amplitude min(t/R, 1).
  - **Exponential:** 1 − e^(−t/τ), with τ = rise/ln 9 so the 10–90% rise time matches row12 (`row12:15`).
  - **Control:** smoothstep at 10 ms rise only, to reproduce row12's 0.836 / 0.048 (`row12:59`).
- **Rise times:** 10, 20, 30, 40 and 80 ms (the row12 grid).
- **SNR:** 15 × U(0.7, 1.3), as in row12 (`row12:16`).
- **True leads:** 68.67 ms (boundary false pass) and 74.67 ms (false veto).
- **Study shapes:**
  - **16×3×10, the protected gate.**
  - **22×1×10, the provisional Stage 1:** the first 22 subjects' first session from the same draws. It costs nothing extra, and I added it because the veto would run on the Stage 1 shape.
- **Studies per cell:** 1000, as in the killed method's runs. Row12's 250 gave confidence intervals that were too wide (0.025–0.082, `row12:59`).
- **Seeds:** a SeedSequence spawn tree, study → subject → session → trial, with one fixed, logged root (e.g. 2612152026). No seed lists, because of the zero-padding bug (`row12:8`). Cells share their random draws, so they aren't independent; say so in the report.
- **Outputs, per cell:**
  - false pass at 68.67, with a 95% Clopper-Pearson interval and a one-sided p against 0.05;
  - at 74.67, P(GO), P(inconclusive) and P(veto) (they sum to 1), with the veto split into "upper bound < 68.67" and "misses > 10%";
  - mean lead error and miss fraction;
  - a realised-variance check table.
- **Criterion, written in advance:** the gate is valid for a shape only if, at every rise time, the lower Clopper-Pearson bound on false pass is ≤ 0.05. This is the same test that killed the ML ramp method (`failures_dead_ends.md:63`). False veto is reported only; Charlie judges it.
- **Gap to flag:** the killed method's worst cell was at SNR 3 (`failures_dead_ends.md:63`). This run leaves SNR 3 out to keep the scope minimal. Charlie can choose to add it.

## 4. Recording protocol (plain words)

**Before you start**
- Write in the decision log that this is an allowed self-test, with Charlie as the only subject and the date.
- An adult is present the whole time.
- Its result is **never** evidence for the gate or for to-do item 10.
- **Safety:** surface electrodes only, no exoskeleton, no motor and no assist torque. That's right for a recording that only measures, with three additions:
  - use battery-powered or isolated EMG hardware, with the laptop unplugged from the wall while electrodes are on;
  - don't put electrodes on broken or irritated skin;
  - no loads and no maximum-effort contractions. Stop if anything hurts, and take breaks.
  - I'm not an approval body. If your school needs a form, fill it in.

**Setup**
- Sit with your upper arm resting on a table.
- Put surface EMG on your biceps (triceps is optional) and an IMU on your forearm. Sampling rates are 2000 Hz for EMG and 150 Hz for the IMU (the protected defaults).
- The forearm lift-off switch is optional and **unsourced**.
- Take a photo of the electrode spots with a ruler in the picture, and draw around the electrodes with a skin marker.

**Every movement:** stay completely still for at least 2 s first. The detector needs at least 1.0 s of quiet (`project_page.md:112`).

**Blocks (30 repeats each, about a 1-minute rest between blocks)**
1. **Step:** a beep sounds after a random 2–4 s wait. Bend your elbow quickly, with no weight.
2. **Self-paced:** start whenever you like within a 5 s window, at normal everyday speed.
3. **Slow ramp:** follow a slowly moving on-screen target, starting from rest.
4. **Rest:** sit still for 5 minutes with the sensors on. This counts false onsets.
5. **Re-don:** take the electrodes off and put new ones on inside your marker outline. Then repeat blocks 3, 2 and 1, in that order.

**What gets logged**
- Raw EMG, raw IMU and the reference if used, all on one clock.
- For every trial: condition, trial number, block, which don (first or second), and the time.
- Both `onset_s` and `trigger_s`, live or from an offline replay.
- The placement photos, skin prep, room temperature, and any trial where you moved early.

**Cutoffs, written down before recording**
These use the median 10–90% rise time of the self-paced trials.
- **≤ 20 ms:** judge the self-paced trials alongside step.
- **More than 20 and less than 80 ms:** self-paced is a stress condition under the veto rule. Your bands had gaps at 20–30 and 40–80 ms, and this fills them.
- **≥ 80 ms:** stop and raise it with Charlie as a project-level question about whether the plan still makes sense.
- **Step miss rate > 10%:** fix the setup or detector before anything else.
- Charlie's own average lead gets recorded with the label "n=1, not evidence".

**Optional extension:** repeat the whole session on 2 more days (for example day 3 and day 5), at the same time of day, with new electrodes placed inside the outline. That shows how much your own lead shifts from day to day. It's still one person.

## 5. Encoder
Agreed. The lift-off switch stays an open idea and is tagged unsourced.

## Joint recommendation for Charlie
1. Freeze outline r3 plus the errata.
2. Stage 1: use option (iii), a single session with 22 subjects, called with `planned=(22,1)`. Leave 16×3 untouched as the protected record. Write the deviation and the label note in an analysis plan dated before any data. This needs your explicit approval, because 16×3 is your protected value.
3. Stage 2: run the fixed-order tests (end-of-span lower bound > 68.67, then decline < E). Set E before Stage 2.
4. Gate on step trials. Self-paced can veto only on positive evidence that it fails; an inconclusive self-paced result means "GO (best case only)", and Stage 2 then runs on self-paced.
5. Approve one synthetic run, defined exactly as in section 3(b) above.
6. Record your own elbow: an allowed self-test with an adult present, surface electrodes only and no torque. The extra days are optional, and the result is never used as evidence for the gate.
7. The encoder pick is withdrawn, and the lift-off switch is an unsourced idea.

**Still open, not really disputed:**
- whether to add SNR 3 to the run;
- whether the 22×1 scoring belongs in it (I added it);
- the filled-in rise-time bands (more than 20 and less than 80 ms) instead of the original 30–40 ms band.