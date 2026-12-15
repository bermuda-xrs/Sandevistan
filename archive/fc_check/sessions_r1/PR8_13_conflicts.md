# FC conflict check: open PRs #8–#13 (+ #14 FYI) onto origin/main, 2026-11-26 KST

Heads (fetched from GitHub refs/pull/*/head, 2026-11-26 ~10:20 KST):
| PR | Head | Brief | Merge-base with main |
|---|---|---|---|
| main | afafe8b98b | — | — |
| #8 | e8c52e22c0 | matches | afafe8b |
| #9 | 335d4e586d | matches | afafe8b |
| #10 | 90493dc697 | matches | afafe8b |
| #11 | 126e56dc33 | (not given; same as round 1) | 504c035 |
| #12 | 38cc50a80c | (not given; same as round 1) | 504c035 |
| #13 | 88e46e3682 | matches | afafe8b |
| #14 | 1df8a947c7 | matches (FYI) | afafe8b |

Scratch clone `merge_sim_r2/repo`, worktree `merge_sim_r2/wt`. `git merge --no-ff --no-commit`, then a local commit to continue. No pushes.

## Findings
| # | Item | Result | Severity | Evidence |
|---|---|---|---|---|
| 1 | Pairwise merges onto main (21 pairs incl. #14) | **All clean** | — | `check_PR8_13_merge_out.txt` "Pairwise" |
| 2 | Sequential merges, **all 720 orders** of #8–#13 | **0 conflicts; 1 distinct final tree (7cbfbf3)** | — | `merge_sim_r2/orders_result.txt`. Numeric and reverse order both give 7cbfbf3 |
| 3 | Rebase chains onto main (numeric, reverse, 10-8-13-9-12-11) | All clean, tree 7cbfbf3 | — | Same output |
| 4 | #14 on top of all six | Clean (tree 4ce28ce); also clean pairwise with each | FYI | — |
| 5 | Shared files | README.md (#8, #10, #11, #12); `src/emg_onset_lead/sources.py` (#8, #10); `scripts/refine_wait_sd.py` (#10, #11, #12, byte-identical sha 36920d07…) | — | Merged README has the refine paragraph once and the "Sample rates" paragraph once, no "0.14 ms"/"3-17%"/"24 ms". #8's sources.py change is one comment line; #10 is the only PR that changes src logic |
| 6 | Semantic: tests on the all-merged tree | **All pass** | — | all six (numeric = reverse tree): `tests/` 203 passed, 7 xfailed; `research/` 27 passed; ruff clean. +#14: 222 passed, 7 xfailed; research 27 passed; ruff clean. Counts add up exactly: main 117 + #8 2 + #9 44 + #10 23 + #11 10 + #12 0 + #13 14 = 210 = 203 + 7; +#14 19 = 229 |
| 7 | Semantic: #10's numbers after all merges | Unchanged | — | `scripts/dataset_rates_check.py` (all 3 parts) on the all-six tree is **byte-identical** to its output at the #10 head. CLI default trials.csv on all-six equals main (sha 262e0ca7…) |
| 8 | GitHub status | All 7 MERGEABLE / CLEAN, base main | — | `gh pr view` (read-only) |

## Bottom line
No textual or semantic conflicts among #8–#13 at these heads, in any of the 720 merge orders. Order doesn't matter (one final tree), no rebase is needed, and the full suite passes on the merged result. #14 (FYI) is also conflict-free on top.

## Appendix
- `check_PR8_13_merge.sh` → `check_PR8_13_merge_out.txt`; `merge_sim_r2/orders_result.txt`; `merge_sim_r2/tests_all.txt`; `merge_sim_r2/all6_dataset_rates.md`
- Merged worktrees: `merge_sim_r2/all6`, `all6rev`, `all7`
