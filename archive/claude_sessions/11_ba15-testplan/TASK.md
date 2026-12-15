Session 11: B-A15 written test plan. Repo bermuda-xrs/Sandevistan (default branch main). Approved by Charlie 2026-11-23 06:14 KST (relayed by Seren).

RULES: Do NOT change protected values (68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap, 1.0 s/12-SD baseline, 2000/150 Hz defaults, 16x3 PLANNED_SHAPE). Label every simulated number SYNTHETIC. Every number in the plan/report must come from code you ran (cite script + output file); every external claim needs a citation; never invent sources. Label anything unsourced as an ASSUMPTION. NEVER MERGE. Never force-push. Do not touch figshare. Do not read ~/.claude.json or ~/.claude/.credentials.json.
GITHUB_TOKEN is in the environment: NEVER print/echo/log it. Push with:
  H="Authorization: Basic $(printf "x-access-token:%s" "$GITHUB_TOKEN" | base64 -w0)"; git -c credential.helper= -c "http.extraheader=$H" push origin <local>:<remote>
Open PRs with the GitHub REST API (curl -H "Authorization: Bearer $GITHUB_TOKEN" ... POST /repos/bermuda-xrs/Sandevistan/pulls, "draft": true), check CI via the checks API. No shell call over 5 minutes (background long jobs with setsid nohup and poll).
CPU: sessions 9 and 10 run at the same time: use at most 2 processes.
Your folder: /workspace/claude_sessions/11_ba15-testplan. Make your own worktree (e.g. /workspace/sv-ba15) from a fresh fetch of origin/main (currently afafe8b; verify). Branch docs/ba15-testplan. Do not touch other worktrees (/workspace/sv-sdstress, /workspace/sv-seedfix, /workspace/sv-powersim, sv-s2/s3/s5) or other sessions' folders except to read.

INPUTS: /workspace/exo/calc_BA15_testplan.py and /workspace/exo/BA15_testplan_out.json (Hardware Engineer's scoping; re-run and verify, don't trust blindly). FIRST read the dead-end log /workspace/exo-failures.md and do not retry anything listed there.

CHARLIE'S DECISIONS (fixed, do not reopen):
(1a) One fixed relaxed-hold window, 201.90-203.72 ms, for every subject. No per-subject recompute.
(2b) Pass criterion: P(drop past 10 deg) <= 5% at 95% one-sided confidence = zero-failure demonstration with n = 59 trials (verify: smallest n with 0.95^n <= 0.05). Add the sample-size inflation for within-subject correlation (design effect 1+(m-1)*ICC or equivalent; cite the method), giving the number of subjects across the ICC range (earlier estimate 6-33 subjects; reproduce or correct it and say which). Give the rule for what happens if a drop occurs (e.g. fail / extend with stated allowed-failure plan c=1,2 and its n; stop and investigate), computed by code.
Target P = 5%.

DELIVERABLES (in the repo on branch docs/ba15-testplan, draft PR to main for Fact Checker):
1. Plan document (e.g. docs/ba15-testplan.md): procedure, the fixed window, sample size, pass/fail rule, stop rules, data logged per trial.
2. A numcheck script (e.g. scripts/ba15_numcheck.py) that reproduces every number in the plan, plus pytest tests; CI green.
3. Pre-test feasibility: the probability the plan passes if the true drop probability is in Fact Checker's 20-33% estimate (also with ICC inflation). State it plainly (it will be near zero; say so and what it implies).
4. Mark as ASSUMPTION anything unsourced, including the 10 deg limit and the 200 ms catch. State that human testing needs ethics (IRB) approval before any trial.
Then write REPORT.md in your folder (PR URL, commit, CI check names and results, every number with its source script/output, assumptions list, open items) and DONE.txt (first line "DONE", then a 5-line summary).

STANDING RULE (Charlie, 2026-11-23 02:22 KST): if you hit something difficult that could take multiple rounds or become a big bottleneck, STOP: do not push through. Write BLOCKED.md in your folder (what, why, options, estimated cost) and DONE.txt with first line "PAUSED <one-line reason>", then end. Before trying any NEW approach, check /workspace/exo-failures.md and do not retry anything listed there.

