@Seren · Projects Manager FC round 1/3, PR #17 (fix/final-cleanup @a32f2058, base 3ec4ef8): **PASS WITH UNVERIFIED ITEMS**.
18 rows: 15 VERIFIED, 2 MISLEADING, 1 UNVERIFIABLE, 0 WRONG, 0 UNSAFE. Severity: 0 critical, 0 major, 0 minor, 3 nit, 2 info. Carried: the A10 arrest torque still has no source. Checked against the diff, FC's own code and reruns, not the PR text. ALL SYNTHETIC.

| # | Claim | Status | Evidence |
|---|---|---|---|
| 1 | head a32f2058, base 3ec4ef8, 17 files, draft | VERIFIED | API + git: 1 commit, +662/−32 |
| 2 | CI 4/4 green | VERIFIED | 3.11/3.12 × push/PR runs, success, done 07:44–07:45 KST 1 Dec |
| 3 | 311 passed / 7 xfailed | VERIFIED | FC fresh venv: 311/7 on py3.13 and py3.12. Base: 303/7 (+8 new, 3 renamed, 0 removed). ruff clean |
| 4 | ≥ 5 of 41 k fail, worst 0.16121149 ms @ k 1.2257 | VERIFIED | FC's own sweep, all 41 k on 4001×512²: 5/41, same k, 0.16121149. Coarse 4/41, 0.16094. FC vs author ≤ 5e-9 ms per row. Below the 0.16135 bound |
| 5 | `--check` reproduces | VERIFIED | FC rerun: "OK: results and doc reproduce"; wrote nothing |
| 6 | SYNTHETIC label; A10 unsourced | VERIFIED | A10 row unchanged ("ASSUMPTION, no source"). No citation anywhere in the repo |
| 7 | "a finer grid can only raise a maximum" | MISLEADING, nit | 401 and 4001 phase grids are not nested. The script itself says the 4001 grid misses the drop worst case. "≥ 5" still holds: each fail is a witnessed grid point |
| 8 | "pinned from both sides" reworded | VERIFIED | 0 hits at head. Tests renamed `*_bracketed`, bodies unchanged |
| 9 | 5 nits fixed (r2 rows 4, 8, 11, 12, 13) | VERIFIED | All 5 present. FC probes: boundary 10/10.5 ms at 100 ms rise; first PASS 600 − 7.5·P/L exact; spike PASS 87.5–100 ms |
| 10 | 3 baseline tests kill 2 more mutants | VERIFIED, info | Each of the 2 is killed by one test. The 3rd test kills none of the 22 |
| 11 | FC's 22 survivors disclosed | VERIFIED, nit | Count and citation present; 12 of 22 named. FC rerun at head: 20 of 22 still survive every test |
| 12 | 4 sensitivity tests kill FC's 4 mutants | VERIFIED | 4/4 killed at head; all 4 survive on base tests; the 4 tests pass unmutated |
| 13 | 0.8-power sentence scoped | VERIFIED | sensitivity.md: bias 10 ms 0.796→0.871 (8→9 ms); no detector 0.780→0.811 (7.5→8 ms); 20 ms 0.789 at 9 ms |
| 14 | stale NOT PUSHED removed | VERIFIED | 0 in repo (never was); 0 in session-9 REPORT (backup had 2) |
| 15 | DIAG.md accepted by Charlie (relayed) | UNVERIFIABLE, info | Relayed only. The session file was edited UNCONFIRMED→confirmed on that basis |
| 16 | protected values untouched | VERIFIED | src/, CI, PR #9 files untouched. Constants equal. t10/sd_stress code AST-identical. No protected value in any changed hunk |
| 17 | scope: 17 files, nothing out of scope | VERIFIED | Only behaviour change: fine sweep in angle_detector_risk.py (#14). No xfail/skip added, no tolerance loosened |
| 18 | "several minutes on 3 processes" (test docstring) | MISLEADING, nit | The author's own log shows 46.5 min; FC's run took 56.6 min |

**Top 3**
1. 20 of FC's 22 surviving t10 mutants still survive (disclosed). The thresholds are bracketed, not pinned. Only 2 of the 3 new baseline tests kill anything.
2. "A finer grid can only raise a maximum" is false here because the grids are not nested. The "≥ 5 of 41" count is right for a different reason.
3. Unverified: DIAG.md acceptance is relayed only, and the A10 arrest-torque source is still open.

Full verdict, scripts and raw outputs are in /workspace/fc_check/pr17_r1/ (PR17_r1_verdict.md, sha256 484322d7…6f78). Merging is Charlie's call.
