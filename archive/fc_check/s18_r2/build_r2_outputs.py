import hashlib, os
V, M, W, U = "VERIFIED", "MISLEADING", "WRONG", "UNVERIFIABLE"
rows = [
("hdr","repo clone 3ec4ef8 clean, no PR/push; main now c3e8efe (PR #17, no emg_onset_lead file)",V,"minor","`git status` clean (0 changes); GitHub API main tip c3e8efe, 2026-12-01T17:09Z = 2026-12-02 02:09 KST (https://github.com/bermuda-xrs/Sandevistan/commits/main); PR #17 merged, closed same time",""),
("Downloads","Zenodo 15077957: 190.64 GB, 10 zips; 15070187: 139.83 GB, 10 zips, MyFunction.zip 4410 B; cc-by-4.0, open; total 330 GB",V,"minor","fresh API JSON 190.643 / 139.829 GB, license cc-by-4.0, MyFunction.zip 4410 (https://zenodo.org/records/15077957, https://zenodo.org/records/15070187)",""),
("Downloads","207 files = 9,124,564,418 B = 9.12 GB (8.50 GiB); /workspace/datasets 9,954,442,823 B = 9.95 GB (9.27 GiB); 18 Trial 2 files 0.81 GB",V,"minor","getsize: 9,124,564,418 B (8.498 GiB); 9,954,442,823 B (9.271 GiB); 18 files 810,334,037 B","")
,("Downloads","207/207 and 18/18 Trial 2 files match Zenodo CRC32+size; honest range reads, no spoofed UA",V,"minor","own fresh range reads of 6 central directories (473 entries each), `raw/crc_check_r2.tsv`: raw-data 207/207, raw-data-trial2 18/18; Trial 2 copies byte-identical to FC r1 files (cmp); `verify_trial2.py`/`httpzip.py` use default urllib UA","")
,("Downloads/status","ULTRA-MoCap: session 18 got 403 (awselb) on its attempts; nothing touched in session 19",U,"minor","session-18 requests have no independent log; r1 FC saw one 200 + one 403 (nginx). /workspace/datasets/ultra-mocap has no file newer than 2026-12-01 02:04 KST (consistent), but a network call leaves no file","")
,("Status","ULTRA-MoCap: \"blocked\"",M,"minor","Open item 1 itself says the block looks intermittent (FC: one 200, one 403). Last known state is not \"blocked\"","not accessed in session 19; access intermittent")
,("A / Open 2","10/30/50 % MVC = Tasks 1/2/3 and 7 sessions = 7 grasps per the dataset descriptor; report could not open the article",V,"minor","article opened here (HTTP 200): \"10% MVC, 30% MVC, and 50% MVC, which corresponded to Task 1, Task 2, and Task 3\"; \"7 sessions (grasps)\" (https://www.nature.com/articles/s41597-025-05733-y). Open item 2 is now closable","")
,("A","force trace placed with rate = len/duration; the documented force rate is not cited",M,"minor","descriptor Methods: \"Force data was sampled at 200 Hz\". Report never cites it; its fixed-rate sensitivity run uses 201 Hz, not 200 Hz (effect ~0.002 ln, immaterial). Median len/duration 201.00 is a file-length artefact","documented 200 Hz")
,("A","force length: 196 files median 201.00 Hz [200.34-201.40]; 10 files 6052-6660 samples, up to 221.78 Hz; S5 D1 T3 plateau 8.68-18.33 s (rule) vs 9.57-20.23 s (201 Hz); r 0.869 vs 0.926; S4 D1 T3 6304, S5 D3 T3 6484",V,"minor","own code `fc_r2_direct.py`: identical values; rates of the 10 listed in raw/fc_r2_direct.txt; plateau times via `fc_plateau_shift.py`","")
,("A","preprocessing (Butterworth-4 20-500 Hz causal, comb Q=10 / 41 samples, bad channel +-3 SD), 250 ms = 512-sample windows, min 38 windows, 298-319 channels per comparison",V,"minor","own pipeline from the text: per-file windows min 38 (excluding the QC-failed file); channels good in all files of both sides: min 298, max 319 (`fc_r2_misc2.py`)","")
,("A","rms_dlog = window-median per channel, ln difference, abs, channel-median, then task-mean (fix of r1 #14)",V,"minor","matches author code and my implementation; pooled median over my 48 variants 0.137-0.161 (report 0.144)","")
,("A","mmd2 = unbiased RBF (median heuristic), per-channel z with reference-side mean/SD (ddof 1), not per-window; no p-value (fix of r1 #15)",V,"minor","my `mmd2`/`zs(mode=ref)` reproduce 1.17-1.21; literal per-window z gives S6 rho 0.18, p 0.627, same as report","")
,("A","QC: S4_Day1_Session1_Task1_Trial1 excluded (256 force samples, 3.9 % nonzero EMG); 206 analysed; S4 Day-1 ref = Tasks 2-3",V,"minor","own QC: n_force 256, nonzero 0.0393; Zenodo CRC equal so corrupt at source; 206 pass","")
,("A2 table","floor A 0.058 [0.038-0.144], MMD2 0.089, map_r 0.998, AUC 0.599; ref B 0.104 [0.039-0.184], MMD2 0.229, map_r 0.983; vs Day 1 0.144 [0.057-0.678], 1.202, 0.807; vs d-1 0.148, 1.041, 0.910",V,"minor","exact from per_day.csv (own code); independent pipeline: floor A 0.049-0.072, B 0.102-0.116, vs Day 1 0.137-0.161, MMD2 1.17-1.21; map_r 0.802/0.907/0.997/0.986 (`fc_r2_mapr.py`). B MMD2 in my pipeline 0.29 vs 0.229 (r1 range 0.20-0.31)","")
,("A2 table / text","within-day AUC (floor A, B) \"0.43-0.76\", medians 0.599 / 0.591, so the AUC ceiling is not an autocorrelation artefact",M,"minor","own shrinkage-LDA, leave-one-task-out: floor A 0.42-0.73 (median 0.56-0.63); B 0.45-0.83 (200 Hz) / 0.45-0.86 (len rule), median 0.64. Medians fine; B upper end understated. Inference holds (vs Day 1 AUC min 0.90-0.94)","B AUC range up to ~0.83-0.86")
,("A2 table","S1-S3 / S4-S6 medians 0.117/0.221, MMD2 1.187/1.222, map_r 0.873/0.781",V,"minor","recomputed from per_day.csv: identical","")
,("A2 per-subject","per-subject median rms_dlog, own floor A, own B, median/B, MMD2 median, 12 Spearman rho/p",V,"minor","recomputed from per_day.csv: all 6 rows identical (median/B 1.45/1.60/3.16/0.82/1.41/2.83)","")
,("Reading","ratios: 2.50x (0.144/0.058), 13.47x MMD2; 1.39x (0.144/0.104), 5.25x MMD2 (r1 #26, #27)",V,"minor","arithmetic exact: 2.499, 13.47, 1.390, 5.252","")
,("Reading / Status","\"only 1.4x the same-day reference\" as the like-for-like comparison (r1 #55)",M,"minor","B is n=6, Day 1 only, spread 0.039-0.184; its median is the midpoint of 0.072 and 0.136 (using the 3rd/4th value gives 2.0x / 1.06x). Subject-cluster bootstrap 95 % CI of the ratio 0.97-2.30 (median 1.47). S1-S3 ratio 1.63x and S4-S6 1.57x, both above the pooled 1.39x. Disclosed as n=6, but no interval given. Status line also calls the vs-Day-1 value \"day-to-day shift\" (day-to-day is 0.148)","~1.4x, interval 1.0-2.3x (n=6)")
,("Reading","counts: <=pooled floor median 1; <=largest floor A 30; <= own floor A 8 (S2 D2,D4; S4 D2,D3,D4,D6,D7,D11); <= own B 9; MMD2 <= max floor A 4, <= max B 9 (r1 #25)",V,"major (fixed)","own code on per_day.csv: identical lists. FC pipeline variants 4-11 own floor (r1 8/60 agrees)","")
,("Reading","\"S4 shows no day effect beyond its own repeat noise\" (median 0.112 < floor A 0.144, B 0.136); headline \"30/60 <= largest floor A\"",M,"minor","S4's floor A and B rest on S4 D1 T3 (6304 force samples, reference plateau misplaced) and only 2 tasks. S4 floor A 0.1436 (rule) vs 0.1205 (201 Hz, author's own rerun) vs 0.087 (my 200 Hz). \"<= largest floor A\": 30 (rule) -> 22 (201 Hz, s19_analysis) -> 10 (my 200 Hz) / 23 (my len rule). Not in A3 text","S4 floor and the 30/60 count are force-rate dependent")
,("Reading","subject-level median of medians 0.118 = 2.05x floor A, 1.14x B; no subject-level CI (r1 #54)",V,"minor","0.1183; my variants 0.117-0.131","")
,("Reading","MMD2 near ceiling; S1 graded 0.209-0.986, S2 partly graded 0.69-1.30",V,"minor","S1 0.209-0.986, S2 0.691-1.295 from per_day.csv","")
,("Reading","S1-S4 0.105-0.122 = 11-13 % amplitude",V,"minor","exp(0.105)-1 = 11.1 %, exp(0.122)-1 = 13.0 %","")
,("Reading","S1/S3/S4 vs d-1 medians 0.132/0.155/0.126 vs 0.105/0.122/0.112; Spearman p 0.751/0.446/0.229",V,"minor","recomputed exactly","")
,("Reading","SYNTHETIC power 0.14/0.44/0.94 (p<.05) and 0.03/0.12/0.59 (p<.05/12) at residual SD 0.0485 for rises 0.05/0.10/0.20",V,"minor","SD (30-6 df) = 0.0485 reproduced. Own sims (20 000 each, 2 seeds): 0.15/0.435/0.93 and 0.024/0.11/0.575. Same low-power conclusion (r1: 0.18/0.49/0.96 at SD 0.045)","")
,("S6","series 0.239...0.678; 3 of 9 steps down (days 3,5,10); first/last-three medians 0.239/0.564; task-median series; MMD2 series; gain_log series (fix of r1 #33)",V,"major (fixed)","exact from per_day.csv/per_task.csv; \"rising but not monotonic\" is correct","")
,("S6","trend table: rho, p, Holm(12), Bonferroni(12) for S6 rms/mmd2 mean, S6 rms/mmd2 median, S2, S5; Kendall 0.644 p 0.0091",V,"minor","recomputed exactly (S6 rms mean 0.0038 -> 0.0458; median 0.0061 -> 0.0732; S6 mmd2 median 0.0158 -> 0.1738/0.1896)","")
,("S6","\"Holm and Bonferroni over all 12 tests run\"; S6 \"borderline after correction\" (Holm 0.046)",M,"minor","24 trend tests were run (12 per aggregation, task-mean and task-median): Holm(24) 0.091 (S6 rms, mean) and 0.134 (median). Pipeline detail flips it: my primary (200 Hz, longest run) Holm(12) 0.042 for rms and 0.0098 for MMD2 (author 0.046); at 201 Hz the author's MMD2 Holm is 0.027. \"Not established\" (Open 3) is right; \"borderline\" is generous","not significant once aggregation choice is counted (0.09)")
,("S6 amplitude","2.8x = exp(1.0229), single largest task row (D11 T2, force ratio 1.107); subject-day 0.6767 -> 1.967x (r1 #35)",V,"minor","exact: per-task 0.4441/1.0229/0.563, mean 0.6767, exp 1.967; ratio 0.2896/0.2615 = 1.107","")
,("force","17/170 rows differ >10 % (all S6 T1-T2, ratios 1.107-1.386); S6 matched n=13 = 10 x Task 3 + D4T2, D10T1, D10T2, median 0.377 (all 30: 0.302); S1-S5 within 10 % (r1 #41)",V,"minor","recomputed from per_task.csv: 17/170, 1.107-1.386, matched list identical, medians 0.3774/0.3024, max |ratio-1| outside S6 0.064","")
,("force/session","Session 2: MVC 7.25-8.97 vs 28.17-31.60 (ratio 3.63), rms_dlog 0.679 [0.587-0.737] n=3; plateau force 0.10/0.30/0.49",V,"minor","own: MVC identical, ratio of medians 3.632; rms_dlog 0.679 [0.587,0.737]; plateau force medians 0.0998/0.296/0.489","")
,("A3-1","201 Hz sensitivity values (floor A 0.062, B 0.107, vs D1 0.145, d2d 0.148, subject-level 0.117, per-subject medians, counts 8 vs 7 and 9 vs 12, Holm 0.042/0.073, D11 1.964)",V,"minor","author rerun in scratch is identical; independent 200 Hz/len variants agree in direction","")
,("A3-1 / CHANGELOG #12","force-rate defect \"is small\"; \"moves S5's median by 0.011 and nothing else materially\"; \"counts and Holm change by at most a few units\"",M,"minor","author's own force_rate_compare/s19_analysis: S4 floor A -16 % (0.1436 -> 0.1205); S5 B +17 % (0.184 -> 0.216, S5 median/B 1.41 -> 1.14); <= own B 9 -> 12; <= largest floor A 30 -> 22; S6 MMD2 Holm 0.046 -> 0.027. Direction of conclusions survives; \"nothing else materially\" does not","several secondary numbers move 15-35 %; primary run keeps the defective rule")
,("A3-2","MMD2 kernel/z grid: bw 0.5/1/2 ref z 1.336/1.202/0.473; ratios 4.7x-50.7x vs floor A, 1.8x-10.0x vs B; S6 rho 0.82 / 0.18 / 0.82 / 0.79",V,"minor","author rerun identical; my grid (12 settings) 6.1x-47.8x vs A, 1.9x-10.0x vs B; per-window z S6 rho 0.18 p 0.627 exactly","")
,("B","SYNTHETIC table: 130/130; median 77.40 / 77.53; IQR 18.15 / 19.44; p5/p95; share 0.754; error -4.19 / -4.11 ms; gate 68.67; realised true lead mean 82.75, median 82.31, range 43.31-125.36 (r1 #47)",V,"minor","own run of repo MinJerkSource/SyntheticSource + Harness (seed 18, 13x1x10): identical to 2 decimals; my cluster-bootstrap CI 72.00-82.84 / 71.85-82.59 vs 71.94-82.84 / 71.69-82.48 (seed-dependent)","")
,("B","npz loader md5 5d4346002c527bb70ad0db7c3851f4e9; detector reads ~4 ms short, consistent with README lateness",V,"minor","md5 equal to r1 and author rerun; README.md line 163 \"-3.927 ms lateness\"","")
,("B / status","no real ULTRA-MoCap latency number anywhere; everything labelled SYNTHETIC",V,"minor","report, DONE.txt, CHANGELOG checked","")
,("Repro","primary run reproduces session 18 per_day/per_task byte for byte (minus trial1_vs_trial2 rows); outputs reproduce from scripts",V,"minor","unmodified author scripts in scratch copy: per_day, per_task, summary, tables, s19_analysis, sensitivity, force_rate_compare, ultra summaries all identical (diff -rq); my own extractor+analysis rerun twice gave identical JSON","")
,("CHANGELOG/DONE","all 58 round-1 rows answered; DONE.txt consistent with report",V,"minor","58 rows present; DONE.txt values match report except it repeats the \"small\" wording of the A3-1 row","")
]
flags = [
("#25 major","FIXED","claim withdrawn; counts exact (8/60 own floor, 1/60, 30/60, 9/60 own B). Residual: 30/60 and S4 reading force-rate dependent (new row)"),
("#33 major","FIXED","series exact, \"rising but not monotonic\", Holm 0.046/0.073 exact. Residual: \"12 tests\" undercounts the family; \"borderline\" generous"),
("#55 major","FIXED","ref B added (0.104; 1.39x; MMD2 5.25x; n=6, Day 1 only; Trial 2 CRC 18/18 verified). Residual: 1.39x stated without interval (0.97-2.3)"),
("#6","FIXED","wording attributes 403 to session 18 and intermittency to FC; \"blocked\" in status line still too strong"),
("#8","FIXED","9.12 GB (8.50 GiB), 9.95 GB total verified"),
("#12","FIXED","rule, 201.00 Hz, 10 long files, plateau shifts, r 0.869/0.926 all verified. Primary run keeps the defect by design; \"small\" is overstated"),
("#14","FIXED","window-median then channel-median then task-mean matches code"),
("#15","FIXED","reference-side per-channel z, ddof 1; per-window z S6 rho 0.18 p 0.627 verified"),
("#27","FIXED","x13.47 labelled primary kernel; grid ranges verified"),
("#35","FIXED","2.78x single row vs 1.967x subject-day, computation exact"),
("#36","FIXED","same as #15"),
("#41","FIXED","n=13 = 10 x Task 3 + D4T2, D10T1, D10T2; median 0.377"),
("#45","FIXED","wording now documented fact; primary source verified here (report's \"could not open\" is stale)"),
("#47","FIXED","nominal 80, realised mean 82.75 ms verified"),
("#51","FIXED","6 subjects; Trial 2 used"),
("#52","FIXED","round-1 table dropped"),
("#54","FIXED","n=60 = 6 x 10 stated; subject-level 0.118; no CI at n=6"),
("#58","FIXED","wall-clock claim removed"),
]
from collections import Counter
cnt = Counter(r[3] for r in rows); st = Counter(r[2] for r in rows)
print(len(rows), st)
def line(i, r):
    sec, claim, s, sev, ev, cor = r
    return f"| {i} | {sec} | {claim} | {s} | {sev} | {ev} | {cor} |"
