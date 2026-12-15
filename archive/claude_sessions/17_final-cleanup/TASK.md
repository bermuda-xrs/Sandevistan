Session 17: ONE draft cleanup PR after Charlie's merge of #14, #15 and #16.

Charlie's verbatim decision (relayed by Seren, 21:47 KST Nov 27): "merge #14, #15, #16". Those three are now merged on main. This session writes the leftover Fact Checker minors into a single new draft PR. Do not merge it.

Repo: bermuda-xrs/Sandevistan.
Worktree (already created, start here): /workspace/sv-final-cleanup
Branch (already created from the post-merge origin/main): fix/final-cleanup
Base: origin/main at 3ec4ef8cb3bd17e6a3e691e5977605478ae2b7c5 (Merge pull request #16). Confirm this with a fetch before you commit; if main has moved, stop and report rather than rebasing a pushed branch.

Follow /workspace/claude_sessions/COMMON_RULES.md (every rule).

Items (read the cited verdict files in full; fix every item they still flag):

(#14) Correct the k-row count to at least 5 of 41 failing (not 4), with the worst value at least 0.16121 ms; recompute from code and use the code's exact numbers. A10 (arrest torque) stays labeled unsourced.

(#15) Soften 'every threshold pinned from both sides', since 22 of 34 of FC's mutants survive. Either reword it honestly or add tests that kill them. Also fix the 5 wording nits in /workspace/fc_check/sessions_r1/PR15_r2_verdict.md.
  The five nits (verdict rows / top-3):
  - #4: the 2 survivors are equivalent for status only, not for the returned `reasons` list.
  - #13: the spike FAIL→PASS window is 87.5–100 ms, not "90 ms or later".
  - #11: the pre-T0 ramp boundary holds only for a 100 ms rise, which the text doesn't name.
  - #8: the code comment says step/SD "up to 31" against the 32.1 measured.
  - #12: the blind span is up to 7.5 ms for a late change just large enough to move t50, not only 5 ms.
  Details and evidence: /workspace/fc_check/sessions_r1/PR15_r2_verdict.md.

(#16) Add tests for the new reporting command, scope the '80% power' sentence to the one row where it holds, and remove the stale 'not pushed' lines; the full list is in /workspace/fc_check/sessions_r1/PR16_r2_verdict.md. DIAG.md acceptance by Charlie stays marked UNCONFIRMED.
  The verdict's remaining items (top 3):
  - #7 (minor, coverage): the new `sensitivity` command is not pinned by tests. 4 real mutants survive (detected rows all use the 10 ms-rise EMG; no-detector row at 68.67 ms; no-detector row on config-0 offsets; SENS_MARGINS 9→10). The committed sensitivity.md is not pinned by a test. Add tests that catch these.
  - #16 (minor, wording): "12/4/10 reaches 0.8 only between 8 and 9 ms" holds for the 10 ms with-bias row only. With no detector it crosses between 7.5 and 8 ms (0.780 → 0.811). Scope the sentence to the row where it holds; recompute and use the code's exact numbers.
  - #19 (nit, session file): stale "NOT PUSHED" / "blocked on the token" lines in this project's session REPORT.md (session 9, not in the repo PR). Remove those stale lines. Do not rewrite history.
  Leave DIAG.md acceptance marked UNCONFIRMED unless a new confirmation is relayed in this folder.

Rules:
- PR #9 thresholds unchanged.
- Protected values unchanged (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE).
- No sim rerun.
- Every number comes from code; simulated numbers are labeled SYNTHETIC; each number cites its script and output.
- Follow /workspace/claude_sessions/COMMON_RULES.md.
- Open ONE draft PR against main via the REST API. Title something like "Final cleanup after #14, #15, #16 (FC leftovers)".
- Normal push only, never force-push. Push to fix/final-cleanup (the local branch must not track origin/main; upstream was unset on purpose).
- Never merge. Never print GITHUB_TOKEN.
- Write REPORT.md and DONE.txt (first line DONE, with PR URL, head, CI).
- Standing BLOCKED.md / 'PAUSED <reason>' rule (check /workspace/exo-failures.md first).
- On a usage limit: write the reset time and stop.

Confirm CI green on the new draft PR head. Do not touch any other Claude Code session, and do not sign in to or read Claude credential files.

## ADDENDUM 1 (02:08 KST Nov 28, relayed by Seren · Projects Manager)
Charlie confirmed at 02:07 KST Nov 28 that he accepts DIAG.md. Change every 'UNCONFIRMED' DIAG.md-acceptance line to: "confirmed (Charlie, 2026-11-28, relayed via Seren)". Everything else stays the same.
