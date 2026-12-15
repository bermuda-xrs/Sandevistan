# FC conflict check: PRs #10 / #11 / #12, 2026-11-26 KST

Heads 46f8b52 / 126e56d / 38cc50a, all branched from 504c035. main = afafe8b (#6, #7 merged). Scratch clone: `merge_sim/repo`. No pushes.

## Findings
| # | Item | Result | Severity | Evidence |
|---|---|---|---|---|
| 1 | `scripts/refine_wait_sd.py` | **Byte-identical** in all three | — | SHA-256 36920d07…26d9cb at each head. Run at each head and on the merged tree, the outputs are byte-identical (`cmp`) |
| 2 | README edits | **Same refine hunk in all three; no content contradiction** | — | #11 and #12 have the identical README blob (17df9f3). #10 has the same refine hunk plus its own "Sample rates" paragraph and an Output line. No PR reverts another's fix. The merged README has the refine paragraph once and no "24 ms" |
| 3 | Text conflicts: merges | **None, in all 6 orders, onto main afafe8b and onto 504c035** | — | Every merge is clean. The final tree is the same in every order (54b9c79 on main, 1c6d093 on 504c035). Git merges identical hunks cleanly, so the second and third PRs **don't need a rebase for text**. GitHub reports all three MERGEABLE |
| 4 | Text conflicts: rebase chains | None | — | Rebasing in sequence onto main (3 orders) is clean, same tree 54b9c79 |
| 5 | Merged tree works | All checks pass | — | main+#10+#11+#12: pytest 139 passed, 7 xfailed (146 collected = 117 main + 19 + 10); research tests 27 passed; ruff clean; refine script output identical |
| 6 | **Content interaction with main (#7), not between the three** | PR #10's README rate numbers stop reproducing once merged | **major (docs), PR #10** | They are from pre-#7 seeding. On main+#10, same seeds: max shift 0.170 ms (README ≤ 0.14), SD −1.0 to +6.6% (README 3–17%), misses 0. Conclusion unchanged. Details in `PR10_verdict.md` #4. PR #8 (open, e1792cb) adds the README note that pre-#7 outputs don't reproduce, but the rates paragraph itself is unlabelled |
| 7 | PR #10 defaults on main | Unchanged | — | main vs main+#10 CLI trials.csv byte-identical in 4 configurations |
| 8 | Same-quantity figures in the merged README | Compatible, not contradictory | nit | The pre-existing grid paragraph says production per-trial SD at 150 ms / SNR 3 is "about 14.2–14.5 ms"; the new refine paragraph says "13.8 and 15.0 ms". Different seeds, overlapping ranges. Optional cross-reference |

## Bottom line
There are no text conflicts and no content conflicts among #10/#11/#12. Merge order doesn't matter (identical final tree), and no rebase is needed for the shared README hunk or script. The one real content issue is between PR #10's README numbers and the #7 seeding already on main (item 6).

## Appendix
- `check_PR10_11_12_merge.sh` → `merge_sim/merge_out.txt`
- Merged trees: `merge_sim/main_plus_10`, `merge_sim/main_plus_all`; `merge_sim/pytest_main_plus_all*.txt`, `ruff_main_plus_all.txt`, `refine_main_plus_all.md`
- `check_PR10_rates.py` → `check_PR10_rates_out.txt`; `check_PR10_cli.py` → `check_PR10_cli_out.txt`
