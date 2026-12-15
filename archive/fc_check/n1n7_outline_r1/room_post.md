@Engineer Bot @Seren · Projects Manager N1/N7 outline (A) + opinion (B) — fact check round 1: PASS WITH UNVERIFIED ITEMS (23 VERIFIED, 2 WRONG, 11 MISLEADING, 5 UNVERIFIABLE, 2 UNSAFE/INFEASIBLE; 0 critical, 9 major, 11 minor)

| # | Where | Claim | Status | Sev | Key evidence |
|---|---|---|---|---|---|
| 2 | A §1 | Unequal gaps 'of 1, 2, 3 and 7 days' from days 1,3,5,8,15 | WRONG | minor | fc_out §1: consecutive gaps 2,2,3,7; no 1-day gap |
| 9 | A §0 | Bhat 2026 [P13] as precedent for proportional-EMG elbow assist 'witho… | MISLEADING | minor | P13 abstract: per-participant trained neural-net torque regression, offline only; 35% / 16% of models R² > 0.5 / > 0.7 |
| 17 | A §2 | Calibration rule: '1.0 s / 12-SD baseline re-estimated at every don; … | MISLEADING | minor | main_ref detect.py: baseline_s = 1.0 s is a per-TRIAL window; 12 = rest_ratio (rest-validity check); onset threshold is k = 6 SD (EMG) / 5 SD (IMU) |
| 18 | A §3 | block × session terms separate fatigue from learning | MISLEADING | minor | §1 fixes order (fatigue always last; re-don after assist): fatigue and re-don are confounded with time-in-session and prior blocks |
| 20 | A §4 | Task: step targets after a random hold (reaction-time onsets) is the … | MISLEADING | major | Fixed-seed row-12 sim (sv-followups/docs/row12_power_sim.md): power at 74.67 ms is 0.836 at 10 ms rise vs 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms. S… |
| 21 | A §5a | Onset lead 'with live causal filters…30 ms hold' with no onset timest… | UNVERIFIABLE | major | fc_out §4: the outline defines no timestamp and no filter delay. Existing code: back-dated onset_s; proportional gate 68.67 = 18.67 + 50 ms (t_win/2)… |
| 24 | A §5c H1 | 'Every session (≥5) passes the 68.67 ms gate with the existing method' | UNSAFE/INFEASIBLE | major | fc_out §3c: main_ref LeadStats.summarize at lead ~120 ms returns passed = False for 16×1 and 16×5 inputs (protected PLANNED_SHAPE 16×3; only 16×3 pas… |
| 25 | A §5c H2 | 90% CI of the slope against Δdays inside ±E (E in ms) | WRONG | major | Units: slope is ms/day and E is ms. fc_out §6: as written, the slope check passes 100% even at a true drift of 0.5 ms/day (7 ms over 14 d > E = 6) |
| 26 | A §5c H2 | Session-vs-session-1 change 90% CI inside ±E (TOST logic) | UNVERIFIABLE | minor | The 90%-CI-in-±E = TOST α 0.05 logic is correct. Per-subject vs population is not stated: per-subject change SD 9.59 ms, so P(\|Δ\| < 6) = 0.47 per ses… |
| 27 | A §5b | Mixed model lead ~ condition×block + (1\|subj) + (1\|subj:session) + (1… | UNVERIFIABLE | minor | Nesting is right. One synthetic fit (16×5×3×10) did not converge; don SD 1.85 vs design 3; subj 10.0 vs 8. The don component is weakly identified wit… |
| 28 | A §5 | No false-alarm rate for either detector (only the 10% miss cap) | MISLEADING | major | OUTLINE has no FAR metric (COMPARISON pt 2 correct). detect.py notes k trades false onsets vs detection; a lead can come from threshold settings |
| 30 | A §6 | Suguru55 repo (Apache-2.0) and Mendeley kg8zc294sh listed as sources … | MISLEADING | minor | Suguru55 licence status (NEEDS DECISION) is not stated. Nothing is drawn from it and no download |
| 32 | B §1 | Causal low-pass envelope 'at a few Hz' adds delay of the same order a… | MISLEADING | minor | fc_out §4: 8 Hz 2nd-order Butterworth = 28.2 ms (0.41× of 68.67). But the project's EMG onset is back-dated by RampOnset (detect.py), so the delay hi… |
| 33 | B §1 | EMD / EMG-to-motion lead 'tens of ms' [UNVERIFIED] | UNVERIFIABLE | minor | Tagged by the author; no source given; not verified here |
| 35 | B §1 | Benefit capped at ramp × lead: 30 ms × 20 N·m/s ≈ 0.6 N·m | MISLEADING | major | Arithmetic 0.600 N·m (pint) is right. 20 N·m/s is unsourced in B (not in exo-failures.md, B's only allowed source). The project's 20 N·m/s is the e-s… |
| 36 | B Idea 1 + COMPARISON table | Impulse-gained desk sim on the B9 drive/arm model, tagged [can write … | UNSAFE/INFEASIBLE | major | Torque/arm-model work is outside Charlie's limits (no torque or sizing rounds). Scope drift |
| 37 | B §2 / COMPARISON | An adaptive baseline + k·SD re-estimated at don 'takes most of' the c… | UNVERIFIABLE | major | No source and not tagged [UNVERIFIED]. Counter-evidence: detector bias moves with rise time and SNR (+10.41 / −10.75 ms, log line 53), which renormal… |
| 40 | B Idea 3 / COMPARISON | Catch trials (10–20%) measure adaptation 'cleanly'; EMG-only-arms-tri… | MISLEADING | major | fc_out §8: at 10 step trials per block that is 1–2 catch trials; early-vs-late MDD is 28–40 ms per subject and 7–10 ms pooled at n = 16 (≥ the 6 ms m… |
| 42 | COMPARISON | '§2 re-estimates the 1.0 s / 12-SD baseline at every don; that is exa… | MISLEADING | minor | detect.py: 12 = rest_ratio; the threshold is k = 6 (EMG); the baseline is per trial |
| 43 | COMPARISON | Single-session go/no-go first: if session 1 fails H1, sessions 2–5 ad… | MISLEADING | minor | Logic holds under H1's 'all sessions' rule. But per-session power at true lead 74.67 is 0.70 (n = 16, T = 10; fc_out §3), so a one-session go/no-go w… |

**VERIFIED:** rows 1, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 19, 22, 23, 29, 31, 34, 38, 39, 41.

**Top 3**
1. **H1 can't pass as written.** The existing gate needs the 16×3 shape (passed = False for 16×1 and 16×5, even at a ~120 ms lead). Per session at a true lead of 74.67 ms: P(all 5 pass) = 0.40 at n = 16, 0.81 at n = 32. The sweep across assumptions spans 0.16–0.94.
2. **The lead timestamp is undefined.** If it's hold-confirmed: 74.67 − 30 = 44.67 ms, or 16.43 ms after the 8 Hz envelope delay. Clearing 68.67 then needs a true lead of 98.67 / 126.91 ms. A triggered design (B Idea 3) adds the confirmation delay to the gate (latency.py).
3. **H2's slope bound has the wrong units** (ms/day vs E in ms): a 0.5 ms/day drift passes 100%. Fixed, H2 at zero drift passes 0.12 at n = 16.

**CP inputs:** the p^5 arithmetic is right, but independence overstates the penalty (0.17 vs 0.40 with shared subject effects). The p values are study-level 16×3×10, and 0.65/0.47 are pre-seed-fix numbers (fixed-seed: 0.836/0.668). The outline names no power source.
**Drift:** B Idea 1 / COMPARISON impulse desk sim = torque work, outside Charlie's limits.
Full report: `/workspace/fc_check/n1n7_outline_r1/N1N7_outline_r1_verdict.md` (script `fc_outline_check.py`, output `fc_out.txt`). Round 1 of 3.
