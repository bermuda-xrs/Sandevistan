# Session 14: PR #13 (T10) fix round 1, after FC verdict PARTIAL

- **PR:** https://github.com/bermuda-xrs/Sandevistan/pull/13. Still draft, open, not merged. mergeable_state `clean`.
- **Branch:** `docs/t10-assist-arrived`. Old head 14648ba → **new head 88e46e368213b5c1c82390005e27591ca74ad29e** (88e46e3). One commit, normal push, no force-push, no rebase.
- **Worktree:** `/workspace/sv-t10`, clean at 88e46e3. Before starting, I fetched origin and confirmed the worktree was clean at 14648ba, equal to origin.
- **ALL numbers below are SYNTHETIC** (simulated or constructed torque traces). No protected values were changed: 68.67 is used only as a reference line, and the 100 ms T10 limit is unchanged.
- Session paths below are relative to `/workspace/claude_sessions/14_t10-fix/`.

## CI on 88e46e3 (checks API, `results/ci_88e46e3.txt`)
| Check | Run | Conclusion |
|---|---|---|
| test (3.11) | 45679550210 | success |
| test (3.12) | 45679550210 | success |
| test (3.11) | 45679558405 | success |
| test (3.12) | 45679558405 | success |

4/4 green (push and pull_request runs). Local results:
- Full suite with `PYTHONPATH=src` on py3.12: **124 passed, 7 xfailed** in 153.56 s (`results/pytest_full.txt`). That is the previous 110 passed plus the 14 new tests.
- `ruff check .` passes (ruff 0.17.6, `results/ruff_88e46e3.txt`).

