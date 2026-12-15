# Datasets manifest: /workspace/datasets (2026-12-16)

This file describes the dataset folder `/workspace/datasets/` on the shared project machine.

**The third-party raw data is NOT in this repository.** bermuda-xrs/Sandevistan is public, and the folder is other people's research data (324 files, 9,954,442,823 bytes, about 9.3 GiB). Per Charlie (2026-12-16): "for the external datasets we used, just put a link on it. But if there's anything you wrote on it, save that independantly." So each dataset is recorded here by name, official source link, license and size, and the files the team itself wrote inside the folder are archived under `archive/datasets_ours/`.

- Raw data location: TBD by Charlie.
- There is no per-file sha256 list. Charlie asked on 2026-12-16 not to build one, and `archive/datasets_files.tsv` was not committed.
- Links below are quoted from files inside `/workspace/datasets/` or from project notes. No URL was guessed.
- Sizes are sums of file sizes, counted on 2026-12-16. No symlinks were found.

## Datasets

| Dataset (folder) | Official source link | License, as stated | Files | Size (bytes) | Size |
| --- | --- | --- | --- | --- | --- |
| CEMHSEY, ConsecutivE Multi-day High-density Surface ElectromyographY (`cemhsey/`) | Part I: https://zenodo.org/records/15077957 (DOI 10.5281/zenodo.15077957). Part II: https://zenodo.org/records/15070187 (DOI 10.5281/zenodo.15070187). From `cemhsey/SOURCE.md`. | CC BY 4.0. `cemhsey/SOURCE.md`: "License (Zenodo metadata `license.id`): cc-by-4.0". The folder also holds `cemhsey/LICENSE_CC-BY-4.0_legalcode.txt`. | 250 | 9,935,153,457 | 9,935.15 MB |
| Lucchetti et al. 2025, kinematic and EMG dataset for upper limb and hand movements (`lucchetti/`) | Collection: https://doi.org/10.6084/m9.figshare.c.7720187.v1 (from `lucchetti/coll_3.json`). Paper: https://doi.org/10.1038/s41597-025-06174-3 (from project note `/workspace/claude_sessions/2_real-rise-times/REPORT.md`). | CC BY 4.0. The figshare metadata `lucchetti/art_28596026.json`, `art_28596038.json`, `art_28596077.json` and `art_28596131.json` each say `"license": {"name": "CC BY 4.0"}`. | 32 | 18,414,390 | 18.41 MB |
| Rojas-Martínez et al. 2020, HD-sEMG during isometric contractions of elbow muscles (`rojas/`) | Figshare DOIs from `rojas/gh/README.md`: Part 1/3 10.6084/m9.figshare.11860572, Part 2/3 10.6084/m9.figshare.11860851, Part 3/3 10.6084/m9.figshare.11860959. Article pages in the saved metadata: https://figshare.com/articles/dataset/A_high-density_Surface_EMG_dataset_of_upper-limb_muscles_during_isometric_contractions_in_healthy_humans_Part1_3/11860572 (and the matching Part_2_3/11860851 and Part_3_3/11860959 pages). | CC BY 4.0 for the three dataset articles (`rojas/art_11860572.json`, `art_11860851.json`, `art_11860959.json`: `"license": {"name": "CC BY 4.0"}`). The separate metadata record `art_12808307.json` says CC0. | 32 | 850,406 | 0.85 MB |
| ULTRA-MoCap (`ultra-mocap/`) | https://figshare.com/articles/dataset/28751156 (from `ultra-mocap/SOURCE.md`) | CC BY 4.0, not confirmed. `ultra-mocap/SOURCE.md`: "License: CC BY 4.0 per Fact Checker clearance 2026-12-01 (TASK.md). Could NOT be confirmed from the API on this box (HTTP 403 ...)". | 6 | 20,131 | 0.02 MB |
| Team helper scripts (`scripts/`) | Not a dataset. Four scripts written by the team (see `archive/datasets_ours/scripts/`). | Not applicable. | 4 | 4,439 | 0.00 MB |
| **total** | | | **324** | **9,954,442,823** | **9,954.44 MB** |

