Follow-up to #8, #9, #10 and #13 (all merged): the Fact Checker round-2 minors, in one PR. No protected value is changed. Everything numeric is SYNTHETIC.

## 1. #8: count-test docstring
The example "a spawned `SeedSequence` passed to `Generator`" raised `AttributeError`. It now reads `np.random.Generator(np.random.PCG64(ss))` with a spawned `ss`. Docstring only. The draw-count test is unchanged (its brittleness is disclosed and kept).

## 2. #9: sham schedule and INVALID re-runs (docs only)
- "Invalid trials are repeated" and "one fault trial per subject" contradicted each other. Phase B step 8 now says: INVALID found before any release: restart on the same subject (still unexposed). INVALID fault trial after a release: not repeated on that subject, the subject is closed and a new subject is enrolled, so the plan ends with 59 valid first-exposure fault trials. A drop in an INVALID trial still stops the study and counts as a failure of the zero-drop test.
- "One sham per fault trial" and "shams before and after the fault" were inconsistent. Step 4 now: each subject is randomised with equal chance to *fault only* or *one sham, then the fault*; a sham is never after the fault; the subject is not told how many releases to expect. Step 6: the session ends after the fault trial.
- A11 is restated as weaker under 59 x 1 (a sham-first subject who guesses that the second release is real is prepared, which favours a false pass; ASSUMPTION, not tested). New open item 9 for Charlie / FC (sham schedule; zero shams is the alternative). Not decided here.
- Unchanged: 59 x 1 design, fixed window, pass rule, all numbers. No new number: `ba15_numcheck.py` OK, `docs/ba15_numbers.json` unchanged, 44 numcheck tests pass.

## 3. #10: low IMU rate caveat
README: `--fs-imu` above 20 Hz runs with exit 0, only 125 and 150 Hz are tested. On the 2x1x3 run (seed 0, mean true lead 91.6 ms) the mean measured lead is 88.3 / 86.9 / 81.1 / 82.6 ms at 150 / 50 / 25 / 20.5 Hz. Six trials: it shows the lead can shift, not by how much. The numbers come from the new part 4 of `scripts/dataset_rates_check.py` (parts 1 to 3 unchanged).

## 4. #13: edge cases that slipped past the validity guard
Three new INVALID conditions in `guard()` (`scripts/t10_protocol.py`); t50 itself and the committed `docs/t10` outputs are unchanged (byte-identical, 0 of 4000 synthetic runs INVALID).

| FC round-2 item | Before | After |
|---|---|---|
| #10 60 % step at 551 / 560 / 590 ms, after the plateau window | PASS, t50 20.5 ms | INVALID: the last 50 ms differ from the plateau by more than 15 % of the step |
| #13 / #11 torque starts 30 ms before T0; random-walk noise | PASS (t50 21.5 ms) | INVALID: trace is more than 10 % of the step off baseline on the T0 sample. Random-walk noise, no assist: PASS 5 of 3000 and 7 of 5000 draws before, 0 and 1 now |
| #12 one-sample spike (8x the step) in one repeat | PASS, t50 10.0 ms | INVALID: the median of the 10 ms after the crossing is below 75 % of the threshold level |

8 new tests fail on the old script (`results/pr13_tests_on_main_before_fix.txt`); 14 mutants of the new code are all killed. Stated limits in `docs/t10-assist-arrived.md`: a 599 ms change, a 5 ms or longer burst, a spike on an already-high trace and a small random-walk residual still get through; the T0 check is not noise-scaled, so with 20 % per-trial sensor noise 42 of 300 valid runs (10 repeats) and 6 of 300 (20 repeats) are INVALID (0 before); INVALID is not FAIL. Per-trial t50 logging is **not** added (Charlie's decision pending).

## Checks
`ruff check .` clean; full suite 214 passed, 7 xfailed (py3.12 local); FC check scripts rerun against this head: see the session report.

Not in this PR: `README` still says "24 ms without the wait" (noted by FC, round 1 and 2).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

