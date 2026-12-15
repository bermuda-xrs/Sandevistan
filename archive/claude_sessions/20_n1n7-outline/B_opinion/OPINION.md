# Session 20B: independent opinion (part 1)

Scope: EMG-driven elbow exo, force assist only. EMG's job is to detect movement onset earlier than kinematics, so assist can start sooner.
Sources read: TASK.md and /workspace/exo-failures.md (dead ends) only. Literature claims below come from memory, not checked, and are marked [UNVERIFIED]. There are no citations.

## Short answer

**The real bottleneck is #1, the onset lead. It is not a question of whether EMG fires first. The question is whether the lead stays large enough to be useful once three things are counted: causal filtering, a false-alarm rate matched to the kinematic detector, and the actuator's safety ramp limit.** #3 (assist-induced shift) is a close second, mostly because it shrinks #1 between the lab and real use. #2 and #4 are minor for an onset-only trigger.

Ranking: **1 > 3 > 2 > 4**

## Ranking with reasoning

### 1. EMG onset lead under causal filtering: the bottleneck
- It is the whole premise. If the usable lead is small, items 2–4 are problems in a product that has no reason to exist.
- The physiological lead (EMG before force or motion, "electromechanical delay") is real but modest, on the order of tens of ms [UNVERIFIED]. Most of that budget is easy to lose:
  - **Causal envelope filtering adds group delay.** A low-pass envelope at a few Hz can add delay of the same order as the lead itself. An offline zero-phase filter hides this.
  - **The noise margin on the threshold.** An EMG detector needs a threshold above rest noise, so with slow or exponential bursts it fires well after the true onset. The dead-ends log already shows that detector bias depends on rise time and SNR (+10.41 ms at a 10 ms rise, −10.75 ms at SNR 3, synthetic). It also shows that a ramp-model estimator failed on every exponential cell.
  - **The comparator is not weak.** A gyro detects angular velocity, not angle, has low noise, and can use a low threshold. Lead "over kinematics" depends heavily on how good the kinematic detector is allowed to be. The log shows the IMU template detector's bias ranges from −49 to +271 ms on out-of-family motion, so the baseline itself is not settled either.
- **The lead's value is capped by the torque ramp.** The safety work (B9 10° drop limit; ramps around 40 N·m/s were rejected) suggests the assist torque is rate-limited. Torque gained from a lead Δt is at most about ramp × Δt: 30 ms × 20 N·m/s ≈ 0.6 N·m, which may be below transparency and friction error. That is a ceiling on benefit that no amount of better detection can raise.
- It is also the hardest of the four to *measure*. The log says only recorded motion with a known onset can settle detector bias, and the gate (68.67 ms) is still being fought over at the ±10 ms level.

### 3. Assistance-induced EMG shift: second, and it feeds into #1
- For an onset-only trigger, the first burst of a movement happens before assist starts, so the closed-loop "assist changes its own input" effect is smaller than for proportional EMG control.
- The real threat is **adaptation across trials**. Users who learn that the exo helps tend to lower their agonist drive [UNVERIFIED; reported for other exos]. That gives lower burst amplitude and slower rise, which means a later threshold crossing and lower SNR. Those are exactly the conditions where the log shows detector bias moving. So a lead measured with assist off, or in early trials, can overstate the lead in use.
- Secondary effects: motor and PWM artifacts and cuff-pressure electrode movement once assist starts. These matter for repeated or continuous movements, not the first onset.
- It ranks below #1 because it can only shrink a lead that must exist first, and because it can be designed around (see Idea 3).

