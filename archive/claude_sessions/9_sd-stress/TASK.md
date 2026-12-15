ALL work for Sandevistan (repo bermuda-xrs/Sandevistan, default branch main). Approved by Charlie 2026-11-23 02:08 KST (relayed by Seren). Do NOT change protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE). Label every simulated number SYNTHETIC. Every number in any report/README must come from code you ran (cite script + output file); every external claim needs a citation. Never invent sources. NEVER MERGE anything (Charlie merges after Fact Checker). Never force-push. Do not touch figshare. Do not read ~/.claude.json or ~/.claude/.credentials.json.
GITHUB_TOKEN is in the environment: NEVER print/echo/log it. Push with:
  H="Authorization: Basic $(printf "x-access-token:%s" "$GITHUB_TOKEN" | base64 -w0)"; git -c credential.helper= -c "http.extraheader=$H" push origin <local>:<remote>
Open PRs with the GitHub REST API (curl -H "Authorization: Bearer $GITHUB_TOKEN" ... POST /repos/bermuda-xrs/Sandevistan/pulls), and check CI via the checks/statuses API. No shell call over 5 minutes (background long jobs with setsid nohup and poll).
Inputs: /workspace/claude_sessions/ (S1 = 1_seed-fix, S6 = 6_latency-budget) and Fact Checker verdicts in /workspace/fc_check/sessions_r1/ (S1_verdict.md, S6_verdict.md, s1/, src_S6, check_S6*). S1 PR body draft: /workspace/powersim-fix-pr-body.md. S1 worktree: /workspace/sv-powersim (branch sim/row12-power-seedfix @ de14849).
CPU: the box has 8 cores and session 10 runs at the same time: use at most 6 processes.

Your folder: /workspace/claude_sessions/9_sd-stress

TASK (decision C, SD stress runs). Design values stay 8/6/10 (subject/session/trial SD, ms). Use the FIXED seeding from PR #7 (branch fix/synthetic-source-seeds @ 524059c, worktree /workspace/sv-seedfix; do NOT use main's buggy SyntheticSource). Start from the row-12 power sim in PR #6 (scripts/row12_power_sim.py on sim/row12-power-seedfix, worktree /workspace/sv-powersim). Create a new worktree + branch sim/sd-stress from 524059c, bringing the sim script over, so every number comes from committed code.
1. Rerun the row-12 power study (16x3x10, gate 68.67 ms, proportional, PLANNED_SHAPE protected) at SD 12/4/10.
2. Sweep the subject SD across 8-16 ms (at least 8, 10, 12, 14, 16).
For each: power at 16 subjects, and subjects needed for power 0.8, at 10/20/30/40/80 ms rise, with and without detector bias, plus false-pass at 68.67 ms. Clopper-Pearson 95% CIs on every proportion. Fix the study count before looking at results and state it. Background long runs with setsid nohup, chunked and restartable.
Push branch sim/sd-stress (normal push) and open a DRAFT PR with base fix/synthetic-source-seeds (NOT main) so Fact Checker can review it. Report the PR URL and CI status.
When finished, write REPORT.md and DONE.txt in your folder (first line "DONE" or "BLOCKED <reason>", then a 5-line summary).

ADDENDUM (02:12 KST, supersedes the branch/PR instructions above): PR #6 and PR #7 were MERGED by Charlie (main = afafe8b; #6 merge 755a636, #7 merge afafe8b). Main now has both the fixed SyntheticSource and the row-12 sim script. You were paused and resumed. Rebase your work: make sim/sd-stress start from origin/main afafe8b (fetch first; the worktree /workspace/sv-sdstress currently sits at 524059c with untracked copies of the sim script/test, which are now on main, so drop the copies and use main's). Open the DRAFT PR against main, not fix/synthetic-source-seeds. Everything else unchanged.

STANDING RULE (Charlie, 2026-11-23 02:22 KST): if you hit something difficult that could take multiple rounds or become a big bottleneck, STOP: do not push through. Write BLOCKED.md in your folder (what, why, options, estimated cost) and DONE.txt with first line "PAUSED <one-line reason>", then end. Before trying any NEW approach, check the dead-end log /workspace/exo-failures.md ("Failures, mistakes and dead ends") and do not retry anything listed there. You were briefly paused to receive this rule; check your state and continue.

