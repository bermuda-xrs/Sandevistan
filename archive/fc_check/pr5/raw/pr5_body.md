Docs only: README.md, PLAN.md and one comment in `src/emg_onset_lead/detect.py`. No logic, test, threshold or protected-value changes. **All numbers are synthetic.** No recorded EMG was used.

These address Fact Checker's round-3 nits on PR #4 (`fix/emg-onset-robust`, merged as 67c4845):

1. **+20% noise floor.** At 1.6x the false-onset rate is 47/h. About 67% of that (31.5/h, synthetic) comes from the pre-existing path where the envelope is still above threshold at the commit. That path is outside `short_burst_peak`'s control. The docs used to say "about half".
2. **Burst-peak minimum, not a bound.** The docs used to say short bursts peak at ">= 2.7x at SNR >= 5". They now say this was one stream's measured minimum: 2.696x at SNR 5 / 40 ms (60 trials per cell, `default_rng(1)`, synthetic). It is not a guaranteed bound.
3. **65% detection bound.** The 40 ms / SNR 3 bound in `tests/test_emg_short_burst.py` is a loose regression guard. It catches a drop to about 60% or below, not small changes. Measured over seeds 0-9: 107-121/150 (synthetic).

Checks: `ruff check .` is clean, and `pytest -q` passes (94 passed, 7 xfailed) on Python 3.11 with `PYTHONPATH=src`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)