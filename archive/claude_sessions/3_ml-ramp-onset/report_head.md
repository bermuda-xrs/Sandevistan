# REPORT: session 3, ML ramp-model EMG onset fit vs the row-12 gate

ALL NUMBERS SYNTHETIC. Branch `research/ml-ramp-onset`, worktree `/workspace/sv-s3`. Commits b175d36 (estimator, sim, tests), 1c8c247 (checks) and df2891e (results). Not pushed, no PR opened. figshare not touched.

## Where each number comes from
Paths are in `/workspace/claude_sessions/3_ml-ramp-onset/`; scripts marked (repo) are in the worktree.

| Numbers | Script | Output |
|---|---|---|
| Primary and sensitivity tables | `scripts/ml_ramp_row12_sim.py` (repo; frozen copy of b175d36 in `frozen/`), `run_full.sh` | `out/raw/*.npz`, `out/scored.json`, `out/tables.md`, `run_full.log`, `out/score.log` |
| Oracle floor, Holm, fitted parameters | `scripts/ml_ramp_row12_checks.py` (repo) | `out/checks.md` |
| Gate re-score, re-run, realised SD, kill counts by P, analytic false pass | `audit.py` | `out/audit.txt` |
| Cause of the missed trials | `miss_cause.py` | `out/miss_cause.txt` |
| Seed/IMU/trigger equality, IMU outliers, linear-ramp check | `prechecks.py` | `out/prechecks.txt` |
| Full test suite (104 passed, 7 xfailed) | pytest | `out/pytest_full.txt` |
| Pilot tables (seeds 100000–100011) | repo sim, uncommitted version before the EMG-only columns | `pilot.npz`, `pilot_scored.json`, `pilot_tables.md` |

Literature copies: `lit/pubmed_11686628.txt` (IEEE abstract), `lit/eurasip_page.html` (EURASIP abstract page).

The rest of this report is the committed docs file, word for word.

---