DEAD-END LOG UPDATE (02:26 KST): /workspace/exo-failures.md now holds the authoritative Notion export (same as /workspace/exo-failures-notion.md). Note S3 v2 scoping: the ML-ramp KILL applies to that implementation and seed set only.

ADDENDUM (Charlie decision 2026-11-23 06:17 KST, relayed by Seren): You were PAUSED at 06:16 KST by Engineer Bot as a bottleneck. Read BLOCKED.md first. Sessions 10 and 11 have now finished, so you run ALONE on the CPU.
Step 1 (one pass, short): diagnose why the third chunk (raw_001050, 02:25 -> 04:26) took ~2 h vs ~4 min for the first two. Check CPU contention (other sessions ran then), memory and swap (free, vmstat, dmesg if readable), and per-config cost (time a single study per CONFIG with scripts/scratch timing; do NOT change the design). Write the findings to DIAG.md with numbers from what you ran.
Step 2: If the cause is clear and fixable WITHOUT changing the pre-registered design (N_STUDIES=1000, all CONFIGS, seeds, ids 1000-1999), resume the full run via run.sh (it skips the 3 saved chunks), monitor it, then finish the original task (summary, draft PR to main from sim/sd-stress, REPORT.md, DONE.txt). Overwrite DONE.txt only when truly done.
If the cause is NOT clear, or the fix would change the design or take multiple rounds: do not run; update BLOCKED.md with DIAG.md findings and keep DONE.txt first line "PAUSED <reason>", then end.

ADDENDUM 2 (2026-11-26 01:05 KST, Charlie via Seren: continue, ignore time/usage, run in parallel with other sessions): Your DIAG.md is accepted (cause: external VM freezes, no design change). The box was REPLACED since: /workspace/claude_sessions/9_sd-stress/out/ (all 3 saved chunks) and /tmp/venv-ci-3.12 are GONE. Also read /workspace/claude_sessions/COMMON_RULES.md and follow it.
Do: recreate the venv (per COMMON_RULES), change run.sh to write raw chunks to /workspace/claude_sessions/9_sd-stress/raw-data/ (NOT a folder named out) with the same pre-registered design (N_STUDIES=1000, all CONFIGS, ids 1000-1999, seeds unchanged; only the output path changes; commit any script change separately and say so), run the full sim from scratch with --procs 6, monitor it, then finish the original task: summary, draft PR to main from sim/sd-stress, REPORT.md, DONE.txt. Other sessions share the CPU, so chunks may be slower; that is accepted (Charlie: ignore time). Pause only if something new and hard comes up.


## Fix round 2 ADDENDUM (18:30 KST Nov 26)

Do NOT rerun the sim (data in raw-data/ is complete, 40/40). Read /workspace/fc_check/sessions_r1/PR16_verdict.md and fix every item:

(1) Strengthen tests (only 11/28 mutants killed); they must catch forcing all configs to 8/6/10 offsets, sign flips in bias removal and in detector error, a 1 ms effect-size offset, and removal of the duplicate-chunk assert.
(2) Reword the false-pass claim: with bias removed the Clopper-Pearson upper bound exceeds 0.05 in all 30 cells (0.0518-0.0631), so the result is consistent with but does not show <=0.05.
(3) Fix 'within 0.01' to 0.013, 'noncentral-t 1-10%' to +0.6% to +9.8%, 'other configs <=0.01 ms' to up to 0.013 ms, and disclose the scored 8-study smoke run (ids 900000-900007, afafe8b).
(4) Add the earlier FC caveats on the session 4 12/4/10 inputs.
(5) Mark 'Charlie accepted DIAG.md' as unconfirmed.
(6) State the sensitivity: 8/6/10 power 0.807, CI 0.781-0.831, 0.738 at 5.5 ms.

Verify every number from code before writing it (if code disagrees with a number above, use the code's value and say so). Protected values untouched. SYNTHETIC labels, cite script + output. Commit to sim/sd-stress, normal push only (never force-push), keep PR #16 a draft, update REPORT.md (Fix round 2 section) and the PR body, confirm CI green on the new head, write a fresh DONE.txt (first line DONE, then a short summary with head SHA and CI). Never merge. Never print GITHUB_TOKEN. Standing BLOCKED.md + DONE.txt 'PAUSED <reason>' rule for hard multi-round problems (check /workspace/exo-failures.md first). If the usage limit hits, write the reset time to the folder and stop.
