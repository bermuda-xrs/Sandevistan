# Session 22B: independent opinion r3 (part 1 opinion + part 2 comparison, combined)

r3 (session 22) changes only what FC round 2 flagged in B (`/workspace/fc_check/n1n7_outline_r2/N1N7_outline_r2_verdict.md` rows 8, 18, 25, 34, 35): Def A labels, option (i)/(ii) overall power, the matched-FAR definition, and the UNVERIFIED tags. Fix mapping is in `CHANGES.md`. r2 history: session 21 revised session 20's opinion and comparison against the Critique Panel (04:50) and FC round 1.

Scope: EMG-driven elbow exo, force assist only; EMG's job is to detect movement onset earlier than kinematics.

**Sources and tags.** Literature claims from memory are **[UNVERIFIED]**. Code facts cite `/workspace/main_ref/src/emg_onset_lead/<file>` (read-only). Failures-log facts cite `/workspace/exo-failures.md`. Simulated numbers are **SYNTHETIC**: [r3 §N] = `scripts/r3_check.py` → `results/r3_out.txt` (this session; don SD 3); [ours §N] = `../21_n1n7-outline-r2/scripts/r2_check.py` → `../21_n1n7-outline-r2/results/r2_out.txt` (don SD 0); [FC2 §N] = `/workspace/fc_check/n1n7_outline_r2/fc_out.txt`; [FC §N] = FC `fc_out.txt`; [row12] = `/workspace/sv-followups/docs/row12_power_sim.md`. **ASSUMPTION** = unsourced planning choice. Protected values unchanged.

## Short answer
**The bottleneck is #1, the onset lead: whether it clears the 68.67 ms gate once three things are counted: which timestamp the device can act on, a false-alarm rate matched to the kinematic detector, and slow/self-paced onsets rather than sharp reaction-time bursts.** #3 (assist-induced shift) is second because it shrinks #1 in use. #2 (cross-day drift) and #4 (cross-user) come after.

Ranking: **1 > 3 > 2 > 4** (unchanged). What changed is the reasoning: r1's torque-ramp argument is withdrawn, and the drift argument is weakened (see #2).

## Ranking with reasoning
### 1. EMG onset lead under causal filtering: the bottleneck
- It is the whole premise; items 2–4 matter only if a usable lead exists.
- The physiological lead (electromechanical delay) is on the order of tens of ms [UNVERIFIED] **(no source read in this offline session; my memory only)**. The only pointer in project files is second-hand: an FC check of Researchy's evidence (`/workspace/archive-pages/fc-evidence.md` row 2) says MDPI *Bioengineering* 2024, 11(2):119 cites Norman & Komi 1979 for an EMD of 20–80 ms. That is EMG-to-force, a different measure from the same paper's own ~215 ms sEMG-to-kinematic lead. Neither paper was opened here, so the claim stays UNVERIFIED and no decision or number in this opinion rests on it.
- **Where filter delay bites depends on the timestamp (corrected).** r1 said a causal envelope of a few Hz adds delay of the same order as the lead. That is true for the **trigger/confirmation time**, not for the measured onset:
  - The project's EMG `onset_s` is **back-dated** by `RampOnset`, a change-point fit on the band-passed signal after a 0.1 s `refine_s` wait (`detect.py`). The 8 Hz envelope only decides that a burst is underway, so its delay does not shift `onset_s`.
  - The envelope delay (28.24 ms at 0.5 Hz for the 8 Hz 2nd-order Butterworth [FC §4; ours §1]) plus the 30 ms hold **does** delay `trigger_s`, the earliest time a live controller can act.
  - So: under the back-dated definition the gate is 68.67 ms; under a hold-confirmed definition a true lead of 98.67 ms (hold only) or 126.91 ms (hold + envelope delay) is needed to clear 68.67 [FC §4; ours §1]. At a true 74.67 ms (the Def A target), the hold-confirmed usable lead is 44.67 or 16.43 ms, and power is 0.000 for H1 [ours §2] and for the Stage-1 go/no-go [r3 §1]. Which definition applies is Charlie's decision (OUTLINE_r3 §5a).
- **Threshold noise margin:** detector bias moves with rise time and SNR (+10.41 ms at 10 ms rise, −10.75 ms at SNR 3, synthetic; exo-failures.md), and the ML-ramp estimator failed every exponential cell (exo-failures.md).
- **The step task is the detector's best case.** Fixed-seed power at true 74.67 ms (16×3×10): 0.836 at 10 ms rise vs 0.668 / 0.400 / 0.236 / 0.012 at 20 / 30 / 40 / 80 ms [row12]. Self-paced, slower onsets are where the lead is most likely to fail.
- **The comparator is not weak.** The gyro detector works on angular velocity (`ImuParams.mode = "velocity"`) and can use a low threshold; the IMU template detector's bias spans −49 to +271 ms out of family (exo-failures.md), so the baseline itself is unsettled.
- **Withdrawn from r1:** "benefit ≈ ramp × lead, 30 ms × 20 N·m/s ≈ 0.6 N·m". The 20 N·m/s had no source in my allowed reading, and FC found the project's 20 N·m/s is an e-stop/comm-loss *down*-ramp, not an assist up-ramp [FC row 35]. Removed; any torque-benefit question is parked (Idea 1).
- Hardest to *measure*: only recorded motion with a known onset settles detector bias (exo-failures.md).

