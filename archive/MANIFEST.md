# Archive manifest: project pause bundle (2026-12-15)

This folder holds project work for the EMG-controlled assistive elbow exoskeleton (Notion: "EMG-Controlled Assistive Exoskeleton", repo bermuda-xrs/Sandevistan) that, before this bundle, lived only on the shared project machine under /workspace. Everything here was **copied**, never moved; the originals are untouched. Branch: archive/pause-2026-12-15.

Start with archive/START_HERE.md (the restart pack).

## Top-level folders

| Folder | What it is | Files | Subfolders | Size |
| --- | --- | --- | --- | --- |
| archive/claude_sessions/ | Claude Code session folders run by Engineer Bot for the project (sessions 1-26 plus COMMON_RULES.md, plus session 27, the Claude Code draft of START_HERE.md, added after the copy): task prompts, reports, opinions, outlines (e.g. 22_n1n7-outline-r3/OUTLINE_r3.md), scripts and run logs. Original: /workspace/claude_sessions/ | 1475 | 205 | 72.6 MB |
| archive/fc_check/ | Fact Checker Bot's check folders: verdict reports, independent check scripts and their outputs, one folder per check round (e.g. n1n7_decisions_r1, n1n7_outline_r3, sn5_*, s18_*). Original: /workspace/fc_check/ | 11290 | 2288 | 281.5 MB |
| archive/exo/ | Hardware Engineer and team working files for the elbow hardware: S-N5 Safety Torque Shield revisions (Rev A..Rev V), Bench C rules, daily-living package, fit-trial checks, calc scripts and outputs, Notion upload chunks. Original: /workspace/exo/ | 176 | 7 | 6.4 MB |
| archive/quarantine/ | Only README.txt and SHA256SUMS from /workspace/quarantine/2026-12-15_fc_prec_r2_downloads/. They record Charlie's 2026-12-15 quarantine decision and the sha256 of the two quarantined downloads. The downloads themselves (elbow.zip, z_tail.bin) are NOT included. | 2 | 1 | 0.0 MB |
| **total copied from the project machine** | | **12943** | | |

Plus this MANIFEST.md and START_HERE.md (the restart pack, drafted by Claude Code session 27) at the archive/ root.

### archive/claude_sessions/ contents

| Folder | Files |
| --- | --- |
| (files at top level) COMMON_RULES.md | 1 |
| 1_seed-fix/ | 2 |
| 2_real-rise-times/ | 22 |
| 3_ml-ramp-onset/ | 37 |
| 4_published-variance/ | 38 |
| 5_causal-detectors/ | 78 |
| 6_latency-budget/ | 12 |
| 7_safety-basis/ | 37 |
| 8_seedfix-prs/ | 17 |
| 9_sd-stress/ | 126 |
| 10_pr-cleanup/ | 59 |
| 11_ba15-testplan/ | 61 |
| 12_rebase-prep/ | 57 |
| 13_angle-detector-risk/ | 53 |
| 14_t10-fix/ | 158 |
| 15_pr10-fix/ | 65 |
| 16_r2-minors/ | 61 |
| 17_final-cleanup/ | 8 |
| 18_datasets-drift-onset/ | 239 |
| 19_s18-report-fixes/ | 203 |
| 20_n1n7-outline/ | 29 |
| 21_n1n7-outline-r2/ | 12 |
| 22_n1n7-outline-r3/ | 12 |
| 23_n1n7-decisions-opinion/ | 10 |
| 24_full-audit/ | 21 |
| 25_decisions-blind-opinion/ | 16 |
| 26_seren-claude-discussion/ | 31 |
| 27_pause-start-here/ | 10 |

### archive/fc_check/ contents

| Folder or file | Files |
| --- | --- |
| (files at top level: 17 check scripts/outputs) | 17 |
| benchC_rules/ | 160 |
| bias11/ | 4 |
| defk_r1/ | 20 |
| defk_r2/ | 28 |
| fittrial_revA_r1/ | 29 |
| innovator_T09/ | 9 |
| innovator_margin/ | 12 |
| n1n7_decisions_r1/ | 5 |
| n1n7_outline_r1/ | 4 |
| n1n7_outline_r2/ | 7 |
| n1n7_outline_r3/ | 7 |
| n1n7_prec_r1/ | 6 |
| n1n7_prec_r2/ | 9 |
| n2_r1/ | 13 |
| n2_r2/ | 8 |
| n2_r3/ | 6 |
| n3_r1/ | 10 |
| n3_r2/ | 9 |
| n4_r1/ | 12 |
| n4_r2/ | 11 |
| powersim_r1/ | 96 |
| pr1/ | 14 |
| pr17_r1/ | 1478 |
| pr2/ | 13 |
| pr4/ | 137 |
| pr5/ | 16 |
| s18_r1/ | 211 |
| s18_r2/ | 455 |
| sessions_r1/ | 8143 |
| sn5/ | 2 |
| sn5_dl_r1/ | 23 |
| sn5_dl_r2/ | 33 |
| sn5_revV_r1/ | 26 |
| sn5b/ | 2 |
| sn5e/ | 7 |
| sourcing_r1/ | 114 |
| sourcing_r2/ | 11 |
| steps1-2/ | 123 |

