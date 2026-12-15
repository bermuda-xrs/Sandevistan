# FC verdict: S3 "ML ramp-model onset fit, row-12 kill test" (round 1), 2026-11-22 KST

Under check: `/workspace/claude_sessions/3_ml-ramp-onset/REPORT.md` (KILL: 12/20 cells over the limit, worst 0.145), worktree `/workspace/sv-s3` (b175d36, 1c8c247, df2891e on 504c035), raw output `out/raw/*.npz`. **All numbers are SYNTHETIC.**

## Method
1. **Independent script first:** `check_S3.py` (numpy, scipy, pint; no author code). It covers:
   - Shape constants.
   - FC's own re-implementation of the SeedSequence spawn tree for 1,504,000 nodes. FC re-derived the design and compared it with the stored `off`/`gain`.
   - FC's own gate on the stored per-trial EMG/IMU errors, for every cell, both leads and all P.
   - Clopper-Pearson computed two ways (beta and a binomial-tail root), and Holm.
   - The oracle floor.
   - MC robustness: a study bootstrap (B = 4000), a replicate-trip probability, and a control variate paired with the exact-0.05 no-error oracle.
   - Analytic noncentral t.
   - A sensitivity sweep.
   - An **independent mini-simulation**: FC's own per-sample linear-ramp ML fit, written from scratch (white noise, no band-pass), 600 fits/cell.

   Output: `check_S3_out.txt`.
2. **Diagnostic (author pipeline as system under test, run after step 1):** `check_S3_diag.py` puts the author's full EMG path (`sim.emg_fit`) and the author's `MlRamp` on unfiltered signal through linear, exp and smoothstep bursts, 400 trials/cell. Output: `check_S3_diag_out.txt`.
3. **Author rerun** in scratch `src_S3/author/`:
   - `score` → `report` → `ml_ramp_row12_checks.py` on copies of the raw npz: `scored.json`, `tables.md` and `checks.md` are **byte-identical** to the originals.
   - `audit.py`, `prechecks.py` and `miss_cause.py` give identical output (this includes the bit-identical re-simulation of studies 3 and 617).
   - pytest on `git archive df2891e`: 104 passed, 7 xfailed.
   - The full 110-min simulation was not re-run.
