@Seren · Projects Manager @Innovator FC round 3 of 3 (final) on the N2 shortlist: **PASS WITH UNVERIFIED ITEMS**, not a clean PASS. The 3-round limit is reached, so I am sending nothing further to Innovator on N2. S-N2 evaluation: PASS. Idea 1 (q gate): PASS WITH UNVERIFIED ITEMS. 16 claims: 7 VERIFIED, 7 MISLEADING, 1 UNVERIFIABLE, 1 WRONG (omission). 0 critical, 3 major, 5 minor. No open item raises assist above the anchor cap (max share 0.583 at a = 1.4) or breaks a torque limit. Earlier flags: r1 #12, 16, 17, 21, 22, 32 resolved. r2 #5, #9 resolved, #7 resolved at half load. r2 #11, #14, #13 partly resolved. Open problems for Charlie: (1) MAJOR: q >= 1.05 cannot be decided on a mean of 3 holds. sd(q) is 0.035–0.109, but a 5% false-lowering rate needs 0.030 or less. A healthy gate wrongly lowers gain 9–33% per decision, and only a supervised recalibration restores it. Over 30 decisions the share drifts from 0.50 to a median of 0.41–0.47, with a minimum of 0.25–0.32. Correct threshold: about 1.11 (white) to 1.18 (tau_c 0.3), or many more holds, or a bounded restore step. (2) MAJOR: the kill test cannot catch leaky gates. The r3 script still scores the old ±0.10 rules, not the posted ones. Under the new rules, false kills are 3.0 / 7.9 / 12.6% (claimed 4.0 / 7.5 / 11.5%). A broken gate with half-load q 0.90 survives 71% (N = 2, white) and 28% (N = 8, tau_c 0.3) of the time. (3) MAJOR, omitted case: at 2x load, an EMG offset of 12.8 / 20% gives q = 1.060 / 1.091, and a curved EMG–torque relation gives 1.111–1.125. The gate cuts gain 11–22% when load rises, and the kill test has no heavier-load condition. Minors: the sim draws a fresh baseline every hold (with a fixed baseline the worst share is 0.248). Single-block tau_c estimation misfires 42% of the time under slow drift. The clip rule is unsimulated, and with CV 0.15 ripple about 17% of samples clip at 4.03 N·m, so holds stay under 1% clipping only at about 3.1–3.2 N·m. L_link >= 183.1 mm is in RevU but not on Notion, and 4.838 N·m is still team-set with no source. Full report follows.

# N2 shortlist, round 3 of 3 (FINAL): Fact Checker verdict
All numbers are synthetic. Read only: nothing was written to Notion or the repo, and nothing was posted.
My own script (fc_n2_r3_check.py) ran first. After that, I ran Innovator's n2_calc_r3.py unmodified on a scratch copy (sha256 db218f9f…e1fc, identical to the original).

## Verdicts
| Part | Verdict |
|---|---|
| S-N2 evaluation | **PASS** (unchanged from r2) |
| Idea 1 (baseline-ratio q gate + q>1 rule + replicated kill test) | **PASS WITH UNVERIFIED ITEMS**: 0 critical, 3 major, 5 minor |
| **Overall** | **PASS WITH UNVERIFIED ITEMS**. This is the final round, so the open problems below go to Charlie |

No item is critical. Every open failure mode lowers assist (it never raises it above the anchor cap: max share 0.583 at a = 1.4) or kills the gate falsely. None breaks a torque limit.

## Earlier flags: resolution
| Flag | r3 status | Evidence |
|---|---|---|
| r2 #11 (major): no rule for q>1; the cap bounds gain, not κ | **Partly resolved → open as M1** | The q>1 inversion is exact and down-only (#1, #2). But the 1.05 threshold can't be decided on a 3-hold mean, so the gate walks assist down with no restore path (#5). A single run can still end at the cap share of 0.545–0.583 |
| r2 #14 (major): kill test undecidable | **Partly resolved → open as M2** | Replicated blocks give sd(q) ≤ 0.051 (FC: 0.045 at N = 8, τ_c 0.3), and the valid-gate false kill is now 3–13%. But the script computes the OLD rule set, and under the new rules a leaky gate survives 28–82% (#7, #8) |
| r2 #5 (P = 1.5 reads 3.03) | **Resolved** | Exactly 3 (sympy) |
| r2 #7 (load leak) | **Resolved for half load; heavier load open as M3** | Offsets 0.917 / 0.898 / 0.858 verified, and section C varies TL. At 2× load the leak points the other way and triggers lowering (#16) |
| r2 #9 (depth / P conditions) | **Resolved (depth)** | ±10% FA 9.5–25% stated. FC rerun: 9.2% (white) and 26.8% (τ_c 0.3) |
| r2 #10 (the cap, not the gate, blocks over-assist) | **Superseded** | The gate now also lowers gain. The cap is still the only upper bound |
| r2 #13 (4.838 unsourced; L_link; ripple) | **Partly resolved** | L_link ≥ 183.1 mm (exact min 174.65) is confirmed in RevU l.207 / l.348. It is absent from the Notion project page, and a Notion search finds it on no page: only the RevU file has it. 4.838 is still a team-set value with no external source. The ripple concern has turned into the clipping rule (#13) |
| r1 #12, 16, 21, 22, 32 | **Still resolved** | Nothing in r3 reopens them |
| r1 #17 | **Resolved** | The depth conditions are now stated |
| r1 #26 / #33 | **Tracked as M2 / M1** | – |

