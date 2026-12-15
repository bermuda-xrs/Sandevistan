# Faster causal EMG onset detectors for the live path. ALL SIMULATED NUMBERS ARE SYNTHETIC

**Revision 2 (2026-11-22, session 8), after Fact Checker's S5 verdict (PASS, `/workspace/fc_check/sessions_r1/S5_verdict.md`). `REPORT.md` is the unchanged original.** Wording only: no number in the original was changed or recomputed. Numbers marked FC come from Fact Checker's scripts; numbers marked s8 from session 8's scripts in `/workspace/claude_sessions/8_seedfix-prs/`. Changes are listed at the end.

Branch `research/causal-detectors`, commits `5ea067a` (code) and `748d3fa` (results), based on 504c035. Not pushed. No file under `src/`, `tests/` or `scripts/` changed, and no protected value changed.

Number sources (paths relative to the repo):
- **[D]** `research/causal_detectors/results/digest.md`, **[T]** `results/tables.md`, **[J]** `results/report.json`. All three are written by `run_sim.py report`.
- **[E]** `results/equiv.txt`, written by `run_sim.py equiv`.
- Raw data: `/workspace/claude_sessions/5_causal-detectors/out`.

## 1. Answer

1. **Nothing here changes the row-12 gate.** Under proportional control the gate is the offline back-dated lead against 68.67 ms. `detect_lead_ms` is an ungated diagnostic (README.md, "`detect_lead_ms` ... is a diagnostic and is not gated"). I read "cut live detect_lead_ms" as "cut the EMG detection delay inside it". A faster EMG detector makes `detect_lead_ms` larger.
2. **The 0.1 s refine wait is not live delay (corrected).** The production commit is exactly 100 ms after the hold [D], but no controller path waits for the commit. Proportional control does not use the onset time for torque. For triggered control, README lines 162-163 (at 748d3fa) say: "A triggered controller fires at the hold, so the 0.1 s refine wait is not in it." The wait is there for back-dated onset accuracy (README, "EMG onset"); at 150 ms rise, SNR 3 it cuts `RampOnset`'s per-trial SD from about 19-20 ms (20.02 / 19.24 on two generator seeds, `refine_s` = 0.5 ms) to about 14-15 ms (15.03 / 13.81 at 0.1 s), with a mean error within 1.6 ms either way (`scripts/refine_wait_sd.py` on this branch -> `10_pr-cleanup/out/refine_wait_sd.md`, SYNTHETIC). **The wait does not fix a bias.** FC's +37.10 -> +1.49 ms (`check_S5_out.txt` section 4) compares two estimators: at `refine_s` = 0 the detector uses the line-fit fallback at the hold, which reads about 36 ms late (FC S5 v2 N5). Reading the hold instead of the commit raises the ungated diagnostic `detect_lead_ms` by 100.0 ms at SNR 3, 5 and 15 [D]. **That saves no device latency.** As a flag the hold also has more false alarms, 0.0062/min against 0.00011/min at the commit [T], and gives no back-dated onset at that moment.
3. **The only latency-relevant saving is against the hold: 17-40 ms, and only for a triggered controller, which is not the default.** It was measured **on white noise**, at SNR 3/5/15 and at the production trigger's own white-rest false-alarm rate. The fast families save 36-40 ms: CUSUM, GLR, BOCPD and a 25 ms RMS all land there. The envelope or TKEO variants save 17-33 ms. `rms50` is at 36-37 ms. The four fast families differ from each other by about 1 ms at most, so this study does not pick a winner among them. That near-tie holds for white noise only; under one shaped-noise spectrum it breaks (4d).
4. **The saving has a price that white-noise matching hides** (the figures in this item are themselves for white noise and a white transient; see 4d for a shaped spectrum):
   - **Raised noise floor:** at +20%, CUSUM (rho = 2), GLR and RMS raise 4.8-17 false alarms/min, against 1.5 for the production trigger. BOCPD (1.4) and CUSUM rho = 3 (2.1) are close to production. Re-matched at +20% to the production *commit* rate, they still save 32-38 ms (CUSUM rho = 3: 36-38; BOCPD: 36-37).
   - **Artefacts:** a 5 ms, 5-SD transient in rest trips the production hold in 120/480 trials (and its commit in 31/480). It trips the fast detectors in 372-435/480. The slow 8 Hz envelope gives most of this protection, not the hold: shortening the hold to 10 ms moves 120 to 141, while a 20 Hz envelope with the same 10 ms hold gives 309.
