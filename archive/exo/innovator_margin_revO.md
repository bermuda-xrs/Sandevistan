# Innovator: margin ideas on S-N5 Bench C Rev O (D-2 = Option A), 2026-11-16
Ask (Seren): widen the catch-time and hold margins or shrink the STO step, without breaking T09, D-1 (6.304 clamp), force-assist-only, or the no-exact-parts rule. Nothing here is adopted; every number needs FC, every choice needs Charlie.

Scripts: `/workspace/inn/margin_revO_final.py` (main; output `margin_revO_final_out.json`, `margin_revO_final_run.txt`), `/workspace/inn/margin_revO_b.py` (wildcard cue numbers, `margin_revO_b_out.json`).
Model: HE's Rev I fault model, the same as Rev O §5c. θ'' = (k·T + Th − Mr·g·sinθ)/J, Th = Mr·g − k·T0, clamp start T0 = min(6.304, 7.899, 10/k), b_h = 0, 0.1 ms Euler, k scanned 0.4138–1.5862 (31 points).
Validation: the baseline reproduces Rev O. Drops at k_hi are 8.280 / 7.979 / 7.635° (e-stop / comm / EMG), catch time at 10° is 211.1 / 213.0 / 214.7 ms, hold deficit at 10° is 0.507 / 0.595 / 0.695 N·m, and the STO step is 5.241 / 5.336 N·m arm.
Additions to the model, all labeled:
- (a) Motor damping. Device joint torque = min(active + damping, T0), so the device never exceeds its pre-fault torque. |damping| ≤ 5.148 N·m joint (primary slip minimum), so damping alone never slips the primary or reaches the E trip (5.873).
- (b) The linkage conserves power, so joint speed = k × arm speed and arm damping = k² × joint damping. This is an **ASSUMPTION**. If k is not a kinematic ratio, the k-scaling changes.
- (c) Motor constants: Ke·N = 3.000 V·s/rad at the joint (36.65 V at 700 deg/s, `SN5_Shield_RevB1.md` §3.5a) and R_ll 0.6 Ω. These are only used to show the damping range is physically reachable. They are not a part pick.

## Leverage (what the hunt found)
- **Binding constraint.** The human model has b_h = 0 and a constant hold, so the arm's deficit integrates freely: speed at 200 ms is about 147 deg/s (e-stop, k_hi). Every margin in Rev O is bought by making the ramp slower. A slower ramp means a bigger STO step. That is the core contradiction: catch margin vs STO step.
- **What the design throws away.** The motor is already a viscous damper. A shorted winding gives about 15 N·m·s/rad at the joint (37.7 at the arm at k_hi, 2.57 at k_lo). Rev O discards it twice:
  - The ramp is current-controlled, and the current loop cancels back-EMF damping.
  - STO leaves the phases floating, so there is no damping after cut-in. §3c's "open-never-short" applies to the E-trip phase disconnect, but the same open state is what the e-stop and comm STO paths end in.
