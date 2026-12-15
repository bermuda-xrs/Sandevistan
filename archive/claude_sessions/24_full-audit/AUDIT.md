# Sandevistan Session 24: full adversarial audit (read-only)

I found **40 findings: 32 factual discrepancies (F1–F32) and 8 judgement calls (J1–J8)**. The most serious one is not the blended option. The outline calls Stage 1 "a single session", but the option everyone now recommends, option (ii), is the protected 16×3 gate. That gate is three sessions per subject, with electrodes re-donned and a planned minimum of 3 days. Five others matter almost as much:

- Charlie is being asked to re-decide the lead timestamp and offline-vs-real-time, which he already decided on 2026-11-22.
- Fact Checker downloaded dataset archives, yet several documents say "nothing downloaded".
- The Def B number "98.67 ms" assumes a 30 ms delay that the code's own README and tests say is wrong. The measured value is about 47 ms.
- Session 23 and Seren recommend Zenodo 7946782. That is the Toro-Ossaba dataset, which the team stopped calling the "closest match" on 2026-10-31 because it could bias the lead in EMG's favour.
- Session 23's E formula probably makes Stage 2 impossible to pass.

Where I worked a number out myself it is marked "approx (mental)". Everything else was checked in the files.

---

## Things I verified as consistent (checked in file)
- **`r3_out.txt` vs `OUTLINE_r3.md`.** All of these match:
  - Stage-1 table (§1: 0.705/0.675 … 0.936/0.919; n for 0.8 = 21 at don SD 0, 22 at don SD 3).
  - Option table (§2: 0.819/0.808, 0.678/0.649, 17.2%/19.7%, false GO 0.025/0.050).
  - H1 table (§3).
  - H2 table (§4: 0.628, 0.823, 0.917, 0.964; boundary 0.048).
  - Sensitivity table (§5: 29/30/36; 8.75/6.97/4.64; H2 0.637/0.113/0.106).
  - Williams vs Latin (§6: 3.28 vs 5.21).
- **Ours/r2 citations.** The `[ours §N]` values match `r2_out.txt`: 0.70→0.73 at T 10→40; P(stop) 0.048/0.516/0.938; Def B 0.401/0.401, 0.846/0.850, 0.804/0.803; MDD 14.0/3.5/2.5.
- **FC r3 reproduction.**
  - Every number reproduces within Monte Carlo noise, using FC's 400k/80k runs.
  - The counts are right: 27 VERIFIED, 3 MISLEADING, 3 UNVERIFIABLE, 6 minor.
  - The Notion progress-log entry for 05:26 matches the verdict.
- **Def A/B arithmetic.** 98.67 / 126.91 / 104.67 / 132.91 / 44.67 / 16.43 / 28.24 ms all check out (FC fc_out §4). See F4 for the assumption underneath them.
- **row12 doc.** It matches every place that cites it: 0.836/0.668/0.400/0.236/0.012, false pass 0.048/0.024, mean error −0.25 to −7.96.
- **Code constants agree across main_ref, sv-followups, sv_main, sv_pr2, sandevistan-pr2/-bias/-emgfix:** 18.67 + 50 = 68.67 (`latency.py`), EMG k = 6, IMU k = 5, 30 ms hold, 1.0 s baseline, rest_ratio 12, refine_s 0.1/0.55, short_burst_peak 1.6, PLANNED_SHAPE (16, 3), 10% miss cap, `min_days: 3` label. The only exception is emg-onset-lead (F31).
- **Session 23 (`OPINION.md`) claims that are correct:**
  - `latency.py` is proportional by default, and 50 ms = t_win/2 of a 100 ms window (`latency.py:10-22`).
  - `shape_ok` needs exactly 16 subjects × 3 sessions (`stats.py:174-176`).
  - The 10% miss cap is pooled (`stats.py:162,179`).
  - `plan_note` says "synthetic power is not a substitute".
  - P(all 16 complete) at 5% dropout ≈ 0.44 (approx mental: 0.95¹⁶ ≈ 0.44).
  - "36–40" for H2 matches FC row 17 / §14d (n = 40 gives 0.824 with one don per session; n = 36 gives 0.824 with averaged dons).
