# ML ramp-model EMG onset fit: row-12 kill test (ALL DATA SYNTHETIC)

**Verdict: KILL.** 12 of 20 cells have a false-pass rate at 68.67 ms whose one-sided 95% Clopper-Pearson lower bound is above 0.05. The rule needs only one. The worst cell is exponential, 80 ms, SNR 3: 145/1000 = 0.145 (0.124–0.168). All 10 exponential cells fail, and so do both smoothstep 10 ms cells. Do not use this estimator as a row-12 gate method.

No recorded EMG or motion was used. `src/` is unchanged, and so are all protected values: 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s / 12-SD baseline, 16x3 `PLANNED_SHAPE`.

## What was built
`scripts/ml_ramp_onset.py`:
1. Whiten the band-passed EMG with an AR(10) filter estimated on the baseline (Yule-Walker), scaled to unit baseline SD.
2. Model: amplitude 1 before t0, then 1 + (G − 1)·clip((t − t0)/R, 0, 1). Gaussian likelihood on 2 ms energy blocks.
3. (t0, R, G) is the likelihood arg-max: an FFT grid over every t0 (14 rises, 12 gains), then a continuous local search.
4. Reported onset: where the fitted ramp crosses 10% of its plateau, t0 + 0.10·R, minus the energy delay of band-pass plus whitener.

This differs from `RampOnset` in `src/`, which reports the posterior mean of the ramp start on the unwhitened band-passed signal.

## True onset (one definition, stated before any gate result)
The **first time the noise-free amplitude crosses P = 0.10 of its plateau excursion**, (a − 1)/(G − 1) = 0.10, for every shape. True lead is the true IMU onset minus that time. This is later than the row-12 sim's definition (the rise start), so these numbers are not directly comparable with that sim's uncorrected baseline table.

## Design
- **Shapes:** smoothstep of full duration R, and exponential 1 − exp(−t/tau) with tau = 0.6084·R/ln 9. Both have the same 10–90% span, 0.6084·R. "Rise" is R.
- **Cells:** 2 shapes × rise 10/20/30/40/80 ms × SNR 3/5. SNR is the plateau/baseline amplitude ratio, times the per-session gain U(0.7, 1.3).
- **Studies:** 1000 per cell, each 16x3x10. Subject/session/trial SD 8/6/10 ms. True leads 74.67 and 68.67 ms.
- **Seeds:** the fixed SeedSequence spawn-key tree of `scripts/row12_power_sim.py` (commit eb339a1, branch `sim/row12-power-seedfix`), root 20261122, studies 0–999. The design draws are identical to that script's (study 0, `prechecks.txt`). The drawn EMG time is used as the P-crossing instead of the ramp start.
- **Reuse:** noise and IMU onsets are shared by all cells, and each EMG fit serves both leads. Cells are therefore paired, so 12 kills are not 12 independent pieces of evidence.
- **Detection:** trigger, rest check and IMU onset are the repo's. The batch trigger equals `EmgOnsetDetector` (480 of 480 in `prechecks.txt`, plus a test). The fit reads the repo's causal window: trigger − 0.4 s to trigger + 0.1 s (last 1000 samples).
- **Gate:** `LeadStats.summarize` at its defaults.
- **Interpretation choices (mine, not in the task text):** P = 0.10, AR order 10, 2 ms blocks, the matched 10–90% span for the exponential, and the grid limits. One configuration was run; nothing was tuned on gate results.

## Results
