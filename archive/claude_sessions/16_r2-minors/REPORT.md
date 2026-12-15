# Session 16: FC round-2 minors (#8, #9, #10, #13)

**PR (draft):** https://github.com/bermuda-xrs/Sandevistan/pull/15, title "FC round-2 minors for #8, #9, #10, #13", base main (0700330), branch `fix/fc-r2-minors`, worktree `/workspace/sv-r2minors`.
**Head SHA:** `2d78cbd1b782d8aa618bf0cc62e1b9198431a84b` (2 commits on 0700330). Nothing merged, no force-push.
**Precondition:** fetched origin; #8, #9, #10, #11, #12, #13 all `merged: true` (merged 2026-11-26 01:47–01:51 UTC; main = 0700330, "Merge pull request #13").

## CI on the PR head (checks API, all completed 2026-11-26 06:02–06:03 UTC)
| Check | Result |
|---|---|
| test (3.11), push | success |
| test (3.11), pull_request | success |
| test (3.12), push | success |
| test (3.12), pull_request | success |

Local: `ruff check .` clean; full suite 214 passed, 7 xfailed on py3.12 (`results/full_suite_head.txt`, run at the code of the first commit; the second commit only changed comments and docs).

## Per-item status
1. **#8 DONE.** Docstring example now `np.random.Generator(np.random.PCG64(ss))` with a spawned `ss` (`tests/test_synthetic_source_seeds.py`). Draw-count test untouched. No `src/` change in this PR (`git diff origin/main --stat -- src` empty).
2. **#9 DONE (docs only; one choice left open).** Template `scripts/ba15_testplan.template.md` and rendered `docs/ba15-testplan.md`: Phase B step 4 (sham schedule), step 6 (session ends after the fault), new step 8 (INVALID re-run rule), score rules bullet, A11, §7 log field, open items 8 and 9. `ba15_numcheck.py --write` changed no number: `docs/ba15_numbers.json` unchanged, numcheck OK, 44 numcheck tests pass. 59 x 1, fixed window, pass rule, protected values untouched.
   - Sham schedule (ASSUMPTION, my design choice, flagged as open item 9 for Charlie/FC): each subject is randomised with equal chance to *fault only* or *one sham, then the fault*; never a sham after the fault. This removes FC's "before and after" contradiction. The A11 cue risk is stated, not solved.
   - INVALID: found before any release, restart on the same subject. Fault trial INVALID after a release, not repeated on that subject, new subject enrolled so there are 59 valid first-exposure fault trials. A drop in an INVALID trial still fails the zero-drop test.
3. **#10 DONE.** README: `--fs-imu` above 20 Hz runs with exit 0; only 125/150 Hz tested; 2x1x3 seed 0, mean true lead 91.6 ms: 88.3 (150 Hz), 86.9 (50), 81.1 (25), 82.6 ms (20.5); six trials, shows a shift is possible, not its size. Source: new part 4 of `scripts/dataset_rates_check.py` (parts 1–3 unchanged), output `results/pr10_imu_rates_part2_4.md`.
4. **#13 DONE.** `guard()` in `scripts/t10_protocol.py` has three new INVALID conditions (constants `QUIET_TOL` 0.10, tail window with `SETTLE_TOL` 0.15, `CONFIRM_MS` 10 / `CONFIRM_LEVEL` 0.75, all ASSUMPTION engineering choices, rationale in the code and in `docs/t10-assist-arrived.md`). No per-trial t50 logging. t50 and the `docs/t10` outputs unchanged (byte-identical, 0/4000 synthetic runs INVALID, regeneration test passes).

