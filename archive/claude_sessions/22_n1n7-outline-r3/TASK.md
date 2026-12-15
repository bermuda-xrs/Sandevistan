# Session 22: N1/N7 outline r3 (FINAL fix round; FC round 3 of 3), Sandevistan
Requested by Seren 2026-12-10 ~05:13 KST. Follow /workspace/claude_sessions/COMMON_RULES.md; check /workspace/exo-failures.md first.
Fix ONLY the flagged items below; do not rework anything else.

Inputs (read-only): /workspace/claude_sessions/21_n1n7-outline-r2/ (A_outline/OUTLINE_r2.md, B_opinion/OPINION_r2.md, CHANGES.md, scripts/r2_check.py, results/r2_out.txt); FC round 2 report /workspace/fc_check/n1n7_outline_r2/N1N7_outline_r2_verdict.md and any FC scripts/outputs in that folder (copy before running).
Outputs here: OUTLINE_r3.md; OPINION_r3.md only if B changes; CHANGES.md mapping each flag to its fix (section refs); scripts/ + results/ for any numbers; DONE.txt (first line DONE, then a 5-line summary).
Limits: offline only. Sims SYNTHETIC with fixed seeds, labelled. No torque work, sizing of hardware, downloads, device work, testing on anyone, git/PR/merge, or protected-code changes. Every claim sourced or tagged [UNVERIFIED]; keep [can write now] vs [needs device / ethics / dataset] tags. Charlie's open calls stay open and must be listed as such: Def A/B, E, offline vs real-time, Stage-1 n, Idea 1, planned-shape deviation. Multi-round bottleneck: BLOCKED.md + DONE.txt "PAUSED <reason>". No shell call over 5 minutes; leave nothing running.

Flags (FC round 2: PASS WITH UNVERIFIED ITEMS, 1 major, 9 minor):
1. (major) Option (i): give the overall P(GO) = screen x gate (FC: 0.672) and the share of gate-passing studies screened out (15%), next to option (ii) at 0.828.
2. ">=24 subjects for 0.8" -> >=21 (FC: 0.812 at n=21).
3. Rerun the sizing sims with don SD 3, matching section 5d. Report H2 at n=32 (FC: 0.645) and Stage 2's P(both). Add a sensitivity row for subject SD 10 and session SD 9, and say where n=24 drops below 0.8.
4. H1-S: state the pass rule explicitly, label the powers as single-session, and give the boundary FP if it's read as "any of 5" (0.15-0.16).
5. Section 5c FP column: values 0.048/0.024 are 10/20 ms rise, both at n=16. Relabel.
6. Label every Stage-1/H1 power as Def A, and add Def B (0.000 at 74.67 ms).
7. Block order: use a Williams 6-sequence design, or state the assist->re-don carryover limit plainly.
8. Matched-FAR: define the FAR level or range used for the comparison, and note that the IMU k sweep moves the lead reference.
9. EMD "tens of ms" and PWM/cuff "user-agnostic": source them or leave them clearly tagged UNVERIFIED.
