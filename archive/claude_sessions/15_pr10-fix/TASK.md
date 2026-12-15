Session 15: PR #10 fix round 1 after Fact Checker PARTIAL. Repo bermuda-xrs/Sandevistan (default branch main). Requested 2026-11-26 01:34 KST (relayed by Seren); within the approved PR #10 (S2) work.

RULES: Do NOT change protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE). Label every simulated number SYNTHETIC. Every number must come from code you ran (cite script + output file); every external claim needs a citation; never invent sources. NEVER MERGE. Never force-push. Do not touch figshare. Do not read ~/.claude.json or ~/.claude/.credentials.json.
GITHUB_TOKEN is in the environment: NEVER print/echo/log it. Push with:
  H="Authorization: Basic $(printf "x-access-token:%s" "$GITHUB_TOKEN" | base64 -w0)"; git -c credential.helper= -c "http.extraheader=$H" push origin <local>:<remote>
Check CI via the GitHub checks API (curl -H "Authorization: Bearer $GITHUB_TOKEN"). No shell call over 5 minutes (background long jobs with setsid nohup and poll). Other sessions run in parallel: use at most 2 processes.

Folder: /workspace/claude_sessions/15_pr10-fix. Worktree: /workspace/sv-s2, branch feat/dataset-rates, head 46f8b52 (= origin). PR #10 stays DRAFT. Normal push to the same branch.
Read the full verdict first: /workspace/fc_check/sessions_r1/PR10_verdict.md (and any check scripts it names). Read the dead-end log /workspace/exo-failures.md and don't retry anything listed there.

FIXES (one pass):
- MAJOR: the README rate numbers come from pre-#7 seeding and are unlabelled. Regenerate them on current main seeding (FC's figures: max shift 0.170 ms, SD change -1.0 to +6.6%, 0 misses; reproduce them by code, don't copy them), with a committed script producing them, or, if regeneration is not feasible in one pass, label them clearly as pre-#7. Prefer regeneration. If the branch needs main's #7 seeding, merge origin/main into the branch (normal merge commit, no rebase/force-push) and say so.
- Minor: finish the #27 fix in the README (100 Hz mean lead 90 ms, 50 Hz 411 ms, 45 Hz misses 2/6), with values from code.
- Nit: --fs-imu <= 20 Hz must give a clean argparse error, not a traceback; add a test.
Then: tests pass locally on 3.11 and 3.12 if available, push, confirm CI green on the new head.
Write REPORT.md (new head SHA, CI checks and results, per-item status with source script/output for every number, open items) and DONE.txt (first line "DONE", then a 5-line summary).

STANDING RULE (Charlie): if you hit something difficult that could take multiple rounds or become a big bottleneck, STOP: write BLOCKED.md (what, why, options, estimated cost) and DONE.txt with first line "PAUSED <one-line reason>", then end.

ADDENDUM 1 (01:47 KST Nov 26, FC round 1 detail via Seren): FC found the README rate numbers reproduce at head but NOT after merging onto main with #7 seeding (max |shift| 0.170 ms vs 0.14 claimed). Update README AND the PR #10 body to the post-merge (main seeding) values, or clearly scope them to the old seeding. Read /workspace/fc_check/sessions_r1/PR10_11_12_conflicts.md and check_PR10_11_12_merge.sh (merge-order and conflict notes with #11/#12, which also touch README and scripts/refine_wait_sd.py). Keep #10 mergeable with #11/#12 in any order; do not touch the #11/#12 branches.