- **Seren's Dec 13 correction of the blend is accurate.** Option (ii) is 0.81–0.82 (FC large run 0.8217/0.8101), and n ≥ 22 belongs to (iii).
- **Option labels (i)/(ii)/(iii)** are the same in r2 and r3 (`OUTLINE_r2.md:50,200`).
- **Precedents.**
  - Zenodo 11209324: cc-by-sa-4.0, 17 participants. Zenodo 7946782: cc-by-4.0, 10 subjects, IMU-estimated angle (FC API JSON).
  - Bhat 35%/16%; Akataki CV 10%/25%, ICC 0.80; Lenzi "adapt almost instantaneously". All match `pubmed_abstracts.txt`.
- **Fixed in r3:** the schedule gaps (2, 2, 3, 7 / 2, 4, 7, 14) and the calibration-rule fix (per-trial baseline, 12 = rest_ratio).

---

## FACTUAL DISCREPANCIES

### Critical

**F1 — "Stage 1 = single session" contradicts the option everyone recommends** · Critical · FACTUAL
- **What the outline and DM say:**
  - `OUTLINE_r3.md` §0 l.24: "Stage 1 (go/no-go): in a single session…"; §1a l.34: "Stage 1: single-session go/no-go".
  - Dec 10 DM: "Stage 1 is a single-session test".
- **What option (ii) actually is:** `OUTLINE_r3.md` §1a l.67/70 defines it as "session-1 futility stop only… then 16×3 gate". `stats.py:193-194` describes that gate's planned study as `"sessions_per_subject": 3, "min_days": 3, "electrodes_redonned_between_sessions": True`.
- **Why it matters:** if Charlie picks (ii), Stage 1 is a 3-visit, multi-day, re-donned study per person, not one session. Cost, feasibility and the "Stage 1 then Stage 2" logic all change. The futility stop almost never fires (P(stop) 0.0001 at 74.67 ms), so (ii) is effectively "run the protected gate".
- **Fix:** rewrite §0/§1a. Either Stage 1 is the protected 16×3 multi-day gate, or Stage 1 is a true single-session cohort (option iii) that needs a `planned=` deviation.
- **Confidence:** high, checked in file. Session 23 and the Dec 13 DM mention the overlap, but neither corrects the Stage-1 definition.

**F2 — The blended Stage-1 option (already found by Charlie; confirmed, with extra detail)** · Critical · FACTUAL
- **Dec 10 DM item 2:** "Option (ii) uses one full study at n≥22, with an overall go chance of about 0.81."
- **What the outline says:** `OUTLINE_r3.md` §8 item 2 l.236 and §1a l.66-71 define (ii) as futility stop + 16×3 (0.819/0.808), and (iii) as a separate cohort (≥22 at don SD 3, 0.802).
- **Extra detail:**
  - "0.81" is (ii)'s number, and "n≥22" is (iii)'s.
  - (iii) at n = 22 is 0.802, which FC calls a boundary case (+0.0025, FC r3 row 5). It drops to 21 if the don effect is averaged over 3 dons.
  - "About 0.65" for (i) is the don-SD-3 value only (0.678 at don SD 0).
- **Fix:** already being corrected. Also state the boundary nature of n = 22.
- **Confidence:** high, checked in file.

### Major

**F3 — Lead definition and offline-vs-real-time are presented as open, but Charlie already decided them** · Major · FACTUAL
- **Treated as open in:** `OUTLINE_r3.md` §8 items 1/1b ("OPEN"); Dec 10 DM item 1 ("Also tell me whether the gate is offline or real-time"); `decision_log.md` 2026-12-10 04:58 ("Lead timestamp is NOT chosen by the team"); `project_page.md` l.85 (open question).
- **Already decided in:**
  - `decision_log.md` 2026-11-22 02:26: "Control mode CONFIRMED proportional; row 12 gate stays offline (Charlie)… the back-dated, offline signal-onset lead… Rejected: triggered mode."
  - `project_page.md` l.106-107: "RESOLVED: control mode = proportional; the 68.67 ms gate stands… does not need the 30 ms hold."
- **Why it matters:** Charlie is asked to re-make a decision without being told he already made it. FC r3 reported "no scope drift" without checking this. Session 23's "Def A primary" simply re-derives his earlier decision.
- **Fix:** mark items 1/1b as decided 2026-11-22 (reopen only if Charlie wants to). Keep Def B as reported-only.
- **Confidence:** high, checked in file.

