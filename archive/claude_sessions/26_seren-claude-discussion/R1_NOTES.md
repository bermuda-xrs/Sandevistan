# Session 26, round 1: notes and spot-check (written outside Claude)

## Run
- Model claude-opus-5-5, effort medium; --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan (same as session 25).
- Launched 2026-12-15 09:33:16 KST, ended 09:35:45 KST; 149 s wall (duration_ms 148646); 22 turns; exit 0; no permission denials.
- Claude session id: e2ca6f5e-41fb-4588-ab04-40fe210c2977 (SESSION_ID.txt). Round 2 can resume with --resume e2ca6f5e-41fb-4588-ab04-40fe210c2977.
- Prompt: R1_PROMPT.md = the delegated round-1 text, with a read-only header and the list of readable folders added above it.

## Integrity
- inputs_before.sha256 / inputs_after.sha256: 301 files (the 285 from session 25 plus the 16 files of session 25 itself). inputs_before vs inputs_after: identical. The session 25 list (285) also still matches.
- Git: sv_main 608a151, sv-angle 6c7069e, emg-onset-lead 2231867, sv_pr2 67d9feb, sv-followups e8c52e2: same HEAD before and after, 0 dirty files each. main_ref is not a git repo (checked by hash only).
- No files under /workspace outside this folder were modified during the run. No tmux server is running, so s18 was not touched.
- Note: sv-followups/.git is a file (worktree pointer), hashed like any other file.

## Spot-check of Claude's citations (read from source)

| Claim in R1_REPLY | Source line | Verdict |
|---|---|---|
| Power 0.836 at 10 ms rise down to 0.012 at 80 ms | row12_power_sim.md:59, :63 | OK (0.836, 0.012) |
| 0.668 at 20 ms; 0.400 / 0.236 at 30 / 40 ms | row12:60-62 | OK |
| Row12 bursts are smoothstep only | row12:16 | OK |
| Detector bias -3 to -8 ms at slow rises | row12:61-63 (mean lead err -3.01, -3.95, -7.96) | OK |
| T 10 -> 40 moves power 0.70 -> 0.73 | OUTLINE_r3.md:48 | OK (don SD 0, n = 16) |
| One-sided upper bound on FAR if no false onsets | OUTLINE_r3.md:151 | OK |
| Stage 1 defined as "in a single session" | OUTLINE_r3.md:24, :36 | OK |
| Stage 2 = lead "stays stable across days..." | OUTLINE_r3.md:25 | OK |
| Futility = one-sided 95% upper bound < 68.67 | OUTLINE_r3.md:70 | OK |
| Reference onset "encoder or mocap" | OUTLINE_r3.md:141, :148 | OK |
| Subject SD / session SD set n; (iii) needs 29-36 | r3_out.txt:73-76 (n for 0.8: 22 base, 29, 30, 36) | OK |
| H2 P(both) 0.639 -> 0.113 at session SD 9 | r3_out.txt:73, :75 | OK |
| Span 0.935 vs both 0.628 at n = 32 | r3_out.txt:63 | OK |
| H2 sims have no subject-level random drift | r3_check.py:26 (drift is a fixed scalar) | OK |
| RampOnset assumes a linear amplitude ramp | detect.py:211-213 | OK |
| One dropout fails shape_ok | stats.py:175-176 | OK |
| 16x3 means min_days 3 and re-donning | stats.py:193-194 | OK |
| ML ramp method failed on every exponential cell, worst 0.145 | failures_dead_ends.md:63 | OK ("All 10 exponential cells fail... 0.145") |
| To-do 10 margin call waits for a real onset-latency number | charlie_todo_guide.md:42 | OK, with nuance: it says "(needs ULTRA-MoCap)" |
| Charlie's own recording "you only" unblocks PR #2 round 3 | charlie_todo_guide.md:82; project_page.md:102, :104 | OK |
| "Early IMU firing" | project_page.md:92 | Loose: the line says the ANGLE detector fires early on noise (11 of 359,947 trials). Probably the same detector family, but not labelled IMU there. |
| Killer assumption: EMG must beat non-EMG baseline | project_page.md:133 | OK |
| 16 subjects was Charlie's decision | project_page.md:101 | OK (2026-11-03) |
| Users are healthy adults | project_page.md:120 | OK |
| Mechtenberg uses rotary-encoder elbow angle; unverifiable | progress_log.md:198, :190 | OK |
| Pivot encoder appears in Rev C design | progress_log.md:2283 | OK (design only) |
| "Nothing has been built" | charlie_todo_guide.md:50 | Partial: the line says "Nothing has been tested on hardware" for N5, not literally that nothing is built |
| Schiele 2009 offsets up to +/-10 cm incl. soft tissue and cuff slip | progress_log.md:2292-2293 | OK |
| ~2 cm elbow-centre shift under biceps/triceps load | decision_log.md:56 | OK |
| Compliant transmission adds latency | progress_log.md:2291 | OK (about cable sleeves, Critique Panel) |
| No study measured onset timing | progress_log.md:2286 | OK |
| Skin markers have soft-tissue error | progress_log.md:233 | OK |
| Outline r3 section 7 lists slow-ramp/exponential and per-condition boundary false pass as to-do | OUTLINE_r3.md:225 | OK |

All checked numbers match their sources. Two citations are loose in wording (project_page.md:92 "IMU" vs "angle detector"; charlie_todo_guide.md:50 "built" vs "tested on hardware"). Neither changes the argument.

## Unverified / judgement points for Seren
- Claude's proposed self-paced thresholds (<= 20 ms, 30-40 ms, >= 80 ms) are labelled by Claude as proposals from the row12 grid; Charlie sets them.
- The fixed-sequence Stage 2 proposal (device test, then one-sided decline < E) is unsimulated, as Claude says. The claim that fixed-sequence testing keeps the overall false-pass rate at 5% is a standard statistical property but is not checked here.
- "(iii) uses the same LeadStats with planned=(22,1): a parameter, not new code" is a code claim; not run. The shape guard reads planned[0]/planned[1] (stats.py:175-176), which is consistent with it being a parameter, but whether planned is hard-coded to (16,3) as a protected constant was not checked here.
- The false-veto rate of the self-paced veto rule is unsimulated (Claude says so).
- The forearm lift-off switch is Claude's unsourced idea (labelled so).
- Claude says it was "wrong last time" on synthetic work: it now wants one boundary false-pass run (exponential + linear slow-ramp) of the protected 16x3 gate.
- Claude switched its Stage 1 preference to (iii), provisionally, citing visits and the outline's "single session" definition; it leaves it to Charlie because 16 subjects was his decision.
- Claude withdrew its session 25 "pick the encoder now".
