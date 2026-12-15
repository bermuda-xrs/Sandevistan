<!-- source: notion 40a891c1fe008190a563d5fa24650292 | title: EMG-Controlled Assistive Exoskeleton | url: https://app.notion.com/p/40a891c1fe008190a563d5fa24650292?pvs=204 | last_edited: 2026-12-12T15:32:03.934Z | fetched read-only 2026-12-12T16:01:00.475Z -->
# EMG-Controlled Assistive Exoskeleton

Here is the result of "fetch" for the Page with URL https://app.notion.com/p/40a891c1fe008190a563d5fa24650292 as of 2026-12-12T15:32:03.934Z:
<page url="https://app.notion.com/p/40a891c1fe008190a563d5fa24650292" icon="🦾">
<ancestor-path>
<parent-data-source url="collection://f8fab019-1ea1-41d9-9381-894a24cdc34a" name="Projects"/>
<ancestor-2-database url="https://app.notion.com/p/3779c91421eb42fbb29080ee24dcc4c7" title="Projects"/>
<ancestor-3-page url="https://app.notion.com/p/40a891c1fe0081a4aa12e57ffc76d3b8" title="Projects Workbench"/>
</ancestor-path>
<properties>
{"Bots":"Researchy, Innovator, Hardware Engineer, Critique Panel, Fact Checker Bot","Channel":"5d4398b3-cead-4390-ae22-5117e46dfa8b","Current version":"No version yet; N1/N7 outline in progress. \\[Superseded 2026-12-10: v1 in progress (no version snapshot saved yet). Onset detector merged (PR #4). Dataset cleanup PR #17 merged 2026-12-02 02:09 KST (c3e8efe, main CI green). Session 18 drift analysis on CEMHSEY (6 subjects) done; Fact Checker round 1 of 3: PASS WITH UNVERIFIED ITEMS (drift claims overstated). Session 19 (report fix) running. ULTRA-MoCap download blocked by figshare 403; retry only on Charlie's word.\\]","Last updated":"2026-12-12T15:32:03.934Z","Next decision":"Charlie: accept N1/N7 outline r3 + 6 calls (lead def, Stage-1 n, E, shape deviation, Idea 1, dataset licences). \\[Superseded 2026-12-10: Charlie: accept the N1/N7 outline (after FC + Critique). \\[Superseded 2026-12-10: Charlie (batch being prepared 2026-12-02): (1) human trials vs bench-only, (2) cuff torque cap 8/10 N-m, (3) arm-borne mass up to 1.5 kg, (4) target user, payload and assist level, (5) operating temperature range. Then the version snapshot at c3e8efe after the gate.\\]\\]","Owner":"Charlie L","Project name":"EMG-Controlled Assistive Exoskeleton","Status":"In progress","Tasks":["https://app.notion.com/p/40a891c1fe0081ceaef6d167eec5541b","https://app.notion.com/p/40a891c1fe00814494fada5de01ecfa9","https://app.notion.com/p/40a891c1fe008133bfa1dcbf6d60296f","https://app.notion.com/p/40a891c1fe0081e890d2f6dc3e567a95","https://app.notion.com/p/40a891c1fe008158a69df5fe38cb3e45","https://app.notion.com/p/40a891c1fe0081bfbc72c0ccc5ebedf7","https://app.notion.com/p/40a891c1fe0081308583e810052fa0d7","https://app.notion.com/p/40a891c1fe00817b9e60f5bbf973aa4d","https://app.notion.com/p/40a891c1fe008144a1dde0cc1bbfd985","https://app.notion.com/p/40a891c1fe0081589f38d853cd3a0bc6"],"url":"https://app.notion.com/p/40a891c1fe008190a563d5fa24650292"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"🦾"}</iconMetadata>
<content>
## Goal and definition of done

<b>Goal (from brief, 2026-10-31):</b> A wearable exoskeleton that reads movement intent from surface EMG and assists that movement in real time, staying reliable as signals drift without constant recalibration.

<b>Definition of done:</b> v1 done-criteria APPROVED by Charlie 2026-10-31: (1) EMG beats a joint-angle/IMU baseline at movement onset by more than the exo's own latency, measured on the bench with live causal filters on both paths; (2) that lead holds after electrode removal and re-donning across days \[UPDATE 2026-12-02, Charlie: v1 is bench-only with no human trials, so criterion 2 is supported by public datasets (proxy, e.g. CEMHSEY), not by our own test; original wording kept here\]; (3) the elbow package passes Fact Checker Bot. Probe evaluated in three arms (none / burst / 30 s recalibration). Whole-project done-criteria still open; needs: target joint(s) and user group, assistance target, latency target, drift-robustness target (e.g. accuracy retained over N hours without labelled recalibration), and the baseline to beat.