5. **Recommendation:** change nothing in production. The 30 ms hold is protected and stays. If a live flag is ever needed, it should be a separate signal next to the production detector, and adding it is Charlie's decision:
   - **Lowest-risk option:** the same 8 Hz envelope with a 10 ms hold and a re-calibrated threshold (7.08). It saves 17-19 ms against the hold time on white noise (12.7 / 17.3 / 18.6 ms at SNR 3 / 5 / 15 in FC's shaped-noise test, 4d) and keeps the 5-SD artefact rate near production (141 against 120 of 480).
   - **Fastest option on white noise:** BOCPD or CUSUM rho = 3, about 38 ms, but only with an artefact rejector that this study did not build or test. **They are not equal beyond white noise:** in FC's shaped-noise test, after recalibration, CUSUM rho = 3 saves 42.5 / 39.8 / 38.3 ms and BOCPD 26.8 / 38.1 / 37.4 ms at SNR 3 / 5 / 15 (4d).
   - **Any threshold here needs recalibration on recorded rest.** White-calibrated thresholds do not transfer (4d).
   - Nothing here has been run on recorded EMG.

## 2. What was simulated

| Item | Value |
|---|---|
| Rest (false alarms) | `SyntheticSource` noise with the burst pushed past the record. 720 batches x 100 segments x (1 s baseline + 30 s rest) = **600 h**. Even batches calibrate, odd batches validate |
| Raised floor | First 40 batches, post-baseline noise x1.10 and x1.20 |
| Latency, main | `SyntheticSource` defaults (16 x 3 x 10, 40 ms smoothstep), seeds 0 and 1: 960 trials at each of SNR 3 / 5 / 15 (x U(0.7, 1.3) session gain) |
| Latency, rise time | FC's `fc_trial` (linear ramp, 10 and 150 ms), 300 trials per cell |
| Artefact | 480 rest trials + one 5 ms white-noise transient of 5 / 10 / 30 SD. **My addition, not in the repo generator** |
| Front end | Production's: 20-450 Hz order-2 Butterworth, causal, scaled by the 0.2-1.0 s baseline. The 1.0 s baseline is unchanged |
| Detectors | 13 (below). Parameters were set once and not tuned against latency |

Detectors: `env8_h30` (production trigger), `env8_h10`, `env20_h10`, `env40_h5` (shorter envelope and hold); `tkeo20_h10`, `tkeo40_h5`; `rms25`, `rms50` (short windows); `cusum_r2`, `cusum_r3`; `glr_w50`, `glr_w100`; `bocpd`.

Checks:
- 27 tests in `research/causal_detectors/test_detectors.py` pass. They cover CUSUM = Page's recursion, GLR by brute force, BOCPD against numerical integration, and causality by truncation for all 13.
- `env8_h30` at h = 6 is the production hold sample on 500/500 full rest segments [E]. Production was therefore run only where that statistic exceeds 6.
- One noise batch (400) was regenerated with the committed code and matched bit for bit; the other 719 were not re-checked.
- The repo suite passes (94 passed, 7 xfailed) and ruff is clean.

## 3. Production baseline (SYNTHETIC) [T]

| Rest condition | Trigger (hold met), per min | Commit (reported onset), per min |
|---|---|---|
| White, 600 h | 0.0062 (222 alarms; 111 in each half) | 0.00011 [0.00003, 0.00028] (4 alarms) = 0.0067/h |
| +10% floor | 0.194 [0.17, 0.21] | 0.0085 [0.005, 0.014] |
| +20% floor | 1.47 [1.4, 1.5] | 0.196 [0.18, 0.22] |

Equal counts in both halves (111/111 and 2/2) looked suspicious. I checked: 720 distinct batch hashes, the commits sit in different batches (112, 624 and 269, 295), and the unrounded minutes differ. It is coincidence.

Comparison with FC's 4 in 499 h = 0.008/h at 1.6x (`/workspace/fc_check/pr4/r2/analysis_noise_combined.txt`): consistent on white noise. My +20% commit rate (0.196/min = 11.8/h) is below FC's 47/h. The two estimators differ: FC rejects every trigger and keeps scanning a 10-minute stream, so one unlucky baseline can fire many times. Mine is time to first alarm in 30 s segments with a fresh baseline. I did not reproduce FC's number.

| Cell | Trigger latency | Commit latency | detect_lead_ms (IMU commit - EMG commit) | IMU trigger - EMG trigger |
|---|---|---|---|---|
| SNR 3 | 69.4 (7.1) | 169.4 (7.1) | 507.6 (16.3) | 61.0 (16.3) |
| SNR 5 | 60.6 (4.4) | 160.6 (4.4) | 516.4 (15.3) | 69.7 (15.3) |
| SNR 15 | 50.9 (2.5) | 150.9 (2.5) | 526.1 (14.9) | 79.5 (14.9) |

ms, mean (SD), 960 trials each. `detect_lead_ms` is large only because the IMU commit includes its own 0.55 s refine. The last column, trigger to trigger, is the more honest live lead.

## 4. Results (SYNTHETIC, WHITE NOISE, 40 ms smoothstep, repo generator)

4a-4c and every detector claim drawn from them are scoped to white Gaussian noise. 4d is the only shaped-noise result.

### 4a. Matched on white rest to the production trigger, 0.0062/min [D]

Latency in ms, mean (SD). FA = false alarms per rest-minute on the held-out batches. Every detector found 2880/2880 bursts with 0 early alarms.

| Detector | SNR 3 | SNR 5 | SNR 15 | FA white | FA +10% | FA +20% | 5 ms artefact, 5 SD |
|---|---|---|---|---|---|---|---|
| **env8_h30 = production** | 69.4 (7.1) | 60.6 (4.4) | 50.9 (2.5) | 0.0062 | 0.19 | 1.5 | 120/480 |
| env8_h10 | 52.2 (7.8) | 42.3 (4.5) | 31.9 (2.5) | 0.0059 | 0.15 | 1.1 | 141/480 |
| env20_h10 | 42.0 (7.6) | 33.8 (3.8) | 25.7 (2.1) | 0.0051 | 0.17 | 1.3 | 309/480 |
| env40_h5 | 37.7 (10.8) | 27.1 (4.4) | 18.6 (2.2) | 0.0060 | 0.14 | 1.0 | 391/480 |
| tkeo20_h10 | 41.3 (7.3) | 33.1 (3.9) | 24.9 (2.0) | 0.0065 | 0.17 | 1.5 | 415/480 |
| tkeo40_h5 | 37.5 (10.6) | 27.3 (4.5) | 18.5 (2.1) | 0.0061 | 0.12 | 0.99 | 432/480 |
| rms25 | 30.4 (6.7) | 22.2 (3.8) | 13.6 (2.2) | 0.0064 | 0.34 | 4.8 | 409/480 |
| rms50 | 32.6 (6.9) | 23.7 (4.1) | 14.4 (2.3) | 0.0066 | 0.61 | 11 | 372/480 |
| cusum_r2 | 29.7 (7.0) | 21.4 (4.0) | 12.9 (2.3) | 0.0066 | 0.38 | 6.5 | 427/480 |
| cusum_r3 | 30.1 (7.9) | 21.2 (4.3) | 12.6 (2.3) | 0.0054 | 0.18 | 2.1 | 435/480 |
| glr_w50 | 29.9 (7.1) | 21.5 (4.1) | 12.8 (2.3) | 0.0062 | 0.40 | 6.7 | 430/480 |
| glr_w100 | 30.2 (7.2) | 21.7 (4.1) | 12.9 (2.3) | 0.0077 (above target, CI excludes it) | 0.78 | 17 | 427/480 |
| bocpd | 30.6 (7.2) | 22.1 (4.1) | 13.6 (2.4) | 0.0066 | 0.17 | 1.4 | 430/480 |

- Latency SDs are 2-11 ms and do not fall much with a faster detector. `env40_h5` and `tkeo40_h5` have the longest SNR 3 tails (SD 10.8 and 10.6 ms).
- At 10 SD the 8 Hz envelope and hold no longer protect (env8_h30 408/480, fast detectors 472-479). At 30 SD everything alarms (479-480/480).
- Production on the same artefact trials commits 31, 303 and 479 of 480 onsets at 5, 10 and 30 SD.

### 4b. Other operating points

Gain = production commit - alarm (ms) = the increase in live `detect_lead_ms`, at SNR 3 / 5 / 15 [D]. About 100 ms of every value is "not waiting for the refine", **which is a change in an ungated diagnostic and not a latency saving**. Subtract the `env8_h30` white trigger-rate value (100.0) to read the saving against the hold.

| Detector | white, trigger rate | white, commit rate (0.008/h, **extrapolated**) | +10% floor, trigger rate | +20% floor, commit rate |
|---|---|---|---|---|
| env8_h30 | 100.0 / 100.0 / 100.0 | 95.7 / 97.4 / 98.4 | 100.0 / 100.0 / 100.0 | 95.7 / 97.4 / 98.4 |
| env8_h10 | 117.2 / 118.2 / 118.9 | 112.2 / 115.4 / 117.3 | 117.6 / 118.5 / 119.1 | 113.3 / 116.0 / 117.6 (FA 0.25, above target) |
| cusum_r2 | 139.7 / 139.2 / 138.0 | 137.1 / 137.7 / 137.2 (FA 0.00039, above target) | 138.7 / 138.6 / 137.7 | 132.5 / 135.2 / 135.9 |
| cusum_r3 | 139.2 / 139.3 / 138.3 | 136.5 / 137.9 / 137.5 | 139.2 / 139.3 / 138.3 | 136.1 / 137.6 / 137.4 |
| bocpd | 138.8 / 138.4 / 137.3 | 136.2 / 137.1 / 136.6 (FA 0.00039, above target) | 138.8 / 138.4 / 137.3 | 135.9 / 137.0 / 136.6 |

- Raising only the production threshold from 6 to about 7.7 and using the hold as the flag gives a 95.7-98.4 ms gain in `detect_lead_ms` (not device latency; it is later than the present hold) at the commit's own white false-alarm rate (0.00011/min [1.3e-5, 4e-4], 2 alarms held out) and about its +20% floor rate (0.22 against 0.196/min). It is the cheapest variant measured, but as a production change it would alter the detector's k, so it is a research data point only.
- The `mid` target (0.1/h) is in [D] and gives the same pattern. Four detectors miss it on the held-out half (cusum_r2, glr_w50, glr_w100, bocpd: 0.0024-0.0026 against 0.0017/min).
- At the raised-floor targets some thresholds land off target on the held-out half: rms50, cusum_r3 and bocpd are below it at +10% (conservative). At +20%, env8_h10 is above it and rms25 and rms50 are below it. [D] marks each.
- For the `commit` target the thresholds are an exponential tail extrapolation from 300 h. It fails the held-out check for 5 of 13 detectors (tkeo40_h5, rms50, cusum_r2, glr_w50, bocpd). Their held-out rate is 2.9 to 3.8 times the target. Their gains there are slightly optimistic.

### 4c. Rise time (SYNTHETIC, FC linear ramps, 300 trials per cell), white trigger-rate target [T]

| Detector | 10 ms, SNR 3 / 5 / 15 | 150 ms, SNR 3 / 5 / 15 |
|---|---|---|
| production trigger | 54.4 / 47.7 / 41.1 | 103.4 / 82.0 / 59.4 |
| env8_h10 | 36.7 / 29.0 / 21.8 | 90.3 / 65.9 / 41.4 |
| cusum_r3 | 13.2 / 8.3 / 4.4 | 73.6 / 45.3 / 19.5 |
| cusum_r2 | 13.4 / 8.6 / 4.6 | 66.8 / 43.2 / 19.7 |
| bocpd | 14.2 / 9.3 / 5.3 | 68.1 / 43.9 / 20.4 |

Slow 150 ms rises at SNR 3 stay slow for everything (66-90 ms for the candidates). All 300/300 bursts are detected in every cell.

### 4d. Shaped noise, with recalibration (FC, SYNTHETIC; added in v2)

Source: FC's `/workspace/fc_check/sessions_r1/check_S5.py` (section 3e) -> `check_S5_out.txt`, "coloured noise"; table extracted by `scripts/s5_coloured_table.py` -> `out/s5_coloured_table.md` (s8). Rest and bursts share one 30-150 Hz Gaussian spectrum. 60 h of rest, 300 trials per SNR, 40 ms smoothstep, gain U(0.7, 1.3). The production trigger (h = 6) gives 63 alarms, 0.0175/min. Each other threshold was then reset on the same 60 h to the 63rd-largest segment maximum, so it matches 0.0175/min, not the 0.0062/min of 4a. The saving is against the hold, not the commit.

| Detector | FA/min at the white-noise threshold | Saving vs the hold after recalibration, SNR 3 / 5 / 15 (ms) |
|---|---|---|
| env8_h30 | 0.0175 | reference: trigger at 88.5 / 69.7 / 55.1 ms |
| env8_h10 | 0.01833 | 12.7 / 17.3 / 18.6 |
| env20_h10 | 0.04361 | 16.2 / 26.4 / 25.4 |
| env40_h5 | 0.06806 | 11.8 / 33.0 / 32.5 |
| tkeo20_h10 | 0.07389 | 36.9 / 31.3 / 27.9 |
| tkeo40_h5 | 0.08278 | 33.2 / 36.1 / 34.1 |
| rms25 | 1.858 | 39.9 / 39.2 / 37.8 |
| rms50 | 1.718 | 40.5 / 37.6 / 37.0 |
| cusum_r2 | 1.921 | 41.5 / 38.4 / 37.6 |
| cusum_r3 | 1.898 | 42.5 / 39.8 / 38.3 |
| glr_w50 | 1.916 | 42.0 / 39.5 / 38.2 |
| glr_w100 | 1.903 | 41.9 / 38.9 / 37.9 |
| bocpd | 2 | 26.8 / 38.1 / 37.4 |

- **White-calibrated thresholds do not transfer.** At them, RMS, CUSUM, GLR and BOCPD give 1.7-2.0 false alarms/min, about 98-114 times the production trigger.
- **After recalibration, CUSUM, GLR and RMS still save 37.0-42.5 ms.** Their advantage was not flattered by this spectrum. It is measured against a hold that itself slows to 88.5 ms at SNR 3 (FC white noise: 70.4 ms).
- **BOCPD drops to 26.8 ms at SNR 3** and keeps 38.1 / 37.4 ms at SNR 5 / 15. `env8_h10`, `env20_h10` and `env40_h5` drop to 12.7 / 16.2 / 11.8 ms at SNR 3. The TKEO variants keep 36.9 and 33.2 ms there.
- Limits: one arbitrary spectrum, not recorded EMG; thresholds set and judged on the same rest, with no held-out half and no CI; no raised floor and no artefact test under shaped noise; BOCPD through the author's `stat_bocpd`.

## 5. Literature (citations)

Publication details were checked in Crossref, PubMed or Europe PMC; evidence is in `sources/`. "Abstract" means I read only the abstract. Page or table is given where I could see it.

| Claim | Source |
|---|---|
| Proportional EMG control of an elbow exoskeleton works with only a rough torque estimate and no specific calibration | Lenzi, De Rossi, Vitiello, Carrozza 2012, "Intention-based EMG control for powered exoskeletons", IEEE TBME 59:2180-2190, doi:10.1109/tbme.2012.2198821. Abstract |
| Controller delay matters: optimum about 100 ms (fast prehensor) to 125 ms (slow), with performance falling linearly with delay | Farrell & Weir 2007, "The Optimal Controller Delay for Myoelectric Prostheses", IEEE TNSRE 15(1):111-118, doi:10.1109/TNSRE.2007.891391. Abstract |
| Longer windows cut error and add delay; optimum 150-250 ms window for that pattern-recognition system | Smith, Hargrove, Lock, Kuiken 2011, IEEE TNSRE 19(2):186-192, doi:10.1109/TNSRE.2010.2100828. Abstract |
| TKEO psi = x(n)^2 - x(n+1)x(n-1) needs one future sample, so a causal version is one sample late (0.5 ms at 2 kHz). It cut mean onset error from 98 to 13 ms (isometric reference) and 124 to 55 ms (gait). **These are offline accuracy figures using a zero-phase 50 Hz filter, not live latency** | Solnik, Rider, Steinweg, DeVita, Hortobágyi 2010, Eur J Appl Physiol 110(3):489-498, doi:10.1007/s00421-010-1521-8. Methods "Data conditioning and onset detection methods"; Table 1; Fig. 3; abstract (full text read) |
| TKEO onset detection, threshold in the TKE domain | Li, Zhou, Aruin 2007, Ann Biomed Eng 35(9):1532-1538, doi:10.1007/s10439-007-9320-z. Abstract |
| TKEO origin | Kaiser 1990, ICASSP, pp. 381-384, doi:10.1109/ICASSP.1990.115702. Bibliographic record only |
| Onset detector behaviour depends strongly on rise time, SNR and background; statistically optimised methods are generally more robust than threshold ones | Staude, Flachenecker, Daumer, Wolf 2001, EURASIP J. Adv. Signal Process. 2001, article 867853, doi:10.1155/S1110865701000191. Abstract |
| Model-based optimal change detection for EMG onset | Staude & Wolf 1999, "Objective motor response onset detection in surface myoelectric signals", Med Eng Phys 21:449-467, doi:10.1016/s1350-4533(99)00067-3. Abstract |
| Double-threshold detector: transition bias < 10 ms, SD < 15 ms, erroneous patterns < 5% in most practical situations | Bonato, D'Alessio, Knaflitz 1998, IEEE TBME 45(3):287-299, doi:10.1109/10.661154. Abstract |
| Bayesian changepoint analysis was the most accurate of 605 algorithm iterations for a single EMG onset. The paper reports accuracy of the onset estimate; I did not find live latency in the parts I read | Tenan, Tweedell, Haynes 2017, PLoS ONE 12(5):e0177312, doi:10.1371/journal.pone.0177312. Abstract, Results, Tables 1-2 |
| 156-paper review for exoskeleton control: threshold methods dominate; AGLR and CUSUM are the two statistical families; CUSUM is used in only 4 of the cited studies | Carvalho, Fernández, del-Ama, Oliveira Barroso, Moreno 2023, J NeuroEng Rehabil 20:141, doi:10.1186/s12984-023-01268-8. Abstract; section "Statistical methods" |
| Hodges & Bui compared 27 threshold settings (LP 10/50/500 Hz; 1/2/3 SD; 20/50/100 ms) | Hodges & Bui 1996, Electroencephalogr Clin Neurophysiol 101(6):511-519, PubMed 9020824 (doi 10.1016/s0013-4694(96)95190-5; Crossref lists 10.1016/S0921-884X(96)95190-5). Abstract |
| CUSUM | Page 1954, "Continuous inspection schemes", Biometrika 41(1-2):100-115, doi:10.1093/biomet/41.1-2.100. Bibliographic record only |
| CUSUM delay is asymptotically log(gamma)/I (gamma = mean time to false alarm, I = Kullback-Leibler information) and no test does better to first order (stated for i.i.d. observations; band-passed EMG samples are correlated, so it is a guide here and not a bound) | Bartroff & Tartakovsky 2024, "Beyond boundaries", arXiv:2403.18782v2, PDF p. 31, Eq. (61). Original: Lorden 1971, Ann Math Stat 42(6):1897-1908, doi:10.1214/aoms/1177693055 (abstract only). Strict optimality: Moustakides 1986, Ann Stat 14(4):1379-1387, doi:10.1214/aos/1176350164 (bibliographic record only) |
| Run-length recursion and hazard: Eqs. (3)-(5) p. 2; Algorithm 1 p. 3; run-length truncation section 2.4 p. 4; variance change with a gamma prior on inverse variance section 3.2 p. 5 | Adams & MacKay 2007, "Bayesian Online Changepoint Detection", arXiv:0710.3742 (PDF read) |

**Reading depth of the 17 sources:** 5 read in full or in part (Solnik, Tenan, Carvalho, Bartroff & Tartakovsky, Adams & MacKay pp. 1-5), 9 abstract only (the Staude & Wolf abstract was cut off in what I retrieved), 3 bibliographic record only (Kaiser, Page, Moustakides). For the 9 and the 3 I have no page or table to give beyond the article's page range.

**Not read, so not used beyond the row above:** Basseville & Nikiforov 1993 (the PDF host returned 403), and the full texts of Page 1954, Lorden 1971, Kaiser 1990, Li 2007, Staude 2001, Bonato 1998 and Hodges & Bui 1996. **Not found in my searches** (not exhaustive: a handful of Europe PMC queries and web searches): any study reporting live latency against false alarms per minute of rest for these detector types.

BOCPD here departs from Algorithm 1 in two ways: a run never starts empty (the block at the change is scored by the new segment's prior predictive), and runs past 200 ms merge into the known-variance rest state.

## 6. Limits and partial items

1. **SYNTHETIC only.** The bursts are white Gaussian noise with a time-varying amplitude. Real EMG has a non-white spectrum, motor-unit firing, ECG, motion artefact and crosstalk. The model-based detectors (CUSUM, GLR, RMS, BOCPD) match the simulator exactly. The original said their advantage was "likely flattered"; that was untested. FC's shaped-noise test (4d) shows it both ways: not flattered for CUSUM, GLR and RMS after recalibration, and flattered for BOCPD at SNR 3. All detector rankings, thresholds and false-alarm rates in 4a-4c are for white noise only.
2. **TKEO gains little here, on white noise** (equal or within about 1 ms of the same-filter envelope in 4a). The burst has the same spectrum as the baseline in this generator, which removes the frequency cue TKEO uses. That is my explanation, not tested; it says nothing about TKEO on real EMG. Under FC's shaped noise at SNR 3 `tkeo20_h10` saves 36.9 ms against 16.2 ms for `env20_h10` (4d), so the statement does not carry over.
3. **The artefact test and its 5 ms transient are mine,** chosen after I had seen interim white-noise results, to test a suspected cost. It is one shape and one duration.
4. **Target choices made after interim data:** the raised-floor targets and the fixed 0.008/h commit target were added after an interim report on 164 h of rest, because I saw the fast detectors degrade at +20% floor. The BOCPD statistic was redesigned before any BOCPD latency result was used, from rest-only evidence: the first version had an off-by-one alpha and then saturated. An earlier buggy noise run (35 batches) is kept in `superseded/` and is not used.
5. **The study covers 13 detectors with one parameter set each.** No tuning, no pre-registered primary comparison. Differences of about 1-2 ms between fast families should not be ranked.
6. **Not done:** recorded EMG, a real artefact rejector, combined fast-flag-plus-later-confirm logic, different fs or bands, and any closed-loop effect of a false live flag. I did not reproduce FC's raised-floor rates.
7. **Single baseline per segment:** false-alarm rates include the draw of a 0.8 s baseline SD, which heavily drives the raised-floor results.
8. `detect_lead_ms` gains exceed 100 ms mostly because the candidates do not wait for the refine, so they do not deliver a back-dated onset. They are live flags only. The refine wait is in no controller path, so that 100 ms is not a live-delay saving; only the 17-40 ms against the hold is, for triggered mode, on white noise (11.8-42.5 ms under FC's shaped noise, 4d).

## 7. Compute note
Before 03:15 KST nothing heavy ran. Later up to 4 noise lanes plus one foreground job ran while other sessions used the cores. No figshare access, no push, no PR.

## What changed in v2
| FC S5 item | Change |
|---|---|
| #4 (MISLEADING, major) | The refine wait is no longer called live delay. Only the 17-40 ms against the hold is latency-relevant, in triggered mode only (sections 1.2, 1.3, 4b, 6.8) |
| #18 (MISLEADING, major) | Detector claims scoped to white noise; FC's shaped-noise recalibration added with its script and output (1.3-1.5, 4, 4d, 6.1, 6.2) |

Not addressed (outside the addendum, FC minor): #13 (the "8 Hz envelope gives most of this protection" line depends on the 5 ms white transient), #17 (seed collision unmentioned; FC finds it immaterial here), #5. The committed `results/`, `PR_BODY.md` and `DONE.txt` were brought in line by session 10 (2026-11-23; table rows identical, rebuilt from the committed `report.json`), which also corrected N5 in section 1.2 (the bias change comes from the estimator switch). Open from FC's v2 verdict: N4 (the recalibrated threshold in 4d gives 62 alarms, not 63).
