# FC verdict, ROUND 2/3: PR #16 "SD stress runs for the row-12 gate: 12/4/10 and subject SD 8-16 ms (synthetic)", 2026-11-27 18:40 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/16, branch `sim/sd-stress`, author `bermuda-xrs` (session 9). Head **fed38af** (fed38af3d670…). It is a fast-forward of 358acf5 by 2 commits (d52844d, fed38af). Changed files: docs/sd_stress.md, results/sd_stress/{tables.md, new sensitivity.md}, scripts/sd_stress.py, tests/test_sd_stress.py. Draft, open, not merged, mergeable. ALL SYNTHETIC. Read-only: scratch `src_PR16_r2/` (clone at fed38af, `rerun/`), `src_PR16_r2_mut/`, `src_PR16_r2_wt/` (merge trees). No comments, pushes or edits. `gh` is no longer authenticated on the box, so PR and CI state came from the public GitHub REST API (unauthenticated, read-only).

## Method
- **Full rerun of my round-1 check, not just the diff.**
  - `check_PR16_r2.py` = `check_PR16.py` with the inputs pointed at fed38af (independent recomputation of all 60 + 12 cells, bootstrap 1000).
  - `check_PR16_r2_resim.py` = the round-1 provenance check, now with the fed38af package.
  - `check_PR16_r2_cmp.py` = round-1 sections 1–7 unchanged, plus section 8 for the round-2 items. Section 8 also recomputes all 288 cells of `sensitivity.md` with my own gate.
- **Author rerun.** `check_PR16_r2_author.sh` runs score + report + sensitivity at fed38af in scratch and diffs them against the committed files. It also checks that the sim was not rerun: AST comparison of the simulation and scoring functions against c818622, plus the manifest and scored.json history.
- **Mutation.** `check_PR16_r2_mut.py` runs my 28 round-1 mutants, the author's 2, and 12 new ones. `check_PR16_r2_equiv.py` is an independent equivalence test of the author's surviving mutant.
- **Approximation check.** `check_PR16_r2_sensexact.py` re-detects every IMU onset with the true lead actually changed, to test the margin-shift approximation.
- **Merge.** `check_PR16_r2_merge.sh` merges with main 0700330, #14 6c7069e and #15 8210348 in all 6 orders, then runs ruff and the full suite.