### 3. Assistance-induced EMG shift: second, feeds #1
- In protected **proportional** mode the assist is driven by the same EMG it changes, so this matters more than in an onset-only framing.
- **Adaptation across trials** lowers agonist drive: supported for an elbow exo by Lenzi 2012, effort reduced under proportional EMG assist [P1, abstract only; FC row 38]. Smaller, slower bursts cross threshold later, exactly where detector bias moves. A lead measured with assist off or early can overstate the lead in use.
- Motor/PWM artifacts and cuff-pressure electrode movement matter for continuous control more than first onset **[UNVERIFIED: memory claim; no source found in the offline project sources; not used for any decision]**.

### 2. Cross-day drift: third, but not dismissible
- r1 claimed an adaptive baseline + k·SD "takes most of" the drift out. **That claim had no source and is now tagged [UNVERIFIED]**, and it was partly wrong about the code: the 1.0 s baseline is re-estimated **every trial** (`OnsetParams.baseline_s`), 12 is the **rest-validity ratio** (`rest_ratio`), and the threshold is **k = 6 SD (EMG) / 5 SD (IMU)** (`EmgParams.k`, `ImuParams.k`).
- Counter-evidence: renormalising the baseline does not remove bias from changed burst shape or SNR (+10.41 / −10.75 ms, exo-failures.md) [FC row 37]. So drift cannot be de-scoped on my argument; it is ranked third because it acts through #1, and it belongs in a later study after a lead go/no-go.

### 4. Cross-user transfer: least
- An onset trigger normalised to each user's own per-trial rest noise is largely user-agnostic **[UNVERIFIED: memory claim; no source found in the offline project sources]**. Low-SNR users are a #1 problem in disguise. Placing #4 last rests partly on this unsourced claim; it sets no number and no decision.

## Ideas
### Idea 1: PARKED (out of scope)
- One-line question for Charlie: *is lead in ms the right figure of merit, or should benefit be judged by the assist it delivers?* Answering it needs torque/drive/arm modelling, which is outside this task's limits [FC row 36]. No desk sim is proposed.

### Idea 2: Compare detectors at matched false-alarm rate
- **Claim:** "EMG leads by X ms" means little without each detector's false-trigger rate; `detect.py` itself notes k trades false onsets against detection. A gyro detector with a lower threshold at the EMG detector's FAR may close much of the gap.
- **Metric:** false onsets per hour at rest and during non-target arm motion, per detector. Lead against a **fixed reference onset** (encoder or mocap, never swept), EMG − reference and IMU − reference per trial, vs FAR from an offline k sweep. Sweeping the IMU k moves the IMU onset, the kinematic side of the primary lead, so the IMU is treated as a competing detector during the sweep. Deployed k unchanged.
- **Assumption:** false triggers cost the same for both channels, and the IMU has headroom to lower its threshold.
- **Falsifying test (SYNTHETIC, [can write now]):** add rest and non-target-motion segments with gyro noise/bias drift to the generator; sweep both k; falsified if the EMG lead at matched FAR stays ≥ the gate across the FAR range defined in OUTLINE_r3 §5b: matched point FAR_0 = the EMG detector's rest FAR at deployed k = 6; range 0.1 × to 10 × FAR_0, ≥ 9 log-spaced levels (ASSUMPTION, unsourced planning choice; Charlie may change it). SeedSequence.spawn; check boundary false passes. Adopted as OUTLINE_r3 §5b.

### Idea 3: EMG only arms the trigger + catch trials to measure adaptation
- **Claim:** EMG fires the onset only from assist-off; kinematics/torque sensing sustain the assist; EMG ignored until the next rest. Residual #3 is then only across-trial adaptation, measured with catch trials (assist withheld).
- **Cost stated (new):** this is a **triggered** architecture. `latency.py` with `triggered=True` raises the gate to 68.67 ms + the measured confirmation delay (`trigger_s` − back-dated `onset_s`), at least the 30 ms hold. It also conflicts with protected proportional mode. Decision only, for Charlie.
- **Catch trials sized properly (corrected).** r1's "10–20% measures adaptation cleanly" was wrong at 10 step trials per block: that is 1–2 catch trials, MDD 28–40 ms per subject, 7–10 ms pooled at n = 16 [FC §8; ours §5]. Need ≥ 8 catch trials per half-session per subject, pooled across subjects (MDD 3.5 ms at n = 16, trial noise only, optimistic) [ours §5]; per-subject adaptation is not detectable at feasible counts. Adopted as OUTLINE_r3 §5e.
- **Falsifying test:** sim first (degrade burst amplitude and rise, find where the lead fails the gate; no rise-correction methods); later human protocol compares catch-trial lead early vs late. Falsified if late-block catch-trial lead drops below the gate while early blocks pass.