**F4 — Def B "98.67 ms" assumes the confirmation delay is the 30 ms hold; the code says it is about 47 ms** · Major · FACTUAL
- **Outline and DM:** `OUTLINE_r3.md` §5a table l.134: "98.67 ms (+30 ms hold), or 126.91 ms…". The Dec 10 DM repeats "98.67 or 126.91".
- **Code docs and tests:**
  - `main_ref/README.md:178-181`: confirmation delay "about 47 ms on the synthetic burst, not the 30 ms hold".
  - `main_ref/PLAN.md:37-38`: "synthetic bursts land near 47 ms, not the 30 ms hold".
  - `main_ref/tests/test_harness.py:385-386`: `approx(47.0, abs=1.5)` and `min > 40.0  # the 30 ms hold is not the confirmation delay`.
  - Earlier detector: `sandevistan-round1-fixes.md:7` "measured at 51.5 ms… not 30 ms".
- **Why it matters:** `latency.py` in triggered mode would require about 68.67 + 47 ≈ 115.7 ms (approx mental), not 98.67. That matches the decision log's older "98.67–120 ms". The outline's own caveat (l.137, "real values may differ") understates this: the repo already has a measured value that contradicts the lower bracket.
- **Fix:** add "≈115.7 ms using the code's measured ≈47 ms synthetic confirmation delay". Drop 98.67 as the lower Def B bound, or label it hypothetical.
- **Confidence:** high for the conflict, checked in file; the 115.7 figure is approx (mental).

**F5 — Fact Checker downloaded dataset files; documents say nothing was downloaded** · Major · FACTUAL
- **Evidence of downloads:**
  - `fc_check/n1n7_prec_r2/` contains `elbow.zip` (the Zenodo 7946782 archive) and `z_tail.bin` (the zip index of 11209324). The script opens both (`fc_n1n7_prec_r2_check.py:137-144`).
  - `fc_out.txt:90-91`: "7946782 zip: … data files=120; columns/row=5 … 11209324 zip index: entries=2177".
  - `zenodo_11209324_readme.md` is also saved in that folder.
- **Documents that say otherwise:**
  - FC prec r1 and the FC outline r1/r2/r3 verdicts: "no files downloaded" / "nothing downloaded" (outline r3 verdict l.84).
  - Dec 10 DM: "nothing was tested or downloaded".
  - `OUTLINE_r3.md` §6 l.215: "cite only, NO downloads".
  - `project_page.md` l.88: "No downloads until decided/asked".
  - Rule of 2026-11-26 (`project_page.md` l.39): "no new data-file downloads until Seren is told and the license is logged". 11209324 is still NEEDS DECISION.
- **Also:** `SHA256SUMS.txt` (prec_r2) hashes only 4 files and leaves out these evidence files.
- **Fix:** log the download, tell Charlie, quarantine or delete per his call, and correct the "nothing downloaded" statements.
- **Confidence:** high, checked in file.

**F6 — Both "new" Zenodo sets are old datasets with existing decisions and caveats** · Major · FACTUAL
- **Zenodo 7946782 is the Toro-Ossaba set:**
  - `zenodo_7946782_api.json`: creator Toro-Ossaba; `named_datasets_license_audit.md:55-59` identifies it.
  - `exo-progress-log.md:65-66` (2026-10-31): FC marked Toro-Ossaba "closest match" MISLEADING (recorded standing, arm at side). Researchy withdrew "closest match": "angle derivation and filtering unknown, which could bias the lead in EMG's favor."
- **Zenodo 11209324 is the Quesada set** (`named_datasets_license_audit.md:67-72`). Its licence question is already to-do item 7 ("may Quesada be used under share-alike?", `charlie_todo_guide.md:39`).
- **How the documents treat them:**
  - `OUTLINE_r3.md` §6 tags 7946782 "[NEW, UNVERIFIED]".
  - `OPINION.md` §6 says 7946782 "is closer to an EMG-vs-IMU lead problem… use that one".
  - The Dec 13 DM repeats that.
  - The Dec 10 DM asks about Zenodo 11209324 (item 6) and separately lists to-do item 7. That is one decision asked twice.
