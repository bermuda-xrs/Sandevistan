Session 24: FULL, ADVERSARIAL, STRICTLY READ-ONLY AUDIT of the Sandevistan project (EMG-controlled assistive elbow exoskeleton; the N1/N7 EMG-lead study outline, its code, its fact checks and the project manager's summaries to the owner, Charlie).

BACKGROUND. The owner (Charlie, a high-school student) found that the project manager (Seren) blended two Stage 1 options in her Dec 10 summary (she called "n>=22" option (ii); in OUTLINE_r3.md option (ii) is a futility stop after session 1 plus the protected 16x3 gate, and n>=22 is option (iii)). He is worried other mistakes exist. Your job is to find every one, across all material, without rubber-stamping anything (not the outline, not Fact Checker, not earlier Claude sessions, not Seren).

HARD RULES. READ-ONLY: only read files (Read, Grep, Glob). Do not write, edit or create any file, run commands, use git, download, or browse the web. Do not read credential or token files. Put your full answer in your final response (it is saved verbatim). Anything you compute mentally: mark it "approx (mental)" and prefer numbers already in files. Files over ~2000 lines (notably notion_snapshot/progress_log.md, ~500 KB): read in chunks with offset/limit; use Grep for specific numbers. Do not skip a file group; if you cannot finish a group, say exactly what you did not read.

WHAT TO AUDIT (cross-check them against each other):
A. Notion snapshots (read-only copies, fetched 2026-12-13): /workspace/claude_sessions/24_full-audit/notion_snapshot/ -> project_page.md, progress_log.md, decision_log.md, failures_dead_ends.md, charlie_todo_guide.md, and seren_dms.md (Seren's Dec 10 05:27 KST DM "t428s1386" and Dec 13 00:30 KST DM "t429s1392", verbatim).
B. Outline r3 + opinions: /workspace/claude_sessions/22_n1n7-outline-r3/ (OUTLINE_r3.md, OPINION_r3.md, CHANGES.md, scripts/r3_check.py, results/r3_out.txt), /workspace/claude_sessions/23_n1n7-decisions-opinion/ (OPINION.md, PROMPT.md), plus earlier revisions in /workspace/claude_sessions/20_n1n7-outline/ and /workspace/claude_sessions/21_n1n7-outline-r2/.
C. Fact Checker reports: /workspace/fc_check/n1n7_outline_r1, n1n7_outline_r2, n1n7_outline_r3, n1n7_prec_r1, n1n7_prec_r2 (verdict .md, fc_out.txt, check scripts, SHA256SUMS.txt, room_post.md).
D. Researchy precedents: /workspace/n1n7_precedents/ (README.md, REV2_corrections.md, pubmed_abstracts.txt).
E. Code, scripts and docs (the exact file list is at the bottom). Main trees: /workspace/main_ref (reference snapshot of main: src/emg_onset_lead/{stats,latency,detect,harness,sources,cli}.py, scripts/, docs/, tests/, research/causal_detectors), /workspace/sv-followups, /workspace/sv_main, /workspace/sv_pr2, /workspace/sandevistan-pr2, /workspace/sandevistan-bias, /workspace/sandevistan-emgfix, /workspace/emg-onset-lead, /workspace/emg_lead_check.py, /workspace/sandevistan-audit-2026-11-14.md, /workspace/sandevistan-round1-fixes.md, and the exo-*.md notes (/workspace/exo-failures.md etc.), /workspace/emg-exo/research_notes.

WHAT TO REPORT. EVERY discrepancy, error, contradiction, stale number, blended option, misquoted statistic, unit error, missing decision, unverified claim treated as verified, scope drift, and anything where a summary (Seren's DMs, Notion logs, project page, to-do guide) says something different from the primary source (outline, code, FC report, precedent file). Specifically check at least:
1. Seren's Dec 10 DM and Dec 13 DM, claim by claim, against OUTLINE_r3.md, OPINION_r3.md, FC r3 verdict, code (stats.py, latency.py, detect.py) and OPINION.md (session 23). Include numbers (68.67 ms, 98.67/126.91, 0.81/0.65, 0.836, 0.40, n 22/29/30, 21 vs 22, H2 n=32/40, 36-40), option labels (i)/(ii)/(iii), what "Stage 1"/"Stage 2" are, decision numbering, and the licences (Suguru55, Zenodo 11209324, 7946782).
2. Session 23 OPINION.md claims against the files it cites (latency.py proportional controller and 50 ms window, stats.py min_days:3 / shape_ok exact 16x3 counts / 10% miss cap, outline sections, FC rows). Which of its claims are right, wrong or unverified mental math.
3. Outline r1->r2->r3 consistency: numbers that changed between revisions but are stale somewhere, labels (Def A/Def B, "r2 order" heading), power/FP values vs results/r3_out.txt and the scripts, and FC's reproduced numbers vs the author's.
4. Notion logs vs primary sources: dates, who said what, versions/status, decision-log entries vs outline decisions, entries in failures_dead_ends.md that conflict with proposals, rules (project_page.md) that the outline or DMs violate, to-do guide items that changed or became stale, "verified" labels on unverified claims.
5. Code vs docs: constants and defaults in src/ (gate thresholds, 68.67 ms, shape, min_days, seeds, simulation params) vs README/PLAN/docs/tests; differences between main_ref, sv-followups and the other trees; doc numbers vs script outputs; test assertions that do not test what their name claims.
6. Precedents (Researchy + FC prec r1/r2): quoted statistics, dataset licences, citations, REV2_corrections vs the original claims, FC verdict vs the evidence files.
7. Scope drift against the rules in project_page.md / the failures log (torque work, ULTRA-MoCap figshare retries, side-detail rounds, etc.).

OUTPUT FORMAT (Markdown). Number every finding F1, F2, ... For each: 
- Severity: Critical / Major / Minor (Critical = a wrong number or claim that could change a decision or the go/no-go; Major = misleading or contradictory with real consequences; Minor = labels, wording, stale text).
- Type: FACTUAL DISCREPANCY (two sources provably disagree, quote both) or JUDGMENT CALL (a disagreement of opinion or risk you think the owner should know about).
- Exact file path(s) and section/line numbers for BOTH sides, with the quoted text/values from each side.
- Why it matters (one sentence) and the suggested correction.
- Confidence (high/medium/low) and whether it is "checked in file" or "approx (mental)".
Structure: first a short list of "Things I verified as consistent" (so we know what was covered), then FACTUAL DISCREPANCIES by severity, then JUDGMENT CALLS by severity, then a coverage statement listing every file group you fully read, partially read, or did not read. Do not pad; do not drop minor findings; do not stop at the first few. Be exhaustive.

EXACT FILE INVENTORY (every file below was SHA-256 hashed before this run; paths are relative to /workspace):
claude_sessions/20_n1n7-outline/A_outline/CORRECTIONS.md
claude_sessions/20_n1n7-outline/A_outline/DONE.txt
claude_sessions/20_n1n7-outline/A_outline/DONE_r1.txt
claude_sessions/20_n1n7-outline/A_outline/OUTLINE.md
claude_sessions/20_n1n7-outline/A_outline/OUTLINE_r1.md
claude_sessions/20_n1n7-outline/A_outline/SESSION_ID
claude_sessions/20_n1n7-outline/A_outline/TASK.md
claude_sessions/20_n1n7-outline/A_outline/claude1.err
claude_sessions/20_n1n7-outline/A_outline/claude1.json
claude_sessions/20_n1n7-outline/A_outline/claude1.pid
claude_sessions/20_n1n7-outline/A_outline/claude2.err
claude_sessions/20_n1n7-outline/A_outline/claude2.json
claude_sessions/20_n1n7-outline/A_outline/launch_time.txt
claude_sessions/20_n1n7-outline/B_opinion/COMPARISON.md
claude_sessions/20_n1n7-outline/B_opinion/DONE.txt
claude_sessions/20_n1n7-outline/B_opinion/DONE_part1.txt
claude_sessions/20_n1n7-outline/B_opinion/OPINION.md
claude_sessions/20_n1n7-outline/B_opinion/SESSION_ID
claude_sessions/20_n1n7-outline/B_opinion/TASK.md
claude_sessions/20_n1n7-outline/B_opinion/claude1.err
claude_sessions/20_n1n7-outline/B_opinion/claude1.json
claude_sessions/20_n1n7-outline/B_opinion/claude1.pid
claude_sessions/20_n1n7-outline/B_opinion/claude2.err
claude_sessions/20_n1n7-outline/B_opinion/claude2.json
claude_sessions/20_n1n7-outline/B_opinion/launch_time.txt
claude_sessions/20_n1n7-outline/run_r2.finished
claude_sessions/20_n1n7-outline/run_r2.log
claude_sessions/20_n1n7-outline/run_r2.pid
claude_sessions/20_n1n7-outline/run_r2.sh
claude_sessions/21_n1n7-outline-r2/A_outline/OUTLINE_r2.md
claude_sessions/21_n1n7-outline-r2/B_opinion/OPINION_r2.md
claude_sessions/21_n1n7-outline-r2/CHANGES.md
claude_sessions/21_n1n7-outline-r2/DONE.txt
claude_sessions/21_n1n7-outline-r2/SESSION_ID
claude_sessions/21_n1n7-outline-r2/TASK.md
claude_sessions/21_n1n7-outline-r2/claude1.err
claude_sessions/21_n1n7-outline-r2/claude1.json
claude_sessions/21_n1n7-outline-r2/claude1.pid
claude_sessions/21_n1n7-outline-r2/launch_time.txt
claude_sessions/21_n1n7-outline-r2/results/r2_out.txt
claude_sessions/21_n1n7-outline-r2/scripts/r2_check.py
claude_sessions/22_n1n7-outline-r3/CHANGES.md
claude_sessions/22_n1n7-outline-r3/DONE.txt
claude_sessions/22_n1n7-outline-r3/OPINION_r3.md
claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md
claude_sessions/22_n1n7-outline-r3/SESSION_ID
claude_sessions/22_n1n7-outline-r3/TASK.md
claude_sessions/22_n1n7-outline-r3/claude1.err
claude_sessions/22_n1n7-outline-r3/claude1.json
claude_sessions/22_n1n7-outline-r3/claude1.pid
claude_sessions/22_n1n7-outline-r3/launch_time.txt
claude_sessions/22_n1n7-outline-r3/results/r3_out.txt
claude_sessions/22_n1n7-outline-r3/scripts/r3_check.py
claude_sessions/23_n1n7-decisions-opinion/DONE.txt
claude_sessions/23_n1n7-decisions-opinion/OPINION.md
claude_sessions/23_n1n7-decisions-opinion/PROMPT.md
claude_sessions/23_n1n7-decisions-opinion/claude1.err
claude_sessions/23_n1n7-decisions-opinion/claude1.exit
claude_sessions/23_n1n7-decisions-opinion/claude1.json
claude_sessions/23_n1n7-decisions-opinion/inputs_after.sha256
claude_sessions/23_n1n7-decisions-opinion/inputs_before.sha256
claude_sessions/23_n1n7-decisions-opinion/launch.sh
claude_sessions/23_n1n7-decisions-opinion/launch_time.txt
claude_sessions/24_full-audit/notion_snapshot/charlie_todo_guide.md
claude_sessions/24_full-audit/notion_snapshot/decision_log.md
claude_sessions/24_full-audit/notion_snapshot/failures_dead_ends.md
claude_sessions/24_full-audit/notion_snapshot/progress_log.md
claude_sessions/24_full-audit/notion_snapshot/project_page.md
claude_sessions/24_full-audit/notion_snapshot/seren_dms.md
emg-exo/research_notes/Commercial sEMG kinematics datasets/iso_13482_clause1.md
emg-exo/research_notes/Commercial sEMG kinematics datasets/named_datasets_license_audit.md
emg-exo/research_notes/Commercial sEMG kinematics datasets/osf_mendeley_dryad_ieee_github.md
emg-exo/research_notes/Commercial sEMG kinematics datasets/physionet_zenodo_figshare.md
emg-onset-lead/.github/workflows/ci.yml
emg-onset-lead/.gitignore
emg-onset-lead/PLAN.md
emg-onset-lead/README.md
emg-onset-lead/pyproject.toml
emg-onset-lead/src/emg_onset_lead/__init__.py
emg-onset-lead/src/emg_onset_lead/__main__.py
emg-onset-lead/src/emg_onset_lead/cli.py
emg-onset-lead/src/emg_onset_lead/detect.py
emg-onset-lead/src/emg_onset_lead/harness.py
emg-onset-lead/src/emg_onset_lead/latency.py
emg-onset-lead/src/emg_onset_lead/sources.py
emg-onset-lead/src/emg_onset_lead/stats.py
emg-onset-lead/tests/test_harness.py
emg_lead_check.py
exo-content-only.md
exo-decision-log.md
exo-failures-final.md
exo-failures-notion.md
exo-failures.2026-11-19.bak.md
exo-failures.md
exo-goal.md
exo-next.md
exo-open-questions-cleaned.md
exo-open-questions.md
exo-progress-log-final.md
exo-progress-log.md
exo-rules.md
exo-versions.md
exo-who.md
fc_check/n1n7_outline_r1/N1N7_outline_r1_verdict.md
fc_check/n1n7_outline_r1/fc_out.txt
fc_check/n1n7_outline_r1/fc_outline_check.py
fc_check/n1n7_outline_r1/room_post.md
fc_check/n1n7_outline_r2/N1N7_outline_r2_verdict.md
fc_check/n1n7_outline_r2/SHA256SUMS.txt
fc_check/n1n7_outline_r2/fc_out.txt
fc_check/n1n7_outline_r2/fc_outline_r2_check.py
fc_check/n1n7_outline_r2/room_post.md
fc_check/n1n7_outline_r2/scratch_author/r2_check.py
fc_check/n1n7_outline_r2/scratch_author/r2_out_rerun.txt
fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md
fc_check/n1n7_outline_r3/SHA256SUMS.txt
fc_check/n1n7_outline_r3/fc_out.txt
fc_check/n1n7_outline_r3/fc_outline_r3_check.py
fc_check/n1n7_outline_r3/room_post.md
fc_check/n1n7_outline_r3/scratch_author/r3_check.py
fc_check/n1n7_outline_r3/scratch_author/r3_out_rerun.txt
fc_check/n1n7_prec_r1/N1N7_precedents_r1_verdict.md
fc_check/n1n7_prec_r1/SHA256SUMS.txt
fc_check/n1n7_prec_r1/fc_n1n7_prec_check.py
fc_check/n1n7_prec_r1/fc_out.txt
fc_check/n1n7_prec_r1/myo.xml
fc_check/n1n7_prec_r1/room_post.md
fc_check/n1n7_prec_r2/N1N7_precedents_r2_verdict.md
fc_check/n1n7_prec_r2/SHA256SUMS.txt
fc_check/n1n7_prec_r2/elbow.zip
fc_check/n1n7_prec_r2/fc_n1n7_prec_r2_check.py
fc_check/n1n7_prec_r2/fc_out.txt
fc_check/n1n7_prec_r2/myo.xml
fc_check/n1n7_prec_r2/room_post.md
fc_check/n1n7_prec_r2/z_tail.bin
fc_check/n1n7_prec_r2/zenodo_11209324_api.json
fc_check/n1n7_prec_r2/zenodo_11209324_readme.md
fc_check/n1n7_prec_r2/zenodo_7946782_api.json
main_ref/.github/workflows/ci.yml
main_ref/.gitignore
main_ref/PLAN.md
main_ref/README.md
main_ref/docs/ba15-testplan.md
main_ref/docs/ba15_numbers.json
main_ref/docs/ml-ramp-onset-results.md
main_ref/docs/row12_power_sim.md
main_ref/docs/t10-assist-arrived.md
main_ref/docs/t10/t10_criterion.json
main_ref/docs/t10/t10_criterion.md
main_ref/docs/t10/t10_protocol.json
main_ref/docs/t10/t10_protocol.md
main_ref/pyproject.toml
main_ref/research/causal_detectors/README.md
main_ref/research/causal_detectors/detectors.py
main_ref/research/causal_detectors/results/digest.md
main_ref/research/causal_detectors/results/equiv.txt
main_ref/research/causal_detectors/results/report.json
main_ref/research/causal_detectors/results/tables.md
main_ref/research/causal_detectors/run_sim.py
main_ref/research/causal_detectors/test_detectors.py
main_ref/scripts/ba15_numcheck.py
main_ref/scripts/ba15_testplan.template.md
main_ref/scripts/bias_guard_band.py
main_ref/scripts/dataset_rates_check.py
main_ref/scripts/ml_ramp_onset.py
main_ref/scripts/ml_ramp_row12_checks.py
main_ref/scripts/ml_ramp_row12_sim.py
main_ref/scripts/mutate_synthetic_source.py
main_ref/scripts/refine_wait_sd.py
main_ref/scripts/row12_power_sim.py
main_ref/scripts/synthetic_source_spread.py
main_ref/scripts/t10_protocol.py
main_ref/src/emg_onset_lead/__init__.py
main_ref/src/emg_onset_lead/__main__.py
main_ref/src/emg_onset_lead/cli.py
main_ref/src/emg_onset_lead/detect.py
main_ref/src/emg_onset_lead/harness.py
main_ref/src/emg_onset_lead/latency.py
main_ref/src/emg_onset_lead/sources.py
main_ref/src/emg_onset_lead/stats.py
main_ref/tests/fc_synthetic.py
main_ref/tests/test_ba15_numcheck.py
main_ref/tests/test_cleanup.py
main_ref/tests/test_dataset_rates.py
main_ref/tests/test_emg_grid.py
main_ref/tests/test_emg_onset.py
main_ref/tests/test_emg_short_burst.py
main_ref/tests/test_harness.py
main_ref/tests/test_imu_out_of_family.py
main_ref/tests/test_ml_ramp_onset.py
main_ref/tests/test_row12_power_sim_seeds.py
main_ref/tests/test_synthetic_source_seeds.py
main_ref/tests/test_t10_guard.py
n1n7_precedents/README.md
n1n7_precedents/REV2_corrections.md
n1n7_precedents/pubmed_abstracts.txt
sandevistan-audit-2026-11-14.md
sandevistan-bias/.git
sandevistan-bias/.github/workflows/ci.yml
sandevistan-bias/.gitignore
sandevistan-bias/PLAN.md
sandevistan-bias/README.md
sandevistan-bias/pyproject.toml
sandevistan-bias/scripts/bias_split.py
sandevistan-bias/src/emg_onset_lead/__init__.py
sandevistan-bias/src/emg_onset_lead/__main__.py
sandevistan-bias/src/emg_onset_lead/cli.py
sandevistan-bias/src/emg_onset_lead/detect.py
sandevistan-bias/src/emg_onset_lead/harness.py
sandevistan-bias/src/emg_onset_lead/latency.py
sandevistan-bias/src/emg_onset_lead/sources.py
sandevistan-bias/src/emg_onset_lead/stats.py
sandevistan-bias/tests/test_harness.py
sandevistan-emgfix/.claude/settings.local.json
sandevistan-emgfix/.git
sandevistan-emgfix/.github/workflows/ci.yml
sandevistan-emgfix/.gitignore
sandevistan-emgfix/PLAN.md
sandevistan-emgfix/README.md
sandevistan-emgfix/pyproject.toml
sandevistan-emgfix/scripts/bias_guard_band.py
sandevistan-emgfix/src/emg_onset_lead/__init__.py
sandevistan-emgfix/src/emg_onset_lead/__main__.py
sandevistan-emgfix/src/emg_onset_lead/cli.py
sandevistan-emgfix/src/emg_onset_lead/detect.py
sandevistan-emgfix/src/emg_onset_lead/harness.py
sandevistan-emgfix/src/emg_onset_lead/latency.py
sandevistan-emgfix/src/emg_onset_lead/sources.py
sandevistan-emgfix/src/emg_onset_lead/stats.py
sandevistan-emgfix/tests/fc_synthetic.py
sandevistan-emgfix/tests/test_cleanup.py
sandevistan-emgfix/tests/test_emg_grid.py
sandevistan-emgfix/tests/test_emg_onset.py
sandevistan-emgfix/tests/test_emg_short_burst.py
sandevistan-emgfix/tests/test_harness.py
sandevistan-emgfix/tests/test_imu_out_of_family.py
sandevistan-pr2/.git
sandevistan-pr2/.github/workflows/ci.yml
sandevistan-pr2/.gitignore
sandevistan-pr2/PLAN.md
sandevistan-pr2/README.md
sandevistan-pr2/pyproject.toml
sandevistan-pr2/src/emg_onset_lead/__init__.py
sandevistan-pr2/src/emg_onset_lead/__main__.py
sandevistan-pr2/src/emg_onset_lead/cli.py
sandevistan-pr2/src/emg_onset_lead/detect.py
sandevistan-pr2/src/emg_onset_lead/harness.py
sandevistan-pr2/src/emg_onset_lead/latency.py
sandevistan-pr2/src/emg_onset_lead/sources.py
sandevistan-pr2/src/emg_onset_lead/stats.py
sandevistan-pr2/tests/test_harness.py
sandevistan-round1-fixes.md
sv-followups/.git
sv-followups/.github/workflows/ci.yml
sv-followups/.gitignore
sv-followups/PLAN.md
sv-followups/README.md
sv-followups/docs/row12_power_sim.md
sv-followups/pyproject.toml
sv-followups/scripts/bias_guard_band.py
sv-followups/scripts/mutate_synthetic_source.py
sv-followups/scripts/row12_power_sim.py
sv-followups/scripts/synthetic_source_spread.py
sv-followups/src/emg_onset_lead/__init__.py
sv-followups/src/emg_onset_lead/__main__.py
sv-followups/src/emg_onset_lead/cli.py
sv-followups/src/emg_onset_lead/detect.py
sv-followups/src/emg_onset_lead/harness.py
sv-followups/src/emg_onset_lead/latency.py
sv-followups/src/emg_onset_lead/sources.py
sv-followups/src/emg_onset_lead/stats.py
sv-followups/tests/fc_synthetic.py
sv-followups/tests/test_cleanup.py
sv-followups/tests/test_emg_grid.py
sv-followups/tests/test_emg_onset.py
sv-followups/tests/test_emg_short_burst.py
sv-followups/tests/test_harness.py
sv-followups/tests/test_imu_out_of_family.py
sv-followups/tests/test_row12_power_sim_seeds.py
sv-followups/tests/test_synthetic_source_seeds.py
sv_main/.github/workflows/ci.yml
sv_main/.gitignore
sv_main/PLAN.md
sv_main/README.md
sv_main/pyproject.toml
sv_main/src/emg_onset_lead/__init__.py
sv_main/src/emg_onset_lead/__main__.py
sv_main/src/emg_onset_lead/cli.py
sv_main/src/emg_onset_lead/detect.py
sv_main/src/emg_onset_lead/harness.py
sv_main/src/emg_onset_lead/latency.py
sv_main/src/emg_onset_lead/sources.py
sv_main/src/emg_onset_lead/stats.py
sv_main/tests/test_harness.py
sv_pr2/.github/workflows/ci.yml
sv_pr2/.gitignore
sv_pr2/PLAN.md
sv_pr2/README.md
sv_pr2/pyproject.toml
sv_pr2/src/emg_onset_lead/__init__.py
sv_pr2/src/emg_onset_lead/__main__.py
sv_pr2/src/emg_onset_lead/cli.py
sv_pr2/src/emg_onset_lead/detect.py
sv_pr2/src/emg_onset_lead/harness.py
sv_pr2/src/emg_onset_lead/latency.py
sv_pr2/src/emg_onset_lead/sources.py
sv_pr2/src/emg_onset_lead/stats.py
sv_pr2/tests/test_harness.py

Also available (read if relevant): /workspace/exo-failures.md, /workspace/emg-exo/research_notes/.