## Per-item status
| FC item | Status | What was done |
|---|---|---|
| **#8 MAJOR**: false PASS with no assist | **FIXED** | `assist_arrived()` now returns `status` PASS / FAIL / INVALID, plus `reasons`, `step`, `baseline_sd` and `plateau_drift`. Only PASS sets `passed`. The checks are in the new `guard()` (`scripts/t10_protocol.py`), and a run must meet all four: (1) step > `K_NOISE` = 10 × baseline SD, which also forces the step to be positive; (2) step > `MIN_STEP` = 0.5; (3) t50 > 0 ms, i.e. the crossing is strictly after T0; (4) settled (see #9). Input checks were added: wrong record length or non-finite values raise ValueError. FC's own probes at the new head: zero torque, noise only and step to −1 are each **INVALID, passed False** (`results/check_PR13_rerun_out.txt` §E, lines 51–53) |
| **#9 minor (a)**: late responses read early | **FIXED (validity check) + limit STATED** | INVALID if the means of the two plateau half-windows (T0+350–450 and 450–550 ms) differ by more than `SETTLE_TOL` = 15 % of the step. FC's slow ramp (true t50 500 ms) still reads t50 375.00, but it is now **INVALID**: drift 0.25 against 0.15 × step 0.3744, and the step is also below the floor (§E line 54). The spec states the remaining limit (below) |
| **#11 minor (b)**: Farrell & Weir caveat | **DONE** | New bullet in `docs/t10-assist-arrived.md`. It says the 100 ms is RevC's engineering target (A18 l.43, risk #7 l.228). It says torque t50 is not FW2007's quantity (doi:10.1109/TNSRE.2007.891391; EMG→command, actuator excluded) and that the FW2008 half-window mapping covers state-select controllers only. It cites S6 `REPORT_v2.md` §(a) rows L1/L2b (lines 36, 38) and Verdict (a) item 1 with "Caveat (FC N2)" (lines 46–48). Line numbers were checked with grep against REPORT_v2.md, sha256 fec3ea0f… |
| **minor (c)**: PR body | **DONE** (REST PATCH, body verified equal after the update) | The body now says the script was "copied from session 6 …, then ruff-formatted (14648ba, logic unchanged), then given the validity guard (88e46e3)". It describes the guard, the remaining validity limit, the FW line and the noqa change. Before/after JSON: `work/pr13_before.json`, `work/pr13_after.json` |
| **#14 LINT** | **DONE** | The file-wide `# ruff: noqa: E501` is removed. Per-line `# noqa: E501` is on exactly the 3 lines that need it, all markdown table string literals (l.196, 205, 206). `ruff check --ignore-noqa` on the changed files lists exactly those 3 lines. The old docstring lines 12–13 were rewrapped to fit 110 chars, since I was editing that text anyway. l.205 needs noqa now only because it moved into `main()` (+4 indent) |
| Regenerate `docs/t10/` | **DONE, unchanged** | All 4 files are byte-identical to before (sha256 c1b1df8e…, b95f1ad8…, efb6ead5…, f7db7f6e…). `git status` shows no change. FC's rerun §B agrees: 20d5645 == 14648ba == 88e46e3 == session6 == committed. The guard flags **0 of 4000** synthetic criterion runs (`results/t10_protocol_stdout.txt`), so `n_pass` stays 1000/1000 × 4 |
| FC `check_PR13.py` against the new head | **RUN** | Copied to `work/check_PR13_copy.py`; FC's folder was not touched. Diff of the copy: `results/check_PR13_copy.diff`. Paths point at a scratch clone `fc_rerun/repo` @88e46e3, 88e46e3 is added to §B, and §E probes the 88e46e3 script and prints status/reasons. Output: `results/check_PR13_rerun_out.txt`. §A–D are unchanged from FC's run: max difference to the independent reimplementation 3.55e-15 (protocol) and 3.91e-14 (criterion). §E: #8 probes INVALID, #9 slow ramp INVALID, decision-A probes unchanged (70.50 PASS, 99.50 PASS, 100.50 FAIL, 102.50 FAIL, 9 repeats ValueError) |
| Per-trial t50 logging | **NOT added** (Charlie's decision, pending) | — |

## Guard constants (all labelled ASSUMPTION in code and spec)
- **K_NOISE = 10.** With 10 SDs, the t50 threshold (base + step/2) sits more than 5 SDs above baseline. P(z > 5) = 2.867e-7 per sample, and the union bound over the 1200 samples after T0 is 3.44e-4 (`work/tail.py` → `results/tail_out.txt`). This assumes Gaussian baseline noise.
  - On the synthetic runs, the smallest step/baseline SD is 55.7 (10×, 5 % noise). The largest is 198.4 (20×, 2 %).
- **MIN_STEP = 0.5** in the torque's own units, meant as N·m at the joint. The value is RevC's T5 felt-torque limit (RevC l.198); using it as the floor is my choice.
  - The synthetic chain's units are arbitrary. Its smallest step is 10.4462.
- **SETTLE_TOL = 0.15.** On the synthetic chain, MAV ripple alone gives |drift|/step with a mean of 0.0132–0.0193, an SD of 0.0103–0.0146 and a max of 0.0810 over 4000 runs (`results/t10_protocol_stdout.txt`). A first try at 0.05 flagged 2–42 of 1000 normal runs per row and changed `t10_criterion.*`, so I rejected it.
  - FC's slow ramp has a drift/step of 0.6678 (`results/settle_sweep_out.txt`).

## Remaining validity limit (stated in the spec, not fixed)
Sweep: `work/settle_sweep.py` → `results/settle_sweep_out.txt`. Linear ramps used delay 0–500 ms and rise 5–800 ms. First-order responses used delay 0–500 ms and τ 2–300 ms. True t50 is measured against the final value.
- **Linear ramps:** 0 false passes at every tolerance from 0.05 to 0.30.
- **First-order responses:** 30 false passes at every tolerance. True t50 100.11–108.13 ms reads as 94.50–100.00 ms, at most **8.63 ms early**, for τ 80–156 ms (≈1.0–2.0 Hz) with drift ≤ 0.0395.
  - That drift is below the synthetic ripple, so no tolerance that keeps the normal runs valid can catch these cases.
  - The spec says to treat a bench t50 within about 9 ms of the limit as marginal when the response looks slow and first-order.

## Mutation check (`work/mutate.py` → `results/mutation_out.txt`, run on the committed 88e46e3 tree; returned statuses in `results/mutant_probe_out.txt`)
| Mutation | Failing tests | What the mutant returns |
|---|---|---|
| none | 0/14 | all 8 bad inputs INVALID |
| **whole guard removed** (`valid` always True) | **8/8 new guard tests fail**: zero, noise-only, reversed, below-floor, buried-in-noise, crossing-at-T0, FC slow ramp, two-stage late | 7 inputs **PASS** (zero, noise, reversed and at-T0 at t50 0.0; below-floor 45.0; buried 20.5; two-stage 20.5). The FC slow ramp gives FAIL instead of INVALID |
| noise check removed | zero, noise-only, reversed, buried | only *buried* actually PASSes. The other three are still INVALID through the floor and after-T0 checks, and fail their test only through the reason assertion |
| floor removed | below-floor | below-floor PASSes |
| after-T0 removed | crossing-at-T0 | at-T0 PASSes |
| settle removed | FC slow ramp, two-stage | two-stage PASSes. The slow ramp stays INVALID through the floor (step 0.3744 < 0.5) and is caught only by the reason assertion |
| sign removed (abs(step)) | reversed (reason assertion only) | reversed stays INVALID, because a reversed trace sits above its own threshold at T0 and the after-T0 check catches it |
| sign + after-T0 removed | reversed, crossing-at-T0 | both PASS |

- Every new guard test fails when the whole guard is removed.
- Each guard component has at least one test whose verdict flips to PASS without it: buried for the noise check, below-floor for the floor, at-T0 for after-T0, two-stage for settle, and reversed for sign together with after-T0.
- The 6 regression tests still pass under every mutant, as they should: 3 normal steps, a noisy normal step, input checks and unchanged outputs.

## Output changes and behaviour changes
- **The 4 committed output files do not change** (byte-identical, above).
- **One behaviour change touching FC item #10 (info):** FC's constructed mixed-step runs (5×20 ms + 5×400 ms, and 6×20 + 4×400) used to PASS at t50 20.50 ms. They are now **INVALID**, because the 400 ms trials arrive inside the plateau window: drift 0.25 and 0.2 against 0.15 × step (`work/mixed_probe.py` → `results/mixed_probe_out.txt`).
  - With late trials at 200, 300 or 340 ms, the result is still t50 20.50 and PASS.
  - Decision A's ensemble masking is therefore unchanged for late trials that settle before T0+350 ms. Per-trial logging is still Charlie's call.

## Other changes in the commit
- The simulation moved into `main(out)` under `if __name__ == "__main__"`, so tests can import the script without running the 30 s simulation or writing to `out/`. The RNG seed and draw order are unchanged, and the outputs are byte-identical.
- The `n_pass` count in `t10_criterion.*` now comes from the guarded rule (`guard()["passed"]`), not from the bare `t50 <= 100`. The values are the same.
- `main()` asserts that the single-run `assist_arrived()` equals the vectorised guard on run 0.
- `tests/test_t10_guard.py`: 14 tests. They include a regeneration of `docs/t10` (sha256 against the committed files) and a check that no synthetic run is INVALID.

## Assumptions
- K_NOISE = 10, MIN_STEP = 0.5 (N·m, mapped from RevC T5) and SETTLE_TOL = 0.15 are engineering choices with no external source. The justifications above come from code.
- The Gaussian-tail argument for K_NOISE assumes Gaussian baseline noise.
- The settle tolerance is sized on the synthetic MAV chain. A real bench decoder with more ripple could flag good runs as INVALID. That errs on the safe side, and the fix would be to rerun with 20 repeats.
- The bench torque must share the script's time base: 2 kHz, 1.0 s record, T0 = 0.4 s. `assist_arrived()` now raises an error otherwise.

## Open items
- FC re-check of 88e46e3.
- Charlie: per-trial t50 logging (still pending). Whether the stated first-order bias (≤ 8.63 ms near the limit) is acceptable, or the bench record should be lengthened so the plateau window can move later.
- Not merged (never merge).
