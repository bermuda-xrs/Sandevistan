# FC verdict: PR #9 "B-A15 arm-drop test plan" (draft), ROUND 2 of 3, head 335d4e58, 2026-11-26 KST

Under check: https://github.com/bermuda-xrs/Sandevistan/pull/9 (branch `docs/ba15-testplan`, head `335d4e586dd5`, one normal commit on 58cce8d; merge base = main `afafe8b`; open, draft, MERGEABLE). Round 1: `PR9_verdict.md` (58cce8d). Session report: `/workspace/claude_sessions/11_ba15-testplan/REPORT.md`, "Fix round 2". **All drop-model numbers are SYNTHETIC.** Read-only: no comments, approvals or pushes.

## Method
1. **Full independent rerun first**: `check_PR9_r2.py` (output `check_PR9_r2_out.txt`, 7.7 s) = round-1 `check_PR9.py` + `check_PR9_add.py` unchanged + new §9 for round-2 claims (59×1 ICC invariance with beta-binomial, two-point and LP over any mix; 33×10 risk; stop contact incl. a 200,000-study Monte Carlo of halt-at-first-drop; chosen-design tables; duplicates; bandwidth; PR #14 inputs). Own ODE (DOP853, rtol 1e-12), scipy, pint; inputs from project files, nothing from the PR. **Sections 1–8 and the addendum are byte-identical to round 1** (`diff` empty).
2. **Author's code** in scratch `/tmp/fc_pr9_r2` (copy of `src_PR9_r2/`): `ba15_numcheck.py` OK; `--write` regenerates plan + JSON **byte-identical** (`git status` clean); `tests/test_ba15_numcheck.py` **44 passed**; ruff 0.17.6 clean; full suite **154 passed, 7 xfailed** (234.6 s) → `PR9_r2_fullsuite.txt`.
3. **HE script** `check_PR9_HE_pathpatched_r2.py` (only line 8, the plan path, differs from `/workspace/exo/ba15_review/check_PR9_vs_HE.py`): **1,035 tokens, 924 match, 111 without** = session report. Every new unmatched token (26.58, 26.20, 4.34, 6.69, 990, 16.5, 0.5104, 3.69/6.24/12.21/6.53/18.40, 2.1e-03, 5.7e-04, 0.012, …) reproduced in FC §9/A. Still a weak check (9.05 / 11.86 "matched" by chance).
4. **JSON diff 58cce8d → 335d4e58**: 0 existing values changed, 3 keys removed (`in.m`, `in.icc`, `rig.stop_gap_ms`, the mixed 26.26 ms), 74 added.
5. **CI on 335d4e58**: 4/4 success (test 3.11 / 3.12, push and pull_request), completed 2026-11-26 09:03–09:05 KST.
6. Whole plan (402 lines) read, not only the diff.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §1 | Window 201.90–203.72 ms; converged 201.9048 / 203.7165; governing cells (b) e-stop 21/148, (iv) comm 19.95/142 | VERIFIED | — | FC ODE 201.9048 / 203.7165 ms (unchanged from r1) | — |
| 2 | §1 | Margin 1.90 ms, 9.69° at 200 ms, 165 °/s; next paths 201.96 / 205.87; G +1 % −2.15 ms, J +0.60, ramp −0.39, STO −0.29; ±5 % G 0.49 N·m = 1.66 × hold | VERIFIED | — | FC identical to r1 | — |
| 3 | §2 | IRB before any trial; Helsinki ¶23; 45 CFR 46.109(a) | VERIFIED | — | unchanged; r1 sources | — |
| 4 | §2 rig | Free fall / at-cap energies, absorber 56.3 / 84.4 N·m / 422 N, upper stop 0.693 J / 117 °/s / 16.8 N·m, trip 11.0 N·m, guard 0.425 m / 349 mm | VERIFIED | — | FC identical to r1 | — |
| 5 | §2 rig 3 | Test cell: stop at 228.49 ms, 26.58 ms after 10°; earliest contact 228.16 ms in (b) comm 21/142, 26.20 ms after that cell's 10° | VERIFIED | — | FC 228.4863 / 26.5814; 228.1648 / 26.2034 (min over 117 cells = that cell, hold 0) | — |
| 6 | §2 rig 6–7 | Stop holder (named in IRB protocol, not the operator); subject-held stop button cutting rig power | VERIFIED (stated) | — | §2 items 6–7, stop-rules row, Gate, open item 7 | — |
| 7 | §2 open item | Uncaught arm at stop 211 °/s (test cell); runaway 342 °/s, 84.4 N·m, 422 N | VERIFIED | — | FC 211.01 °/s; 342.3 °/s; 84.39 N·m; 421.9 N | — |
| 8 | §2 open item | Share of Phase B trials reaching the stop 4.34 % (nominal-hold mean) to 6.69 % (zero-hold mean); FC basis 4.53–6.96 % | VERIFIED | — | FC 4.339 / 6.692 %; 4.527 / 6.956 % (means 201.084 / 204.500, SD 16) | — |
| 9 | §2 open item | Halt at first DROP ⇒ at most one person hits the stop; P(study ends on a stop contact) 9.05–11.86 % | VERIFIED; nit | nit | Closed form pc/pd·(1−(1−pd)^59): 9.048 / 11.856 %; Monte Carlo 9.053 / 11.885 %. Uses DROP at t_c > 201.9048 only; the plan's DROP rule (t_c + U_t > 201.90, plus angle) gives 8.971 / 11.772 % at U_t 0.160 | 8.97–11.86 % depending on threshold (negligible) |
| 10 | §2 open item, short v. 6, Gate, §9 item 1 | No sourced human tolerance; none invented; Phase B blocked until a sourced limit is in the plan and met on the dummy | VERIFIED | — | Same block stated in all four places + PR body; §6 recommendation (Phase A only) consistent; no place lets Phase B start without it. No number asserted as a human limit (grep) | — |
| 11 | Short v. 3, §4 | Design 59 subjects × 1 fault trial, "Charlie, 2026-11-26 01:25 KST" | STATED AS CHARLIE'S CHOICE (UNVERIFIED by FC) | — | Source is TASK.md ADDENDUM 3, "Charlie's own decision 01:25 KST 'I choose 59 x1', relayed by Seren". An agent's relay, not seen from Charlie by FC | — |
| 12 | §4 | 59 smallest zero-failure n: 0.95^59 = 0.04849, 0.95^58 = 0.05105 | VERIFIED | — | FC exact: 0.0484945252 / 0.05105 | — |
| 13 | §4 | 59 × 1 false pass 4.85 % at every ICC, both cluster models; m = 1 row = 59 everywhere | VERIFIED | — | FC over ICC 0–1 (2,001 pts): bb 0.0484945252–0.0484945253, two-point 0.0484945252; LP over any mix (m = 1) max P(no drop) = 0.9500000000 at ICC 0/0.3/0.8/1; DE subjects {59}. Holds because E[1−X] = 1 − p for any mix | — |
| 14 | §4 | DE table m = 1,2,5,10,20 × 8 ICCs; 6–33 reproduced; 6–59 over ICC 0–1; KMP04 1.527 / 83.8 | VERIFIED | — | FC identical to r1 | — |
| 15 | §4b | 33 × 10 rejected; break ICC 0.5104; false pass worst/bb 3.69/0.75 % (0.5), 6.24/1.73 (0.6), 12.21/6.53 (0.8), 18.40/18.40 (1) vs 4.85 % | VERIFIED | — | FC 0.510358; 3.69/0.75, 6.24/1.73, 12.21/6.53, 18.40/18.40 % | — |
| 16 | §4b | "Rejected by Charlie, 2026-11-26" | STATED AS CHARLIE'S (UNVERIFIED); nit | nit | ADDENDUM 3 records choosing 59 × 1 and asks to *move* 33 × 10 to Rejected; an explicit rejection by Charlie is the author's inference from that relay | — |
| 17 | §4b | Catch ICC 0.25/0.5/0.75/0.9 → drop ICC 0.08/0.20/0.41/0.62; under-sizing 41.04 / 54.87 %; DE check table, LP agreement, m ≤ 46 | VERIFIED | — | FC identical to r1 (first failing m = 47) | — |
| 18 | §3 budget | 1.905 / 0.190 ms; ≥ 15 kHz; 0.019 / 0.038 / 0.019 ms; 17-bit 0.0171 ms; U_t ≤ 0.160 ms (now "requirement … until measured"); headroom 0.030; 0.0263° | VERIFIED | — | JSON U_t 0.1599868 ms, ang_unc 0.0262708° **unchanged** from 58cce8d; FC U_t 0.1599868. (FC's 0.02633° uses the gov speed at 10°; the plan uses the fastest 200 ms speed 164.67 °/s → 0.0262708, reproduced) | — |
| 19 | §3 budget | Encoder bandwidth ≥ 18.4 kHz (0.35 / 0.019 ms, A20 ASSUMPTION); torque/force bandwidth open | VERIFIED | — | FC 18.374 kHz | — |
| 20 | §3 budget, INVALID row | Release skew > 0.038 ms: Phase A stops; Phase B trial INVALID; drop still triggers stop rules | VERIFIED (rule stated) | — | §3 text, INVALID row; feasibility still open (§9 item 5, HE) | — |
| 21 | §3 matrix | 117 cells, 1,170 drops, 19.5 h; 18 duplicate cells (6 types × 3 holds), 180 drops, 3.0 h; 99 distinct, 990 drops, 16.5 h | VERIFIED | — | FC 33 distinct types → 99 cells / 990 / 16.50 h; dup 18 / 180 / 3.00 h | — |
| 22 | §3 matrix | 39-row crossing table; per-trial 200.16 ms / 9.974°; worst 9.689° | VERIFIED | — | unchanged; FC identical | — |
| 23 | §3 Phase B 4, 6; A11 | One fault trial per subject "with the shams mixed in before and after it"; "one sham per fault trial" | INCONSISTENT | minor | One sham per fault trial = one sham per subject, which cannot be both before and after the fault. With one sham and one fault, a subject who gets the sham first knows the next release is the fault; A11 ("shams give no usable cue") is not re-examined for 59 × 1 | — |
| 24 | §3 trial score | "Invalid trials are repeated" vs step 6 "One fault trial per subject … Then the subject's session ends" and step 7 "every fault is a first exposure" | INCONSISTENT (omission) | minor | Plan does not say whether a repeat after an INVALID fault trial is a second fault in the same (now prepared) subject or a new subject. A same-subject repeat breaks the first-exposure basis and makes that subject m = 2 | — |
| 25 | §5 | c = 1 / 2: n 93 / 124, size 4.998 / 4.953 %, subjects = trials at any ICC; registered 59/149/273 size 0.0499997, ICC-free with one trial each; CP 7.79 / 10.29 %; 7.48 / 9.26 %; 9.46 / 13.85 % | VERIFIED | — | FC exact identical; ICC-freeness follows from #13 | — |
| 26 | §6 | Chosen design 1.9e-06 / 5.5e-11 at 20 / 33 %; c = 1 2.4e-08 / 3.1e-15; c = 2 4.9e-10 / 5.2e-19; mean subjects to first drop 5.0 / 3.0 | VERIFIED | — | FC 1.92e-06 / 5.48e-11; 2.36e-08 / 3.13e-15; 4.89e-10 / 5.19e-19; 5.00 / 3.03 | — |
| 27 | §6 | Row "48 % (window (b) edge)": 1.8e-17 / 3.6e-25 / 4.5e-32 / 2.1 | VERIFIED; nit (label) | nit | Values are at p = 0.4795 (FC 1.85e-17 / 3.65e-25 / 4.48e-32 / 2.09); at exactly 0.48 c = 1 / 2 would be 3.4e-25 / 4.0e-32 | label "47.95 %" |
| 28 | §6 | 2.4e-05 "only for the tabulated options"; over m ≤ 46 and ICC step 1/2000: 2.1e-03 / 5.7e-04 at m 46, ICC 0.012, 2 subjects | VERIFIED | — | FC 2.423e-05; 2.100e-03 / 5.657e-04 at (46, 0.012, 2) | — |
| 29 | §6 | Under-sized: 2.42 % beta-binomial, 8.78 % best case | VERIFIED | — | FC 2.42 / 8.78 % | — |
| 30 | §6 | FC 20–33 % reproduced 19.86–32.57 %; relaxed 43.47 / 47.95 %; zero-hold 51.95 / 56.44 %; PRU09 rows; what-would-pass table; 0.38 % / 1.17 %; 175.6 / 159.2 ms; 227.4 / 243.8 ms | VERIFIED | — | FC identical (r1 §5–§8; §9 table 94.27/99.60/99.97 … 4.85/5.00/4.95 %) | — |
| 31 | §6 | Test can reject but not accept; Phase A only recommended; Charlie decides | VERIFIED | — | Follows from #26–#30 | — |
| 32 | §7 | Logged channels incl. release skew; ≥ 15 kHz | VERIFIED | — | unchanged; no data-rate figure (r1 nit #36, not in the 9 minors) remains | 0.84 MB/s (FC) |
| 33 | §8 | A5 ICC not needed by chosen design; A6 59 × 1 below Rev U 10-per-subject floor (open item); A20 added | VERIFIED | — | §8, §9 item 5 | — |
| 34 | Whole plan | Overclaims of safety | VERIFIED (none) | — | No pass is said to show safety; no human limit invented | — |
| 35 | Docs vs code | Every number from the numcheck; template renders it | VERIFIED | — | numcheck OK, `--write` byte-identical, 44 tests | — |
| 36 | PR body | 44 tests; full suite 154 passed / 7 xfailed; history of both rounds | VERIFIED | — | FC: 44 tests passed; full suite 154 passed, 7 xfailed | — |

## Round-1 flag resolution (read from the plan text, not the changelog)
| R1 # | Flag | Severity | Status at 335d4e58 | Where |
|---|---|---|---|---|
| 12 | No human tolerance for stop contact | major | **RESOLVED as disclosed open safety item blocking Phase B**; no limit invented. The hazard itself stays open by design | short v. 6; §2 open-item block; Gate; §9 item 1 |
| 25 | 33 × 10 ICC risk not shown | major | **RESOLVED**: risk table in §4b (18.40 % at ICC 1); 59 × 1 chosen, ICC-free (verified #13) | §4, §4b |
| 14 | "Proven" U_t | minor | RESOLVED: "requirement … until it is measured"; "proven" only remains for rig items (correct use) | short v. 5, trial score |
| 15 | Encoder bandwidth missing | minor | RESOLVED: 18.4 kHz row; torque/force bandwidth an open item | §3, §9 item 5 |
| 16 | Release skew not INVALID | minor | RESOLVED (rule): INVALID in Phase B, Phase A stop; feasibility still HE's open item | §3, INVALID row |
| 20 | 18 duplicate cells | minor | RESOLVED (disclosed, 99 / 990 / 16.5 h, HE decides) | §3 step 6 |
| 28 | 2.4e-05 scope | minor | RESOLVED: "only for the tabulated options" + 2.1e-03 bound | §6 |
| 29 | 2.42 % model unlabelled | minor | RESOLVED: both 2.42 / 8.78 % | §6 |
| 35 | No stop holder / subject stop | minor | RESOLVED: items 6–7, stop-rules row, Gate | §2, §5 |
| 10 | 26.3 ms mixed cells | nit | RESOLVED: 26.58 / 26.20 split; key removed | §2 item 3 |
| 38 | Stale PR body | nit | RESOLVED: 44 tests, 154 / 7, history | PR body |

11 / 11 round-1 flags (2 major + 9 minor/nit, the author's "9 minors") resolved. R1 nit #36 (no data-rate figure) unchanged, not claimed.

## PR #14 dependency check (PR #14 at 1df8a94 quotes PR #9 at 58cce8d)
| Value PR #14 uses | 58cce8d | 335d4e58 | Changed? |
|---|---|---|---|
| Budget 0.190 ms (`budget_ms`) | 0.19048484 | 0.19048484 | no |
| U_t ≤ 0.160 ms (`u_t_ms`) | 0.15998685 | 0.15998685 | no |
| Angle guard 0.02627° (`ang_unc_deg`) | 0.02627078 | 0.02627078 | no |
| Per-trial 200.16 ms / 9.974° | 200.159987 / 9.973729 | same | no |
| Window 201.9048 / 203.7165 ms | same | same | no |
| Chain error 0.140 ms | PR #14's own number; not in PR #9 | — | n/a |
Only wording changed: U_t is now "required to be at most 0.160 ms … until measured" (was "proven"), which matches how PR #14 treats it. No PR #14 input changed.

## Counts
36 claims: 30 VERIFIED, 2 VERIFIED with nit (#9, #27), 2 stated as Charlie's / unverified attribution (#11, #16 nit), 2 INCONSISTENT minor (#23, #24). 0 critical, 0 major, 2 minor, 3 nits (#9, #16, #27). 0 WRONG numbers.

## Overall: **PASS** (both round-1 majors and all 9 minors resolved; 2 new minor inconsistencies from the 59 × 1 change)

## Top 3 problems
1. **Re-run after INVALID (#24, minor).** "Invalid trials are repeated" isn't squared with one fault trial per subject; a same-subject repeat is a second, prepared exposure.
2. **Sham schedule under 59 × 1 (#23, minor).** "One sham per fault trial" vs "shams before and after it"; with one sham the fault becomes predictable after the sham, and A11 isn't revisited.
3. **Attribution and labels (#11, #16, #27, #9, nits).** 59 × 1 and the 33 × 10 rejection rest on Seren's relay of Charlie (not verified by FC); "48 %" row is 47.95 %; 9.05 % ignores U_t in the DROP threshold (8.97 %).

Open hazard carried forward (not a defect of the plan, which blocks on it): no sourced human tolerance for a 211–342 °/s, up to 422 N stop contact; 9.0–11.9 % chance the study ends on one (SYNTHETIC).

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_PR9_r2.py` → `check_PR9_r2_out.txt` (sections 1–8 + A identical to round-1 outputs `check_PR9_out.txt` + `check_PR9_add_out.txt`)
- HE rerun: `check_PR9_HE_pathpatched_r2.py` → `check_PR9_HE_rerun_r2_out.txt`
- Full suite: `PR9_r2_fullsuite.txt` (154 passed, 7 xfailed)
- Diffs: `PR9_58_335_plan.diff`, `PR9_58_335_full.diff`
- Source tree: `src_PR9_r2/` (branch `pr9_r2` at 335d4e58); scratch `/tmp/fc_pr9_r2`
