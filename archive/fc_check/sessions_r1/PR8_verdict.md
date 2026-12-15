# FC verdict: PR #8 `fix/seed-followups` (head e1792cb, base afafe8b), 2026-11-26 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/8 ("FC follow-up to #6/#7"), 2 commits (cf765d6, e1792cb), 8 files, +412/−99. The S6 `REPORT_v2.md` revision 3 (`/workspace/claude_sessions/6_latency-budget/`) was also checked, as Seren asked. It is **not part of this PR's diff**, because the file is outside the repo. **Everything is SYNTHETIC.** The check is read-only: no comments, reviews or pushes.

## Method
- **Diff:** `git diff afafe8b e1792cb` saved as `src_PR8/pr8_full.diff`. GitHub reports PR #8 as open and unmerged, mergeable_state `clean`, head e1792cbb, base afafe8b.
- **Own code (`check_PR8.py`):**
  - A: AST identity of the changed code.
  - B: pre-#7 reproducibility, using real worktrees at 504c035 vs e1792cb plus an independent generator.
  - C: bias split.
  - D: word padding.
  - E: S6 numbers with pint and own closed forms.
  - F: test constants.
  - G: catch rate of the stride-8 mutant.
  - H: Farrell & Weir 2008 text and PDF identity.
- **Own mutants (`check_PR8_mut.py`):** 23 mutants of `sources.py` in scratch copies, run against the head test file. `check_PR8_T2.py` checks the T2 collision.
- **Author scripts in scratch copies (`/tmp/fc8_*`):**
  - `scripts/mutate_synthetic_source.py` with the head tests, and again with the afafe8b tests swapped in.
  - `scripts/synthetic_source_spread.py`.
  - `derived_v3.py`.
- **Suite:** full pytest and ruff on a `git archive` of e1792cb. CI via the GitHub check-runs API.
- **Environment:** Python 3.12, numpy 2.5.5, scipy 1.18.1, pint 0.26.2, ruff 0.17.6.

