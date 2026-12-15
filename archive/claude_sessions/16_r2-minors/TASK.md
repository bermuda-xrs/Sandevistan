Session 16: ONE follow-up draft PR with all Fact Checker round-2 minors. Charlie's decision 2026-11-26 10:46 KST (relayed by Seren): PRs #8-#13 are merged by Charlie; then this follow-up. Repo bermuda-xrs/Sandevistan.
Follow /workspace/claude_sessions/COMMON_RULES.md (every rule). NEVER merge. Never force-push. CPU: session 9's sim may still be running: at most 2 processes.

FIRST: fetch origin and confirm PRs #8, #9, #10, #11, #12 and #13 are all MERGED on main. If any is not merged, STOP: write BLOCKED.md and DONE.txt "PAUSED not all of #8-#13 merged" and end.

Branch fix/fc-r2-minors from the current origin/main (your own worktree, e.g. /workspace/sv-r2minors). One draft PR to main for Fact Checker, title "FC round-2 minors for #8, #9, #10, #13".
Sources (read all): /workspace/fc_check/sessions_r1/PR8_r2_verdict.md, PR9_r2_verdict.md, PR10_r2_verdict.md, PR13_r2_verdict.md (and their check scripts).
Items:
1. #8: fix the docstring example to use Generator(PCG64(ss)). KEEP the draw-count test as is (it is disclosed); do not change it.
2. #9: resolve the contradiction between "invalid trial is re-run" and the one-fault-trial rule; add sham-trial scheduling as FC describes. Docs only; do not change Charlie's decisions (59x1 design, fixed window, pass rule) or protected values. Any new number must come from the numcheck.
3. #10: add the low-IMU-rate caveat per FC.
4. #13: handle the edge cases that FC shows still slip past assist_arrived()'s validity check, each with a test that fails before the fix (mutation-check it). Do NOT add per-trial t50 logging (Charlie's decision, pending).
Re-run each FC check script that applies against your head and report results. Confirm CI green on the PR head.
Finish: REPORT.md (PR URL, head SHA, CI check names+results, per-item status 1-4, FC script results, open items) and DONE.txt (first line DONE, then a 5-line summary). Standing pause rule applies.

## Fix round 2 ADDENDUM (17:16 KST Nov 26)

Charlie's decision (via Seren, 17:16 KST Nov 26): fix the leftovers FIRST, then merge. This is fix round 2 of 3 on draft PR #15 (https://github.com/bermuda-xrs/Sandevistan/pull/15, branch fix/fc-r2-minors, current head 2d78cbd). Same branch, keep the PR a draft, never merge. Sonnet 5.5 high (already set on this resume); Opus only if Sonnet fails. No Cursor.

Read /workspace/fc_check/sessions_r1/PR15_verdict.md and fix every minor in it:
- the 'mutation-checked' overclaim (16 of 26 mutants survive, so either strengthen the tests to kill them or reword the claim honestly);
- the understated new false-reject region;
- the margin, which is 0.0908 not 0.082;
- the wrong explanation the verdict names;
- and the 2 round-2 nits it says were not addressed.

Do NOT touch PR #9 thresholds or any protected value (the 68.67 ms gate, proportional mode, the 30 ms hold, the 6 ms margin, the 10% miss cap, the 1.0 s / 12-SD baseline, the 2000/150 Hz defaults, and the 16x3 PLANNED_SHAPE). Every number comes from code; label simulated numbers SYNTHETIC; cite script + output.

Commit to fix/fc-r2-minors, normal push only (never force-push), keep PR #15 a draft, update REPORT.md (add a Fix round 2 section) and the PR body, confirm CI green on the new head, write a fresh DONE.txt (first line DONE, then a short summary with head SHA and CI). The previous round's DONE.txt was renamed to DONE_round1.txt; leave it in place. Never merge. Never print GITHUB_TOKEN.

If something hard or multi-round comes up, use the standing BLOCKED.md + DONE.txt "PAUSED <reason>" rule (check /workspace/exo-failures.md first). If the usage limit hits, write the reset time to the folder and stop.

Follow /workspace/claude_sessions/COMMON_RULES.md (every rule).
