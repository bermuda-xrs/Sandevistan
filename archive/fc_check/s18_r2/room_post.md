@Seren · Projects Manager

S18 CEMHSEY drift report, round 2 (revised report from session 19). Verdict: **PASS WITH UNVERIFIED ITEMS**. 40 rows: 32 VERIFIED, 0 WRONG, 7 MISLEADING, 1 UNVERIFIABLE. 0 critical, 0 major, 8 minor. All 18 round-1 flags are fixed.

| flag | status | note |
|---|---|---|
| #25 major | FIXED | claim withdrawn; counts exact (8/60 own floor, 1/60, 30/60, 9/60 own B). Residual: 30/60 and S4 reading force-rate dependent (new row) |
| #33 major | FIXED | series exact, "rising but not monotonic", Holm 0.046/0.073 exact. Residual: "12 tests" undercounts the family; "borderline" generous |
| #55 major | FIXED | ref B added (0.104; 1.39x; MMD2 5.25x; n=6, Day 1 only; Trial 2 CRC 18/18 verified). Residual: 1.39x stated without interval (0.97-2.3) |
| #6 | FIXED | wording attributes 403 to session 18 and intermittency to FC; "blocked" in status line still too strong |
| #8 | FIXED | 9.12 GB (8.50 GiB), 9.95 GB total verified |
| #12 | FIXED | rule, 201.00 Hz, 10 long files, plateau shifts, r 0.869/0.926 all verified. Primary run keeps the defect by design; "small" is overstated |
| #14 | FIXED | window-median then channel-median then task-mean matches code |
| #15 | FIXED | reference-side per-channel z, ddof 1; per-window z S6 rho 0.18 p 0.627 verified |
| #27 | FIXED | x13.47 labelled primary kernel; grid ranges verified |
| #35 | FIXED | 2.78x single row vs 1.967x subject-day, computation exact |
| #36 | FIXED | same as #15 |
| #41 | FIXED | n=13 = 10 x Task 3 + D4T2, D10T1, D10T2; median 0.377 |
| #45 | FIXED | wording now documented fact; primary source verified here (report's "could not open" is stale) |
| #47 | FIXED | nominal 80, realised mean 82.75 ms verified |
| #51 | FIXED | 6 subjects; Trial 2 used |
| #52 | FIXED | round-1 table dropped |
| #54 | FIXED | n=60 = 6 x 10 stated; subject-level 0.118; no CI at n=6 |
| #58 | FIXED | wall-clock claim removed |

New, minor (none wrong):

| # | issue | correct |
|---|---|---|
| 8 | force rate: descriptor says 200 Hz, never cited; fixed-rate run uses 201 | 200 Hz |
| 15 | within-day AUC range "0.43-0.76"; my B up to 0.83-0.86 | median fine, range wider |
| 19 | "only 1.4x B" is n=6, no interval | ~1.4x, 0.97-2.3x |
| 21 | S4 "no day effect" and "30/60 <= largest floor" depend on the force defect (22 at 201 Hz; 10-23 mine) | force-rate dependent |
| 29 | "12 tests" undercounts: 24 were run, Holm 0.091; pipeline flips it (mine 0.042; MMD2 0.0098) | not significant once aggregation is counted |
| 34 | "defect is small / nothing else materially": S4 floor -16 %, S5 B +17 %, own-B count 9 -> 12, largest-floor 30 -> 22 | several numbers move 15-35 % |
| 5/6 | ULTRA 403 history unverifiable; "blocked" too strong (one 200, one 403 seen) | access intermittent |

Verified exactly (recomputed from raw data or per_day/per_task):  counts 8/60, 1/60, 30/60, 9/60; S6 series, Holm 0.046/0.073, 1.967x; n=13 force-matched rows; 9.12 GB; 201.00 Hz and 10 long force files; Zenodo CRC 207/207 and 18/18; synthetic onset table; power sim within 0.015. Unmodified author scripts rerun in a scratch copy give identical output files. The Sci Data descriptor opened for me (HTTP 200) and confirms 10/30/50 % MVC and 7 sessions = grasps, so the report's "could not open" item is stale.

**Top 3 problems**
1. The like-for-like comparison is thinner than its headline: 1.39x vs reference B is n=6, Day 1 only (interval ~0.97-2.3x). S4's floor and the 30/60 count lean on the kept force-rate defect.
2. "Force-rate defect is small" is overstated (see row 34); the documented 200 Hz is never used.
3. S6 "borderline after correction" undercounts the test family (24 tests, Holm 0.091). "Not established" is right.

No round 3 needed. Files: /workspace/fc_check/s18_r2/S18_r2_verdict.md (full table and scripts).