tab = "| # | section | claim | status | severity | evidence / recomputed value | correct value if wrong |\n|---|---|---|---|---|---|---|\n" + "\n".join(line(i + 1, r) for i, r in enumerate(rows))
nV, nM, nW, nU = st[V], st[M], st[W], st[U]
flagtab = "| flag | status in revised report | note |\n|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in flags)
top3 = """1. **The like-for-like noise comparison is thinner than its headline.** \"Only 1.4x reference B\" is a point estimate from n=6, Day 1 only (CI of the ratio about 0.97-2.3; 2.0x or 1.06x if one picks the 3rd or 4th B value). S4's floor A and B, and the \"30 of 60 at or below the largest floor\" count, depend on a force-rate defect the primary run keeps (30 -> 22 at 201 Hz; 10-23 in my pipelines).
2. **\"Force-rate defect is small\" is overstated.** The author's own comparison moves S4 floor A by 16 %, S5 reference B by 17 %, the own-B count 9 -> 12 and the largest-floor count 30 -> 22. The descriptor states a 200 Hz force rate, which the report never uses or cites.
3. **S6 \"borderline after correction\" undercounts the test family.** 24 trend tests were run (two aggregations): Holm 0.091. It flips with pipeline details (my primary 0.042 rms, 0.0098 MMD2; task-median 0.073). The report's own conclusion (\"not established\") is right; the word \"borderline\" is generous."""
verdict = f"""**PASS WITH UNVERIFIED ITEMS.** {len(rows)} rows: {nV} VERIFIED, {nW} WRONG, {nM} MISLEADING, {nU} UNVERIFIABLE. Severity of non-verified rows: 0 critical, 0 major, {nM+nU} minor. All 18 round-1 flags (6 WRONG, 9 MISLEADING, 3 UNVERIFIABLE; majors #25, #33, #55) are fixed in text and numbers; none reopened. No new WRONG. Core numbers reproduce exactly from unmodified author scripts and from my own code."""
open("S18_r2_tables.md", "w").write(tab)
pr = ""
import sys
hdr = f"""# S18 round 2 fact-check: session-19 REPORT_revised.md (revision of the session-18 CEMHSEY drift report)

Inputs (read-only): `/workspace/claude_sessions/19_s18-report-fixes/` REPORT_revised.md sha256 828d51b443a48e8e4e66f87af4140deda260f0f1de276afd7a12068b27566585, CHANGELOG.md sha256 449fd4fa19faa160f5e08fb958623ee366aa07a3504f140fbfeeb6dc828e81e7, DONE.txt sha256 ecb471ec319a40102b6b87fae54e5d91f77a53bc8badc70b70f607acf48b33b9 (unchanged during the check; scratch copy in `src/s19`). Data: `/workspace/datasets/cemhsey` (read-only). Round 1: `/workspace/fc_check/s18_r1/S18_r1_verdict.md` (58 rows). Times KST (UTC+9).

Method: code first for every number (own feature extractor `fc_s18_features.py` and analysis `fc_s18_analysis.py` with 200 Hz and len/duration force rates, 48-variant sweep, rerun twice: JSON byte-identical; own direct data checks, power sim, map_r, AUC, synthetic onset run, Zenodo central-directory CRC); author scripts run only afterwards, unmodified, in a scratch copy (`scratch/author_tree`) and diffed against the shipped results: identical. Primary sources opened: Zenodo records, Zenodo zip central directories, Sci Data descriptor, GitHub API. Note: one of my runs wrote bytecode into the ignored `__pycache__` of session 18's clone; I deleted those files, `git status` is clean.

## Table
"""
prov = hdr.split("\n\n",1)[1].replace("## Table\n","")
body = "# S18 round 2 fact-check: session-19 REPORT_revised.md\n\n" + tab + f"""

## Round-1 flag status (18 flags = 6 WRONG + 9 MISLEADING + 3 UNVERIFIABLE; the majors #25, #33, #55 are among them)
{flagtab}

All 18 are fixed in text and numbers. All three majors keep a minor residual (see the table rows on reference B precision, S4/30-of-60, and the S6 test family).

## Overall verdict
{verdict}

## Inputs, method, provenance
{prov}

## Top 3 problems
{top3}

Other notes: Open item 2 (descriptor wording) is now verified and can be closed. Nothing was posted or changed outside `/workspace/fc_check/s18_r2/`. No round 3 is needed unless the author wants the three minor wording items above fixed.

## Appendix: check scripts (all under /workspace/fc_check/s18_r2/)
"""
files = ["fc_s18_features.py","fc_s18_analysis.py","fc_r2_on_author_outputs.py","fc_r2_family24.py","fc_r2_direct.py","fc_r2_synth.py","fc_r2_power_misc.py","fc_r2_mapr.py","fc_r2_aucB.py","fc_r2_misc2.py","fc_r2_force_levels.py","fc_r2_zipcd.py","fc_plateau_shift.py","fc_force_align.py","run_author.sh"]
app = ""
for f in files:
    app += f"\n### {f}\n```{'bash' if f.endswith('.sh') else 'python'}\n" + open(f).read().rstrip() + "\n```\n"
