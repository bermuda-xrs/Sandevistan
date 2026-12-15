# ULTRA-MoCap (figshare article 28751156) download log — session 18, 2026-12-01

Default curl UA (curl/8.14.1), no browser UA, one honest attempt each, no retry:
- GET https://api.figshare.com/v2/articles/28751156 -> HTTP 403 (nginx-style HTML body, 118 B) -> meta/art_28751156.json
- GET https://api.figshare.com/v2/articles/28751156/files -> HTTP 403, `server: awselb/2.0` -> meta/art_28751156_files.json, headers meta/files.hdr
Result: file list/sizes unavailable, so nothing was downloaded (the task requires recording the total before downloading). Not retried.
Fallback (per exo-failures 2026-11-22 00:05 lesson): Charlie downloads via browser and drops files in /workspace/datasets/ultra-mocap/raw-data/.
