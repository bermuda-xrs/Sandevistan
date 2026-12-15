I wrote no files, and the plan file was skipped too because you asked for a read-only session. The numbering below follows yours: your Q1 was my old #5, Q2 #2, Q3 #3, Q4 #1 and Q5 #8.

## 1. Next step: freeze r3 plus the errata, and add Charlie's recording

**What one recording can tell us:** mostly how the signals and the detector behave, not facts about the population.
- **Rise times in each condition** (step, self-paced, slow ramp). This is the biggest driver of power: 0.836 at 10 ms rise down to 0.012 at 80 ms (`row12_power_sim.md:59-63`).
- **Detector behaviour on real signals:**
  - miss rate against the 10% cap;
  - false onsets in rest windows (only a one-sided upper bound will be possible, `OUTLINE_r3.md:151`);
  - how often the baseline rest check rejects trials;
  - early IMU firing (`project_page.md:92`).
- **IMU onset bias against a reference.** This is what unblocks PR #2 round 3 (`project_page.md:102,104`; `charlie_todo_guide.md:82`).
- **Trial SD and, with one re-don in the session, a rough don SD.** Neither matters much: going from 10 to 40 trials only moves power from 0.70 to 0.73 (`OUTLINE_r3.md:48`).

**What it can't tell us:** the subject SD and the session SD. Those two set n (`r3_out.txt:73-76`).

**How it could mislead:** only if Charlie's own lead number gets used as evidence. A 90 ms result would tempt a relaxed plan; a 60 ms result would tempt abandoning it. To-do item 10 waits for "a real onset-latency number" before the margin call (`charlie_todo_guide.md:42`), so say in writing beforehand that this recording is **not** that number. A strap-lagged reference would also inflate the lead (see Q5).

**What would change the plan:** written down before recording. The cutoffs below are proposals taken from the row12 grid, and Charlie sets the final ones.
- **Self-paced median rise ≤ 20 ms:** judge the self-paced trials alongside step (power 0.668 at 20 ms, `row12:60`).
- **30–40 ms:** self-paced is a stress condition, with power 0.400 / 0.236 at 16×3.
- **≥ 80 ms:** this is a project-level question for Charlie, because it hits the "killer assumption" that EMG must beat the IMU (`project_page.md:133`).
- **Step miss rate > 10% on a clean bench:** fix the setup or detector before sizing anything.

**One extension:** if allowed, record 2–3 days with re-donning. That gives Charlie's own session SD. The session SD is the parameter that wrecks H2: P(both) falls from 0.639 to 0.113 when the session SD goes to 9 ms (`r3_out.txt:73,75`).

**Synthetic work: yes, exactly one piece, and I was wrong last time.** It's a check that the gate is valid, not more sizing. Run the boundary false-pass rate (true lead 68.67) of the protected 16×3 gate on exponential and linear slow-ramp bursts.
- Row12 used smoothstep bursts only (`row12:16`).
- The shipped `RampOnset` assumes a linear amplitude ramp (`detect.py:211-213`).
- The killed ML ramp method failed on **every** exponential cell, with false pass up to 0.145 (`failures_dead_ends.md:63`).

Whether `RampOnset` shares that failure is unknown, and a single recording can't estimate a false-pass rate. Drop the rest of §7 for now.

## 2. The pre-set self-paced rule

You're right that a "go" on step trials alone can approve a detector that fails in daily use. My answer is to let self-paced veto, but only on positive evidence that it fails, not on a failure to pass. Requiring a pass in both conditions is the "all conditions" trap that caps P(GO) near 0.40 (`row12:61`). The analysis is the same t on subject means, dated and Fact Checker-checked before any data. The proposed rule:
- **Self-paced 95% lower bound > 68.67 and misses ≤ 10%:** "GO (step and self-paced)".
- **Self-paced inconclusive** (lower bound ≤ 68.67, upper bound ≥ 68.67): "GO (best case only)". Self-paced then becomes the primary condition in Stage 2.
- **Self-paced 95% upper bound < 68.67, or misses > 10%:** **veto**, "NO-GO for daily use", whatever the step result. This is the same futility logic as option (ii) (`OUTLINE_r3.md:70`).
- **Also pre-set:** report per-trial rise time, so it's clear what "self-paced" actually produced.

