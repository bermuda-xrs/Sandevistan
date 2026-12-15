# FC verdict: S5 "Causal live detectors" (round 1), 2026-11-22 KST

Checked: `/workspace/claude_sessions/5_causal-detectors/REPORT.md` (plus PR_BODY.md and DONE.txt), branch `research/causal-detectors` at 5ea067a / 748d3fa (worktree `/workspace/sv-s5`), and the raw data in `out/`. **All model numbers are SYNTHETIC.** Charlie approved this check via Seren at 2026-11-22 20:25 KST.

## Method
1. **Independent script:** `check_S5.py`, output in `check_S5_out.txt`.
   - Generator: FC's own, using Philox streams. Detectors: FC's own code in `s5/fcdet.py`, written from the report's text. BOCPD was **not** reimplemented; the author's `stat_bocpd` was used for it.
   - Rest: 120 h of white noise; 3.3 h at +10% / +20% floor; 60 h of coloured noise.
   - Trials: 960 per SNR. Artefact trials: 480. Thresholds: calibrated by FC, with bootstrap CIs.
   - Arithmetic and units: pint. Counts: Clopper-Pearson or Garwood CIs.
   - The author's raw npz files were re-tallied without the author's report code.
2. **Author's scripts:** rerun on a scratch copy (`src_S5/repo`, made with `git archive 748d3fa`).
   - Rerun: `trials`, `artefact`, `equiv 0:4`, noise batches 0/1/401/719, and `report` on the author's 720 noise batches.
   - Every regenerated npz is **array-identical**. `digest.md`, `tables.md`, `report.json` and `equiv.txt` are **byte-identical** to the committed files (`src_S5/diff_author.txt`).
   - Tests: 27 research tests pass; the repo suite gives 94 passed / 7 xfailed.
