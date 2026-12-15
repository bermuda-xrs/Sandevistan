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

8 new tests fail on the old script (`results/pr13_tests_on_main_before_fix.txt`). Per-trial t50 logging is **not** added (Charlie's decision pending). Stated limits in `docs/t10-assist-arrived.md`: a 60 % step in the last 5 ms of the record, a 5 ms or longer burst, a spike on an already-high trace (which can turn a FAIL into a PASS) and a small random-walk residual still get through.

**False rejects (new cost; corrected in fix round 2).** The T0 check and the crossing-holds check are not scaled by the noise. Valid synthetic assists (5 seeds x 300 runs per cell) are INVALID from about 15 % per-trial sensor noise: with 10 repeats 3.6 % at 15 %, 12.5 % at 20 %, 27.1 % at 25 %, 49.7 % at 30 %; with 20 repeats 0.2 %, 2.6 %, 8.1 %, 14.8 %; 0 up to 25 % before (`results/fix2_false_reject_head.txt`). INVALID runs were seen at step/SD up to 32, not only 10-20. INVALID is not FAIL: repeat the run, preferably with 20 repeats.

**Mutation check, stated exactly (fix round 2).** In round 1 only 14 mutants were run and 16 of FC's 26 mutants of the new code survived, so "mutation-checked" was an overclaim. All guard thresholds are now pinned from both sides on noise-free traces; of FC's 40 mutants 38 are killed by the fast tests and 2 survive, both equivalent (4000 random traces, 0 status differences, `results/fix2_equivalent_mutants.txt`). Margins: record end at most 0.0908 of the step, T0 offset 0.0485 (4000 committed runs; the earlier 0.082 came from a separate draw).

## Checks
`ruff check .` clean; full suite 232 passed, 7 xfailed (py3.12 local, head 8210348); CI on the head: see the session report. FC check scripts rerun against this head: see the session report.

## Fix round 2 (FC PR15 round 1 minors)
- #13: false-reject region restated (above); margin 0.0908; the -30 ms ramp is rejected as non-causal from T0 (it reaches half of its final value about 20 ms after T0), not as an early reading; blind span (last 5 ms), the FAIL-to-PASS spike case and the T0-sample glitch are now stated; 18 new test cases pin every threshold.
- #9 nits (numcheck, no value changed, JSON gains keys only): the window-edge row reads 47.95 %; the stop-contact share is also given with the DROP edge lowered by U_t (8.97 to 11.77 % against 9.05 to 11.86 %); both assume exactly 59 released fault trials (INVALID replacements add exposures); the 33 x 10 line no longer says Charlie rejected it; logged data rate 0.84 MB/s (ASSUMPTION A21: 14 channels, 4-byte samples, 10 s record); IRB item 8 no longer lists a sham ratio that item 9 leaves open.
- #10 nits: EMG limit written as 400/9 Hz (about 44.44 Hz); the `ValueError` comes at `Harness.run`, not at construction; "pooled mean lead" (mean of subject means); the 20.001 Hz row (75.2 ms, -16.4 ms).
- The stale "README still says 24 ms" line is removed: the README already reads "about 19-20 ms without it".

🤖 Generated with [Claude Code](https://claude.com/claude-code)