- **Fix:** merge DM item 6 with to-do item 7, cite the Oct 31 bias caveat, and drop the "closer" recommendation or qualify it.
- **Confidence:** high, checked in file.

**F7 — Dec 10 DM understates how fast power collapses with slow onsets** · Major · FACTUAL
- **Dec 10 DM:** "the old sim showed power falling from 0.84 to 0.40 when onsets rise over 30 ms."
- **row12 doc l.59-63:** 0.836 at 10 ms, 0.400 **at** 30 ms, 0.236 at 40 ms, 0.012 at 80 ms. FC r3 top-3 #1 lists all of them.
- **Also:** row12 is the current fixed-seed simulation, not an "old" one, and it is a 16×3 detector-level figure, not a Stage-1 figure.
- **Fix:** state 0.836 → 0.668 / 0.400 / 0.236 / 0.012 at 20/30/40/80 ms.
- **Confidence:** high, checked in file.

**F8 — The go/no-go task condition was not "missed by everyone"; Seren left it out** · Major · FACTUAL
- **Dec 13 DM:** "What everyone missed… Missing decision (§8 item 3)". `project_page.md` l.81: "§8 item 3 (missed earlier)".
- **What the sources say:**
  - `OUTLINE_r3.md` §8 item 3 l.238 and §4 l.120 state it explicitly ("Charlie's decision").
  - `OPINION.md` "missed" item 4 says it "is missing from Seren's list". It does not say everyone missed it.
- **Still not presented to Charlie:** the Dec 10 DM also omits §8 items 5 (catch-trial rate), 6 (fatigue confound / Williams carryover limit), 7 (reference sensor, FAR range) and 8 (SENIAM).
- **Fix:** attribute the omission correctly and present all of §8.
- **Confidence:** high, checked in file.

**F9 — Outline rules out external datasets, but v1's done-criterion 2 relies on them** · Major · FACTUAL
- **Project rules:**
  - `project_page.md` l.20 and l.44, and `decision_log.md` 2026-12-02 19:35: v1 is bench-only with no human trials. Criterion 2 is "supported by public datasets (proxy)".
  - `charlie_todo_guide.md` l.18: no testing on anyone other than yourself.
- **Outline:** `OUTLINE_r3.md` §6 l.213: "No external datasets… Only our own recordings settle the IMU onset bias". Stages 1 and 2 are human studies of 16–40+ people.
- **Neither DM mentions** that neither stage can run in v1, or that the outline drops v1's only route to criterion 2.
- **Fix:** state explicitly that this is a post-v1 (IRB) protocol, and say what v1's criterion-2 proxy will be.
- **Confidence:** high, checked in file.

**F10 — The 0.836 / "~0.81" figures drop the row12 doc's own caveat that 16 subjects is short of 0.8** · Major · FACTUAL
- **Outline and DMs:** `OUTLINE_r3.md` §1a l.69 and §4 l.114 use 0.836 as the 10 ms figure; the DMs say "~0.81". All imply 16×3 ≈ 0.8.
- **row12 doc l.117-119:** "safer reading: about 17 subjects at 10 ms and 25 at 20 ms. The planned 16 reach 0.8 at neither rise on the analytic value (0.79 and 0.63)." It also says the 10 ms figure is an extrapolation.
- **Why it matters:** the go chance quoted for the recommended option (ii) is optimistic even on the step task.
- **Fix:** quote 0.79 (analytic) next to 0.836, and add the caveat.
- **Confidence:** high, checked in file.

**F11 — Session 23 and Seren overstate how much option (i) costs** · Major · FACTUAL
- **Claims:** `OPINION.md` §2: "Option (i) costs 15–20 points of P(GO)". Dec 13 DM: "loses 15–20 points of go chance".
- **Actual difference:** (ii) 0.819/0.808 minus (i) 0.678/0.649 = 14.1/15.9 points (`r3_out` §2; approx mental).
- **Where 15–20 comes from:** it is the share of gate-passing studies that (i) screens out (17.2–20.1%), which is a relative figure, not a point difference.
- **Fix:** "about 14–16 points".
- **Confidence:** high, checked in file plus mental subtraction.

### Minor

