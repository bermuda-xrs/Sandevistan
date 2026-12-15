# Real biceps EMG onset rise times (HS02) and harness sample rates — 2026-11-22 (KST)

**Revision 2 (2026-11-22, session 8), after Fact Checker's S2 verdict (PASS, `/workspace/fc_check/sessions_r1/S2_verdict.md`). `REPORT.md` is the unchanged original.** Wording only: no number in the original was changed or recomputed. Numbers marked FC come from Fact Checker's scripts; numbers marked s8 from session 8's scripts in `/workspace/claude_sessions/8_seedfix-prs/`. Changes are listed at the end.

## Answer
- **Band: not resolvable from HS02.** The data don't support "≤20 ms" or "≥30 ms". The nominal answer flips with the envelope cutoff. At this signal-to-noise ratio the method can hardly tell R = 20 from R = 30 ms: one rep at R = 20 reads below one at R = 30 with probability 0.56 (0.5 = chance, SYNTHETIC).
- **Headline measurement (REAL, 40 Hz envelope, n = 30 reps, one subject):** 10–90% span **median 20.0 ms, IQR 12.2–26.5 (width 14.2), range 4.0–56.0, SD 15.0**. As a smoothstep-equivalent full rise (span/0.6084, the simulation's "rise" R) that is a median of 32.9 ms, IQR 20.1–43.6. This is the raw reading and includes the filter and noise bias. It is **not** an unbiased rise time. **The 32.9 ms is a biased full-rise reading, not the simulation's true R:** on the same scale a near-step (R = 1 ms, SYNTHETIC, 40 Hz, reads 12.0 ms raw in §4) comes out as 19.7 ms (12.0/0.6084; `out/s2_fullrise_bias.txt`, s8; same figure in FC item #12). Only the §4 calibration maps a reading to R.
- **What can be said:** at 40 Hz, one common R of 20–60 ms is compatible with the REAL median; 1, 10, 80, 120 and 160 ms are not. The filter-free ML fit is compatible with 30–80 ms. Only R = 30, 40 and 60 pass both. The two disagree about the mix of reps (below), so this is a weak lean toward ≥30, not a finding.
- **Shape:** smoothstep and linear can't be told apart, and the envelope can't tell exponential apart reliably. The ML fit gives weak evidence against exponential.
- **Harness:** sample rates are now parameters and the defaults are unchanged. Commits eaceb3f and 31bf3c4 are on `feat/dataset-rates`, not pushed.

## 1. Data
- `/workspace/datasets/lucchetti/HS02.mat`, md5 934818ade5499703f411fe78aa71e858 (re-checked; matches `/workspace/datasets-results.md` §0). Biceps = row 5, label `BICEP`. EMG 1000 Hz, markers 125 Hz. 6 tasks × 5 reps = 30 reps. One healthy subject.
- Source: Lucchetti F. et al., 2025, "A Kinematic and EMG Dataset for Upper Limb and Hand Movement Analysis in Post-Stroke and Healthy Subjects", *Scientific Data* 12:1904, https://doi.org/10.1038/s41597-025-06174-3.
  - Sampling rates (125 / 1000 Hz): section "Instrumentation and subject preparation".
  - Start/End events come from a marker-velocity threshold, and raw EMG is provided: section "Technical Validation".
  - The copy read was the local HTML (`/workspace/datasets/lucchetti/paper/paper.txt`), which has no page numbers.
- Other rate cited: Rojas-Martínez M. et al., 2020, *Scientific Data*, https://doi.org/10.1038/s41597-020-00717-6 (2048 Hz). Taken from `/workspace/datasets-results.md` §b (dataset readme.pdf); I did not re-read it, and that file doesn't give the paper title, so none is quoted.
- **No published EMG rise-time values are quoted.** I did not search the literature, so there is no outside check on the numbers below.

## 2. Method
- **Envelope:** Butterworth order 2, 20–450 Hz band-pass, zero-phase → rectify → Butterworth order 2 low-pass, zero-phase, at 10/20/40/80/120 Hz. Same chain as FC's `rise1090` (`REPORT_powersim_r1.md`, appendix `fc_sim.py`), except that the plateau is the median over 0.2 s after onset. FC used the last 1 s, and real bursts have no such plateau.
- **Baseline:** median over Start −1.0 to −0.2 s. For rep 1 I also used the full pre-Start rest (the task's 1.27–2.74 s).
- **Coarse onset:** 10 Hz envelope > baseline mean + 6 SD for 30 ms. It only places the windows.
- **10–90%:** first sample ≥ 90%, then the last earlier sample ≤ 10%.
- **Shape fits:** smoothstep, exponential and linear, 4 free parameters each, window −250..+200 ms. Least squares on the 20/40/80 Hz envelopes (naive, and with the template passed through the same filter), plus a filter-free Gaussian ML amplitude fit on the band-passed signal.
- 40 Hz with a 0.2 s plateau was my planned primary because FC's primary cutoff is 40 Hz. It was not pre-registered.
- **What was run, all of it kept in `out/`:**
  - 5 cutoffs × 3 plateau windows
  - 7 fit methods × 3 shapes
  - 12 sensitivity variants
  - two SYNTHETIC calibrations. I added the second (300 trials/R) after the first (40 trials/cell) turned out too noisy to call a band.

Scripts → outputs: `rise_lib.py` (estimators); `rise_real.py` → `rise_real_{reps,fits}.csv`; `summarize_real.py` → `summary_real.md`; `sens_real.py` → `sens_real.txt`; `calib_synth.py`/`summarize_calib.py` → `summary_calib.md`; `shape_null.py` → `shape_null.md`; `calib2_synth.py`/`band_infer.py` → `band_infer.md`; `final_checks.py` → `final_checks.txt`.

## 3. 10–90% rise, REAL, by cutoff (n = 30, plateau 0.2 s)
Sources: `summary_real.md` §A; counts from `final_checks.txt` (a). Counts are ≤20 / between / ≥30 ms.

| Cutoff | Median ms | IQR | Range | SD | Counts, raw 10–90% span | Median full-rise equiv. | Counts, full-rise equiv. |
|---|---|---|---|---|---|---|---|
| 10 Hz | 45.0 | 38.2–60.5 | 26–185 | 36.6 | 0 / 1 / 29 | 74.0 | 0 / 0 / 30 |
| 20 Hz | 25.0 | 20.2–43.8 | 14–107 | 19.9 | 8 / 11 / 11 | 41.1 | 0 / 4 / 26 |
| **40 Hz** | **20.0** | **12.2–26.5** | **4–56** | **15.0** | **16 / 7 / 7** | **32.9** | **8 / 6 / 16** |
| 80 Hz | 10.0 | 5.0–18.5 | 3–40 | 9.4 | 25 / 4 / 1 | 16.4 | 16 / 6 / 8 |
| 120 Hz | 4.5 | 3.0–10.5 | 2–29 | 5.8 | 29 / 1 / 0 | 7.4 | 26 / 3 / 1 |

- **The cutoff alone moves the median tenfold and flips the band.** So does the definition: at 40 Hz the raw span's median is 20.0 ms (16/30 reps ≤20), while the full-rise equivalent is 32.9 ms (16/30 reps ≥30). FC/EB's simulated "rise" is the full smoothstep duration, so the full-rise column has the same *units* as their 10/20 vs 30/40/80 ms cells, but it is a biased readout (a near-step reads 19.7 ms) and must not be compared with those cells directly. Compare through the §4 calibration.
- Rep 1 only (n = 6, the documented rest): median 20.0, IQR 10.0–26.2. With the full pre-Start baseline: 20.5, IQR 11.0–27.0.
- Other choices (`sens_real.txt`, 40 Hz): onset k = 4/8/12 → 18.0/21.0/22.5; hold 15/60 ms → 20.0/21.0; coarse filter 6/20 Hz → 20.0/22.5; plateau 0.05/0.5/1.0 s → 15.5/23.0/21.5. These move the median by at most 4.5 ms. The cutoff moves it far more.
- Per-task medians (n = 5 each, 40 Hz): 39.0, 22.0, 14.0, 20.0, 23.0, 14.0 ms.

## 4. How far to trust those numbers (SYNTHETIC calibration)
Smoothstep bursts of known R, real HS02 burst and baseline spectra, each trial's burst/baseline ratio drawn from the 30 real ratios, 300 trials per R, same estimator (`band_infer.md`). Cells are median estimates; * = the REAL median lies inside the 95% range of a 30-rep SYNTHETIC median.

| Estimator | REAL median | R=1 | 10 | 20 | 30 | 40 | 60 | 80 | 120 | 160 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 Hz | 45.0 | 44.0* | 42.0* | 43.0* | 45.0* | 45.5* | 46.0* | 51.0* | 62.0 | 74.0 |
| 20 Hz | 25.0 | 23.0* | 22.5* | 23.0* | 26.0* | 28.0* | 32.0 | 40.0 | 51.0 | 61.5 |
| 40 Hz | 20.0 | 12.0 | 13.0 | 15.0* | 19.0* | 18.5* | 25.0* | 31.0 | 35.0 | 39.5 |
| 80 Hz | 10.0 | 8.0* | 8.0* | 11.0* | 12.0* | 11.0* | 13.5* | 14.0* | 15.0* | 13.0* |
| 120 Hz | 4.5 | 5.0* | 6.5* | 7.0* | 7.0* | 7.0* | 7.0* | 8.0* | 8.0 | 7.0 |
| ML span (no envelope) | 26.0 | 6.0 | 10.0 | 14.0 | 18.0* | 18.0* | 30.0* | 38.0* | 58.0 | 74.0 |

- A near-step (R = 1 ms) reads 44 / 23 / 12 / 8 / 5 ms at 10/20/40/80/120 Hz. **Most of the raw reading at low cutoffs is the filter, and at 80–120 Hz it is envelope noise.** Those cutoffs carry almost no information about R.
- Share of reps with R ≤20 (EM mixture over the grid; bootstrap 95% CI over reps | over 6 tasks): 40 Hz 0.61 (0.10–1.00 | 0.30–0.96); ML 0.19 (0.00–0.68 | 0.00–0.59). The two best estimators lean opposite ways and both intervals are very wide.
- Single-rep separation, R = 20 vs 30: 0.52–0.56 for all six estimators. R = 10 vs 80: 0.77 (40 Hz) and 0.76 (ML).
- Being inside a range means "not excluded", not "confirmed". I checked 9 values of R × 6 estimators with no multiplicity correction.

## 5. Envelope shape
- REAL fit quality (40 Hz envelope, naive): best-shape R² median 0.650 (IQR 0.558–0.699). Best-minus-worst shape R²: median **0.0034**, max 0.067 (`shape_null.md`). Example fits: `fig_shape_fits_rep1.png`.
- Median R² at 40 Hz (naive): smoothstep 0.6498, exponential 0.645, linear 0.6499. Reps won: 8 / 2 / 20 of 30 (`summary_real.md` §B).
- **Those wins are not evidence for linear.** In the SYNTHETIC 40-trial cells (span 24.3 ms, real-spectrum carrier) linear also won 27/40 when the truth was smoothstep and 25/40 when it was exponential (`summary_calib.md` §3).
- **Raw sign tests mislead.** Smoothstep beat exponential in 27/30 real reps (p = 8e-6), but the same method does that in 29/40 trials when the truth **is** exponential (Fisher p = 0.081 vs REAL).
- The one contrast that stands out is ML smoothstep vs exponential: REAL 24/30 against 15/40 under exponential truth (p = 0.0006; 63 comparisons, Bonferroni 0.036). Against smoothstep truth (24/40) p = 0.12, linear truth (23/40) p = 0.071. This assumes one span for all reps, so treat it as weak.
- The ML likelihood treats samples as independent, but the burst spectrum is narrow (median 55 Hz, `real_psd.txt`). Its absolute log-likelihoods are overstated; only the calibrated comparisons are used.
- Fitted spans are widely spread (ML best shape: median 28.0, IQR 4.0–68.0, some at the 200 ms grid edge). Some real bursts build slowly (task 3) and don't reach a plateau in the fit window.

## 6. Other things the data show
- **Burst/baseline envelope ratio (40 Hz): median 4.7, IQR 4.0–5.3, range 1.7–7.7** (`sens_real.txt`). The simulations use SNR 15·U(0.7,1.3). To first order it is the same quantity (the generator's plateau/baseline RMS is 15 × gain; FC item #23), so **the real data sit about 3 times below the simulated SNR: 4.7 against 15.** The session didn't re-run the gate at this level. Consequence for the harness (SYNTHETIC, per-trial lead-error SD, `SyntheticSource` 4x3x6 x 16 seeds = 1152 trials, 2000/150 Hz): **3.05 ms at SNR 15 -> 6.28 ms at SNR 4.7, on the same seeds (100-115).** On seeds 500-515 it is 3.01 -> 6.23 ms (the 6.23 is also in FC's `check_S2_out.txt` section H, the 3.05 in `out/final_checks.txt` (b)). All four use the old `SyntheticSource` seeding (31bf3c4). **With the seeding after #7 (main afafe8b) it is 3.10 -> 5.87 ms (100-115) and 3.06 -> 5.96 ms (500-515)**, so "roughly doubles" holds under both. Script: `/workspace/claude_sessions/10_pr-cleanup/scripts/snr_gap_same_seeds.py` -> `10_pr-cleanup/out/snr_gap_31bf3c4.txt`, `snr_gap_afafe8b.txt` (reruns s8's `snr_gap_same_seeds.txt`).
- **Biceps onset comes after marker Start in 28/30 reps** (median +271.5 ms, IQR 230–419; `rise_real.log`, `summary_real.md`). The unknown 69–112 ms EMG/marker misalignment can't account for the median. I don't know the cause; biceps may not be the first muscle in these tasks. It matters before HS02 is used for lead work: these trials don't show a positive biceps lead over `Events.Start`.
- **Seed collision in shipped code:** `SyntheticSource` makes session 0's offset exactly 0.75 × the subject offset (corr 1.0000, SYNTHETIC; `final_checks.txt` (c)). Same defect FC found in `fc4_study.py`/`ps_study.py`. Not changed here, because it would alter every default draw.

## 7. Harness change (branch `feat/dataset-rates`, commits eaceb3f + 31bf3c4, not pushed)
- `--fs-emg` / `--fs-imu` (defaults 2000/150), rate validation, clear errors for unusable rates, rates recorded in `summary.json`, README paragraph, 19 tests. Protected values and existing tests untouched. PR text: `PR_BODY.md`.
- Full pytest on clean eaceb3f: 113 passed, 7 xfailed on 3.11 and 3.12 (`pytest_commit.txt`). Base 504c035 on 3.12: 94 passed, 7 xfailed, so the xfails are not new. 31bf3c4 only edits the README and a test docstring/comment; after it I re-ran the new test file (19 passed on both) and ruff (clean), not the full suite.
- SYNTHETIC rate check (16 seeds × 72 trials, paired): mean lead-error shift vs 2000/150 is at most 0.14 ms at 1000/125, 2048/125, 2000/125 and 1000/150, and every 95% CI contains 0. Per-trial SD is 3–17% larger. 1 miss in 1152 at every rate, default included (`final_checks.txt` (b)). This check is at SNR 15 only. At SNR 4.7 FC's paired shift for 1000/125 is +0.64 ms (95% CI -0.25 to +1.52) with SD 7.12 against 6.23 ms (FC, `src_S2/snr47_paired.txt`).
- **The harness was not run on real data.** No loader ships, and the EMG/marker alignment is unresolved.

## 8. Caveats
1. One healthy subject, one electrode placement, six everyday tasks; reps are not independent subjects. Nothing here generalises to the planned 16×3 cohort or to stroke.
2. Calibration assumes smoothstep bursts with a flat plateau, stationary noise and a spectrum averaged over reps. Real bursts fluctuate and ramp, so real uncertainty is larger than the intervals above. The spectra come from the same 30 reps being judged.
3. Reps 2–5 use a 0.8 s pre-Start baseline. It was about as quiet as rep 1's (`explore.txt`), but only rep 1 follows documented initial rest.
4. `/tmp/venv-ci-3.11/3.12` had been wiped by a box restart. I rebuilt them (numpy, scipy, pytest, ruff; no editable install; `versions.txt`). Analysis used a separate venv.
5. Process limit: at most 2 processes were used before 03:15 KST. Later runs briefly used up to 6.

## 9. What would settle it
More subjects at higher burst/baseline ratio (for example explicit fast biceps contractions from rest), with the estimator, cutoff and band definition fixed beforehand. HS01 and ST01 are still blocked for download and I did not touch figshare.

## What changed in v2
| FC S2 item | Change |
|---|---|
| #12 (MISLEADING, minor) | 32.9 ms marked as a biased full-rise reading (Answer, §3) |
| #23, #30 | SNR gap stated (4.7 against 15; lead-error SD 3.05 -> 6.28 ms on seeds 100-115) with sources; rate check marked as SNR 15 only (§6, §7) |

Not addressed (outside the addendum, FC minor): #16 (the "compatible R" exclusions depend on the carrier and SNR used in the calibration), #10 (rep 1 baseline window), #6, #21, #22, #27. `PR_BODY.md`, `DONE.txt` and the branch README were brought in line by session 10 (2026-11-23), which also replaced the headline SD pair: v2 mixed seeds 100-115 and 500-515.