3. **Sources:** FC fetched them itself. Crossref, Europe PMC and PubMed records are in `src_S5/cites/meta.json`. Full texts: PMC2945630 (Solnik), PMC5425195 (Tenan), PMC10594734 (Carvalho), arXiv 2403.18782v2, arXiv 0710.3742, PMC8173529 (Farrell & Weir, from S6), and the Springer abstract page for Staude 2001.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | Header, §2 | Nothing in `src/`, `tests/` or `scripts/` changed; no protected value changed; not pushed | VERIFIED | — | `git diff 504c035 748d3fa -- src tests scripts` is 0 lines. No remote branch contains 748d3fa | — |
| 2 | §1.1 | Row-12 gate unaffected; `detect_lead_ms` is an ungated diagnostic | VERIFIED | — | README lines 159–160 | — |
| 3 | §1.2 | Commit is exactly 100 ms after the hold; using the hold as the flag saves 100.0 ms | VERIFIED | — | `EmgParams.refine_s = 0.1`. Commit − trigger = 100.0000 ms in 2880/2880 author trials and in 100/100 FC trials run through the repo detector | — |
| 4 | §1.2, PR body | "Most of the delay is the 0.1 s refine wait"; "100 ms of the live EMG delay is the refine wait"; §4b "gains" of 117–140 ms | MISLEADING | **major** | The refine wait sits in **no controller path**. Proportional control doesn't use onset time for torque. README lines 161–162: "A triggered controller fires at the hold, so the 0.1 s refine wait is not in it." The wait exists for back-dated onset accuracy (README lines 56–57). FC sweep at 150 ms / SNR 3: refine 0.05 s gives bias +2.86, SD 16.11 ms; 0.10 s gives +1.49 / 13.36; 0.20 s gives +1.36 / 15.18. §6.8 only partly says this | Dropping the refine saves no device latency. The only latency-relevant saving is against the hold (17–40 ms), and only for a triggered controller, which isn't the default |
| 5 | §5 | Farrell & Weir 2007: "optimum about 100 ms (fast) to 125 ms (slow), linear degradation" | VERIFIED (wording) | minor | PMC8173529 abstract, verbatim. S5 does **not** tie this 100 ms to the refine wait. Per S6 #12/#13, it's a prosthesis tolerance threshold (90% of users) for an added pure EMG → motor-command delay, not an exoskeleton or refine figure | Only context; no S5 number depends on it |
| 6 | §3 | Production false alarms: trigger 0.0062/min (222; 111/111); commit 0.00011 [0.00003, 0.00028]/min (4) = 0.0067/h; +10%: 0.194 / 0.0085; +20%: 1.47 / 0.196; commits in batches 112, 624, 269, 295 | VERIFIED | — | Raw re-tally: 111/111 triggers, 2/2 commits, batches [112, 269, 295, 624]. pint: 222/36000 min = 0.00617; Garwood [3.0e-5, 2.8e-4]. FC independent (120 h): 0.0064 [0.0047, 0.0085]; +10% 0.182, +20% 1.46 | — |
| 7 | §3 | Production trigger latency 69.4 (7.1) / 60.6 (4.4) / 50.9 (2.5) ms; commit +100 | VERIFIED | — | FC independent: 70.4 (7.6) / 60.9 (4.3) / 51.2 (2.5). FC's env8_h30 trigger equals the repo trigger in 100/100 trials | — |
| 8 | §1.3, §4a | At matched white FA, CUSUM/GLR/BOCPD/rms25 save 36–40 ms; rms50 36–37; envelope/TKEO 17–33; fast families within about 1 ms; 2880/2880 detected, 0 early | VERIFIED | — | FC, own calibration: CUSUM/GLR/rms25 37.4–40.0, BOCPD 37.5–38.9, rms50 36.6–37.0, env/TKEO 17.0–33.6. Bootstrap threshold CI ≤ ±1.1 ms. 960/960 detected; FC saw 0–2 early alarms per 960, consistent with the FA rate | — |
| 9 | §4a | Held-out FA at matched thresholds 0.0051–0.0077; glr_w100 above target | VERIFIED | — | FC rest at the author's h: 0.0056–0.0076/min; all CIs overlap the author's | — |
| 10 | §1.4 | +20% floor: CUSUM ρ=2, GLR, RMS at 4.8–17/min vs 1.5; BOCPD 1.4; CUSUM ρ=3 2.1 | VERIFIED | — | FC at the author's h: 4.92–16.5 vs 1.46; BOCPD 1.50; CUSUM ρ=3 2.07 | — |
| 11 | §1.4 | Re-matched at +20% commit rate, still saves 32–38 ms (CUSUM ρ=3 36–38, BOCPD 36–37) | VERIFIED (author rerun) | minor | Byte-identical rerun; floor20c gains − 100 = 31.6–37.6. rms50 at SNR 3 is 31.6. FC did not recalibrate floor20c independently | 31.6–37.6 |
| 12 | §1.4, §4a | 5 ms / 5 SD artefact: production hold 120/480, commit 31; fast 372–435; env8_h10 141; env20_h10 309; at 10 SD 408 vs 472–479; at 30 SD all trip | VERIFIED | — | Raw re-tally is exact. FC independent: hold 116 [CI 0.20–0.28], commit 31, fast 385–440, env8_h10 148, env20 320; at 10 SD 415 / 470–479. Fisher 120 vs 141 p = 0.147; 120 vs 372 p = 5e-62 | — |
| 13 | §1.4 | "The slow 8 Hz envelope gives most of this protection" | MISLEADING | minor | True only for very short **white** transients. FC sweep: at 10 ms / 5 SD production trips 378/480 (fast 479); a 5 ms **rectangular** 5-SD spike trips production 474/480; at ≤ 2 ms it's 5–14 vs 93–253. The ordering never flips, and env8_h10 stays within 0–40 trials of production. The "one shape" caveat is disclosed in §6.3 | The production hold protects against short broadband transients only; the "120 vs 372–435" contrast depends on the 5 ms white shape |
| 14 | §4b | Commit-target thresholds fail held-out for 5/13 (2.9–3.8× target); off-target lists for mid / floor10 / floor20c; env8_h30 at h ≈ 7.7 gives 95.7–98.4 with 2 held-out alarms; 0.22 vs 0.196 | VERIFIED | — | FC's CI test on `report.json` reproduces every list exactly. 0.000389–0.0005 vs 0.000133; h = 7.644 | — |
| 15 | §4c | Rise-time latencies (production 54.4/47.7/41.1 and 103.4/82.0/59.4; CUSUM/BOCPD 13–14 → 4–5; 67–74 at 150 ms / SNR 3) | VERIFIED | — | FC's independent linear ramps are within ≤ 1.5 ms (e.g. 150 ms / SNR 5: production 80.5 vs 82.0) | — |
| 16 | §2 | 27 tests pass; repo suite 94 passed / 7 xfailed; equiv 500/500; batch regenerated bit for bit | VERIFIED | — | FC rerun gives the same; 4 batches plus every trial and artefact file are array-identical | — |
| 17 | (omitted) | Effect of the powersim zero-padding seed bug | VERIFIED (not material); unmentioned | minor | 768 of 76,105 streams collide, all `[seed,s]` = `[seed,s,0]`. Re-keying the subject stream leaves the EMG **array-identical**; re-keying the session streams moves latencies ≤ 0.45 ms. Only the true-lead / IMU columns change (`detect_lead_ms` SD 14.9–16.3, IMU − EMG trigger). True-lead SD in this draw is 14.05 buggy vs 15.54 fixed. S5 doesn't mention the bug, although TASK pointed to the powersim report | Context-only columns; no conclusion changes |
| 18 | §6.1 | "Model-based detectors match the simulator exactly, so their advantage is likely flattered" | MISLEADING (untested; sensitivity cuts both ways) | **major** | FC coloured-noise test (30–150 Hz shaped rest and burst, 60 h): (a) **thresholds calibrated on white noise do not transfer**. Model-based detectors give 1.7–2.0 FA/min vs production 0.0175 (about 100×). (b) After recalibration, CUSUM/GLR/RMS **still** save 37.0–42.5 ms (not flattered), but **BOCPD falls to 26.8 ms** and env20/env40 to 11.8–16.2 ms at SNR 3. So "families differ by ≤ 1 ms" and "Fastest option: BOCPD or CUSUM ρ=3, about 38 ms" hold only for white noise | Latency advantage of CUSUM/GLR survives one non-white spectrum; BOCPD's doesn't; every threshold needs recalibration on recorded rest |
| 19 | §5 | Lenzi 2012; Smith 2011; Solnik 2010 (TKEO formula needs x(n+1); zero-phase 50 Hz LP; 98→13, 124→55 ms); Li 2007; Staude & Wolf 1999; Bonato 1998 (<10 ms bias, <15 ms SD, <5% errors); Tenan 2017 (605 iterations; Bayesian top); Carvalho 2023 (156 papers; AGLR/CUSUM; CUSUM refs [67, 72, 95, 109] = 4); Hodges & Bui 1996 (27 combos); Staude 2001 (abstract) | VERIFIED | — | Primary texts and records in `src_S5/cites/` (PMC2945630, PMC5425195, PMC10594734, PMC4241762, PMID 22588573, 17473984, 10624741, 9509745, 9020824; Springer abstract) | — |
| 20 | §5 | Bartroff & Tartakovsky 2024 p. 31 Eq. (61): log γ / I, i.i.d.; Adams & MacKay Eqs 3–5 p. 2, Alg. 1 p. 3, §2.4 p. 4, §3.2 p. 5 | VERIFIED | — | arXiv PDFs. (61) is the asymptotic lower bound on p. 31. A&M §2.4 discusses discarding the tail; §3.2 (Dow Jones) uses a gamma prior on inverse variance, on pp. 4–5 | — |
| 21 | §5 | Kaiser 1990, Page 1954, Lorden 1971, Moustakides 1986 (metadata); Staude 2001 "article 867853" | VERIFIED (metadata); content UNVERIFIABLE | minor | Crossref matches the authors, venues and pages. Crossref lists Staude 2001 as vol. 2001, issue 2, with no article number | — |
| 22 | §5 | "No study found reporting live latency vs false alarms per minute of rest" | UNVERIFIABLE | minor | A negative search claim; FC did no exhaustive search | — |