**F12 — "Misses aren't in any power estimate" is overstated** · Minor · FACTUAL
- **Claim:** `OPINION.md` missed-item 3, the Dec 13 DM and `project_page.md` l.82 all say this.
- **Evidence:** the row12 doc (l.14, l.105) gates with `LeadStats.summarize`, which applies the miss cap ("Max per-study missed-trial fraction 0.0021"). The statement holds only for the Gaussian figures (Stage-1, options, H1, H2).
- **Fix:** "misses are absent from the Gaussian sims; row12 includes them only for smoothstep bursts at SNR 15."
- **Confidence:** medium (the row12 miss gate is inferred from its stated method), checked in file.

**F13 — The outline quotes the old detector's bias as the current detector's** · Minor · FACTUAL
- **Outline and opinion:** `OUTLINE_r3.md` §2 l.104 and `OPINION_r3.md` §1/§2 cite "+10.41 ms at 10 ms rise, −10.75 ms at SNR 3 (exo-failures.md)". Those values were measured "on main 608a151" (`failures_dead_ends.md` l.109), before the PR #4 RampOnset detector.
- **Current detector:** `main_ref/README.md:107-110` says linear-ramp cells are within about 3.3 ms; l.160-161 says smoothstep bias is −0.3 to −14.5 ms; l.156 calls the 608a151 values stale.
- **Fix:** cite the current figures. The point that bias moves with shape still holds.
- **Confidence:** medium-high, checked in file.

**F14 — The outline puts a per-session miss cap where the code has a pooled one** · Minor · FACTUAL
- **Outline:** `OUTLINE_r3.md` §5c l.168: "misses ≤ 10% per session regardless".
- **Code:** `stats.py:162,179`: `miss_fraction = n_missed / n_total`, pooled over the whole study.
- **Fix:** say "pooled (as coded)", or flag a per-session cap as a new rule for Charlie.
- **Confidence:** high, checked in file.

**F15 — `min_days: 3` is a label, not an enforced rule** · Minor · FACTUAL
- **Dec 13 DM:** "already has `min_days: 3` with re-donning in stats.py".
- **Code:** `stats.py:193-194` only writes it into the output dictionary. `shape_ok` (l.175-176) counts subject and session IDs and never checks days or re-donning.
- **Fix:** add "reported plan metadata, not gated".
- **Confidence:** high, checked in file.

**F16 — Dec 10 DM shrinks the sensitivity range** · Minor · FACTUAL
- **Dec 10 DM:** "n climbs from about 22 to 29–30".
- **Sources:** `OUTLINE_r3.md` §1a l.57 (subject 10 + session 9 → 36) and FC r3 top-3 #2 (subject SD 12 → 36; n = 22 is a boundary case that becomes 21 with averaged dons).
- **Fix:** "22 → 29–36".
- **Confidence:** high, checked in file.

**F17 — Decision numbering in the DMs does not match outline §8** · Minor · FACTUAL
- **Mapping:** DM 1 = §8 items 1+1b; DM 2 = item 2; DM 3 (E) = item 4; DM 4 (`planned=`) = item 2b; DM 5 (Idea 1) = item 9; DM 6 (licences) = part of item 8.
- **Project page:** "Next decision" (l.12) lists "6 calls" with licences in place of the outline's "offline vs real-time gate".
- **Fix:** use the §8 numbering.
- **Confidence:** high, checked in file.

**F18 — Stale r2 power numbers still on the project page** · Minor · FACTUAL
- **Project page:** `project_page.md` l.83 (05:04 entry): "n=24 (power 0.853), vs n=32 (0.937)". Also `OPINION_r3.md` l.71.
- **r3 values:** 0.859/0.834 and 0.936/0.919 (`r3_out` §1). The 0.853/0.937 figures are r2 Monte Carlo at don SD 0.
- **Fix:** update. Also note that Critique Panel's "miss = inconclusive" option appears nowhere in the outline's options.
- **Confidence:** high, checked in file.

**F19 — Stale H2 value in the failures log** · Minor · FACTUAL
- **Failures log:** `failures_dead_ends.md` l.12: "H2 at n=32: 0.79 vs 0.645".
- **Settled value:** FC r3 row 16 gives 0.636 ± 0.002; the outline uses 0.628.
- **Confidence:** high, checked in file.