## What I'm unsure of
- Typical EMD and EMG-to-motion lead for elbow flexion [UNVERIFIED].
- How large the measured confirmation delay is on real bursts (Def B depends on it) [needs device / ethics / dataset].

---

## Part 2: comparison with OUTLINE (r1 → now reflected in OUTLINE_r3)

### Where we agree
- Lead measured with the live causal chain; filtfilt only as labelled secondary; sample-exact replay; gate-boundary false-pass checks.
- Kinematic baseline unsettled; encoder/mocap reference against both encoder and IMU. I concede this over my r1 paired-difference fallback.
- Cross-user transfer low priority.

### Where I disagreed, and what was right
- **r1 claim:** the outline over-weights drift because re-estimating "the 1.0 s / 12-SD baseline at every don" is the adaptive threshold that removes drift. **Corrected:** the baseline is per **trial**, 12 is `rest_ratio` (rest check), the threshold is k = 6 / 5 SD (`detect.py`) [FC row 42]; and the "removes drift" part is [UNVERIFIED] with counter-evidence (above). What survives is sequencing, not de-scoping.
- **Single-session go/no-go first:** still my main suggestion, now **sized** [FC row 43]. **Def A** (back-dated `onset_s`) per-session power at true 74.67 ms, T = 10: 0.700 at n = 16 (false stop 0.300), 0.853 at n = 24, 0.937 at n = 32 with don SD 0 [ours §3]; with the §5d don SD 3: 0.675 / 0.834 / 0.919 [r3 §1]. False GO at 68.67 ≈ 0.05. 0.8 needs ≥ 21 subjects (don SD 0) or ≥ 22 (don SD 3) [r3 §1; FC2 §3]. More trials barely help (0.731 at n = 16, T = 40) [ours §3]. **Under Def B, power at the same true 74.67 ms is 0.000** [r3 §1].
- **Options compared on overall P(GO)** (Def A, true 74.67, Gaussian model, don SD 0 / 3) [r3 §2; FC2 §3]: (i) a session-1 screen *and* the 16×3 gate gives **0.678 / 0.649** (FC2 0.672) and stops 17–20% of studies that would pass the protected gate (FC2 15%); (ii) a futility-only stop then the 16×3 gate gives **0.819 / 0.808** (FC2 0.828), the same as the gate alone. Because the protected `LeadStats` gate only passes 16×3 [FC §3c], (ii) is the cheapest compatible form (P(stop) 0.000 at true 74.67, 0.048 at 68.67, 0.938 at 60.00; n = 16, don SD 0) [ours §3b]. Form, n and the shape deviation are Charlie's open calls.

### What the r1 outline missed (now in OUTLINE_r3)
| Gap | OUTLINE_r3 section |
|---|---|
| Lead timestamp undefined (back-dated vs hold-confirmed) | §5a, both definitions, Charlie picks |
| No false-alarm metric | §5b |
| Step task only (best case) | §4 slow-onset / self-paced condition |
| Assist-induced adaptation not designed for | §5e catch trials, sized |
| Single-session go/no-go | §1a, sized |

### Where my ideas slot in
| Idea | Where | Tag |
|---|---|---|
| Idea 2, matched FAR | OUTLINE_r3 §5b, §7 FAR sim | analysis/sim [can write now]; data [needs device / ethics / dataset] |
| Idea 3, catch trials (≥ 8 per half-session, pooled) | OUTLINE_r3 §5e, §5d model term | protocol/model [can write now]; running [needs device / ethics / dataset] |
| Idea 3, architecture (triggered; gate + confirmation delay) | OUTLINE_r3 §8 item 1 context; decision only | decision |
| Idea 1, benefit in assist terms | OUTLINE_r3 §8 item 9, one-line parked question | none (out of scope) |

**Open calls (Charlie's, not decided here):** Def A/B, offline vs real-time gate, E, Stage-1 n, Idea 1, planned-shape deviation (OUTLINE_r3 §8).

**Net:** with both timestamp definitions on the table, a sized go/no-go first, FAR, slow onsets and sized catch trials, the outline now tests the failure I rank first before spending on drift.
