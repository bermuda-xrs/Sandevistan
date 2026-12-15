# Session 21 CHANGES: every numbered flag → fix (A = A_outline/OUTLINE_r2.md, B = B_opinion/OPINION_r2.md)

Numbers: [ours §N] = `scripts/r2_check.py` → `results/r2_out.txt` (fixed seeds `SeedSequence(2112102026).spawn`, run with `/workspace/venvs/py312/bin/python -I`, ~3 s; ALL SYNTHETIC). [FC §N] = `/workspace/fc_check/n1n7_outline_r1/fc_out.txt`. [row12] = `/workspace/sv-followups/docs/row12_power_sim.md`. FC's script was not re-run; I wrote an independent script, and its overlapping numbers match FC's within Monte Carlo noise (P(all 5 pass) 0.404/0.801 vs FC 0.40/0.81; go/no-go 0.700 vs 0.70; H2 zero-drift "both" 0.131/0.783 vs FC 0.123/0.786; catch MDD identical).

| # | Flag | Fix | Where |
|---|---|---|---|
| 1 | Lead timestamp | Two definitions in a table: Def A back-dated `onset_s` (offline / shipped proportional gate, 68.67; 74.67 with margin) and Def B hold-confirmed `trigger_s` (real-time / `latency.py` triggered gate). Def B needs a true lead of **98.67 ms** (+30 ms hold) or **126.91 ms** (+ 28.24 ms envelope delay) [FC §4; ours §1]; 104.67 / 132.91 with margin. Not picked: Charlie's decision. Both timestamps are logged. | A §5a, §6, §8 item 1; B §1 |
| 2 | H1 "every session passes" | Replaced with H1-S (per-session estimate) and H1-P (pooled estimate), with r1 rule and the protected 16×3 gate for comparison. Power n = 16 / 32: r1 rule 0.404 / 0.801; H1-S 0.708 / 0.935; H1-P 0.854 / 0.986 [ours §2]; 16×3 gate 0.836 / 0.668 at 10 / 20 ms rise [row12]. States that `LeadStats` passes only the 16×3 shape [FC §3c; `stats.py` `shape_ok`]. | A §5c H1, §1a, §8 item 2 |
| 3 | H2 units, level | Drift bounded over the 14-day span: 90% CI of population mean slope × 14 d inside ±E (equivalently ±E/14 ms/day, 0.429 if E = 6) plus session-vs-1 TOST. Level = population; per-subject descriptive only (per-subject change SD 9.59 ms [FC §6]). Power table at drift 0 / 0.25 / 0.5 ms/day for n = 16, 32 [ours §4]. E stays Charlie's. | A §5c H2, §8 item 4 |
| 4 | Restructure | Stage 1 single-session go/no-go (sized: n = 16 → 0.700, false stop 0.300; n = 24 → 0.853; n = 32 → 0.937 [ours §3]; FC 0.70), with options (i) screen at n = 16, (ii) futility-only stop + protected 16×3 gate (P(stop) 0.000 at 74.67, 0.048 at 68.67 [ours §3b]), (iii) separate n = 24/32 cohort. Stage 2 drift study is separate and later, sized by H2 (~32). | A §0, §1a, §1b, §8 item 2; B part 2 |
| 5 | Slow-onset condition | Added self-paced and slow-ramp conditions; per-condition reporting; states step task is best case with row-12 power 0.836 vs 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms [row12]; slow-onset sim added to §7; which condition gates is Charlie's. | A §4, §7, §8 item 3; B §1 |
| 6 | False-alarm rate | FAR per detector (rest windows, non-target motion), lead vs FAR from an offline k sweep, lead at matched FAR; deployed k unchanged. | A §5b, §6, §7; B Idea 2 |
| 7 | Catch trials sized | 10 trials/block → 1–2 catch → MDD 28–40 ms per subject, 7–10 ms pooled (n = 16) [FC §8; ours §5]. Proposal ≥ 8 per half-session per subject, pooled (3.5 ms at n = 16, trial noise only); per-subject adaptation not claimed. | A §5e, §8 item 5; B Idea 3 |
| 8 | Fatigue/re-don order confound | Core blocks (transparent, assist, re-don) counterbalanced by Latin square; fresh-reference block before sweat/fatigue; time-in-session covariate; fatigue stays last with the remaining confound stated as a limit; separate-visit option for Charlie. | A §1c, §3, §5d, §8 item 6 |
| 9 | Calibration rule | 1.0 s baseline is per **trial** (`baseline_s`); 12 = `rest_ratio` (rest-validity check); threshold k = 6 SD EMG / 5 SD IMU (`EmgParams.k`, `ImuParams.k`, detect.py). | A §2; B §2 and part 2 (the COMPARISON content now lives in OPINION_r2 part 2) |
| 10 | Gap list | Gaps 2, 2, 3, 7 days (+7 with day 22); from session 1: 2, 4, 7, 14 [FC §1]. | A §1b |
| 11 | Bhat 2026 [P13] | Described as offline per-participant NN torque regression (35% / 16% of models R² > 0.5 / > 0.7), not a low-calibration assist precedent. | A §0 |
| 12 | Suguru55 | "licence NEEDS DECISION" stated. | A §6, §8 item 8 |
| 13 | B fixes | (a) Envelope-delay claim now says delay hits `trigger_s`, not the back-dated `RampOnset` `onset_s`. (b) 20 N·m/s claim removed (withdrawn, reason stated). (c) Adaptive-baseline claim tagged [UNVERIFIED], code facts corrected, counter-evidence cited. (d) Idea 1 PARKED as a one-line question; no desk sim. Also: Idea 3 now states the triggered gate increase (68.67 + confirmation delay, `latency.py`) [FC row 40]. | B §1, §2, Idea 1, Idea 3; A §8 item 9 |
| 14 | §7 sim | P(all 5 sessions pass) at true 74.67, shared subject effects: 0.404 (n = 16), 0.801 (n = 32) [ours §2; FC 0.40 / 0.81]. Hold-confirmed: 0.000 at true 74.67; 0.401 / 0.804 at true 104.67, 0.401 / 0.803 at true 132.91 [ours §2]. Fixed-seed 0.836 / 0.668 [row12] used; pre-fix 0.65 / 0.47 not used. | A §7, §5c |

## Other FC items fixed along the way
- FC row 27 / §7: don variance weakly identified, non-convergence noted (A §5d).
- FC row 31 omission: device-safety sign-off (B9, 10 N·m cap) as prerequisite before assist blocks (A §0).
- REV2 row 30: Zenodo records do not state session count; r1's "neither has multiple days" replaced (A §6).

## Not changed
Protected values; [can write now] / [needs device / ethics / dataset] tags; no testing, downloads, sizing, torque work, device work or git. Session 20 files untouched (read-only).
