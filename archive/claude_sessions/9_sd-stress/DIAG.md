# DIAG: why raw_001050 took about 2 h (written 2026-11-23 07:3x KST, SYNTHETIC run, no results looked at)

## Verdict
The code is not slow. One study costs 51 s of one core, and that does not depend on the config or the study id.
The 2 h chunk coincided with guest VM freeze/resume events and with wall-clock jumps in my own poll calls.
It was not caused by memory, swap or throttling. The cause is outside the script, and it does not need a design change.
Not proven: no CPU-time record exists for chunk 3 itself (the processes were killed), so "external freeze" is the best-supported reading and not a measurement of that chunk.

## Numbers (all from commands run in this pass; the box was idle, load 0.27, sessions 10 and 11 finished)
- `scratch/time_study.py` -> `scratch/time_study.out`, 1 process, 16 subjects:
  - study 1000: 51.4 s (3.26 s per subject); study 1075: 51.8 s (3.17-3.20 s per subject).
- Expected chunk time: 25 studies x 51.6 s / 6 processes = 215 s = 3.6 min. Observed: chunk 1 02:17:28 -> 02:21:29 (4.0 min), chunk 2 -> 02:25:22 (3.9 min). So chunks 1 and 2 ran at the measured speed.
- `scratch/time_cfg.py` -> `scratch/time_cfg.out`, one subject: IMU part 0.28-0.30 s for each of the 6 configs (12/4/10, 8/6/10, 10/6/10, 12/6/10, 14/6/10, 16/6/10), EMG part 1.48 s (shared by all configs). Sum of the parts is about 3.2 s, equal to the measured 3.2 s per subject. No config is slower than another, so per-config cost does not explain the slow chunk. One `simulate_subject` call does all 6 configs from the same EMG detections.
- Memory: 16.4 GB total, MemAvailable 2.7 GB, 0 swap, no OOM message in dmesg. 6 workers hold about 80 MB each. Memory does not explain the slow chunk. (The box shows 13 GB "used" with only 5.8 GB RSS; the rest is not process memory. It does not affect the run, since workers need under 1 GB, but it leaves no headroom for another heavy job.)
- cgroup `cpu.stat`: `nr_throttled` 0, `throttled_usec` 0. No CPU quota throttling.
- Contention at 02:23, from `ps`: my 6 workers at about 96% each, plus one single-process job from session 10 and one pytest, load 8.6 on 8 cores. That is about 8 runnable processes on 8 cores, which could slow a chunk by at most a small factor, not 30x.
- Freeze evidence: `dmesg` shows 21 "random: crng reseeded due to virtual machine fork" events (VM snapshot/restore). Four fall inside the chunk-3 window (boot 01:52:12; 02:25 = uptime about 1980 s, 04:26 = about 9260 s): at uptime 2106, 2265, 2713 and 6475 s.
- My own `poll.sh` calls each wait at most 285 s (`timeout 285`). They returned at 03:20:37 (launched about 02:24) and at 06:15:03 (launched about 03:20). That is 56 min and 2 h 54 min of wall time for a 285 s wait, so the guest clock jumped while nothing was running.
- Saved chunks are intact: all three have head c81862254a32 (= sim/sd-stress c818622), numpy 2.5.5, shape (25, 16, 6, 2, 3, 10), ids 1000-1024 / 1025-1049 / 1050-1074 (checked by loading them).

## Cost of the rest
- Remaining: studies 1075-1999 = 925 studies = 37 chunks. 925 x 51.6 s / 6 = 7955 s, about 2.2 h of wall time on an idle box (6 processes, per the task limit).
- If the VM is frozen again, wall time grows, but the work is chunked, atomic (tmp file then rename) and restartable (`run.sh` skips finished chunks), so nothing is lost beyond the chunk in progress.

## Decision
Resume with the unchanged design: N_STUDIES 1000, ids 1000-1999, all 6 CONFIGS, same seeds, same script (c818622), 6 processes. No code change.