### 2. Cross-day drift: minor for onset-only
- Electrode placement, skin impedance and fatigue change gain and noise from day to day. But onset detection only needs "burst vs rest" contrast, and an adaptive threshold (rest baseline + k·SD, recomputed from a few seconds of rest at don) takes most of this out.
- What remains: drift in rise shape and SNR changes the detector bias (same mechanism as #1). So drift matters only through #1.

### 4. Cross-user transfer: least
- An onset trigger normalised to each user's own rest noise is largely user-agnostic. A per-user calibration costs a few seconds.
- Users with low SNR (adipose tissue, weak biceps) are again a #1 problem in disguise. Transfer becomes serious only if the design moves to learned or proportional models.

## Non-obvious ideas

### Idea 1: Gate on "assist impulse gained", not ms of lead
- **Claim:** the project's figure of merit should be the extra torque-time (N·m·s) or extra torque at a fixed time after kinematic onset that the lead buys under the *actual* safety ramp limit and actuator bandwidth, not lead in ms. A lead that beats the gate can still be worth almost nothing if the ramp limit binds.
- **Key assumption:** the safety ramp-rate or current limits bind during the first ~50–100 ms after onset, so benefit ≈ ramp × lead and stays small.
- **Cheapest falsifying test (desk/bench sim, no people):** take the existing B9 drive and arm model. Use the same min-jerk elbow flexion, triggered at kinematic onset and at kinematic onset minus the claimed lead. Compare delivered arm torque and impulse at, for example, 50/100/150 ms. **Falsified if** the gain is clearly above a pre-set meaningful level, for example above the device's transparency or friction error (state the number before running), which would mean the ramp limit is not what limits the benefit. Watch the torque basis (device vs arm), per the log.

### Idea 2: Compare detectors at matched false-alarm rate (lead-vs-FAR curve)
- **Claim:** "EMG leads kinematics by X ms" means nothing without each detector's false-trigger rate. A gyro detector with its threshold lowered to the EMG detector's false-alarm rate may close much of the gap. Report the paired trigger-time difference (EMG trigger − IMU trigger, same trial, both causal) as a function of false alarms per minute at rest and during non-target arm motion. A side benefit: a paired difference between two *device* detectors does not need the ground-truth onset that the log says cannot yet be obtained, though it answers the product question rather than the physiology one.
- **Key assumption:** false triggers cost the same for both channels, and the IMU has enough headroom to lower its threshold.
- **Cheapest falsifying test (existing simulator, no people):** add rest segments and non-target-motion segments with realistic gyro noise and bias drift to the current synthetic generator. Sweep both thresholds and plot paired lead against FAR. **Falsified if** the EMG lead at matched FAR stays at or above the gate across a realistic FAR range, i.e. the advantage is not a threshold artifact. Use SeedSequence.spawn for seeds (see the seed-list bug in the log) and check false passes at the gate boundary, not just power.

### Idea 3: EMG only arms the trigger; it is never read while assist is on, plus catch trials to measure adaptation
- **Claim:** structurally remove the closed-loop part of #3. EMG fires the onset trigger only from an assist-off state. Once assist starts, only kinematics and torque sensing sustain and shape it, and EMG is ignored until the next rest period. What is left of #3 is then just across-trial adaptation, which can be measured cleanly with randomly interleaved **catch trials** (assist withheld, ~10–20%). Catch trials show whether the onset burst itself (amplitude, rise time, causal lead) shrinks as users learn to rely on the exo.
- **Key assumption:** the onset burst before assist is not itself reshaped much by anticipating assist. If users pre-relax because they expect help, this architecture does not save the lead.
- **Cheapest falsifying test (described; first run it in sim, then in a future protocol):** in simulation, feed the detector bursts with amplitude and rise time degraded by assumed adaptation levels (for example −20%, −40% amplitude; rise 10→40 ms). Find the degradation at which the causal lead falls below the gate. This tells you how much adaptation the design can tolerate before anyone is tested. In a later human protocol, compare causal lead on catch trials in early vs late blocks. **Falsified if** the late-block catch-trial lead drops below the gate (or below the Idea 1 "meaningful" level) while early blocks pass.

## What I'm unsure of
- Typical EMD and EMG-to-motion lead magnitudes for elbow flexion [UNVERIFIED].
- That users reduce agonist EMG when assisted by an exo [UNVERIFIED; my recollection is mainly from lower-limb exos].
- I am inferring that the safety ramp limit binds at onset from the dead-ends log, not from the current spec.
