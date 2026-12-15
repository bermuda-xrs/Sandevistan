# ML ramp-model EMG onset fit: row-12 kill test says KILL (synthetic, research only)

## Result
**KILL.** **Scope: this implementation, on this seed set and grid (SNR 3 and 5, white noise).** It is not a verdict on ML ramp-onset methods. Under the agreed rule (false pass at 68.67 ms with a one-sided 95% Clopper-Pearson lower bound above 0.05 in any cell), **12 of 20 cells** fail. Every number here is SYNTHETIC: 1000 studies per cell, 16x3x10, fixed SeedSequence tree.

| Group | Lead bias (ms) | False pass @ 68.67 | Cells killed |
|---|---|---|---|
| Exponential, rise 10–80 ms, SNR 3/5 | +0.70 to +1.39 | 0.083–0.145 | 10 of 10 |
| Smoothstep, 10 ms rise, SNR 3/5 | +0.42 to +0.65 | 0.069–0.079 | 2 of 2 |
| Smoothstep, 20–80 ms, SNR 3/5 | −0.74 to +0.11 | 0.026–0.051 | 0 of 8 |

- Worst cell: exponential, 80 ms, SNR 3, 145/1000 = 0.145 (0.124–0.168).
- With perfect EMG onsets the same studies give 0.044, so the gate is not the cause.
- **Cause of the early reading** (Fact Checker diagnostic, SYNTHETIC; `docs/ml-ramp-onset-results.md`, "Why it fails"): the two smoothstep 10 ms kills come from the filter/delay step (band-pass, whitener, delay subtraction), because without it those bursts read late. Only exponential 80 ms is shown to be shape-driven. Exponential 10 and 40 ms are mixed, and 20 and 30 ms were not in the diagnostic.
- Power at 74.67 ms is 0.875–0.944 in the killed cells, but the same bias inflates it.
- The full per-cell tables (bias, spread, power, false pass, CP intervals) are in `docs/ml-ramp-onset-results.md`.

## What changed
- `scripts/ml_ramp_onset.py`: the estimator (AR whitening, then a maximum-likelihood ramp fit).
- `scripts/ml_ramp_row12_sim.py`: the kill-test sim (simulate / score / report).
- `scripts/ml_ramp_row12_checks.py`: oracle floor, Holm context, fitted parameters.
- `tests/test_ml_ramp_onset.py`: 10 tests.
- `docs/ml-ramp-onset-results.md`: results, disclosures, sources, limits.
- `scripts/refine_wait_sd.py` and the README lines on the 0.1 s wait: 24 ms (no script) replaced by a reproducible figure. Same change on the S2 and S5 branches.

## Not changed
`src/` and all protected values: 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s / 12-SD baseline, 16x3 `PLANNED_SHAPE`.

## True onset
First crossing of 10% of the plateau excursion, the same for both shapes and fixed before any gate result. Post hoc, P = 0.50 has no killed cells, but it reads low in every cell and only 1 of 20 cells reaches 0.8 power. It is not proposed.

## Citation caveat
Staude 2001 (doi:10.1109/10.959325) is about kinematic signals. I read its abstract and that of Staude et al. 2001 (doi:10.1155/S1110865701000191), and neither full text (Staude et al. 2001 is volume 2001, issue 2, article 867853). A page or equation for a ramp profile was **not found**, so the ramp model is not attributed to Staude's published equations.

## Tests
Full suite: 104 passed, 7 xfailed. Ruff clean.

🤖 Generated with [Claude Code](https://claude.com/claude-code)


---
For Fact Checker review. Do not merge until Charlie approves. Numbers are SYNTHETIC where labelled.
