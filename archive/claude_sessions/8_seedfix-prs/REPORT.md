# REPORT: seed-fix PRs (session 8). ALL SIMULATED NUMBERS ARE SYNTHETIC

Nothing was merged or force-pushed. Protected values and figshare were not touched.

## PRs (base main 504c035, both open, `mergeable_state` clean)
| PR | Branch | Head | Content |
|---|---|---|---|
| https://github.com/bermuda-xrs/Sandevistan/pull/6 | `sim/row12-power-seedfix` | f26fd4222ecbd7e1ea20c69f20dffdcc5a43d726 | S1 at de14849 + one wording commit (docs and module docstrings) |
| https://github.com/bermuda-xrs/Sandevistan/pull/7 | `fix/synthetic-source-seeds` | 524059cd81a9f853a07a1934c78c447b4b135e60 | `SyntheticSource` seed fix, regression test, regenerated numbers |

CI (GitHub Actions `ci`, checks API, read at the heads above). Each PR has 4 check runs; names repeat because the workflow runs on both push and pull_request:
| PR | `test (3.11)` | `test (3.12)` |
|---|---|---|
| #6 | success, success | success, success |
| #7 | success, success | success, success |

## 1. S1 branch pushed (PR #6)
- Pushed with de14849 as an ancestor. PR body = `/workspace/powersim-fix-pr-body.md`, with the mechanism corrected and "fixed separately in #7" added. No number changed.
- Local pytest, 3.12: 101 passed, 7 xfailed (`out/pytest_s1_py3.12.log`). That run was before a docstring line-wrap amend of the unpushed commit; CI ran on the final head.
- I first committed with a ruff E501 failure, caught it before pushing and amended locally. Nothing pushed was rewritten.