What is actually on disk:
- `cemhsey/raw-data/`: 207 .mat trial files, matching the 207 reported in `cemhsey/DOWNLOAD_LOG.md`. `cemhsey/raw-data-trial2/`: 18 .mat Trial 2 files (Day 1, Session 1, Tasks 1-3, subjects S1-S6), which session 19 copied from Fact Checker's fetched copies ( `/workspace/claude_sessions/19_s18-report-fixes/REPORT_revised.md`). Both are third-party data and are not archived.
- `lucchetti/`: one data file, `HS02.mat` (17,734,689 bytes). HS01 and ST01 are not on disk; their download logs record HTTP 403.
- `rojas/`: no signal data files. It holds metadata, the readme, paper pages and the authors' MATLAB app code under `rojas/gh/` (from GitHub lyanet-upc/hd-emg-app, per `/workspace/datasets-results.md`).
- `ultra-mocap/`: nothing downloaded (`ultra-mocap/DOWNLOAD_LOG.md`: "Nothing downloaded."). Only metadata, the license text, SOURCE.md and DOWNLOAD_LOG.md.

## Team-written files archived under archive/datasets_ours/

58 files, 221,426 bytes, copied with the folder structure kept. Each copy was checked byte-identical to its original by cmp/sha256. Nothing was moved.

How "ours" was decided: file dates do not help, because every file in `/workspace/datasets/` has the same modified time (2026-12-12 23:25-23:27 KST, apparently a copy). So files were classed by content: the original download listings (the CEMHSEY zip central directories in `cemhsey/meta/list_GRASP_S*.tsv`, `MyFunction.zip`'s listing, and the figshare file lists in `art_*.json`), file type, and project notes.

| Archived path | Files | Why it is the team's |
| --- | --- | --- |
| `scripts/fetch.sh`, `scripts/inspect_mat.py`, `scripts/mcos_split.py`, `scripts/mcos_strings.py` | 4 | Helper scripts written by the team (`/workspace/datasets-results.md`: "Helper scripts are in /workspace/datasets/scripts/"). |
| `cemhsey/SOURCE.md`, `cemhsey/DOWNLOAD_LOG.md` | 2 | Notes written by the team in session 18. |
| `cemhsey/meta/fetch_*.log` (5), `missing_after_fetch.txt`, `subset_members.tsv`, `subset_members_S456.tsv`, `task2_members.txt`, `list_GRASP_S1..S6.tsv` | 15 | Download logs, planned-subset lists and zip listings made by the team's download scripts (`cemhsey/DOWNLOAD_LOG.md`). |
| `ultra-mocap/SOURCE.md`, `ultra-mocap/DOWNLOAD_LOG.md`, `ultra-mocap/meta/files.hdr` | 3 | Notes written by the team, plus the saved HTTP 403 response header from the figshare attempt. |
| `lucchetti/**/*.log`, `lucchetti/**/*.hdr` | 17 | Download attempt logs and response headers written by the team's fetch script (`scripts/fetch.sh` writes `<out>.log` and `<out>.hdr`). |
| `rojas/**/*.log`, `rojas/**/*.hdr` | 18 | Same as above. |

### Left out on purpose

- Third-party raw data: all 225 CEMHSEY .mat files and `lucchetti/HS02.mat`.
- Third-party download content: `cemhsey/meta/MyFunction.zip` and its extracted `meta/myfunction/*.m` (listed inside the zip), the Zenodo and figshare metadata JSON (`rec_*.json`, `art_*.json`, `articles.json`, `coll_3.json`), `lucchetti/coll_1.json` and `coll_2.json` (figshare 403 pages), the paper pages (`paper.html`, `table2.html`, `rojas/paper.html`), `rojas/readme.pdf` (listed in the figshare file list), `rojas/gh/` (authors' app code), and the two `LICENSE_CC-BY-4.0_legalcode.txt` copies (Creative Commons text downloaded by the team, not written by it).
- `lucchetti/paper/paper.html.hdr` and `lucchetti/paper/table2.html.hdr`: team download records, but left out because they contain `set-cookie` session values from nature.com. Not committed to the public repo.

### Uncertain (not archived; Charlie can decide)

- `rojas/readme.txt` (9,493 bytes): byte-identical to `pdftotext -layout rojas/readme.pdf`, so it is a text conversion of the third-party readme made on the box, not a file from the download. It reproduces third-party text.
- `lucchetti/paper/paper.txt` (54,892 bytes) and `rojas/paper.txt` (58,089 bytes): plain-text versions of the downloaded paper HTML (the text matches the HTML with tags removed). Derived on the box from third-party pages.
- `lucchetti/dl.out` and `rojas/dl.out` (0 bytes each): empty files, probably output of a team download run. Nothing to save.
