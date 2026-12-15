# Session 13 SCOPE: angle-detector risk

Written 2026-11-26 (KST), before any code. Constraints from Charlie (TASK.md): SYNTHETIC only, FORCE ASSIST only, no exact parts (requirements only).

## 1. What "angle detector" means here

I searched main (`afafe8b`), `/workspace/exo` (Rev C package, SN5 Bench C rules Rev U, Shield Rev B1), PR #9 (`docs/ba15-testplan` @ `58cce8d`), `exo/ba15_review`, `/workspace/exo-failures.md` and every `claude_sessions/*/REPORT*.md`. The phrase is used in two places:

| Where | What it is | Role |
|---|---|---|
| **PR #9 B-A15 test plan, §3 and trial score; Rev U B9** | The joint-angle measurement chain that decides **"drop past 10°"**: angle sensor (encoder) → sampling → zero reference → peak-drop and 10°-crossing logic → timestamps against fault onset → score (DROP / NO DROP / INVALID). | **Verification of safety requirement B9** (arm drop ≤ 10° after a fault ramp, with the B-A15 200 ms catch model). It is the instrument that decides pass/fail of the B9 human test and of the 117-cell dummy matrix. |
| main, `docs/row12_power_sim.md:129`, session 1 REPORT | `ImuOnsetDetector` (angle/IMU movement-onset detector) in `src/emg_onset_lead/detect.py`. | Reference onset in the EMG-lead measurement (row 12, 68.67 ms gate). Not in the fault/safety chain. |

**This session takes the first meaning**, because TASK.md defines it as "sensing joint angle / drop past 10 deg" and lists skew, quantization, encoder fault and false trip, which are all terms of the PR #9 measurement chain. The second meaning is a name collision; it is covered by sessions 1, 3, 5 and PR #2 and is out of scope here.

