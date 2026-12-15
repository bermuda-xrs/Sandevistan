# N1/N7 outline r2 (A) + opinion r2 (B): fact check, round 2 of 3

- **Checked:** A = `/workspace/claude_sessions/21_n1n7-outline-r2/A_outline/OUTLINE_r2.md` (sha256 8e8ab336…), B = `B_opinion/OPINION_r2.md` (055331f7…; part 2 = comparison), `CHANGES.md` (e850d83a…), `scripts/r2_check.py` (6a7e28c7…) → `results/r2_out.txt` (a515667f…).
- **Author:** Claude Code Opus 5.5 medium, session 21, via Engineer Bot. **Checker:** Fact Checker Bot. **Date:** 2026-12-10 (KST).
- **Sources:** r1 verdict and script (`/workspace/fc_check/n1n7_outline_r1/`), `/workspace/main_ref/src/emg_onset_lead/` (detect.py, stats.py `LeadStats.summarize`, latency.py; read-only import), `/workspace/sv-followups/docs/row12_power_sim.md`, `/workspace/n1n7_precedents/` (pubmed_abstracts.txt, REV2_corrections.md), `claude_sessions/COMMON_RULES.md`. Nothing downloaded, repo untouched.
- **Method:** r1 `fc_outline_check.py` copied to `fc_outline_r2_check.py`, inputs switched to r2, every r1 section rerun plus new sections (3 independent recompute, 3b sensitivity, 10 block-order rank, 11 FAR, 12 consistency, 13 scope, 14 author rerun). numpy/scipy (analytic noncentral-t + Monte Carlo), statsmodels, pint. **All simulated numbers SYNTHETIC.** FC seeds `SeedSequence(202612102).spawn` (independent of the author's 2112102026). Headline numbers were recomputed first; the author's script was then run in a scratch copy (`scratch_author/`): exit 0, output **byte-identical** to `results/r2_out.txt`. Differences between author and FC values below are Monte Carlo noise (author 4000 studies, SE ≈ 0.006–0.008) and match the analytic values.

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | A §1b | Consecutive gaps 2, 2, 3, 7 d (+7 with day 22); from session 1: 2, 4, 7, 14 | **VERIFIED** | — | fc_out §1: gaps [2,2,3,7], from s1 [2,4,7,14]; old "1, 2, 3 and 7" gone | — |
| 2 | A §0 | Bhat 2026 [P13] = offline per-participant NN torque regression (35% / 16% R² > 0.5 / > 0.7), not a low-calibration precedent | **VERIFIED** | — | P13 abstract string present (fc_out §9) | — |
| 3 | A §2, B §2 / pt 2 | Baseline 1.0 s re-estimated every **trial**; 12 = `rest_ratio` rest check; threshold k = 6 SD EMG / 5 SD IMU | **VERIFIED** | — | detect.py L31 baseline_s, L39 rest_ratio 12.0, L44 EmgParams.k 6.0, L72 ImuParams.k 5.0, L111 at_rest. "12-SD" survives only in the COMMON_RULES protected-values list and in B's quote of its own r1 error | — |
| 4 | A §1c/§3 | Counterbalanced core (transparent, assist, re-don) + fresh-reference block + time-in-session covariate; fatigue/sweat last; residual confound stated | **VERIFIED** | — | fc_out §10: core blocks + position rank 4/4 (linear) and 5/5 (categorical): re-don separable from time. All 6 blocks + linear time rank 7/7, + categorical position 8/11: fatigue/sweat separable only under a linear time trend, which A states ("reduces, does not remove") | — |
| 5 | A §1c | "Latin square across subjects and sessions" handles the order confound | **MISLEADING** | minor | fc_out §10: any 3×3 Latin square gives only 3 of 6 ordered pairs. Cyclic T-A-R: re-don follows assist in 2 of 3 orders and never follows transparent, so assist→re-don carryover (the r1 concern) is not balanced | Position is balanced but first-order carryover is not; that needs a 6-sequence (Williams) design or a stated carryover limit |
| 6 | A §1a, B pt 2 | Stage 1 single-session go/no-go: P(GO) 0.700 / 0.853 / 0.937 at n = 16/24/32 (T = 10); false stop 0.300; false GO ≈ 0.05; T = 40 only 0.731 | **VERIFIED** | — | fc_out §3: analytic 0.705 / 0.859 / 0.936 (MC 0.713 / 0.860 / 0.930); T = 40 0.731; false GO 0.043–0.053 | — |
| 7 | A §1a | "Power ≥ 0.8 needs ≥ 24 subjects at these SDs" | **WRONG** | minor | fc_out §3: analytic 0.794 at n = 20, **0.812 at n = 21**, 0.829 at n = 22 | ≥ 21 subjects (T = 10) |
| 8 | A §1a option (i), §8 item 2 | Screen session 1 at n = 16 (power 0.70), then sessions 2–3 complete the protected 16×3 gate (0.836) | **MISLEADING** | **major** | fc_out §3 (Gaussian model, joint): P(screen GO) 0.695, P(16×3 pass) 0.823, **overall P(GO) 0.672**; 15.1% of studies that would pass the protected gate are stopped by the screen. Option (ii) overall P(GO) 0.828. The overall power of (i) is not stated | State option (i) overall power ≈ 0.67 vs (ii) ≈ 0.83 (Gaussian; row12-style detector sim would lower both) |
| 9 | A §1a option (ii), B pt 2 | Futility-only stop: P(stop) 0.000 / 0.048 / 0.516 / 0.938 at true 74.67 / 68.67 / 64 / 60 | **VERIFIED** | — | fc_out §3: 0.0000 / 0.041 / 0.530 / 0.920 (MC, SE ≈ 0.004–0.008); author rerun byte-identical (0.0480 / 0.5162 / 0.9377) | — |
| 10 | A §1a/§5c | `LeadStats.summarize` passes only 16×3 by default; H1-S/H1-P need a new function or the existing `planned=` argument (deviation from PLANNED_SHAPE = Charlie's call) | **VERIFIED** | — | fc_out §3c: signature has `planned`; default: 16×1 and 16×5 pass = False with lower bound OK, 16×3 True; `planned=(16,5)` and `(32,5)` pass = True. No protected code change needed; the shape deviation is correctly left open | — |
| 11 | A §5c | H1-S "per-session estimate": power 0.708 (n = 16) / 0.935 (n = 32); false pass 0.051/0.052 | **MISLEADING** | minor | Numbers right: this is ONE session's power (K = 5, T = 10), analytic 0.705 / 0.936, not P(all sessions). But H1-S has no pass rule. Read as "any session passes", P(≥ 1 of 5) at the boundary is **0.152 (n = 16) / 0.162 (n = 32)**, not 0.05 (fc_out §3) | Give H1-S a decision rule, or label it descriptive only (no power/false-pass figure) |
| 12 | A §5c | H1-P pooled over 5 sessions: 0.854 (n = 16) / 0.986 (n = 32); false pass 0.052 | **VERIFIED** | — | fc_out §3: analytic 0.849 / 0.987, MC 0.847 / 0.988; boundary 0.046 / 0.052 | — |
| 13 | A §5c, §7 | r1 rule P(all 5) 0.404 / 0.801; all-5 false pass 0.002 / 0.004; 0.17 under independence | **VERIFIED** | — | fc_out §3: 0.390 / 0.812 (MC); 0.0013 / 0.0030; independence 0.168 | — |
| 14 | A §5c table | Protected 16×3 gate false pass "0.048 / 0.024 [row12]" in the column headed "n = 16 / 32" | **MISLEADING** | minor | row12 doc: 12/250 = 0.048 at **10 ms rise** and 6/250 = 0.024 at **20 ms rise**, both n = 16 | Label as 10 / 20 ms rise, n = 16 |
| 15 | A §5a, B §1 | Def A (back-dated `onset_s`, 68.67 / 74.67) vs Def B (hold-confirmed `trigger_s`): true lead needed 98.67 / 126.91 (104.67 / 132.91 with margin); usable 44.67 / 16.43 at 74.67; envelope delay 28.24 ms | **VERIFIED** | — | fc_out §4 (pint): all eight values reproduce; latency.py `triggered=True` required_ms(30) = 98.67, (58.24) = 126.91; proportional ignores confirmation delay; detect.py refine_s 0.1, trigger_s = hold time, onset_s back-dated | — |
| 16 | A §5c, §7, B §1 | Def B at true 74.67: power 0.000; at 104.67 / 132.91 back to Def A levels (0.401 / 0.401 all-5, 0.846 / 0.850 pooled); "30–58 ms more true lead" | **VERIFIED** | — | fc_out §3: analytic 0.000; 0.705 / 0.849 at both shifted leads; extra lead 30.00 / 58.24 ms | — |
| 17 | A §5a, §8 item 1 | Lead timestamp left to Charlie; both timestamps logged (§6) | **VERIFIED** | — | Both definitions are tabled, "this outline does not pick one"; §6 logs onset_s and trigger_s | — |
| 18 | A §1a, §5c, §7; B pt 2 | Go/no-go and H1 powers "at true lead 74.67" | **MISLEADING** | minor | 74.67 is the Def A target (§5a). The §1a table, options (i)–(iii) and B pt 2 quote these powers without saying Def A. Under Def B they are 0.000 (fc_out §3). fc_out §12: §1a never names Def A | Label the Stage-1 / H1 power figures "Def A"; the Def B equivalent needs 104.67 / 132.91 |
| 19 | A §5c H2 | Drift bound: 90% CI of population mean slope × 14 d inside ±E; equivalently ±E/14 = 0.429 ms/day | **VERIFIED** | — | fc_out §6 (pint): slope × span has units of ms, consistent with E; slope vs E is not (dimensionality False); E/14 d = 0.429 ms/d | — |
| 20 | A §5c H2 table | Power at drift 0 / 0.25 / 0.5 ms/day, n = 16 and 32 (e.g. zero drift 0.679 / 0.140 / 0.131 and 0.973 / 0.786 / 0.783; 0.5 ms/day 0.021 / 0.005 / 0.004 and 0.010 / 0.011 / 0.005) | **VERIFIED** | — | fc_out §6: zero drift 0.676 / 0.139 / 0.130 and 0.974 / 0.800 / 0.795; at 0.5 ms/day 0.019 / 0.005 / 0.003 and 0.010 / 0.009 / 0.005. False pass at the E boundary (0.4286 ms/d): span 0.049 / 0.052 (valid TOST). The r1 as-written check still passes 1.000 at every drift, confirming the fix was needed | — |
| 21 | A §5c H2 | Level = population; per-subject change SD 9.59, P(\|Δ\| < 6) = 0.47; per-subject \|slope × span\| < 6 in ~51% | **VERIFIED** | — | fc_out §6: 9.59, 0.468, 0.511–0.513 | — |
| 22 | A §5c, §8 item 4 | "Stage 2 needs ~32 subjects at these SDs if E = 6" | **MISLEADING** | minor | n = 32 P(both) 0.783 (author) / 0.795 (FC): below 0.8. The power sims omit the don SD (3 ms in A's own §5d design; fc_out §3b): with don SD 3, P(both) = **0.645**; with session SD 9, **0.168** | State that P(H2) at n = 32 is just under 0.8 with don SD 0 and drops to 0.65 with the §5d don SD |
| 23 | A §5d | Mixed model + time covariate; don component weakly identified, one fit did not converge (FC r1) | **VERIFIED** | — | Accurate history of FC r1. FC r2: 3/3 synthetic fits converged; don SD 2.95–3.25 (design 3), session 5.39–6.94 (6), subject 4.88–8.05 (8). The caveat is conservative; recovery is still unshown by the author (§7 to-do) | — |
| 24 | A §5b | FAR per detector in rest and non-target windows; detect.py quotes "k = 5 ~2/1000 baseline false alarms" and "0.016/h → 0.008/h at 1.5× → 1.6×" | **VERIFIED** | — | detect.py L44, L58–59 match (fc_out §11) | — |
| 25 | A §5b, B Idea 2 | Lead at matched FAR from an offline k sweep (secondary); falsified if EMG lead stays ≥ gate "across a realistic FAR range" | **UNVERIFIABLE** | minor | No target FAR level or range is given (fc_out §11). Code FAR figures are per 1000 baselines and per hour; the new metric is per minute. Sweeping the IMU k moves the kinematic onset, which is the lead's own reference | Name the matched FAR operating point(s) and range, and say which detector's onset is the lead reference during the sweep |
| 26 | A §5e, B Idea 3 | 1–2 catch trials → MDD 28–40 ms per subject, 7–10 ms pooled (n = 16); ≥ 8 per half-session → 14.0 / 3.5 / 2.5 ms; 2 × 40 × 20% = 16 → 8 per half | **VERIFIED** | — | fc_out §8: 39.6 / 28.0 per subject, 9.9 / 7.0 pooled; 8 per half: 14.0, 3.5 (n = 16), 2.5 (n = 32); arithmetic 16 → 8. Labelled optimistic (trial noise only): pooled MDD 4.6 / 5.3 / **6.9 ms** at subject×half SD 3 / 4 / 6 (> 6 ms margin at 6) | — |
| 27 | A §4, B §1 | Slow-onset and self-paced conditions added; row12 power 0.836 / 0.668 / 0.400 / 0.236 / 0.012 at 10–80 ms rise; mean error −0.25 → −7.96 ms; gating condition = Charlie's | **VERIFIED** | — | row12 doc table matches (fc_out §2); per-condition reporting stated; slow-onset sim still to do (§7) | — |
| 28 | A §6, §8 item 8 | Suguru55 licence NEEDS DECISION; Zenodo session count not stated (REV2 row 30); MyoPro 18 analysed | **VERIFIED** | — | fc_out §13, §9; REV2 rows 29, 30 | — |
| 29 | B §1 | Envelope delay delays `trigger_s`, not the back-dated `onset_s` | **VERIFIED** | — | detect.py L13–15, L49–50, L84–86 | — |
| 30 | B §1 | 20 N·m/s / 0.6 N·m argument withdrawn | **VERIFIED** | — | fc_out §5: no "20 N" / "N·m/s" line in A; in B only the withdrawal note; in CHANGES only the fix log | — |
| 31 | B Idea 1, A §8 item 9 | Idea 1 parked as a one-line question; no desk sim; no torque/sizing task | **VERIFIED** | — | fc_out §13: 0 "[can write now]" lines mention torque/sizing/impulse in A or B | — |
| 32 | B §2 / pt 2 | Adaptive-baseline "takes most of the drift" claim tagged [UNVERIFIED], counter-evidence cited | **VERIFIED** | — | fc_out §13; exo-failures +10.41 / −10.75 ms cited | — |
| 33 | B Idea 3 | Triggered architecture raises the gate to 68.67 + measured confirmation delay (≥ 30 ms hold) | **VERIFIED** | — | latency.py L14–16, L41–42; fc_out §3c | — |
| 34 | B §1 | EMD / physiological lead "tens of ms" [UNVERIFIED] | **UNVERIFIABLE** | minor | Tagged; no source (unchanged from r1 row 33) | — |
| 35 | B §3, §4 | Motor/PWM and cuff artefacts; per-trial-normalised trigger "largely user-agnostic" [UNVERIFIED] | **UNVERIFIABLE** | minor | Tagged memory claims, no source; not used for any decision | — |
| 36 | A §7, B §1 | Fixed-seed 0.836 / 0.668 used; pre-fix 0.65 / 0.47 cited only as replaced | **VERIFIED** | — | fc_out §2: "0.65" appears once, in "replaces the pre-fix 0.65 / 0.47"; CP p^5 0.5905 / 0.3277 / 0.1160 / 0.0229 | — |
| 37 | A §0, §2, §8 | Device-safety sign-off (B9, 10 N·m cap) before assist blocks; SENIAM specifics UNVERIFIED (REV2 row 13) | **VERIFIED** | — | REV2 row 13; COMMON_RULES protected list matches A's | — |
| 38 | A §0–§5, B | Abstract-only tags and quoted precedent figures | **VERIFIED** | — | fc_out §9: 17 Rainoldi/Waris/Vidovic/Kyranou/Lenzi/Lobo-Prat cites, 0 untagged; 19/19 quoted strings found in the abstracts; no NEUROExos/1-DOF; Hashemi/Young/Hargrove not cited | — |
| 39 | A scope | Offline/synthetic only; no testing, downloads, sizing, torque, device or git; protected values unchanged | **VERIFIED** | — | Every human step is tagged [needs device / ethics / dataset]; the planned= deviation and E are left to Charlie | — |
| 40 | CHANGES | Author's independent script matches FC r1 within MC noise | **VERIFIED** | — | fc_out §14: author rerun byte-identical; FC independent values agree within MC noise | — |

## r1 flag → resolved?

| r1 row | Flag | Resolved? | Evidence (r2) |
|---|---|---|---|
| 2 | Gap list 1,2,3,7 | **Yes** | Row 1 |
| 9 | Bhat P13 framing | **Yes** | Row 2 |
| 17, 42 | 12-SD mislabel | **Yes** | Row 3 (A §2, B §2 and pt 2) |
| 18 | Fatigue/re-don order confound | **Partly** | Re-don is now separable from time (rank 4/4 and 5/5). Fatigue/sweat are separable only under a linear time trend, and A states that limit. New: a 3×3 Latin square leaves assist→re-don carryover unbalanced (row 5) |
| 20 | No slow-onset condition | **Yes** | Row 27 (the sim is still a to-do) |
| 21 | Lead timestamp undefined | **Yes** | Rows 15–17. Residual: Stage-1/H1 powers don't say they assume Def A (row 18) |
| 24 | H1 can't pass the 16×3 gate | **Yes** | Row 10: the existing `planned=` argument works with no change to protected code; the shape deviation is left to Charlie |
| 25 | H2 unit error | **Yes** | Rows 19–20; false pass at 0.5 ms/d 0.019 / 0.010 |
| 26 | H2 level | **Yes** | Row 21 (population). Sizing caveat in row 22 |
| 27 | Mixed-model identifiability | **Yes (disclosed)** | Row 23 |
| 28 | No FAR | **Mostly** | Row 24 (defined). Matched-FAR operating point unspecified (row 25) |
| 30 | Suguru55 licence | **Yes** | Row 28 |
| 32 | Envelope delay vs back-dated onset | **Yes** | Row 29 |
| 33 | EMD unsourced | **Tagged, still unverified** | Row 34 |
| 35 | 20 N·m/s | **Yes, gone** | Row 30 |
| 36 | Idea 1 / impulse sim scope drift | **Yes, parked** | Row 31 |
| 37 | Adaptive-baseline claim | **Yes, tagged** | Row 32 |
| 40 | Catch trials too few | **Yes** | Row 26: 14.0 ms per subject, 3.5 ms pooled at n = 16 |
| 43 | Go/no-go unsized | **Yes, but** | Rows 6–9. Option (i)'s overall power is missing (row 8) and "≥ 24 for 0.8" should be ≥ 21 (row 7) |
| CP | p^5, independence, pre-fix vs fixed-seed p | **Yes** | Rows 13, 36: 0.17 under independence vs 0.39–0.40 with shared effects; only fixed-seed 0.836 / 0.668 are used |

## Sensitivity sweep (fc_out §3b; one assumption varied at a time; base SDs 8/6/10, don 0, T = 10, margin 6)

| Varied | Stage-1 n = 16 | Stage-1 n = 24 | H1-P n = 16 | H1-P n = 32 | H2 both, n = 32 |
|---|---|---|---|---|---|
| base | 0.705 | 0.859 | 0.849 | 0.987 | 0.79 |
| subject SD 10 / 12 | 0.599 / 0.507 | **0.763 / 0.664** | **0.708 / 0.581** | 0.937 / 0.850 | (cancels) |
| session SD 3 / 9 | 0.807 / 0.577 | 0.931 / **0.741** | 0.872 / 0.811 | 0.991 / 0.978 | 1.00 / **0.17** |
| don SD 3 / 6 (1 don per session) | 0.675 / 0.599 | 0.834 / **0.763** | 0.841 / 0.818 | 0.986 / 0.980 | **0.65** (don 3) |
| trials T 5 / 40 | 0.672 / 0.731 | 0.831 / 0.879 | 0.840 / 0.855 | 0.985 / 0.989 | 0.81 (T 10) / 0.89 (T 40) |
| margin / E 3 / 9 | **0.290** / 0.948 | **0.388** / 0.992 | **0.380** / 0.991 | **0.616** / 1.000 | **0.00** / 1.00 |

Flips (bold): "≥ 24 subjects gives ≥ 0.8" fails at subject SD ≥ 10, session SD 9 or don SD 6. "H1-P at n = 16 ≥ 0.8" fails at subject SD ≥ 10. "Stage 2 ≈ 32" fails at don SD 3 or session SD 9. A 3 ms true margin sinks every test, but the 6 ms margin is protected and E is Charlie's to set. Trials per block barely matter.

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

Counts (40 rows): 30 VERIFIED, 1 WRONG, 6 MISLEADING, 3 UNVERIFIABLE, 0 UNSAFE/INFEASIBLE; 0 critical, 1 major, 9 minor. With no critical WRONG or UNSAFE row, this is not a FAIL. Every r1 major is fixed: H1 is implementable, the timestamp is defined both ways, H2 units are fixed, FAR and slow onsets are added, and the torque work is withdrawn or parked. The headline numbers reproduce analytically and by independent Monte Carlo, and the author's script reruns byte-identically. What's left is mostly in how the options are framed for Charlie and how robust the sample sizes are.

Scope drift: none. Charlie's open calls (Def A/B, E, the offline vs real-time gate, Idea 1, and the shape deviation) are left open. The only implicit default is that the Stage-1/H1 powers assume Def A without saying so (row 18).

## Top 3 problems
1. **Option (i)'s overall power is missing (row 8, major).** Screening session 1, then running the protected 16×3 gate, has an overall P(GO) of about 0.67 at a true lead of 74.67 ms (Gaussian model), not "0.70, then 0.836". The screen stops 15% of studies that would have passed the protected gate. Option (ii) (futility-only stop) keeps about 0.83. Charlie is asked to choose between these options without that comparison.
2. **The sample sizes are fragile and leave out A's own don variance (rows 7 and 22; §3b).** The power sims set don SD = 0, while A's §5d design uses 3 ms. With don SD 3, H2 at n = 32 falls from 0.79 to 0.65, and with session SD 9 it falls to 0.17. Stage-1 n = 24 drops below 0.8 at subject SD 10 or session SD 9. Separately, "≥ 24 subjects for 0.8" should be ≥ 21 (0.812 at n = 21).
3. **H1-S has no pass rule, and the §5c false-pass column is mislabelled (rows 11 and 14).** H1-S's 0.708 / 0.935 is one session's power. If H1-S is read as "any session passes", the false-pass rate at the boundary is 0.15–0.16, not 0.05. The table's "0.048 / 0.024" under "n = 16 / 32" are actually row12's 10 / 20 ms rise values, both at n = 16.

Also: a 3×3 Latin square doesn't balance assist→re-don carryover (row 5). The Stage-1/H1 powers are Def A figures and aren't labelled (row 18). The matched-FAR operating point is unspecified (row 25). Three [UNVERIFIED] memory claims in B remain tagged (rows 34–35).

## Appendix: check script (full) — `fc_outline_r2_check.py`

```python
#!/usr/bin/env python3
"""FC independent check, N1/N7 outline r2 (A = OUTLINE_r2) + opinion r2 (B = OPINION_r2), ROUND 2.
Derived from round-1 fc_outline_check.py (all r1 sections rerun on r2 inputs) plus r2-specific sections.
ALL SIMULATED NUMBERS ARE SYNTHETIC. Seeds: SeedSequence(202612102).spawn (independent of the author's 2112102026).
Run: /workspace/fc_check/n1n7_outline_r1/.venv_fc/bin/python fc_outline_r2_check.py > fc_out.txt
"""
import re, sys, types, warnings, hashlib
import numpy as np
from scipy import stats, signal
import pint
warnings.filterwarnings("ignore")
u = pint.UnitRegistry()
BT = chr(96)
ROOT = "/workspace/claude_sessions/21_n1n7-outline-r2"
OUT = open(f"{ROOT}/A_outline/OUTLINE_r2.md").read()
OPN = open(f"{ROOT}/B_opinion/OPINION_r2.md").read()
CHG = open(f"{ROOT}/CHANGES.md").read()
R2O = open(f"{ROOT}/results/r2_out.txt").read()
ABS = open("/workspace/n1n7_precedents/pubmed_abstracts.txt").read()
DET = open("/workspace/main_ref/src/emg_onset_lead/detect.py").read()
ROW12 = open("/workspace/sv-followups/docs/row12_power_sim.md").read()
ss_root = np.random.SeedSequence(202612102)
seeds = iter(ss_root.spawn(400))
def hdr(s): print("\n=== " + s)
def flat(s): return re.sub(r"\s+", " ", s)
FO, FP, FC_ = flat(OUT), flat(OPN), flat(CHG)

hdr("0 inputs (sha256)")
for f in ["A_outline/OUTLINE_r2.md", "B_opinion/OPINION_r2.md", "CHANGES.md", "scripts/r2_check.py", "results/r2_out.txt"]:
    print(hashlib.sha256(open(f"{ROOT}/{f}", "rb").read()).hexdigest()[:16], f)

hdr("1 schedule arithmetic (OUTLINE_r2 s1b) [r1 row 1-2]")
days = np.array([1, 3, 5, 8, 15])
gaps = np.diff(days)
print("days", days.tolist(), "span", days[-1]-days[0], "d; >=14:", days[-1]-days[0] >= 14)
print("consecutive gaps", gaps.tolist(), "| from session1", (days[1:]-days[0]).tolist(), "| +day22 gap", 22-15)
print("r2 text states 'gaps are 2, 2, 3, 7':", "gaps are 2, 2, 3, 7" in FO, "| 'from session 1: 2, 4, 7, 14':", "from session 1: 2, 4, 7, 14" in FO,
      "| old '1, 2, 3 and 7' still present:", "1, 2, 3 and 7" in FO)

hdr("2 Critique Panel p^5 and the source of p [CP numeric points]")
for p, cp in [(0.9, .59), (0.8, .33), (0.65, .12), (0.47, .02)]:
    print(f"p={p}: p^5={p**5:.4f} (CP {cp}) match={round(p**5, 2) == cp}")
print("row12 doc has 0.836 and 0.668 at 16x3x10:", "209/250 = 0.836" in ROW12 and "167/250 = 0.668" in ROW12, "| 250 studies/cell:", "250 studies per cell" in ROW12)
for tok in ["0.65", "0.47"]:
    ctx = [FO[m.start()-60:m.end()+30] for m in re.finditer(re.escape(tok), FO)]
    print(f"OUTLINE_r2 '{tok}' contexts:", ctx)
print("row12 false pass 0.048/0.024 at 10/20 ms rise (n=16):", "12/250 = 0.048" in ROW12 and "6/250 = 0.024" in ROW12,
      "| mean lead err -0.25 .. -7.96:", "-0.25" in ROW12 and "-7.96" in ROW12)
print("OUTLINE_r2 s5c table header labels the 16x3 false-pass pair as 'n = 16 / 32':", "False pass at true 68.67 (n = 16 / 32)" in FO and "0.048 / 0.024 [row12]" in FO)

GATE = 68.67; MARGIN = 6.0; SD_S, SD_SE, SD_T = 8.0, 6.0, 10.0
def sig_session(T, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    return np.sqrt(sdS**2 + sdSe**2 + sdD**2/ndon + sdT**2/T)
def sig_pooled(T, K, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    return np.sqrt(sdS**2 + (sdSe**2 + sdD**2/ndon + sdT**2/T)/K)
def tpow(n, sig, delta, a=0.05):
    df = n-1
    return float(stats.nct.sf(stats.t.ppf(1-a, df), df, delta/(sig/np.sqrt(n))))
def draw(n, K, T, lead, nstud=4000, drift=0.0, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, sdD=0.0, ndon=1):
    rng = np.random.default_rng(next(seeds))
    x = (lead + rng.normal(0, sdS, (nstud, n, 1)) + rng.normal(0, sdSe, (nstud, n, K))
         + rng.normal(0, sdD/np.sqrt(ndon), (nstud, n, K)) + rng.normal(0, sdT/np.sqrt(T), (nstud, n, K))
         + drift*(days[:K]-days[0]))
    return x
def tlb(x, axis):
    n = x.shape[axis]; return x.mean(axis) - stats.t.ppf(0.95, n-1)*x.std(axis, ddof=1)/np.sqrt(n)
def tub(x, axis):
    n = x.shape[axis]; return x.mean(axis) + stats.t.ppf(0.95, n-1)*x.std(axis, ddof=1)/np.sqrt(n)

hdr("3 INDEPENDENT recompute of author headline numbers (analytic nct + own-seed MC), true lead 74.67, SDs 8/6/10")
print("Stage 1 single-session go/no-go (one session, t LB on subject means > 68.67):")
for n in (16, 20, 21, 22, 24, 32):
    for T in (10, 20, 40):
        if n in (20, 21, 22) and T != 10: continue
        pa = tpow(n, sig_session(T), MARGIN)
        x = draw(n, 1, T, GATE+MARGIN); xb = draw(n, 1, T, GATE)
        pm = (tlb(x[..., 0], 1) > GATE).mean(); fg = (tlb(xb[..., 0], 1) > GATE).mean()
        print(f"  n={n:2d} T={T:2d}: analytic {pa:.3f} | MC {pm:.3f} | false stop {1-pm:.3f} | false GO @68.67 {fg:.3f}")
print("H1 at K=5, T=10 (shared subject effects):")
for n in (16, 32):
    x = draw(n, 5, 10, GATE+MARGIN); xb = draw(n, 5, 10, GATE)
    per = tlb(x, 1) > GATE; perb = tlb(xb, 1) > GATE
    pool = tlb(x.mean(2), 1) > GATE; poolb = tlb(xb.mean(2), 1) > GATE
    print(f"  n={n}: H1-S per-session power analytic {tpow(n, sig_session(10), MARGIN):.3f} MC {per.mean():.3f} (= ONE session's power, mean over 5)"
          f" | P(all 5) {per.all(1).mean():.3f} | P(>=1 of 5) {per.any(1).mean():.3f} | indep p^5 {per.mean()**5:.3f}")
    print(f"        H1-P pooled-5 analytic {tpow(n, sig_pooled(10, 5), MARGIN):.3f} MC {pool.mean():.3f} | boundary: per-session FP {perb.mean():.3f}, "
          f"P(all 5 FP) {perb.all(1).mean():.4f}, P(ANY of 5 FP) {perb.any(1).mean():.3f}, pooled FP {poolb.mean():.3f}")
print(f"  Gaussian-only pooled 16x3x10 (no detector error) analytic {tpow(16, sig_pooled(10, 3), MARGIN):.3f} vs row12 detector sim 0.836 (10 ms) / 0.668 (20 ms)")
print("Stage-1 option (i): session-1 screen at n=16 AND protected 16x3 pooled gate (Gaussian model, joint):")
x = draw(16, 3, 10, GATE+MARGIN); xb = draw(16, 3, 10, GATE)
s1 = tlb(x[..., 0], 1) > GATE; g3 = tlb(x.mean(2), 1) > GATE
s1b = tlb(xb[..., 0], 1) > GATE; g3b = tlb(xb.mean(2), 1) > GATE
print(f"  P(screen GO) {s1.mean():.3f} | P(16x3 pass) {g3.mean():.3f} | P(both) = overall power {(s1 & g3).mean():.3f} | P(16x3 pass but screened out) {(g3 & ~s1).mean():.3f} | boundary P(both) {(s1b & g3b).mean():.3f}")
print("Stage-1 option (ii): futility stop after session 1 (UB < 68.67), then 16x3 gate:")
for lead in (74.67, 68.67, 64.0, 60.0):
    x = draw(16, 3, 10, lead)
    st = tub(x[..., 0], 1) < GATE; g3 = tlb(x.mean(2), 1) > GATE
    print(f"  true {lead:.2f}: P(stop) {st.mean():.4f} | overall P(GO) = P(no stop & 16x3 pass) {(~st & g3).mean():.3f}")
print("Def B (hold-confirmed) H1 power, n=16 K=5: usable = true - 30 [- 28.24]")
for true, loss in [(74.67, 30.0), (74.67, 58.24), (104.67, 30.0), (132.91, 58.24)]:
    print(f"  true {true}, loss {loss}: per-session analytic {tpow(16, sig_session(10), true-loss-GATE):.3f} | pooled analytic {tpow(16, sig_pooled(10, 5), true-loss-GATE):.3f}")

hdr("3b sensitivity sweep (analytic for Stage-1 and H1-P; MC for H2). Flip = crosses 0.80 vs the base-case conclusion")
base = dict(sdS=8.0, sdSe=6.0, sdD=0.0, T=10, m=6.0)
def s1p(n, sdS, sdSe, sdD, T, m): return tpow(n, sig_session(T, sdS, sdSe, SD_T, sdD, 1), m)
def h1p(n, sdS, sdSe, sdD, T, m): return tpow(n, sig_pooled(T, 5, sdS, sdSe, SD_T, sdD, 1), m)
print("one-at-a-time (others at base 8/6/0/T10/m6):  Stage1 n16 | Stage1 n24 | H1-P n16 | H1-P n32")
var = [("sdS", [4, 6, 8, 10, 12]), ("sdSe", [3, 6, 9]), ("sdD", [0, 3, 6]), ("T", [5, 10, 40]), ("m", [3, 6, 9])]
for k, vals in var:
    for v in vals:
        p = dict(base); p[k] = v
        r = [s1p(16, **p), s1p(24, **p), h1p(16, **p), h1p(32, **p)]
        print(f"  {k}={v:<4}: " + " | ".join(f"{q:.3f}" for q in r))
def h2(n, E=6.0, drift=0.0, sdSe=SD_SE, sdD=0.0, T=10, nstud=3000):
    x = draw(n, 5, T, 74.67, nstud=nstud, drift=drift, sdSe=sdSe, sdD=sdD)
    tt = days-days[0]; tc = tt-tt.mean(); span = tt[-1]
    sl = (x*tc).sum(2)/(tc**2).sum(); m = sl.mean(1); hw = stats.t.ppf(0.95, n-1)*sl.std(1, ddof=1)/np.sqrt(n)
    ok_ms = ((m-hw) > -E) & ((m+hw) < E)
    ok_span = ((m-hw)*span > -E) & ((m+hw)*span < E)
    d = x[:, :, 1:]-x[:, :, :1]; md = d.mean(1); hd = stats.t.ppf(0.95, n-1)*d.std(1, ddof=1)/np.sqrt(n)
    chg = (((md-hd) > -E) & ((md+hd) < E)).all(1)
    subj = (np.abs(sl*span) < E).mean()
    return ok_ms.mean(), ok_span.mean(), chg.mean(), (ok_span & chg).mean(), subj
print("H2 'both' (span CI and all 4 changes in +-E), n=32, zero drift, MC 1500 studies; subject SD cancels within-subject:")
for k, vals in [("sdSe", [3, 6, 9]), ("sdD", [0, 3]), ("T", [10, 40]), ("E", [3, 6, 9])]:
    for v in vals:
        kw = {"sdSe": 6.0, "sdD": 0.0, "T": 10, "E": 6.0}; kw[k] = v
        _, a, b, c, _ = h2(32, nstud=1500, **kw)
        print(f"  {k}={v}: span {a:.3f} changes {b:.3f} both {c:.3f}")

hdr("3c existing gate (main_ref LeadStats.summarize): default planned vs planned= argument [r1 row 24]")
sys.path.insert(0, "/workspace/main_ref/src")
try:
    from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
    from emg_onset_lead.latency import LatencyConfig
    import inspect
    print("summarize signature has 'planned':", "planned" in str(inspect.signature(LeadStats.summarize)), "| PLANNED_SHAPE", PLANNED_SHAPE)
    def mk(nsub, nsess, lead=120.0):
        R = []
        for i in range(nsub):
            for j in range(nsess):
                for t in range(10):
                    R.append(types.SimpleNamespace(subject_id=f"s{i}", session_id=f"d{j}", lead_ms=lead+i*0.3+j*0.1+t*0.05,
                                                   true_lead_ms=lead, emg_confirmation_delay_ms=np.nan))
        return R
    for nsub, nsess, pl in [(16, 1, None), (16, 3, None), (16, 5, None), (16, 1, (16, 1)), (16, 5, (16, 5)), (32, 5, (32, 5))]:
        kw = {} if pl is None else {"planned": pl}
        r = LeadStats.summarize(mk(nsub, nsess), n_boot=50, **kw)
        print(f"  input {nsub}x{nsess} planned={pl or 'default'}: passed={r.get('pass')} bound_ok={r['gates']['lower_bound']} matches_planned_shape={r['study']['matches_planned_shape']}")
    lc = LatencyConfig(); lt = LatencyConfig(triggered=True)
    print(f"  latency.py required_ms: proportional {lc.required_ms():.2f} (conf 30 ignored: {lc.required_ms(confirmation_delay_ms=30):.2f}); triggered conf 30 -> {lt.required_ms(confirmation_delay_ms=30):.2f}; conf 58.24 -> {lt.required_ms(confirmation_delay_ms=58.24):.2f}")
except Exception as e:
    print("existing gate import/run failed:", repr(e))

hdr("4 onset timestamp: Def A / Def B arithmetic and filter delays [r1 rows 21, 32]")
def gd_ms(order, fc, fs, f=(0.5, 2, 5)):
    b, a = signal.butter(order, fc, fs=fs)
    w, gd = signal.group_delay((b, a), w=list(f), fs=fs)
    return {fi: round(g/fs*1000, 2) for fi, g in zip(f, gd)}
env = gd_ms(2, 8.0, 2000.0); d_env = env[0.5]
print("EMG 8 Hz 2nd-order Butterworth envelope group delay ms @0.5/2/5 Hz:", env)
hold = 30*u.ms; L = 74.67*u.ms; G = 68.67*u.ms; De = d_env*u.ms; M = 6*u.ms
vals = {"usable B (L-hold)": L-hold, "usable B' (L-hold-env)": L-hold-De, "needed B": G+hold, "needed B'": G+hold+De,
        "needed B +margin": G+hold+M, "needed B' +margin": G+hold+De+M, "extra lead B vs A": hold, "extra lead B' vs A": hold+De}
for k, v in vals.items(): print(f"  {k}: {v.to('ms').m:.2f} ms")
for tok in ["98.67", "126.91", "104.67", "132.91", "44.67", "16.43", "28.24"]:
    print(f"  '{tok}' count OUTLINE/OPINION/CHANGES: {FO.count(tok)}/{FP.count(tok)}/{FC_.count(tok)}")
print("  OUTLINE says 'about 30-58 ms more true lead':", "30–58 ms more true lead" in FO)
print("  detect.py: refine_s 0.1 (EMG):", "refine_s: float = 0.1" in DET, "| trigger_s documented as hold time:", "Time the threshold hold was met" in DET,
      "| onset_s back-dated:", "back-dated" in DET)
print("  OPINION: envelope delay does not shift onset_s:", ("does not shift " + BT + "onset_s") in FP)

hdr("5 B torque arithmetic withdrawn? (pint) [r1 row 35]")
ramp = 20*u.newton*u.meter/u.second
print("r1 arithmetic 30 ms x 20 N*m/s =", f"{(ramp*30*u.ms).to(u.newton*u.meter):.3f~P}")
for name, txt in [("OUTLINE", OUT), ("OPINION", OPN), ("CHANGES", CHG)]:
    hits = [l.strip()[:160] for l in txt.splitlines() if re.search(r"20 N|N·m/s|N\*m/s|0\.6 N", l)]
    print(f"  {name} lines with 20 N / N·m/s: {len(hits)}")
    for h in hits: print("     ", h)

hdr("6 H2: units (pint) and power/false-pass with span-bounded drift [r1 rows 25-26]")
E = 6*u.ms; span = 14*u.day
for dr in [0.25, 0.5]:
    s = dr*u.ms/u.day
    print(f"  slope {s:~P} x span = {(s*span).to('ms'):~P}; > E? {(s*span) > E}")
print(f"  E/span = {(E/span).to('ms/day'):.3f~P}; slope (ms/day) vs E (ms) same dimension? {(1*u.ms/u.day).dimensionality == E.dimensionality}; slope*span vs E: {(1*u.ms/u.day*span).dimensionality == E.dimensionality}")
bnd = 6.0/14
for n in (16, 32):
    for dr in (0.0, 0.25, bnd, 0.5):
        a, b, c, d2, subj = h2(n, drift=dr)
        print(f"  n={n} drift {dr:.4f} ms/day ({dr*14:.2f} ms/14 d): r1 as-written slope-in-ms {a:.3f} | span CI {b:.3f} | changes {c:.3f} | both {d2:.3f} | per-subj |slope*span|<6 {subj:.3f}")
sdiff = np.sqrt(2*(SD_SE**2 + SD_T**2/10))
print(f"  per-subject change SD {sdiff:.2f} ms; P(|change|<6) {2*stats.norm.cdf(6/sdiff)-1:.3f}")

hdr("7 mixed model recovery (statsmodels MixedLM), 3 synthetic datasets 16x5x3 dons x10 trials [r1 row 27]")
import pandas as pd, statsmodels.formula.api as smf
for rep in range(3):
    rng = np.random.default_rng(next(seeds)); rows = []
    for i in range(16):
        a_i = rng.normal(0, 8)
        for j in range(5):
            b_ij = rng.normal(0, 6)
            for k in range(3):
                c = rng.normal(0, 3)
                for t in range(10):
                    rows.append((f"s{i}", f"s{i}d{j}", f"s{i}d{j}k{k}", k*10+t, 74.67+a_i+b_ij+c+rng.normal(0, 10)))
    df = pd.DataFrame(rows, columns=["subj", "sess", "don", "tis", "lead"])
    try:
        md = smf.mixedlm("lead ~ tis", df, groups="subj", re_formula="1",
                         vc_formula={"sess": "0 + C(sess)", "don": "0 + C(don)"}).fit(reml=True)
        print(f"  rep {rep}: converged {md.converged} | subj {np.sqrt(md.cov_re.iloc[0,0]):.2f} | vc", dict(zip(md.model.exog_vc.names, np.round(np.sqrt(md.vcomp), 2))),
              f"| resid {np.sqrt(md.scale):.2f} (design 8/6/3/10)")
    except Exception as e:
        print("  rep", rep, "fit failed", repr(e)[:120])
print("  OUTLINE_r2 states don weakly identified + non-convergence:", "weakly identified" in FO and "did not converge" in FO)

hdr("8 catch trials [r1 row 40]")
z = stats.norm.ppf(0.975)+stats.norm.ppf(0.8)
print("  proposal arithmetic 2 blocks x 40 x 20% =", 2*40*0.2, "per session ->", 2*40*0.2/2, "per half")
for nc in (1, 2, 8, 16):
    mdd = z*np.sqrt(2)*SD_T/np.sqrt(nc)
    print(f"  {nc:2d}/half: per-subject MDD {mdd:.1f} ms | pooled n=16 {mdd/4:.1f} | n=32 {mdd/np.sqrt(32):.1f}")
print("  sensitivity: subject x half SD (adaptation varies by subject), 8 catch/half, pooled n=16:")
for sh in (0, 2, 3, 4, 6):
    print(f"    sd_sxh={sh}: pooled MDD {z*np.sqrt(2*(sh**2 + SD_T**2/8))/4:.1f} ms (vs 6 ms margin)")
print("  T used in H1/Stage-1 sims = 10 trials/session vs catch proposal implying >= 80 assist step trials/session")

hdr("9 citation tagging and quoted numbers vs abstracts")
for pid, name in [(21, "Rainoldi"), (17, "Waris"), (6, "Vidovic"), (3, "Kyranou"), (1, "Lenzi"), (5, "Lobo-Prat")]:
    cites = re.findall(rf"\[P{pid}(?:, abstract only)?(?:; FC row \d+)?\]", OUT + OPN)
    print(f"  P{pid} {name}: {len(cites)} cites (A+B), untagged {sum(c == f'[P{pid}]' for c in cites)}")
print("  Hashemi/Young/Hargrove cited:", [n for n in ["Hashemi", "Young", "Hargrove"] if n in OUT])
print("  Bhat line: offline per-participant + 35%/16%:", bool(re.search(r"Bhat 2026 \[P13\] is \*\*not\*\*", OUT)) and "35% / 16%" in OUT)
print("  Lenzi NEUROExos/1-DOF claimed:", bool(re.search(r"NEUROExos|1-DOF", OUT+OPN)))
fa = flat(ABS)
for q in ["approximately 10% within the same day and 25% between days", "between-day ICC of 0.80", "ICC>.7", "ICC=.8-.92", "-33% ± 4%", "-31% ± 6%",
          "seven different performance metrics", "around 1 cm electrode shift", "less than 1 min", "sweating", "a resting time of 5 minutes may not be sufficient after a contraction at 50% or 70% MVC",
          "fatigue-related increase in EMG root-mean-squared", "learning effect", "discrete position-tracking task", "adapt almost instantaneously",
          "35% and 16% of the models had an R2 > 0.5 and >0.7", "without requiring any retraining or recalibration", "92%", "75%"]:
    print(f"    abstract contains '{q[:60]}': {q in fa}")
print("  MyoPro '18 analysed' matches REV2 row 29:", "18 analysed" in open('/workspace/n1n7_precedents/REV2_corrections.md').read() and "18 analysed" in OUT)

hdr("10 block order: does counterbalancing separate the terms? (design-matrix rank) [r1 row 18]")
lat = [("T", "A", "R"), ("A", "R", "T"), ("R", "T", "A")]
rows = []
for s in range(16):
    for d in range(5):
        order = list(lat[(s+d) % 3]) + ["F", "S", "X"]   # F fresh-ref, S sweat, X fatigue: fixed positions 3-5
        for pos, blk in enumerate(order): rows.append((blk, pos))
blks = ["T", "A", "R", "F", "S", "X"]
D_blk = np.array([[1.0*(b == k) for k in blks] for b, _ in rows])
pos = np.array([p for _, p in rows], float)
D_poscat = np.array([[1.0*(p == k) for k in range(1, 6)] for _, p in rows])
X1 = np.column_stack([D_blk, pos]); X2 = np.column_stack([D_blk, D_poscat])
print(f"  blocks(6)+linear time: rank {np.linalg.matrix_rank(X1)}/{X1.shape[1]} | blocks(6)+categorical position: rank {np.linalg.matrix_rank(X2)}/{X2.shape[1]}")
core = np.isin([b for b, _ in rows], ["T", "A", "R"])
r0 = np.column_stack([D_blk[:, :3], pos])[core]
r0c = np.column_stack([D_blk[:, :3], D_poscat[:, :2]])[core]
print(f"  core blocks + linear time: rank {np.linalg.matrix_rank(r0)}/{r0.shape[1]} | core + categorical position: rank {np.linalg.matrix_rank(r0c)}/{r0c.shape[1]} (re-don separable from time)")
carry = {}
for s in range(3):
    o = lat[s]
    for a_, b_ in zip(o, o[1:]): carry[(a_, b_)] = carry.get((a_, b_), 0) + 1
print("  first-order carryover pairs in a cyclic 3x3 Latin square:", carry, "| all 6 ordered pairs present:", len(carry) == 6)

hdr("11 FAR / matched-FAR (A s5b, B Idea 2) [r1 row 28]")
print("  detect.py 'k=5 gave ~2/1000 baseline false alarms':", "~2/1000 baseline false alarms" in DET, "| 0.016/h -> 0.008/h at 1.5x -> 1.6x:", "0.016/h at 1.5x to 0.008/h at 1.6x" in DET)
print("  OUTLINE quotes them:", "~2/1000" in OUT and "0.016/h → 0.008/h" in OUT, "| r2 FAR unit 'false onsets per minute':", "false onsets per minute" in FO)
print("  matched-FAR target level / FAR range specified:", bool(re.search(r"matched FAR (of|at|=) ?\d|FAR range of \d|per minute ?(=|of) ?\d", FO + FP)))
print("  k swept for each detector incl. IMU (the lead reference moves with k):", "sweeping each detector's k" in FO)

hdr("12 consistency: values used in several places")
for k in ["0.700", "0.853", "0.937", "0.708", "0.935", "0.854", "0.986", "0.404", "0.801", "0.679", "0.783", "0.836", "0.668", "0.429", "9.59", "0.516", "0.938", "0.048"]:
    print(f"  '{k}': OUTLINE {FO.count(k)} | OPINION {FP.count(k)} | CHANGES {FC_.count(k)} | r2_out {R2O.count(k)}")
print("  s1a power table names Def A explicitly:", bool(re.search(r"Power and false-stop rate[^|]*Def A", FO)))

hdr("13 scope: torque/sizing/impulse/arm-model work tagged as a task")
for name, txt in [("OUTLINE", OUT), ("OPINION", OPN)]:
    hits = [l.strip()[:150] for l in txt.splitlines() if re.search(r"impulse|desk sim|arm model|sizing|torque", l, re.I) and re.search(r"can write now", l)]
    print(f"  {name} '[can write now]' lines mentioning torque/sizing/impulse: {len(hits)}")
    for h in hits: print("     ", h)
print("  Idea 1 parked:", "Idea 1: PARKED" in OPN, "| 'No desk sim is proposed':", "No desk sim is proposed" in OPN)
print("  Suguru55 licence NEEDS DECISION stated:", bool(re.search(r"Suguru55[^\n]*NEEDS DECISION", OUT)))
print("  adaptive-baseline claim tagged UNVERIFIED in B:", bool(re.search(r"takes most of[^\n]*UNVERIFIED", OPN)))
print("  EMD 'tens of ms' tagged UNVERIFIED:", bool(re.search(r"tens of ms \[UNVERIFIED\]", OPN)))
print("  '12-SD' occurrences:", [FO[m.start()-50:m.end()+20] for m in re.finditer("12-SD", FO)], [FP[m.start()-50:m.end()+20] for m in re.finditer("12-SD", FP)])

hdr("14 author script rerun in scratch copy (scratch_author/), byte diff vs results/r2_out.txt")
import subprocess, shutil, os
sd = "/workspace/fc_check/n1n7_outline_r2/scratch_author"; os.makedirs(sd, exist_ok=True)
shutil.copy(f"{ROOT}/scripts/r2_check.py", sd)
res = subprocess.run(["/workspace/venvs/py312/bin/python", "-I", "r2_check.py"], cwd=sd, capture_output=True, text=True)
open(f"{sd}/r2_out_rerun.txt", "w").write(res.stdout)
print("  exit", res.returncode, "| identical to author's r2_out.txt:", res.stdout == R2O)
print("  author vs FC (independent seeds/analytic): Stage-1 n16 0.700 vs 0.705/MC above; n24 0.853 vs 0.859; n32 0.937 vs 0.936; H1-S 0.708/0.935 vs 0.705/0.936; H1-P 0.854/0.986 vs 0.849/0.987")

```