**Caveat:** detector bias is −3 to −8 ms at slow rises (`row12:61-63`), so a false veto is more likely than 5%. I accept that, because a detector that is late on slow bursts is a real daily-use failure. The rate is unsimulated.

## 3. E vs my end-of-span test

You're right, and I concede. Stage 2 is defined as a stability claim (`OUTLINE_r3.md:25`), and a lead going from 90 to 75 ms would pass my test.

A version that keeps both: **fixed-sequence testing.** You test in a fixed order and stop at the first failure, which keeps the overall false-pass rate at 5% without splitting it.
1. **Device test:** the lead at the end of the span has a 95% lower bound > 68.67.
2. **Only if that passes, the stability test:** a one-sided bound on the *decline* over 14 days < E. Only declines hurt the device.
3. **Session-by-session changes:** report them descriptively and drop the all-4 conjunction, which is the main power drain (span 0.935 vs both 0.628, `r3_out.txt:63`).

Your 90→75 case would come out as "clears the gate on day 15, not shown stable". That's the honest result.

E is still needed and stays Charlie's, set before Stage 2 data exists. Both tests are unsimulated, and the sims have no between-subject drift (`r3_check.py:26`). Simulate them when Stage 2 is actually planned, not now.

## 4. Stage 1: switch to (iii)? Yes, provisionally, but it's Charlie's call

- **It matches the outline's own Stage 1 definition, "a single session"** (`OUTLINE_r3.md:24,36`). Option (ii) is really a small multi-day study (`stats.py:193-194`) that overlaps Stage 2.
- **Fewer visits and no multi-visit dropouts.** One dropout breaks `shape_ok` (`stats.py:175-176`). Even in the bad-SD case, (iii) needs 29–36 visits (`r3_out.txt:74-76`), against 48 for (ii).
- **The code reuse argument is weak.** (iii) uses the same `LeadStats` with `planned=(22,1)`: a parameter, not new code.
- **The real cost:** 16×3 is a protected value, and 16 subjects was Charlie's own decision (`project_page.md:101`). The deviation needs his explicit approval, written before any data. If he won't change it, (ii) is fine.

## 5. Encoder as the reference: I'm withdrawing my "pick it now"

**The sourced case is thin:**
- The outline asks for "encoder or mocap" (`OUTLINE_r3.md:141,148`).
- One dataset uses a rotary-encoder elbow angle (`progress_log.md:198`), but its details are unverifiable (`progress_log.md:190`).
- My "it's on the device" was wrong. A pivot encoder appears only in the Rev C design (`progress_log.md:2283`); nothing has been built (`charlie_todo_guide.md:50`).

**The strap-compliance risk is sourced only indirectly:**
- Schiele 2009 found offsets up to ±10 cm, including soft tissue and cuff slip (`progress_log.md:2292-2293`).
- The elbow centre shifts about 2 cm under biceps/triceps load (`decision_log.md:56`).
- Compliant transmission adds latency (`progress_log.md:2291`).
- No study measured the effect on onset timing (`progress_log.md:2286`).
- **Direction:** the encoder starts late, so the lead looks bigger, which pushes toward a false GO. The size is unknown.

**My proposal:** in Charlie's recording, log an encoder on a hinged brace together with an independent onset marker that doesn't go through a strap (e.g. a forearm lift-off switch; an unsourced idea). The encoder choice then becomes something the recording measures. Note that skin markers also have soft-tissue error (`progress_log.md:233`).

## Summary

**Where we now agree:**
- Freeze r3 plus the errata, and add Charlie's recording.
- Step trials are the formal gate, with a pre-set self-paced rule that can veto.
- Stage 2 needs a stability claim, so E survives.
- The encoder pick is premature.

**Where we may still differ:**
- **One synthetic run** (exponential/ramp boundary false pass): I now want it, because it tests whether the gate is valid, not sizing.
- **Stage 1:** I favour (iii); you favoured (ii).
- **The self-paced veto** should trigger on positive evidence of failure, not on a failure to pass.

**What I'd tell Charlie:**
1. Record yourself, with an adult present, and log in the decision log that it's allowed. Your rise times and the detector's behaviour are the data we need; your own lead number isn't.
2. Approve one small simulation that checks the gate on slow and exponential bursts.
3. Write the self-paced veto rule before any data exists.
4. Decide whether to drop 16×3 for a single-session cohort of 22. It's fewer visits and no dropout trap, but it changes a value you protected.