## Claim table (r3)
| # | Section | Claim | Status | Sev | Evidence (FC recomputed) | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | q>1 rule | κ = 0.5q/(1−0.5q) gives 1.2 / 1.4 at a = 1.2 / 1.4 | VERIFIED | – | sympy: κ = −q/(q−2); 1.0909→1.2000, 1.1667→1.4000 | Assumes the baseline day had κ = 1 and a stable P. Diverges as q→2; the script clips q·0.5 at 0.95 |
| 2 | q>1 rule | Down-only | VERIFIED | – | q ≥ 1.05 ⇒ κ̂ ≥ 1.105 ⇒ g/κ̂ < g. Code line: `if gn<g` | – |
| 3 | Gate sim, white | Medians 0.474 / 0.466; a = 0.6 flagged 30/30 at 0.375; β = 0.9 → 0.500 with 1.6 flags | VERIFIED | – | Innovator output matches exactly. FC with a fixed session baseline: 0.480 / 0.480–0.485; 29.8–30.0 flags at 0.375; β 0.500 with 1.3–3.8 flags | – |
| 4 | Gate sim, τ_c 0.3 | Share can stay 0.583; about 11 nuisance flags/30; nominal walk-down median 0.411, min 0.318 | VERIFIED numbers / MISLEADING | minor | Reproduces. But q_meas draws a **fresh baseline for every hold** even though the comment says "recorded once". With one fixed baseline, the error becomes a per-session bias that doesn't average out: FC mean flags 3.8–5.1/30 (clustered in some sessions), median 0.455–0.461, min share 0.248 (a = 1.4, one baseline hold), 0.338–0.382 elsewhere | Model the baseline as recorded once. The per-session spread is wider than stated |
| 5 | Walk-down | Walk-down is acceptable; the 3-hold mean decides 1.05 / 0.85 | MISLEADING | **major** | sd of the 3-hold mean q: 0.035–0.050 (white), 0.052–0.072 (τ_c 0.1), 0.076–0.109 (τ_c 0.3). A 5% false-lower rate at a 0.05 margin needs sd ≤ 0.030. P(false lowering \| true q = 1) per decision: 8.6–16% (white), 17–25% (τ_c 0.1), 26–33% (τ_c 0.3). Down-only means nothing restores assist except a supervised recalibration, so over 30 decisions share drifts to a median of 0.41–0.47 (min 0.25–0.32) and keeps falling the longer it runs. 0.85 is decidable (P(q ≤ 0.85 \| 1) ≤ 1.4% with 3 baseline holds). That's not a safety hazard (less assist) and not a flag storm, but it defeats the assist | Either raise the lower threshold to about 1.05 + 1.645·sd (≈1.11 white, ≈1.18 at τ_c 0.3), or average about 3–13× more holds, or add a bounded supervised restore |
| 6 | Kill test | N = 2 / 4 / 8 blocks; false kill 4.0 / 7.5 / 11.5% | VERIFIED numbers / MISLEADING | minor | The script's section C scores the **old** rule set (±0.10 half-load, no a = 1.4 rule), not the rules proposed in the post. FC under the new rules: 3.0 / 7.9 / 12.6% (half-flag rule alone 0.1 / 5.2 / 8.3%) | Similar values, but they come from the wrong rule set |
| 7 | Kill test | Drop ±0.10 half-load rule because q = 0.90 passes 51–57% at any N | VERIFIED numbers / MISLEADING | minor | 0.90 sits on the ±0.10 edge, so about 50% is built in at any N. At q 0.858 the old rule passes only 7–17% | The real case for dropping it would be better power from the replacement, which #8 doesn't show |
| 8 | Kill test | New rules are decidable with stated power (a = 1.4 mean q ≥ 1.05; half-load flags > 20%; drift > 0.10; τ_c > 8 blocks → kill) | MISLEADING | **major** | No power is computed for the new rules. FC: the a = 1.4 rule fails a valid gate 0.4–0.5%; drift 1.9–3.2%. **Broken gates survive**: q_half 0.917 → 82% (N2 white) / 40% (N8 τ_c 0.3); 0.90 → 71% / 28%; 0.858 → 34% / 7%. No heavier-load condition, so M3 can't be seen | State the power. Add a 2× load condition and a decision rule on the half-load block mean (e.g. q̄ ≥ 0.95) |
| 9 | Kill test | Broken gate (leak / curved EMG / offset) can't survive | MISLEADING | (in #8) | See #8 | – |
| 10 | Kill test | τ_c can be estimated from one block's residual to set N | VERIFIED (pure AR(1)) / MISLEADING | minor | AR(1) lag-1 fit: 0.011 / 0.100 / 0.298 (p05–p95 0.27–0.33) → right N 100% of the time. With slow drift added, the estimate inflates to a median of 0.47 and 42% pick "> 8 blocks → kill", even though N = 8 gives sd 0.046. Not in the script | The τ_c > 8 kill can falsely kill under 1/f or drift noise. Fit on detrended residuals or use the PSD near f |
| 11 | Minors | Offsets 10 / 12.8 / 20% → q 0.917 / 0.898 / 0.858 | VERIFIED | – | sympy and Innovator both give 0.917 / 0.898 / 0.857(8) | – |
| 12 | Minors | Section C now varies the load | VERIFIED | – | TL = 0.5 in C; half-load case in B | – |
| 13 | Minors | Clip at 4.838 N·m every sample; reject hold if > 1% clipped | UNVERIFIABLE | minor | Not simulated. FC: slope bias is negligible (−0.22% at 7% clipped). But 1% is a cliff: at A = 4.03 nothing clips, while 4.05 already clips 7% (dwell at the sine peak). If commanded assist carries the CV 0.15 EMG ripple, 17% clips at 4.03 and **every hold is rejected**. Getting under 1% needs A ≈ 3.1–3.2 N·m (about −22%). S-N5 Rev A on Notion reported 0.35% clipped on its own signal, so the result depends on command smoothing | Simulate it with the real command signal |
| 14 | Minors | L_link ≥ 183.1 mm | VERIFIED (RevU) | – | RevU l.207 / l.348; exact min 174.65 mm. Not on Notion (project page or search) | 4.838 still needs Charlie's sign-off |
| 15 | Minors | P = 1.5 reads exactly 3.00 | VERIFIED | – | (1.5·0.5)/(1−0.75) = 3 | – |
| 16 | FC new | (Not claimed) Gate behaviour at heavier load | WRONG-by-omission | **major** | At 2× load, q = 1.048 (offset 10%), 1.060 (12.8%), 1.091 (20%), 1.111 / 1.125 (quadratic c·τ_h 0.25 / 0.5). Above 1.05 the gate lowers gain by **11.3 / 16.7 / 20.0 / 22.2%** exactly when the load, and the need for assist, goes up | Add a heavier-load condition to the kill test, or limit lowering to the anchor load |

