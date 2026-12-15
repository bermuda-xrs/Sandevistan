# BLOCKED (partial): ULTRA-MoCap download (figshare article 28751156)

**What:** Part (b) needs the ULTRA-MoCap files. Nothing could be listed or downloaded from this box.

**Why:** I made one honest request per endpoint with the default `curl/8.14.1` User-Agent and no spoofing or retries:
- `GET https://api.figshare.com/v2/articles/28751156` returned HTTP 403 with an HTML "403 Forbidden" body.
- `GET https://api.figshare.com/v2/articles/28751156/files` returned HTTP 403 with `server: awselb/2.0`.

The 403 comes from the load balancer before any file request. Since this was honest default-UA traffic, it looks
like an IP/WAF block on this box. It is not the spoofed-UA problem in exo-failures (2026-11-22 00:05). Without the file
list, sizes could not be recorded, so no file GET was attempted (TASK rule: record total before downloading).
Evidence: /workspace/datasets/ultra-mocap/DOWNLOAD_LOG.md, meta/art_28751156*.json, meta/files.hdr.

**What is ready:** `scripts/ultra_mocap_onset.py` runs the repo detectors unchanged on per-trial npz files
(`emg`, `angle`, `fs_emg`, `fs_angle`, `subject`, `session`, `trial`). It has been checked end to end on SYNTHETIC
data only (see REPORT.md section B).

**Options:**
1. Charlie downloads the article in a browser (the fallback in exo-failures) and drops the files in
   `/workspace/datasets/ultra-mocap/raw-data/`. Then a session writes the small converter (raw format -> npz;
   biceps EMG + OpenSim elbow angle) and runs the script. Cost: Charlie's time for the download, plus about 1 h of agent
   time once the format is seen.
2. Retry the figshare API from a different network/IP. That needs Charlie's approval and is not done here.
3. Drop ULTRA-MoCap and use another CC BY elbow-angle + EMG set (needs Researchy/FC licence check). Cost: a new search.

Recommendation: option 1.