## Claim table
| # | Section | Claim | Status | Severity | Evidence / correct value |
|---|---|---|---|---|---|
| 1 | PR body | "The only `src/` change is one comment (same AST)"; detectors, gate, defaults unchanged | VERIFIED | — | AST without docstrings is equal at afafe8b and e1792cb for `sources.py`, `row12_power_sim.py` and `test_row12_power_sim_seeds.py`. Parts 1–4 of `synthetic_source_spread.py` are unchanged (A) |
| 2 | Tests / script | `mutate_synthetic_source.py`: 20 mutants, all 20 caught, all 11 tests fail for at least one | VERIFIED | — | Author script rerun at head: "Mutants that get through: none. Tests that never fail: none.", exit 0. The output matches the earlier FC rerun line for line (`src_PR8/author_rerun/mut_head.md`) |
| 3 | PR body | The old test file lets 12 of the 20 through: M5, M5b, M8, M9–M15, M17, M18 | VERIFIED | — | Author script with the afafe8b test file: exactly those 12 survive, exit 1 (`mut_oldtests.md`). That run also shows `test_legacy_seeding_fails_these_checks` and `test_numpy_pads_short_seed_lists_with_zeros` fail for 0 of 20, which supports dropping them |
| 4 | Tests | A stream reused with a one-draw offset now fails | VERIFIED (by design) | — | Caught by the raw-word overlap test: author M5, M5b, M7; FC F5, N12 (angle noise reads the EMG-noise words), N13 (cross-subject offset by `advance(1)`). M5b and N13 are caught **only** by that test, which is its intended job |
| 5 | PR body | A stream "reused across seeds, now fails" | MISLEADING | minor | Cross-seed reuse is caught only when the colliding seeds are both among the 9 `STREAM_SEEDS`. FC N2 (subject tree rooted at seed + 64·s) and N8 (seed mod 10⁶) pass **all 11 tests**. FC N1 (stride 8) is caught only by `variance_components_match_design` through a correlation limit, and only by chance: 22 of 30 disjoint 64-seed pools fail, and pool 0–63 has 184 distinct subject nodes out of 1024 (G). M3 (stride 1), M8 (32-bit truncation), M18, N7 (mod 2³¹) and T2 are caught by design. The README wording ("across the 9 seeds it checks") is correctly scoped; the PR body is not |
| 6 | Tests | Gain, onset, EMG-noise and angle-noise draws are checked | VERIFIED | — | Gain/noise reuse mutants are all caught: FC N6 (gain from the subject stream's 2nd draw), N9 (angle restarts the trial stream), N11 (EMG noise restarts the trial stream), N12, N14 (gain from a deep-copied session generator); author M9–M15, M17. **N14 and M13 (copied generators) are invisible to the stream test** and caught only by the count test (plus the EMG/angle correlation for M13) |
| 7 | Tests | Trailing-zero variants | VERIFIED (by design) | — | F0/M0 (pre-#7 seeding), F2/M2, and T3 (trial list `[seed,s,ss+1,t]` = padded session list) are all caught by the stream and repeat tests. FC's T2 (`[seed,s]`, `[seed,s,ss+1]`, `[seed,s,ss+1,t+1]`), meant as a benign control, is in fact a word-boundary cross-seed collision: 26 stream pairs, each involving a seed ≥ 2³², e.g. seed 0 subject 1 = seed 2³² subject 0 (`check_PR8_T2_out.txt`). The 2³²-family seeds catch it by design |
| 8 | Tests | "A count check makes sure no draw bypasses the recorded generators" | VERIFIED; brittle | minor | Catches N3 (old collision via `Generator(PCG64(..))`), N14, M5, M9, M13. It also **fails a correct refactor**: FC N4 (same tree, `Generator(PCG64(seed))`) fails 2 tests. Any draw method other than `normal`/`uniform` would trip it the same way. The expected count of 2992 per 16x3x10 SHORT study is correct (F). N5 (`default_rng` imported by name) and N10 (EMG noise from the session stream, independent) correctly pass |
| 9 | Tests | Is any test tautological? | VERIFIED: none | — | Every test fails for at least one real mutant. `test_trials_do_not_depend_on_study_size` fails only for M16 (flat spawn). That is a reproducibility property, not a collision check, but it is a real one |
| 10 | Test docstrings | Old-seeding SD sqrt((8+6/3)² + 2·36/9 + 100/30) = 10.55 ms; tolerances "about 4 SE"; repeat chance "< 0.001" | VERIFIED | — | 10.5515 vs design 8.9069 ms. 4 SE: subject SD 0.707 (tol 0.7), session 0.306 (0.31), trial 0.161 (0.17), subject mean 0.788 (0.79), correlation 0.125 (0.125), gain SD 0.0186 (0.02), onset SD 0.0059 (0.006). Repeat test: 69,376 normals give P(false repeat) = 6.8e-4, below 0.001; 2112 uniforms give 2.2e-6 (F) |
| 11 | README, PR body | Seeded outputs from before #7 do not reproduce; seed-0 subject-mean SD 9.40 → 8.76 ms | VERIFIED | — | Real code at 504c035 vs e1792cb: 9.40 → 8.76. 0 of 480 trials are identical in lead, EMG, angle or gain, for both `SyntheticSource` and `MinJerkSource`. FC's own generator gives the same 9.40 / 8.76 (B). The author's part 2 table gives the same numbers |
| 12 | README, PR body | Bias 3.9 vs 4.00: 8x3x5 −3.996 [−4.258, −3.734]; 16x3x10 −3.927; difference vs the other 2160 is −0.092 [−0.469, +0.284], p = 0.556; 720/2880 trials; "no difference is shown" | VERIFIED | info | FC C reproduces every value: subset identity True; n 720/2160; planned −3.927 [−4.000, −3.854]. Author part 5 is identical. The wording "no difference is shown" is correct, but 6 seeds detect only differences ≥ 0.515 ms at 80% power, and the 3.927/3.996 gap is 0.07 ms. One missed (NaN) trial is excluded and the README does not mention it |
| 13 | README limitation | "3.9–4.0 ms short (3.927 ms over 16x3x10, 4.00 ms over the smaller 8x3x5)" | VERIFIED | — | −3.927 (mean of subject means) and −3.996 (rounds to 4.00). The two values are now labeled, which closes the PR #7 item |
| 14 | README, docs, docstrings, sources.py comment | Padding counts 32-bit words, not list items; `[2**40, 1, 2]` already fills the pool | VERIFIED | — | `[2**40,1,2]` == `[2**40,1,2,0]`: False. `[2**40,1]` == `[2**40,1,0]`: True. `[5,3]` == `[5,3,0]`: True (D) |
| 15 | docs/row12 | The `SyntheticSource` collision was fixed in #7; README:191–193 at 504c035 quoted 8.91; the row-12 results don't use `SyntheticSource` | VERIFIED | — | `row12_power_sim.py` imports only the detect, harness, latency and stats modules. 504c035 README l.191–193 quotes "about 8.91 ms" |
| 16 | Docstrings | 10.57 → 10.55 (theory) | VERIFIED | — | No "10.57" is left in any .py or .md at head |
| 17 | PR body | `ruff check .` clean; `pytest -q` 112 passed, 7 xfailed (3.11 and 3.12) | VERIFIED (3.12 local; 3.11 via CI) | — | Local: "112 passed, 7 xfailed in 256.60s"; ruff "All checks passed!" CI: 4/4 check runs `success` (test 3.11 ×2, 3.12 ×2), completed 2026-11-23 03:22–03:23 KST. Each run carries 1 annotation, which FC did not read |
| 18 | S6 v2 rev 3 (b) | Post-window term 42.71 ms (9.8 Hz) and 96.74 ms (3.9 Hz); totals 92.71 / 146.74 | VERIFIED | — | pint: 5 + 2 + 0.35/f gives 42.71 / 96.74 ms; totals 92.71 / 146.74 (+24.04 / +78.07 vs 68.67). t50 without AAF 72.96 / 92.83, with the 0.832 ms AAF 73.79 / 93.66, as the report discloses (E). The author's `derived_v3.py` rerun gives the same values |
| 19 | S6 v2 rev 3 L2b | Farrell & Weir 2008, "Analysis window induced controller delay for multifunctional prostheses", Proc. MEC '08, Fredericton, Aug 13–15 2008, https://hdl.handle.net/10161/2773, CC BY-NC-ND | VERIFIED (real) | — | The handle API resolves 10161/2773 to DukeSpace. DSpace item metadata: authors Farrell, Todd and Weir, Richard F.; 2008; "Proceedings of the MEC'08 conference, UNB". **There is no DOI**; the handle is the identifier. The re-fetched PDF has sha256 dbf748da…, equal to FC's copy, and MD5 6c11255f…, equal to the repository's stored checksum |
| 20 | S6 v2 rev 3 (a), (c) caveat | Table I (overlap, no voting): best ½Ta+τ, average ½Ta+½Tnew+τ, worst ½Ta+Tnew+τ. Covers "state-select controllers without proportional control". RevC is proportional, so "conservative" holds only under the 50% convention. 90% point 97.00 ms; Tnew 10 gives average 62.00 and worst 67.00 ms | VERIFIED | — | FC read the Table I image: all three formulas match. 6 of 6 quotes FOUND (H), including "state-select controllers without proportional control", "intended change in class", "less than 100 ms", "worst-case controller delay below", "majority of the analysis window" and "occurs instantly". pint: 57.00 / 97.00 / margin 3.00; 57.00 / 62.00 / 67.00 (E). The caveat is stated in (a) and in (c) Justification 1, scoped as asked |
| 21 | S6 v2 rev 3 | File references `out/derived_v3.md` and `10_pr-cleanup/out/fw2008_md5.txt` | UNVERIFIABLE (paths) | info | Both files are missing on the box; `out/` folders are dropped when the box is replaced. The content is confirmed independently: the `derived_v3.py` rerun matches, and FC's MD5 matches the DSpace checksum. The report itself leaves the paper's page numbers 225–228 unverified |

## Overall: **PASS**
- Every number in the diff reproduces from code: 9.40 → 8.76; −3.996 / −3.927 / −0.092 / p 0.556; 10.55; 2992; the tolerances; 112 passed / 7 xfailed.
- The 20/20 mutant claim and the 12/20 old-file claim are exact.
- The S6 values (42.71 / 96.74 / 97.00 / 62.00 / 67.00) match FC's pint numbers, and the Farrell & Weir 2008 citation is real and supports its scoped use.
- All four PR #7 open items are closed:
  - Offset reuse is caught by design.
  - The README reproducibility note is added.
  - 3.9 and 4.00 are labeled.
  - The non-seeding tests are dropped.
  - Gain, onset and noise draws are covered.
- No major findings.

## Top 3 problems
1. **Cross-seed coverage is limited to the 9 `STREAM_SEEDS`; the PR body overclaims (#5).**
   - Stride-64 and mod-10⁶ cross-seed reuse pass all 11 tests.
   - Stride 8 is caught only by chance (22 of 30 pools).
   - Fix the wording to "reuse among the 9 checked seeds now fails", or add seeds such as 8 and 64 to `STREAM_SEEDS`. That's a decision for the author or Charlie.
2. **The count test is brittle and is the only guard against copied generators (#6, #8).**
   - A correct `Generator(PCG64(seed))` refactor fails it.
   - Gain or angle draws from a deep-copied generator (N14, M13) are invisible to the stream test.
3. **The bias comparison is underpowered and leaves a gap; the S6 report has dangling file paths (#12, #21).**
   - 6 seeds resolve only ≥ 0.515 ms, so "no difference is shown" is correct but weak.
   - 1 missed trial is excluded without mention.
   - The S6 rev 3 report cites two `out/` files that no longer exist on the box. Their content is confirmed independently.

## Unverified / limits
- Python 3.11 was not run locally; it is covered only by green CI.
- The CI annotations (1 per run) were not read.
- The page numbers 225–228 of Farrell & Weir 2008 are unverified (the PDF has no page numbers).

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_PR8.py` → `check_PR8_out.txt`, sections A–H.
  - Earlier lost run: section E used an O(n²) `np.convolve` on 10⁶ points and never finished. It now uses `fftconvolve`.
  - Section G was added.
- `/workspace/fc_check/sessions_r1/check_PR8_mut.py` → `check_PR8_mut_out.txt`: 23 FC mutants.
  - Re-typed check_PR67 set: F0–F6.
  - New: N1–N14, T2, T3.
  - Benign controls: N4, N5, N10.
  - Run time 8 m 47 s.
- `/workspace/fc_check/sessions_r1/check_PR8_T2.py` → `check_PR8_T2_out.txt`.
- Author reruns in `src_PR8/author_rerun/`:
  - `mut_head.md` (20/20, exit 0)
  - `mut_oldtests.md` (12 survivors, exit 1)
  - `spread_head.md` (parts 1–5)
  - `derived_v3.md`
- Suite logs: `src_PR8/pytest_pr8.log`, `src_PR8/ruff_pr8.log`. Diff: `src_PR8/pr8_full.diff`.
- Farrell & Weir 2008: `src_S6_v2/sources/farrell_weir_2008.{pdf,txt}`, Table I `f08img/t-000.png`, re-fetched to `/tmp/fw2008_refetch.pdf` (same sha256).