## 2. `SyntheticSource` seed collision (PR #7)
- `src/emg_onset_lead/sources.py`: `SeedSequence(seed).spawn` tree, subject > session > trial (same keys as FC's variant B). Detectors, defaults, gate and test bounds unchanged.
- `tests/test_synthetic_source_seeds.py`: 9 tests. With the 504c035 `sources.py` put back: **6 failed, 3 passed** (`out/mutation_old_seeding.log`; the 3 that pass are the negative control, the numpy padding rule, and study-size independence). With the fix: 9 pass.
- Full suite: 103 passed, 7 xfailed on 3.11 and 3.12 (`out/pytest_seedfix_py3.11.log`, `_py3.12.log`), run before a comment re-wrap in `tests/test_harness.py`; CI ran on the final head. PR #6 and #7 combined locally: 110 passed, 7 xfailed (`out/pytest_combined_py3.12.log`), no conflicts.
- Numbers come from `scripts/synthetic_source_spread.py` and `scripts/bias_guard_band.py`, rerun at 524059c with identical output:

| Quantity (SYNTHETIC) | 504c035 | Now | Output file |
|---|---|---|---|
| Subject-mean true-lead SD, 640 subjects (ms) | 10.553 [10.005, 11.166] | 9.138 [8.664, 9.669] | `out/synthetic_source_spread_py312.md` |
| same, 6400 subjects | 10.586 [10.406, 10.773] | 8.961 [8.808, 9.119] | `out/synthetic_source_spread_400seeds.md` |
| In-family bias (ms) | -3.930 [-4.054, -3.807] | -3.927 [-4.000, -3.854] | `out/bias_guard_band_504c035.md`, `_new_py312.md` |
| u (ms) | 0.139 | 0.135 | same |
| Gate with w = k*u, k = 1/2/3 (reported only) | 68.809 / 68.947 / 69.086 | 68.805 / 68.940 / 69.075 | same |

  - Design SD 8.907 ms; theory for the old seeding 10.551 ms. The gate stays 68.67 ms.
  - README claim "seed 0's subject-mean spread can be a couple of milliseconds" was not supported; seeds 0-5 give 6.89-9.53 ms (true lead). Corrected.
  - The test comment on the smoothstep lead bias was 3.88 ms; now 4.00 (measured -3.996).
  - numpy 2.4.6 (3.11) and 2.5.5 (3.12) give the same tables.

## 3. Mechanism wording
Verified in numpy source and by running code (`scripts/verify_seedseq_padding.py` → `out/seedseq_padding_py3.11.txt`, `_py3.12.txt`):
- `[5, 3] == [5, 3, 0] == [5, 3, 0, 0]`, but `[1, 2, 3, 4] != [1, 2, 3, 4, 0]`. Short lists are padded with zeros to the 4-word pool; trailing zeros are not dropped.
- Source: numpy v2.5.5 `numpy/random/bit_generator.pyx`, `mix_entropy`, lines 363-370 (https://github.com/numpy/numpy/blob/v2.5.5/numpy/random/bit_generator.pyx#L363-L370), and the comment in `get_assembled_entropy`, lines 401-410 (spawn keys: zero fill to avoid conflict, gh-16539). Cached in `src_cache/`. Default pool size 4: https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html
- Fixed in: `docs/row12_power_sim.md`, the docstrings of `scripts/row12_power_sim.py` and `tests/test_row12_power_sim_seeds.py` (code identical by AST), `1_seed-fix/REPORT.md` (plus a revision note), and the PR body. Pre-edit copies: `out/S1_REPORT_before.md`, `out/powersim-fix-pr-body_before.md`.
- Not edited: the commit message of 6a94c6b ("drops trailing zeros"), that of de14849 ("trailing-zero collision") and `/workspace/powersim-fix-task.md` still use the old wording. Changing the messages would need a force-push; f26fd42's message supersedes them.

## 4. S6 report, revision 2
`/workspace/claude_sessions/6_latency-budget/REPORT_v2.md`; the original `REPORT.md` is untouched.
- 100 ms is now stated as a tolerance threshold (90% of users under a three-block change), a pure EMG-to-motor-command delay excluding the actuator, so torque t50 vs 100 ms is stricter than the source. Cited to the full text (PMC8173529).
- Chen elbow 3.9 Hz and single SEA 9.8 Hz (−3 dB) are stated as the source values. The original computed rows at 3.7 and 9.6 Hz keep their numbers and are relabelled (forearm SP DOF; 45° phase margin). FC's results for 9.8 / 3.9 Hz are added and marked FC; I reran FC's script with identical output (`out/check_S6_fc_rerun.txt`).
- FC items #2-3, #6, #7, #10, #12, #13, #15, #17, #18 are addressed (table in the report). Every decimal number in v1 is still in v2 (script check). One new derived number: 57.000 ms (`derived_v2.py` → `out/derived_v2.md`).

## 5. ADDENDUM (21:00 KST): S2, S3 and S5 report wording
All three verdicts exist (`/workspace/fc_check/sessions_r1/S2_verdict.md`, `S3_verdict.md`, `S5_verdict.md`; each PASS). `REPORT_v2.md` was written beside each original. The originals are untouched (SHA-256 same before and after) and no numeric value was dropped (token-count check; the only dropped token is the "02" in one "HS02" mention). PRs #6/#7 were not touched.

| Report | What v2 changes | Evidence |
|---|---|---|
| `5_causal-detectors/REPORT_v2.md` | #4: the 0.1 s refine wait is in no controller path and is not live delay; only 17-40 ms against the hold is, triggered mode only. #18: detector claims scoped to white noise; FC's shaped-noise recalibration table added | FC `check_S5.py` -> `check_S5_out.txt`; table extracted by `scripts/s5_coloured_table.py` -> `out/s5_coloured_table.md` |
| `3_ml-ramp-onset/REPORT_v2.md` | #9: smoothstep 10 ms kills attributed to the filter/delay step; only exponential 80 ms shown to be shape-driven. #3/#10: KILL scoped to this implementation and seed set. #18: EURASIP article 867853 added | FC `check_S3_diag.py` -> `check_S3_diag_out.txt`, `check_S3_out.txt`; `scripts/s3_pipeline_shift.py` -> `out/s3_pipeline_shift.txt` |
| `2_real-rise-times/REPORT_v2.md` | #12: 32.9 ms marked as a biased full-rise reading. #23/#30: SNR gap 4.7 against 15, lead-error SD 3.05 -> 6.23 ms | S2 `out/final_checks.txt` (b); FC `check_S2_out.txt` section H; `scripts/snr_gap_same_seeds.py` -> `out/snr_gap_same_seeds.txt`; `out/s2_fullrise_bias.txt` |

Where the evidence differs from the short wording in the addendum (all stated in the reports; SYNTHETIC):
- **S2 SD pair crosses seeds.** 3.05 ms is on seeds 100-115, 6.23 ms on 500-515. I ran both on the same seeds: 3.05 -> 6.28 and 3.01 -> 6.23 ms. The gap holds.
- **S5 range is white-noise only.** Under FC's shaped noise the saving over all detectors is 11.8-42.5 ms. BOCPD's drop (26.8 ms) is at SNR 3 only. FC's thresholds there are set and judged on the same 60 h, at 0.0175/min rather than 0.0062/min, with no CI.
- **S3 "only exponential 80 ms" means confirmed in both FC tests.** Exponential 10 and 40 ms are mixed (author's unfiltered fit still early; FC's own fit not, or not run) and 20 and 30 ms were not tested. FC's diagnostic does not separate band-pass, whitener and delay, and uses a fixed window.
- **EURASIP article number:** the S5 verdict (#21) says Crossref has none; the S3 verdict (#18) says 867853. Crossref (fetched today, `src_cache/crossref_staude_eurasip.json`) and the Springer page give volume 2001, issue 2, article 867853.
- README lines for the triggered-mode quote are 162-163 (FC says 161-162).

## Open items
1. Charlie merges after Fact Checker. #6 and #7 are independent and can merge in either order. After #7 merges, `docs/row12_power_sim.md` in #6 still describes the collision at 504c035 as "Not fixed here"; it is correct for that commit.
2. `tests/test_row12_power_sim_seeds.py` and the script docstring quote 10.57 ms for the old scheme; the doc quotes 10.55 ms (theory). Left as is: "do not alter its numbers". It deserves a one-line clarification.
3. Seeded outputs from before #7 do not reproduce at the same seed. Anyone comparing with older `run --synthetic` output should know.
4. The early IMU onsets on noise (FC S1 item 12) are unresolved and outside this task.
5. Farrell & Weir 2008 (MEC) is still unread.
6. S2/S3/S5: committed results/docs files, `PR_BODY.md` and `DONE.txt` still carry the old wording (the addendum asked for `REPORT_v2.md` only). They need the same edits before those branches become PRs.
7. FC minor items outside the addendum are listed as not addressed at the end of each v2: S2 #6, #10, #16, #21, #22, #27; S3 #7, #19; S5 #5, #13, #17.
8. README line 56-57 says the 150 ms / SNR 3 per-trial SD is 24 ms without the refine wait and 14 ms with it. FC's sweep gives SD 13.39 ms without it (with a bias of +37.10 ms) and 13.36 ms with it (`check_S5_out.txt` section 4). Generators differ; not investigated.