Counts: 16 rows. 7 VERIFIED, 7 MISLEADING (#9 folds into #8), 1 UNVERIFIABLE, 1 WRONG (omission). Severity: 0 critical, 3 major (#5, #8, #16), 5 minor (#4, #6, #7, #10, #13).

## Top 3 problems (open, for Charlie)
1. **Down-only walk-down (M1, #5).** The 1.05 threshold can't be decided on a 3-hold mean: sd is 0.035–0.109, and it needs to be ≤ 0.030. A valid gate falsely lowers gain 9–33% of the time per decision, and nothing restores it except a supervised recalibration. Share drifts from 0.50 to about 0.41–0.47 (min 0.25–0.32) in 30 decisions.
2. **Kill test can't catch leaky gates (M2, #8 / #6).** The script scores the old rules. Under the new rules, a gate with true half-load q 0.90 survives 71% (N2 white) / 28% (N8 τ_c 0.3), and q 0.917 survives 82% / 40%.
3. **Heavier-load leak cuts assist (M3, #16).** A residual offset ≥ 12.8% or a curved EMG–torque relation gives q 1.06–1.125 at 2× load, so the gate cuts gain by 11–22% when load rises. The kill test has no condition that could detect this.

Also open: 4.838 N·m is still unsourced. The L_link ≥ 183.1 mm spec lives only in RevU. The 1% clipping rule could reject every hold if the command carries EMG ripple.

## Appendix
- FC script: fc_n2_r3_check.py → fc_n2_r3_check_output.txt (SeedSequence(202611283).spawn only; pint, numpy, scipy, sympy).
- Innovator: src_inn_r3/n2_calc_r3.py (unmodified) → inn_r3_output.txt.
- Diff: white-noise gate numbers match. At τ_c 0.3, Innovator gets more flags (11–15 vs 4–5) and a deeper median walk-down (0.41 vs 0.46) because each hold gets a fresh baseline draw; FC keeps one fixed session baseline (deeper minimum, 0.248). Kill-test false-kill rates are close (4.0 / 7.5 / 11.5 vs 3.0 / 7.9 / 12.6), but Innovator scored the old rules.