### Where it sits in the safety chain
Fault (e-stop / comm loss / EMG loss) → detection (0 / 3 / 50 ms) → device-side down-ramp (20 / 20 / 50 N·m/s, ±5 %) → STO (148–160 / 142–160 ms) → arm drops under gravity → user catches (B-A15: 200 ms) → **angle detector measures the drop and the catch time** → score against 10° (B9) → binomial pass rule (0 drops in 59 trials, Charlie 2b) → B9 verified or not.
So the angle detector does not act on the device at run time; it is the last link that turns a physical drop into a pass/fail verdict. A **missed detection** here is a false pass of a safety test. A **false trip** is a spurious DROP, and under the zero-drop rule one spurious DROP fails the whole test.
(On the device itself, the same joint encoder feeds the shield's ROM taper and speed limit, and "encoder fault → ramp to zero" is a Rev C fault path. That run-time use is noted, not quantified; see §5.)

## 2. Risks to quantify (all SYNTHETIC)

| # | Risk | Effect |
|---|---|---|
| R1 | **Quantization / resolution** of the angle sensor | peak-drop error; crossing-time error |
| R2 | **Sampling rate and phase** | peak missed between samples; crossing time late by up to one period |
| R3 | **Latency** of the angle path | crossing / catch time read late; drop at a fixed time read low |
| R4 | **Clock skew** between fault-onset and angle timestamps | catch time and "drop at 200 ms" shifted, either sign |
| R5 | **Noise** on the angle reading | max of a noisy trace biased up (false trip); speed-zero ("arrest complete") detection unstable |
| R6 | **Zero-reference error** (baseline before onset) | drop offset 1:1 |
| R7 | **Which angle is measured**: device joint angle vs the human forearm angle under the P+R interface offset | device angle change = k × forearm angle change (k = s_B/d, 0.41–1.59 at 100 mm, Rev C §3.7) |
| R8 | **Encoder faults**: stuck output, lost samples, gain (scale) error | drop under-read (missed detection) unless a plausibility check marks the trial INVALID |
| R9 | **Missed detection vs false trip trade-off** of the guard band (0.0263° in PR #9) and its plan-level effect under the 0-in-59 / 330-trial rule | per-trial and per-test error rates |
| R10 | **Using the repo IMU path at its 150 Hz default** for scoring | period 6.67 ms against a 1.905 ms margin (default quoted, not changed) |

## 3. Questions to answer
1. With PR #9's requirement set (≥ 15 kHz, ≤ 0.0031° step, latency ≤ 0.019 ms, trigger/release skew ≤ 0.019/0.038 ms), what is the worst peak-drop error and crossing-time error, and does the 0.0263° / 0.160 ms guard cover them?
2. How large can each error source get before a true drop past 10° is scored NO DROP (missed detection)? Give the requirement for each as a number.
3. What is the per-trial false-trip rate for arms that truly stop short of 10°, and what does that do to a 59-trial and a 330-trial test (zero allowed drops)?
4. How much noise (in LSB / degrees) can the peak-drop and speed-zero logic tolerate, and what filtering does the catch-time rule need?
5. If the score uses the device joint encoder alone, how wrong is the human drop at the Rev C offsets (46.3 mm and 100 mm)? Does joint + pivot angle remove it?
6. Which encoder faults does a simple model-based plausibility check catch, and which pass silently?

## 4. Method
- New branch `research/angle-detector-risk` from `origin/main`; draft PR to main for Fact Checker. Never merge.
- `scripts/angle_detector_risk.py`: (a) my own re-implementation of HE's B-A15 drop model (same inputs as PR #9 `scripts/ba15_numcheck.py`; PR #9 is not on main), checked against PR #9's published values (201.9048 ms, 9.69°, 165 °/s) in a test; (b) a SYNTHETIC catch model (ASSUMPTION: constant arrest torque from a catch-onset time) that gives true trajectories with known peak drops near 10°; (c) a measurement-chain model (quantization, sampling phase, latency, skew, noise, zero error, gain error, stuck / lost samples) and the PR #9 scoring logic; (d) P+R kinematics from Rev C §3.7 for R7; (e) exact binomial arithmetic for plan-level rates.
- Random draws use `numpy.random.SeedSequence(...).spawn` (failures log, 2026-11-22 seed bug); realised error components are checked against the design in tests.
- Output JSON in `results/` (not a wiped folder name), doc `docs/angle_detector_risk.md`, tests `tests/test_angle_detector_risk.py`. Every number in the doc comes from the JSON. At most 2 processes.

## 5. Out of scope
- The `ImuOnsetDetector` / EMG-lead pipeline and the 68.67 ms gate (name collision).
- Any recorded human data, any trial, any hardware choice or part (requirements only).
- Run-time device control: no position-control mode is studied or proposed; the run-time encoder-fault ramp is only noted.
- Changing any protected value, the B-A15 window (1a), the pass rule (2b), or HE's drop model. The human catch-time distribution (that is B-A15 itself).

## 6. Assumptions (all ASSUMPTION unless sourced)
- A1 The PR #9 drop model, governing cell (b) e-stop 21 N·m/s, STO 148 ms, hold 0, is the reference trajectory (HE / PR #9; SYNTHETIC).
- A2 Catch model: the user applies a constant arresting torque (swept) from a catch-onset time until speed reaches zero; "arrest complete" = speed zero (Rev U row 14 wording via PR #9).
- A3 Truth for "drop past 10°" = true forearm peak drop > 10°. The time channel is studied separately.
- A4 Noise is white Gaussian on the angle reading, levels swept in LSB; faults are injected one at a time.
- A5 The P+R relation dψ/dφ = k = s_B/d (derived from Rev C §3.7 geometry in the script and checked numerically).
- A6 PR #9 requirement values (15 kHz, 17-bit, 0.019 ms latency, skews, 0.0263°, 0.160 ms) are inputs, quoted from PR #9 head `58cce8d`, not re-derived.

## 7. Clarity check
The meaning is clear enough to proceed (TASK.md's own definition matches PR #9), and nothing conflicts with the constraints: the work is synthetic, adds no control mode, and names no parts. **Proceeding to step 2; no PAUSE.**