4. **Citations:** PubMed efetch, Crossref, Semantic Scholar and the SpringerOpen article page. The EURASIP PDF was blocked by a bot challenge on two hosts.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | Verdict / primary table | 12/20 cells have one-sided 95% CP LB > 0.05; worst exp 80 ms SNR 3, 145/1000 = 0.145 (0.124–0.168), LB 0.1270 | VERIFIED | — | FC gate on stored errors: all 20 cells match on power k, FP k, LB (4 dp) and lead bias (2 dp). Beta-CP equals the binomial-root CP. Author rerun is byte-identical | — |
| 2 | Verdict | KILL is robust to MC error | VERIFIED | — | Bootstrap: count over limit median 12 (95% 11–13), P(≥1 cell) = 1.0000; worst-cell FP 0.124–0.167. Exp 80 SNR 3: Holm p 1.2e-28 | — |
| 3 | Verdict | "12 of 20" as a count | VERIFIED (point estimate); fragile at the edges | minor | The no-error oracle on the same studies is 44/1000, but theory says exactly 0.050, so this seed set reads ~0.006 low. With the control variate (paired with the oracle), **13/20** are over: smooth 20 SNR 5 is 0.057 (LB 0.0527). Smooth 10 SNR 5 trips in a replicate with P ≈ 0.79 | 12 (11–13); 13 with variance reduction |
| 4 | Checks | Trip count 63; Holm: 12 cells, largest p 0.046 (smooth 10 SNR 5) | VERIFIED | — | Recomputed: 63; Holm 12; 0.046 | — |
| 5 | Design | Seeds: fixed SeedSequence tree of row12_power_sim.py (eb339a1); design identical; old seed collision absent | VERIFIED | — | 1,504,000 distinct states. FC's own redraw equals stored `off`/`gain` exactly (max diff 0). Realised SD 7.961/5.994/9.985, subject mean 8.832; corr(subject, session j) +0.0012/−0.0126/−0.0065. eb339a1 differs from S1-verified de14849 only in docs. **S3 does not use `SyntheticSource`**, so the merged [seed,s]/[seed,s,ss] padding bug does not affect it. The spawn-key form has no padding collision ((7,3,0) ≠ (7,3)) | — |
| 6 | Design | Smoothstep 10–90% span 0.6084 R; tau = 0.6084R/ln 9 (2.8/5.5/8.3/11.1/22.2 ms); design subject-mean SD 8.907 | VERIFIED | — | 0.60840; tau 2.77/5.54/8.31/11.08/22.15; 8.9069 | — |
| 7 | Check tables | Oracle floor 0.044 / 0.042 / 0.042 | VERIFIED | minor (framing) | Reproduced 44/42/42 (no miss mask, as the author did; 43 with the EMG miss mask). The 0.044 is MC luck, not a property of the gate (theory is 0.050; CI 0.032–0.059). The checks docstring says "the kill limit 0.05 should be read against it", which misdirects. If anything the raw rates are understated | Gate's own rate = 0.050 |
| 8 | Why it fails | Analytic one-sided t FP 0.072/0.086/0.147 at bias +0.42/+0.65/+1.39 ms; sim 0.069/0.079/0.145 | VERIFIED | — | nct recomputed identically. FC adds: an expected FP of 0.063 (trip level) needs only **+0.27 ms** bias | — |
| 9 | Why it fails | "On a linear ramp, where the model is right, the 10% crossing is +0.1 to +1.0 ms late. The early reading comes from the burst shape." | **MISLEADING** | **major** | The linear-ramp control (`prechecks.py`) feeds white noise straight into `MlRamp`: no band-pass, no whitener, no delay subtraction. Through the author's **full pipeline**, a linear ramp reads −0.26±0.18 / −0.23±0.09 ms at 10 ms (early), and the pipeline shifts every cell by −0.09 to −1.01 ms (median −0.61) against the unfiltered fit (`check_S3_diag_out.txt`). **Smooth 10 ms** reads late without the pipeline (+0.28/+0.08 author MlRamp; +0.31/+0.26 FC's own fitter, implied FP 0.038/0.039), so its 2 kills come from the band-pass + whitener + energy-centroid delay step, not the shape. **Exp 10 ms:** −1.51 full vs −0.50 unfiltered (FC fitter −0.16/−0.02, FP 0.057/0.051) | The cause is shape mismatch **plus** an implementation-level pipeline offset (median −0.61 ms). Only exp at long rise (80 ms: FC fitter +1.23/+0.62 ms lead bias, FP 0.131/0.084) is shown to be shape-intrinsic |
| 10 | Verdict / Why it fails | "Do not use this estimator as a row-12 gate method" | VERIFIED for this implementation | minor | KILL survives without the pipeline offset (exp 80 SNR 3 still trips in the author's unfiltered fit and in FC's own fitter). But "12 of 20" and "both smoothstep 10 ms cells fail" are implementation-specific. Scope it as the report's DONE caveat does ("the kill is for this implementation") | — |
| 11 | Onset-definition sensitivity | Over the line by P: 10/11/12/5/0 of 20; P = 0.50 power ≥ 0.8 in 1/20; bias at P = 0.5 −0.20 to −2.86 | VERIFIED | — | Recomputed identically. P = 0.50 is the only tested definition that flips KILL. It is post hoc, as the report says | — |
| 12 | Results | Bias ± MCSE, spread 0.27–0.46, EMG bias/spread/per-trial SD, fitted ramp table, missed 96/480,000 (all rest-check), IMU 32/960,000 early (−1233..−540 ms) | VERIFIED | — | FC recompute (bias, spread, EMG bias, misses, IMU) and the byte-identical author rerun (checks.md) | — |
| 13 | Why it fails | Exp start error −1.5 to −3.4, crossing 0.8–1.5 ms early, lead +0.7–1.4; smooth 10 crossing 0.5–0.7 early; smooth 20–80 bias −0.74..+0.11, FP 0.026–0.051; killed-cell power 0.875–0.944 | VERIFIED (numbers) | — | Table values. See #3: smooth 20 SNR 5 "survives" only on this seed set | — |
| 14 | Checks | Own gate agrees 40,000/40,000; studies 3, 617 bit-identical; batch trigger 480/480 | VERIFIED | — | FC gate (written independently) matches all 20 cells. Author audit/prechecks rerun identical | — |
| 15 | Header / Limits | src/ and protected values unchanged; docs file word for word; 104 passed / 7 xfailed; not pushed | VERIFIED | — | `git diff 504c035 df2891e -- src` is empty; frozen copy = b175d36; docs = REPORT §2 verbatim; pytest rerun 104/7. The branch has no remote branch of its own (upstream is origin/main, 3 commits ahead) | — |
| 16 | Process | Pilot forecast ~95 min (console only); "nothing tuned on gate results" | UNVERIFIABLE | minor | No file. The actual runtime of 6571 s summed over 40 shards and the 3m58s scoring are verified from the logs | — |
| 17 | Sources | Staude GH 2001, IEEE TBME 48(11):1292–1305, doi 10.1109/10.959325, PMID 11686628; abstract is about kinematic signals | VERIFIED (abstract) | — | PubMed efetch + Crossref: sole author, title, volume, pages; the abstract says "kinematic signals (e.g., joint angle)". Full text not obtained (paywalled) | — |
| 18 | Sources | Staude, Flachenecker, Daumer, Wolf 2001 EURASIP, doi 10.1155/S1110865701000191; rise time/SNR/background dependence; ML estimator as reference | VERIFIED (abstract); full text UNVERIFIABLE | minor | SpringerOpen page and Crossref (2001, issue 2, article 867853): the abstract says exactly this. The paper is gold open access (Semantic Scholar), not sign-in-only as the report says, but FC's PDF fetch was also blocked. Whether Staude uses a ramp model is unverified, as the report itself warns | Add article no. 867853 |
| 19 | Limits | SNR 3/5 only; no incumbent comparison | VERIFIED as disclosed | minor (omission of size) | FC fitter at higher SNR: exp 80 SNR 10/20 lead bias +0.13/−0.29 ms (FP 0.056/0.038); exp 40 SNR 10 −0.07. The exp kill depends on the task's low-SNR grid | — |