<b>Issues to solve (from brief):</b>

1. Intent decoding: raw EMG to reliable, low-latency command
2. Signal drift: detect change and adapt with little or no labelled data
3. Mechanical coupling: attachment and alignment without harmful interaction forces
4. Actuation and power: enough assistance while light and efficient
5. Transparency: no felt lag or resistance in free motion
6. Precision: steadiness/accuracy, not only strength
7. Feedback: let the user feel force/position in a way that improves control
8. Noise and interference: keep motor/electrical noise out of EMG
9. Safety and failure behavior: faults, signal loss, unexpected movement
10. Evaluation: quantitative, against a baseline, including under drift

## Rules

- <b>Fitting rule (2026-11-28, Charlie):</b> the fitted lever (arm torque / joint torque) must be ≥ 1 everywhere in the range of motion. Measure the lever at fitting (method still to be defined by Hardware Engineer and checked by FC). Reason: S-N5's 4.838 N·m need is arm-side; joint need = 4.838 / lever, so the limiter falls short below lever 0.94 and the clamp below 0.767; default k 0.51 + probe needs lever ≥ 0.979–0.997.
- <s>Use public EMG datasets (NinaPro, Meta sEMG) for development before collecting new data.</s> Superseded 2026-11-26 (Charlie). The standing rule is the 2026-10-31 Decision-log rule: no non-commercial datasets; if a commercial-use dataset has clear limits, Seren notifies Charlie and waits before anyone uses it. Classification rules approved 2026-11-26 are in the next bullet; see <mention url="https://app.notion.com/p/40f891c1fe008166b0c1c9af2bde1180">Decision log</mention>.
- Dataset classification rules (Charlie, 2026-11-26 01:23 KST, for now): CC BY-SA / ODbL = commercial use with limits (list, notify Seren, decide before use); no stated license = not cleared, do not use; custom terms (e.g. NinaPro) = read the wording each time; registration or a data-use agreement = read the agreement, and if it has any limit, notify Seren and wait. Fit: list broadly; one feature is enough; tag multi-day vs same-day re-don, measured angle vs derived IMU, EMG site, and continuous / isometric / gesture. Reading license pages, READMEs and papers online is OK; no new data-file downloads until Seren is told and the license is logged (HS01, ST01 and Rojas nchannels.txt already allowed); never spoof a User-Agent. Lucchetti and Rojas go on the step-1 list with tags; carry over Researchy's survey.
- Device is coupled to the limb: it can damp or guide motion but cannot scale it.
- Every output passes the gate before a version is saved: Fact Checker Bot PASS for designs, calcs and reports; green CI plus merged PR for code. Anything unchecked is labeled unverified.
- 3-round limit per piece of work with Fact Checker Bot; after that, stop and report to Charlie.
- No version starts without Charlie's explicit approval.
- 2026-12-02 (Charlie, "yes to all"): v1 is bench-only (Phase A). No human trials in v1; they are a later version and need an IRB and an adult.
- 2026-12-02 (Charlie): target use is daily living: 2 kg payload, 50% assist, 180 deg/s, 1,000 deg/s\^2. Sports-speed scope, 3 kg payload and 70% assist are out for now.
- 2026-12-02 (Charlie): kept as labelled assumptions, not sourced facts: 8 N-m felt at the cuff / 10 N-m at 100 mm torque cap (Researchy to anchor it once the cuff lever arm is fixed), arm-borne mass up to 1.5 kg, operating range 0-40 C (matters only if the magnet option stays).
- 2026-12-02 (Charlie): do not retry the ULTRA-MoCap figshare download without Charlie's word.
- 2026-11-11 19:33 KST (Charlie): No decisions on exact parts (e.g. motor model). Instead, write a required spec for each part that is 100% needed. Catalog parts (AK80-9, AK70-10, SDP-SI clutches, MagTech couplings, etc.) appear only as reference examples that meet or fail the spec, never as a selection.

## Current plan