## Overall: **PASS**
- Every computed number reproduces. The author's pipeline is byte-identical on rerun.
- FC's independent generator, detectors and calibration land within CIs on every checked item: 36–40 ms saving, 120 vs 372–435/480 artefacts, raised-floor rates, rise-time cells.
- Citations say what is claimed. No WRONG items.
- The two major items are framing and robustness, not errors:
  - The 100 ms "saving" is on a diagnostic, not a control path (#4).
  - The white-noise results don't carry over to coloured noise (#18).
- The recommendation (no production change) is unaffected.

## Top 3 problems
1. **#4: the 100 ms refine wait is framed as "live EMG delay".** It's in no controller path: proportional control doesn't use it, and the triggered path fires at the hold (README lines 161–162). Its purpose is back-dated onset accuracy. Only the 17–40 ms saving against the hold matters, and only for triggered mode.
2. **#18: the results are white-noise specific.**
   - With a 30–150 Hz spectrum, the white-calibrated thresholds give about 2 FA/min (about 100× production).
   - After recalibration, BOCPD saves only 26.8 ms at SNR 3, against 40–42 for CUSUM/GLR. That undercuts "BOCPD or CUSUM ρ=3" as equal fastest options.
   - The report's untested guess that the advantage is "flattered" is wrong for CUSUM/GLR and right for BOCPD.
3. **#13 and #17: scope of the artefact and generator results.**
   - The "8 Hz hold protects" result depends on the 5 ms white transient. A 5 ms rectangular spike trips production 474/480; a 10 ms one trips it 378/480.
   - The SyntheticSource seed bug is unmentioned. It's immaterial here: the EMG is array-identical under a subject-seed fix, and only the context lead columns move.

## Unverified / limits
- BOCPD has no independent implementation; it was checked through the author's code and FC's data only.
- The floor20c recalibration (#11) is checked through the author's rerun only.
- FC's coloured noise is one arbitrary Gaussian spectrum, not recorded EMG.
- Kaiser, Page, Lorden and Moustakides were checked as metadata only.

## Appendix: check script
- `/workspace/fc_check/sessions_r1/check_S5.py` (with `s5/fcdet.py`). Output: `check_S5_out.txt` (938 s).
- Author rerun: `src_S5/run_author.sh`, `src_S5/rerun/`, `src_S5/logs/`, `src_S5/diff_author.py` and `.txt`.
- Sources: `src_S5/cites/`.