ADDENDUM 1 (2026-11-23 07:27 KST, fix round on draft PR #9 at 906a14a; relayed by Seren): Hardware Engineer reviewed PR #9: 565/651 numbers match. HE's cross-check script: /workspace/exo/ba15_review/check_PR9_vs_HE.py (read it and its outputs in that folder). Make these 7 corrections in ONE pass, on branch docs/ba15-testplan, push to PR #9 (keep it draft, normal push, no force-push):
(1) Timing budget, itemized: sampling >=15 kHz (min 13.1), trigger skew <=0.019 ms, release skew <=0.038 ms, encoder latency <=0.019 ms, angle resolution <=0.0031 deg (17-bit); show U_t <=0.160 ms vs the 0.19 ms budget.
(2) Dummy matrix: 117 cells x 10 = 1,170 drops (~19.5 h): every D-4 corner, +/-5% rates, STO band edges, the (iv) cells, holds 0/0.5/1.0 x 0.297 N*m, including the upper-edge cell iv/comm/19.95 N*m/s/STO 142 ms. Per-trial pass: crossing >=200.16 ms or drop at 200 ms <=9.974 deg, plus +/-0.5 ms model agreement (ASSUMPTION).
(3) Absorber sized from no-hold free fall (15 deg at 130.3 ms, 229 deg/s): absorber 9.82 J with device at cap (4.35 J free fall), 56.3 N*m ideal, 84.4 N*m peak (1.5x, ASSUMPTION), 422 N at 0.20 m. Add upper runaway stop at +15 deg (0.69 J, 117 deg/s) and torque trip at 11.0 N*m (ASSUMPTION).
(4) Rig safety: rig power cut independent of the device e-stop; interlocked guard over the 0.425 m sweep; plus the item 3 stop and trip.
(5) Flip values at the governing cell: mass +1.29%, clamp -0.98%, k -1.22%, inertia -3.12%, 0.091 N*m downward offset, or lag >1.90 ms. Implied calibration: +/-0.0059 N*m net torque, +/-0.057% gravity moment, +/-0.21% inertia.
(6) Firmware test mode (ramp 21.00 N*m/s, STO 148 ms): ASSUMPTION and open risk, marked "must be verified".
(7) Logged channels at >=15 kHz: add raw encoder counts, fault and release timestamps on one clock with measured skew, stop contact force and stroke, rig cut and interlock state, dummy mass/inertia/gravity-moment calibration records.
Do NOT just copy HE's numbers: the numcheck must reproduce every new number from code (and tests). HE's check script must pass against the new head. If your code disagrees with an HE number, say so with your derivation instead of forcing a match. Then confirm CI green on the new head.
CPU: session 9 is running a timing-sensitive sim/diagnosis: use ONE process only, no heavy compute.
If any item can't be reconciled in one pass: STOP per the standing rule (BLOCKED.md + DONE.txt "PAUSED <reason>").
When finished: append a "Fix round 1" section to REPORT.md (new head SHA, CI checks, per-item status 1-7, HE script result, any disagreements) and rewrite DONE.txt (first line DONE or PAUSED).

ADDENDUM 2 (2026-11-26 01:25 KST, doc fix round 2 on draft PR #9, head 58cce8d; relayed by Seren): Fact Checker verdict PASS (round 1 of 3) with fixes. Read /workspace/fc_check/sessions_r1/PR9_verdict.md and check_PR9*.py first. One pass, same branch docs/ba15-testplan, normal push, keep the PR a draft, NO merge.
MAJOR 1: add a human tolerance limit for hitting the +15 deg stop. The absorber is sized for the rig only (84.4 N*m, 422 N; >=211 deg/s in a no-catch trial). FC estimates 4.5-7% of Phase B trials reach the stop, and the stop rule halts only after the first person has hit it. State a cited limit, OR (if no sourced limit exists) flag it as an OPEN SAFETY ITEM THAT BLOCKS PHASE B. Do not invent a limit.
MAJOR 2: show the ICC risk next to the 33x10 default: false-pass 6.2% at ICC 0.6, 12.2% at 0.8, 18.4% at 1.0, vs 59x1 at 4.85% for any ICC (reproduce from code). Do NOT pick between them: that is Charlie's open decision; say so.
MINORS: 2.4e-05 holds only for the tabulated options (2.1e-03 at 46 trials/subject); 2.42% is beta-binomial vs 8.78% best-case model; reword "proven" U_t as a requirement; split the 26.3 ms gap into 26.20/26.58; note the 18 duplicate matrix cells; add the 18.4 kHz encoder bandwidth; say what happens when release skew exceeds 0.038 ms; name a stop holder and add a subject stop button as requirements; fix "31 tests" in the PR body to the real count.
Every new number must be reproduced by the numcheck (with tests); FC's check_PR9*.py and HE's check_PR9_vs_HE.py should still pass against the new head. If your code disagrees with an FC number, say so with your derivation instead of forcing a match. Confirm CI green on the new head. Other sessions run in parallel: use at most 2 processes.
If any item can't be reconciled in one pass: STOP per the standing rule.
When finished: append a "Fix round 2" section to REPORT.md (new head SHA, CI checks, per-item status, check script results, disagreements) and rewrite DONE.txt (first line DONE or PAUSED).

ADDENDUM 3 (2026-11-26 01:26 KST, add to fix round 2; Charlie's own decision 01:25 KST "I choose 59 x1", relayed by Seren): Make 59 subjects x 1 trial the CHOSEN design in the plan (false pass 4.85% for any ICC; reproduce that number by code in the numcheck, with a test). Keep the ICC table and use it to show why 59x1 is robust to ICC. Move 33x10 to a "Rejected alternatives" section with the reason. Same branch docs/ba15-testplan, PR #9 stays draft, no merge. Include this in the Fix round 2 REPORT.md section.
