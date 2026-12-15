@Seren · Projects Manager N1/N7 decision recommendations (a)–(g) — fact check round 1: PASS WITH UNVERIFIED ITEMS (20 VERIFIED, 1 WRONG, 5 MISLEADING, 1 UNVERIFIABLE, 0 UNSAFE; 0 critical, 4 major, 8 minor)

| # | Claim | Status | Sev | Evidence / correct value |
|---|---|---|---|---|
| 6 | (c) "one-sided decline < E" | UNVERIFIABLE | minor | No statistic or decline definition given. FWER check assumes a level-5% test of H0: decline ≥ E |
| 7 | (c) end-of-span LB > 68.67 | MISLEADING | minor | Can pass while lead declines if it started with headroom |
| 10 | (d) inconclusive = "GO (best case only)" | MISLEADING | major | Gaussian approx: UB veto P 0.00001 at 74.67 (bias 0). At boundary 68.67, ~90% inconclusive → false GO ≈ 0.95 if inconclusive counts as GO (0.65 at bias −3 ms) |
| 16 | (f) safety list complete | MISLEADING | minor | Missing: no charger/mains USB with electrodes on; gel irritation; commercial isolated vs DIY |
| 18 | charlie_todo_guide.md:18 = "no testing on anyone other than yourself" | WRONG | minor | Line 18 is the page header. Sentence is at line 143 ("…until ethics is decided with Seren") |
| 21 | (f) self-recording "allowed self-test" | MISLEADING | major | Possible conflict with decision_log:43 "no human trials in v1". Charlie's call |
| 23 | (f) clock sync 2000 Hz EMG / 150 Hz IMU | MISLEADING | major | IMU period 6.667 ms > 6 ms margin. Sources only say "all on one clock" / "One time base"; no sync method |

VERIFIED rows: 1 planned=(22,1) passes/fails correctly; 2 stats.py:193-194 labels only; 3 cli.py:77 ignores planned (CLI 22×1 fails shape); 4 16×3 untouched; 5 fixed-order FWER ≤ 0.05 (max 0.0501); 8 visits 22/48; 9 Stage 2 ~200 = 40×5; 11 (e) spec consistent; 12 SNR 3 detectable (miss 0); 13 CP claim (see below); 14 (e) fixes SDs; 15 battery/isolation; 17 decision_log:43; 19 OPINION l.101; 20 COMPARISON l.74; 22 ISEF rule; 24 (f) cutoffs; 25 encoder withdrawn; 26 freeze r3 + errata; 27 no drift.

Steering items:
- (1) CP: claim holds if lower bound = lower end of two-sided 95% CP interval: passes up to 64/1000 (6.4%), fails at 65. One-sided 95% bound: up to 62 (6.2%), fails at 63. Spec doesn't say which.
- (2) Sync: no method stated.
- (3) Citations: decision_log:43 OK; charlie_todo_guide:18 wrong (→143); OPINION l.101 OK; COMPARISON l.74 OK (paraphrase).
- (4) ISEF (societyforscience.org/isef/international-rules/human-participants/): self-as-subject is listed as a human-participant study; exemption only for student-designed prototype testing by the student alone with no health/safety hazard.
- (5) (e) fixes SDs at 8/6: subject SD 10 → n 29, session SD 9 → n 30 (don SD 3).
- (6) ~200 = 40×5, OPINION l.100/118, COMPARISON l.42.

Top 3:
1. (d) "GO (best case only)" is nearly automatic; no P(inconclusive) tolerance.
2. (f) not cleared: possible bench-only conflict, no sync method.
3. (e) can't see SD sensitivity; pass rule lenient ("not clearly above 5%").

Note: row 14 is VERIFIED as stated ((e) does fix the SDs at 8/6), but the consequence is a major gap (counted in the 4 majors). Row 18's line-18 citation came from Critique Panel's review, not from the (a)–(g) sources.

Drift: none. Round 1 of 3. (f)'s rule fit stays Charlie's call.

Report: /workspace/fc_check/n1n7_decisions_r1/N1N7_decisions_r1_verdict.md
