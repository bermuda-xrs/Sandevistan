# Session 21: N1/N7 outline revision r2 (combined A + B), Sandevistan
Requested by Seren (Projects Manager) 2026-12-10 ~04:58 KST, revising session 20. Follow /workspace/claude_sessions/COMMON_RULES.md; check /workspace/exo-failures.md first.

Inputs (read-only):
- /workspace/claude_sessions/20_n1n7-outline/ (A_outline/OUTLINE.md, CORRECTIONS.md; B_opinion/OPINION.md, COMPARISON.md)
- FC report /workspace/fc_check/n1n7_outline_r1/N1N7_outline_r1_verdict.md (+ fc_outline_check.py, fc_out.txt). You may re-run FC's script as a cross-check (copy it here first; cite numbers as FC's or yours with script + output file).
- Researchy Rev 2: /workspace/n1n7_precedents/REV2_corrections.md (and the rest of /workspace/n1n7_precedents/)
- Repo code for detect.py / LeadStats if needed: read-only (clone or existing checkout, no git writes).

Outputs here: A_outline/OUTLINE_r2.md, B_opinion/OPINION_r2.md, CHANGES.md (maps EVERY numbered flag below to its fix, with section refs), DONE.txt (first line DONE, then a 5-line summary).

Limits: offline outline only. Sims SYNTHETIC only (label them, fixed seeds). No torque/drive/arm modelling, no sizing, no downloads, no device work, no testing on anyone, no git/PR/merge. Every claim sourced or tagged [UNVERIFIED]; keep [can write now] vs [needs device / ethics / dataset] tags. Protected values unchanged. If you drift into side details, stop. If a multi-round bottleneck: BLOCKED.md + DONE.txt "PAUSED <reason>". No shell call over 5 minutes; leave nothing running.

Fixes (Critique Panel 04:50 + FC round 1):
1. Lead timestamp: write BOTH candidate definitions (back-dated onset vs hold-confirmed incl. 30 ms hold + filter delay; offline vs real-time gate), with the true lead each needs to clear 68.67 ms (FC: 98.67 / 126.91 ms for hold-confirmed). Do NOT pick; mark it Charlie's decision.
2. H1: replace "every session passes" with a pooled or per-session estimate test. Note the existing LeadStats gate only passes the 16x3 shape. Show power for n=16 and n=32.
3. H2: fix units (slope ms/day vs E in ms; bound the drift over the study span, or use a per-day bound). State per-subject vs population. E stays Charlie's.
4. Restructure: single-session go/no-go on the lead first (sized so its power is adequate; FC gets 0.70 at n=16), cross-day drift as its own later study.
5. Task: add a slow-onset / self-paced condition (step task flatters the detector: power 0.836 at 10 ms rise vs 0.400/0.236/0.012 at 30/40/80 ms).
6. Add a false-alarm-rate metric and compare detectors at matched FAR.
7. Catch trials: size them properly (10 trials/block gives only 1-2; FC MDD 28-40 ms per subject, 7-10 ms pooled).
8. Fatigue/re-don confound with fixed block order: counterbalance or state the limit.
9. Calibration rule: 1.0 s baseline is per trial, 12 is rest_ratio, threshold k = 6 SD EMG / 5 SD IMU (detect.py). Fix in A section 2 and COMPARISON.
10. Gap list: actual gaps are 2,2,3,7 days.
11. Bhat 2026 [P13]: describe as offline per-participant NN torque regression.
12. Suguru55: state licence NEEDS DECISION.
13. B: envelope-delay claim must account for back-dated RampOnset; 20 N*m/s unsourced (remove or tag); adaptive-baseline claim source or tag; Idea 1 (assist impulse desk sim) PARKED as out-of-scope torque work, keep it as a one-line question only.
14. Section 7 sim: add P(all sessions pass) at true lead 74.67 ms with shared subject effects, and the hold-confirmed lead. Use fixed-seed numbers (0.836/0.668, not pre-fix 0.65/0.47).