**F20 — The failures log contradicts itself on subject counts** · Minor · FACTUAL
- **Earlier entry:** `failures_dead_ends.md` l.78 (11-22 00:16): "about 21–23 subjects at 10 ms rise, about 30–31 at 20 ms".
- **Later entries:** l.70 (02:25, seed-bug entry: "inflated… instead of about 17 / 25") and the row12 doc l.5 ("withdrawn").
- **Fix:** strike the earlier numbers.
- **Confidence:** high, checked in file.

**F21 — Suguru55 licence is already verified, but documents ask for it to be checked** · Minor · FACTUAL
- **Already verified:** FC prec r1/r2 row 10, "VERIFIED, FT"; `fc_out.txt:57` reads "Suguru55 Apache-2.0 in LICENSE".
- **Still treated as unchecked:**
  - `OUTLINE_r3.md` §6 cites only "per Researchy README".
  - `OPINION.md` §6 and the Dec 13 DM say "fine once its actual LICENSE file is checked".
- **Fix:** cite FC prec r1/r2 row 10.
- **Confidence:** high, checked in file.

**F22 — Session 23 cites the wrong FC section for one number** · Minor · FACTUAL
- **Claim:** `OPINION.md` §3 says "E = 6 → 0.636 (FC §15b)".
- **Source:** FC §15b gives 0.639 for the base case; 0.636 comes from §14c.
- **Confidence:** high, checked in file.

**F23 — Session 23 says option (ii) is more robust to SD changes, but its own numbers only partly support that** · Minor · FACTUAL
- **Claim:** `OPINION.md` §2: "(ii) is also more robust to the SD that matters most."
- **Its own numbers:**
  - Subject SD 10: (ii) ≈ 0.67 vs (iii) at n = 22 ≈ 0.69 (FC §15b gives 0.706). Here (iii) degrades less.
  - Session SD 9: (ii) ≈ 0.74 vs (iii) 0.685. Here (ii) is better, as claimed.
- **The DM's narrower wording is correct:** "degrades faster if session SD rises".
- **Other point:** the mental math was unnecessary, because FC §15b already has exact (iii) values.
- **Confidence:** medium. The 16×3 figures are approx (mental) but match my own rough estimate.

**F24 — FC r3's three wording flags are still unfixed in r3** · Minor · FACTUAL
- **Flags:** "FC2: 15.1%" placed in the gate-passer column (row 11); "only H1 row…" (row 14); the "r2 order" heading (row 21).
- **Locations:** `OUTLINE_r3.md` l.66, l.69, l.168, l.82 (also `OPINION_r3.md` l.72).
- **Fix:** apply them in a labelled, unchecked errata note, because the 3-round limit has been used.
- **Confidence:** high, checked in file.

**F25 — Precedents "FC round 3 PASS" has no report file** · Minor · FACTUAL
- **Claim:** `progress_log.md` l.41 and `project_page.md` l.53 say precedents FC round 3 passed.
- **Evidence:** there is no `fc_check/n1n7_prec_r3` in the inventory; only r1 and r2 exist.
- **Fix:** locate the report, or label the round-3 pass unverified.
- **Confidence:** medium (the report may exist only as a room post), checked in file.

**F26 — The two precedents files still carry different version labels** · Minor · FACTUAL
- **Labels:** `n1n7_precedents/README.md` l.5 says "Rev B"; `REV2_corrections.md` says "Rev 2" (FC prec r2 N4).
- **Status:** the row-6 wording and the grade table are now consistent. The grade table was added after FC r2 (`REV2_corrections.md` l.14-27), so FC r2's "no grade table" is now outdated but resolved.
- **Confidence:** high, checked in file.

