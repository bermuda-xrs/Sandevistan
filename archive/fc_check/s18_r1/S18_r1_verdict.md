# S18 round 1 fact-check: Engineer Bot session 18 REPORT.md (focus A2)

Report: `/workspace/claude_sessions/18_datasets-drift-onset/REPORT.md` = `/workspace/share/session18_REPORT.md`, sha256 2bb9ab42a72cd2061591bc050556ceaa76b06a4bc5320695555489aef80d6e49 (both). Data: `/workspace/datasets/cemhsey/raw-data` (read-only). Author scripts copied to `src/scripts_copy/` and run unmodified in scratch. Independent code written first (appendix). Times KST.

Abbrev.: FC = this check's independent code; "variants" = 24 FC pipeline variants (causal/zero-phase/longest-run filter × window-RMS vs window-median × task mean/median × z none/per-window); per_day.csv = author output, rerun bit-identical.

| # | section | claim | status | severity | evidence / recomputed value | correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | header | repo cloned at main 3ec4ef8, clean; COMMON_RULES names afafe8b | VERIFIED | minor | repo-main HEAD 3ec4ef8, `git status` clean | |
| 2 | header | session 18: no PR, no push | VERIFIED | minor | only recent merge is PR #17 (bermuda-xrs, "Final cleanup after #14, #15, #16", opened 2026-12-01 07:41 KST), not session 18 | |
| 3 | brief 11 | PR #17 merged, c3e8efe, 2026-12-02 02:09 KST | VERIFIED | minor | API (unauthenticated): merged=true, merged_at 2026-12-01T17:09:04Z = 02:09:04 KST, merge sha c3e8efe8…, parents 3ec4ef8+a32f205, now main tip. 17 files changed, none under emg_onset_lead/ | |
| 4 | Downloads | 15077957: cc-by-4.0, open, 190.64 GB, 10 zips; 15070187: 139.83 GB, 10 zips, MyFunction.zip 4410 B | VERIFIED | minor | fresh Zenodo API JSON (raw/zenodo_rec_*.json) | |
| 5 | Downloads | total 330 GB > 20 GB cap | VERIFIED | minor | 330.47 GB | |
| 6 | Downloads/status | ULTRA-MoCap figshare API: HTTP 403 (awselb) → blocked | UNVERIFIABLE | minor | 2 requests to api.figshare.com/v2/articles/28751156 at 02:45 KST: first **200 application/json** (6495 B, server nginx), second 403 (nginx). The block is intermittent, not permanent. No further tries, nothing downloaded | |
| 7 | A2 data | data is real CEMHSEY GRASP (Zenodo 15077957) | VERIFIED | minor | CRC32+size of all 207 local files = Zenodo zip central directories (HTTP Range reads, 473 entries per zip): 207/207 match (raw/crc_check.tsv) | |
| 8 | A2/status | "207 files and 8.5 GB on disk" | WRONG | minor | raw-data = 9,124,564,418 B = 9.12 GB (8.50 GiB). "/workspace/datasets 8.5 GiB" is correct (8.516 GiB) | 9.1 GB (8.5 GiB) |
| 9 | A2 | TASK2 fetched 122 = 23 + 99; 110 ok + 12 on resume | VERIFIED | minor | DOWNLOAD_LOG consistent; 85+122=207 on disk; 99 = 3×33 | |
| 10 | A2 | S4_Day1_Session1_Task1_Trial1 corrupt (256 force samples ≈8.5 Hz, 3.9 % nonzero EMG), listed failed by Zenodo, excluded | VERIFIED | minor | FC: n_force 256, nonzero 0.0393. Zenodo description lists it under "Failed files". Local CRC = Zenodo CRC, so it is corrupt at the source, not in transfer. The other 206: nonzero 0.983–0.995, shape 320×61500, finite, n_force 6016–6660. Exclusion justified | |
| 11 | A2 | 206 analysed; per subject S1–S3 36 (33 + 3 Day1 Ses2), S4–S6 33; S4 Day-1 ref = Tasks 2–3 | VERIFIED | minor | FC counts: each subject × day 1–11 has Tasks 1–3 in Session 1, except S4 D1 (T2, T3) | |
| 12 | A method (omission) | plateau located from force at fs = len(force)/30 s | WRONG | minor | 10 files have n_force outside 6016–6048 (up to 6660). Force–EMG-envelope correlation is best at ~201–203 Hz, not len/30 (S5 D1 T3: r 0.921 at 200 Hz vs 0.869 at 222 Hz). Author's S5 D1 T3 plateau is 8.67–18.32 s vs 9.62–20.33 s: it takes in the ramp. Day-1 ref ln-RMS bias −0.063 (S5 Task 3, used in all 10 S5 comparisons + S5 floor). S5 D3 T3 −0.013 | plateau at ≈200 Hz force rate |
| 13 | A method | Butterworth-4 20–500 Hz causal, 50 Hz comb Q=10, bad ch ±3 SD, 250 ms windows, channels good in all files of both sides | VERIFIED | minor | code matches. Comb period 41 samples → notches at 49.95 Hz multiples | |
| 14 | A method | rms_dlog = median over channels of \|ln RMS ratio\| | MISLEADING | minor | code: per-channel median of window RMS, then **mean over tasks** per subject-day (not stated). Pooled median varies 0.137–0.161 over variants. S5/S6 medians depend on it (#29) | state window-median + task-mean |
| 15 | A method | mmd2 on "per-window z-scored" ln-RMS | WRONG | minor | code z-scores **per channel with the reference side's mean/SD**. The literal per-window reading gives the same pooled median (1.204–1.214) but changes the S6 mmd2 trend (#36) | per-channel, reference-side z-score |
| 16 | A method | unbiased RBF MMD² | VERIFIED | minor | k = exp(−d²/median d²) (pooled median heuristic), unbiased U-statistic. **No permutation test or p-value is run for MMD²** | |
| 17 | A2 | median rms_dlog vs Day 1 = 0.144 [0.057–0.678], n=60 | VERIFIED | minor | author rerun bit-identical. FC primary 0.145 [0.051–0.594], variants 0.137–0.161. n=60 = 6 subjects × 10 days (see #54) | |
| 18 | A2 | noise floor rms_dlog 0.058 [0.038–0.144], n=6 | VERIFIED | minor | FC 0.049–0.072 over variants | |
| 19 | A2 | MMD² vs Day 1 1.202 [0.209–1.407] | VERIFIED | minor | FC 1.204–1.214 (z variants), 1.09–1.10 without z. bw 0.5→1.51, bw 2→0.46. Biased estimator 1.216 | |
| 20 | A2 | MMD² floor 0.089 [0.028–0.266] | VERIFIED | minor | FC 0.084–0.090 (z variants) | |
| 21 | A2 table | map_r 0.998 / 0.807 / 0.910 and ranges | VERIFIED | minor | matches summary.json. Not recomputed independently | |
| 22 | A2 table | day-to-day 0.148 [0.058–0.381], MMD² 1.041 [0.169–1.357] | VERIFIED | minor | per_day.csv 0.1479 [0.0585–0.3815], 1.041. FC 0.130–0.152 | |
| 23 | A2 table | S1–S3 / S4–S6: 0.117/0.221, 1.187/1.222, 0.873/0.781 | VERIFIED | minor | recomputed from per_day.csv. Each group is 3 subjects | |
| 24 | A2 | AUC median 1.000, min 0.904 (vs Day 1), min 0.701 (day-to-day); "saturated" | VERIFIED | minor | 58/60 = 1.000 (auc_shape 59/60). FC sklearn shrinkage LDA: median 1.0, min 0.975 (pooled), 0.998 (fold mean). Split is leave-one-task-out, so no window leakage. Z-stats come from the training fold only. Classifiers are per subject (no subject confound). Floor AUC 0.45–0.72, so the ceiling is not a temporal-autocorrelation artefact | |
| 25 | A2 Reading | "Every subject-day is above the noise floor" | WRONG | **major** | author's own per_day.csv: S4 D7 0.0568 < pooled floor 0.0578. 30/60 ≤ floor max 0.144. **8/60 ≤ own-subject floor** (S2 D2, D4; S4 D2, D3, D4, D6, D7, D11). FC variants: 0–5 / 9–35 / 4–11 | median is above the floor. 8/60 subject-days are not above their own subject's floor |
| 26 | A2 Reading | ×2.5 (0.144/0.058) | VERIFIED | minor | 2.499. Subject-level median of medians 0.118 → 2.0× | |
| 27 | A2 Reading | MMD² ×13 the floor | MISLEADING | minor | arithmetic 13.47 holds, but the ratio is set by kernel choices: bw 0.5 → 44×, bw 2 → 11×, pooled per-feature z → 7.7×. The median heuristic caps MMD² near ~1.3 for separated samples. Not an effect size | |
| 28 | A2 Reading | MMD² near ceiling; only S1 graded (0.21–0.99) | VERIFIED | minor | S1 0.209–0.986. S2 is partly graded too (0.69–1.30) | |
| 29 | A2 table | per-subject median rms_dlog S1–S6 0.105/0.115/0.122/0.112/0.259/0.397; mmd2 0.318/1.224/1.198/1.222/1.194/1.266 | VERIFIED | minor | exact from per_day.csv and report_numbers rerun. FC task-mean variants: S5 0.239–0.259, S6 0.366–0.392. Task-median variants: S5 0.16–0.21, S6 0.26–0.28 (aggregation-sensitive) | |
| 30 | A2 Reading | S1–S4 0.105–0.122 ≈ 11–13 % amplitude | VERIFIED | minor | e^0.105 = 1.11, e^0.122 = 1.13 | |
| 31 | A2 table | 12 Spearman rho/p values | VERIFIED | minor | recomputed exactly from per_day.csv, n=10 each | |
| 32 | A2 | S6 Spearman 0.82, p=0.004, uncorrected | VERIFIED | minor | rho 0.818, p 0.0038, n=10. Kendall/MK tau 0.644, p 0.009. **Holm and Bonferroni over the 12 tests run: p = 0.046**. FC variants: rho 0.685–0.818, Holm 0.042–0.29. Significant only with task-mean aggregation | |
| 33 | A2 Reading / DONE | "S6 has a clear monotonic rise" / "rises steadily" | MISLEADING | **major** | series D2–D11: 0.239, 0.203, 0.362, 0.181, 0.339, 0.465, 0.490, 0.564, 0.432, 0.678 (not monotonic). It survives a 12-test correction only marginally (0.046) and not under task-median variants (Holm 0.10–0.29). One subject, one session, Trial 1 only | positive trend, borderline after correction |
| 34 | A2 | S6 0.239 (Day 2) → 0.678 (Day 11) | VERIFIED | minor | table_vs_day1.md / per_day.csv | |
| 35 | A2 / DONE | gain_log 1.023 on D11 T2 → amplitude ≈2.8× Day 1 | MISLEADING | minor | e^1.023 = 2.78, but this is the single maximum task row, and it is force-mismatched (ratio 1.107). S6 D11 subject-day gain_log 0.677 → 1.97× | ≈2.0× at subject-day level |
| 36 | A2 table | S6 Spearman(day, mmd2) 0.82, p=0.004 | MISLEADING | minor | reproduced only with the code's reference-side z. Per-window z as the report text states: rho 0.18–0.29 (p ≥ 0.4). No z: 0.79–0.84 | |
| 37 | A2 Reading | S2 (0.70) and S5 (0.53) lean the same way | VERIFIED | minor | values exact. Holm 0.25 / 1.0. FC primary S2 0.60, S5 0.28 | |
| 38 | A2 Reading | S1/S3/S4: no significant trend; day-to-day ≈ vs Day 1 | VERIFIED | minor | Spearman p 0.75/0.45/0.23, Kendall p 0.86/0.48/0.29. vs-prev medians 0.132/0.155/0.126 vs 0.105/0.122/0.112. **Low power**: detrended residual SD 0.045 gives power 0.18 / 0.49 / 0.96 for a total 10-day rise of 0.05 / 0.10 / 0.20 (α 0.05, uncorrected). A ~10 % drift is not excluded | |
| 39 | A2 force | 17/170 rows differ > 10 %, all S6 Tasks 1–2 | VERIFIED | minor | FC: 17/170, same rows. Rerun of force_check identical | |
| 40 | A2 force | S6 Day 1 force 0.083/0.262 vs ~0.10/0.29 later; 11–39 % excess | VERIFIED | minor | FC 0.082/0.260. Ratios 1.10–1.39 | |
| 41 | A2 force | S6 force-matched rows "Task 3 only, n=13", median 0.377 | WRONG | minor | n=13 and median 0.377 hold (FC 0.375), but the rows are 10× Task 3 + D4T2, D10T1, D10T2 | "mostly Task 3 (10/13)" |
| 42 | A2 force | S1–S5 every row force-matched within 10 % | VERIFIED | minor | max \|ratio−1\| outside S6 < 0.10 | |
| 43 | A2 force | force does not explain the S6 trend | VERIFIED | minor | S6 T1/T2 force ratios flat over D2–D11 (1.10–1.39, no trend) while rms_dlog rises. Matched rows median 0.377 | |
| 44 | A2/A | Day 1 Session 2: MVC field 7.3–9.0 vs 28.2–31.6 (~3.5× lower), rms_dlog 0.68 | VERIFIED | minor | FC MVC 7.25–8.97 vs 28.17–31.60 (3.6×). summary 0.679 | |
| 45 | A/A2 | ASSUMPTION: Tasks = 10/30/50 % MVC; sessions = grasps "not defined in the record" | MISLEADING | minor | both are stated in the data descriptor (Sci Data s41597-025-05733-y): ramp to a 10 s hold at 10/30/50 % MVC; 7 sessions = 7 grasps | documented, not assumptions |
| 46 | B | synthetic MinJerk / CD table (130/130, medians 77.40/77.53, IQR, p5/p95, CI, share 0.754, error −4.19/−4.11 ms) | VERIFIED | minor | matches summary.json files exactly | |
| 47 | B | "true lead 80 ms" | MISLEADING | minor | 80 is nominal. The mean true lead in the generated set is 82.75 ms. Errors are computed against the actual truth (correct) | nominal 80, realised mean 82.75 ms |
| 48 | B | npz-loader leads identical (md5) | VERIFIED | minor | md5 5d4346002c527bb70ad0db7c3851f4e9 for both | |
| 49 | status/B | onset run on SYNTHETIC only; no real ULTRA-MoCap latency claim | VERIFIED | minor | labelled SYNTHETIC throughout. No real-data onset number anywhere in report/DONE | |
| 50 | B | repo Harness/detectors used unchanged | VERIFIED | minor | imports emg_onset_lead.{harness,latency,sources}. PR #17 (merged after the clone) touches no emg_onset_lead file | |
| 51 | Open items | "Drift results are from 2–3 subjects"; within-day reference "needs Trial 2 (not downloaded)" | WRONG | minor | stale: A2 has 6 subjects. Trial 2 is fetchable (FC fetched 18 files, CRC ok) | 6 subjects |
| 52 | A (round 1) | n=3/23/22 table, 66 force rows max 0.065, 303–317 channels | UNVERIFIABLE | minor | outputs overwritten by TASK2 (labelled superseded). Current report_numbers gives 298–319 channels | |
| 53 | A2 | outputs reproduce from scripts | VERIFIED | minor | cemhsey_drift.py rerun: per_day/per_task/summary/tables sha256-identical. report_numbers.py and force_check.py stdout identical | |
| 54 | A2 (omission) | pooled n=60 summaries and "every subject-day" | MISLEADING | minor | pseudo-replication: 10 days nested in 6 subjects (3 per S1–S3/S4–S6 group). Subject-level n=6: median of subject medians 0.118 (2.0× floor). No subject-level inference or CI given | |
| 55 | A2 (omission) | drift vs noise floor is an apples-to-apples comparison | MISLEADING | **major** | the floor is halves of one plateau (no re-placement, no repeat). Same-day, same-placement Day 1 Trial 1 vs Trial 2 (FC-fetched): rms_dlog median 0.102–0.116 over variants. So vs-Day-1 drift is **1.3–1.5×** trial-to-trial, not 2.5×. 11–22/60 subject-days ≤ own-subject trial-to-trial. MMD² trial-to-trial 0.20–0.31 (vs-Day-1 still ~4×) | ref = trial-to-trial: ×1.3–1.5 |
| 56 | DONE.txt | numbers consistent with report | VERIFIED | minor | 207/206, 0.144/0.058, 0.105–0.122, 0.259, 0.397, 0.82/0.004, 1.202/0.089 match. Repeats #33, #35 | |
| 57 | A2 | S5_Day1_Session1_Task3_Trial1 force length 6660 (outside 6016–6048) unreported | VERIFIED | minor | file loads and EMG is normal. Anomaly real but not flagged in report. Impact under #12 | |
| 58 | status | wall-clock jump 03:24 → 07:10 KST, ~1.5 h work | UNVERIFIABLE | minor | no independent log | |

## Overall

**PASS WITH UNVERIFIED ITEMS.** 58 rows: 40 VERIFIED, 6 WRONG, 9 MISLEADING, 3 UNVERIFIABLE. Severity of non-verified rows: 0 critical, 3 major (#25, #33, #55), 15 minor. No critical WRONG. The core numbers (0.144, 0.058, 1.202, 0.089, per-subject medians, Spearman values, force rows, AUC) reproduce exactly on rerun and within method tolerance independently. The interpretation around them is overstated.

## Top 3 problems

1. **Noise-floor claims (#25, #55).** "Every subject-day is above the noise floor" is false on the author's own output: 8/60 are at or below their own subject's floor, and 30/60 are at or below the floor max. The floor is within-trial halves. A same-day Trial 1 vs Trial 2 reference (fetched here) is 0.10–0.12, which makes day drift 1.3–1.5× trial-to-trial rather than 2.5×.
2. **S6 "clear/steady monotonic rise" (#33, #35, #41).** The series is not monotonic. After correcting over the 12 tests run, Holm p = 0.046 (borderline), and only with the unstated task-mean aggregation. Under task-median it is 0.10–0.29. The "2.8×" figure is the single maximum, force-mismatched task row; at subject-day level it is 2.0×. The force-matched rows are not "Task 3 only".
3. **Method text vs code, and unreported defects (#12, #14, #15, #36, #54).** MMD z-scoring is per channel on the reference side, not per window. This choice alone decides the S6 MMD² trend (0.82 vs 0.18–0.29). Task aggregation (mean) is unstated and moves S5/S6 medians by ~0.05–0.1. Force-rate = len/30 misplaces the plateau in long-force files (S5 D1 T3 ref −6 %). Pooled n=60 is 6 subjects; no subject-level inference.

## Files

- Independent scripts: `fc_s18_features.py`, `fc_s18_analysis.py`, `fc_s6_sensitivity.py`, `fc_on_author_csv.py`, `fc_force_align.py`, `fc_plateau_shift.py`, `fc_zip_cd.py`, `fc_fetch_trial2.py`.
- Outputs: `fc_out/fc_results.json`, `fc_out/fc_per_subjectday.csv`, `fc_out/fc_s6_sensitivity.json`, `raw/*` (Zenodo/GitHub JSON, crc_check.tsv, stdout logs, author rerun stdout), `scratch/author_run/` (author rerun outputs).
- Inputs snapshot: `src/` (report copy, scripts_copy, results_copy, inputs_sha256.txt).

## Appendix: full independent check scripts

### fc_zip_cd.py
```python
"""Independent: read the ZIP central directory of GRASP_S<k>.zip on Zenodo via HTTP Range, list member name/CRC32/sizes,
then CRC32 + size of the local files in /workspace/datasets/cemhsey/raw-data. Read-only."""
import urllib.request, struct, zlib, json, os, sys, time
REC = "15077957"
def rng(url, a, b):
    for k in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}", "User-Agent": "FactCheckerBot/1.0 (read-only verification)"}), timeout=120)
            return r.read()
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(5)
    raise RuntimeError(url)
def cd_listing(k, size):
    url = f"https://zenodo.org/api/records/{REC}/files/GRASP_S{k}.zip/content"
    tail = rng(url, size - 65536 - 22, size - 1)
    i = tail.rfind(b"PK\x05\x06"); eocd = tail[i:]
    n, cds, cdo = struct.unpack("<HII", eocd[10:20])[0], struct.unpack("<I", eocd[12:16])[0], struct.unpack("<I", eocd[16:20])[0]
    j = tail.rfind(b"PK\x06\x07")
    if j >= 0:
        z64off = struct.unpack("<Q", tail[j+8:j+16])[0]
        z = rng(url, z64off, z64off + 55)
        n = struct.unpack("<Q", z[32:40])[0]; cds = struct.unpack("<Q", z[40:48])[0]; cdo = struct.unpack("<Q", z[48:56])[0]
    cd = rng(url, cdo, cdo + cds - 1); out = {}; p = 0
    while p < len(cd) and cd[p:p+4] == b"PK\x01\x02":
        crc, cs, us = struct.unpack("<III", cd[p+16:p+28]); fl, xl, cl = struct.unpack("<HHH", cd[p+28:p+34])
        name = cd[p+46:p+46+fl].decode("utf-8", "replace"); x = cd[p+46+fl:p+46+fl+xl]; q = 0
        while q + 4 <= len(x):
            hid, hl = struct.unpack("<HH", x[q:q+4]); d = x[q+4:q+4+hl]
            if hid == 1:
                vals = [struct.unpack("<Q", d[t:t+8])[0] for t in range(0, len(d) - len(d) % 8, 8)]; vi = 0
                if us == 0xFFFFFFFF: us = vals[vi]; vi += 1
                if cs == 0xFFFFFFFF: cs = vals[vi]; vi += 1
            q += 4 + hl
        out[name] = dict(crc=crc, comp=cs, size=us); p += 46 + fl + xl + cl
    return n, out
rec = json.load(open("raw/zenodo_rec_15077957.json"))
sizes = {f["key"]: f["size"] for f in rec["files"]}
res = {}
for k in range(1, 7):
    n, lst = cd_listing(k, sizes[f"GRASP_S{k}.zip"]); res[k] = lst
    print(f"S{k}: CD entries {n}, parsed {len(lst)}", flush=True)
json.dump(res, open("raw/zenodo_cd_S1-S6.json", "w"))
rows = []; base = "/workspace/datasets/cemhsey/raw-data"
for k in range(1, 7):
    byname = {os.path.basename(m): v for m, v in res[k].items()}
    for f in sorted(os.listdir(f"{base}/S{k}")):
        p = f"{base}/S{k}/{f}"; c = 0
        with open(p, "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 22), b""): c = zlib.crc32(blk, c)
        z = byname.get(f); sz = os.path.getsize(p)
        rows.append((f, sz, c, z and z["size"], z and z["crc"], bool(z) and sz == z["size"] and c == z["crc"]))
with open("raw/crc_check.tsv", "w") as fh:
    fh.write("file\tlocal_size\tlocal_crc\tzenodo_size\tzenodo_crc\tmatch\n")
    for r in rows: fh.write("\t".join(map(str, r)) + "\n")
print("files", len(rows), "match", sum(r[5] for r in rows), "mismatch", [r[0] for r in rows if not r[5]])
```

### fc_fetch_trial2.py
```python
"""FC only: fetch Day-1 Session-1 Trial-2 members (Tasks 1-3, S1-S6) from Zenodo GRASP_S<k>.zip via HTTP Range,
to build a same-day/same-placement trial-to-trial reference (Trial 1 vs Trial 2). Writes to scratch only; CRC32 verified."""
import urllib.request, struct, zlib, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
REC="15077957"; OUT="/workspace/fc_check/s18_r1/scratch/trial2"
rec=json.load(open("/workspace/fc_check/s18_r1/raw/zenodo_rec_15077957.json")); sizes={f["key"]:f["size"] for f in rec["files"]}
UA={"User-Agent":"FactCheckerBot/1.0 (read-only verification)"}
def rng(url,a,b,tries=6):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={**UA,"Range":f"bytes={a}-{b}"}),timeout=180).read()
        except Exception as e: print("retry",url[-20:],a,e,flush=True); time.sleep(10)
    raise RuntimeError("fail")
def cd(k):
    url=f"https://zenodo.org/api/records/{REC}/files/GRASP_S{k}.zip/content"; size=sizes[f"GRASP_S{k}.zip"]
    tail=rng(url,size-65558,size-1); j=tail.rfind(b"PK\x06\x07"); z64=struct.unpack("<Q",tail[j+8:j+16])[0]
    z=rng(url,z64,z64+55); cds,cdo=struct.unpack("<Q",z[40:48])[0],struct.unpack("<Q",z[48:56])[0]
    c=rng(url,cdo,cdo+cds-1); out={}; p=0
    while c[p:p+4]==b"PK\x01\x02":
        meth=struct.unpack("<H",c[p+10:p+12])[0]; crc,cs,us=struct.unpack("<III",c[p+16:p+28]); fl,xl,cl=struct.unpack("<HHH",c[p+28:p+34]); off=struct.unpack("<I",c[p+42:p+46])[0]
        name=c[p+46:p+46+fl].decode(); x=c[p+46+fl:p+46+fl+xl]; q=0
        while q+4<=len(x):
            hid,hl=struct.unpack("<HH",x[q:q+4]); d=x[q+4:q+4+hl]
            if hid==1:
                v=[struct.unpack("<Q",d[t:t+8])[0] for t in range(0,len(d)-len(d)%8,8)]; i=0
                if us==0xFFFFFFFF: us=v[i]; i+=1
                if cs==0xFFFFFFFF: cs=v[i]; i+=1
                if off==0xFFFFFFFF: off=v[i]; i+=1
            q+=4+hl
        out[os.path.basename(name)]=(meth,crc,cs,us,off); p+=46+fl+xl+cl
    return url,out
def get(job):
    url,name,(meth,crc,cs,us,off)=job; dst=f"{OUT}/{name}"
    if os.path.exists(dst) and os.path.getsize(dst)==us: return name,"cached"
    h=rng(url,off,off+29); fl,xl=struct.unpack("<HH",h[26:30]); start=off+30+fl+xl
    buf=bytearray(); pos=start; end=start+cs-1; CH=8<<20
    while pos<=end:
        b=rng(url,pos,min(pos+CH-1,end)); buf+=b; pos+=len(b)
    data=zlib.decompress(bytes(buf),-15) if meth==8 else bytes(buf)
    ok=(zlib.crc32(data)==crc and len(data)==us)
    if ok: open(dst,"wb").write(data)
    return name,f"crc_ok={ok} size={len(data)}"
jobs=[]
for k in range(1,7):
    url,lst=cd(k)
    for t in (1,2,3):
        n=f"S{k}_Day1_Session1_Task{t}_Trial2.mat"; jobs.append((url,n,lst[n]))
print("jobs",len(jobs),"compressed MB",sum(j[2][2] for j in jobs)/1e6,flush=True)
with ThreadPoolExecutor(3) as ex:
    for n,r in ex.map(get,jobs): print(n,r,flush=True)
print("TRIAL2_DONE",flush=True)
```

### fc_s18_features.py
```python
"""FC independent feature extraction for CEMHSEY (written from REPORT.md method text, not from author code).
Per file: QC stats; preprocessing (Butterworth-4 20-500 Hz, 50 Hz harmonic notches Q=10, bad channels mean+-3SD of raw RMS);
plateau = 0.25 s moving-average force >= 0.8*p95; 250 ms non-overlapping EMG windows inside plateau;
per-window per-channel RMS for two filter variants (causal lfilter like PreProcess.m = 'c', zero-phase = 'z').
Read-only on the data."""
import numpy as np, scipy.io as sio, scipy.signal as ss, sys, os, re, json, glob
from concurrent.futures import ProcessPoolExecutor
FS, FSF, WIN = 2048.0, 200.0, 0.25
BASE = "/workspace/datasets/cemhsey/raw-data"; OUT = os.environ.get("FC_OUT", "/workspace/fc_check/s18_r1/scratch/feat")
def filters():
    sos = ss.butter(4, [20, 500], btype="bandpass", fs=FS, output="sos")
    notches = [ss.iirnotch(f, 10, fs=FS) for f in range(50, 501, 50)]
    return sos, notches
def proc(path):
    name = os.path.basename(path)[:-4]; out = f"{OUT}/{name}.npz"
    if os.path.exists(out): return name, "cached"
    d = sio.loadmat(path, squeeze_me=True); emg = np.asarray(d["data_sEMG"], float); force = np.asarray(d["data_force"], float).ravel()
    mvc = float(d["MVC"])
    qc = dict(n_force=len(force), nonzero_emg_frac=float(np.mean(emg != 0)), emg_shape=list(emg.shape),
              finite=bool(np.isfinite(emg).all() and np.isfinite(force).all()), mvc=mvc)
    raw_rms = np.sqrt(np.mean(emg ** 2, axis=1)); nz = raw_rms[raw_rms != 0]
    m, s = nz.mean(), nz.std(ddof=1)
    good = (raw_rms != 0) & (raw_rms <= m + 3 * s) & (raw_rms > max(m - 3 * s, 0))
    sos, notches = filters(); res = {}
    for tag in ("c", "z"):
        if tag == "c":
            y = ss.sosfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.lfilter(b, a, y, axis=1)
        else:
            y = ss.sosfiltfilt(sos, emg, axis=1)
            for b, a in notches: y = ss.filtfilt(b, a, y, axis=1)
        res[tag] = y
    # force plateau
    k = int(round(WIN * FSF)); fsm = np.convolve(force, np.ones(k) / k, mode="same")
    thr = 0.8 * np.percentile(fsm, 95); pl = fsm >= thr
    # longest contiguous run (sensitivity) and all-samples (literal)
    idx = np.flatnonzero(pl); runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1) if idx.size else [idx]
    lr = max(runs, key=len) if idx.size else idx
    wl = int(round(WIN * FS)); nwin_total = emg.shape[1] // wl
    def wins(mask_f):
        sel = []
        for w in range(nwin_total):
            t0, t1 = w * wl / FS, (w + 1) * wl / FS
            i0, i1 = int(np.floor(t0 * FSF)), int(np.ceil(t1 * FSF))
            if i1 <= len(mask_f) and mask_f[i0:i1].all(): sel.append(w)
        return np.array(sel, int)
    lrmask = np.zeros_like(pl); lrmask[lr] = True
    W_all, W_lr = wins(pl), wins(lrmask)
    def wrms(y, W): return np.stack([np.sqrt(np.mean(y[:, w * wl:(w + 1) * wl] ** 2, axis=1)) for w in W], 0) if len(W) else np.zeros((0, emg.shape[0]))
    np.savez_compressed(out, good=good, raw_rms=raw_rms, W_all=W_all, W_lr=W_lr,
                        wr_c=wrms(res["c"], W_all), wr_z=wrms(res["z"], W_all), wr_c_lr=wrms(res["c"], W_lr),
                        force_pl_mean=float(force[pl].mean()) if pl.any() else np.nan, force_p95=float(np.percentile(fsm, 95)),
                        force_lr_mean=float(force[lr].mean()) if lr.size else np.nan, qc=json.dumps(qc))
    return name, f"ok nwin={len(W_all)} lr={len(W_lr)} good={good.sum()} nforce={len(force)}"
if __name__ == "__main__":
    if len(sys.argv) > 2:
        assert os.environ.get("FC_OUT") == sys.argv[2], "set FC_OUT=<outdir> too"; os.makedirs(sys.argv[2], exist_ok=True)
        files = sorted(glob.glob(f"{sys.argv[1]}/*.mat"))
    else:
        files = sorted(glob.glob(f"{BASE}/S*/*.mat"))
    with ProcessPoolExecutor(3) as ex:
        for n, r in ex.map(proc, files): print(n, r, flush=True)
```

### fc_s18_analysis.py
```python
"""FC independent analysis of CEMHSEY drift claims (session 18 REPORT.md A2). Uses features from fc_s18_features.py.
Definitions implemented from the REPORT text (literal reading = PRIMARY), with a sensitivity sweep over ambiguous choices.
Outputs JSON + text to fc_out/."""
import numpy as np, glob, os, re, json, itertools, sys
from scipy import stats
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score
FEAT = "/workspace/fc_check/s18_r1/scratch/feat"; T2 = "/workspace/fc_check/s18_r1/scratch/feat_trial2"
OUT = "/workspace/fc_check/s18_r1/fc_out"; os.makedirs(OUT, exist_ok=True)
rx = re.compile(r"S(\d+)_Day(\d+)_Session(\d+)_Task(\d+)_Trial(\d+)")
def load(d):
    F = {}
    for p in sorted(glob.glob(f"{d}/*.npz")):
        s, day, ses, task, tr = map(int, rx.search(p).groups()); z = np.load(p)
        F[(s, day, ses, task, tr)] = {k: z[k] for k in z.files}; F[(s, day, ses, task, tr)]["qc"] = json.loads(str(z["qc"]))
    return F
F = load(FEAT); F2 = load(T2) if os.path.isdir(T2) else {}
R = {"n_files": len(F)}
# ---------- (1) QC ----------
qc = {"%d_%d_%d_%d_%d" % k: v["qc"] for k, v in F.items()}
bad = [k for k, q in qc.items() if q["n_force"] < 3000 or q["nonzero_emg_frac"] < 0.5 or not q["finite"] or q["emg_shape"] != [320, 61500]]
R["force_len_outside_6016_6048"] = {k: q["n_force"] for k, q in qc.items() if not (6016 <= q["n_force"] <= 6048)}
R["nonzero_frac_range_kept"] = [min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad), max(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)]
R["qc_flagged"] = {k: qc[k] for k in bad}
R["files_per_subject"] = {s: sum(1 for k in F if k[0] == s) for s in range(1, 7)}
R["files_per_subject_session1"] = {s: sum(1 for k in F if k[0] == s and k[2] == 1) for s in range(1, 7)}
R["days_per_subject_s1"] = {s: {d: sorted(k[3] for k in F if k[0] == s and k[1] == d and k[2] == 1) for d in range(1, 12)} for s in range(1, 7)}
R["n_force_range_ok_files"] = [min(q["n_force"] for k, q in qc.items() if k not in bad), max(q["n_force"] for k, q in qc.items() if k not in bad)]
R["nonzero_frac_min_ok_files"] = min(q["nonzero_emg_frac"] for k, q in qc.items() if k not in bad)
EXCL = {tuple(map(int, k.split("_"))) for k in bad}
R["n_analysed_session1"] = sum(1 for k in F if k[2] == 1 and k not in EXCL)
R["n_analysed_all"] = sum(1 for k in F if k not in EXCL)
# ---------- metric primitives ----------
def file_rms(wr, agg):  # wr: windows x channels
    return np.sqrt(np.mean(wr ** 2, 0)) if agg == "rms" else np.median(wr, 0)
def rms_dlog(a, b): return float(np.median(np.abs(np.log(a / b))))
def gain_log(a, b): return float(np.median(np.log(a / b)))
def zs(X, Y, mode):
    if mode == "window":
        f = lambda Z: (Z - Z.mean(1, keepdims=True)) / Z.std(1, keepdims=True)
        return f(X), f(Y)
    if mode == "feature":
        P = np.vstack([X, Y]); m, s = P.mean(0), P.std(0); s[s == 0] = 1
        return (X - m) / s, (Y - m) / s
    return X, Y
def mmd2(X, Y, bw=1.0, unbiased=True):
    P = np.vstack([X, Y]); D = ((P[:, None, :] - P[None, :, :]) ** 2).sum(-1)
    med = np.median(D[np.triu_indices(len(P), 1)]); g = 1.0 / (2 * (bw ** 2) * (med / 2)) if False else 1.0 / ((bw ** 2) * med)
    K = np.exp(-g * D); n, m = len(X), len(Y); Kxx, Kyy, Kxy = K[:n, :n], K[n:, n:], K[:n, n:]
    if unbiased:
        return float((Kxx.sum() - np.trace(Kxx)) / (n * (n - 1)) + (Kyy.sum() - np.trace(Kyy)) / (m * (m - 1)) - 2 * Kxy.mean())
    return float(Kxx.mean() + Kyy.mean() - 2 * Kxy.mean())
# NOTE bandwidth: k(x,y)=exp(-||x-y||^2 / (bw^2 * median(||x-y||^2)))  i.e. 2*sigma^2 = median squared distance (median heuristic)
def auc_lto(ref, cur, pooled=True):
    """ref, cur: dict task -> windows x features. Leave-one-task-out shrinkage LDA."""
    tasks = sorted(set(ref) & set(cur)); scores, labels, fold = [], [], []
    if len(tasks) < 2: return np.nan
    for t in tasks:
        tr = [u for u in tasks if u != t]
        Xtr = np.vstack([ref[u] for u in tr] + [cur[u] for u in tr]); ytr = np.r_[[0] * sum(len(ref[u]) for u in tr), [1] * sum(len(cur[u]) for u in tr)]
        clf = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto").fit(Xtr, ytr)
        Xte = np.vstack([ref[t], cur[t]]); yte = np.r_[[0] * len(ref[t]), [1] * len(cur[t])]; s = clf.decision_function(Xte)
        scores.append(s); labels.append(yte); fold.append(roc_auc_score(yte, s))
    return float(roc_auc_score(np.concatenate(labels), np.concatenate(scores))) if pooled else float(np.mean(fold))
# ---------- comparison engine ----------
def wr_key(V): return {"c": "wr_c", "z": "wr_z", "c_lr": "wr_c_lr"}[V["filt"]]
def chans(keys, V):
    g = np.ones(320, bool)
    for k in keys: g &= F[k]["good"]
    return g
def compare(s, dA, dB, V, sesA=1, sesB=1):
    """returns dict of metrics for subject s, day dA (cur) vs dB (ref); per task then aggregated over tasks."""
    tA = {k[3]: k for k in F if k[0] == s and k[1] == dA and k[2] == sesA and k[4] == 1 and k not in EXCL}
    tB = {k[3]: k for k in F if k[0] == s and k[1] == dB and k[2] == sesB and k[4] == 1 and k not in EXCL}
    tasks = sorted(set(tA) & set(tB))
    if V["chan"] == "all_both_days": g = chans([tA[t] for t in tA] + [tB[t] for t in tB], V)
    per = {}; feats_ref, feats_cur = {}, {}
    for t in tasks:
        if V["chan"] == "pair": g = chans([tA[t], tB[t]], V)
        A, B = F[tA[t]][wr_key(V)][:, g], F[tB[t]][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"])
        X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), gain_log=gain_log(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), n_ch=int(g.sum()),
                      force_ratio=float(F[tA[t]]["force_pl_mean"] / F[tB[t]]["force_pl_mean"]))
        feats_ref[t], feats_cur[t] = np.log(B), np.log(A)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in tasks])) for m in ("rms_dlog", "gain_log", "mmd2")}
    out["auc"] = auc_lto(feats_ref, feats_cur) if V.get("do_auc") else np.nan
    out["tasks"] = tasks; out["per_task"] = per
    return out
def halves(s, V, src=None):
    """noise floor: first vs second half of the plateau windows of the same Day-1 Session-1 Trial-1 file, per task."""
    ks = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
    per = {}; fr, fc = {}, {}
    gall = chans(list(ks.values()), V)
    for t, k in sorted(ks.items()):
        g = F[k]["good"] if V["chan"] == "pair" else gall
        W = F[k][wr_key(V)][:, g]; h = len(W) // 2; A, B = W[:h], W[h:2 * h]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(A), np.log(B), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(b, a), mmd2=mmd2(X, Y, V["bw"], V["unb"])); fr[t], fc[t] = np.log(A), np.log(B)
    agg = np.median if V["task_agg"] == "median" else np.mean
    out = {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")}
    out["auc"] = auc_lto(fr, fc) if V.get("do_auc") else np.nan; out["per_task"] = per
    return out
def trial12(s, V):
    """same-day same-placement trial-to-trial reference: Day1 S1 Trial1 vs Trial2 (FC-fetched Trial 2)."""
    per = {}
    for t in (1, 2, 3):
        k1 = (s, 1, 1, t, 1); k2 = (s, 1, 1, t, 2)
        if k1 not in F or k1 in EXCL or k2 not in F2: continue
        g = F[k1]["good"] & F2[k2]["good"]
        A, B = F2[k2][wr_key(V)][:, g], F[k1][wr_key(V)][:, g]
        a, b = file_rms(A, V["agg"]), file_rms(B, V["agg"]); X, Y = zs(np.log(B), np.log(A), V["z"])
        per[t] = dict(rms_dlog=rms_dlog(a, b), mmd2=mmd2(X, Y, V["bw"], V["unb"]), force_ratio=float(F2[k2]["force_pl_mean"] / F[k1]["force_pl_mean"]))
    if not per: return None
    agg = np.median if V["task_agg"] == "median" else np.mean
    return {m: float(agg([per[t][m] for t in per])) for m in ("rms_dlog", "mmd2")} | {"per_task": per}
def summ(x): x = np.asarray(x, float); return dict(n=int(len(x)), median=float(np.median(x)), min=float(x.min()), max=float(x.max()))
def run(V, label):
    res = {"V": V, "vs_day1": {}, "vs_prev": {}, "floor": {}, "trial12": {}}
    for s in range(1, 7):
        res["floor"][s] = halves(s, V)
        t12 = trial12(s, V) if F2 else None
        if t12: res["trial12"][s] = t12
        for d in range(2, 12):
            res["vs_day1"][(s, d)] = compare(s, d, 1, V); res["vs_prev"][(s, d)] = compare(s, d, d - 1, V)
    S = {}
    for kind in ("vs_day1", "vs_prev"):
        for m in ("rms_dlog", "mmd2", "auc"):
            vals = [v[m] for v in res[kind].values()]
            if not np.all(np.isnan(vals)): S[f"{kind}_{m}"] = summ(vals)
        for grp, ss in (("S1-S3", (1, 2, 3)), ("S4-S6", (4, 5, 6))):
            for m in ("rms_dlog", "mmd2"):
                S[f"{kind}_{grp}_{m}"] = summ([v[m] for k, v in res[kind].items() if k[0] in ss])
    for m in ("rms_dlog", "mmd2", "auc"):
        vals = [res["floor"][s][m] for s in range(1, 7)]
        if not np.all(np.isnan(vals)): S[f"floor_{m}"] = summ(vals)
    if res["trial12"]:
        for m in ("rms_dlog", "mmd2"): S[f"trial12_{m}"] = summ([res["trial12"][s][m] for s in res["trial12"]])
    S["per_subject"] = {}
    for s in range(1, 7):
        days = list(range(2, 12)); r = [res["vs_day1"][(s, d)]["rms_dlog"] for d in days]; mm = [res["vs_day1"][(s, d)]["mmd2"] for d in days]
        S["per_subject"][s] = dict(median_rms_dlog=float(np.median(r)), median_mmd2=float(np.median(mm)), floor_rms_dlog=res["floor"][s]["rms_dlog"],
                                   n_days_le_own_floor=int(sum(x <= res["floor"][s]["rms_dlog"] for x in r)), rms_series=[round(x, 4) for x in r], mmd2_series=[round(x, 4) for x in mm])
    allv = [v["rms_dlog"] for v in res["vs_day1"].values()]
    S["n_subjectdays_le_pooled_floor_median"] = int(sum(x <= S["floor_rms_dlog"]["median"] for x in allv))
    S["n_subjectdays_le_floor_max"] = int(sum(x <= S["floor_rms_dlog"]["max"] for x in allv))
    S["subject_level_median_of_medians_rms_dlog"] = float(np.median([S["per_subject"][s]["median_rms_dlog"] for s in range(1, 7)]))
    return res, S
def trend(series_by_subject):
    """Spearman (asymptotic + permutation) and Mann-Kendall vs day 2..11 for each subject."""
    rng = np.random.default_rng(18); out = {}; days = np.arange(2, 12)
    for s, y in series_by_subject.items():
        y = np.asarray(y); rho, p = stats.spearmanr(days, y)
        perm = np.array([stats.spearmanr(days, rng.permutation(y))[0] for _ in range(20000)]); pp = float((np.sum(np.abs(perm) >= abs(rho) - 1e-12) + 1) / (len(perm) + 1))
        tau, ptau = stats.kendalltau(days, y)  # Mann-Kendall S-test == Kendall tau vs time (no ties in time)
        out[s] = dict(rho=float(rho), p_asym=float(p), p_perm=pp, mk_tau=float(tau), mk_p=float(ptau))
    return out
def holm(ps):
    idx = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for r, i in enumerate(idx): run = max(run, min(1, (m - r) * ps[i])); adj[i] = run
    return adj
if __name__ == "__main__":
    PRIMARY = dict(filt="c", agg="rms", chan="all_both_days", z="window", bw=1.0, unb=True, task_agg="median", do_auc=True)
    res, S = run(PRIMARY, "primary"); R["primary"] = S
    # force ratio rows vs day 1
    fr = [(s, d, t, v["force_ratio"]) for (s, d), c in res["vs_day1"].items() for t, v in c["per_task"].items()]
    dev = np.array([abs(x[3] - 1) for x in fr])
    R["force"] = dict(n_rows=len(fr), n_gt10=int((dev > 0.10).sum()), rows_gt10=[(s, d, t, round(r, 3)) for s, d, t, r in fr if abs(r - 1) > 0.10],
                      median_absdev=float(np.median(dev)), max_absdev=float(dev.max()),
                      s6_day1_force={t: float(F[(6, 1, 1, t, 1)]["force_pl_mean"]) for t in (1, 2, 3)},
                      s6_matched_rows_median_rms_dlog=float(np.median([v["rms_dlog"] for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10])),
                      s6_matched_rows=[(d, t) for (s, d), c in res["vs_day1"].items() if s == 6 for t, v in c["per_task"].items() if abs(v["force_ratio"] - 1) <= 0.10],
                      s6_day11_task2=res["vs_day1"][(6, 11)]["per_task"][2])
    # trends
    tr_r = trend({s: S["per_subject"][s]["rms_series"] for s in range(1, 7)}); tr_m = trend({s: S["per_subject"][s]["mmd2_series"] for s in range(1, 7)})
    ps = np.array([tr_r[s]["p_asym"] for s in range(1, 7)] + [tr_m[s]["p_asym"] for s in range(1, 7)])
    R["trend"] = dict(rms=tr_r, mmd2=tr_m, holm12=dict(zip([f"S{s}_rms" for s in range(1, 7)] + [f"S{s}_mmd2" for s in range(1, 7)], holm(ps).round(4).tolist())),
                      bonf12=(np.minimum(ps * 12, 1)).round(4).tolist(), holm6_rms=holm(ps[:6]).round(4).tolist(),
                      crit_rho_n10={str(a): float(next(r for r in np.arange(0.30, 1.0, 0.0005) if 2 * stats.t.sf(r * np.sqrt(8 / (1 - r * r)), 8) < a)) for a in (0.05, 0.05 / 6, 0.05 / 12)})
    # power: true linear trend with day-to-day noise matched to S1/S3/S4 detrended residual SD
    rng = np.random.default_rng(7); days = np.arange(2, 12); pw = {}
    resid = np.concatenate([np.asarray(S["per_subject"][s]["rms_series"]) - np.polyval(np.polyfit(days, S["per_subject"][s]["rms_series"], 1), days) for s in (1, 3, 4)])
    sd = float(resid.std(ddof=1))
    for slope_total in (0.05, 0.1, 0.2, 0.4):  # total rise in rms_dlog over days 2-11
        hits = 0
        for _ in range(4000):
            y = slope_total * (days - 2) / 9 + rng.normal(0, sd, 10); hits += stats.spearmanr(days, y)[1] < 0.05
        pw[slope_total] = hits / 4000
    R["power"] = dict(resid_sd=sd, power_at_alpha05_by_total_rise=pw)
    # sensitivity sweep (no AUC except where noted)
    sweep = {}
    for filt, agg, chan, z, bw, unb, ta in itertools.product(("c", "z", "c_lr"), ("rms", "median"), ("all_both_days", "pair"), ("window", "feature", "none"), (1.0,), (True,), ("median", "mean")):
        V = dict(filt=filt, agg=agg, chan=chan, z=z, bw=bw, unb=unb, task_agg=ta, do_auc=False)
        _, s2 = run(V, "sw")
        sweep["|".join(map(str, V.values()))] = {k: s2[k] for k in ("vs_day1_rms_dlog", "vs_day1_mmd2", "floor_rms_dlog", "floor_mmd2", "vs_prev_rms_dlog", "vs_prev_mmd2")} | {"S6": s2["per_subject"][6]["median_rms_dlog"]}
    for bw in (0.5, 2.0):
        for unb in (True, False):
            V = dict(PRIMARY, bw=bw, unb=unb, do_auc=False); _, s2 = run(V, "bw")
            sweep[f"bw={bw}|unbiased={unb}"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2", "vs_prev_mmd2")}
    V = dict(PRIMARY, unb=False, do_auc=False); _, s2 = run(V, "biased"); sweep["biased_bw1"] = {k: s2[k] for k in ("vs_day1_mmd2", "floor_mmd2")}
    R["sweep"] = sweep
    # AUC alternative: mean of fold AUCs; and z-scored features
    def auc_alt(pooled):
        vals = []
        for s in range(1, 7):
            for d in range(2, 12):
                tA = {k[3]: k for k in F if k[0] == s and k[1] == d and k[2] == 1 and k[4] == 1 and k not in EXCL}
                tB = {k[3]: k for k in F if k[0] == s and k[1] == 1 and k[2] == 1 and k[4] == 1 and k not in EXCL}
                g = chans(list(tA.values()) + list(tB.values()), PRIMARY)
                vals.append(auc_lto({t: np.log(F[tB[t]]["wr_c"][:, g]) for t in tB if t in tA}, {t: np.log(F[tA[t]]["wr_c"][:, g]) for t in tA if t in tB}, pooled))
        return summ(vals)
    R["auc_mean_of_folds"] = auc_alt(False)
    json.dump(R, open(f"{OUT}/fc_results.json", "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    # per subject-day primary table
    with open(f"{OUT}/fc_per_subjectday.csv", "w") as fh:
        fh.write("subject,kind,day,tasks,rms_dlog,gain_log,mmd2,auc\n")
        for kind in ("vs_day1", "vs_prev"):
            for (s, d), v in sorted(res[kind].items()):
                fh.write(f"{s},{kind},{d},{''.join(map(str, v['tasks']))},{v['rms_dlog']:.6f},{v['gain_log']:.6f},{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s in range(1, 7):
            v = res["floor"][s]; fh.write(f"{s},floor_halves,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},{v['auc']:.6f}\n")
        for s, v in res["trial12"].items(): fh.write(f"{s},trial1_vs_trial2_day1,1,,{v['rms_dlog']:.6f},,{v['mmd2']:.6f},\n")
    print(json.dumps({k: R[k] for k in R if k != "sweep"}, indent=1, default=str)[:20000])
```

### fc_s6_sensitivity.py
```python
"""FC: per-subject Spearman/Kendall + Holm(12) across pipeline variants, trial1-vs-trial2 reference per variant."""
import itertools, json, numpy as np
from scipy import stats
import fc_s18_analysis as A
out = {}
days = np.arange(2, 12)
for filt, agg, ta, z in itertools.product(("c", "z", "c_lr"), ("rms", "median"), ("median", "mean"), ("window", "none")):
    V = dict(filt=filt, agg=agg, chan="all_both_days", z=z, bw=1.0, unb=True, task_agg=ta, do_auc=False)
    res, S = A.run(V, "s6")
    ps, rows = [], {}
    for m in ("rms_dlog", "mmd2"):
        for s in range(1, 7):
            y = [res["vs_day1"][(s, d)][m] for d in days]; r, p = stats.spearmanr(days, y); kt = stats.kendalltau(days, y)
            rows[f"S{s}_{m}"] = dict(rho=round(float(r), 3), p=round(float(p), 4), tau=round(float(kt.statistic), 3), p_mk=round(float(kt.pvalue), 4), median=round(float(np.median(y)), 4)); ps.append(p)
    hol = A.holm(np.array(ps)); 
    for k, h in zip(rows, hol): rows[k]["holm12"] = round(float(h), 4)
    out["|".join(map(str, V.values()))] = dict(trend=rows, floor=S["floor_rms_dlog"], trial12=S.get("trial12_rms_dlog"), trial12_mmd2=S.get("trial12_mmd2"),
        vs_day1=S["vs_day1_rms_dlog"], vs_day1_mmd2=S["vs_day1_mmd2"], floor_mmd2=S["floor_mmd2"], le_floor_med=S["n_subjectdays_le_pooled_floor_median"], le_floor_max=S["n_subjectdays_le_floor_max"],
        le_own=sum(S["per_subject"][s]["n_days_le_own_floor"] for s in range(1, 7)),
        le_trial12_own=sum(sum(x <= res["trial12"][s]["rms_dlog"] for x in S["per_subject"][s]["rms_series"]) for s in res["trial12"]),
        trial12_per_subj={s: round(res["trial12"][s]["rms_dlog"], 4) for s in res["trial12"]})
json.dump(out, open("fc_out/fc_s6_sensitivity.json", "w"), indent=1, default=float)
for k, v in out.items():
    t = v["trend"]
    print(k, "S6 rms rho/p/holm", t["S6_rms_dlog"]["rho"], t["S6_rms_dlog"]["p"], t["S6_rms_dlog"]["holm12"], "| S6 mmd2", t["S6_mmd2"]["rho"], t["S6_mmd2"]["holm12"],
          "| medians", [t[f"S{s}_rms_dlog"]["median"] for s in range(1, 7)], "| floor", round(v["floor"]["median"], 4), "t12", round(v["trial12"]["median"], 4), "vsd1", round(v["vs_day1"]["median"], 4),
          "le_med", v["le_floor_med"], "le_max", v["le_floor_max"], "le_own", v["le_own"], "le_t12own", v["le_trial12_own"], "mmd2 vs/fl/t12", round(v["vs_day1_mmd2"]["median"],3), round(v["floor_mmd2"]["median"],3), round(v["trial12_mmd2"]["median"],3))
```

### fc_on_author_csv.py
```python
"""FC: recompute report-level statistics from the author's own per_day.csv (no pandas)."""
import csv, json, numpy as np
from scipy import stats
rows=[{k:(float(v) if k not in('kind',) else v) for k,v in r.items()} for r in csv.DictReader(open('src/results_copy/cemhsey/per_day.csv'))]
S=json.load(open('src/results_copy/cemhsey/summary.json'))
sel=lambda kind,**kw:[r for r in rows if r['kind']==kind and all(r[k]==v for k,v in kw.items())]
fl={int(r['subject']):r for r in sel('within_trial_halves')}; v=sel('vs_day1'); pv=sel('vs_prev_day')
A=lambda L,m:np.array([r[m] for r in L])
print("kinds",{k:sum(r['kind']==k for r in rows) for k in set(r['kind'] for r in rows)})
print("floor rms per subj",{s:round(r['rms_dlog'],4) for s,r in fl.items()}); print("floor mmd2",{s:round(r['mmd2'],3) for s,r in fl.items()})
print("floor map_r",{s:round(r['map_r'],4) for s,r in fl.items()},"summary",S['within_trial_halves']['map_r'])
fr=np.array([r['rms_dlog'] for r in fl.values()]); fm=np.median(fr)
x=A(v,'rms_dlog'); i=x.argmin(); print("vs_day1 n",len(x),"median",np.median(x),"min",x[i],(v[i]['subject'],v[i]['day']),"max",x.max())
print("n <= pooled floor median",(x<=fm).sum(),"; n <= floor max",(x<=fr.max()).sum())
print("<= own-subject floor",[(int(r['subject']),int(r['day']),round(r['rms_dlog'],4)) for r in v if r['rms_dlog']<=fl[int(r['subject'])]['rms_dlog']])
print("<= 2x own floor n",sum(r['rms_dlog']<=2*fl[int(r['subject'])]['rms_dlog'] for r in v))
print("mmd2 <= floor max",[(int(r['subject']),int(r['day'])) for r in v if r['mmd2']<=max(f['mmd2'] for f in fl.values())])
ps,names=[],[]
for m in ['rms_dlog','mmd2']:
    for s in range(1,7):
        L=sorted(sel('vs_day1',subject=float(s)),key=lambda r:r['day']); d=A(L,'day'); y=A(L,m)
        r,p=stats.spearmanr(d,y); kt=stats.kendalltau(d,y); ps.append(p); names.append(f'S{s}_{m}')
        print(f"S{s} {m} n={len(y)} rho={r:.3f} p={p:.4f} kendall_tau={kt.statistic:.3f} p={kt.pvalue:.4f} median={np.median(y):.4f}")
ps=np.array(ps); o=np.argsort(ps); holm=np.empty(12); run=0
for k,j in enumerate(o): run=max(run,(12-k)*ps[j]); holm[j]=min(1,run)
print("holm12",dict(zip(names,holm.round(4)))); print("bonf12",dict(zip(names,np.minimum(1,ps*12).round(4))))
L=sorted(sel('vs_day1',subject=6.0),key=lambda r:r['day']); print("S6 rms series",[round(r['rms_dlog'],3) for r in L]); print("S6 gain series",[round(r['gain_log'],3) for r in L])
for nm,cond in [("S1-S3",lambda r:r['subject']<=3),("S4-S6",lambda r:r['subject']>3)]:
    Ls=[r for r in v if cond(r)]; print(nm,len(Ls),{m:round(float(np.median(A(Ls,m))),4) for m in ['rms_dlog','mmd2','map_r']})
fmm=np.median([r['mmd2'] for r in fl.values()]); print("ratios rms",np.median(x)/fm,"mmd2",np.median(A(v,'mmd2'))/fmm)
print("subject-level median of per-subject medians",np.median([np.median([r['rms_dlog'] for r in v if r['subject']==s]) for s in range(1,7)]))
print("vs_prev n",len(pv),"rms med/min/max",np.median(A(pv,'rms_dlog')),A(pv,'rms_dlog').min(),A(pv,'rms_dlog').max(),"mmd2",np.median(A(pv,'mmd2')),"auc min",A(pv,'auc').min())
print("auc vs_day1 min",A(v,'auc').min(),"n>=0.9995",(A(v,'auc')>=0.9995).sum(),"auc_shape min",A(v,'auc_shape').min(),"n>=0.9995",(A(v,'auc_shape')>=0.9995).sum())
print("floor auc",{s:round(r['auc'],3) for s,r in fl.items()})
for s in (1,3,4): print("S%d vs_day1 med %.4f vs_prev med %.4f"%(s,np.median([r['rms_dlog'] for r in v if r['subject']==s]),np.median([r['rms_dlog'] for r in pv if r['subject']==s])))
print("mmd2 range per subject",{s:(round(min(r['mmd2'] for r in v if r['subject']==s),3),round(max(r['mmd2'] for r in v if r['subject']==s),3)) for s in range(1,7)})
```

### fc_force_align.py
```python
"""FC: which force sampling rate aligns force with the EMG envelope? 200 Hz fixed vs len/30 s (author)."""
import numpy as np, scipy.io as sio, scipy.signal as ss
B="/workspace/datasets/cemhsey/raw-data"
for n in ["S5/S5_Day1_Session1_Task3_Trial1","S5/S5_Day3_Session1_Task3_Trial1","S4/S4_Day1_Session1_Task3_Trial1","S4/S4_Day10_Session1_Task3_Trial1","S1/S1_Day1_Session1_Task3_Trial1"]:
    d=sio.loadmat(f"{B}/{n}.mat",squeeze_me=True); e=np.asarray(d["data_sEMG"],float); f=np.asarray(d["data_force"],float).ravel()
    sos=ss.butter(4,[20,500],btype="bandpass",fs=2048,output="sos"); y=ss.sosfilt(sos,e,axis=1)
    env=np.sqrt(np.mean(y[:, :61500].reshape(320,-1,205)**2,axis=2)).mean(0)  # ~0.1 s bins
    t=(np.arange(len(env))+0.5)*205/2048
    res={}
    for lab,fs in [("200Hz",200.0),("len/30",len(f)/30.0)]:
        tf=np.arange(len(f))/fs; fi=np.interp(t,tf,f,right=np.nan); ok=~np.isnan(fi)
        res[lab]=round(float(np.corrcoef(env[ok],fi[ok])[0,1]),4)
    # best lag/rate search
    best=max(((np.corrcoef(env, np.interp(t,np.arange(len(f))/fs,f))[0,1],fs) for fs in np.arange(180,240,0.5)))
    print(n, "n_force",len(f), res, "best fs %.1f r=%.4f"%(best[1],best[0]))
```

### fc_plateau_shift.py
```python
"""FC: effect of the author's force-rate assumption (len/30 s) vs ~200 Hz on plateau windows, using the author's own
extract() code imported read-only from the scratch copy (no modification), with the plateau rate swapped."""
import sys, numpy as np, scipy.io as sio
sys.path.insert(0, "src/scripts_copy"); import cemhsey_drift as C
from scipy import signal
B = "/workspace/datasets/cemhsey/raw-data"
for n in ["S5/S5_Day1_Session1_Task3_Trial1", "S5/S5_Day3_Session1_Task3_Trial1", "S4/S4_Day1_Session1_Task3_Trial1", "S1/S1_Day1_Session1_Task3_Trial1"]:
    m = sio.loadmat(f"{B}/{n}.mat"); raw = np.asarray(m["data_sEMG"], float); force = np.asarray(m["data_force"], float).ravel()
    sos = signal.butter(4, [20, 500], btype="bandpass", fs=2048, output="sos"); x = signal.sosfilt(sos, raw, axis=1)
    b, a = signal.iircomb(2048 / 41, 10, ftype="notch", fs=2048); x = signal.lfilter(b, a, x, axis=1)
    good = ~C.bad_channels(raw); R = {}
    for lab, fsf in [("author_len/30", len(force) / 30.0), ("200Hz", 200.0)]:
        t0, t1, _ = C.plateau(force, fsf); i0, i1 = int(np.ceil(t0 * 2048)), int(np.floor(t1 * 2048)); nw = (i1 - i0) // 512
        seg = x[:, i0:i0 + nw * 512].reshape(320, nw, 512); R[lab] = (t0, t1, np.median(np.sqrt(np.mean(seg ** 2, 2)), 1))
    d = np.log(R["author_len/30"][2][good] / R["200Hz"][2][good])
    print(n, "author %.2f-%.2f s, 200Hz %.2f-%.2f s; ln RMS(author/200Hz): median %.4f, median|.| %.4f" % (R["author_len/30"][0], R["author_len/30"][1], R["200Hz"][0], R["200Hz"][1], np.median(d), np.median(np.abs(d))))
```