| FC item | Probe | Main (0700330) | Head | Source |
|---|---|---|---|---|
| #10 late change | 40 % at 20 ms + 60 % at 551/560/590 ms | PASS t50 20.5 | INVALID (tail) | `results/pr13_edgecases_main.txt`, `_head.txt` |
| #13 pre-T0 rise | ramp starting 30 ms before T0 | PASS t50 21.5 | INVALID (T0 sample) | same |
| #12 spike | 8x step, 1 sample, 1 of 10 repeats, slow ramp | PASS t50 10.0 | INVALID (crossing does not hold) | same |
| #11 random walk, no assist | PASS count | 5/3000 indep, 7/5000 common-mode | 0/3000, 1/5000 | `results/pr13_randomwalk_main_vs_head.txt` |

   - **8 new tests fail on main's script** (late change x2, late pulse, dip, pre-rise, spike, random-walk x2: `results/pr13_tests_on_main_before_fix.txt`: 8 failed, 16 passed). Pin tests (small rise, small late change, noisy valid step) pass before and after on purpose.
   - **Mutation check:** 14 mutants of the new code (check removed, tolerance x3 ways, one-sided, tail window, tail reference, confirm level 0 and 1.0, confirm window, median to max), all killed (`results/pr13_mutation_out.txt`). First pass had 4 survivors (one-sided start, tail tolerance 1.0, short tail window, an equivalent mutant I dropped); tests added for the first three, the 4th (`hit[i].any() and` removed) is equivalent because NaN crossings are already INVALID.
   - **Cost / limits (stated in the spec):** the T0 check is not noise-scaled; with 20 % per-trial sensor noise 42/300 valid runs (10 repeats) and 6/300 (20 repeats) are INVALID, 0 before (`results/pr13_false_reject_head.txt` vs `_main.txt`). Still not caught: a change at 599 ms, a spike burst of 5 ms or longer, a spike on a trace already above 37.5 % of the step, a small random-walk residual, the slow first-order tail, and ensemble masking (6 x 20 ms + 4 x 300 ms reads 20.5 ms, `results/pr13_limits.txt`).

