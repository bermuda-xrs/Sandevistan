# Research: causal live EMG onset detectors, synthetic study (no production change)

Adds `research/causal_detectors/`: a SYNTHETIC-only comparison of live onset detectors with the current k = 6 / 30 ms hold detector. Nothing in `src/`, `tests/` or `scripts/` changes. Protected values are untouched: 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s / 12-SD baseline, 16x3 `PLANNED_SHAPE`.

## Findings (SYNTHETIC; `research/causal_detectors/results/digest.md`, `tables.md`)

- The gate does not move. `detect_lead_ms` is an ungated diagnostic under proportional control.
- 100 ms of the live EMG delay is the refine wait after the hold (trigger 69.4 / 60.6 / 50.9 ms, commit 169.4 / 160.6 / 150.9 ms after onset at SNR 3 / 5 / 15).
- At the production trigger's white-rest false-alarm rate (0.0062/min over 600 h), CUSUM, GLR, BOCPD and a 25 or 50 ms RMS alarm 36-40 ms earlier than the trigger (12.6-32.6 ms after onset). Shorter envelopes and TKEO gain 17-33 ms.
- The cost: at a +20% noise floor CUSUM (rho = 2), GLR and RMS reach 4.8-17 alarms/min, against 1.5 for the production trigger. BOCPD is 1.4 and CUSUM (rho = 3) is 2.1. A 5 ms, 5-SD transient trips the production trigger in 120/480 rest trials and the fast detectors in 372-435/480.
- Recommendation: no production change.

## Checks

- 27 research tests pass (Page recursion, brute-force GLR, BOCPD against numerical integration, causality). They are not in the default `testpaths`.
- The 8 Hz / 30 ms / k = 6 statistic equals the production hold sample on 500/500 rest segments.
- Repo suite: 94 passed, 7 xfailed. ruff clean.

## Limits

- Synthetic white noise only; no recorded EMG.
- The artefact test is this study's own, not part of the repo generator.
- Raised-floor targets and the artefact test were added after interim noise results.
- Commit-rate thresholds are tail extrapolations, and 5 of 13 miss the target on held-out rest.
- Raw output (571 MB) is not committed. One batch was regenerated bit for bit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
