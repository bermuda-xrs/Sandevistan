# CEMHSEY download log, session 18, 2026-12-01

Totals from Zenodo API before downloading:
- Part I 15077957: 10 files (GRASP_S1..S10.zip), 190.64 GB
- Part II 15070187: 10 files (MyFunction.zip 4410 B, GRASP_S11..S13.zip, GESTURE_S1..S6.zip), 139.83 GB
- Total 330.47 GB, well over the ~20 GB cap -> subset.

Method: honest HTTP Range GETs on https://zenodo.org/api/records/15077957/files/GRASP_S<k>.zip/content
(default Python-urllib UA, script /workspace/claude_sessions/18_datasets-drift-onset/scripts/httpzip.py);
the zip central directory is read (listings in meta/list_GRASP_S{1,2,3}.tsv), then only selected members are
extracted. Measured throughput was about 1 MB/s per connection, so the subset was cut from an initial
8.55 GB plan (Sessions 1-2 every day) to the one below; 3 parallel connections (one per subject).

PLANNED subset (member list meta/subset_members.tsv, 108 files, 4.79 GB uncompressed):
- GRASP subjects S1, S2, S3
- Days 1-11, Session 1, Tasks 1-3, Trial 1  (99 files)
- Day 1, Session 2, Tasks 1-3, Trial 1      (9 files, within-day same-placement reference)
- MyFunction.zip (authors' MATLAB preprocessing; meta/myfunction/)

Skipped (not downloaded):
- GRASP S1-S3: Sessions 2-7 on Days 2-11, Session 2-7 on Day 1 except the above, all Trial 2 files
  (each day has 7 sessions x 3 tasks x 2 trials = 42 files; we took 3 per day + 3 on Day 1)
- GRASP S4-S13 entirely (zips GRASP_S4..S10 in Part I, GRASP_S11..S13 in Part II)
- GESTURE S1-S6 entirely
Runs: pass 1 (3 connections, meta/fetch_pass1.log) stalled on all three connections around 01:59:40 and
the 300 s read timeout fired. Pass 2 (2 connections, 60 s timeout, meta/fetch_pass2.log) logged per-file FAILs
(timeouts / IncompleteRead), and one resume pass for S1/S2 followed (meta/fetch_pass3_resume_s12.log).
The S3 connection then hung for more than 30 min on a 0-byte read and was killed at about 03:22 KST. No 403s, no retry loop.

ACTUALLY ON DISK: 85 of 108 files, 3.5 GB (S1 35, S2 36, S3 14). Missing list: meta/missing_after_fetch.txt (23 files):
- S1 Day5 Session1 Task2
- S3 Day2 Task2; Day3 Task2-3; Days 4-9 all three tasks; Day11 Task1 (all Session1 Trial1)
To complete it, rerun `bash /workspace/claude_sessions/18_datasets-drift-onset/scripts/fetch_cemhsey_subset.sh` (complete
files are skipped).

## TASK2 round, 2026-12-02 00:00-01:12 KST
Script: /workspace/claude_sessions/18_datasets-drift-onset/scripts/fetch_task2.sh. It uses honest Zenodo range reads with the default Python-urllib UA,
runs one process per file under `timeout 600`, uses 2 workers and skips complete files. Member list: meta/task2_members.txt (122 = the 23 missing
from round 1 + 99 for S4-S6, i.e. Days 1-11, Session 1, Tasks 1-3, Trial 1; listings meta/list_GRASP_S{4,5,6}.tsv,
meta/subset_members_S456.tsv, 4.33 GB).
- Pass 1 (meta/fetch_task2.log): 110 ok, 12 FAIL (timeouts / stalls inside httpzip, logged and skipped). Mean per-file rate 0.94 MB/s per
  worker (~1.9 MB/s total).
- One resume pass, a rerun of the same script (meta/fetch_task2_resume.log): all 12 ok.
- Result: the full planned subset is on disk. S1-S3: 36 files each (incl. Day 1 Session 2). S4-S6: 33 each. Total 207 files, raw-data 8.5 GB.
- Known-bad file: S4_Day1_Session1_Task1_Trial1.mat (listed as "failed" in the Zenodo record). It downloads intact (1.9 MB) but has 256
  force samples (~8.5 Hz) and 3.9% nonzero EMG. cemhsey_drift.py's QC gate excludes it.
