# FC verdict: S3 REPORT_v2 (round 2 of 3), 2026-11-22 KST

Under check: `/workspace/claude_sessions/3_ml-ramp-onset/REPORT_v2.md`, read against FC `S3_verdict.md` (round 1, PASS). Context: `8_seedfix-prs/REPORT.md` §5. **SYNTHETIC.**

## Method
1. **Full rerun:** `check_S3.py` was rerun as `check_S3_v2.py`, output `check_S3_v2_out.txt`. The output is **identical to v1 except for the timing stamps** (diff with `[N s]` stripped).
2. **Text diff:** `S3_v1_v2.diff`, 46 lines. All changes are additions or rewording. No table number changed (s8 also token-checked this).
3. **"Mixed" claim:** `check_S3_v2_mixed.py` (output `check_S3_v2_mixed_out.txt`) recomputes the z-scores and implied FP of every exp cell, across all three fits:
   - the author's full pipeline;
   - the author's MlRamp, unfiltered;
   - FC's own fitter.
4. **New citation data:** checked s8's `src_cache/crossref_staude_eurasip.json`, `eurasip_springer.html` and `scripts/s3_pipeline_shift.py` (output `out/s3_pipeline_shift.txt`).

## Round-1 flags
| # | R1 item | Status | Severity | Evidence |
|---|---|---|---|---|
| 9 | "Early reading comes from the burst shape" (MISLEADING, major) | **RESOLVED** (in REPORT_v2) | — | The claim is withdrawn and the precheck's flaw is explained. The table reproduces `check_S3_diag_out.txt` exactly (10 values checked). The 0.09–1.01 ms shift, median 0.605, matches FC. Smoothstep 10 ms kills are attributed to the filter/delay step, and exp 80 ms to the shape. Imprecision (minor): "FC's diagnostic … replaces the trigger-based window with a fixed one" applies only to the **unfiltered arm**; the full-pipeline arm used the trigger window. The caveat is fair, because the unfiltered-vs-full contrast confounds window with filter |
| 9b | Same claim in the committed artefacts | **NOT RESOLVED** | minor now; must be fixed before a PR | The worktree `docs/ml-ramp-onset-results.md` line 158 still says "The early reading comes from the burst shape". `PR_BODY.md` and `DONE.txt` still use the old framing. This is disclosed in the v2 footer and in s8 open item 6 |
| 3/10 | KILL scope; 12/20 vs 13/20 | **RESOLVED** | — | The new "Scope of the KILL" paragraph names the implementation, the seed set and the grid. It quotes FC's numbers correctly: bootstrap 11–13 (median 12), ≥1 cell every time, control variate 13, replicate-trip probability 0.79 for smooth 10 SNR 5, and FC fitter FP 0.131/0.084, 0.057/0.051, 0.038/0.039 |
| 7 | 0.044 oracle framing | **NOT RESOLVED** (acknowledged) | minor | Body line 183 is unchanged; it only says "gate is not the cause", which is acceptable. The footer correctly states FC's point. The misleading sentence lives in the `ml_ramp_row12_checks.py` docstring, which is unchanged |
| 18 | EURASIP access and article number | **PARTLY RESOLVED** | minor | Article 867853, vol. 2001, issue 2 are now given. They match the s8 Crossref cache (`article-number` 867853, no `page`) and the Springer `citation_firstpage`. It still says "sign-in page"; the article is gold OA (Semantic Scholar `openAccessPdf`), even though fetches were blocked |
| 19 | Exp kill weakens at SNR 10–20 | **NOT RESOLVED** (acknowledged) | minor | Listed in the footer, not in Limits |
| — | FC erratum | — | — | FC's **S5 verdict #21** says Crossref lists Staude 2001 "with no article number". That is **wrong**: Crossref has `article-number` 867853 and no `page`. S3 #18 was right. s8 caught it |