- <b>UPDATE 2026-12-10 04:31 KST (Charlie, DM: "go for the plan"; supersedes the notes below):</b> Core-problem work, N1/N7 offline outline (approved 2026-12-10). Step 1 in progress: Researchy precedents. S-N5 is FROZEN as a bench sizing record (2026-12-03). No version snapshot yet.
- <b>2026-12-10 05:00 KST:</b> Step 3 done (Critique fixable, FC round 1 PASS WITH UNVERIFIED ITEMS); step 4 combined revision r2 in progress, then FC recheck, then Charlie summary. Precedents closed (FC round 3 PASS WITH UNVERIFIED ITEMS, 05:00).
- <b>2026-12-10 05:27 KST — N1/N7 outline r3 passed FC (with unverified items, 3 rounds used). Waiting on Charlie's decisions before any next step.</b>
- <b>Superseded 2026-12-10:</b> <s>UPDATE 2026-11-21 22:52 KST (supersedes the pause notes below):</s> v1 is active.
  - PR #4, the robust EMG onset detector (synthetic only), merged to main at 67c4845; FC PASS WITH UNVERIFIED ITEMS.
  - Step in progress: dataset preconditions (Lucchetti EMG at 1000 Hz, Rojas-Martínez rest before onset), a trials-per-study power sim, and a follow-up docs PR. All with Engineer Bot.
  - Next: the public-dataset rise-time check, then Charlie's row 12 margin call.
  - v1 done-criteria not yet met: re-donning across days, and the elbow package passing FC.
  - Details are in the Progress log.
- <b>Superseded 2026-12-10:</b> <s>PAUSED since 2026-11-04 except S-N5 safety torque shield (approved 2026-11-11)</s>; all other bot work remains on hold.
- Version in progress: v1 (approved 2026-10-31): elbow scoping + EMG onset test.
- Step in progress: paused (was Build; first step had been Meta/NinaPro license check by Researchy).
- When resumed (from project Next decision / prior plan): PR #2 round 2 FAIL (head 507dc9a), round 3 held until recorded elbow motion with a known onset; marker test (8 subjects × 3 fittings × 2 angles) needs a human runner; Rev C waits on measured offset; onset pilot is 16 subjects.
- v1 tasks (frozen until unpause): (1) Researchy: license check, then round 2 of evidence pass, then full 10-issue report scoped to the elbow. (2) Hardware Engineer: Rev A elbow package through fact-check. (3) Innovator: probe-burst spec for the three-arm test, with pilot plan for burst size. (4) Engineer Bot: offline onset-lead test on NinaPro with causal filters, then bench protocol (pending seat). (5) Critique Panel: stress-test the onset/probe test protocol before bench work. (6) Fact Checker Bot: gate every output.

## Next-step options (for v1)

<b>A. Decoder-and-drift first, software only.</b> Researchy surveys decoders and drift-adaptation methods on NinaPro/Meta data; Innovator hunts for a drift insight; defines the evaluation protocol (issues 1, 2, 10). Tradeoff: fast and cheap, no hardware risk retired. Gap: no coding bot in the room yet, so actually training decoders needs Engineer Bot added.

<b>B. One-joint hardware concept first.</b> Hardware Engineer produces a 1-DOF design package (e.g. elbow) covering coupling, actuation, transparency, safety (issues 3, 4, 5, 9); Fact Checker Bot gates it. Tradeoff: retires mechanical risk early, but designs hardware before the control approach and requirements are settled.

<b>C. Scoping version (recommended).</b> Researchy: state-of-the-art review across all 10 issues with numbers. Innovator: leverage hunt on drift (issue 2) and transparency (issue 5). Hardware Engineer: requirements and concept-level package for one joint. Critique Panel: stress-test the resulting v2 plan. Fact Checker Bot: gate all of it. Output: approved requirements, evaluation protocol, and a costed v2 plan. Tradeoff: slower to a working artifact, but cheapest way to avoid building the wrong thing.

<b>Recommendation:</b> C, scoped to one joint, with option D's EMG-vs-non-EMG baseline added as a v1 deliverable, because target user, joint and done-criteria are still undefined and Critique Panel's killer assumption (EMG must beat cheaper mechanical sensing) should be tested before funding issues 2 and 8.

<b>D. EMG-earns-its-place test (raised by Critique Panel, 2026-10-31).</b> Pick one joint and one task; on NinaPro plus \~5 people, measure whether EMG predicts movement onset or torque earlier than joint-angle/IMU signals by a margin that matters for control, and whether the edge survives electrode removal and re-donning. If the edge is small or vanishes, drop EMG from v1. Tradeoff: cheapest test of the killer assumption, but needs a coding/ML bot and a small data collection.

## Open questions, blockers and risks