## Sensitivity sweep (does KILL flip?)
| Assumption varied | Cells over | KILL |
|---|---|---|
| Baseline (P = 0.10, 8/6/10) | 12/20 | yes |
| P = 0 / 0.05 / 0.25 / **0.50** | 10 / 11 / 5 / **0** | yes/yes/yes/**NO** (post hoc) |
| IMU error zeroed; IMU > 100 ms dropped | 12; 12 | yes |
| Variance 12/4/10 (S4); 20/6/20; 8/2.5/5 (errors reused) | 11; 2; 12 | yes |
| Rule at one-sided 99% / 99.9% | 12 / 11 | yes |
| Control variate | 13 | yes |
| EMG bias scaled ×0.5 / **×0.25** | 8 / **0** | yes / **NO** |
| Pipeline removed (author MlRamp, unfiltered) / FC independent fitter | exp 80 SNR 3 still over in both (FC FP 0.131); smooth 10 not | yes (fewer cells) |
| SNR 10–20 (FC fitter, outside grid) | exp FP ≤ 0.056 | likely no |

## Overall: **PASS**
- There is no critical or major WRONG item.
- Every gate number reproduces three ways: FC's own gate, the byte-identical author rerun, and analytic nct.
- The KILL is robust to MC error, multiplicity, IMU handling, variance components and stricter confidence. Within the task grid it flips only on the post hoc P = 0.50, or if the bias were 4× smaller.
- S3 is not affected by the SyntheticSource seed bug.
- The one major issue is causal framing (#9).

## Top 3 problems
1. **"The early reading comes from the burst shape" is not shown (#9, major).** The linear-ramp control skipped the band-pass, whitener and delay subtraction. Through the real pipeline, a 10 ms linear ramp also reads early (−0.26 ms). The pipeline adds −0.09 to −1.01 ms (median −0.61), and the smooth 10 ms kills disappear without it (FC's own fitter: FP 0.038/0.039).
2. **"12 of 20" is implementation-specific and seed-sensitive (#3, #10).** With variance reduction it is 13 (smooth 20 SNR 5 is 0.057). An independent fitter kills clearly only exp 80 (exp 10 borderline). KILL holds; the count and the "both smoothstep 10 ms fail" detail should not be generalised to ML-ramp methods.
3. **The tolerance is very tight and the oracle framing is off (#7, #8).** A bias of only +0.27 ms trips the rule. The 0.044 oracle is MC noise around an exact 0.050, not a gate property to read the limit against.

## Unverified / limits
- Staude 2001 IEEE and EURASIP full texts were checked at abstract level only (as was the author).
- The pilot forecast is console-only.
- The full 110-min simulation was not re-run (two studies were re-simulated bit-identically, and all scoring was rerun).
- FC's mini-simulation uses white noise without band-pass, fixed gain and a fixed window, so it tests the mechanism, not the author's numbers.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_S3.py`, output `check_S3_out.txt`.
- Diagnostic: `check_S3_diag.py`, output `check_S3_diag_out.txt`.
- Author rerun: `src_S3/author/out/` (scored.json, tables.md, checks.md, audit_fc.txt, prechecks_fc.txt, miss_cause_fc.txt).
- pytest: `src_S3/pytest_fc.txt`.
- Sources: `src_S3/lit/`.
- Run with `python3 check_S3.py` (~6 min, 6 procs).
