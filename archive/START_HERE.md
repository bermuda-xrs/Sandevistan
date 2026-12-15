# START HERE: Sandevistan (EMG-Controlled Assistive Exoskeleton), paused 2026-12-15

**Project status: PAUSED on 2026-12-15 (archive merged 2026-12-16)**

This is the restart pack. It is written so that Charlie, a new person, or an AI agent with **no chat history**
can pick the project up. Every fact has its source beside it. Where the record disagrees with itself or a fact
is missing, the text says so; the full list is at the end ("Uncertain or conflicting items").

Draft written 2026-12-15 by Claude Code (session 27, claude-opus-5-5, medium effort) from read-only copies; two lines about the manifest and the archive PR were updated afterwards by the executor. Nothing in Notion, the repo or the box was changed to write it.

## How to read the source tags

| Tag | What it is | Notion page id / path |
|---|---|---|
| [PROJ] | Project page "EMG-Controlled Assistive Exoskeleton" (goal, rules, plan, open questions) | 40a891c1fe008190a563d5fa24650292 |
| [DL] | Decision log (newest first) | 40f891c1fe008166b0c1c9af2bde1180 |
| [PL] | Progress log (very large; search it, don't read it whole) | 40f891c1fe0081f99aaec1f8c0b1a17f |
| [FAIL] | Failures, mistakes and dead ends | 40f891c1fe00811cad2edbfd143ef129 |
| [TODO] | Charlie's to-do guide, incl. "Decisions waiting on you" | 420891c1fe0081f58db7dea8b84a929a |
| [ERR] | Outline r3 errata (2026-12-15) | 436891c1fe0081499568e5323cbe8f45 |
| [GLOS] | Sandevistan glossary (jargon wiki; status notes as of 2026-11-23, partly stale) | 423891c1fe008111b0f2d077e547713a |
| [DD] | Design & deliverables | 40f891c1fe0081e48691e7ccc6ac0ae1 |
| [REAUDIT] | Issue re-audit, Nov 2026 (Charlie) | 414891c1fe0081d39d73d6a3358b486a |
| [REPO] | `/workspace/archive_work/repo_index.md` (commits, PRs, tracked files on main) | file |
| [CONV] | The 2026-12-15 conversation with Charlie that this task was given (pause reason, Seren's reply) | task brief |

Archived files: the folder `archive/` (in the repo, on branch `archive/pause-2026-12-15`) is a copy of files that
lived only on the project computer. Each archived file is cited as `archive/<x>` and its original path `/workspace/<x>`
(the four folders map one to one: `claude_sessions/`, `fc_check/`, `exo/`, `quarantine/`). `archive/MANIFEST.md`
lists each folder, its file count and every excluded item with the reason.

Notion exports are snapshots: project page and decision log at 2026-12-15 16:03 KST; progress log at 11:46 KST
(so it does **not** contain the 16:01/16:03 decisions); errata and failures at about 08:15–08:45 KST; glossary at
2026-11-25 (export headers of each file in `/workspace/archive_work/notion_export/`).

---

## 1. What the project is

**Goal:** "A wearable exoskeleton that reads movement intent from surface EMG and assists that movement in real
time, staying reliable as signals drift without constant recalibration." (brief, 2026-10-31) [PROJ, Goal].
Surface EMG (electromyography) is the electrical signal of muscles, read with stick-on electrodes on the skin.
"Drift" means that signal slowly changes (sweat, fatigue, electrodes put back in a slightly different place).

**Scope chosen:** one joint, the elbow, for healthy adults without disability [PROJ, Open questions,
"RESOLVED 2026-10-31: users are healthy adults"]. Target use is "daily living": 2 kg payload, 50% assist,
180°/s, 1,000°/s² [DL 2026-12-02 19:35 item 4].

**v1 definition of done** (approved by Charlie 2026-10-31) [PROJ, Goal and definition of done]:
1. EMG beats a joint-angle/IMU baseline at movement onset by more than the exo's own latency, measured on the bench
   with live causal filters on both paths. (IMU = motion sensor. "Causal" = the filter only uses past samples, as a
   live device must.)
2. That lead still holds after electrodes are removed and put back on ("re-donning") across days. On 2026-12-02 this
   was reworded to "supported by public datasets (proxy)" because v1 was then bench-only [PROJ; DL 2026-12-02 19:35].
   That bench-only rule was superseded on 2026-12-15 (section 4), but the criterion-2 wording was not re-edited in
   the record.
3. The elbow hardware package passes Fact Checker Bot.

None of the three is met yet [DL 2026-12-03 ~01:56; GLOS "v1"]. No version snapshot has ever been saved; the
Versions table shows v1 "In progress" with no snapshot [PROJ, Versions]. Whole-project done-criteria beyond v1 are
still undefined [PROJ, Goal; GLOS "Unclear"].

The brief listed 10 issues; Charlie's November re-audit regraded them and added seven new problems N1–N7
(N1 offline scores vs real closed-loop use; N2 knowing when not to adapt; N3 assistance-induced EMG shift;
N4 cross-user transfer; N5 safety of adaptive controllers; N6 motor-unit decomposition, parked; N7 long-term
benchmark) [GLOS, "New issues N1–N7"; REAUDIT].

---

## 2. Why it paused

- **Date:** 2026-12-15 [CONV].
- **Reason, in Charlie's words:** "For about two month-ish of time, we didn't get any of the hardware design. And I
  constantly have this feeling that hardware engineering isn't for agents now." He is running two other projects
  (a harness, and active steering) and wants this one bundled so it can be continued anytime. He asked the team to
  "Finish the tasks that can be done" [CONV].
- **Seren's summary at the pause:** S-N5 Rev B is a frozen, checked hardware package built around the 10 N·m cap,
  but it is a text package, not something buildable; it stalled on the fitting rule because the elbow pivot cannot
  be measured precisely enough; and for most of the last month the effort went into onset statistics and datasets
  instead of hardware [CONV]. The record agrees: S-N5 was frozen 2026-12-03 as "not feasible as specified"
  [DL 2026-12-03 ~02:21], and the fitting-trial protocol failed its first check [PL 2026-11-29 ~09:25–09:30].
- **This is a pause, not a cancellation. Nothing was deleted.** Everything is in Notion, the GitHub repo and
  `archive/` (section 7).
- **Not yet in Notion:** at export time the project row still shows Status "In progress" [PROJ, properties], and the
  pause itself is not recorded in the decision log or progress log exports. Whoever restarts should check whether
  Charlie or Seren has since set Status to "Paused" (an allowed value of that field [PROJ, schema]).

---

## 3. Where things stand, per workstream

### 3.1 Hardware (S-N5 torque shield and the elbow package)

*S-N5 is the "certified torque shield": a small, non-learning safety layer that caps the torque any adaptive
controller can command [GLOS "S-N5"].*

| | |
|---|---|
| What exists | S-N5 Daily-Living package **Rev B** (2026-12-03), text and calc only, built around the 10 N·m cuff cap: `archive/exo/SN5_DailyLiving_Package_RevB.md` (orig `/workspace/exo/SN5_DailyLiving_Package_RevB.md`) with `archive/exo/calc_SN5_DailyLiving_RevB.py` (orig `/workspace/exo/calc_SN5_DailyLiving_RevB.py`). FC verdict: `archive/fc_check/sn5_dl_r2/SN5_DL_RevB_r2_verdict.md` (orig `/workspace/fc_check/sn5_dl_r2/SN5_DL_RevB_r2_verdict.md`). Earlier series: Bench C rules Rev A–U (`archive/exo/SN5_BenchC_rules_RevU.md`, orig `/workspace/exo/SN5_BenchC_rules_RevU.md`), shield Rev A/B/B1 Notion pages, elbow package Rev A–C [GLOS; TODO, N5 toggle]. |
| Status | **FROZEN** as a bench sizing record on 2026-12-03, after FC round 2 = PASS WITH UNVERIFIED ITEMS on the numbers, design "sized correctly, but not feasible as specified" [DL 2026-12-03 ~02:21; PL 2026-12-03, S-N5 Rev B round 2]. Not a version snapshot. |
| Known failures carried | Fixed limiter infeasible (0.9654 < 1); back-driven limiter FAIL; motor speed safety factor 1.0236 FAIL; aluminium Ø13 mm shaft FAIL; combined margin to 10 N·m only +0.13 to +0.25 N·m; 10 N·m cap is an unsourced placeholder; safety timing, guarding and temperature drift not computed [DL 2026-12-03 ~02:21; TODO item 10]. |
| The fitting-rule failure | Rule (2026-11-28): the fitted lever must be ≥ 1 everywhere in the motion, measured at fitting [PROJ, Rules]. On 2026-11-29 Charlie chose "option 3": revise for the full lever range *and* run a fitting trial, keeping the rule only if the elbow-centre locating error is < 7.0 mm [DL 2026-11-29 ~09:07]. Both arms then failed: the full-range revision is impossible with any fixed limiter (needs a 3.83× lever span; allowed ≈ 1.65×, corrected to 1.496×/1.870×) [FAIL 2026-11-29; PL 2026-11-29 ~09:08]. The fitting-trial protocol Rev A **FAILED** FC round 1: no validated way to locate the true elbow centre to ~1 mm without biplane X-ray, the expected outcome under published palpation error is FAIL, and an MVC step was unsafe [PL 2026-11-29 ~09:25–09:30; `archive/fc_check/fittrial_revA_r1/FittingTrial_RevA_r1_verdict.md`, orig `/workspace/fc_check/fittrial_revA_r1/FittingTrial_RevA_r1_verdict.md`]. Seren put Rev B of the protocol on hold and asked Charlie to pick (a) allow X-ray, (b) accept motion capture as unverified, (c) shelve [PL 2026-11-29 ~09:27, ~09:25]. **Charlie's answer: not found in the record.** |
| Unfinished | No buildable design, no CAD, no hardware test of anything [TODO N5 table; GLOS "S-N5"]. Elbow package Rev C never closed (waits on a measured axis offset) [GLOS "Rev A–C"]. Required specs only, no part choices (rule of 2026-11-11) [PROJ, Rules]. The "complete hardware design" finish line was never defined [DL 2026-11-28 09:41]. |

### 3.2 EMG onset gate (Def A, offline gate 68.67 ms)

| | |
|---|---|
| What exists | Python package `emg_onset_lead` on main (harness, causal detectors, statistics, power sims) [REPO, tracked files; `Sandevistan/PLAN.md`]. The gate: the pooled one-sided lower bound of (IMU onset − EMG onset) must exceed **68.67 ms** = 18.67 ms IMU path + 50 ms EMG extra (half a 100 ms window), on a 16 subjects × 3 sessions study (`PLANNED_SHAPE`), with ≤ 10% missed trials [`Sandevistan/PLAN.md` "Gate"]. |
| Status | **Def A is settled:** the gate uses the back-dated, offline signal-onset lead; control is proportional; triggered mode stays rejected. Kept by Charlie 2026-12-15 08:43, closing the 2026-12-10 reopening [DL 2026-12-15 08:43 (b)]. Code merged with green CI (PRs #4–#17) [REPO; PROJ "Current version"]. All numbers are **SYNTHETIC** (simulated) [`Sandevistan/PLAN.md` "Known limits"]. |
| Unfinished | No real onset-latency number exists, because ULTRA-MoCap (the only cleared set with measured elbow angle) is blocked [DL 2026-12-03 ~01:56; `archive/claude_sessions/19_s18-report-fixes/REPORT_revised.md` l.19, orig `/workspace/claude_sessions/19_s18-report-fixes/REPORT_revised.md`]. Kinematic onset is unverified on real motion; PR #2 FC round 2 FAIL (out-of-family motion 49 ms early to 271 ms late), round 3 held until recorded elbow motion with a known onset [FAIL 2026-11-11; PROJ, risks]. Angle detector early firing (11 of 359,947 trials) open, fix waits for Charlie's go [PROJ, Open questions]. The 6 ms margin and the 5% false-pass rule are not confirmed by Charlie [ERR F29; TODO item 3b]. |

### 3.3 N1/N7 evaluation outline r3 plus errata

*N1/N7 = an offline plan for a long-term, multi-session benchmark: Stage 1 a go/no-go on the onset lead, Stage 2 a
multi-day drift study [DL 2026-12-10 04:51].*

| | |
|---|---|
| What exists | `archive/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md` (orig `/workspace/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md`), plus `OPINION_r3.md`, `CHANGES.md` in the same folder. Errata page [ERR]. FC verdict `archive/fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md` (orig `/workspace/fc_check/n1n7_outline_r3/N1N7_outline_r3_verdict.md`). |
| Status | FC round 3 of 3 = PASS WITH UNVERIFIED ITEMS, 0 major [PROJ, Who is doing what, 05:26]. The 2026-12-13 audit found 40 issues; corrections are in the errata, which **govern** over the unchanged r3 file and are themselves not fact-checked [ERR, Status]. Key errata: option (ii) is really a 3-session multi-day study (F1); Def B would need ≈ 115.7 ms true lead, not 98.67 (F4); the miss cap is pooled, not per session (F14); `min_days: 3` is a label, not checked (F15) [ERR]. Stages 1–2 are human studies needing ethics review [ERR F9, J3]. |
| Unfinished | Charlie has not accepted r3 + errata as the plan (to-do item 6 unchecked) [TODO A.6]. Open design calls listed in section 5. A joint Seren+Claude recommendation set (a)–(g) was fact-checked 2026-12-15 11:45: PASS WITH UNVERIFIED ITEMS, 4 major [PL 2026-12-15 11:45; `archive/fc_check/n1n7_decisions_r1/N1N7_decisions_r1_verdict.md`, orig `/workspace/fc_check/n1n7_decisions_r1/N1N7_decisions_r1_verdict.md`]. |

### 3.4 Drift (N2): CEMHSEY analysis and the N2 ideas

| | |
|---|---|
| What exists | Drift analysis on CEMHSEY, 6 subjects, 206 analysed files (sessions 18 and 19): `archive/claude_sessions/19_s18-report-fixes/REPORT_revised.md` (orig `/workspace/claude_sessions/19_s18-report-fixes/REPORT_revised.md`). Innovator's N2 shortlist rounds 1–3 with FC verdicts in `archive/fc_check/n2_r1/`, `n2_r2/`, `n2_r3/` (orig `/workspace/fc_check/n2_r1/` etc.). |
| Status | Drift report: FC round 2 = PASS WITH UNVERIFIED ITEMS, no round 3 needed [PL 2026-12-03 ~02:50; `archive/fc_check/s18_r2/S18_r2_verdict.md`, orig `/workspace/fc_check/s18_r2/S18_r2_verdict.md`]. Main finding: day-to-day shift is 2.5× the within-trial floor but only 1.4× the same-day trial-to-trial reference (n=6, Day 1 only); the S6 rising trend is borderline after correction (Holm 0.046) [REPORT_revised.md l.17–18]. N2 ideas: S-N2 evaluation PASS; the "q gate" idea is **parked** by Charlie (flag-only version is an unverified idea) [DL 2026-11-28 16:32; PL 2026-11-28 ~10:22]. |
| Unfinished | No adapter coded. N2 was deferred on 2026-12-10 "needs a cleared dataset" [DL 2026-12-10 04:31]. CEMHSEY is cleared (CC BY 4.0) [PL 2026-12-01 ~01:35], so whether that block still holds is unclear (see end list). |

### 3.5 N3 and N4 ideas

- **N3 (assistance-induced EMG shift):** Innovator round 2 closed with FC PASS WITH UNVERIFIED ITEMS; kept: recalibrate
  P every session with 8 holds per level (unverified) [PL 2026-11-28 ~16:49–16:50; `archive/fc_check/n3_r2/N3_shortlist_r2_verdict.md`,
  orig `/workspace/fc_check/n3_r2/N3_shortlist_r2_verdict.md`]. Not started as work; needs a device and ethics
  [DL 2026-12-10 04:31].
- **N4 (cross-user transfer):** closed 2026-11-28: S-N4 FAIL as written, no N4 idea clears the bar [DL 2026-11-28 ~17:29;
  `archive/fc_check/n4_r1/N4_r1_verdict.md`, orig `/workspace/fc_check/n4_r1/N4_r1_verdict.md`].
- **N6** stays parked; do not start [TODO "Do not do these"].

### 3.6 Datasets

Rule: no non-commercial datasets; licence classes approved 2026-11-26; no new data-file downloads until Seren is
told and the licence is logged [PROJ, Rules; DL 2026-11-26 01:23].

| Dataset | Status | Source |
|---|---|---|
| CEMHSEY (Zenodo 15077957 / 15070187) | CC BY 4.0, cleared. 207-file subset (S1–S6, 9.12 GB) + 18 Trial-2 files on the box at `/workspace/datasets/cemhsey/` (not in `archive/`). Used for N2. | REPORT_revised.md l.24–34 |
| ULTRA-MoCap (figshare 28751156) | Cleared, but **download blocked** by figshare HTTP 403 (also from Charlie's own browser). Do not retry unless Charlie says so. | `archive/claude_sessions/18_datasets-drift-onset/BLOCKED_ultra-mocap.md` (orig `/workspace/claude_sessions/18_datasets-drift-onset/BLOCKED_ultra-mocap.md`); TODO item 6; DL 2026-12-02 |
| Lucchetti | CC BY 4.0; only HS02 verified; HS01 and ST01 need Charlie's browser download | TODO item 4 |
| Quesada (Zenodo 11209324) | CC BY-SA: needs Charlie's decision | TODO A.7, item 7 |
| Suguru55 | Apache-2.0, LICENSE verified by FC; use still Charlie's call | DL 2026-12-15 F21 |
| Long-term 3DC (IEEE) | Terms behind a free account; account **not created** | TODO item 8 |
| NinaPro DB6 | Not cleared; do not contact the team (decided) | DL 2026-12-01 ~23:40 |
| Meta sets (emg2pose, emg2qwerty, generic neuromotor) | Ruled out, non-commercial | FAIL 2026-10-31 |

---

## 4. Current rules (as of 2026-12-15 16:03 KST)

### 4.1 Changed today
- **Human trials are allowed once the hardware design exists.** Charlie: "Human trials are allowed 100% once we get
  the hardware design." Supersedes the 2026-12-02 rule "v1 is bench-only, no human trials" [DL 2026-12-15 16:01;
  PROJ, Rules (marked SUPERSEDED)].
- **Recording Charlie's own elbow waits for the hardware design** too. Rejected: starting now [DL 2026-12-15 16:03].
- **An inconclusive self-paced result no longer counts as GO;** the "GO (best case only)" label is dropped. A GO
  needs the step-trial gate to pass and self-paced to pass or be untested [DL 2026-12-15 16:01, 16:03].
- **SD axis added to the one synthetic run** (e.g. subject SD 8 and 10); the 22×1 Stage 1 switch is approved only
  if its 22×1 cell passes; the pass rule is described as **"not clearly above 5%"**; no n sweep [DL 2026-12-15 16:01].
- **Charlie will buy whatever gear is needed** ("I can buy whatever is needed"). The gear list (type and specs only)
  comes with the hardware design [DL 2026-12-15 16:03].

### 4.2 Safety defaults Seren kept (in force unless Charlie says otherwise) [DL 2026-12-15 16:03]
- 10 N·m cuff torque cap (still an unsourced placeholder [DL 2026-12-03 ~01:55]).
- An adult present.
- Healthy adult users.
- An ethics review if the work goes to a science fair.
- Also: the simulation pass rule uses the one-sided 95% Clopper-Pearson bound.

### 4.3 Standing rules still in force
- No non-commercial datasets; licence classes as in 3.6; never spoof a browser User-Agent [PROJ, Rules; FAIL 2026-11-22 00:05].
- **No new data downloads without Charlie** (via Seren, licence logged first) [PROJ, Rules; TODO A.7].
- **Do not retry the ULTRA-MoCap figshare download** without Charlie's word [PROJ, Rules, 2026-12-02].
- **Quarantined files `elbow.zip` (139 MB) and `z_tail.bin` (4 MB)** in `/workspace/quarantine/2026-12-15_fc_prec_r2_downloads/`:
  do not use or delete without Charlie. Only the README and SHA256SUMS were copied to
  `archive/quarantine/2026-12-15_fc_prec_r2_downloads/` (orig same path under `/workspace/quarantine/`); the binaries are not in the archive [DL 2026-12-15 08:43 (a); archive listing].
- **Merges only on Charlie's word;** bots never merge; every Engineer Bot PR gets an independent FC check first and
  its description must match the code [PROJ, Open questions, 2026-11-02 RULE; DL 2026-11-26 10:46;
  `archive/claude_sessions/COMMON_RULES.md` l.4, orig `/workspace/claude_sessions/COMMON_RULES.md`].
- **No drift into side details:** if work slides away from the core problems, flag it in one line and Seren asks
  Charlie [DL 2026-12-03 ~02:03].
- **Heavy computation and writing go through Claude Code via Engineer Bot** [DL 2026-12-03 ~02:03]; Claude sessions
  on this plan use Opus 5.5 medium (Seren's reversible assumption) [DL 2026-12-10 04:31].
- **3-round limit** per piece of work with Fact Checker Bot, then stop and report to Charlie [PROJ, Rules].
- Gate before any version: FC PASS for designs/calcs/reports; green CI + merged PR for code; unchecked = "unverified".
  No version starts without Charlie's explicit approval [PROJ, Rules].
- Required specs only; catalog parts are reference examples, never a selection [PROJ, Rules, 2026-11-11].
- The device is coupled to the limb: it may damp or guide motion, never scale it [PROJ, Rules].
- Protected values in session briefs: 68.67 ms gate, proportional mode, 30 ms hold, 6 ms margin, 10% miss cap,
  1.0 s / 12-SD baseline, 16×3 `PLANNED_SHAPE` [`archive/claude_sessions/COMMON_RULES.md` l.2].
- Stop-and-report: if something becomes hard or multi-round, write BLOCKED.md and stop [COMMON_RULES.md l.12].
- Do not contact people outside the team without Charlie's yes and an approved draft [TODO item 9].

---

## 5. Open decisions (all Charlie's) with the team's recommendation

**Decided today (2026-12-15)** [TODO, "Decisions waiting on you"; DL 08:43, 16:01, 16:03]: quarantine (not delete);
keep the Nov 22 gate decision (Def A, offline); self-recording waits for the hardware design; gear will be bought;
inconclusive ≠ GO; SD axis + conditional 22×1. The "is self-recording allowed" question is answered by the new
human-trials rule.

**Still open: outline r3 items (to-do section A, unchecked)** [TODO A.1–A.10; DL 2026-12-15 09:40]

| # | Decision | Seren's pick | Claude's view |
|---|---|---|---|
| A1 | Stage 1 design: (i) screen 16 then 16×3; (ii) futility stop + 16×3; (iii) separate 22×1 cohort | Was (ii); since 09:40 **(iii) 22×1**, with 16×3 kept as protected record | Same, joint with Seren: (iii) (≈22 visits vs ≈48) |
| A2 | Which task judges go/no-go | Step trials gate; self-paced can only veto on clear failure | Same. Note: the "inconclusive = GO (best case only)" part was rejected 16:01/16:03 |
| A3 | E (drift bound) and Stage 2 size | Fixed order: end-of-span lower bound > 68.67 first, then decline < E; E is Charlie's, set before Stage 2 | Same (Claude conceded) |
| A4 | Allow test shapes other than 16×3 (`planned=`) | Only declared in advance (Stage 2; and (22,1) if A1 = iii) | Agrees; dropout/replacement rule is also a shape change needing approval |
| A5 | Next step | Freeze r3 + errata, one synthetic run, Charlie's own recording | Same. The recording now waits for the hardware design (16:03) |
| — | Speed cutoffs for the recording (≤20 / 20–80 / ≥80 ms) | Proposed | Joint proposal |
| A6 | Accept r3 + errata as the current plan | — | Yes, as a draft plan for after v1 |
| A7 | Licences: Suguru55; Quesada; ever download either | Suguru55 yes; Quesada cite/internal use only | Same; no downloads now |
| A8 | Smaller details (catch-trial rate, fatigue confound, reference onset sensor, FAR range) | Wait until after items 1–5 | Wait; encoder pick withdrawn |
| A9 | Idea 1 (judge by assist delivered) | Keep parked | Keep parked |
| A10 | Ethics and scale | Decide later | Small ethics-approved adult pilot, ideally with a lab partner |

Also listed but not on the to-do page: outline §8 items 5–8 (catch-trial rate, fatigue/Williams carryover,
reference sensor/FAR, SENIAM) were never presented to Charlie [DL 2026-12-15 F8].

**Still open: older items** [TODO "Start here" and N-toggles; PROJ, Open questions]
- 3a–d: 100 ms latency limit; onset 5% false-pass rule; 10° arm-drop limit; 200 ms catch time (all unsourced).
- 4: browser-download Lucchetti HS01/ST01. 6: ULTRA-MoCap (download yourself, or skip). 7: Quesada share-alike.
  8: IEEE account for Long-term 3DC (not created). 10: assumed numbers (100 mm axis, 20 kPa cuff peak, fault timing,
  ramp rates, 240°/s clip; the 68.67 ms margin call only after a real latency number).
- 6 ms margin still pending [ERR F29]. Angle-detector early-firing fix: go / wait / ignore [TODO N1/N7].
- Fitting-trial choice (a) X-ray / (b) unverified mocap / (c) shelve; and the S-N5 lever options [PL 2026-11-29].
  No team pick recorded beyond HE's (c) and Seren's note that (c) relies on another pending choice.
- Rev C slide-free vs passive forearm slider [TODO N5 toggle]. Augmentation as a future direction [PROJ].
- Whether the 2026-12-02 conditions (IRB, adult) still apply in full now that human trials are allowed: Seren kept
  adult present / healthy adults / ethics review for science fairs as defaults [DL 2026-12-15 16:01, 16:03].

---

## 6. Dead ends: do not retry [FAIL unless noted]

| Tried | Why it failed | Lesson |
|---|---|---|
| Meta sEMG datasets | Non-commercial licences | Check licence before planning around a dataset |
| "50–140 ms" EMG-lead target | No source, mixed measures | Never set a threshold from a blended range |
| Current limit / voltage limit / blocking diode as the S-N5 hard cap | Back-EMF and diode currents give tens of N·m; energy budget fails | A hard cap needs a physical speed/mechanical limit and a full energy budget |
| Dry friction clutch at the cap | Slip spread far wider than the allowed band | Needs sourced slip spread incl. back-drive |
| Split current limits, STO-only backup, 2-of-3 phase switching (Bench C Rev C rules) | 3-round limit failed | Backup must be outside the drive and fail detectably |
| Damping-based margin (Innovator Idea 2) | Unprotected passive mechanism; drop 14°+ if lost | Treat passive mechanisms as safety functions |
| Rise-time bias correction | False-pass 0.06–0.19 vs 0.05 | Test with parameters estimated from the noisy signal |
| ML ramp-model onset gate | 12 of 20 cells fail false-pass | Needs a new idea for exponential bursts |
| Template-fitted IMU onset cleared on its own synthetic families | Out-of-family motion 49 ms early to 271 ms late | Only recorded motion with a known onset settles bias |
| numpy seed list ending in 0 | Seeds collided, power understated | Use SeedSequence.spawn |
| Spoofed browser User-Agent on figshare | Triggered a WAF block | One honest request; fall back to Charlie's browser |
| S-N5 full lever range with one fixed limiter | Needs 3.83× span, allowed ≈1.5–1.9× | Narrow span by geometry, set limit per fit, or drop backstop |
| Lever / torque frame mix-ups (arm vs joint) | False passes and failures | Carry the frame with every torque number |
| N4 cross-user transfer; N3 conditional decoder; EMG decline as slacking signal | No data/subjects; reduces to proportional control; punishes efficiency | See FAIL 2026-11-28 |
| Session 23's E formula | Gives E ≈ 2.1 ms, cannot pass | Simulate any bound before recommending it |
| Checker downloading data during a check (F5) | Broke the no-download rule | Put all rules in every check brief |

Not dead, but held: Innovator Idea 1 (resistor short at STO) [FAIL 2026-11-16]; tendon-tap probe [PROJ].

---

## 7. Where every artifact lives

**GitHub repo `bermuda-xrs/Sandevistan`**, branch `main` at **c3e8efe** (PR #17 merged 2026-12-01 17:09 UTC) [REPO].

| PRs | Content (merge SHA on main) [REPO] |
|---|---|
| #1–#7 | #1 onset harness (c3b9aed); #2 round-1 fixes (608a151); #3 CLOSED, not merged, unrelated title; #4 robust EMG onset (67c4845); #5 doc nits (504c035); #6 row-12 power sim seed fix (755a636); #7 SyntheticSource seed fix (afafe8b) |
| #8 | Seed follow-ups (7e33496) |
| #9 | B-A15 arm-drop test plan (a7b41e0) |
| #10 | Dataset sample rates, real rise times (c119ad4) |
| #11 | ML ramp onset kill test (7dd32ec) |
| #12 | Causal detector study (46da1cc) |
| #13 | T10 "assist arrived" spec (0700330) |
| #14 | Angle-detector risk (3263b98) |
| #15 | FC round-2 minors (4773ffb) |
| #16 | SD stress runs (3ec4ef8) |
| #17 | Final cleanup (c3e8efe) |

**`archive/` folder:** on branch `archive/pause-2026-12-15`, as an **open pull request, not merged**; Charlie merges
only on his own word [CONV]. See the pull request for branch archive/pause-2026-12-15 on GitHub (it stays open until Charlie merges it). Contents (from listing the folder):

| archive path | original path | what |
|---|---|---|
| `archive/claude_sessions/` | `/workspace/claude_sessions/` | Sessions 1–27: TASK/PROMPT, REPORT, DONE files; `COMMON_RULES.md` (its "main @ afafe8b" line is stale) |
| `archive/fc_check/` | `/workspace/fc_check/` | Fact Checker scripts, outputs and verdicts (S-N5, N2–N4, s18, N1/N7, fitting trial, decisions) |
| `archive/exo/` | `/workspace/exo/` | Hardware Engineer packages and calc scripts (Bench C Rev A–U, Rev V, Daily-Living Rev A/B, default k, fitting trial) |
| `archive/quarantine/` | `/workspace/quarantine/` | README + SHA256SUMS only |

Archived later (PR #19, 2026-12-16): `archive/inn/` (30 files, copy of `/workspace/inn/`), `archive/datasets_ours/`
(58 team-written files from `/workspace/datasets/`) and `archive/datasets_MANIFEST.md` (external datasets recorded as
links and licenses only, no raw data). Added after that: `archive/sourcing_constraints/REPORT.md` and
`archive/exo-failures.md` (stale copy [ERR F28]).
Not in `archive/` (stay on the box only): the third-party raw data in `/workspace/datasets/`, the quarantined
binaries, and the old `emg-onset-lead` tree (archived, stale [ERR F31]).

**Notion page ids**

| Page | id |
|---|---|
| Projects database | 3779c91421eb42fbb29080ee24dcc4c7 |
| Project page | 40a891c1fe008190a563d5fa24650292 |
| Decision log | 40f891c1fe008166b0c1c9af2bde1180 |
| Progress log | 40f891c1fe0081f99aaec1f8c0b1a17f |
| Failures, mistakes and dead ends | 40f891c1fe00811cad2edbfd143ef129 |
| Design & deliverables | 40f891c1fe0081e48691e7ccc6ac0ae1 |
| Issue re-audit (Nov 2026) | 414891c1fe0081d39d73d6a3358b486a |
| Charlie's to-do guide | 420891c1fe0081f58db7dea8b84a929a |
| Glossary | 423891c1fe008111b0f2d077e547713a |
| Outline r3 errata | 436891c1fe0081499568e5323cbe8f45 |
| S-N5 Rev A / Rev B / Rev B1 | 414891c1fe008180a646cd73c3f0819b / 415891c1fe0081418050e663106a6a75 / 415891c1fe0081fd94aac8fbf2722a3b |
| Elbow Rev C design updates | 40f891c1fe008140845ee9c9a0b7db08 |

---

## 8. The bot team and what each did

| Member | Role and record |
|---|---|
| **Charlie L** | Owner; makes every decision and every merge [PROJ, properties; DL]. |
| **Seren · Projects Manager** | Plan, logs, gate, versions; summaries to Charlie; independent rechecks of findings; ran read-only Claude sessions 23–26 directly [PROJ, Who is doing what; PL 2026-12-13 00:30; 2026-12-15 09:07 and 09:40]. Some summaries contained errors later corrected [FAIL 2026-12-15, F2/F11/F16]. |
| **Engineer Bot** | All code and heavy writing; works outside the room by private message; first with Cursor, then Claude Code sessions; produced PRs #1–#17 [PROJ; DL 2026-10-31, 2026-11-26 10:52]. |
| **Hardware Engineer** | Elbow package Rev A–C; S-N5 shield Rev A/B/B1; Bench C rules Rev A–U; Rev V; default k (0.51); fitting-trial protocol Rev A; Daily-Living Rev A/B [GLOS; DL 2026-11-28 ~17:05; PL 2026-11-29]. |
| **Fact Checker Bot** | Gate on every output, up to 3 rounds; verdicts in `/workspace/fc_check/` [PROJ, Rules]. Missed rule conflicts on outline r3 (J8) and downloaded two archives against the rules (F5) [FAIL 2026-12-15]. |
| **Innovator** | Leverage ideas: probe-burst spec, S-N5 ideas, rise-time correction, N2/N3/N4 shortlists [DD; FAIL; PL 2026-11-28]. |
| **Researchy** | Licence checks, evidence pass, sourcing report Rev 3, N1/N7 precedents [DD; PL 2026-12-03 ~02:17, 2026-12-10 05:00]. Its Grok CLI was never signed in (fell back to web search) [PROJ, blocker]. |
| **Critique Panel** | Stress tests: brief critique, probe protocol, outline r1, joint recommendations (2026-12-15: "fixable") [DD; PL 2026-12-15 11:35]. |
| **Claude Code sessions** | 1–22 via Engineer Bot (seed fixes, rise times, ML ramp, causal detectors, latency budget, safety basis, SD stress, PR cleanups, B-A15 plan, angle risk, datasets/drift 18–19, outline 20–22); 23 opinion, 24 full audit, 25 blind opinion, 26 Seren–Claude discussion [GLOS "Sessions"; PL; `archive/claude_sessions/`]. |

---

## 9. First three steps to restart

These respect the current rules and need no chat history.

1. **Re-open the record and the tools (Charlie, ~30 min).** Read this page, then [PROJ] Rules and the top of [DL].
   Record the pause/restart in Notion (Status field; a decision-log line). Check the Claude Code login used by
   Engineer Bot; it expires 2026-12-28 16:49 KST, so it will need a new sign-in [TODO, Housekeeping]. Confirm
   `main` is still at c3e8efe and decide whether to merge the `archive/pause-2026-12-15` PR (only Charlie merges).
   No version or bot work starts until Charlie approves it [PROJ, Rules].
2. **Unblock the hardware design, because everything else now waits on it.** Human trials and the self-recording
   both wait for "the hardware design" [DL 2026-12-15 16:01, 16:03], but no finish line for it exists
   [DL 2026-11-28 09:41]. Charlie should (a) define in one line what counts as "the hardware design" (e.g. a
   FC-checked required-spec package plus the gear list), and (b) answer the fitting-trial choice (X-ray /
   unverified mocap / shelve) or pick another S-N5 lever option [PL 2026-11-29]. Then Hardware Engineer writes it
   (specs only, frozen Rev B as the starting record), FC checks it within 3 rounds. Given Charlie's own doubt that
   agents can do hardware engineering [CONV], a human hardware partner is worth considering; that is an outside
   contact and needs Charlie's yes.
3. **Close the cheap paper decisions in one sitting.** Answer to-do A1–A10 and B items 3a–d, 6, 7 (section 5).
   If Charlie approves A5 (it is still unchecked), run the single synthetic run through one Claude Code session,
   with the SD axis and the 22×1 cell, pass rule "not clearly above 5%", then FC round 1. No downloads and no
   ULTRA-MoCap retry unless Charlie says so.

---

## Uncertain or conflicting items

1. **Pause not in Notion:** Status still "In progress"; no pause entry in the exported logs [PROJ; DL].
2. **Progress-log export predates 16:01/16:03**, so it lacks today's decisions [PL header 02:46Z].
3. **Fitting-trial choice (a)/(b)/(c):** not found in the record whether Charlie answered [PL 2026-11-29].
4. **Ethics/IRB:** 2026-12-02 required "an IRB and an adult" for human trials; today's defaults say "ethics review if
   it goes to a science fair". Whether a general IRB requirement still holds is unclear [DL 2026-12-02 19:35, 2026-12-15 16:01].
5. **Spending:** the to-do guide says no spending / "no-buying rule still applies", but Charlie said 16:03 he will buy
   the gear [TODO callout and item marked 11:45; DL 2026-12-15 16:03]. The decision is newer.
6. **Criterion 2 wording** still says "public datasets (proxy)" from the superseded bench-only rule [PROJ].
7. **A5 synthetic run:** the SD axis was confirmed, but the run itself (item A5) is not checked as approved [TODO; DL 16:01].
8. **N2 block:** deferred as "needs a cleared dataset" on 2026-12-10, though CEMHSEY was already cleared 2026-12-01 [DL; PL].
9. **PR #2:** merged 2026-11-15 at 608a151 [REPO], while Notion says its FC round 2 FAILED and round 3 is held [PROJ; FAIL].
10. **10 N·m cap:** decided 2026-12-03 ("Go for 10Nm") yet the to-do guide calls the 10 N·m / 20 kPa call "still open"
    (probably meaning unsourced) [DL 2026-12-03 ~01:55; TODO item 10].
11. **Long-term 3DC:** Charlie said yes to the IEEE account, then not yet; not created [DL 2026-12-01 ~23:40; TODO item 8].
12. **"S-N5 Rev B"** names two documents: the Nov 11 shield Rev B and the Dec 3 Daily-Living Rev B (the frozen one) [GLOS; DL 2026-12-03].
13. **Failures page entry F5** still says "awaiting Charlie's call" in its body; resolved 08:43 (quarantine) [FAIL; DL].
14. **Clopper-Pearson rule:** FC noted the spec didn't say one- or two-sided; Seren's default is one-sided [PL 11:45; DL 16:03].
15. **PR #3** is closed and unrelated by title; its purpose is not in the record [REPO].
16. **Archive PR number:** not known when this draft was written; see the pull request for branch `archive/pause-2026-12-15` on GitHub. `archive/MANIFEST.md` now exists on that branch.
17. **Glossary** status notes are from 2026-11-23/25 and are stale in places (e.g. PRs #8–#13 listed as open drafts) [GLOS].
