# FC verdict: S5 REPORT_v2 (round 2 of 3), 2026-11-22 KST

Checked `/workspace/claude_sessions/5_causal-detectors/REPORT_v2.md` against `S5_verdict.md` (round 1), with `/workspace/claude_sessions/8_seedfix-prs/REPORT.md` as context. **All numbers are SYNTHETIC.**

## Method
- **Full rerun.** `check_S5_v2.py` (an unchanged copy of `check_S5.py`) was rerun in full; output is in `check_S5_v2_out.txt`. It is **identical to v1 line for line**, apart from the elapsed time (934 s vs 938 s).
- **Text diff.** v1 → v2 is in `S5_v1_v2.diff` (77 lines). The original REPORT.md is unchanged.
- **Shaped-noise claims.** Recomputed from the v2 output.
- **The 24 ms vs 13.39 ms question.** Reconstructed in `s5/reconcile_24.py` (repo at 748d3fa) and `s5/reconcile_24_3cbc1d7.py` (the repo at the README commit 3cbc1d7). Both use FC's `fc_trial` at 150 ms rise, SNR 3, 200 trials × 2 seeds.

## Flag table
| # | Round-1 flag / new claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|
| 4 | Refine wait framed as live delay | **RESOLVED** | — | §1.2 now says the wait is "not live delay … saves no device latency", quoting README lines 162–163. §1.3 limits the latency-relevant saving to 17–40 ms against the hold, in triggered mode only, on white noise. §4b and §6.8 call the 100 ms an ungated diagnostic. (FC's v1 cited README lines 161–162; v2's 162–163 is correct) | — |
| 4a | **Companion files** still carry the old wording: `PR_BODY.md` ("100 ms of the live EMG delay is the refine wait"), `DONE.txt`, committed `results/` | NOT RESOLVED (disclosed) | minor | v2 end note and session 8 item 6 | Fix before the branch becomes a PR |
| 18 | Results are white-noise only | **RESOLVED** | — | §4 header "WHITE NOISE"; §1.3–1.5 scoped; new §4d table; §6.1 and §6.2 rewritten. §4d's limits are stated: one spectrum, same-rest calibration, no CI, no floor or artefact test, BOCPD through the author's code | — |
| 13 | "8 Hz envelope gives most of the protection" depends on the 5 ms white transient | NOT RESOLVED (disclosed) | minor | Listed under "Not addressed" | As round 1 |
| 17 | Seed collision unmentioned | NOT RESOLVED (disclosed) | minor | Listed under "Not addressed"; immaterial per round 1 | As round 1 |
| 5 | Farrell & Weir context note | NOT RESOLVED (disclosed) | minor | Listed under "Not addressed"; no S5 number depends on it | — |
| N1 | Shaped-noise saving 11.8–42.5 ms (§4d, §6.8) | VERIFIED | — | v2 run: the minimum over all 12 detectors × 3 SNRs is 11.8 (env40_h5, SNR 3) and the maximum is 42.5 (cusum_r3, SNR 3). Every §4d cell matches `check_S5_v2_out.txt` | — |
| N2 | BOCPD drops to 26.8 ms at SNR 3 only, keeping 38.1 / 37.4 at SNR 5 / 15 | VERIFIED | — | v2 run: 26.8 / 38.1 / 37.4. CUSUM/GLR/RMS span 39.9–42.5 at SNR 3 (BOCPD 13.1 ms short), 37.6–39.8 at SNR 5 and 37.0–38.3 at SNR 15. **BOCPD's drop does not persist at SNR 5**: there it is within the fast-family range | — |
| N3 | White-calibrated thresholds give 1.7–2.0 FA/min, 98–114× production; CUSUM/GLR/RMS 37.0–42.5 after recalibration; hold 88.5 ms at SNR 3 vs 70.4 white; TKEO 36.9 / 33.2 at SNR 3 vs env20 16.2; lowest-risk option 12.7 / 17.3 / 18.6 | VERIFIED | — | v2 run: ratio 98.2–114.3. All values match | — |
| N4 | §4d "each threshold reset to the 63rd-largest segment maximum, so it matches 0.0175/min" | VERIFIED (nit) | minor | FC's code uses `>` against the 63rd-largest maximum, which gives 62 alarms against production's 63. The rate is about 1.6% lower | ≈ 0.0172/min |
| N5 | §1.2 "Going from no wait to 0.1 s moves the onset bias from +37.10 to +1.49 ms (FC)" | MISLEADING | minor | The numbers are FC's, but at `refine_s = 0` the detector switches **estimator** to the line-fit fallback (`detect.py`: `if self._refine_n <= 0: … _backdate`). RampOnset with essentially no wait (`refine_s` = 0.5 ms, one sample) is already unbiased: +0.15 / +1.52 ms, SD 20.0 / 19.2. The 0.1 s wait cuts the **SD** to 15.0 / 13.8 ms. The bias fix comes from the estimator, not the wait | "The wait cuts RampOnset's per-trial SD from about 19–20 to about 14–15 ms (150 ms rise, SNR 3); the +37 ms bias belongs to the line-fit fallback used when `refine_s` = 0" |
| N6 | Session 8: "EURASIP article number 867853 is in Crossref" (contradicting FC S5 v1 #21) | VERIFIED; **FC v1 #21 was wrong** | minor | FC's v1 fetch script didn't extract Crossref's `article-number` field. Raw Crossref today: article-number 867853, vol. 2001, issue 2 | Staude 2001 article 867853 is VERIFIED |
| N7 | "No number in the original was changed or recomputed" | VERIFIED | — | The diff touches wording only, plus added FC-sourced numbers marked FC/s8. The parse script `8_seedfix-prs/scripts/s5_coloured_table.py` reproduces the §4d table from FC's output | — |

## README 24 ms vs FC 13.39 ms
**What each number is:**
- **README lines 56–57** (added in commit 3cbc1d7, 2026-11-15) reads: "At 150 ms / SNR 3 the per-trial SD is 24 ms without the wait and 14 ms with it (synthetic, 200 trials)." No script or output for it was committed.
- **FC's 13.39 ms** (round 1, §4) is the per-trial SD of onset error at `refine_s = 0`, on FC's linear 150 ms ramp at SNR 3 over 200 trials. At `refine_s = 0` the repo code does **not run RampOnset at all**; it falls back to the line fit at the hold. That is why the bias is +37.10 ms while the SD is small: the line fit is anchored to the threshold crossing.
- **They measure different estimators.** FC's 13.39 is the line fit. The README's "without the wait" can only sensibly mean RampOnset fitted at the hold.

**Reconstruction** (onset-error SD, ms, 150 ms rise, SNR 3, 200 trials, two seeds; repo at 3cbc1d7 and at 748d3fa give identical results):

| Wait after the hold | Estimator | Bias | SD |
|---|---|---|---|
| 0 | line fit | +35.6 to +36.3 | 13.4–13.5 |
| 0.5 ms | RampOnset | +0.2 to +1.5 | 19.2–20.0 |
| 50 ms | RampOnset | +1.4 to +2.5 | 14.9–16.0 |
| 100 ms | RampOnset | −0.1 to +0.5 | 13.8–15.0 |

Lead-error SD (IMU − EMG) is within 0.4 ms of these.

**Verdict on the two numbers:**
- README's "14 ms with it" is **VERIFIED** (13.8–15.0).
- "A wait beyond 0.1 s did not help further" is **VERIFIED** (round 1: SD 14.7 at 0.15 s and 15.2 at 0.2 s).
- README's "24 ms without the wait" is **UNVERIFIABLE**. FC's best reconstruction is 19.2–20.0 ms, and the README commit's own code gives the same. The 24 likely came from an uncommitted intermediate run.
- FC's 13.39 isn't wrong, but it's a different estimator (the line fit).

Neither number shows the refine wait is unnecessary. The wait buys about 5 ms of SD, not bias.

## Overall: **PASS**
- Both round-1 majors are resolved in the text: #4 (refine wait as live delay) and #18 (white-noise scope).
- The numbers are unchanged: the full v2 rerun is identical to v1.
- The new §4d claims all reproduce.
- Remaining items are minor and disclosed (#4a, #13, #17, #5), or minor new wording (N4, N5).

## Top 3
1. **#4a:** `PR_BODY.md`, `DONE.txt` and the committed `results/` still say the refine wait is "live EMG delay". They must be updated before the branch becomes a PR.
2. **N5:** v2's "+37.10 → +1.49 ms" credits the wait with a bias fix that actually comes from the switch of estimator. The wait improves SD (about 19–20 → 14–15 ms), not bias.
3. **N2 / N4:** BOCPD's shaped-noise shortfall is SNR-3-only (13.1 ms behind CUSUM/GLR/RMS; level at SNR 5 and 15). It rests on one spectrum, 300 trials and no CI, so it's indicative only. The recalibrated rate is 62 alarms, not 63.

**FC corrections to its own round 1:** #21 (the Staude article number does exist in Crossref) and the README line numbers (162–163, not 161–162).

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_S5_v2.py` → `check_S5_v2_out.txt` (identical to `check_S5_out.txt` except the elapsed time).
- `S5_v1_v2.diff`.
- `s5/reconcile_24.py` → `s5/reconcile_24_out.txt`; `s5/reconcile_24_3cbc1d7.py` → `s5/reconcile_24_3cbc1d7_out.txt` (repo snapshot in `src_S5/repo_3cbc1d7/`).
