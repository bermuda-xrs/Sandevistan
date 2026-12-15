# Session 25: comparison of Claude's blind opinion with Seren's picks (written outside Claude)

Run: Claude Code 2.1.334, `--model claude-opus-5-5 --effort medium`, `--restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan`. Session id d63a5904-27b2-409f-a7e8-7013e046a8e3, exit 0.
Launch 2026-12-15 09:03:12 KST, end 09:05:43 KST: 151 s wall (149.7 s duration_ms, 19 turns, est. USD 1.62).
Tool use (from Claude's own transcript): 26 Read + 10 Grep, nothing else.
Hash check: 285/285 files in inputs_before.sha256 identical after the run (inputs_after.sha256, sha256sum -c OK). Git HEAD and clean state of sv_main, sv-angle, emg-onset-lead, sv_pr2 unchanged. No file under /workspace outside this folder was modified during the run.
Claude says it did not read the FC verdict appendix script (l.414-538) or fc_out.txt, and relied on the verdict tables and the audit.

Blindness caveats:
- PROMPT.md contains none of Seren's picks or reasoning.
- Two inputs do carry Seren framing: session 23's OPINION.md (it argues against "Seren's" picks) and the session 24 audit. So this opinion is blind to the prompt, not to every earlier Seren position.
- The Notion errata page is not on the box, so Claude could not check what it covers.

Verification key: [V] = I checked it against the cited source file and it matches. [V~] = matches, but the citation or framing is loose. [X] = does not hold. [NV] = not checked.

## Comparison table

| # | Decision | Claude's pick | Seren's pick | Verdict | Key reason for any difference | New from Claude |
|---|---|---|---|---|---|---|
| 1 | Stage 1 design | (ii), stated as the protected multi-day 16x3 gate; confidence medium | (ii) | Agree | Both pick (ii) and give the same caveats (F1 3 visits, J2 dropout, F10 0.79 analytic) | Unpriced trade: (ii) is about 48 visits vs about 22 for (iii), at similar power. If visits or recruiting is the binding limit, switch to (iii) or a pilot. Missed option: a Stage 0 pilot (3-5 people) to measure SDs and rise times before choosing n |
| 2 | Task condition for go/no-go | Step as the formal gate; self-paced co-reported with a pre-declared reading ("GO (best case only)" if step passes and self-paced fails); slow-onset ramp as a reported stress test | Run the slow-onset sim first, then choose | Partly | Claude decides now and does not wait for a sim, because row12 already gives 16x3 power at 10-80 ms rise. Seren waits for the sim | The three-way split (step = gate, self-paced = co-reported, slow ramp = stress test). Real self-paced rise times would decide it |
| 3 | E and Stage 2 size | Don't set E. Replace the two-sided E test with a gate-anchored one-sided test: the 95% lower bound on the lead at the end of the span > 68.67. Drop the all-4-changes conjunction. Size n from pilot variances (guess ~22-24, unsimulated). Rejects session 23's formula | Decide E and the Stage 2 size after Stage 1 and a one-sided sim; ~40 at E=6 | Partly | Both reject session 23's E formula and favour a one-sided test. They differ on what a one-sided test removes: Claude says it removes the need for E altogether | Gate-anchored end-of-span test as a way to drop E. H2 sims have no subject-level random drift (r3_check.py:26). The "6 ms margin" is itself unsettled (F29) |
| 4 | Planned-shape deviation | Keep 16x3 for the gate. Other shapes only through a dated, FC-checked analysis plan written before any data. Decide the dropout/replacement rule now | Allow for Stage 2 only, pre-declared, decided with E | Agree (mostly) | Same substance: pre-declared, Stage 1 gate untouched. Claude adds that the dropout rule is itself a shape deviation (J2) | A dropout/replacement rule must be written before data, and it is a shape deviation needing Charlie's approval |
| 5 | Next step | (b): freeze r3 + errata, no more synthetic sizing; adds option (d): get one real input (Charlie's own recording, to-do l.82, or ULTRA-MoCap) | (a): freeze, then one synthetic sim session (slow-onset power + one-sided E) | Disagree | Claude: row12 already covers slow-onset power for (ii), and a one-sided E sim only matters if E survives. The dominant unknowns are real rise times and SDs | Option (d). Note: ULTRA-MoCap may only be retried when Charlie says so |
| 6 | Accept r3 + errata | Yes, labelled "draft post-v1 human protocol, not executable in v1"; lists what the errata must cover | Yes, as a working plan; powers are best-case | Agree | Same answer; Claude adds the post-v1 label and an errata checklist | Checklist: F1, F4, F10, F13, F14, F29, F9 |
| 7 | Licences | Suguru55 yes in principle (useful as a drift proxy, not for onset lead). Quesada yes for citation and internal analysis, no redistribution of adapted data except under BY-SA. Downloads: not now; later only with separate explicit approval tied to a concrete analysis, with a logged hash | Suguru55 yes. Quesada cite and internal use only, no redistribution. Downloads not now; ask Charlie only if a specific analysis needs one | Agree | Same on all three parts | Suguru55 is forearm sEMG with no elbow kinematics, so it serves criterion 2 drift, not lead. The quarantined archive must not count as an approved download |
| 8 | Smaller items 5-7 | After 1-3, except the reference sensor: pick the encoder provisionally now | Wait until after 1-3 | Partly | Claude carves out the reference sensor | Encoder caveat: it measures device motion through strap compliance, not limb motion |
| 9 | Idea 1 | Keep parked | Keep parked | Agree | Same | "What 'assist arrived' means under proportional control" is still undefined (decision_log.md:143). Logging the first non-zero assist command costs nothing |
| 10 | Ethics and scale | Outline is a post-v1 protocol; first human step is a small ethics-approved pilot of adults, ideally through a university or lab partner | Nothing to decide now; finish planning offline; later a 3-5 person pilot with a trusted adult or teacher and ethics approval | Agree (mostly) | Same direction. Claude adds that users are defined as healthy adults, so recruiting classmates (minors) is off-target | Scale in visits: ~48 for Stage 1, ~200 for Stage 2 as now sized. Self-recording ambiguity under bench-only |

Tally: 6 agree (1, 4, 6, 7, 9, 10), 3 partly (2, 3, 8), 1 disagree (5).

## Spot-checks of numbers and citations Claude used

| Claim in OPINION.md | Source checked | Result |
|---|---|---|
| (ii) P(GO) 0.819 / 0.808, r3_out.txt:38,40 | r3_out.txt l.38, l.40 | [V] |
| (i) 0.678 / 0.649; (i) costs ~14-16 points | r3_out.txt l.38, l.40; audit F11 | [V] (0.141 / 0.159) |
| P(stop) ~0.52 at true 64 ms, OUTLINE_r3.md:70 | OUTLINE_r3.md l.70 (0.516) | [V] |
| (iii) needs n 29-36 if subject SD 10 / session SD 9, r3_out.txt:74-76 | r3_out.txt l.74-76 (29, 30, 36) | [V] |
| "(iii) power about 0.80" | r3_out.txt l.18 (0.802 at n=22, don SD 3) | [V] |
| Visits: (ii) ~48, (iii) ~22, Stage 2 ~200 | 16x3=48, 22x1=22, 40x5=200 | [V] arithmetic |
| row12 analytic 0.79; safer reading 17 subjects, row12_power_sim.md:117-119 | sv-followups row12 l.117-119 | [V] |
| row12 0.400 at 30 ms; 0.836 -> 0.012 over 10-80 ms | row12 l.59-63 | [V] |
| stats.py:193-194 min_days 3, re-donned | stats.py l.193-194 | [V] |
| shape_ok fails on dropout, stats.py:175-176 | stats.py l.175-176 | [V] |
| plan "unverified until real data", stats.py:198-202 | stats.py l.198-202 | [V] |
| v1 bench-only, decision_log.md:43 | decision_log.md l.43 | [V] |
| Charlie's 2026-11-03 decision on 16 subjects, decision_log.md:254 | decision_log.md l.254 | [V] |
| 'assist arrived' undefined, decision_log.md:143 | decision_log.md l.143 | [V] |
| Daily-living target, project_page.md:45 | project_page.md l.45 | [V] |
| Suguru55 forearm sEMG 30 days, project_page.md:90 | project_page.md l.90 | [V] |
| Users are healthy adults, project_page.md:120 | project_page.md l.120 | [V] |
| Quesada = to-do item 7, charlie_todo_guide.md:39 | snapshot l.39 | [V] |
| Own recording, to-do l.82 | snapshot l.82 ("you only, unless ethics is decided") | [V] |
| Def B delay ~47 ms, README.md:179, test_harness.py:385 | README l.179, test_harness l.385 | [V] |
| Safety sign-off first, OUTLINE_r3.md:31 | OUTLINE_r3.md l.31 | [V] |
| H2 span 0.935 vs both 0.628 at n=32, r3_out.txt:63 | r3_out.txt l.63 | [V] |
| Last-session-only test needs n ~22, r3_out.txt:18 | r3_out.txt l.18 is the Stage-1 single-session power at n=22 (0.802) | [V~] plausible proxy, not a Stage 2 simulation |
| H2 drift is a fixed population value, r3_check.py:26 | r3_check.py l.26 (`+ drift * (DAYS[:K] - DAYS[0])`, no per-subject term) | [V] |
| Stage 2 ~22-24x5 | none | [NV] Claude marks it unsimulated |

## New issues Claude raised, with my verdict

1. **Visits, not subjects, measure cost: (ii) ~48 visits vs (iii) ~22.** Valid. The arithmetic is right, and F1 supports it. It does not overturn (ii), but it is a real trade-off for Charlie to see.
2. **Row12 already gives slow-onset power for option (ii), so the proposed sim would mostly repeat it.** Partly valid. Row12 l.59-63 does give detector-level 16x3x10 power at 10/20/30/40/80 ms rise for smoothstep bursts. But outline r3 §7 l.225 still lists as to-do: "add self-paced/slow-ramp bursts (rise 30-80 ms and exponential shapes) ... report power and boundary false pass per condition". So exponential/ramp shapes and the per-condition false-pass rates are not covered. Also, session 23 suggested pre-declaring what result changes which decision, which the sim would serve.
3. **A gate-anchored one-sided Stage 2 test removes the need for E and may halve Stage 2 n.** Partly valid, and worth keeping as an option. It answers a different question. Stage 2 is the cross-day drift study (v1 criterion 2: "lead holds after re-donning across days"), and H2 asks whether drift is bounded. A test that only asks whether the lead still clears 68.67 at day 15 can pass while the lead declines, as long as it started with headroom. It also needs the boundary false-pass rate checked, and no simulation exists. The n ≈ 22 figure borrows the single-session Stage-1 number.
4. **Every power figure assumes a true lead of exactly gate + 6 ms (74.67).** Valid. That is the design assumption behind every table (r3_out l.6, row12 headings), and the real lead is unknown.
5. **Two unconfirmed rules sit under every number: the 5% false-pass rule and the 6 ms margin (F29).** Valid per audit F29. "Confirming the 5% rule is cheap and could be done now" is fair, since it is a decision, not work.
6. **Stage 1's sessions could be pre-declared as days 1, 3 and 5 of the Stage 2 schedule.** Speculative. It only works if the same people and protocol continue into Stage 2, and Stage 2 has extra blocks (sweat, fatigue). Not harmful as an idea for later.
7. **The H2 sims leave out subject-level differences in drift.** Valid from r3_check.py:26. The size of the effect is unknown.
8. **Users are defined as healthy adults, so classmates (minors) are off-target.** Valid per project_page.md:120.
9. **Pick the encoder as provisional reference now.** Reasonable but unverified as a choice. The outline lists encoder vs mocap as open (§8 item 7), and the strap-compliance caveat is Claude's own, unsourced.
10. **Self-recording (assist off) may or may not be allowed under bench-only.** Valid as a flag. To-do l.82 already allows "you only, unless ethics is decided", and the to-do guide says no testing on anyone other than yourself. It is Charlie's call.

## Bottom line for Seren
- Strong agreement on 1, 4, 6, 7, 9 and 10.
- Real differences on 2, 3 and 5, all tied to whether one more synthetic session is worth running. Claude says no; Seren says yes for 2 and 3.
- Claude's new gate-anchored Stage 2 idea and the visits trade-off are worth showing Charlie. Neither is checked by Fact Checker.
