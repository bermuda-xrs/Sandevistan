## Why it fails
- The model is a straight ramp. On an exponential burst the fit starts early (mean start error −1.5 to −3.4 ms) and its 10% crossing is 0.8–1.5 ms early, so the lead reads 0.7–1.4 ms high. At 10 ms smoothstep the crossing is 0.5–0.7 ms early.
- A bias that small is enough. The spread across studies is only 0.27–0.46 ms, and the analytic one-sided t false pass is 0.072 / 0.086 / 0.147 at a bias of +0.42 / +0.65 / +1.39 ms. The simulated values are 0.069 / 0.079 / 0.145 (`out/audit.txt`).
- The gate itself is not the cause. With perfect EMG onsets on the same studies, false pass is 0.044 (no error) or 0.042 (simulated IMU error).
- Smoothstep at 20–80 ms survives: bias −0.74 to +0.11 ms, false pass 0.026–0.051. "Unbiased" holds only for that shape and range.
- On a linear ramp, where the model is right, the 10% crossing is +0.1 to +1.0 ms late (`prechecks.txt`). The early reading comes from the burst shape.
- Power in the killed cells (0.875–0.944) is inflated by the same bias and must not be quoted as a gain.

## Onset-definition sensitivity (post hoc, not the kill test)
Cells over the kill line by P (`out/audit.txt`): 10/20 at P = 0, 11/20 at 0.05, **12/20 at 0.10**, 5/20 at 0.25, 0/20 at 0.50. P = 0.50 is not a rescue. Choosing it after seeing this table would be tuning on the kill test, it reads late in every cell (−0.20 to −2.86 ms), and only 1 of 20 cells reaches 0.8 power.

## Checks
- An independent numpy gate agrees with `LeadStats` on 40,000 of 40,000 decisions. Studies 3 and 617 re-run bit-identically (`audit.txt`).
- Realised SD subject/session/trial 7.961/5.994/9.985 ms, subject mean 8.832 ms (design 8.907). Subject–session correlations are within ±0.013, so the old seed collision is absent.
- 96 of 480,000 trials are missed, the same ones in every cell. All 96 are rejected by the unchanged baseline rest check (`miss_cause.txt`). The largest per-study miss fraction is 0.0042 (cap 0.10).
- 32 of 960,000 IMU onsets are more than 100 ms off, all early (−1233 to −540 ms, `prechecks.txt`), consistent with noise triggers in the unchanged IMU detector. They are kept. They push the lead down, the safe direction.
- All 12 killed cells also have Holm-adjusted p < 0.05 (largest: smoothstep 10 ms SNR 5, p = 0.046).

## Process disclosures
- **Pilot:** 12 studies on seeds 100000–100011, outside the main run. I saw its bias and gate tables before the full run. The estimator did not change afterwards; only EMG-only columns were added to the report. The estimator's one fix (half-sample block-centre time) came earlier, from linear-ramp smoke tests.
- **Aborted start:** the first full-run launch was stopped for lint fixes before any shard finished. The run used a frozen copy of commit b175d36. `ml_ramp_row12_checks.py` (1c8c247) was committed before any full-run result.
- **Runtime:** pilot forecast about 95 min (12 studies in 68 s on 6 processes; console output only, not saved to a file). Actual: 6571 s (110 min), summed over shards in `run_full.log`, plus 4 min scoring (`out/score.log`).

## Sources
- Staude GH. "Precise onset detection of human motor responses using a whitening filter and the log-likelihood-ratio test." *IEEE Trans Biomed Eng* 2001;48(11):1292–1305. https://doi.org/10.1109/10.959325 (PMID 11686628). **Abstract read; full text not read.** The abstract is about kinematic signals (e.g. joint angle), not EMG. It supports the whitening + likelihood idea only.
- Staude G, Flachenecker C, Daumer M, Wolf W. "Onset Detection in Surface Electromyographic Signals: A Systematic Comparison of Methods." *EURASIP J Adv Signal Process* 2001. https://doi.org/10.1155/S1110865701000191. **Abstract read on the Springer page; full text not obtained (sign-in page).** It reports that detection depends on onset rise time, SNR and background activity, and uses a maximum-likelihood estimator as its reference.
- **Not found:** I could not verify in either paper a page or equation for a ramp amplitude profile. The ramp model is this repo's (`RampOnset`) with the whitening and arg-max changes above. Do not cite it as Staude's published equation, and do not read this kill as a verdict on Staude's own methods.

## Limits
Synthetic only: white noise, sustained bursts, minimum-jerk angle. No real EMG, no linear-ramp or other shapes at the gate, SNR 3 and 5 only, one AR order. The test covers the offline back-dated lead and says nothing about live detection delay. The incumbent `RampOnset` was not re-run under the P = 0.10 definition, so there is no paired comparison.
