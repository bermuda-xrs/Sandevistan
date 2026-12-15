<!-- source: notion 40f891c1fe008166b0c1c9af2bde1180 | title: Decision log | url: https://app.notion.com/p/40f891c1fe008166b0c1c9af2bde1180?pvs=204 | last_edited: 2026-12-09T20:14:17.198Z | fetched read-only 2026-12-12T16:01:02.672Z -->
# Decision log

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/40f891c1fe008166b0c1c9af2bde1180 as of 2026-12-09T20:14:17.198Z:
<page url="https://app.notion.com/p/40f891c1fe008166b0c1c9af2bde1180" icon="⚖️">
<ancestor-path>
<parent-page url="https://app.notion.com/p/40a891c1fe008190a563d5fa24650292" title="EMG-Controlled Assistive Exoskeleton"/>
<ancestor-2-data-source url="collection://f8fab019-1ea1-41d9-9381-894a24cdc34a" name="Projects"/>
<ancestor-3-database url="https://app.notion.com/p/3779c91421eb42fbb29080ee24dcc4c7" title="Projects"/>
<ancestor-4-page url="https://app.notion.com/p/40a891c1fe0081a4aa12e57ffc76d3b8" title="Projects Workbench"/>
</ancestor-path>
<properties>
{"title":"Decision log"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"⚖️"}</iconMetadata>
<content>
- <b>2026-12-10 05:13 KST — Assumption (reversible, Seren): use FC's last round (3 of 3) to fix outline r2's flagged items before bringing it to Charlie, rather than presenting r2 with 1 major flag open.</b> If round 3 doesn't pass, the outline goes to Charlie with the open problems listed.
- <b>2026-12-10 04:58 KST — Seren (assumption, reversible): FC and Critique fixes go to Claude as ONE revision round.</b> Lead timestamp is NOT chosen by the team: Claude writes both candidate definitions (back-dated onset vs hold-confirmed, offline vs real-time gate) with consequences, for Charlie to pick. B Idea 1 stays parked (FC also flagged it as torque-work drift).
- <b>2026-12-10 04:51 KST — Seren (assumption, reversible; Charlie accepts final outline): adopt Critique Panel's order — single-session go/no-go on the lead first, multi-day drift study second (kept, not dropped).</b> Rejected: multi-day first. Idea 1 (assist-impulse gating) parked as drift (needs torque ramp/arm-torque modelling Charlie ruled out); goes to Charlie as a question.
- <b>2026-12-10 04:49 KST — Seren (assumption, reversible): run FC check and Critique Panel stress test in parallel rather than in sequence, to save time.</b> Rejected: sequential FC then Critique.
- <b>2026-12-10 04:31 KST — Charlie (DM): approved the core-problem plan: N1/N7 long-term benchmark and onset-evaluation OFFLINE OUTLINE only.</b> Chosen: N1/N7 first. Deferred: N2 (needs a cleared dataset) and N3 (needs a device and ethics). New rule from Charlie: ask Claude (Claude Code via Engineer Bot) for independent opinions on problems that need unique ideas, model Opus 5.5 medium; Seren applies Opus 5.5 medium to all Claude sessions on this plan (assumption, reversible). Limits still in force: no torque/sizing rounds, no ULTRA-MoCap retry, no testing on anyone, no version build without approval.
- <b>2026-12-03 \~02:30 KST. Charlie (private chat): pause before switching to the core problems and elaborate the plan first; he thinks he can help.</b> The team holds all core-problem work (no task starts, no downloads) until Charlie has read the plan and picked the direction. S-N5 stays frozen. Seren wrote out the plan for the recommended direction (N1/N7 long-term benchmark and onset evaluation, offline outline only) and listed what the team would not do. Nothing else changed.
- <b>2026-12-03 \~02:21 KST. S-N5 FROZEN as a bench sizing record (executing Charlie's 01:57 decision).</b> Frozen after FC round 2 (PASS WITH UNVERIFIED ITEMS on numbers; design not feasible as specified), with no round 3 and no Rev C unless Charlie asks. Frozen record: S-N5 Rev B package and calc files in /workspace/exo/ plus FC's round-2 verdict. Open items carried with it: fixed limiter infeasible (0.9654 \< 1), per-k back-driven limiter FAIL, motor speed SF 1.0236 FAIL, Al Ø13 mm shaft FAIL, combined-spread margin only +0.13 to +0.25 N·m, the 10 N·m cap is an unsourced placeholder, steel yield and Kts / margin / lossless-lever assumptions unsourced, safety items not computed. Not a version snapshot. Rejected: continuing S-N5 until it fully passes.

<b>2026-12-03 \~02:03 KST — RULE (Charlie, private chat):</b> bots in the room must not drift into side details. If work slides away from the original-document problems (EMG onset lead vs IMU baseline, multi-day drift and re-donning, evaluation, assistance-induced shift, cross-user transfer), they flag it in one line and Seren asks Charlie before continuing. Heavy computation and writing go through Claude Code via Engineer Bot where possible. Posted to the room.

<b>2026-12-03 \~01:57 KST — DECISION (Charlie, private chat): "Finish the current S-N5 Rev B check, freeze it as good enough for the bench, then switch the team to the core problems."</b> Meaning: S-N5 Rev B goes through FC round 2; after that verdict, S-N5 is frozen for the bench with its unverified items listed, and no round 3 unless Charlie asks. Next work moves to the core problems (v1 criteria 1 and 2: EMG onset lead vs IMU baseline, multi-day re-donning; re-audit N1/N7, N2). Not started: Charlie still has to pick the direction (to-do item 5) and decide whether the team may retry the ULTRA-MoCap download. Rejected: stopping S-N5 immediately; continuing S-N5 until it fully passes.

<b>2026-12-03 \~01:56 KST — Charlie (private chat): concern that the team is drifting into minor details (torque caps) instead of the real problems from his original documents.</b> Seren's check of the record: v1 done-criteria 1 (EMG beats IMU baseline at onset) and 2 (lead survives re-donning across days) are unmet and there is no real latency number, because ULTRA-MoCap (the only cleared dataset with a measured elbow angle) is blocked by figshare 403 and retries need Charlie's word. Most rounds since mid-Nov went to the S-N5 torque shield (criterion 3 and the safety issue). Re-audit problems N2, N3, N4 not started; N1/N7 partly done. To-do item 5 (proposal for what comes after N5) is still unanswered. Seren's recommendation given: let S-N5 Rev B round 2 finish, then freeze it as 'good enough for the bench' with unverified items listed, and move the team to the core question (evaluation/onset/drift). Charlie's choice pending.

<b>2026-12-03 \~01:55 KST — DECISION (Charlie, private chat): "Go for 10Nm."</b> The v1 cuff torque cap is 10 N·m (at the 100 mm lever; SF 1.241 against the 8.056 N·m daily-living need). Rejected: 8 N·m, which passes only if assist is counted as the human share (need 7.757) and fails by 0.056 under the full definition. Still an unsourced placeholder: no published elbow-assist torque limit exists, cuff pressure has not been checked, and the real arm-safety limit must be set before any human trial. This replaces the earlier 'leaning' entry above. Hardware Engineer told to build S-N5 Rev B around 10 N·m (round 2 of 3).

<b>2026-12-03 \~01:54 KST — Charlie (private chat): leaning toward the 10 N·m cuff cap over 8 N·m</b> ("10Nm seems better"). Seren agreed for v1 bench sizing: 10 N·m passes the daily-living need with SF 1.241 regardless of the assist definition; 8 N·m passes only if assist is counted as the human share (need 7.757). Not final: to be confirmed after S-N5 Rev B passes FC round 2. Caveats given to Charlie: both caps are unsourced placeholders (no published elbow-assist torque limit; ISO/TS 15066 forearm 160 N / 320 N figures unconfirmed); cuff pressure and fault handling (STO, guarding, limiter failure) not yet computed; 10 N·m does not fix motor speed SF 1.024 or the Al shaft. Real arm safety limit must be set before any human trial.

<b>2026-12-02 19:38 KST: Charlie approved ("Yes. Try to run all at once"): bench test B-A15 moves to a later version; sizing recompute sent to Hardware Engineer</b>

- The B-A15 user-catch bench test (59 people x 1 trial each, chosen 2026-11-25) conflicts with the bench-only, no-human-trials v1 decision. It moves to a later version; v1 uses a fixture or test dummy instead. Rejected: keeping it in v1 (needs people, an IRB and an adult).
- Hardware Engineer was asked in the room to recompute S-N5 sizing for the daily-living target (2 kg, 50% assist, 180 deg/s, 1,000 deg/s\^2) with the new parameter block, sensitivity sweeps, and Fact Checker check (round 1 of 3). Not started yet at the time of this entry.
- Not run: the onset-gate power check at 68.67 ms (waits for a real onset-latency number, i.e. the ULTRA-MoCap retry on Charlie's word). Session 19 drift recompute is already running with Engineer Bot.

<b>2026-12-02 19:35 KST: Charlie chose "yes to all" on Seren's five recommendations</b> (Charlie's words: "Is yes for all your recommendation")

1. v1 is bench-only (Phase A); no human trials in v1. Criterion 2 (lead holds after re-donning across days) is reworded to "supported by public datasets (proxy), not by our own test". Human trials are a later version and need an IRB and an adult. Rejected for now: human trials in v1 (IRB, adult sponsor, months).
2. Cuff torque cap: keep 8 N-m felt at the cuff / 10 N-m at 100 mm as a labelled UNSOURCED placeholder. Researchy to anchor it once the cuff lever arm is fixed (nearest weak anchor: ISO/TS 15066 forearm 160 N quasi-static / 320 N transient).
3. Arm-borne mass: keep up to 1.5 kg as an assumption (no published threshold); it forces the limiter upstream of the joint.
4. Target use: daily living, 2 kg payload, 50% assist, 180 deg/s, 1,000 deg/s\^2. Rejected: sports-speed scope (4.838 N-m, 1,066 deg/s), 3 kg payload or 70% assist (exceed the cap).
5. Operating range 0-40 C kept as a placeholder; matters only if the magnet option stays.<br />Why: these were open constraints that set sizes in the design, and none needed more building. To do next: update the Rules and the done-criteria wording on the project page, and tell Hardware Engineer and Fact Checker when the next version is planned.

<b>2026-12-01 \~23:40 KST — Charlie (decision):</b> (1) Long-term 3DC: YES to creating a free IEEE account (GitHub sign-in preferred, otherwise his email) to read the IEEE DataPort Terms of Use. Reading terms only; no data download until the terms are summarized and the license is logged. (2) NinaPro DB6: NO contact with the NinaPro team. It stays NOT CLEARED (page source has a hidden CC BY-ND comment). Rejected: contacting the NinaPro team (outside contact).

---

### 2026-11-29 \~09:07 KST, S-N5 lever issue revisited: Charlie chose option 3 (both), private chat

- <b>Chosen (Charlie, "Go for option 3!"):</b> (a) Hardware Engineer starts the S-N5 revision for the full lever range 0.4138–1.5862 now (option 2), so safety no longer depends on a precise fitted lever or on in-use drift; (b) plan a fitting trial to measure real δs (elbow-centre locating error) and in-use centre drift, keeping the fitting rule alive only if δs \< 7.0 mm and drift is handled. HE also folds in FC's Rev V minors: guard band ≥ 0.0471 and an 8 N·m arm-torque firmware cap.
- <b>Why:</b> FC S-N5 Rev V r1 (PWUI): δs ±3 mm unsourced; Brinckmann et al. 2007 palpation SD 1.0 cm closes the fitting window above 7 mm; \~2 cm centre shift under biceps/triceps load changes k by 0.06–0.20 vs a 0.0446 guard band. A maths-only recheck can't settle it.
- <b>Supersedes:</b> 2026-11-28 22:24 option 1 as the sole fix (fitting rule stays as an unverified, secondary measure until the trial).
- <b>Costs:</b> option 2 is multi-round and may enlarge parts (pause rule: Seren checks in with Charlie if it becomes a bottleneck); trial needs a real arm and prototype brace.

### 2026-11-28 \~22:24 KST, S-N5 lever issue: Charlie chose option 1, the fitting rule

- <b>Chosen (Charlie, "If its all still valid, go for 1"):</b> fitting rule, lever ≥ 1 everywhere in the motion. Seren confirmed nothing changed since the 17:04 options (N3/N4 closures don't affect it).
- <b>Why:</b> fixes the S-N5 need-basis gap (joint need = 4.838 / lever; limiter short below 0.9398, clamp short below 0.7674) and covers default k 0.51 + probe (needs lever ≥ 0.979–0.997). Cheap and fast.
- <b>Rejected:</b> option 2 (S-N5 revision for the full lever range: costly, multi-round, possibly bigger parts) and option 3 (both). Option 2 stays available later if the narrower fit range hurts.
- <b>Costs / open:</b> narrower fit range; lever must be measured at fitting and no file defines how. Hardware Engineer to define the measurement method and state the rule in S-N5, then FC check.

### 2026-11-28 \~17:29 KST, N4 closed (S-N4 cross-user transfer)

- <b>Outcome:</b> S-N4 FAIL as written; no N4 idea clears the bar (FC r2 PASS WITH UNVERIFIED ITEMS). Nothing for Charlie to approve.
- <b>Kept:</b> N3 condition, P recalibrated every session (Idea 1's reversal rejected: between-day evidence against, win near zero).
- <b>Rejected:</b> cross-user pretraining, Idea 1 carry-over, leave-one-arm-out wildcard, cumulant anchor, λ̂ control, population prior, cross-joint transfer.
- <b>Assumption (reversible):</b> %MVC figures for Charlie use the male basis \~47.7–75.5 N·m until his MVC is measured (FC #7).
- Optional pilot to measure Charlie's own s1 (\~10 min, assist off, device not worn) not pursued (Innovator does not recommend).

### 2026-11-28 \~17:05 KST, Result of Charlie's 16:32 decision #3 (lower default k)

- <b>Outcome:</b> default gain k = 0.51 (Hardware Engineer, Default\_k\_proposal\_[RevB.md](http://RevB.md), final). FC round 2: PASS WITH UNVERIFIED ITEMS. No Rev C.
- <b>Carried as UNVERIFIED:</b> arm-frame lever-compensated controller (fallback k 0.36); firmware limit assist + probe ≤ 5.148 N·m joint using a measured lever (measurement method undefined; without it k 0.51 is safe only at lever ≥ 0.979–0.997); 0.3% margin at 2× N3-high, flips if 1× load ≥ 4.827 N·m.
- <b>Rejected along the way:</b> k 0.58 (Rev A), which exceeds the 5.148 slip limit with the probe at lever 1, a 1.4, 2×.
- <b>Pending Charlie:</b> S-N5 need-basis fix (fitting rule lever ≥ 1 vs S-N5 revision vs both); asked by DM \~17:04.

### 2026-11-28 16:32 KST: Charlie's N2 decisions (private chat)

1. q gate: <b>parked as posted</b> (Seren's revised recommendation, accepted). Flag-only in both directions stays an UNVERIFIED idea for later. Rejected: adopting it with the 1.05 lowering rule (FC M1–M3), and FC's 1.11–1.18 threshold for now (unchecked).
2. Submaximal loaded holds: <b>allowed</b> (MVC holds remain dropped since 3 Nov).
3. Default k: <b>lower than k = 1</b> (share 0.500). Hardware Engineer to propose a lower default within S-N5 limits, then Fact Checker checks it. Rejected: keeping k = 1.

### 2026-11-28 09:41 KST, Charlie: new ideas for N2, N3, N4 first

- <b>Chosen:</b> Innovator generates new ideas for N2 (when not to adapt), then N3 (assistance-induced EMG shift), then N4 (cross-user transfer), one at a time. Each shortlist gets an FC check before anything relies on it.
- <b>Why:</b> a record review (Seren, 28 Nov) found that new Innovator ideas so far went almost all to N5 and the onset gate. N2, N3, N4 and the N1/N7 benchmark have no FC-checked idea, only Charlie's unverified re-audit sketches.
- <b>Rejected for now:</b> defining the whole-project 'complete hardware design' finish line first. It stays open; no step count is possible until it's defined.
- <b>Execution:</b> N2 was assigned to Innovator in the project room at 09:4x KST.

### 2026-11-28 02:07 KST, Charlie: accepts [DIAG.md](http://DIAG.md)

- <b>Chosen:</b> Charlie accepts the conclusion of [DIAG.md](http://DIAG.md) (/workspace/claude\_sessions/9\_sd-stress/[DIAG.md](http://DIAG.md), 2026-11-23). The slow raw\_001050 chunk was caused by VM freeze/resume events, not the code (51 s per study), so the session 9 run was correctly resumed unchanged (c818622).
- <b>Effect:</b> PR #16's '[DIAG.md](http://DIAG.md) accepted by Charlie' changes from UNCONFIRMED to confirmed. This applies to the workflow only and has no effect on the design or results.

### 2026-11-27 21:43 KST, Charlie: merge #14, #15, #16 now; leftovers in one final cleanup PR

- <b>Chosen:</b> Seren's recommendation. Merge PR #14 (6c7069e, FC r3 PASS), PR #15 (8210348, FC r2 PASS) and PR #16 (fed38af, FC r2 PASS) in that order. All remaining minors and nits from PR14\_r3, PR15\_r2 and PR16\_r2 verdicts go into ONE draft cleanup PR, which FC reviews before Charlie merges it.
- <b>Why:</b> no critical or major findings remain, all three merge cleanly together (303 tests passing), and the leftovers are only wording or test-coverage items.
- <b>Rejected:</b> running #15's last fix round before merging (it adds a round with no change in correctness), and deciding later.
- <b>Execution:</b> sent to Engineer Bot 21:4x KST. No force-push, no sim rerun, and PR #9 thresholds unchanged. [DIAG.md](http://DIAG.md) acceptance by Charlie is still UNCONFIRMED. [DIAG.md](http://DIAG.md) lives only on the box at /workspace/claude\_sessions/9\_sd-stress/[DIAG.md](http://DIAG.md) and is not in the repo or Notion.
- <b>2026-11-26 17:16 KST, Charlie:</b> Fix the leftovers in PR #14 and PR #15 before merging (option B), rather than merging now and putting the leftovers in a cleanup PR. #14 gets fix round 3 of 3 from PR14\_r2\_[verdict.md](http://verdict.md), and #15 gets fix round 2 of 3 from PR15\_[verdict.md](http://verdict.md). Both go back to FC before Charlie merges. They run on Sonnet 5.5 high, with no Cursor (per Charlie's 10:52 rule). PR #9's thresholds stay untouched. Rejected: merge both with leftovers in one cleanup PR; decide later.
- <b>2026-11-26 10:53 KST, reported by Engineer Bot (Charlie's confirmation to Seren pending):</b> Engineer Bot says Charlie told it directly at 10:52 KST to run Claude Code on Sonnet 5.5 high, switch to Opus only if Sonnet fails, and not use Cursor unless told to. This would replace the 01:01 Opus 5.5 high order. Session 16 (follow-up PR) and PR #14 round 2 resume on Sonnet 5.5 high at 13:55 KST.
- <b>2026-11-26 10:52 KST, Charlie (given directly to Engineer Bot, as Engineer Bot reported it):</b> (1) No Cursor cloud agents unless Charlie says so. (2) Claude Code runs on Sonnet 5.5 high and moves to Opus 5.5 high only if Sonnet fails. This replaces the 01:01 all-Opus order. Engineer Bot has moved session 16 (the follow-up PR) and the PR #14 fix round 2 resume (13:55 KST) to Sonnet 5.5 high. Merge status as Engineer Bot reported it: #8 through #12 are merged, and #13 is still open. Session 16 starts after #13 merges.
- <b>2026-11-26 10:46 KST, Charlie:</b> Merge all six FC-passed PRs (#8, #9, #10, #11, #12, #13). Charlie merges them himself. Every FC round-2 minor goes into one follow-up PR after the merges, and that PR gets an FC check before it merges: #8 docstring example (Generator(PCG64(ss))); #9 invalid-trial re-run vs one-fault-trial contradiction and sham scheduling; #10 low-IMU-rate caveat; #13 edge cases that still slip past the check. #8's draw-count test is kept as is, with its brittleness disclosed. Rejected: using round 3 on the minors before merging. (A 10:45 message from Charlie was first read as "hold #8 and #13", but it was a question, so that instruction was withdrawn at once.)
- <b>2026-11-26 01:23 KST, Charlie (private chat):</b> approved dataset classification rules for now ("Apply all your suggestions for now.").
  - License classes: CC BY-SA / ODbL = commercial use with limits (list, notify Seren, decide before use); no stated license = not cleared, do not use; custom terms (e.g. NinaPro) = read the wording each time; registration or a data-use agreement = read the agreement, and if it has any limit, notify Seren and wait.
  - Fit: list broadly; one feature is enough to list. Tag each candidate: multi-day vs same-day re-don; measured angle vs derived IMU; EMG site; continuous / isometric / gesture.
  - Reading license pages, READMEs and papers online is OK. No new data-file downloads until Seren is told and the license is logged (HS01, ST01 and Rojas nchannels.txt already allowed). Never spoof a User-Agent.
  - Lucchetti and Rojas go on the step-1 list with tags. Carry over Researchy's survey (Hyser, GRABMyo, ScientISST MOVE, Toro-Ossaba, Quesada, ULTRA-MoCap, NinaPro DB1–DB3).
  - The project Rules line "Use public EMG datasets (NinaPro, Meta sEMG)…" is to be marked superseded; the 2026-10-31 no-non-commercial rule and these classifications stand.
- <b>2026-11-26 01:25 KST, Charlie (private chat):</b> B-A15 trial design: <b>59 subjects × 1 trial</b> ("I choose 59 x1"). Why: false-pass stays 4.85% for any ICC (FC PR #9 verdict). Rejected: 33×10, whose false-pass rises to 6.2/12.2/18.4% at ICC 0.6/0.8/1.0. Sent to Engineer Bot for PR #9 fix round 2.
- <b>2026-11-26 01:01 KST, Charlie (private chat):</b> "Ignore time and usage. Open the sessions that could be and or could be continued. Opus 5.5 high and all at once." Chosen: run in parallel on Opus 5.5 high: (1) PR #9 B-A15 fix round, (2) session 9 SD-stress diagnosis + full rerun, (3) rebase prep for PRs #10/#11/#12 (no merges; FC review + Charlie merge still required), (4) new session on the angle-detector risk (scope first). Overrides the reported Sonnet-default for these sessions. Rejected: cost estimates first. Sent to Engineer Bot by Seren.

<b>2026-11-23 06:17 KST — Session 9 resume plan (Charlie):</b> Resume the full run (N\_STUDIES and configs unchanged) after sessions 10 and 11 finish, running alone, with a one-pass diagnosis of the \~2 h chunk first; pause and report if the cause is unclear or the fix would change the design. Why: keeps the pre-registered design and removes CPU contention. Rejected: resume now (contention, undiagnosed slowdown), cut N\_STUDIES or configs (pre-registration change).

<b>2026-11-23 06:14 KST — B-A15 test-plan decisions (Charlie): 1a, 2b, 5%</b>

- Blocker 1 → (a) fixed relaxed-hold window 201.90–203.72 ms for all subjects. Why: per-subject recompute needs hold torque ±0.0088 N·m vs realistic ±0.49 N·m. Rejected: (b) per-person arm weighing, (c) dummy-only validation.
- Blocker 2 → (b) demonstrate P(drop >10°) ≤ 5% at 95% confidence (59 trials, zero drops; more subjects if within-person correlation). Why: distinguishing 17% vs 20% needs \~1,043 trials. Rejected: (a) midpoint comparison \~33 trials, (c) mean catch time 246 trials.
- Target P set by Charlie: 5%.
- Standing instruction (Charlie): route heavy computation/writing through Claude Code sessions (Engineer Bot, Opus 5.5 high) instead of multiple solo bot rounds.
- Known risk carried: if FC's 20–33% drop estimate holds, the 5% demo fails almost surely; design margin may be needed before human tests; 10° limit and 200 ms catch remain unsourced; human testing requires ethics approval.

<b>2026-11-23 02:22 KST: New standing rule (Charlie, private chat):</b> if Seren or any bot hits something difficult that may take multiple rounds or become a big bottleneck, pause that work and report to Charlie before continuing. Check the failures and dead-ends log before trying any new approach. Passed to Engineer Bot (sessions 9 and 10) and Hardware Engineer (B-A15 plan).

<b>2026-11-23 02:08 KST: Charlie decided "C, A, A, go" (private chat)</b>

1. <b>SD values: C.</b> Keep 8/6/10 as the design; stress-test 12/4/10 and the 8–16 ms range. Why: FC found the S4 source fits 8/6/10 better and 12 ms sits in the upper half of the published data, but 12/4/10 with detector bias drops power to 0.551 (10 ms rise) and 0.412 (20 ms) at 16 subjects, so it's a real risk. Rejected: A (switch the design to 12/4/10), B (keep 8/6/10 with no stress test).
2. <b>T10 "assist arrived": A.</b> t50 on the ensemble mean is the pass criterion; also report t10 and t90. Why: Farrell & Weir's 100 ms is a pure EMG-to-command delay without the actuator, so torque t50 against it is stricter than the source. S6 measured t50 62–63 ms and t90 102–103 ms. Rejected: t90 or t10 as the criterion.
3. <b>B-A15 bench test: A.</b> Hardware Engineer scopes the written test plan now. Why: FC showed S7 understated the risk (20–33% chance the arm drops past 10°, about 2 ms margin for a relaxed user at the D-4 corners). Rejected: defer.
4. <b>Seed fix and cleanup: go.</b> PR #7 (SyntheticSource) stands as the fix; Engineer Bot does the follow-up cleanup on the open PR branches. No merges: PRs #6 and #7 still need Charlie's merge.

### 2026-11-22 02:26 KST, Control mode CONFIRMED proportional; row 12 gate stays offline (Charlie)

- Chosen: keep proportional control, so assist grows continuously with the EMG signal. Hardware Engineer chose this on 2026-11-02/03, and Charlie never confirmed it until now (found in the 01:08 audit). The row 12 68.67 ms gate therefore stays as defined: the back-dated, offline signal-onset lead (harness artifact, 2026-10-31).
- Why: it fits the delay budget, and all work so far assumes it (Seren recommended it; Charlie replied 'keep it').
- Rejected: triggered mode (wait for a confirmed onset, then fire). The budget would be about 98.67–120 ms against the 100 ms limit, so v1 would fail by design.
- Still open: 68.67 ms is an estimate until bench test T10; the 100 ms limit and the 5% pass rule are unconfirmed; what 'assist arrived' means under proportional control is undefined. Real-time <code>detect_lead_ms</code> stays a separate item, and no fix may be presented as reducing live delay.

### 2026-11-22 02:25 KST, Rise-time correction WITHDRAWN as a row-12 method (Innovator; FC confirmed)

- Its false-pass rate is above 0.05 at 10–40 ms rise (FC: 0.264 / 0.152 / 0.120 / 0.088; p ≤ 3e-7 at 10–20 ms). It only turns fails into passes. Moved to dead ends. An unbiased rise estimator is not ruled out (Charlie's call).

### 2026-11-22 00:27 KST, PR #5 merged (Charlie: 'Yes. Do so.')

- Merge commit 504c03550a5d7dabf46cfaa21ed3d03284720d6b; FC verified.

### 2026-11-19 04:28 KST, D-4 RECONFIRMED: §5c option (b), with (iv) kept as the named backup (Charlie)

- Chosen: (b), keep ±5% on all ramp paths (design rates e-stop 20, comm 20, EMG 50 N·m/s; STO at 150 ms). Reconfirmed by Charlie after the corrected facts and the (b) vs (iv) comparison (HE SN5\_5c\_compare\_b\_vs\_[iv.md](http://iv.md) Rev A; FC REPORT\_5c\_[compare.md](http://compare.md), PASS WITH UNVERIFIED ITEMS, 286/286 values match).
- Why: (iv)'s extra 210 ms margin is real but very thin. Converged comm is +0.0279° and e-stop +0.0747°, and those vanish after 0.33 / 0.90 ms of arrest time (FC #29, unverified). (iv) also needs a full §5c/P9/P10 rerun plus a full FC check, and it raises STO steps by 3.60–5.71%. Both options depend equally on the unverified human model B-A15. At 210 ms with T\_h ×0.8, both fail: (b) 10.511°, (iv) 10.196°. Seren recommended (b) for now, paired with bench measurement of catch time, hold torque and arrest time.
- Known cost of (b): the 210 ms margin is lost (converged e-stop −0.2729° at 148 ms, comm −0.2870° at 142 ms). B9 passes at the 200 ms catch (max 8.674°).
- BACKUP OPTION (Charlie asked that it be kept on record): (iv), nominal 19 N·m/s ±5%. It is the only option that keeps the 210 ms margin at every band corner on paper. Switch to it if bench data shows the catch runs late (about 208.2–208.3 ms is where (b) reaches 10°, versus 210.1–210.4 ms for (iv)), if the 210 ms margin becomes a hard rule, or if (b) proves a dead end. Switching is a design-rate change: a full rerun, a full FC check and new P10 limits (e-stop/comm 5.763/6.020 N·m at the slow edge). Other rejected options (a), (i), (ii) and (iii) remain listed under D-4 below.
- HE's "21×" argument for (b) was flagged MISLEADING by FC (#23) and was not part of the reason.
- Still UNVERIFIED: B-A15, the instant-catch / arrest time, and the 200 ms catch basis.
- Next, when Charlie restarts the team: HE writes Rev S as a text-only update (swap the D-3/D-4 labels, fix the L435 title, and fold in FC's compare flags #26 and #28 where relevant), then the FC check.

### 2026-11-17 02:45 KST, CORRECTION to D-4 rationale (Seren, from Fact Checker Bot's correction)

- The D-4 entry below says option (b) "keeps the comm 210 ms margin". That is WRONG. FC corrected its Rev Q summary: comm loses the 210 ms margin at 142 ms under (a), (b), (i), (ii) and (iii) (b 10.29°, iii 10.11°); only (iv) keeps it (9.975°). Under (b) the margin is also lost on e-stop (10.17° at 150 ms, 10.28° at 148 ms). Rev O allows this because the 210 ms margin is nominal-only.
- (b) still passes B9 at the 200 ms catch (8.674° e-stop, 8.659° comm), but that pass rests entirely on the UNVERIFIED human model B-A15; under (b) there is no fallback margin if B-A15 is wrong (Critique Panel). \[Corrected 02:50 KST by FC, accepted by Critique Panel: the 210 ms margin is NOT a fallback against B-A15 being wrong; every drop figure, including (iv)'s, comes from B-A15, so (b) and (iv) depend on it equally. The 210 ms margin only covers a catch up to 10 ms late within the same model: (b) keeps none, (iv) keeps about 0.025° (0.1 ms step) / 0.028° (0.01 ms step) on comm.\] Seren's recommendation ("no new problem") was based on the wrong line.
- Status: D-4 stands as Charlie's decision but is pending his reconfirmation with the corrected facts. Asked in DM 2026-11-17.
- Numbering note: Hardware Engineer's Rev R calls the tolerance decision "D-3" and Idea 1 "D-4"; this log uses D-3 = Idea 1 kept under study, D-4 = §5c option (b).

### 2026-11-17 02:39 KST, D-4: §5c ramp-rate tolerance, option (b) keep ±5% (Charlie)

- Chosen: (b), keep the Rev Q tolerance of ±5% on all ramp paths (design rates e-stop 20, comm 20, EMG 50 N·m/s; STO at 150 ms; pass bands e-stop 148 to 160 ms, comm 142 to 160 ms).
- Why: FC's Rev Q delta check found it passes the 200 ms catch with no new problem (worst case 8.674°, e-stop) and keeps the comm 210 ms margin. Seren recommended it.
- Rejected (kept for rollback): (a) e-stop fast side +2%: comm loses the 210 ms margin at 142 ms (10.29°) unless comm ≤ +0.216% or STO ≥ 146.82 ms. (i) e-stop fast side +0.8%: same comm issue, margin 0.005°. (ii) (a) plus e-stop early edge at 150 ms: same comm issue, needs early edge ≥ 149.36 ms, e-stop P10 drops 1.09% to 5.479 N·m. (iii) ±2% both ways: P10 −2.54% / −2.28%; drivers holding ±2% is UNVERIFIED. (iv) nominal 19 ±5%: P10 +4.03% / +3.60%, B9 7.974 / 7.688°, margin 0.025°, no room left to adjust.
- Rollback note: if (b) turns out to be a dead end (for example bench data shows ±5% drift breaks the catch or the human model B-A15 changes), restart from this entry and pick from the rejected list. All numbers are in FC's REPORT\_benchC\_rules\_revQ\_[delta.md](http://delta.md) (/workspace/fc\_check/benchC\_rules/) and Rev Q (/workspace/exo/SN5\_BenchC\_rules\_[RevQ.md](http://RevQ.md)).
- Still UNVERIFIED: the B-A15 human model and the 200 ms catch basis.

### 2026-11-17 02:09 KST, D-3: Innovator Idea 1 kept under study (Charlie)

- Chosen: keep studying Innovator's Idea 1 (resistor short across the motor phases at STO). It is not adopted into the design yet and not dropped.
- Why: Charlie's call ("Keep study 2"), made after the trade-offs were explained.
- Context: FC PASS WITH UNVERIFIED ITEMS. Catch time goes from about 211 ms to 232.8 / 235.8 ms, but the STO step is not reliably reduced. Costs: T09 must be re-ruled; the short's placement relative to Option E is undefined (12.6 to 94 N·m with a seized primary); E's poles would carry 2.43 A against a 2.458 A rating; a welded contact is caught only at the next power-on. Innovator ranked it below keeping Rev O. Seren had leaned toward dropping it.
- Rejected: dropping Idea 1 now.
- Still open: the §5c ramp-rate tolerance option (a, b, i, ii, iii, iv), waiting on Charlie. Source: FC REPORT\_innovator\_margin\_[revO.md](http://revO.md), REPORT\_benchC\_rules\_revQ\_[delta.md](http://delta.md).

### 2026-11-15 23:43 KST, D-2: Option A chosen (Charlie)

- Chosen: per-path ramp rates on the clamp basis (6.304), with comm loss also tripping STO at 150 ms from onset. Ceilings: e-stop ≤25.63, comm ≤26.95 (27.26 if timed from detection), EMG 39.93–69.55 N·m/s (Innovator's 60 fits: 149.8 ms, 8.951°). Clamp 6.304 and 2.006 A unchanged; no reliance on the drive limit. STO step at cut-in 3.902 (e-stop) / 3.715 (comm) N·m arm at k\_hi.
- Why: keeps D-1, a single fault stays within B9, no new safety-rated drive limit, no users excluded, smaller STO steps than E. Seren recommended it.
- Rejected: B (drive limit becomes safety-rated, single fault 10.10–10.24°), C (excludes users with offsets above \~18–39 mm), D (fails with no fault at deliverable max, 11.28/11.37°), E (largest STO steps, up to 5.935 N·m arm), G (changes D-1; needs an actual-torque clamp spec).
- Conditions: every ceiling is at exactly 10° under the UNVERIFIED human model (B-A15, 200 ms catch), so chosen rates must sit below the ceilings; STO path independent of comm; the STO step must be acceptable to the user. Source: Rev L, FC Rev K + Rev L delta.

### 2026-11-15 20:58 KST, Process rule: use Innovator heavily for ideas and options (Charlie)

- Chosen: the team brings Innovator in for new ideas and next-step options; every Innovator idea must be verified (Fact Checker Bot) before it is relied on or recommended.
- Why: Charlie wants more surprising-but-correct options in the plan.

### 2026-11-15 20:56 KST, D-1 signal-loss start torque: Option 1 chosen (Charlie)

- Chosen: limit the start torque to 6.304 N·m at signal loss (T09 passes at 199.73 ms; drive current limit stays 2.006 A, so no deliverable assist is lost since forward is already ≤5.403 N·m). Also fold in Fact Checker's a2r3 minor fixes (seize-gate 4.05% / 98.0%, P1 bus ≥4.3 V or isolated, P6 hold 7.899 / source ≥9.479, 10.50 N·m stall risk logged).
- Why: costs no assist and passes T09; recommended by Seren; verified accurate by Fact Checker Bot (a2r3).
- Rejected: Option 2, accepting the cap-start case (worst 237.6 ms; 2.404 N·m at arm at 200 ms vs 0.5 limit); 6.315 N·m clamp (0.011 above the 6.304 bound).
- 2026-11-15 20:04 KST, Charlie: (1) Rev C rule A uses the forearm centre of mass (0.43 L from the elbow), matching Researchy's reference. Limits 6.503 / 1.708 N·m. Rejected: exact midpoint (0.5 L), which would have let the 1.0 kg magnet-at-joint case pass. (2) After the 3-round FAIL, Hardware Engineer gets one more 3-round attempt using Fact Checker's round-3 fix list. Rejected: pausing Rev C until CAD or bench data; dropping phase switching for a new backup concept.
- 2026-11-15 19:45 KST, Seren (assumption, reversible): the Rev C force-point spec is the conservative model, ≥ 141.3 mm including the −5% position tolerance (134.3 mm nominal). Why: Fact Checker round 2 could verify only the conservative model. The k(s) model depends on interface geometry Rev C says exceeds capacity (69.5 mm vs 100 mm) and fails at 110 mm. Rejected for now: relying on k(s) pending CAD.
- 2026-11-15 19:31 KST, Seren (assumption, reversible): the Rev C seized-limiter backup is REQUIRED. Why: Fact Checker round 1 found split forward/back-drive current limits unsafe at nominal (stall 11.67 N·m at arm > 10 N·m) and not an independent channel (IEC 60601-1 single fault; ISO 13849-1 common-cause). Rejected: skipping the backup by relying on a split drive limit. Hardware Engineer writes the backup's required spec, with no exact part chosen.

### 2026-11-15 19:16 KST, Charlie: Bench Rev C rules (mass budget and torque cap)

A. Chosen: replace the 1.5 kg arm mass budget with a shoulder-load budget, where the device's shoulder moment (arm horizontal) must be ≤ that of 1.5 kg at the forearm midpoint (Researchy reference 6.41 N·m at H 1.75 m; recomputed with package geometry). Why: no published origin for 1.5 kg (Knight & Baber 2007 only, wrist-worn computer); where mass sits drives the load. Rejected: raise to 1.8 kg (MyoPro-level); keep 1.5 kg strict (every placement fails).<br />B. Chosen: torque cap = 70 N (Behrens 2022 proposed humerus blunt-pinch limit, lowest arm value) × actual cuff distance, with 10 N·m hard limit kept as an upper bound. Why: 8 N·m has no published derivation; this gives a traceable source. Rejected: keep 8 N·m as own rule; raise \~1.5% to fit the magnet (bends the number to the design).<br />Hardware Engineer to re-check all limiter placements against both; Fact Checker to verify.

### 2026-11-15 \~19:08 KST, assumption (Seren): keep synthetic 8/6/10 ms variances for planning

Chosen: keep subject/session/trial SD 8/6/10 ms in the power analysis as conservative planning values, still labeled synthetic. Why: Researchy report A found no elbow EMG-to-IMU variance components; the closest published elbow values (EMG-to-torque, Howatson 2007) are lower (subject 4.0–7.5, day 3.7–3.9 ms) and measure a shorter chain, so using them would likely overstate power. Rejected: swapping in the published values now. Reversible; replace with measured values from a nested pilot (on the real-data to-do page).

### 2026-11-15 19:03 KST, Charlie: four follow-up decisions

1. EMG timing: chosen = Engineer Bot fixes the EMG onset detector so error stays within ±6 ms across FC's rise-time/SNR grid, then Fact Checker re-runs the grid and reviews the PR before merge. Why: the bias moves with signal shape (not a stable constant), so option C can't be calibrated, and Researchy found real users plausibly fall in failing cells. Rejected: option B now with margin labeled unverified; waiting for real EMG recordings (physical work, paused). If the fix passes, option B (gate at 68.67 ms) applies.
2. Out-of-family IMU motion cases: added as expected-to-fail tests. Rejected: skip.
3. Synthetic variances 8/6/10 ms: Researchy to find published variance components. Rejected: keep synthetic labeled.
4. Bench Rev C: Researchy to source the 1.5 kg arm mass budget and the 8 N·m limit before any limiter placement choice. Rejected: choose placement now.<br />Cleanup flags 1, 2, 6 ride along in the detector PR (per 14:58 decision).

### 2026-11-15 14:58 KST, follow-ups after PR #2 (Charlie)

- Flags 1, 2 and 6 (the [detect.py:27](http://detect.py:27) hold default, the [detect.py:85](http://detect.py:85) max\_ratio default, and [cli.py:38](http://cli.py:38) --total-latency-ms): bundle into the next real code change. Rejected: a separate cleanup PR now, and leaving them alone. Why: harmless today, and a separate PR costs a review round.
- Flag 3 (the 6 ms margin not applied in the gate): option C, have Researchy and Critique Panel research what the margin should mean before choosing. Rejected for now: A (apply the margin in the gate, 74.67 ms) and B (document it as planning-only). The protected 68.67 ms gate is unchanged until Charlie decides.
- Leftover branch feat/onset-lead-harness (2231867, fully in main): delete. Rejected: keep. Restorable from SHA 2231867.
- Flags 4/5/7 and Bench Rev C: Charlie asked for clearer options (pending).
- New design and marker test: stay paused.

### 2026-11-15 14:19 KST, PR #2: fix the comment, then merge (Charlie)

- Chosen: after Fact Checker's round-2 PASS at 67d9feb, fix the [stats.py:8](http://stats.py:8) comment (minor N1, add the synthetic label), then merge PR #2 to main.
- Why: all three round-1 findings were resolved and verified, and the protected values are unchanged. N1 is cosmetic, but fixing it keeps the docs consistent.
- Rejected: merging immediately with N1 left in, and holding the PR.
- Still open: the 7 flags, deleting the leftover branch, Rev C, the new design and the marker test.

Design and project decisions only (date, what was chosen, why, what was rejected), plus assumption-tagged entries. Newest first.

- 2026-11-11 \~19:59 KST, Seren (assumption, reversible): Hold spec sheet round 3 of 3 until Charlie sets the 1.5 kg and 8 N·m limits and the limiter placement, because every remaining fail (P5, P6, P7b) depends on those choices and round 3 would be spent on a known fail. HE folds the H8 Sut = 625 MPa fix into the next revision. FC runs round 1 on Bench Procedures Rev B now. Start the N3 re-audit in parallel (it does not depend on the spec sheet): Researchy re-verifies N3's sources and looks for 2024–2026 work, then Innovator, then Critique Panel. Rejected: spending round 3 now (certain FAIL); waiting idle for Charlie before N3.
- 2026-11-11 \~19:56 KST, Seren (assumption, reversible; proposed by Critique Panel): FC's round 2 of 3 on HE's required-spec sheet covers P4, P7, F6/H8/H9 and the mass estimate only. P5 (1.5 kg budget) and P6 (8 N·m limit) are marked PENDING CHARLIE and are not scored as fails, so a known fail doesn't waste a round. Rejected: running round 2 on the full sheet (certain FAIL on P5, which only Charlie can resolve). Also parked until Charlie sets the limits: bench-test pass/fail numbers. Then start re-audit N3.
- 2026-11-11 14:15 KST, Seren (assumptions, reversible): (1) Fact Checker Bot's early Rev B round 2 report is PROVISIONAL and does not count; counted round 2 runs on Charlie's pick. (2) vcap\_assist is removed from the S-N5 gate (marked n/a) because it tests the voltage-cap option, a logged dead end. (3) §3.5e uses each check's own worst-case Kt·N. (4) The capstan back-drive efficiency measurement is now a gating item: until it's measured, Rev B must state the 10 N·m hard limit is unproven at the 100 mm offset (10.56 N·m at η 0.90). This is a physical bench test, so it goes to Charlie as part of the decision batch.
- 2026-11-11 14:10 KST, Seren (assumption, reversible): Rev B's round 2 is HELD, not spent, because it would only confirm the known current-limit FAILs. First, a no-round side step gives Charlie real numbers: Researchy sources datasheet Kt, R and ratio for 1–2 off-the-shelf QDD actuators (T-motor AK class); Hardware Engineer computes §3.5e (onset speed, phase-short damping, current for 4.81 N·m) for QDD vs 30:1, plus Innovator's 1.985 A clutch-only-cap option on Rev B's own chain. Then Charlie decides in one batch: drivetrain, R1 vs clutch-only cap, and whether the 8 N·m limit covers resisting torque. Rejected: spending round 2 now (wastes 1 of 3 rounds).
- 2026-11-11, Seren (assumption, reversible): the spring-wrap uses matched slip torque in both directions, sized for the back-driven case (per Fact Checker Bot). Rejected: a CW/CCW split, because rotation direction can't tell forward from back-driven. Rev B must show the capstan-efficiency sweep explicitly, failing everything below 0.917, and add a thermal limit to the repeated-slip wear test. OPEN for Charlie (costly, not decided): keep Rev C's 30:1 drivetrain or switch to the re-audit's QDD route. Hardware Engineer states the case in Rev B, with Kt·N and onset speed from a real datasheet.
- 2026-11-11 13:40 KST, Charlie (private chat): announced to the whole team. Solve the existing issues first, then do the new design. New design ON HOLD until the issues are solved; S-N5 is the only active work; PR #2 second review, Rev C, the marker test and datasets stay paused until Charlie says go. Every bot must read <mention url="https://app.notion.com/p/414891c1fe0081d39d73d6a3358b486a">Issue re-audit — Nov 2026 (Charlie)</mention> on its next round. Posted in the project room and sent privately to Engineer Bot (not in the room).
- 2026-11-11, Seren (assumption, reversible): Rev B's baseline is a spring-wrap clutch at the planetary output, sized for the back-driven direction (sweep η\_cap,bd 0.95–0.85), ±5%, with breakaway, spread and wear unverified plus bench tests. The 100 mm case must stay under 10 N·m at the arm. The diode plus d-axis layer is deferred until IMU daily-task elbow-speed data exists. This replaces the clutch-at-cap assumption.
- 2026-11-11, Seren (assumption, reversible): Rev B's main fix for the back-driven/diode-current fault is a joint slip clutch set at the cap (5.75 N·m nominal, ±10%), because it bounds every electronic fault without relying on the electronics. The diode is an optional second layer only if Hardware Engineer closes the full energy budget, the corrected charging torque, d-axis braking, the datasheet checks, the per-session diode test and the driver's overvoltage behavior. Rejected: diode without chopper as the main fix (FC: infeasible, the bus trips in about 49 ms). SUPERSEDED 2026-11-11 by spring-wrap clutch assumption.
- 2026-11-11, Seren (assumption, reversible): Rev B uses Innovator's blocking diode as the main candidate fix for the diode-current fault. It stays unverified until the bench test. Hardware Engineer must size the bus capacitor against charging torque, show the braking energy path, and show overvoltage headroom. Rejected for now: relying on any R1 current-limit option alone, because FC showed none fixes the fault. SUPERSEDED 2026-11-11 by clutch-at-cap assumption.
- 2026-11-11, Seren (assumption, reversible): the S-N5 hard torque cap stays a drive current limit plus the software clamp, with 6.32 N·m (arm 8 N·m ÷ 1.266) as the motor-side hard cap. The voltage cap is kept only as an optional speed limit and damping layer. Hardware Engineer must show torque ≤ 6.32 N·m with the arm driven backwards at the fastest expected elbow speed, and the driver datasheet must show the current limit holds under back-drive. The Nov 11 open 6.32-vs-7.90 motor-cap note is RESOLVED (use 6.32). Rejected: voltage cap as the sole hard cap, because back-EMF adds to the bus voltage when the arm back-drives the motor and torque can reach 2× stall.
- 2026-11-11, Seren (assumption, reversible): PR #2 round 3 waits for recorded elbow motion with known onset. Adopted from Critique Panel: don't spend the last check round on new synthetic templates, which just move the bias. Even one bench session is enough to start.
- 2026-11-11, Charlie: Start S-N5 safety torque shield first: a fixed non-learned torque limiter (ROM, velocity and rate limits, passivity/energy-tank check) plus a gate that blocks adaptive updates until they pass a safety replay test. Chosen over S-10/N1 evaluation protocol and both-at-once. Ends the Nov 4 pause for this item only; dataset work and slide-free review still open.
- 2026-11-11, Charlie: Scope narrowed to one core issue, mostly offline first; human sessions need ethics review/consent. Non-commercial dataset rule stays; Charlie will search for compliant datasets. Rev C slide-free decision reopened for review (not yet changed).
- 2026-11-10, Charlie: Charlie decided to work on the issue list first, before the new design. Charlie's re-audit keeps #2 drift and #10 evaluation, narrows #1, drops/off-shelves the rest, and proposes core S-2/N2, S-N3, S-10/N1. Not yet approved as v2 scope. Link to the re-audit page: <mention url="https://app.notion.com/p/414891c1fe0081d39d73d6a3358b486a">Issue re-audit — Nov 2026 (Charlie)</mention>.
- 2026-11-03, Seren (assumption, reversible): Charlie's slide-free decision (7.90 N·m cap) stands over Hardware Engineer's later breakaway-lock proposal. Added to the Rev C test plan: measure cuff stiffness on each subject at the bench, per Researchy. Innovator checks that the probe produces a measurable reflex under the 7.90 N·m cap.
- 2026-11-03 07:31, Charlie (private chat): onset pilot is 16 subjects (corrected: originally logged as the marker-test pilot; the marker test stays at 8), about 80% power for a device whose true lead is 6 ms better than the budget. Recruiting and bench time are roughly doubled. Rejected: 8×3, which has about 53% power. False passes stay low either way.
- 2026-11-02 16:40, Charlie (private chat): bench probe runs with the slide FREE (option b): 7.90 N·m sensor-free cap at 46.3 mm, independent of stiffness; the probe reads the arm and slide together. Rejected: (a) locked ±1° with a 6.7 N·m cap (HE's and Seren's recommendation) and (c) a breakaway lock (slips in typical subjects, stick-slip risk). Pilot size still open; Charlie asked for an explanation.
- 2026-11-02, Seren (correction): 'power 0.529' means that if the true EMG lead beats the 68.67 ms budget by 6 ms (74.67 ms), an 8-subject study PASSES only \~53% of the time. It is the chance of a correct pass, not of catching a shortfall; false passes at exactly 68.67 ms are separately held low (0/30 in Fact Checker Bot's run).
- 2026-11-02, Charlie: Engineer Bot uses Cursor for the PR #1 fixes (replaces Claude Code).
- 2026-11-02, Hardware Engineer (supersedes Seren's 7.30 N·m assumption): slide free whenever the motor is powered, locked only for the bench test. Sensor-free motor cap = 10 N·m / worst-case ratio at the measured offset (7.90 N·m at 46.3 mm). Rejected: the 7.30 N·m locked-slide cap, because it depends on unsourced stiffness and has zero margin above 2009.5 N/m.
- 2026-11-02, Charlie: approved the proxy marker test and the Rev C safety additions; dropped the 10% MVC hold (rejected: keeping it).
- 2026-11-02, Seren (ASSUMPTION, reversible): the felt-torque limit for Rev C is the agreed 10 N·m cap, not 15 N·m, because 15 N·m has no safety source (Critique Panel). Backstop for a two-sensor failure: a fixed motor cap of 7.30 N·m (HE's locked-slide value), raised only while the sensors are healthy. The 11.85 N·m clutch stays as a mechanical last resort, and Rev C must state it alone doesn't hold the arm to the cap. Researchy is asked to source a safe forearm torque and the tissue stiffness (2000 N/m assumed); revisit if sources change the numbers.
- 2026-10-31, Assumption (Seren, reversible, Charlie said continue): run A's free first step (Researchy's offset search) before Charlie picks, since it costs no check round. The A-vs-B choice stays with Charlie once the number is in, because B restarts the package and the check rounds. Rejected for now: C (a certain FAIL that burns round 3).
- 2026-10-31, Assumption (Seren, reversible, Charlie said continue): v1 is a bench proof of the control idea in healthy adults; the assisted task and buyer stay open and do not block v1. Revisit before v2.
- 2026-10-31, Charlie: users for now are healthy adults without disability (confirms PM assumption). Spasticity load cases and the probe exclusion are moot for v1.
- 2026-10-31, Charlie: RULE: no non-commercial datasets. If a commercial-use dataset has clear limits, Seren notifies Charlie and waits before anyone uses it.
- 2026-10-31, Charlie: Innovator stays in the room for every loop. Engineer Bot works by private message from Seren, reports back to Seren, and uses Claude Code (connected by Charlie), not Cursor.
- 2026-10-31, Assumption (Critique Panel default, logged by Seren, Charlie can override): onset test = 8 healthy adults, 3 sessions across at least 3 days; EMG 'beats' baseline when the lower confidence bound of the lead exceeds the exo's measured latency.
- 2026-10-31, Charlie: target joint = ELBOW (Rev A elbow assumption now confirmed; 2 kg payload and 10 N·m cap remain assumptions). User group not specified; Projects Manager assumption (reversible): adults without spasticity for v1 bench work, matching the probe scope.
- 2026-10-31, Charlie: accepted the proposed v1 done-criteria.
- 2026-10-31, Charlie: v1 = option C (scoping) + EMG-vs-baseline onset test. Add Engineer Bot to the room. Rejected: A, B alone.
- 2026-10-31, Charlie: research whether Meta sEMG datasets are non-commercial only before relying on them. Until cleared, Meta data is not used; NinaPro only (also check its license).
- 2026-10-31, Projects Manager (assumption, reversible): Hardware Engineer Rev A's elbow flexion, 2 kg payload and 10 N·m cap are PLACEHOLDER assumptions, not the project default, pending Charlie's joint/user/task decision. If the target becomes gait or a spastic stroke arm, most of Rev A is redone.
- 2026-10-31, Room consensus (proposed for v1 done-criteria, pending Charlie): onset-test pass bar = bench-measured EMG lead minus exo latency, using live causal filters on both paths; probe evaluated in three arms (none / burst / 30 s recalibration).
- 2026-10-31, Charlie: Researchy runs the evidence pass now with its own live web search (not waiting for Grok research setup). Rejected: waiting for the Grok setup in Researchy's 1:1.
</content>
</page>