## FC check scripts rerun against this head
Copies in `fc_reruns/` (FC's own folders untouched), outputs in `fc_reruns/out/`. Python = FC's venv (numpy 2.5.5, scipy 1.18.1, pint 0.26.2).
| Script | Result at head |
|---|---|
| `check_PR8_r2_mut.py` (patched: repo path, pool 2) | output identical to FC's saved `check_PR8_r2_mut_out.txt` except the wall-time line: BASE 0/11, all real bugs caught, N4/P4 fail only the count test as documented, N5/N10/T2 benign, P2/P3 out-of-list pass (disclosed). `out/check_PR8_r2_mut_head_out.txt` |
| `check_PR8_r2.py` | NOT rerun: it analyses fixed revisions (504c035, e8c52e22) in FC's clone; this PR touches no `src/` and no README numbers from #8. |
| `check_PR9_r2.py` | rc 0, output identical to FC's saved (repo-independent, own ODE). `out/check_PR9_r2_head_out.txt` |
| `check_PR9_HE_pathpatched_r2.py` (plan path -> head) | 1044 tokens, 933 match, 111 without counterpart; the unmatched-token list is identical to FC's r2 run (1035 / 924 / 111). The 9 extra tokens are in the new text and all match. `out/check_PR9_HE_rerun_head_out.txt` |
| `check_PR10_r2.py` (patched: paths, SHA, part-2 regex limited to before the new part 4; first run crashed on that regex, kept as `..._run1_crashed.txt`) | rc 0. Sections A–H all as at FC's round 2: shift 0.170 ms, CIs contain 0, SD -1.0 % to +6.6 %; author script clean clone `--procs 1/2` byte-identical, parts 1–3 numerically identical to FC; README claims all True; defaults identical to main; boundaries and ValueError unchanged. `out/check_PR10_r2_head_out.txt` |
| `check_PR13_r2.py` (patched: repo, HEAD, OLD=origin/main) | rc 0. B: all 4 `docs/t10` outputs rerun == committed == round 1 (c1b1df8e…, b95f1ad8…, efb6ead5…, f7db7f6e…), stdout == session 14. D: pre-rise, spike, three late-change rows now INVALID. E: noise-only PASS 0/300 (white, walk, pink), common-mode walk not-INVALID 1/1000, PASS 0/1000. F: 0/49 and 0/38 false rejects, noise sweep 0/300 at 5 %, 1/300 at 10 %, 42/300 (M=10) and 7/300 (M=20) at 20 %. G: 6x20+4x551/560 now INVALID, 6x20+4x300 still PASS (known, Charlie's pending decision). Its "mine" column is FC's own re-implementation of the OLD guard, so it still says PASS on the new edge cases. `out/check_PR13_r2_out.txt` |
| `check_PR13_r2_mut.py` (patched: repo; one mutant's pattern made unique) | 12 killed, 2 survive, both as in FC's round 2: `floor > -> >=` (boundary untested, pre-existing) and `abs(step)` in settle (equivalent). `out/check_PR13_r2_mut_out.txt` |
| `check_PR13_r2_sweep.py` | rc 0, independent of the repo (same output as FC's). `out/check_PR13_r2_sweep_out.txt` |

## Assumptions
- Sham schedule (equal chance fault-only / sham-then-fault, sham only before the fault) is my design choice, not FC's and not Charlie's.
- `QUIET_TOL` 0.10, tail check at `SETTLE_TOL` 0.15, `CONFIRM_LEVEL` 0.75 and `CONFIRM_MS` 10 are engineering choices (ASSUMPTION), not sourced.
- Random-walk seeds `1000+i` and `5000+i` follow FC's generator; counts are from my own run (`work/rwfinal.py`).

## Open items
1. Charlie / FC: sham schedule and its cue risk (plan open item 9); zero shams is the alternative.
2. Per-trial t50 logging: not added (Charlie's decision pending); ensemble masking unchanged.
3. Pre-existing and not touched: `floor >` boundary has no test; README "24 ms without the wait"; S6 report cites two missing `out/` files (outside the repo).
4. Mistake, fixed: I ran `ruff format .` on the whole repo once by accident; I reverted every file I did not intend to touch before committing (diff is 8 files).

Files: `results/` (outputs above, PR body), `work/` (my scripts: explore, stats, rw*, fr*, mut13, limits), `fc_reruns/`.

---

# Fix round 2 (of 3) on PR #15

Charlie's decision (via Seren, 17:16 KST): fix the leftovers of `PR15_verdict.md` first, then merge. PR stays a draft, nothing merged, normal push only.

**Head SHA:** `82103483384e53a8fbc9af99a4e0659a7b8359a5` (commit "PR #15 fix round 2…", on top of 2d78cbd). **PR body updated** (`results/pr_body_fix2.md`).
**CI on this head (checks API, completed 2026-11-26 09:04–09:06 UTC):** test (3.11) push success, test (3.11) pull_request success, test (3.12) push success, test (3.12) pull_request success.
Local: `ruff check .` clean; full suite 232 passed, 7 xfailed (`results/fix2_full_suite.txt`). No protected value and no PR #9 threshold touched; `docs/ba15_numbers.json` only gained keys (no existing value changed).

## Items from the verdict
| Verdict item | What was done | Evidence |
|---|---|---|
| #24 "mutation-checked" overclaim (16 of 26 survive) | Strengthened the tests instead of rewording alone: every new threshold is pinned from both sides on noise-free traces (floor `>`, T0 offset 0.079 / 0.118, T0 sample exactly, tail 0.129 / 0.162, tail direction, tail window start, tail reference = whole plateau, hold level 0.30 / 0.375 / 0.40 incl. the `>=` boundary, burst 4 / 5 / 6 ms, huge spike, sub-threshold blip). 18 new test cases. FC's 40 mutants: **38 killed, 2 survive, both equivalent** (`abs(step)` in the settle check; never-crossing row counted as held). 4000 random traces (57 PASS / 251 FAIL / 3692 INVALID): 0 status differences for either. The claim in the spec and PR body is now worded exactly, including that round 1 had run only 14 mutants. | `fc_reruns/out/check_PR15_t10_mut_fix2_out.txt`, `results/fix2_equivalent_mutants.txt` (`work/equiv.py`) |
| #21 false-reject region understated | Re-measured: 5 seeds x 300 runs per cell, Clopper-Pearson. Region starts near 15 % noise: 10 repeats 3.6 % (15 %), 12.5 % (20 %), 27.1 % (25 %), 49.7 % (30 %); 20 repeats 0.2 %, 2.6 %, 8.1 %, 14.8 %; before round 2: 0 up to 25 % (8.5 % at 30 % with 10 repeats, step/SD < 10). INVALID seen up to step/SD 32, not "10–20". Both unscaled checks named (T0 sample is the reason in 175 of 187 INVALID runs at 20 %, crossing-holds adds 13; at 25 %: 317 and 119). Gaussian check 2Φ(−0.1·step/SD): 4.6 % at 20, 1.2 % at 25, 0.27 % at 30. Spec table, code comment and PR body rewritten. My own numbers differ slightly from FC's draws (FC: 4.3 / 13.2 / 26.8 / 46.9 %), same picture. | `results/fix2_false_reject_head.txt`, `_main.txt`, `results/fix2_gauss_t0_rate.txt` (`work/fr_sweep.py`) |
| #14 margin 0.082 → 0.0908 | On the 4000 committed runs: record end max 0.0908 (headroom 1.65x), T0 offset max 0.0485, plateau halves 0.0810. Spec table, code comment and round-2 bullet corrected; FC's own margins script gives the same 0.0908 / 0.0485. The 0.082 came from a separate fresh draw (`work/stats.py`, seed 11). | `results/fix2_margins_4000.txt`, `fc_reruns/out/fix2/check_PR15_t10_margins_out.txt` |
| #17 wrong explanation (−30 ms ramp "true about 50 ms") | Replaced: the ramp reaches half of its final value about 20 ms after T0 (clean 20.5 on the sample grid; FC 20.0); the check rejects torque that is not causal from T0, it does not correct an early reading. Boundary on clean ramps: starts up to 10 ms before T0 valid (offset 0.0983), 11 ms INVALID (0.1079). | `results/fix2_probes.txt` |
| #9 and #12 round-2 nits not addressed | PR9 (numcheck, no value changed): window-edge row/header label now 47.95 % (was "48 %"); stop-contact share also given with the DROP edge lowered by U_t, 8.97–11.77 % beside 9.05–11.86 %, and the plan states both assume exactly 59 released fault trials (INVALID replacements add exposures; verdict #8); "Rejected by Charlie" replaced by wording that reads it from the 59 x 1 choice relayed by Seren (01:25 KST); logged data rate 0.84 MB/s, 8.4 MB per 10 s record, labelled ASSUMPTION A21 (14 channels from FC's count, 4-byte samples, 10 s record); IRB item 8 no longer lists "sham ratio" (item 9 owns it, verdict #6). PR10: "at or below 400/9, about 44.44 Hz"; ValueError comes at `Harness.run`, not at construction; "pooled mean lead (mean of subject means)"; worst case 20.001 Hz added to the README and to part 4 of `dataset_rates_check.py` (75.2 ms, −16.4 ms; verdict #10). | `docs/ba15_numbers.json` diff = added keys only; `results/pr10_imu_rates_part4_fix2.txt` |
| Other info/nits in the verdict | Blind span stated: a 60 % step at 594 ms is INVALID, at 595 ms or later PASS (#19); FAIL → PASS spike case on a trace above about 37.5 % (ramp 40/140, true t50 110 ms, spike at 90 ms or later reads PASS; #18); T0-sample glitch behaviour (above 1.0 x the step in 1 of 10 repeats on the T0 sample only; #25); stale "README still says 24 ms" line removed from the PR body (#28: README already says about 19–20 ms). | `results/fix2_probes.txt` |

## FC scripts rerun at the new head (patched copies in `fc_reruns/`, outputs in `fc_reruns/out/fix2/`)
- `check_PR13_r2.py`: rc 0; all 4 `docs/t10` outputs rerun == committed == round 1; edge cases INVALID; noise-only PASS 0/300 (white, walk, pink), common-mode walk not-INVALID 1/1000, PASS 0/1000; 0/49 and 0/38 false rejects; its "mine" column is FC's own old-guard re-implementation.
- `check_PR13_r2_mut.py`: 13 of 14 killed; the survivor is `abs(step)` (equivalent). The `floor >` boundary mutant, a survivor in round 2, is now killed.
- `check_PR13_r2_sweep.py`: rc 0 (repo-independent).
- `check_PR15_t10_mut.py`: 38 of 40 killed, 2 equivalent survivors (see above).
- `check_PR15_t10.py`: rc 0 (1m33s), `check_PR15_t10_margins.py`: rc 0, margins 0.0908 / 0.0485; its hold-level-1.0 probe gives 228/1500 = 15.2 % INVALID at 10 % noise, as the code comment says.
- `check_PR8_r2_mut.py`: output identical to FC's saved one (apart from the wall-time line). `check_PR9_r2.py`: output identical. `check_PR9_HE_pathpatched_r2.py` on the head plan: 1064 tokens, 952 match, 112 without counterpart; the unmatched list equals FC's round-2 list plus one new token, `11.77` (the U_t figure from numcheck; FC reproduced 11.772 in its round-2 §9).
- `check_PR10_r2.py` (patched as in round 1): rc 0; every check True except one string probe: `README contains '44.4 Hz': False`, because the README now reads "about 44.44 Hz" (the intended nit fix). 20.001 Hz CLI run gives 75.18 ms as in the README.

## Assumptions and open items
- ASSUMPTION: the T0 tolerance (0.10), the hold level (0.75) and window (10 ms) stay engineering choices; the false-reject cost is stated, not removed. A noise-scaled T0 tolerance would cut it but would also stop catching random-walk baselines; not done, Charlie/FC to say if wanted.
- ASSUMPTION A21 (data rate: 14 channels, 4-byte samples, 10 s record) is FC's reading, not HE's figure.
- Open, unchanged: sham schedule (plan item 9); per-trial t50 logging (Charlie); ensemble masking (6 x 20 ms + 4 x 300 ms reads 20.5 ms).
- Process note: this round's commit message carries the Opus 5.5 co-author line (the attribution in force when I started the commit); the pushed commit cannot be amended without a force-push.
- Files: `results/fix2_*`, `work/` (margins4000, fr_sweep, equiv, fix2_probes, pins), `fc_reruns/`.