## New claims in v2
| # | Claim | Status | Severity | Evidence |
|---|---|---|---|---|
| N1 | "Pipeline reads earlier than unfiltered in all 18 cells, by 0.09–1.01 ms (median 0.605)" | VERIFIED | — | FC recompute and s8's `s3_pipeline_shift.txt` agree: 18/18 negative, −1.01..−0.09, median −0.605 |
| N2 | "Only exponential 80 ms is shown to be shape-driven" | VERIFIED | — | Unfiltered, both SNRs stay over the trip level of 0.267 ms bias. Author MlRamp: −1.31±0.26 / −0.51±0.15 ms (FP 0.139 / 0.077). FC fitter: −1.23±0.24 / −0.62±0.12 ms (FP 0.132 / 0.084) |
| N3 | "Exp 10 and 40 ms are mixed" | VERIFIED | — | **Exp 10:** author MlRamp unfiltered −0.50±0.14 / −0.44±0.07 (z −3.6/−6.3; FP 0.076/0.073, early), but FC fitter −0.16±0.12 / −0.02±0.06 (z −1.3/−0.3; FP 0.057/0.051). **Exp 40:** unfiltered SNR 3 −0.67±0.21 (FP 0.087, early), SNR 5 −0.07±0.11 (FP 0.053); FC fitter not run at SNR 3/5 (it ran SNR 10 only). The split is between two fit implementations (FC's is per-sample, the author's uses 2 ms blocks), not noise |
| N4 | "Exp 20 and 30 ms were not in the diagnostic" | VERIFIED, with scope | — | The diagnostic rises are {10, 40, 80}, and the FC fitter's exp cells are 10/40/80 only. **But exp 20/30 ARE in the main kill grid** (rises 10/20/30/40/80; all 4 cells killed, FP 0.083–0.109). "Untested" applies only to the cause, as v2 says ("cause not established"). The s8 shorthand "20/30 untested" should not be read as untested by the kill test |
| N5 | Scope paragraph: "KILL robust on this seed set" | VERIFIED | — | Section 5 of `check_S3_v2_out.txt` (same as v1) |
| N6 | "Do not read this kill as a verdict on … other ML ramp-fit implementations" | VERIFIED (appropriate) | — | Consistent with N2/N3 |
| N7 | Header: "Wording only: no number changed or recomputed" | VERIFIED | — | The diff shows no edited table cell. New numbers are all labelled FC/s8 and verified above |

No new citations beyond the completed EURASIP record. No new overclaims found.

## Overall: **PASS**
- #9 (the only major) is resolved in REPORT_v2, and #3/#10 are resolved.
- All new claims verify, and the numbers are unchanged on a full rerun.
- What remains is minor: #7, #19, the EURASIP "sign-in" wording, and the window-caveat wording.
- The withdrawn shape claim is still in the committed docs and PR body (9b). That must be carried over before the branch becomes a PR.

## Top 3 problems
1. **The committed docs file (`docs/ml-ramp-onset-results.md` line 158), `PR_BODY.md` and `DONE.txt` still carry the withdrawn "burst shape" cause (9b).** If the branch becomes a PR as committed, the round-1 major comes back.
2. **"Mixed" for exp 10/40 is a split between implementations, not MC noise (N3).** The author's block fit is early unfiltered (FP 0.073–0.087); FC's per-sample fit is not (0.051–0.057). Exp 20/30 sit in the kill grid, but their cause is untested (N4).
3. **Minor leftovers:**
   - #7 oracle framing (in the checks docstring).
   - EURASIP "sign-in page", though the article is gold OA.
   - The "fixed window" caveat applies only to FC's unfiltered arm.
   - FC erratum: S5 #21 "no article number" is wrong.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_S3_v2.py` (= `check_S3.py`), output `check_S3_v2_out.txt`.
- `check_S3_v2_mixed.py`, output `check_S3_v2_mixed_out.txt`.
- Diff: `S3_v1_v2.diff`.
- Round 1: `S3_verdict.md`, `check_S3_diag.py`, `check_S3_diag_out.txt`.