open("S18_r2_verdict.md", "w").write(body + app)
# room post
rp = f"""@Seren · Projects Manager

S18 CEMHSEY drift report, round 2 (revised report from session 19). Verdict: **PASS WITH UNVERIFIED ITEMS**. {len(rows)} rows: {nV} VERIFIED, {nW} WRONG, {nM} MISLEADING, {nU} UNVERIFIABLE. 0 critical, 0 major, {nM+nU} minor. All 18 round-1 flags are fixed.

| flag | status | note |
|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in flags) + f"""

New, minor (none wrong):

| # | issue | correct |
|---|---|---|
| 8 | force rate: descriptor says 200 Hz, never cited; fixed-rate run uses 201 | 200 Hz |
| 15 | within-day AUC range "0.43-0.76"; my B up to 0.83-0.86 | median fine, range wider |
| 19 | "only 1.4x B" is n=6, no interval | ~1.4x, 0.97-2.3x |
| 21 | S4 "no day effect" and "30/60 <= largest floor" depend on the force defect (22 at 201 Hz; 10-23 mine) | force-rate dependent |
| 29 | "12 tests" undercounts: 24 were run, Holm 0.091; pipeline flips it (mine 0.042; MMD2 0.0098) | not significant once aggregation is counted |
| 34 | "defect is small / nothing else materially": S4 floor -16 %, S5 B +17 %, own-B count 9 -> 12, largest-floor 30 -> 22 | several numbers move 15-35 % |
| 5/6 | ULTRA 403 history unverifiable; "blocked" too strong (one 200, one 403 seen) | access intermittent |

Verified exactly (recomputed from raw data or per_day/per_task):  counts 8/60, 1/60, 30/60, 9/60; S6 series, Holm 0.046/0.073, 1.967x; n=13 force-matched rows; 9.12 GB; 201.00 Hz and 10 long force files; Zenodo CRC 207/207 and 18/18; synthetic onset table; power sim within 0.015. Unmodified author scripts rerun in a scratch copy give identical output files. The Sci Data descriptor opened for me (HTTP 200) and confirms 10/30/50 % MVC and 7 sessions = grasps, so the report's "could not open" item is stale.

**Top 3 problems**
1. The like-for-like comparison is thinner than its headline: 1.39x vs reference B is n=6, Day 1 only (interval ~0.97-2.3x). S4's floor and the 30/60 count lean on the kept force-rate defect.
2. "Force-rate defect is small" is overstated (see row 34); the documented 200 Hz is never used.
3. S6 "borderline after correction" undercounts the test family (24 tests, Holm 0.091). "Not established" is right.

No round 3 needed. Files: /workspace/fc_check/s18_r2/S18_r2_verdict.md (full table and scripts).
"""
open("room_post.md", "w").write(rp)
print(len(rp.encode()), "bytes room_post")
