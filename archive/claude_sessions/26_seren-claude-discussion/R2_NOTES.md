# Session 26, round 2: notes and spot-check (written outside Claude)

## Run
- Resumed session e2ca6f5e-41fb-4588-ab04-40fe210c2977 with --resume; same flags as round 1 (--model claude-opus-5-5 --effort medium --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan).
- Launched 2026-12-15 09:37:35 KST, ended 09:39:00 KST; 85 s wall (duration_ms 84428); 6 turns; exit 0; no permission denials. Returned session_id matches.
- Prompt: R2_PROMPT.md = Seren's round-2 text, with a one-paragraph read-only header added above it.

## Integrity
- R2_inputs_before.sha256 (301 files: the 285 session-25 inputs plus session 25's 16 files) equals round 1's inputs_after. R2_inputs_after.sha256 equals R2_inputs_before: 301/301 unchanged.
- Git before/after round 2 identical: sv_main 608a151, sv-angle 6c7069e, emg-onset-lead 2231867, sv_pr2 67d9feb, sv-followups e8c52e2, all 0 dirty; main_ref is not a git repo (hash only).
- No files under /workspace outside this folder changed during the run.
- After the run, I ran a small read-only check of shape_ok myself (script in /tmp, PYTHONDONTWRITEBYTECODE=1, nothing written to the repos); hashes re-checked afterwards and still unchanged.

## Point 2: is planned=(22,1) only a parameter? Verified: yes, for the pass/fail decision.
| Claude's claim | Source | Verdict |
|---|---|---|
| planned is an argument with default PLANNED_SHAPE | main_ref/src/emg_onset_lead/stats.py:113 | OK |
| 16x3 default lives only in constants | stats.py:11-13 | OK |
| Test pins PLANNED_SHAPE == (16, 3) | tests/test_harness.py:300-302 | OK |
| Precedent: row12 calls planned=(n, 3) | scripts/row12_power_sim.py:255 | OK |
| shape_ok checks subject count == planned[0] and each subject's session count == planned[1] | stats.py:175-176 | OK, so (22,1) means 22 subjects x exactly 1 session |
| Pass = lower bound AND shape AND misses | stats.py:179-181 | OK |
| One-session subject bound uses trials (reporting only) | stats.py:153, :158 | OK |
| Gating bound is t on subject means | stats.py:159 | OK |
| Bootstrap works with one session per subject | stats.py:106 (resamples trials within the subject's session means) | OK, plausible; not separately exercised |
| min_days: 3 and re-don True are written into every output regardless of planned | stats.py:193-194 | OK |
| They are labels only (audit F15) | AUDIT.md:179-183 | OK: shape_ok never checks days or re-donning |
| CLI never passes planned, so CLI runs gate on 16x3 | cli.py:77 | OK |
| CLI only runs synthetic data | cli.py:70 | OK (SyntheticSource) |
| Citation "small PR needs FC check (project_page.md:113)" | project_page.md:113 | OK (Charlie's rule that every PR gets an FC check) |

My own check (in-memory, main_ref code, 22 subjects x 10 trials, lead 90 ms):
- 22x1 with the default planned: shape_ok False, pass False.
- 22x1 with planned=(22,1): shape_ok True, pass True; output planned meta = subjects 22, sessions_per_subject 1, **min_days 3, electrodes_redonned_between_sessions True** (the mislabel Claude flagged).
- 22x2 with planned=(22,1): shape_ok False.
- 16x3 default: shape_ok True, pass True.
So planned=(22,1) is accepted as a parameter and nothing in min_days or re-don logic breaks, because those are output labels only. Implication: a (22,1) analysis must call LeadStats.summarize(..., planned=(22,1)) directly, not through the CLI, and the dated analysis plan should say the min_days/re-don labels don't apply.
stats.py is identical in main_ref, sv_main, sv-angle and sv-followups; emg-onset-lead and sv_pr2 differ (older copies).

## Other citations
| Claim | Source | Verdict |
|---|---|---|
| row12 0.836 / 0.048 at 10 ms, CI 0.025-0.082 | row12_power_sim.md:59 | OK |
| rise_est is 10-90% rise; smoothstep only; SNR 15 x U(0.7, 1.3) | row12:15-16 | OK |
| Seed-list zero-padding bug | row12:8 | OK |
| Rise-time correction withdrawn (dead end) | charlie_todo_guide.md:140 | OK |
| Detector needs 1.0 s quiet baseline | project_page.md:112; detect.py:31 | OK |
| ML ramp worst cell exponential 80 ms SNR 3, 0.145 | failures_dead_ends.md:63 | OK |
| Exponential tau = rise/ln 9 for matching 10-90% rise | Claude's arithmetic | OK: t90 - t10 = tau*ln(9) |

## Points for Seren
- 22x1 scoring: Claude added a 22x1x10 study shape to the synthetic run, beyond Seren's "Nothing else". Claude flags this itself as open. It reuses the same draws, so it adds little compute, but it is a scope addition for Seren/Charlie to accept or drop.
- SNR 3 left out: Claude flags this as open; the killed method's worst cell was at SNR 3.
- Rise bands changed: Claude replaced the 30-40 ms band with "more than 20 and less than 80 ms" to close gaps at 20-30 and 40-80. Reasonable, but it is a change to the cutoffs Seren listed; Charlie sets them.
- Protocol ordering: the re-don block repeats "blocks 3, 2 and 1" (slow ramp, self-paced, step). Fine, but worth noting.
- Safety additions (battery/isolated EMG, laptop unplugged, intact skin, no max-effort) are sensible; Claude notes it is not an approval body.
- Protocol says "no exoskeleton, no motor and no assist torque", which goes slightly further than "no assist torque applied"; consistent with measurement-only.
- Joint list item 2 still needs Charlie's explicit approval because 16x3 / 16 subjects is his protected decision.