## Excluded items

Rules applied: no raw third-party dataset files (e.g. CEMHSEY data, anything under raw-data/); no file over 5 MB; no caches, virtualenvs or tmp folders; no credentials; never commit the quarantined elbow.zip or z_tail.bin. Also left out: symlinks (they point to paths on the original machine) and the .git metadata inside scratch clones of this repo (the same history is on GitHub; git would store such folders as broken links).

Sizes are decimal MB. "Files" counts files inside an excluded folder.

| Excluded path (relative to /workspace) | Reason | Files | Size MB |
| --- | --- | --- | --- |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/18_datasets-drift-onset/results/cemhsey/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.14 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.14 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| claude_sessions/19_s18-report-fixes/results/cemhsey_force201/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/scratch/author_run/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/scratch/feat/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r1/scratch/feat/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r1/scratch/feat/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r1/scratch/feat/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r1/scratch/feat/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r1/scratch/feat/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r1/scratch/feat/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat_trial2/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat_trial2/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat_trial2/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r1/scratch/feat_trial2/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r1/scratch/feat_trial2/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r1/scratch/feat_trial2/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r1/scratch/feat_trial2/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r1/scratch/feat_trial2/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat_trial2/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r1/scratch/feat_trial2/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r1/scratch/feat_trial2/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r1/scratch/feat_trial2/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r1/scratch/trial2/S1_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 39.12 |
| fc_check/s18_r1/scratch/trial2/S1_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 43.27 |
| fc_check/s18_r1/scratch/trial2/S1_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 45.73 |
| fc_check/s18_r1/scratch/trial2/S2_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 41.14 |
| fc_check/s18_r1/scratch/trial2/S2_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 44.72 |
| fc_check/s18_r1/scratch/trial2/S2_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 46.59 |
| fc_check/s18_r1/scratch/trial2/S3_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 45.53 |
| fc_check/s18_r1/scratch/trial2/S3_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 48.56 |
| fc_check/s18_r1/scratch/trial2/S3_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 49.76 |
| fc_check/s18_r1/scratch/trial2/S4_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 41.09 |
| fc_check/s18_r1/scratch/trial2/S4_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 46.93 |
| fc_check/s18_r1/scratch/trial2/S4_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 49.86 |
| fc_check/s18_r1/scratch/trial2/S5_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 41.98 |
| fc_check/s18_r1/scratch/trial2/S5_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 46.70 |
| fc_check/s18_r1/scratch/trial2/S5_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 49.39 |
| fc_check/s18_r1/scratch/trial2/S6_Day1_Session1_Task1_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 41.23 |
| fc_check/s18_r1/scratch/trial2/S6_Day1_Session1_Task2_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 42.82 |
| fc_check/s18_r1/scratch/trial2/S6_Day1_Session1_Task3_Trial2.mat | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 45.89 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r1/src/results_copy/cemhsey/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.14 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.10 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.14 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.11 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.13 |
| fc_check/s18_r2/scratch/author_tree/results/cemhsey_force201/features/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.12 |
| fc_check/s18_r2/scratch/feat/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.00 |
| fc_check/s18_r2/scratch/feat/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r2/scratch/feat/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r2/scratch/feat/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S1_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S1_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S1_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S1_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S1_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S1_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S2_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S2_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S2_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S2_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S2_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S2_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S2_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S2_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S3_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S3_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session2_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session2_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day1_Session2_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S3_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S3_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S3_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S3_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S3_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S3_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S3_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S3_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S3_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S3_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S3_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S4_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S4_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S4_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.01 |
| fc_check/s18_r2/scratch/feat_len/S4_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_len/S4_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S4_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S4_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S4_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S4_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S4_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S4_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S4_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S4_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S4_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S4_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S4_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S4_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S4_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S4_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_len/S5_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.28 |
| fc_check/s18_r2/scratch/feat_len/S5_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S5_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_len/S5_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S5_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S5_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S5_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S5_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S5_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day10_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day10_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day10_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day11_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_len/S6_Day11_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.36 |
| fc_check/s18_r2/scratch/feat_len/S6_Day11_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S6_Day1_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day1_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day1_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r2/scratch/feat_len/S6_Day2_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S6_Day2_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day2_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day3_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r2/scratch/feat_len/S6_Day3_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day3_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S6_Day4_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day4_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_len/S6_Day4_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day5_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day5_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_len/S6_Day5_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day6_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day6_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day6_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day7_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day7_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_len/S6_Day7_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day8_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day8_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day8_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day9_Session1_Task1_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day9_Session1_Task2_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_len/S6_Day9_Session1_Task3_Trial1.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_trial2/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_trial2/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_trial2/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_trial2/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_trial2/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_trial2/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_trial2/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_trial2/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_trial2/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.30 |
| fc_check/s18_r2/scratch/feat_trial2/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r2/scratch/feat_trial2/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_trial2_len/S1_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_trial2_len/S1_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S1_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S2_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_trial2_len/S2_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.35 |
| fc_check/s18_r2/scratch/feat_trial2_len/S2_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S3_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_trial2_len/S3_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.33 |
| fc_check/s18_r2/scratch/feat_trial2_len/S3_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S4_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S4_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.37 |
| fc_check/s18_r2/scratch/feat_trial2_len/S4_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.34 |
| fc_check/s18_r2/scratch/feat_trial2_len/S5_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_trial2_len/S5_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_trial2_len/S5_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/s18_r2/scratch/feat_trial2_len/S6_Day1_Session1_Task1_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.31 |
| fc_check/s18_r2/scratch/feat_trial2_len/S6_Day1_Session1_Task2_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.29 |
| fc_check/s18_r2/scratch/feat_trial2_len/S6_Day1_Session1_Task3_Trial2.npz | CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 1 | 0.32 |
| fc_check/.venv_n2/ | Python virtualenv (reinstallable) | 6004 | 235.26 |
| fc_check/.venv_ruff/ | Python virtualenv (reinstallable) | 451 | 29.98 |
| fc_check/n1n7_outline_r1/.venv_fc/ | Python virtualenv (reinstallable) | 7132 | 263.32 |
| fc_check/pr17_r1/venv312/ | Python virtualenv (reinstallable) | 3399 | 202.74 |
| fc_check/sessions_r1/src_PR67/venv312/ | Python virtualenv (reinstallable) | 3098 | 198.73 |
| claude_sessions/6_latency-budget/src_cache/ | cache of downloaded third-party source papers/pages (src_cache) | 36 | 56.71 |
| claude_sessions/8_seedfix-prs/src_cache/ | cache of downloaded third-party source papers/pages (src_cache) | 6 | 0.40 |
| fc_check/sessions_r1/src_S6_v2/author/src_cache/ | cache of downloaded third-party source papers/pages (src_cache) | 36 | 56.71 |
| fc_check/n2_r1/cites/nsf.pdf | file over 5 MB | 1 | 6.05 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc10_snr15.npz | file over 5 MB | 1 | 21.19 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc10_snr3.npz | file over 5 MB | 1 | 14.72 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc10_snr5.npz | file over 5 MB | 1 | 18.40 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc150_snr15.npz | file over 5 MB | 1 | 23.75 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc150_snr3.npz | file over 5 MB | 1 | 15.31 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/fc150_snr5.npz | file over 5 MB | 1 | 19.92 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/repo40_snr15.npz | file over 5 MB | 1 | 68.89 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/repo40_snr3.npz | file over 5 MB | 1 | 46.70 |
| fc_check/sessions_r1/src_S5/rerun/run/trials/repo40_snr5.npz | file over 5 MB | 1 | 59.44 |
| fc_check/sourcing_r1/fc/s/thesis.pdf | file over 5 MB | 1 | 10.16 |
| fc_check/sourcing_r1/src/src/mao.pdf | file over 5 MB | 1 | 8.88 |
| fc_check/steps1-2/fc_r1/raw/arxiv_3dc.pdf | file over 5 MB | 1 | 5.48 |
| fc_check/powersim_r1/tree/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/pr17_r1/wt_base/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/pr17_r1/wt_head/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim/main_plus_10/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim/main_plus_all/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim_r2/all6/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim_r2/all6rev/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim_r2/all7/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/merge_sim_r2/wt/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/s1/tree/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR10/base_504c035/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR10/main_afafe8b/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR10_r2/head_90493dc/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR10_r2/main_afafe8b/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR10_r2/r1_46f8b52/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r2/merge/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r3/merge/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r3/merge14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r3/merge_rev/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r3/runs/author/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR14_r3/runs/pytest/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/merge_pr14_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/merge_pr15_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/wt_head/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/wt_main/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/wt_old504/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15/wt_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/merge_pr14_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/merge_pr15_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/wt_head/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/wt_main/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/wt_old504/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/wt_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR15_r2/wt_r1/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/head/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr14_pr15_pr16/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr14_pr16_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr15_pr14_pr16/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr15_pr16_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr16_pr14_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16/wt/m_pr16_pr15_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/head/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr14_pr15_pr16/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr14_pr16_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr15_pr14_pr16/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr15_pr16_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr16_pr14_pr15/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR16_r2_wt/m_pr16_pr15_pr14/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR67/wt_combined/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR67/wt_de14849/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR67/wt_origin_main/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR67/wt_pr6/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR67/wt_pr7/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8/wt_base/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8/wt_old504/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8/wt_pr8/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8_r2/wt_old504/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8_r2/wt_r1/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8_r2/wt_r2/.git | git worktree pointer file (.git file) | 1 | 0.00 |
| claude_sessions/12_rebase-prep/mergetest/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 219 | 0.16 |
| claude_sessions/14_t10-fix/fc_rerun/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 463 | 1.02 |
| claude_sessions/15_pr10-fix/merge_scratch/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 533 | 1.18 |
| claude_sessions/18_datasets-drift-onset/repo-main/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 28 | 0.60 |
| fc_check/pr17_r1/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 43 | 0.72 |
| fc_check/pr17_r1/scratch_check/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 113 | 0.52 |
| fc_check/sessions_r1/merge_sim/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 575 | 1.17 |
| fc_check/sessions_r1/merge_sim_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 2653 | 1.87 |
| fc_check/sessions_r1/src_PR10/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 484 | 1.08 |
| fc_check/sessions_r1/src_PR10_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 107 | 0.49 |
| fc_check/sessions_r1/src_PR11/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 472 | 1.08 |
| fc_check/sessions_r1/src_PR12/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 471 | 1.01 |
| fc_check/sessions_r1/src_PR13/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 49 | 0.43 |
| fc_check/sessions_r1/src_PR13_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 31 | 0.45 |
| fc_check/sessions_r1/src_PR14/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 31 | 0.44 |
| fc_check/sessions_r1/src_PR14_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 74 | 0.85 |
| fc_check/sessions_r1/src_PR14_r3/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 81 | 0.62 |
| fc_check/sessions_r1/src_PR15/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 80 | 0.56 |
| fc_check/sessions_r1/src_PR15_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 87 | 0.63 |
| fc_check/sessions_r1/src_PR16/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 654 | 1.49 |
| fc_check/sessions_r1/src_PR16_r2/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 694 | 1.72 |
| fc_check/sessions_r1/src_PR67/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 500 | 0.99 |
| fc_check/sessions_r1/src_PR8_r2/repo/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 49 | 0.46 |
| fc_check/sessions_r1/src_PR9/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 41 | 0.27 |
| fc_check/sessions_r1/src_PR9_r2/.git/ | nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 31 | 0.45 |
| quarantine/2026-12-15_fc_prec_r2_downloads/elbow.zip | quarantined third-party download; never commit (Charlie's decision 2026-12-15) | 1 | 139.47 |
| quarantine/2026-12-15_fc_prec_r2_downloads/z_tail.bin | quarantined third-party download; never commit (Charlie's decision 2026-12-15) | 1 | 4.00 |
| claude_sessions/9_sd-stress/raw-data/ | raw-data/ folder (raw third-party/raw simulation data exclusion) | 40 | 82.06 |
| claude_sessions/16_r2-minors/fc_reruns/src_PR10/head/ | directory symlink -> /workspace/sv-r2minors | 0 | 0.00 |
| claude_sessions/16_r2-minors/fc_reruns/src_PR10/main/ | directory symlink -> /workspace/main_ref | 0 | 0.00 |
| claude_sessions/16_r2-minors/fc_reruns/src_PR10/repo/ | directory symlink -> /workspace/sv-r2minors | 0 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/docs/ | directory symlink -> /workspace/fc_check/pr17_r1/scratch_author/docs | 0 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/results/ | directory symlink -> /workspace/fc_check/pr17_r1/scratch_author/results | 0 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/angle_detector_risk.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/angle_detector_risk.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/ba15_numcheck.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/ba15_numcheck.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/bias_guard_band.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/bias_guard_band.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/dataset_rates_check.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/dataset_rates_check.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/final_cleanup_mutants.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/final_cleanup_mutants.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/final_cleanup_t10_probes.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/final_cleanup_t10_probes.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/ml_ramp_onset.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/ml_ramp_onset.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/ml_ramp_row12_checks.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/ml_ramp_row12_checks.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/ml_ramp_row12_sim.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/ml_ramp_row12_sim.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/mutate_synthetic_source.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/mutate_synthetic_source.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/refine_wait_sd.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/refine_wait_sd.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/row12_power_sim.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/row12_power_sim.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/synthetic_source_spread.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/synthetic_source_spread.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr17_r1/scratch_author_mut/scripts/t10_protocol.py | symlink -> /workspace/fc_check/pr17_r1/scratch_author/scripts/t10_protocol.py (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/c150_big_base.json | symlink -> ../../raw/c150_big_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/c150_seeds_base.json | symlink -> ../../raw/c150_seeds_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/fc40_base.json | symlink -> ../../raw/fc40_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/shortburst_base.json | symlink -> ../../raw/shortburst_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/smooth_base.json | symlink -> ../../raw/smooth_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/study_base.json | symlink -> ../../raw/study_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r2/raw/testgrid_base.json | symlink -> ../../raw/testgrid_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/c150_big_base.json | symlink -> ../../raw/c150_big_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/c150_seeds_base.json | symlink -> ../../raw/c150_seeds_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/fc40_base.json | symlink -> ../../raw/fc40_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/shortburst_base.json | symlink -> ../../raw/shortburst_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/smooth_base.json | symlink -> ../../raw/smooth_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/study_base.json | symlink -> ../../raw/study_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/pr4/r3/raw/testgrid_base.json | symlink -> ../../raw/testgrid_base.json (symlinks not archived) | 1 | 0.00 |
| fc_check/sessions_r1/src_PR8/venv312/ | directory symlink -> ../src_PR67/venv312 | 0 | 0.00 |
| fc_check/sessions_r1/src_S5/rerun/rep/artefact/ | directory symlink -> /workspace/fc_check/sessions_r1/src_S5/rerun/run/artefact | 0 | 0.00 |
| fc_check/sessions_r1/src_S5/rerun/rep/noise | symlink -> /workspace/claude_sessions/5_causal-detectors/out/noise (symlinks not archived) | 1 | 0.00 |
| fc_check/sessions_r1/src_S5/rerun/rep/trials/ | directory symlink -> /workspace/fc_check/sessions_r1/src_S5/rerun/run/trials | 0 | 0.00 |
| fc_check/n1n7_decisions_r1/tmp_cli/ | tmp folder | 6 | 0.19 |

### Exclusion summary

| Reason | Entries | Files | Size MB |
| --- | --- | --- | --- |
| CEMHSEY per-trial data derived from the third-party CEMHSEY dataset | 2214 | 2214 | 1223.1 |
| Python virtualenv (reinstallable) | 5 | 20084 | 930.0 |
| cache of downloaded third-party source papers/pages (src_cache) | 3 | 78 | 113.8 |
| file over 5 MB | 13 | 13 | 318.9 |
| git worktree pointer file (.git file) | 59 | 59 | 0.0 |
| nested .git metadata of a scratch repo clone / worktree (not project output; would be stored as a broken gitlink) | 25 | 8563 | 20.3 |
| quarantined third-party download; never commit (Charlie's decision 2026-12-15) | 2 | 2 | 143.5 |
| raw-data/ folder (raw third-party/raw simulation data exclusion) | 1 | 40 | 82.1 |
| symlink (file or directory) | 37 | 29 | 0.0 |
| tmp folder | 1 | 6 | 0.2 |

Notes:
- CEMHSEY: per-trial .npz feature files and .mat trial files derived from the third-party CEMHSEY dataset were excluded, including copies under cemhsey/ folders and the feat*/ and trial2/ scratch folders. Summary outputs computed from them (csv, json, txt, md reports) were kept.
- claude_sessions/9_sd-stress/raw-data/ holds synthetic simulation arrays (raw_*.npz), not third-party data, but it was excluded because the rule excludes anything under raw-data/.
- Folders named raw/ that hold the team's own simulation outputs or downloaded web pages/papers under 5 MB were kept; they are not raw-data/ folders.
- Secret scan: rg was run over the sources for "token", "api_key", "sk-", "ghp_" and "password" (736 matching lines). Every hit was checked: they are words such as "numeric token", "task-agnostic", model usage counters (input_tokens), paper titles, or instructions that mention the GITHUB_TOKEN variable name. The literal value of GITHUB_TOKEN appears in 0 files. No credential, .env or auth files were found, so nothing was dropped for secrets.

## Source integrity

sha256 of every file in the source folders was recorded before copying (/workspace/archive_work/hashes/, kept on the project machine). Each copied file was compared with its source by sha256 after copying.
- CI note: the repo CI runs `ruff check .` over the whole tree, and the archived scripts raised 37,720 lint errors, so CI failed on the first push. pyproject.toml on this branch adds `extend-exclude = ["archive"]` so lint skips the frozen copies. No archived file was changed. The test suite (pytest) only looks in tests/.

## Additions 2026-12-16: leftover folders

Added on branch archive/leftovers-2026-12-16, after Charlie asked on 2026-12-16 to archive the remaining project folders. Everything copied was copied, never moved; the originals are untouched.

| Added | What it is | Files | Size |
| --- | --- | --- | --- |
| archive/inn/ | Copy of /workspace/inn/: margin Rev O scripts and outputs (margin_revO*.py/.json/.txt, t09_margin.py) and the n2/, n3/, n4/ calculation scripts, outputs and reports (n4_report*.md). | 30 | 213,869 bytes (0.21 MB) |
| archive/datasets_MANIFEST.md | Link-only record of the third-party datasets in /workspace/datasets/: name, official source link, license as stated, file count and size. The raw data itself is NOT in the repo; location: TBD by Charlie. | 1 | |
| archive/datasets_ours/ | The files the team itself wrote inside /workspace/datasets/, copied with the folder structure kept: helper scripts, SOURCE/DOWNLOAD_LOG notes, download logs, subset lists, zip listings and response headers. Third-party raw files and downloads are not included. Details and uncertain files: archive/datasets_MANIFEST.md. | 58 | 221,426 bytes (0.22 MB) |

- archive/inn/ exclusions: none. The folder had no venvs, caches, .git folders, symlinks or files over 5 MB. All 30 copied files are byte-identical to the originals (sha256 compared).
- Secret scan of /workspace/inn: rg for "token", "api_key", "sk-", "ghp_" and "password" found 0 matching lines, so nothing was dropped.
- archive/datasets_ours/: two team download header files (lucchetti/paper/paper.html.hdr, lucchetti/paper/table2.html.hdr) were left out because they contain set-cookie values. No file over 5 MB.
- /workspace/datasets/: no third-party raw file was committed (public repo). No per-file sha256 list was committed (Charlie, 2026-12-16).
- Lint: pyproject.toml already has extend-exclude = ["archive"], so the new files under archive/ are not linted.

## Additions 2026-12-16: final notes

Added on branch archive/final-notes, after Charlie said on 2026-12-16 to add these two notes. Both were copied, never moved; the originals are untouched and each copy is byte-identical to its original (cmp).

| Added | What it is | Files | Size |
| --- | --- | --- | --- |
| archive/sourcing_constraints/REPORT.md | Team-written sourcing report for 5 design constraints (2026-12-03), with the second-pass addendum and Rev 3 FC round-2 minor fixes. Original: /workspace/sourcing_constraints/REPORT.md | 1 | 1,814 bytes |
| archive/exo-failures.md | Team-written export of the Notion failures, mistakes and dead ends page (2026-11-23 02:25 KST). Stale: its newest entry is 2026-11-22, while the Notion failures page has entries up to 2026-12-10 [ERR F28]. Original: /workspace/exo-failures.md | 1 | 14,456 bytes |

- Secret scan of both files: checked for API keys, tokens, secret-like strings (ghp_, github_pat_, sk-, AKIA, AIza, xox, private-key headers), cookies, passwords, email addresses and phone numbers. Nothing found. The only names are Charlie and the team bots, as elsewhere in the archive.
- Only REPORT.md was copied from /workspace/sourcing_constraints/; its src/ folder of downloaded sources and calc_output.txt were not added.
- Lint: pyproject.toml already has extend-exclude = ["archive"], so the new files under archive/ are not linted.
