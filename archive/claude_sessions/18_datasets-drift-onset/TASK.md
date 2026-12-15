Session 18: first analysis pass on two CC BY 4.0 datasets (CEMHSEY drift + ULTRA-MoCap onset).

Charlie approved this work and the downloads (relayed by Seren, 01:45–01:51 KST Dec 1 2026). Fact Checker cleared both datasets as CC BY 4.0 on 2026-12-01. Model for this session: Opus 5.5, medium effort (Charlie's explicit choice). Analysis only: no PR unless a repo change is truly required, and even then do not open or merge a PR without writing the body here and stopping. Never merge. Never force-push. No Cursor.

Your folder: /workspace/claude_sessions/18_datasets-drift-onset
Repo (read-only unless a change is strictly required): bermuda-xrs/Sandevistan

Follow /workspace/claude_sessions/COMMON_RULES.md (every rule).

Clarification on figshare: COMMON_RULES says "Do not touch figshare." That general ban still holds for uploads, edits, and any unapproved file. Charlie has now approved an honest download of the public ULTRA-MoCap article 28751156 only. That is the exception. Use default curl/python User-Agents. NEVER spoof a browser User-Agent (a spoofed Chrome UA previously tripped figshare's AWS WAF; see /workspace/exo-failures.md, 2026-11-22 entry). One honest attempt per file; if a file returns 403/WAF, log it and do not retry in a loop.

Goal: a first analysis pass on two datasets.

1. CEMHSEY. Zenodo Part I 10.5281/zenodo.15077957 and Part II 10.5281/zenodo.15070187. Use the current open versions, NOT the old restricted record 14224690. It has 11 consecutive days with electrodes re-placed daily, 320-ch forearm HD-sEMG, and grip force.

2. ULTRA-MoCap. figshare article 28751156. It has 13 subjects, a Vicon→OpenSim elbow angle, and biceps/triceps/deltoid EMG plus IMU.

Download rules:
- Check disk space first (df). There is ample space on this box as of launch (~115 GB free on /workspace), but re-check before large pulls.
- Honest GETs only, using the default curl/python User-Agent. NEVER spoof a browser User-Agent.
- Use the Zenodo and figshare public APIs to list files and sizes, and record the total BEFORE downloading.
- If CEMHSEY is over ~20 GB, take a subset (for example 3 subjects × all 11 days) and log exactly what was skipped.
- Save the license text and record URL under /workspace/datasets/<name>/, with the data in /workspace/datasets/<name>/. Use cemhsey and ultra-mocap as the directory names unless a clearer existing convention is already present.
- If a download is blocked (403/WAF), do NOT retry in a loop: one honest attempt per file, then log it. Check /workspace/exo-failures.md first and do not repeat a listed dead end.

Deliverables (write scripts and outputs under this session folder and/or /workspace/datasets/<name>/, and keep rerun commands exact):

(a) CEMHSEY drift script (N2): per subject and day, feature-distribution shift versus day 1 (RMS/MAV per channel plus a covariate-shift metric such as MMD or a domain-classifier AUC), plus a plain table of day-to-day shift.

(b) ULTRA-MoCap onset script (N1/N7): EMG onset versus measured elbow-angle onset per trial. Report the latency distribution (median, IQR, percentiles, n) and compare it against the 68.67 ms row-12 gate, clearly labeled as an estimate. Do not change the gate or any other protected repo value.

(c) A short REPORT.md in this session folder with the numbers, scripts and exact rerun commands. Every number comes from code you ran, citing the script and output file; never invent numbers or sources. Label anything unsourced as ASSUMPTION and every simulated number SYNTHETIC.

Protected values (do not change): the 68.67 ms gate, proportional mode, the 30 ms hold, the 6 ms margin, the 10% miss cap, the 1.0 s / 12-SD baseline, the 2000/150 Hz defaults, and the 16x3 PLANNED_SHAPE. Do not touch PR #9 thresholds.

Security: Do not read ~/.claude.json or ~/.claude/.credentials.json. Never print, echo, or log GITHUB_TOKEN. This task should not need a push; if it somehow does, use the COMMON_RULES push pattern and still never print the token. Do not sign in, upgrade, or change the Claude subscription.

Pause rule: if this turns into a multi-round fight (blocked downloads, a broken format, or more than ~2 h of runtime), check /workspace/exo-failures.md, write BLOCKED.md (what, why, options, cost) and a DONE.txt whose first line is 'PAUSED <reason>', and stop. Tell the operator by leaving those files here.

When finished, write DONE.txt with the first line 'DONE' and the REPORT.md path, then a short summary of what was computed, what was downloaded or skipped, and any open items.