## Resolution of round-1 flags (PR16_verdict.md)
| R1 # | Flag | Round-2 status | Evidence (from code/text/data, not the changelog) |
|---|---|---|---|
| 31 | Tests miss study-invalidating bugs (11/28 killed) | **RESOLVED** | My round-1 28 mutants at fed38af: **27 killed**. The only survivor, `c>=2` dropped, is equivalent (see #6). The author's 2 added mutants are killed, so **29/30, as claimed**. All 5 required cases are killed: configs forced to 8/6/10 offsets, bias-removal sign, detector-error sign, 1 ms effect offset, duplicate-chunk assert. `>`→`>=` is now killed by an exact-boundary test. 6 new FC mutants survive (#7) |
| 22 | False-pass framing | **RESOLVED** | Recomputed CP upper bound. Bias removed: 0.0518–0.0631, above 0.05 in 30/30 cells. With bias: 0.0037–0.0495, 0/30. No detector: 0.0529–0.0598, 6/6. The docs, PR body and tables.md Claim checks state exactly this ("consistent with 0.05 … do not show ≤ 0.05"). The old "stays at or below nominal" is gone |
| 21 | "within 0.01 of the no-detector values" | **RESOLVED** | Docs now say "within 0.013 … (largest gap 12/4/10, 40 ms rise)". Recomputed 0.013 at 12/4/10 40 ms |
| 23 | nct over fit "1% to 10%" | **RESOLVED** | Docs now say "+0.6% to +9.8%". Claim-check subgroups recomputed: with bias 24 cells +1.5..+9.8; bias removed 30 cells +1.1..+6.3; no detector 6 cells +0.6..+6.4 |
| 14 | "other configs differ by at most 0.01 ms" | **RESOLVED** | Caption now "0.006 ms mean, 0.013 ms median, 0.004 ms SD". Recomputed 0.0063/0.0129/0.0039 |
| 3 | Smoke run undisclosed | **RESOLVED** | Disclosed in docs, PR body and REPORT: ids 900000-900007, afafe8b, `scratch/smoke.*`. smoke.json confirms 8 studies, first id 900000, head afafe8b, and configs and N_GRID identical to c818622. The heading is now "fixed before the 1000-study run". "Used only to find a report crash" can't be proven as intent. It is consistent with the code: `_fmt` returns "—" for a size with no study, and smoke.md shows 84 "—" |
| 30 | Session-4 caveats omitted | **RESOLVED** | Docs quote S4_verdict items 12/19/20 verbatim in substance: midrange 10.85, median 11.45, pure ≈ 11.3 ms; session 4 the one anti-conservative change, 2.3–4.9 ms, "keeping 6 ms costs nothing"; Almosnino 0.74 vs 0.72 vs 0.505. The 0.569 vs 0.555 (12/4/10 vs 12/6/10) recomputed |
| 33 | "DIAG.md accepted by Charlie" | **RESOLVED (as text)**; the fact itself is still UNVERIFIABLE | REPORT's only such line says "reported as accepted by Charlie via Seren … UNCONFIRMED". There is no "accepted" claim in the docs or PR body. Per Seren (relayed), Charlie has not confirmed it |
| 29 | Sensitivity (info) | **ADDRESSED**; one new wording issue (#16) | `sensitivity` command plus committed `sensitivity.md`. All 288 cells reproduce with my gate. The 0.807 (0.781–0.831) at 6 ms and 0.738 (0.710–0.765) at 5.5 ms are correct |

## Verdict table (round 2)
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | PR state | fed38af is a fast-forward of 358acf5; draft; CI 4/4 green | VERIFIED | — | `merge-base --is-ancestor 358acf5 fed38af` holds; 2 commits. REST API: 4 check runs `test (3.11)`×2 and `test (3.12)`×2, completed/success at fed38af, 2026-11-27 17:31–17:32 KST. PR draft, open, merged false, mergeable true | — |
| 2 | sim not rerun | Raw data, scored.json unchanged; analysis of stored results only | VERIFIED | — | scored.json and raw_manifest.sha256 unchanged 358acf5→fed38af. sha256 40/40. All chunks carry head c81862254a32. AST of 17 simulation/scoring functions identical to c818622; only `_summary`, `_claims`, `cmd_sensitivity` added. Note: chunk mtimes are now 2026-11-26 19:07 KST (round 1: 16:41), but content is byte-identical (box restore) | — |
| 3 | all numbers | Full rerun of my independent check | VERIFIED | — | All 60×2 + 12 pass counts, 20-point sweeps, ceil-n checks and nct identical to scored.json. n80 max \|Δ\| 5e-6. Bootstrap CI exact with the author's seed (3 cells). Integrity unchanged. Re-sim of 48 subjects with the fed38af package: EMG Δ 0, IMU Δ ≤ 4.9e-15 s; offsets of all 16000×6 subjects max Δ 1.4e-14 ms | — |
| 4 | author scripts | score/report/sensitivity reproduce | VERIFIED | — | Scratch rerun at fed38af: scored.json identical except `score_head`. tables.md 0 diff lines. sensitivity.md 0 diff lines. tables.md vs round 1: +9 lines (Claim checks), 0 removed | — |
| 5 | tests (R1 #31) | 29/30 mutants killed; the 5 named cases caught | VERIFIED | — | See the flag table | — |
| 6 | tests | Survivor `c >= 2` guard dropped is equivalent | VERIFIED | info | 0 differences in 1,187,340 block decisions on the real data (all cells, both tags, no detector, every grid n). 0 differences in 59,819 fuzzed blocks, 12,056 of them with 0 and 23,887 with 1 usable subject. Mechanism: `t.ppf(0.95, df≤0)` = nan, so `nan > gate` is False. Equivalence relies on scipy returning nan rather than raising | — |
| 7 | tests (new) | — | Coverage gap | minor | 12 new FC mutants: 6 killed, 6 survive. **4 real, in the new `sensitivity` command:** detected rows all use the 10 ms-rise EMG; no-detector row at 68.67 ms; no-detector row on config-0 offsets; SENS_MARGINS 9→10. The committed `sensitivity.md` is not pinned by a test, while `tables.md` is. **1 equivalent on this data only:** gate df from planned n instead of usable subjects (no subject here lacks trials; anti-conservative in general). **1 equivalent in practice:** reachable at effect ≥ 0 | — |
| 8 | docs, PR body (R1 #22) | Bias-removed CP upper 0.0518–0.0631 in all 30 cells: consistent, not ≤ 0.05; with bias ≤ 0.0495 | VERIFIED | — | Recomputed exactly; no detector 0.0529–0.0598 in 6/6 | — |
| 9 | docs (R1 #21) | Gap to no-detector power 0.013 (12/4/10, 40 ms) | VERIFIED | — | 0.597 vs 0.610 | — |
| 10 | docs, tables (R1 #23) | nct over fit +0.6% to +9.8% (with bias +1.5..+9.8, bias removed +1.1..+6.3, no detector +0.6..+6.4) | VERIFIED | — | Recomputed per group | — |
| 11 | docs, tables (R1 #14) | Configs differ from 8/6/10 by ≤ 0.006 mean / 0.013 median / 0.004 SD ms | VERIFIED | — | 0.0063 / 0.0129 / 0.0039 | — |
| 12 | docs (R1 #3) | Smoke run disclosed; plan fixed before the 1000-study run | VERIFIED | — | smoke.json facts as stated. "Only to find a report crash" is consistent with the code, but the intent can't be proven | — |
| 13 | docs (R1 #30) | Session-4 caveats added | VERIFIED | — | Matches S4_verdict items 12, 19, 20 and its top-3 #3 | — |
| 14 | REPORT (R1 #33) | DIAG acceptance marked UNCONFIRMED | VERIFIED | — | Charlie has not confirmed (relayed by Seren); the text now says so | — |
| 15 | docs, sensitivity.md (R1 #29) | 8/6/10 10 ms: 0.807 (0.781–0.831) at 6 ms, 0.738 (0.710–0.765) at 5.5 ms; 12/4/10 10 ms with bias 0.796 (0.770–0.821) at 8 ms, 0.871 at 9 ms; no detector 0.811 at 8 ms; "exact for no-detector rows, approximation for detected rows" | VERIFIED | — | All 288 sensitivity cells reproduced by my gate; at 6 ms they equal the main tables. Exact re-detection with the true lead actually changed: 12/4/10 at 8 ms **794** (0.768–0.819) vs approximation 796, 4 studies differ; 8/6/10 at 5.5 ms **737** (0.709–0.764) vs 738, 9 differ; per-trial lead SD of the difference 2.8 / 1.7 ms, mean ≈ 0. At 6 ms identical. The approximation is good to ±0.002 here | — |
| 16 | PR body, docs (new) | "12/4/10 reaches 0.8 only at a margin between 8 and 9 ms"; "the point estimate crosses 0.8 between 8 and 9 ms" | MISLEADING | minor | True for the 10 ms with-bias row (0.796 at 8, 0.871 at 9). The **no-detector row crosses between 7.5 and 8 ms** (0.780 → 0.811), and the same docs paragraph quotes 0.811 at 8 ms. Docs also say "margins 6.5, 7, 7.5, 8 and 9 ms were run" (5, 5.5 and 6 were run too; harmless) | "with bias, 10 ms rise: between 8 and 9 ms; no detector: between 7.5 and 8 ms" |
| 17 | tests | ruff clean; 230 passed, 7 xfailed | VERIFIED | — | Head fed38af: ruff "All checks passed!"; full suite 230 passed, 7 xfailed; test_sd_stress.py 27 passed | — |
| 18 | merge | Clean with #14 (6c7069e) and #15 (8210348) | VERIFIED | — | main still 0700330. merge-tree #16 alone clean. No files shared with #14 or #15. All 6 orders clean, **one identical tree 4bc5558e**. Triple merge: ruff clean, **303 passed, 7 xfailed** | — |
| 19 | REPORT.md (session file, not in PR) | Fix-round-2 status | WRONG (stale) | nit | The "Status … pushed, CI 4/4 green" line is followed by stale lines: "fixes committed locally, NOT PUSHED", "CI on the new head: not available until pushed", "Open after round 2: push + PR body + CI (blocked on the token)" | drop the pre-push lines |
| 20 | PR body | "no bit-for-bit re-simulation on the merged head was done" | VERIFIED (author's statement) | info | Still true for the author. FC's 48-subject re-sim at fed38af is bit-identical (#3) | — |
| 21 | carried items | All other round-1 VERIFIED items (tables, Fisher, realised spread, checks, methods, merge with main) | VERIFIED | — | Full rerun of sections 1–7: no change. The section 1–5 "BAD" lines in `check_PR16_r2_cmp.out` are the round-1 data tests of the *old* wording (0.01, 1–10%, "larger SDs"). They confirm the corrected values. The two "DONE:" lines fail because DONE.txt is now a one-line status (round-1 text moved to DONE_round1.txt) | — |

## Overall: **PASS** (round 2 of 3)
No critical or major findings, and no UNVERIFIABLE PR claim. All 8 round-1 flags are resolved in the code, text and data, and the info item is addressed. The sim was not rerun: raw hashes, scored.json and the simulation/scoring code are unchanged, and the author's outputs reproduce byte-for-byte.

Counts (21 rows): VERIFIED 18 (incl. 2 info); MISLEADING 1 minor (#16); coverage gap 1 minor (#7); WRONG 1 nit (#19, session file only).

## Top 3 problems
1. **The new `sensitivity` command is not pinned by tests (#7).** 4 real mutants survive: all rises read the 10 ms EMG; the no-detector row at 68.67 ms or on config-0 offsets; a changed margin grid. The committed `sensitivity.md` is correct today (288/288 reproduced), but a regression would go unnoticed. One more mutant (gate df from planned n) is equivalent only because no subject here lacks trials.
2. **"12/4/10 reaches 0.8 only between 8 and 9 ms" (#16).** That holds for the 10 ms with-bias row only. With no detector it crosses between **7.5 and 8 ms** (0.780 → 0.811).
3. **Stale status lines in REPORT.md (#19).** "NOT PUSHED" and "blocked on the token" contradict the line above them. Session file only.

## Open items (not defects)
- Charlie's acceptance of DIAG.md is still unconfirmed (Seren, relayed).
- Whether to quote the 1000-study 8/6/10 values in the row-12 doc (REPORT open item 2) is Charlie's call.
- If the author revises again, the next round is 3 of 3 (FINAL).

## Appendix: check scripts
All in `/workspace/fc_check/sessions_r1/`:
- `check_PR16_r2.py` → `check_PR16_r2_main.out` + `check_PR16_r2_out.json`: full independent recomputation (round-1 code, fed38af inputs).
- `check_PR16_r2_resim.py` → `check_PR16_r2_resim.out`: seed tree, all-subject offsets, 48-subject re-simulation with the fed38af package.
- `check_PR16_r2_cmp.py` → `check_PR16_r2_cmp.out`: round-1 sections 1–7 plus section 8 (Claim checks, corrected prose, smoke run, S4 caveats, DIAG, 288-cell sensitivity recompute, margin claims, stale text).
- `check_PR16_r2_sensexact.py` → `check_PR16_r2_sensexact.out`: exact re-detection vs the margin-shift approximation.
- `check_PR16_r2_author.sh` → `check_PR16_r2_author.out`: FF and diff scope, sim-not-rerun checks, author score/report/sensitivity rerun and diffs.
- `check_PR16_r2_mut.py` → `check_PR16_r2_mut.out`: 42 mutants (28 FC r1 + 2 author + 12 new FC).
- `check_PR16_r2_equiv.py` → `check_PR16_r2_equiv.out`: equivalence of the `c >= 2` survivor.
- `check_PR16_r2_merge.sh` → `check_PR16_r2_merge.out`: merges (6 orders), ruff, full suite on head and on the triple merge.
- Scratch: `src_PR16_r2/` (clone at fed38af, `pr16_body_r2.md`, `rerun/`), `src_PR16_r2_mut/`, `src_PR16_r2_wt/`.
