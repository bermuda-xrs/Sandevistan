# FC gate check: PR #12 `research/causal-detectors` (S5), head 38cc50a, 2026-11-26 KST

Base: merge-base 504c035. Reference: S5 REPORT_v2, `S5_v2_verdict.md` (PASS), `check_S5_v2.py`, `s5/reconcile_24*.py`. **ALL SYNTHETIC.** Read-only scratch in `src_PR12/`.

## Method
1. Diff 504c035...38cc50a (`src_PR12/pr12.diff`). Adds `research/causal_detectors/` (detectors, run_sim, tests, README, results) and `scripts/refine_wait_sd.py`, and edits the README refine paragraph. **No `src/` or `tests/` change.**
2. **Full S5 rerun (about 934 s) skipped, on purpose.** The last commit (748d3fa→38cc50a) changes `run_sim.py` only inside the text functions `tables()` and `digest()` (header strings and one docstring). `report.json` and every compute path are unchanged. `check_S5_v2.py` also can't run as written: its inputs (`src_S5/` and the author raw `5_causal-detectors/out/`) were lost in the box restore. Instead, `check_PR12.py` rebuilds `tables.md` and `digest.md` from the committed `report.json` with the head code, and parses every PR-body number from them.
3. `scripts/refine_wait_sd.py` run at head; repo suite, the research tests (`research/causal_detectors`), ruff, CI.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence / correct value |
|---|---|---|---|---|---|
| 1 | results/ | Tables rebuilt from committed `report.json`; rows unchanged | VERIFIED | — | Head `tables()`/`digest()` on `report.json` give output **byte-identical** to committed `tables.md` and `digest.md`. `report.json` and `equiv.txt` are not touched by the last commit |
| 2 | Leftover #4a | "live EMG delay" gone from PR body, DONE.txt, results/ | **RESOLVED** | — | Gone from all of them; `report.json` has no "live". Remaining "live" uses are titles ("Live EMG onset detectors", "live path") and "is not live delay", which are correct. digest/tables now say `detect_lead_ms` is an ungated diagnostic, 100.0 ms of the gain is the refine wait, subtract 100 for the hold saving, triggered mode only, white noise only |
| 3 | Leftover N5 | Bias change credited to the wait | **RESOLVED** | — | PR body: "The bias change when `refine_s` = 0 comes from the switch to the line-fit estimator, not from the wait", and the wait "cuts RampOnset's per-trial SD from about 19-20 to about 14-15 ms". REPORT_v2 no longer has "+37.10 → +1.49" |
| 4 | README 24 ms | Now about 19–20 ms; script reproduces line fit 13.4–13.5, RampOnset 1 sample 19.2–20.0, 100 ms 13.8–15.0 | VERIFIED | — | Head script: 0 ms line fit 13.41/13.49 (+36.25/+35.60); 0.5 ms 20.02/19.24; 100 ms 15.03/13.81; 150/200 ms 14.87–16.07. Byte-identical output to PRs #10/#11 and to the merged tree |
| 5 | PR body | Production trigger 69.4/60.6/50.9; commit 100 ms later; 0.0062/min over 600 h | VERIFIED | — | digest trigger row 69.4/60.6/50.9, gain 100.0/100.0/100.0; `prod_trigger` 0.006177/min; 720 batches = 600 h |
| 6 | PR body | CUSUM/GLR/BOCPD/RMS 36–40 ms earlier, 12.6–32.6 ms after onset; envelopes/TKEO 17–33 ms | VERIFIED | — | Parsed: fast family 36.4–39.7; latency 12.6–32.6; slow family 17.2–33.4 |
| 7 | PR body | Shaped noise: 1.7–2.0 FA/min, 98–114× production; recalibrated CUSUM/GLR/RMS 37.0–42.5, BOCPD 26.8/38.1/37.4 | VERIFIED | — | Same as S5_v2 N1–N3 (`check_S5_v2_out.txt`, unchanged file) |
| 8 | PR body | +20% floor: CUSUM ρ2/GLR/RMS 4.8–17 vs 1.5 production; BOCPD 1.4; CUSUM ρ3 2.1 | VERIFIED | — | Parsed: 4.8 / 6.5 / 6.7 / 11 / 17; prod 1.5; bocpd 1.4; cusum_r3 2.1 |
| 9 | PR body | Artefact: production 120/480, fast detectors 372–435/480 | VERIFIED | — | Parsed: 120; 372–435 |
| 10 | PR body Limits | Commit-rate thresholds: 5 of 13 miss on held-out rest | VERIFIED | — | tkeo40_h5, rms50, cusum_r2, glr_w50, bocpd ("target outside CI") |
| 11 | PR body Checks | 27 research tests; 8 Hz statistic = production hold on 500/500; repo suite 94 + 7 xfailed; ruff clean | VERIFIED | minor | 27 passed (head and merged tree); `equiv.txt` 500/500; 94 passed / 7 xfailed; ruff clean. **The 27 research tests aren't in `testpaths`, so CI never runs them.** Disclosed in the body and the research README |
| 12 | Leftovers #13, #17, #5 (round 2) | 8 Hz protection / seed collision / Farrell & Weir note | Unchanged (disclosed) | minor | Not part of this fix round |
| 13 | DONE.txt (not in the PR) | "+20% floor … still save 32–38 ms" | NOT CHECKED | — | Not in the PR; noted only |
| 14 | Scope / CI | No src/protected change; CI 4/4 | VERIFIED | — | src/tests diff empty; check-runs at 38cc50a all success |

## Overall: **PASS**
Both round-2 leftovers (#4a live delay, N5 bias attribution) and the README 24 ms are fixed. The committed results are exactly what the head code renders from the unchanged `report.json`, and every PR-body number parses out of them. The full 934 s rerun was skipped because no compute path changed (and its inputs are gone after the restore).

## Top 3
1. **Research tests are outside CI (#11).** The 27 tests that guard the detector math only run by hand. Disclosed, but a future edit can break them silently.
2. **The full S5 rerun was not repeated (method §2).** The evidence is a byte-identical render from `report.json` plus no compute-path diff. The raw 571 MB output is not committed and FC's copy is gone.
3. **Round-2 minors stay open (#12):** the 8 Hz-protection wording (#13) and the unmentioned seed collision (#17). Both are disclosed.

## Appendix: check scripts
- `check_PR12.py` → `check_PR12_out.txt`
- `src_PR12/refine_wait_sd_head.md`, `src_PR12/pytest_head.txt`, `src_PR12/pytest_research.txt`, `src_PR12/ruff_head.txt`, `src_PR12/pr12.diff`, `src_PR12/PR_BODY_live.md`
- Round-2 basis: `check_S5_v2.py` / `check_S5_v2_out.txt` (not rerun, see §2), `s5/reconcile_24.py` / `_out.txt`