- **Graveyard and prior art.** Phase-short braking is standard. There is a servo "Category 0 with dynamic brake" ([Kollmorgen SDB](https://webhelp.kollmorgen.com/AKD2G/English/Content/AKD2G-S%20Install/e/fsm/fs2/AKD2S_install_22_08_00_SDB.htm), [Novanta DB with STO](https://drives.novantamotion.com/kb/dynamic-braking-implementation-guide-for-compatibi)). It also exists in exoskeletons: a three-phase short on e-stop ([US 2025/0379530](https://www.patents-review.com/a/20250379530-safety-device-method-emergency-braking-robotic-exoskeleton.html)) and controlled collapse by shorting the motor terminals ([US 12390390](https://patents.google.com/patent/US12390390)). **So the damping itself is not new.** What I did not find (weak evidence, 3 searches) is the use claimed here: matching the damping before and after STO so the ramp can be fast and the STO step disappears. The known failure mode is that a short gives no holding torque at standstill. That still holds, and the numbers below include it. The other known problem is the high braking torque at speed (the §3c bridge-diode case, 116.6 N·m at 700 deg/s with no resistor). It is answered by the slip cap and by rule 3 in Idea 1.

## Idea 1: short the phases through a resistor at STO (e-stop and comm only), sized so it cancels the STO step
**One sentence.** When STO cuts in, switch the motor phases onto a resistor instead of leaving them floating. The falling arm then drives the motor as a brake, and that braking torque takes over almost exactly the torque STO removed.
**Mechanism.** At STO the arm is already falling, at about 100 deg/s in the baseline. The braking torque b·ω appears in the same tick the active torque disappears. At joint damping 2.0 N·m·s/rad (arm 5.03 at k_hi) the two nearly cancel.
**Numbers (k_hi worst over the k scan, rates 20 / 20, STO 150 ms):**

| | Baseline Rev O | Idea 1, b_joint 2.0 | Idea 1, b_joint ≥ 3.7 (capped at slip min) |
|---|---|---|---|
| Catch time at 10°, e-stop / comm (ms) | 211.1 / 213.0 | **232.8 / 235.8** | 241.9 / 246.5 |
| Hold deficit allowed at a 200 ms catch (N·m arm) | 0.507 / 0.595 | **1.013 / 1.100** | 1.019 / 1.107 |
| Hold deficit allowed at a 220 ms catch | 0 (fails) | 0.371 / 0.455 | 0.458 / 0.542 |
| Largest one-tick arm-torque jump at STO (N·m) | 5.244 / 5.340 | **0.138 / 0.170** | 2.921 / 2.826 (upward) |
| Drop at 200 ms (°) | 8.280 / 7.979 | 6.913 / 6.648 | 6.522 / 6.221 |

Notes:
- The resistor for b_joint 2.0 is 3.90 Ω added to R_ll. That is only reachability; it is not a part.
- b_joint 2.0 is the sweet spot. More damping saturates at the slip cap and overshoots, giving an upward jump.
- 0.01 ms check: 241.87 / 246.44 ms at 3.7, the same as the 0.1 ms values.

**Required spec (no parts):**
1. On STO, e-stop and comm paths only, the phases are connected to a damping load, giving joint damping 2.0 N·m·s/rad (band to be set by FC/HE). This happens after STO is effective, never while the bridge can conduct.
2. |damping torque| ≤ 5.148 N·m joint.
3. **Open wins.** Any E trip or phase-disconnect command opens the phases and overrides the damping. §3c stays as it is for the E path.
4. Damping is released after a set window, or when the arm is still.
5. Per-pole state is monitored, as in §3c.

**Tradeoff and cost.**
- One more switched path per phase plus resistors. Mass is small but unknown (guess: grams, not tens of grams).
- A failure mode to cover: a stuck-closed short in normal use means a drive overcurrent and drag. It must be detected at power-on, like P1.
- After the catch, the user feels drag of 2.63 N·m at 30 deg/s (b_joint 2.0, k_hi) until the window ends.
- The step cancels **only while the arm is falling**. If the user is already holding, the user still takes the full 5.24 N·m. So Idea 1 fixes the dummy-arm P10 number and the drop, but not the worst-case felt step.

**What it breaks.**
- The §3c wording "open-never-short" has to become "open-never-short on the E path; short-through-load after STO on e-stop and comm".
- P9 and P10 need a damping and timing check.
- EMG path: leave it out. Engaging the short after the EMG ramp ends gave an 8.16 N·m upward jolt in my run, because the arm is already moving.

**Strongest objection and answer.** "A short has no holding torque, so the arm still falls." True, and it is in the numbers. The gain is +21.7 / +22.8 ms of catch time and twice the hold deficit, not a lock. Without a catch, the arm keeps lowering, at a terminal speed of about 114 deg/s at b_joint 2.0.
**Kill assumption and cheapest test.** The damping must be real at the arm through the gear and limiter, at about b_arm 5 N·m·s/rad. Test: short the phases of the existing actuator through a resistor decade, back-drive the output at 30–150 deg/s with a drill and a torque sensor, and read torque vs speed. That takes about an hour on the bench, with no person involved.

## Idea 2 (main pick): ramp the motor voltage, not the current, then short the phases with the same damping. Raise the e-stop and comm rate to about 40 N·m/s, and the STO step falls to 0.5 N·m
**One sentence.** If the stop ramp lowers the motor voltage instead of holding a current, the motor's own back-EMF damps the fall during the ramp. With the same damping kept after STO, the ramp can be twice as fast, so almost nothing is left to cut at STO, and the arm still falls more slowly than today.
**Mechanism.** In voltage mode, torque = KtN·(V − KeN·ω)/R. The −ω term is free damping that the current loop was cancelling. A fast ramp normally fails B9 because the deficit builds early. With damping, the arm speed is bounded by deficit/b, so the ramp rate stops controlling the drop. That dissolves the slow-ramp-vs-big-step contradiction instead of trading along it.
**Numbers (worst over the k scan; "fast" = e-stop 39.93 / comm 40.74 N·m/s, which leaves 0.5 N·m arm at STO 150 ms):**

| | Baseline Rev O | I2, b_joint 3.7, rates 20 | **I2, b_joint 3.7, fast** | I2, b_joint 15 (shorted winding, no resistor), fast |
|---|---|---|---|---|
| Catch time at 10°, e-stop / comm (ms) | 211.1 / 213.0 | 293.3 / 294.8 | **257.6 / 259.1** | 348.9 / 349.3 |
| Catch time at 10°, EMG (rate 50 unchanged) | 214.7 | 292.5 | 292.5 | 373.7 |
| Hold deficit at a 200 ms catch (N·m arm), e-stop / comm | 0.507 / 0.595 | 2.647 / 2.669 | **2.058 / 2.099** | 2.764 / 2.765 |
| Hold deficit at a 220 ms catch | 0 | 1.995 / 2.019 | 1.271 / 1.314 | 2.183 / 2.184 |
| STO step (N·m arm) | 5.241 / 5.336 | 5.241 / 5.336 | **0.500 / 0.500** | 0.500 / 0.500 |
| Drop at 200 ms (°) | 8.280 / 7.979 | 3.505 / 3.412 | 5.713 / 5.609 | 2.838 / 2.786 |
| Lowering speed with no catch at all (deg/s, k_hi) | free fall | 61.5 | 61.5 | 15.2 |

- **Tolerances (b_joint 15, fast):**
  - Rate +5% with STO at the early edge (148 / 142 ms): catch time 343.5 / 343.1 ms, step 0.158 / 0.568.
  - Rate −5% with STO at 150: step 0.975.
  - Rate −5% with STO at 160: step 0.373 / 0.361.
  - The worst step in the tolerance band is 0.975 N·m arm, against today's 5.54 / 5.81 P10 limits.
- 0.01 ms check: 348.89 / 349.32 ms, against 348.9 / 349.3 at 0.1 ms.
- **T09 / D-1:** the clamp is still 6.304. E-stop and comm still have STO at 150 ms. The EMG path is unchanged at rate 50, and active torque is ≤ 0.5 at 169.8 ms. With the fast ramp, active torque on e-stop and comm reaches 0.5 N·m by STO itself.
- **Torque at the start of the ramp:** if the initial voltage is taken from the live current loop's last output, there is no step at handover. If it is a fixed value, winding resistance over 0–40 °C gives +8.53 / −7.29% start-torque error, which is 0.85 / 0.73 N·m at a 10 N·m start.

**Required spec (no parts):**
1. The stop ramp on all three paths is a terminal-voltage ramp from the live operating point, so effective joint damping during the ramp is ≥ 3.7 N·m·s/rad.
2. After STO, or after the EMG ramp ends, the phases are shorted through a load giving the **same** damping (±X, set by FC), so there is no damping step.
3. |damping| ≤ 5.148 N·m joint, open wins, release window, per-pole monitoring: all as in Idea 1.
4. The e-stop and comm rates are chosen for step ≤ 1.0 N·m arm across ±5% and the 142/148–160 ms band.

**Tradeoff and cost.**
- The independent ramp source can drop its current loop and current sensing. It still needs commutation, so it still needs rotor position. This is a guess about architecture, because the drive is unspecified.
- It costs the same switching path as Idea 1, plus a P9 rewrite: the rate tolerance becomes a voltage-rate spec, and torque depends on R(T).
- Drag after a fault until release, at k_hi: 4.87 N·m arm at 30 deg/s (b_joint 3.7). At b_joint 15 it is capped at 8.17 (slip min × k). That is heavy, so the release rule matters.

**What it breaks. These are the decisions for Charlie, not hidden:**
- (1) **T09 wording.** A passive damping torque that opposes motion is present while the arm moves. A literal "arm torque ≤ 0.5 N·m by 200 ms" fails while the arm is falling. In my EMG run it was about 8.6 N·m holding the arm at 200 ms (b_joint 3.7). It passes only if T09 means *driving* (active) torque.
- (2) **Force-assist-only.** During the ramp the device output contains a velocity term. It is passive physics, not motion scaling, but Charlie should rule on it.
- (3) §3c "open-never-short" changes, as in Idea 1.
- (4) Every Rev O P9/P10 number changes. The STO-window lower edges become irrelevant, because catch time stays ≥ 257 ms everywhere.

**Strongest objection and answer.** "Damping makes the arm hard to move after a fault, and at high speed it is a brake on the user." Answer: the torque is capped at the slip minimum, 8.17 N·m arm at k_hi, below Rule B's 10 N·m. Open wins on the E path, and the short is time-limited. The drag is real, and that is the price.
**Kill assumption and cheapest test.**
- Kill assumption 1: Charlie or FC rule that T09 counts passive torque. Test: a document read of T09's source text. This takes minutes.
- Kill assumption 2: damping through the gear and limiter is about b_joint ≥ 3.7. Test: the same drill bench as Idea 1.

## Wildcard (shaky): use a small fast "cue" dip at fault onset to trigger the stretch reflex earlier
**One sentence.** The 200 ms catch looks like a voluntary-reaction number. Elbow stretch responses start at 20–45 ms (short-latency) and 50–105 ms (long-latency), with voluntary responses at 120–180 ms ([Pruszynski 2011](https://journals.physiology.org/doi/full/10.1152/jn.01052.2010)). A slow 20 N·m/s ramp may be too gentle to trigger them, and the long-latency response is absent for perturbations shorter than about 35 ms ([Lewis 2005](https://pubmed.ncbi.nlm.nih.gov/15654583/)). So a deliberate small dip at onset might make the human catch sooner.
**Numbers (`margin_revO_b.py`; dip over 10 ms at onset, then the normal ramp):**
- Cost under today's model: a 0.5 N·m dip raises the 200 ms drop to 9.80 / 9.45 / 8.51°. It only pays if the catch comes at or before 189.9 / 190.0 / 194.3 ms.
- A 1.0 N·m dip needs a catch at or before 180.3 / 180.6 / 189.1 ms.
- So the dip must buy at least 10–20 ms of earlier catch.

**Why shaky.** No source shows that a ramped support loss at the elbow gets a faster catch from an onset dip. Under B-A15 it only hurts.
**Kill assumption and test.** Catch latency must depend on the onset profile. Test: a literature check by Researchy on catch latency under ramped vs stepped support removal. Human testing is not proposed.

## Banned list (obvious levers; numbers so you can see the bar)
- **Later STO.** At rate 20, STO at 160 / 175 / 185 / 195 ms gives catch times of 214.1 / 217.8 / 219.7 / 221.1 ms (e-stop) and 216.3 / 220.2 / 222.2 / 223.7 ms (comm), with steps 4.92 / 4.45 / 4.13 / 3.81 (e-stop). It works a little, but at 195 ms the T09 margin is 5 ms.
- Slower ramp (bigger step), faster ramp (fails B9), and a lower clamp (touches D-1).
- Shorter detection, a faster loop, choosing a k that passes, a mechanical brake (adds mass; 1.5 kg is already over), a gravity spring (adds mass), or "verify the human model" (Researchy's job, not an idea).

## Kill log
- DB engaged on the EMG path after the ramp ends: killed. It causes an 8.16 N·m upward jolt.
- I1 at b_joint ≥ 3.7: dominated by 2.0. Saturation gives a 2.9 N·m upward jump for +9–11 ms.
- I2 at rates 20 without the fast ramp: it keeps the full 5.24 / 5.34 step. Kept only as a reference column.
- Fixed-voltage start: replaced by taking the start point from the live loop, because of the 0.73–0.85 N·m handover step.
- Late-fast "hold-then-drop" ramp shape: killed. It only moves the step into the last few ms, and the human still gets a fast unload.
- Active software damping in torque mode: killed. It is a velocity-feedback torque from an energized drive, which is worse for force-assist-only than passive back-EMF, and the comm logic may be hung.

## Research log
- Rev O §5c, §3c and the JSON key `revO` (read in place).
- `SN5_Shield_RevB1.md` §3.5a: Ke·N from 36.65 V at 700 deg/s, and the bridge-diode braking case.
- DB with STO: [Novanta](https://drives.novantamotion.com/kb/dynamic-braking-implementation-guide-for-compatibi), [Kollmorgen SDB](https://webhelp.kollmorgen.com/AKD2G/English/Content/AKD2G-S%20Install/e/fsm/fs2/AKD2S_install_22_08_00_SDB.htm), [Kollmorgen S300/S600 Cat 0](https://www.kollmorgen.com/sites/default/files/public_downloads/S300_S600_Stop_E-Stop_App_Note.pdf), [ORMEC TN038](https://www.ormec.com/Portals/ormec/Library/Documents/Controllers/Orion/TechNotes/tn038.pdf).
- Exoskeleton and robot prior art: [US 2025/0379530](https://www.patents-review.com/a/20250379530-safety-device-method-emergency-braking-robotic-exoskeleton.html), [US 12390390](https://patents.google.com/patent/US12390390), [US 9114536](https://exa.ai/library/legal/patent/gtf4s1zs127), [US 11858128](https://exa.ai/library/legal/patent/mhqhwk5c6cb).
- Reflex timing: [Pruszynski 2011](https://journals.physiology.org/doi/full/10.1152/jn.01052.2010), [Lewis 2005](https://pubmed.ncbi.nlm.nih.gov/15654583/)00240-6).
