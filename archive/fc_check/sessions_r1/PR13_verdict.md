# FC verdict: PR #13 "T10: assist arrived = torque t50 on ensemble mean" (docs/t10-assist-arrived), 2026-11-26 01:20 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/13 (draft). Heads 20d5645 and 14648ba ("ruff lint/format fix only"). Base main afafe8b. ALL SYNTHETIC. Read-only: scratch copy `src_PR13/repo`, reruns `src_PR13/runs/`. No comments or pushes.
**Method:**
- Independent reimplementation of the chain and crossing rule, written with my own MAV/delay/IIR code and the same RNG draw order (`check_PR13.py` §C).
- The author's script rerun at both heads, plus the session-6 copy and the pre-session-10 S6-v2 copy, with sha256 compared against the committed `docs/t10/` (§B).
- An AST proof that the change is lint-only (§A), probes of `assist_arrived()` (§E), then ruff, pytest and CI (§F).
- Spec checked against `/workspace/exo/EMG_Exo_Package_RevC.md` l.203 and l.17.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | commit 14648ba | "ruff lint/format fix only" | VERIFIED | — | Only `scripts/t10_protocol.py` changed. ASTs differ only in `import sys, os, json` being split into 3 sorted imports; after normalising that, the AST is identical. Module docstring identical. One added comment `# ruff: noqa: E501` | — |
| 2 | commit 14648ba | "outputs byte-identical" | VERIFIED | — | All 4 output files from 20d5645 and 14648ba have the same sha256, which also matches the committed `docs/t10/`, the session-6 script's output and Engineer's `/tmp/t10chk` (c1b1df8e…, b95f1ad8…, efb6ead5…, f7db7f6e…) | — |
| 3 | PR body | Script "copied unchanged from session 6"; docs/t10 "byte-identical to session 6's out/" | VERIFIED at 20d5645; stale at head | info | The 20d5645 script is identical to `6_latency-budget/t10_protocol.py`. At 14648ba it is a reformatted, logic-identical version. The session-6 `out/` directory is gone, so I compared against a fresh rerun of the session-6 script instead | Body: "copied from session 6, then ruff-formatted" |
| 4 | t10_protocol.md | Estimator table (60.41/5.85/0.079 … 55.75/2.87/0.000), "unchanged (same draws, same numbers)" | VERIFIED | — | My own code reproduces all 8 rows to within 3.6e-15. The pre-session-10 S6-v2 script gives byte-identical protocol .md/.json | — |
| 5 | t10_criterion.md | t10/t50/t90 mean (SD) for 4 rows; pass 1000/1000 ×4; t90>100: 686/778/567/675; t50>68.67: 1/0/0/0 | VERIFIED | — | My code agrees to within 3.9e-14 on every mean and SD, and all counts are identical. The only print difference is t90 100.66 vs 100.65 at 10×, 5% (rounding of 100.655) | — |
| 6 | spec, decision A | Rule is t50 of the **ensemble mean**, not the mean of per-trial t50s | VERIFIED | — | `assist_arrived()` takes `torque.mean(axis=0)` and then calls `crossing()`. On the same draws, the mean of per-trial t50s is earlier by 1.15 / 1.27 / 4.71 / 5.20 ms (10×2%, 20×2%, 10×5%, 20×5%; per-run range −9.45 to +1.85). The 100 ms decision is the same in all 4000 runs. In a constructed case (6 trials step at 20 ms, 4 at 400 ms) the ensemble rule gives 20.50 ms and passes, while the per-trial mean gives 172.30 and would fail. The two rules can differ, and the code implements A | — |
| 7 | spec, decision A | t10 and t90 reported, never gating; pass is t50 ≤ 100 | VERIFIED | — | `passed = r["t50"] <= T10_PASS_MS` only. Probe: t90 = 139.00 with t50 = 99.50 passes; t50 = 100.50 or 102.50 fails. With 9 repeats it raises ValueError (min 10, matching RevC "at least 10"). The limit of 100 ms equals RevC l.203, and the timing origin (onset of the injected EMG step, T0) matches l.203 | — |
| 8 | `assist_arrived()` (called the "Reference implementation" in the spec) | Gives the T10 result for a bench run | **GAP: false PASS on no-assist runs** | **major** | No check on the size or sign of the step. Torque stuck at 0 gives t10 = t50 = t90 = 0.00 and passed = True. Sensor noise only gives 0.00 and True. A step to −1 (wrong sign) gives 0.00 and True. The cause: the threshold sits at or below baseline, so the first sample at T0 already counts as a crossing. A dead or reversed actuator would PASS T10 | Needs a guard, e.g. step > k·noise and positive, with t50 > 0 required; otherwise FAIL or invalid. Not my fix to make; for Engineer/Charlie |
| 9 | `crossing()` | Plateau = mean over T0+0.35…0.55 s | LIMITATION, unstated | minor | Records end 0.6 s after T0. A slow ramp (300 ms delay, 400 ms rise, true t50 500 ms) reads t50 = 375 ms. It still fails, but any response not settled by T0+350 ms is measured against a low plateau, so t50/t90 read early. The spec does not state the settling or record-length requirement | State "valid only if torque has settled by T0+350 ms" (or derive plateau from the commanded step) |
| 10 | spec | Ensemble rule masks a minority of late trials | Note (decision A as chosen) | info | See #6: 4 of 10 trials at 400 ms still give 20.50 ms PASS. This is how decision A behaves, not a code error. Charlie may want per-trial t50s logged | — |
| 11 | spec / S6-v2 caveats | Farrell & Weir 2007/2008 caveats carry over | NOT CARRIED (no FW claim made) | minor | The PR never cites FW. The 100 ms is sourced to RevC l.203, and RevC itself calls it "engineering target … must be verified against user-felt-lag testing" (A18, risk #7). No overclaim. But the S6-v2 points are absent: torque t50 is not FW2007's 100 ms quantity (that is EMG→command, actuator excluded), and "conservative" holds only under FW2008's half-window mapping for state-select classifiers | One line: "100 ms is RevC's engineering target; not FW2007's quantity; see S6 REPORT_v2" |
| 12 | spec | "Spec only. No harness or production code changes. Protected values are unchanged" | VERIFIED | — | The diff against base touches only `docs/` and `scripts/`. 68.67 is used only as a reference line. The RevC T10 limit is unchanged (l.17 amendment) | — |
| 13 | spec | `python scripts/t10_protocol.py docs/t10` regenerates every file | VERIFIED | — | Byte-identical (#2) | — |
| 14 | lint | file-wide `# ruff: noqa: E501` "(long docstring and markdown table literals)" | VERIFIED | info | With `--ignore-noqa` there are exactly 4 E501 hits: l.12–13 (docstring) and l.127/137 (table literals). The suppression is file-wide, so future long lines will also go unflagged | — |
| 15 | CI / suite | CI green; suite passes | VERIFIED | — | 14648ba: ruff check passes and the file is already formatted. pytest gives 110 passed, 7 xfailed. 20d5645 would have failed ruff (25 errors). CI at 14648ba is 4/4 SUCCESS (push and pull_request runs × py3.11/3.12; finished 2026-11-26 01:04 KST). Draft, MERGEABLE | — |

## Overall: **PARTIAL**
- Everything asked about verifies:
  - 14648ba is lint-only (normalised AST identical).
  - All outputs are byte-identical across both heads, the session-6 script and the committed docs.
  - Every number reproduces from independent code.
  - Decision A is implemented exactly: ensemble mean, gating on t50 ≤ 100, t10/t90 reported only.
  - CI is 4/4 green.
- Not a PASS because of one major item. The function the spec calls the reference implementation false-PASSes runs where no assist arrives (zero, noise-only or reversed torque all give t50 = 0 → PASS). It is a docs/scripts PR with no harness, but anyone porting `assist_arrived()` to the bench inherits this.

## Top 3 problems
1. **#8 (major):** `assist_arrived()` has no step-size or sign guard. With no torque, noise only, or wrong-sign torque it returns t50 = 0.00 ms and PASS.
2. **#9 (minor):** the plateau window (T0+0.35–0.55 s) and the 0.6 s record are unstated validity limits. Unsettled responses read early.
3. **#11 (minor):** the S6-v2 Farrell & Weir caveats aren't carried over. There's no overclaim, since the PR cites only RevC, which calls 100 ms an unvalidated engineering target. Also an info nit, #3: the PR body still says "copied unchanged", although the head is ruff-formatted.

## Appendix: check script
- Script: `/workspace/fc_check/sessions_r1/check_PR13.py` (§A lint/AST, §B author reruns and hashes, §C independent reimplementation, §D ensemble vs per-trial t50, §E decision-A probes).
- Output: `check_PR13_out.txt`. §F there records the ruff, pytest and CI results.
- Reruns: `src_PR13/runs/{20d5645,14648ba,session6,s6_pre_session10}/`
- ruff 0.17.6 is in `/workspace/fc_check/.venv_ruff`.