**F27 — "Abstract only" tags are applied inconsistently** · Minor · FACTUAL
- **Outline header:** `OUTLINE_r3.md` l.7 tags only Rainoldi, Waris, Vidovic, Kyranou, Lenzi and Lobo-Prat as "abstract only".
- **Untagged but also from abstracts:** every [P#] is from `pubmed_abstracts.txt` ("abstracts only"), so Akataki [P12], Guilhem [P10], Bellumori [P11], Russell [P9], Ison [P19] and Bhat [P13] are cited from abstracts with no tag.
- **Confidence:** medium, checked in file.

**F28 — The "dead ends checked" file is a stale copy** · Minor · FACTUAL
- **Outline:** `OUTLINE_r3.md` l.18 uses `/workspace/exo-failures.md`, whose newest entry is 2026-11-22.
- **Current version:** the Notion failures page has entries up to 2026-12-10.
- **Also stale:** `exo-rules.md` l.3 still lists the superseded "Use public EMG datasets (NinaPro, Meta)" rule.
- **Confidence:** high, checked in file.

**F29 — "Protected 6 ms margin" is not a settled value** · Minor · FACTUAL
- **Called protected in:** `OUTLINE_r3.md` l.16, `COMMON_RULES.md` l.2, and `OPINION.md` §3 ("6 ms, the protected margin").
- **Still open per:**
  - `charlie_todo_guide.md` item 10: "68.67 ms gate margin call… only after a real onset-latency number".
  - `decision_log.md` 2026-11-15 14:58: Flag 3, option C, pending.
  - `progress_log.md` l.953: "Charlie makes the margin call".
- **Also:** the 5% false-pass rule is unconfirmed (to-do item 3b), yet every "valid 5% test" claim relies on it.
- **Confidence:** high, checked in file.

**F30 — To-do guide is stale or contradicts itself** · Minor · FACTUAL
- `charlie_todo_guide.md` item 6 says ULTRA-MoCap is "the only cleared dataset with a measured elbow angle", but item 1 lists Lucchetti (CC BY 4.0) with "measured joint angles".
- Item 5 (pick the post-N5 issue) is unchecked even though N1/N7 was approved 2026-12-10.
- The header says "as of 2026-12-03 02:25 KST", but the page's last edit was 02:16 KST.
- **Confidence:** high, checked in file.

**F31 — The `emg-onset-lead` tree is stale** · Minor · FACTUAL
- **Stale tree:** `emg-onset-lead/src/emg_onset_lead/stats.py:48` has `planned=(8,3)`, and shape and misses are not gated. `PLAN.md:38` and `README.md:48` say "8 subjects x 3".
- **Current plan:** 16×3 (rejected 8×3; main_ref `stats.py:8-13`).
- **Fix:** mark it archived so nobody cites it.
- **Confidence:** high, checked in file.

**F32 — Record-keeping and process inconsistencies** · Minor · FACTUAL
- **Who ran session 23:** `progress_log.md` l.17 says Seren ran it "via Claude Code… directly on box". The Dec 13 DM says "on my computer". The 2026-12-10 04:31 rule says Claude sessions go via Engineer Bot.
- **Decision log:** `decision_log.md` was last edited 2026-12-09T20:14Z (05:14 KST Dec 10). It has no entry for the Dec 10 summary, the blend correction, or session 23, even though the DM says "logging this to Notion".
- **Confidence:** high, checked in file.

---

## JUDGEMENT CALLS

**J1 — Session 23's E formula probably makes Stage 2 impossible to pass** · Major
- **Recommendation:** `OPINION.md` §3 and the Dec 13 DM propose E = min(6 ms, Stage-1 lower bound − 68.67).
- **The problem:** at the design's true lead of 74.67 ms, a typical 16×3 lower bound is about 74.67 − 1.75 × 2.3 ≈ 70.6 ms (approx mental). That gives E ≈ 2 ms.
- **What the files say about small E:** FC §3b/§15b show E = 3 → P(both) = 0.000 at n = 32. The one-sided variant was never simulated.
- **Advice:** simulate it before adopting.

**J2 — The dropout fix does not work with the code as written** · Major
- **Recommendation:** session 23 suggests "pre-declared replacement subjects".
- **The problem:** `shape_ok` also fails with 17 subjects. A replacement works only if the dropped subject's trials are removed from the input, or if `planned=` is changed. Both are deviations from the protected shape and need Charlie's explicit approval.

**J3 — Human-study scale vs a high-school project and v1 bench-only** · Major
- **Scale:** 16×3 visits, then about 40×5 (Stage 2 also needs about 36–40 subjects), plus an IRB with an adult sponsor.
- **Advice:** agree with session 23 that a 3–5 person pilot after ethics approval is the useful next step. Add that it is out of v1 by Charlie's 2026-12-02 rule (F9).

**J4 — Freezing r3 "with FC's 3 wording fixes" means editing after the last check round** · Minor
- **Rules:** the 3-round limit (`project_page.md` l.42) and "anything unchecked is labelled unverified" (l.41).
- **Advice:** keep r3 as-is and put the fixes in a labelled errata file.

**J5 — "Def A because it measures detection" (Dec 10 DM) argues against Def A** · Minor
- Session 23 is right that this reasoning is backwards. The better reason is already on record: proportional control, decided 2026-11-22 (F3).

**J6 — Option (iii) would also need a deviation from the protected shape** · Minor
- Seren's `planned=` question (DM item 4) covers only 16×5 for Stage 2. A single-session cohort of 22 also needs `planned=(22,1)` or a new function (outline 2b).

**J7 — Seren's Dec 10 framing went into session 23's prompt** · Minor
- `PROMPT.md` l.14 passed the blended "(ii)… n>=22" description to session 23. Session 23 caught it. Future prompts should cite the outline itself, not the summary.

**J8 — Fact Checker's scope missed several categories** · Minor
- FC r3 checked numbers and wording, but not conflicts with project rules (F3, F9), code-documented values (F4), or its own sister folder's downloads (F5).
- "PASS WITH UNVERIFIED ITEMS / no scope drift" should not be read as "consistent with project decisions".

---

## Coverage statement

**Fully read:**
- Notion snapshots: `seren_dms.md`, `project_page.md`, `decision_log.md`, `failures_dead_ends.md`, `charlie_todo_guide.md`.
- Session 22: `OUTLINE_r3.md`, `OPINION_r3.md`, `CHANGES.md`, `r3_out.txt`.
- Session 21: `r2_out.txt`.
- Session 23: `OPINION.md`, `PROMPT.md`.
- FC: r3 verdict lines 1–413 (lines 414–538 are the rest of the appendix script, not read) and r3 `fc_out.txt`; prec r2 verdict, `fc_out` lines 44–103, `room_post`, `SHA256SUMS`.
- Precedents: `README.md`, `REV2_corrections.md`.
- Code and docs: main_ref `stats.py`, `latency.py`, `detect.py`, `PLAN.md`, `README.md` lines 1–279; sv-followups `docs/row12_power_sim.md`; `exo-rules.md`.

**Partly read (targeted reads or Grep only):**
- `progress_log.md`: lines 1–55 plus greps. The remaining ~1,000+ lines of 500 KB were not read in full.
- `pubmed_abstracts.txt`: items 1, 12 and 13 plus the index.
- `zenodo_7946782_api.json`: first 20 lines.
- `OUTLINE_r2.md`, `OUTLINE_r1.md`, FC r1/r2 verdicts: grep only.
- `main_ref/tests/test_harness.py`: lines 370–399.
- Constants in all `src/` trees: grep only.
- `exo-*.md`, `emg-exo/research_notes/*`, `sandevistan-audit-2026-11-14.md`, `sandevistan-round1-fixes.md`, `emg-onset-lead` PLAN/README, `COMMON_RULES.md`: grep only.
- `emg_lead_check.py`: grep only, no hits on the key constants.

**Not read:**
- Session 20: `OUTLINE.md`, `CORRECTIONS.md`, B_opinion `OPINION.md` / `COMPARISON.md`, TASK files, `run_r2.*`, every `claude*.json` / `.err`.
- Session 21: `OPINION_r2.md`, `CHANGES.md`, `r2_check.py`.
- `r3_check.py` and the FC check scripts beyond what is embedded in the verdicts.
- FC r1/r2 `fc_out.txt`, `room_post`, `scratch_author/`; FC prec r1 files; `myo.xml`.
- main_ref `docs/*` (ba15, t10, ml-ramp, row12 copy), `research/causal_detectors/*`, `scripts/*`, most tests, `cli.py`, `harness.py`, `sources.py`.
- Non-constant code in sv-followups, sv_main, sv_pr2, sandevistan-pr2, -bias, -emgfix and emg-onset-lead.
- Remaining `exo-*.md` bodies, including the comparison of the `.bak`, `-final` and `-notion` copies.

**Not audited because of this:** consistency of the main_ref `docs/` numbers with their scripts, test-name vs assertion mismatches beyond the one test above, and differences between the trees in non-constant code.

There was no file-writing tool in this session, so no plan file was created; this report is the only output.