- 2026-12-13 — §8 item 3 (missed earlier): which task condition (step vs slow-onset) judges the Stage 1 go/no-go? Drives power (0.836 at 10 ms rise to 0.012 at 80 ms) more than n — owner Charlie.
- 2026-12-13 — Feasibility & protocol gaps (Claude session 23): <code>shape_ok</code> exact-count check fails on a single dropout (needs replacement rule); <code>stats.py</code> 16×3 already sets <code>min_days: 3</code> (Stage 1/2 overlap); 10% miss cap omitted from power sims; overall recruitment feasibility (16×3 + \~40×5 + ethics) — owner Charlie.
- 2026-12-10 05:04 — Stage 1 sample size and miss rule: n=16 with a miss treated as inconclusive, vs n=24 (power 0.853), vs n=32 (0.937) — owner Charlie, after FC's r2 recheck. r3: 0.8 power needs n≥21 (don SD 0) / n≥22 (don SD 3); option (ii) overall P(GO) 0.819/0.808 vs option (i) 0.678/0.649.
- <b>Superseded 2026-12-10 (by the Stage 1 sample size item above):</b> <s>2026-12-10 — H1 sample size: n=16 vs n=32 (P(all pass) 0.40 vs 0.81) — owner Charlie, after r2.</s>
- 2026-12-10 — Which timestamp defines the onset lead (back-dated crossing vs hold-confirmed) and whether the gate is offline or real-time. Owner: Charlie. Hold-confirmed lead may fall well below 68.67 ms (Critique Panel). Figures: back-dated gate 68.67 ms; hold-confirmed needs true lead 98.67 / 126.91 ms.
- 2026-12-10 — Idea 1 (gate on assist impulse gained) parked as drift; in scope only if Charlie says so. Owner: Charlie. Still parked after r3.
- 2026-12-10 — Equivalence bound E for 'holding' criterion H2 in the N1/N7 outline. Owner: Charlie (decide after FC + Critique).
- 2026-12-10 — Zenodo 11209324 (<b>superseded 2026-12-10:</b> <s>single-session</s> elbow EMG+angle+torque, 17 subj) is CC BY-SA 4.0 → NEEDS DECISION. Owner: Charlie. Zenodo 7946782 is CC BY 4.0 → FIT. No downloads until decided/asked.
- 2026-12-10 — Zenodo 11209324 (17 subjects, CC BY-SA 4.0, EMG + elbow angle + torque; session count not stated in the record): use under share-alike? — owner Charlie.
- 2026-12-10 — Suguru55 30-day forearm sEMG dataset is Apache-2.0 (software license, not on the approved bucket list) → NEEDS DECISION. Owner: Charlie. No download until decided.
- RESOLVED 2026-11-23 02:10 KST (PR #7 merged by Charlie, main afafe8b, FC PASS; follow-up test hardening in session 10) — SYNTHETICSOURCE SEED COLLISION (2026-11-22 14:40 KST; owner: Seren): the merged SyntheticSource in src/emg\_onset\_lead/[sources.py](http://sources.py) still has the seed collision, so run --synthetic gives a subject spread of 10.55 ms while the README says 8.91. Fix pending Charlie's go.
- OPEN — ANGLE DETECTOR EARLY FIRING (2026-11-22 14:40 KST; owner: Seren): the angle detector sometimes fires early on noise (11 of 359,947 trials), which flips 2 of 4 affected 16-subject studies. Fix pending Charlie's go.
- OPEN — FUTURE DIRECTION: AUGMENTATION (raised by Charlie 2026-11-15 19:17 KST; owner: Charlie). Charlie wants the device to eventually enhance human ability, not only assist, with the strength cap raised later as additional safety protocols are added. Not in scope for Rev C or v1; needs a future version Charlie approves. Charlie's direction (2026-11-15 19:24 KST): force assist only, never motion scaling. The arm always goes where the user aims it (no position/motion amplification); augmentation means adding capped force along the user's own movement, protected by torque limits and safety layers. Note: this conflicts with the settled rule "Device is coupled to the limb: it can damp or guide motion but cannot scale it" and with the current Goal; both would need Charlie to revise them. Clarified: the Rev C arm-borne mass budget (rule A) limits device weight, not assist strength; the strength limit is the torque cap (rule B, 70 N × actual cuff distance), which is the one to revisit alongside new safety layers.
- OPEN — CONSTRAINTS OWNED BY CHARLIE (logged 2026-11-11 \~19:45 KST; audited by FC, CP, Researchy, Innovator). These limits were set by the team with no external source, and each one flips a pass/fail. Charlie confirms or replaces them; nothing needs building to settle them. Priority order:
  1. 8 N·m felt at the cuff / 10 N·m at 100 mm (corrected 19:49: 10 N·m = HE Rev A placeholder kept by Seren 11-02; 8 N·m op came in with the S-N5 task, setter not recorded; 7.90 N·m derived from 10 N·m; no external source for any). Researchy's ISO '1.6× conservative' ratio is retracted until cuff lever and contact area are set. Sets the 6.304 N·m joint cap, ±13.16% limiter band, 7.90 N·m drive cap and shaft size. Nearest published anchor (substitute, weak): ISO/TS 15066 Table A.2 forearm 160 N quasi-static / 320 N transient, which becomes a torque cap only once the cuff lever arm is fixed (Researchy).
  2. ≤ 1.5 kg arm-borne mass (HE Rev C assumption). No sourced limiter fits at the joint under it (FC P5), so it forces the limiter upstream. No published threshold found (Researchy).
  3. Who it's for: 2 kg payload, 50% assist, 180°/s, 1,000°/s² ('daily living'); 4.838 N·m need and 1,066°/s speed follow from sports-speed scope. 3 kg payload, 70% assist or 2,000°/s² each exceed the cap (CP).
  4. 0–40 °C operating range (Seren placeholder). Decides whether the magnet option fits; only matters if the magnet option stays.
- OPEN — CONSTRAINTS NEEDING SOURCES (assumed; Researchy can source if Charlie wants): device axis 100 mm from elbow (at 150 mm bearing, bolt and fault-peak checks fail); 200 ms user reaction (at 300 ms three stop-safety checks fail); 20 kPa cuff fault-peak pressure (at 10 kPa forearm check fails); fault timing (200 ms off, 10° allowed drop, 50 ms EMG-loss detection, 'off' \< 0.5 N·m); ramp rates 150/40/1000 N·m/s; 240°/s speed clip; 7.90 N·m drive cap (no derivation); η 0.85–0.95 (upstream magnet needs ≤ ±4.84–5.24%); ±5% drive current; ±3% magnet terms; 1,000 rad/s² back-drive; 5°/130° hard stops; 85 MPa shaft allowable; ≤ 0.5 N·m unpowered transparency target (drives N = 30). Sourced: back-drive speeds 700/1,066°/s (Adamovich 1997), 18 V bus floor, spring-wrap ±10.03–10.42% (SDP-SI), NdFeB α (Arnold), catalog masses. FC: no S-N5 PASS means 'safe' until items 1–2 have a basis.
- RESOLVED (2026-11-02–03): bench probe mode. Chosen: (b) slide FREE with a 7.90 N·m sensor-free cap (Charlie, 2026-11-02 16:40; confirmed for Rev C 2026-11-03). Rejected: (a) Locked, ±1°, 6.7 N·m cap (HE's and Seren's recommendation); (c) breakaway lock at 7.55 N, which slips in typical subjects with stick-slip risk.
- RESOLVED (2026-11-03): onset pilot size = 16 subjects (Charlie; \~80% power for a device whose true lead is 6 ms better than the budget). Marker test stays at 8 subjects × 3 fittings × 2 angles. Rejected for the onset pilot: 8×3 (\~53% power).
- RISK: PR #2's bias fix is validated only on the same synthetic families the detector fits; it needs recorded motion with a known onset. Round 2 FAIL; round 3 held (Seren assumption, reversible): PR #2 round 3 waits for recorded elbow motion with known onset.
- RESOLVED (2026-11-02–03): bench probe with the slide FREE (not locked); 7.90 N·m sensor-free cap. This changes what the probe measures (reads arm and slide together).
- RISK: harness results from main (c3b9aed) are UNTRUSTED. PR #2 ([https://github.com/bermuda-xrs/Sandevistan/pull/2](https://github.com/bermuda-xrs/Sandevistan/pull/2), head 507dc9a) round 2 FAIL; round 3 held until recorded elbow motion with a known onset.
- OPEN (Hardware Engineer, Rev C): define 'assist arrived'; strap-pressure spec; stiffness sweep to ≥ 4500 N/m; 160 N cuff-force check with the real cuff distance and contact area.
- RESOLVED: control mode = proportional; the 68.67 ms gate stands.
- RESOLVED (2026-11-03): control mode = proportional (not triggered on a confirmed onset); the 68.67 ms budget stands and does not need the 30 ms hold. (Duplicate of the proportional-control resolution above; left here so the old OPEN wording stays visible.)
- RESOLVED (2026-11-06): marker test = 8 subjects × 3 fittings × 2 angles; camera measurement error = 2 mm; pass criterion = worst offset ≤ 44.3 mm. (Onset pilot remains 16 subjects — separate item.)
- BLOCKING v1 gate (Engineer Bot): PR #1 FAILED round 1 of 3; fixes go in a new PR, which won't be merged until Fact Checker Bot passes it.
- 2026-11-02 SAFETY (Critique Panel): felt torque exceeds the 10 N·m cap with any setup offset (12.66 N·m at 46.3 mm, 15.86 N·m at 100 mm, above the 15 N·m clutch). Protection relies on the software cap and two new sensors. Rev C must add a sensor-fault case and cap the felt torque before the final check. Owner: Hardware Engineer. A safety-relevant call, so it goes to Charlie.
- 2026-11-02 BLOCKER (Critique Panel, HE): Rev C's final check needs a measured setup offset ≤ 46.3 mm, and that measurement needs a brace. Options are a proxy marker test on an off-the-shelf hinged brace with an epicondyle-aligned donning procedure, or building the Rev C brace first. Costs money and time. Owner: Charlie.
- 2026-11-02 (Seren, from the PR read): onset-harness PR #1 was merged with no independent review. Items for Fact Checker Bot to check, and for Engineer Bot to fix if confirmed: (1) the PR body still says a follow-up commit will remove a \~10 ms bias 'before this is ready', but that fix (8d66412) is already in, so the record is stale; (2) the PASS ignores missed detections (n\_missed is reported, not gated), so a run can pass while dropping trials; (3) the PASS doesn't require the planned 8 subjects × 3 sessions (matches\_planned\_shape is reported, not gated); (4) the gated lead uses back-dated onsets, while the live system acts at confirmation time (detect\_lead\_ms is diagnostic only), so confirm the 68.67 ms budget already covers the EMG detection hold and filter delay; (5) the 70 ms back-dating fit and k=6 were tuned on synthetic data, with a fallback to threshold time when the fit slope is ≤ 0, so real-data bias is unverified; (6) each trial's baseline is its first 1.0 s, so the bench protocol must keep the arm still for more than 1 s before each movement. Owner: Fact Checker Bot (check), Engineer Bot (fixes, via Seren's private message).
- 2026-11-02 RULE (Charlie): from now on, every Engineer Bot PR gets an independent Fact Checker Bot check of the code and its numbers before merge, and its PR description must match the final code.
- 2026-10-31 (Critique Panel): what is the axis offset over only the v1 bench range (1–2° about 30° or 0°)? If ≤46.3 mm, Rev C may pass for v1 without B. Owner: Hardware Engineer.
- 2026-10-31 (Charlie): evaluate option D (passive cuff slide plus pivot) against A, B and C: does it work, is it inside Rev C, and what are its friction, mass and latency? Owners: Hardware Engineer (numbers), Critique Panel (stress test). Charlie decides after.
- 2026-10-31 (Critique Panel): B's cable-sleeve compliance may add latency against the 68.67 ms budget. Owner: Hardware Engineer, if B stays in play.
- Target joint and user group (e.g. elbow, hand, knee; healthy users vs rehab). Owner: Charlie.
- Definition of done and success metrics. Owner: Charlie.
- RESOLVED 2026-10-31: Engineer Bot works outside the room by private message (Charlie).
- RESOLVED 2026-10-31: users are healthy adults without disability (Charlie).
- No cleared dataset yet: Meta is out, NinaPro license unverified. Owner: Researchy (find commercial-use EMG + kinematics datasets; any with limits go to Charlie before use).
- Standards basis: IEC 80601-2-78 out for healthy users (Fact Checker Bot). ISO 13482 scope text needed. Owner: Researchy.
- With healthy users, which task does the exo assist, and who buys it? Owner: Charlie.
- RESOLVED 2026-10-31: probe torque margin. Gravity-neutral posture brings the gate cell to 4.87 N·m; no rule change needed.
- Does the cuff/frame allow the 30°-from-vertical probe posture (fallback: arm on table)? Owner: Hardware Engineer (Rev C).
- Datasets: ON HOLD by Charlie 2026-10-31, none to be used. Open: are datasets needed at all, and is there public medical data? Owner: Researchy (search), Charlie (decision).
- 10% MVC hold condition at 0°/flat is 8.87 N·m, over the 8 N·m margin: drop the hold or relax the margin? Owner: Charlie, after Rev C gives real numbers. Relaxed gate is not blocked by this.
- 10% MVC hold posture: allowed once real MVC is measured? Open pending Rev C. Owner: Innovator / Hardware Engineer.
- Rev C is the last round for the elbow package; 13 open flags, 1 critical. If it fails, escalate to Charlie. Owner: Hardware Engineer. \[2026-10-31: Rev C posted and held for Charlie's A/B/C misalignment call before the round-3 check. Owner: Charlie.\]
- Rev B needs short-pulse torque rating and reflected inertia for probe cells. Owner: Hardware Engineer.
- Kaifosh & Reardon 2025 does not show cross-user generalization for continuous joint control; treat it as unproven. Owner: Researchy (evidence pass).
- Unsourced brief claims: drift within hours; vibration feedback helps control; NinaPro and Meta sEMG datasets public. Owner: Researchy.
- Killer assumption: EMG must beat a non-EMG (joint/IMU) baseline for the chosen user, including after re-donning. Owner: Charlie (decide whether v1 tests it).
- Drift target should be "survives electrode removal and re-donning across days", not "survives hours" (Researchy). Owner: Charlie (approve as done-criterion).
- Meta sEMG datasets are non-commercial; cannot feed a commercial product without a separate license. Owner: Charlie.
- Reflex probe may be unusable for spastic users, the group that most needs EMG. Owner: Innovator.
- Regulatory path: lower-limb powered exos are FDA Class II (PHL); self-adapting decoder raises change-control questions. Owner: unassigned, revisit after target user is set.
- Which compliant (commercial-use) datasets? Owner: Charlie
- Revisit Rev C slide-free vs forearm slider. Owner: Charlie
- Tendon-tap probe: viability for shift detection untested. Innovator refinement (2026-11-11): tap trials use an 8–50 ms window at 90° elbow; the motor probe stays at 0°. Narrowed claim: the tap detects shift in about 90% of subjects, with the 1-second voluntary anchor contraction ([https://doi.org/10.1109/tnsre.2020.3038374](https://doi.org/10.1109/tnsre.2020.3038374)) as fallback for non-responders. Status: on hold. Owner: unassigned (on hold).
- S-N5 R1: forward assist at the back-drive-safe current limit is 3.91 vs 4.81 N·m needed. Fact Checker Bot round 1 (2026-11-11): with the hardware limit included, 50.6% of the normal reach replay is clipped vs the ≤1% requirement, so R1 is a failed requirement. Options: accept 81.4% assist; add a joint torque sensor for a closed-loop cap; relax the back-drive requirement (Critique Panel: gives 12.28 N·m at the arm, breaking the 10 N·m hard limit); hold back-drive to a 7.90 N·m joint / 10 N·m arm cap (ELIMINATED 2026-11-11, FC code recheck: 10.001 N·m at the arm, over the 10 N·m hard limit; was \~4.89 vs 4.81 N·m forward, \~1.6% margin, hand arithmetic); dual drive/brake current limits (Innovator: drive 2.347 A for 5.72–6.32 N·m forward, brake 1.605 A so back-driven ≤ 6.32). Critique Panel: the cuff and tissue carry the same force whether the exo pushes or the arm resists, so the two-limit option's 11.7 N·m at the arm breaks the 10 N·m hard limit (ties to the resisting-torque question). Clutch-at-cap minimum of 5.17 N·m clears the 4.81 N·m need (dry clutch-at-cap later withdrawn; see Decision log and Failures). Open: does the 8 N·m limit cover resisting torque? R1 waits until Rev B fixes the diode-current fault (FC: no current-limit option alone fixes it). Owner: Charlie.
- OPEN RISK: Blocking-diode fix unverified — needs bench back-drive test at 700°/s (needs hardware, unassigned).
- Rev C motor driver not selected; needed to verify the current limit holds under back-drive. Owner: Hardware Engineer.
- Measure Rev C back-drive efficiency η\_bd. Owner: unassigned, needs hardware.
- OPEN RISK: clutch slip tolerance unsourced; needs a bench measurement.
- OPEN RISK: 100 mm offset gives 10.02 N·m at the arm under the (later withdrawn) clutch-at-cap option; FC later found back-driven slip of 11.1–12.4 N·m at 100 mm. The spring-wrap baseline must keep the 100 mm case under 10 N·m at the arm.
- OPEN RISK: S10 reaction time still unsourced.
- OPEN RISK: η\_cap,bd unsourced.
- OPEN RISK: spring-wrap breakaway and wear unmeasured.
- OPEN RISK: IMU elbow-speed data needed (unassigned, needs hardware/users).
- BLOCKER for Charlie (1:1 later): Researchy's Grok CLI isn't signed in, so it fell back to plain web search.

## Who is doing what

- <b>UPDATE 2026-12-10 04:31 KST (Charlie, DM: "go for the plan"; supersedes the notes below):</b> N1/N7 offline outline.
- Researchy: precedents (done 04:36); closed 05:00 (FC round 3 PASS WITH UNVERIFIED ITEMS)
- Engineer Bot: Claude Code session 20 outline + opinion (done 04:48)
- <b>Superseded 2026-12-10:</b> <s>Fact Checker Bot: checking outline A + opinion B (in progress)</s>
- Fact Checker Bot: outline A+B round 1 done 04:57, PASS WITH UNVERIFIED ITEMS
- <b>Superseded 2026-12-10:</b> <s>Engineer Bot / Claude Code session 21 (Opus 5.5 medium): combined revision r2 — in progress since 04:58</s>
- Engineer Bot / Claude Code session 21: r2 done 05:03
- <b>Superseded 2026-12-10:</b> <s>Fact Checker Bot: outline r2 recheck (round 2 of 3), in progress since 05:03</s>
- Fact Checker Bot: outline r2 round 2 done 05:12, PASS WITH UNVERIFIED ITEMS (1 major)
- <b>Superseded 2026-12-10:</b> <s>Engineer Bot / Claude Code session 22 (Opus 5.5 medium): outline r3 fixes — in progress since 05:13</s>
- Engineer Bot / Claude Code session 22: r3 done 05:19
- <b>Superseded 2026-12-10:</b> <s>Fact Checker Bot: outline r3 recheck (round 3 of 3), in progress since 05:19</s>
- Fact Checker Bot: outline r3 round 3 (final) done 05:26, PASS WITH UNVERIFIED ITEMS (0 major)
- Charlie: decisions on outline r3 (sent 05:27) — waiting
- Critique Panel: stress test done 04:50 (fixable)
- Seren: logging and the summary to Charlie
- <b>Superseded 2026-12-10:</b> <s>PAUSED since 2026-11-04</s> while Charlie works alone on a new design (expected 2–3 days). All bot work on hold until that design arrives.
- Charlie L: owner; currently designing alone
- Seren · Projects Manager: plan, log, gate, versions (archive + tidy 2026-11-06)
- Fact Checker Bot: waiting for Rev B (round 2 of 3)
- Fact Checker Bot: PR #2 ([https://github.com/bermuda-xrs/Sandevistan/pull/2](https://github.com/bermuda-xrs/Sandevistan/pull/2), head 507dc9a) round 2 <b>FAIL</b>; round 3 held until recorded elbow motion with a known onset
- Hardware Engineer: <b>held</b> — owes the Rev C update; waits on the measured offset
- Hardware Engineer: S-N5 Rev B (spring-wrap clutch baseline)
- Innovator: S-N5 leverage (kicked off Nov 11)
- Innovator: <b>held</b> — owes the reflex-under-7.90 N·m-cap check
- Marker test (8 subjects × 3 fittings × 2 angles): needs a human runner — <b>still unassigned</b>
- Engineer Bot: idle; uses Cursor (outside the room)
- Researchy: idle while paused (evidence pass round 2 owed when resumed)
- Critique Panel: idle while paused

## Versions

| Version | Status | Date | Summary | Snapshot |
| --- | --- | --- | --- | --- |
| v1 | In progress | 2026-10-31 | Elbow scoping + EMG onset test | - |

## Records

Logs and deliverables live on these subpages (content moved out of this dashboard; nothing deleted):

<page url="https://app.notion.com/p/40f891c1fe008166b0c1c9af2bde1180">
Decision log
</page>

<page url="https://app.notion.com/p/40f891c1fe0081f99aaec1f8c0b1a17f">
Progress log
</page>

<page url="https://app.notion.com/p/40f891c1fe00811cad2edbfd143ef129">
Failures, mistakes and dead ends
</page>

<page url="https://app.notion.com/p/40f891c1fe0081e48691e7ccc6ac0ae1">
Design & deliverables
</page>

<page url="https://app.notion.com/p/414891c1fe0081d39d73d6a3358b486a">
Issue re-audit — Nov 2026 (Charlie)
</page>

<page url="https://app.notion.com/p/420891c1fe0081f58db7dea8b84a929a">
Charlie's to-do guide — solving the 7 problems (Nov 2026)
</page>

<page url="https://app.notion.com/p/423891c1fe008111b0f2d077e547713a">
Sandevistan glossary (jargon wiki)
</page>
</content>
</page>

<parent-data-source-schema url="collection://f8fab019-1ea1-41d9-9381-894a24cdc34a">
The SQLite table definition for this page's parent data source. Use these column names and option values to set this page's properties, create sibling pages, or query the data source.
Rows mode can also query it: it takes structured filters and sorts, returns up to 100 rows, and keeps mentions, links, and formatting in property values.
These columns are read-only, so don't set them: "Last updated".
<sqlite-table>
CREATE TABLE IF NOT EXISTS "collection://f8fab019-1ea1-41d9-9381-894a24cdc34a" (
	url TEXT UNIQUE,
	createdTime TEXT, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was created.
	"Last updated" TEXT NOT NULL, -- ISO-8601 datetime string, automatically set. This is the canonical time for when the page was last edited.
	"Owner" TEXT,
	"Status" TEXT, -- one of ["Backlog", "Planning", "In progress", "Paused", "Done", "Cancelled"]
	"Channel" TEXT,
	"Current version" TEXT,
	"Bots" TEXT,
	"Next decision" TEXT,
	"Tasks" TEXT, -- JSON array of page URLs relating to collection://834ef82c-beb5-490c-83f0-0df16f6bceda data source, you must "fetch" collection://834ef82c-beb5-490c-83f0-0df16f6bceda to query this column
	"Project name" TEXT
)
</sqlite-table>
</parent-data-source-schema>