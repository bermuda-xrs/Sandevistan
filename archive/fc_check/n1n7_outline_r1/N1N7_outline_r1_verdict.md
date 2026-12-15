# N1/N7 outline (A) + opinion (B): fact check, round 1 of 3

- **Checked:** A = `/workspace/claude_sessions/20_n1n7-outline/A_outline/OUTLINE.md` (round-2 revision, 19 029 B, with CORRECTIONS.md, TASK.md, DONE.txt; OUTLINE_r1.md only for the Round-2 claims). B = `B_opinion/OPINION.md` (part 1, unchanged) and `B_opinion/COMPARISON.md` (part 2).
- **Author:** Claude Code Opus 5.5 medium, session 20, via Engineer Bot. **Checker:** Fact Checker Bot. **Date:** 2026-12-10 (KST).
- **Sources:** `/workspace/n1n7_precedents/` (pubmed_abstracts.txt P1–P21, README Rev B, REV2_corrections.md), `/workspace/exo-failures.md`, `/workspace/claude_sessions/COMMON_RULES.md`, project code `/workspace/main_ref/src/emg_onset_lead` (read-only), row-12 fixed-seed sim doc `/workspace/sv-followups/docs/row12_power_sim.md`, Crossref and Zenodo API metadata (no files downloaded).
- **Script:** `fc_outline_check.py` → `fc_out.txt` (numpy/scipy/statsmodels/pint; SYNTHETIC wherever simulated; seeds via SeedSequence.spawn). The author included no scripts, so there was nothing to diff. The project gate (`LeadStats.summarize`) was imported read-only.

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value / fix |
|---|---|---|---|---|---|---|
| 1 | A §1 | ≥5 sessions over ≥2 weeks; example days 1,3,5,8,15 (+22) | **VERIFIED** | — | fc_out §1: span 14 d (≥14), 5 sessions; with day 22 span 21 d = 3 wk (matches §8 '2–3 weeks') | — |
| 2 | A §1 | Unequal gaps 'of 1, 2, 3 and 7 days' from days 1,3,5,8,15 | **WRONG** | minor | fc_out §1: consecutive gaps 2,2,3,7; no 1-day gap | Gaps 2, 2, 3, 7 (+7 with day 22); from session 1: 2, 4, 7, 14 |
| 3 | A §1/§5b/§5d | Akataki 1999 [P12]: 8 sessions/3 wk, 2-day rests; CV ~10% within vs ~25% between days; between-day ICC ~0.80 | **VERIFIED** | — | P12 abstract (PMID 10228883); 8×3-day spacing = 21 d. Note: an MMG-vs-EMG study of isometric amplitude, not onset timing; project design ICC for lead = 8²/(8²+6²) = 0.64 | — |
| 4 | A §1/§2/§3 | Vidovic 2016 [P6, abstract only]: 5 days offline / 3 days online; <1 min calibration kept accuracy; sweating named as covariate-shift cause; drift-masking stated as own inference | **VERIFIED** | — | P6 abstract (PMID 26513794): >92% with adaptation vs 75% without | — |
| 5 | A §1/§5b | Waris 2018 [P17, abstract only]: 7 days; between-day hand-motion classification error grows with Δdays | **VERIFIED** | — | P17 abstract (PMID 29689443). Unequal-gap design is the outline's own; Waris used all pairs of 7 consecutive days | — |
| 6 | A §1/§3 | Russell 2024 [P9]: day-to-day fatigue variability; fatigue-related RMS increase; learning effect at 1 week | **VERIFIED** | — | P9 abstract (PMID 39213917). Shoulder muscles, overhead drilling; abstract says 'potential' kinematic learning effect | — |
| 7 | A §1 | Rainoldi 1999 [P21, abstract only]: 5 min rest may not suffice after 50–70% MVC; MNF/CV decrement repeatability | **VERIFIED** | — | P21 abstract (PMID 10098711) | — |
| 8 | A §1 | Guilhem 2013 [P10]: eccentric elbow-flexor exercise cuts max isometric torque ~−31% to −33% and EMG over following days | **VERIFIED** | — | P10 abstract: −33±4% CONT, −31±6% CRYO; EMG decrease days 1–3 | — |
| 9 | A §0 | Bhat 2026 [P13] as precedent for proportional-EMG elbow assist 'without heavy calibration' | **MISLEADING** | minor | P13 abstract: per-participant trained neural-net torque regression, offline only; 35% / 16% of models R² > 0.5 / > 0.7 | Per-user trained, offline regression; not evidence of low-calibration assist |
| 10 | A §0/§5d | Lenzi 2012 [P1, abstract only]: near-instant adaptation, effort down, accuracy kept; no NEUROExos/1-DOF claim | **VERIFIED** | — | P1 abstract (PMID 22588573), 10 healthy subjects | — |
| 11 | A §0/§4/§5d | Lobo-Prat 2016 [P5, abstract only]: discrete position-tracking, user ratings | **VERIFIED** | — | P5 abstract: 3 adults with DMD; EMG rated less fatiguing | — |
| 12 | A §2/§5d | Hwang 2017 [P2]: donning/doffing still hurt online control; ~1 cm shift not well associated with loss; 7 metrics | **VERIFIED** | — | P2 abstract (PMID 29095846) | — |
| 13 | A §2 | Kyranou 2018 [P3, abstract only] (displacement, fatigue as drift causes); Qiu 2025 [P8] inter-day placement, flagged as analogy | **VERIFIED** | — | P3, P8 abstracts | — |
| 14 | A §2/§8 | SENIAM / Hermens 2000 tagged [NEW, UNVERIFIED]; Ag/AgCl, 20 mm IED, parallel orientation marked UNVERIFIED | **VERIFIED** | — | Correct handling. Crossref: Hermens, Freriks, Disselhorst-Klug, J Electromyogr Kinesiol 2000;10 (doi 10.1016/S1050-6411(00)00027-4). Specifics still unread | — |
| 15 | A §2/§4 | Corrected precedents: Sommer EMBC 2018 claim UNVERIFIED and not relied on; MyoPro excluded (no self-donning, no EMG); 'Lotti 2020' = Missiroli 2020, lifting, not reach | **VERIFIED** | — | Crossref: 10.1109/EMBC.2018.8512512 = Sommer, Barreira, Noriega, 'Elbow Joint Angle Estimation…AR Models'; 10.3389/frobt.2020.595844 = Missiroli, Lotti, Xiloyannis 2020. fc_out §9 | — |
| 16 | A header/§5 | Abstract-only tags at every Rainoldi/Waris/Vidovic/Kyranou/Lenzi/Lobo-Prat cite; Hashemi/Young/Hargrove/Croskery not cited | **VERIFIED** | — | fc_out §9: 18/18 cites tagged; 0 untagged. (Sommer abstract-only also respected: tagged UNVERIFIED) | — |
| 17 | A §2 | Calibration rule: '1.0 s / 12-SD baseline re-estimated at every don; no other per-session calibration' | **MISLEADING** | minor | main_ref detect.py: baseline_s = 1.0 s is a per-TRIAL window; 12 = rest_ratio (rest-validity check); onset threshold is k = 6 SD (EMG) / 5 SD (IMU) | Baseline is re-estimated every trial; 12-SD is a rest check, not the threshold |
| 18 | A §3 | block × session terms separate fatigue from learning | **MISLEADING** | minor | §1 fixes order (fatigue always last; re-don after assist): fatigue and re-don are confounded with time-in-session and prior blocks | Needs order counterbalancing or a time/trial covariate; the interaction alone can't separate them |
| 19 | A §4 | Bellumori 2011 [P11]: ICC > 0.7 at > 50 pulses, 0.8–0.92 at 100–125; flagged as analogy | **VERIFIED** | — | P11 abstract (PMID 21656219) | — |
| 20 | A §4 | Task: step targets after a random hold (reaction-time onsets) is the measurement condition | **MISLEADING** | major | Fixed-seed row-12 sim (sv-followups/docs/row12_power_sim.md): power at 74.67 ms is 0.836 at 10 ms rise vs 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms. Sharp RT bursts are the detector's best case; no slow or self-paced onset condition | Add a slow-onset or self-paced condition, or state that the lead is a best case |
| 21 | A §5a | Onset lead 'with live causal filters…30 ms hold' with no onset timestamp defined (back-dated crossing vs hold-confirmed) | **UNVERIFIABLE** | major | fc_out §4: the outline defines no timestamp and no filter delay. Existing code: back-dated onset_s; proportional gate 68.67 = 18.67 + 50 ms (t_win/2), hold 'outside the latency budget'. If hold-confirmed: at true lead 74.67, usable = 44.67 ms (−30 hold) or 16.43 ms (−30 hold − 28.24 ms 8 Hz envelope group delay); clearing 68.67 then needs a true lead of 98.67 / 126.91 ms | Define the timestamp; if hold-confirmed, the gate is 68.67 + confirmation delay (latency.py triggered mode) |
| 22 | A §5a | Replay of logged raw streams reproduces live onsets sample for sample | **VERIFIED** | — | detect.py: causal sosfilt with carried state; 'results never depend on the chunking'. Design-level only, with no data | — |
| 23 | A §5a/§5c/§7 | Failures-log items: IMU bias −49 to +271 ms; seed-list bug and SeedSequence.spawn; ±11 ms traceability; gate-boundary false-pass check | **VERIFIED** | — | exo-failures.md lines 12–15, 53, 60 | — |
| 24 | A §5c H1 | 'Every session (≥5) passes the 68.67 ms gate with the existing method' | **UNSAFE/INFEASIBLE** | major | fc_out §3c: main_ref LeadStats.summarize at lead ~120 ms returns passed = False for 16×1 and 16×5 inputs (protected PLANNED_SHAPE 16×3; only 16×3 passes). On the per-session bound only, at true lead 74.67 ms with SDs 8/6/10: P(all 5 pass) = 0.40 at n = 16, T = 10 (MC, shared subject effects; 0.17 under independence); 0.81 at n = 32. Sweep range 0.16–0.94 (§3b) | H1 cannot pass as coded; needs a defined per-session or pooled test and a power target |
| 25 | A §5c H2 | 90% CI of the slope against Δdays inside ±E (E in ms) | **WRONG** | major | Units: slope is ms/day and E is ms. fc_out §6: as written, the slope check passes 100% even at a true drift of 0.5 ms/day (7 ms over 14 d > E = 6) | Bound slope × span (or E per day). Then P(H2) at zero drift = 0.12 (n = 16), 0.79 (n = 32) |
| 26 | A §5c H2 | Session-vs-session-1 change 90% CI inside ±E (TOST logic) | **UNVERIFIABLE** | minor | The 90%-CI-in-±E = TOST α 0.05 logic is correct. Per-subject vs population is not stated: per-subject change SD 9.59 ms, so P(\|Δ\| < 6) = 0.47 per session. Population: P(all 4 inside) = 0.13 at n = 16, 0.79 at n = 32 (zero drift) | State the level; size n for H2 |
| 27 | A §5b | Mixed model lead ~ condition×block + (1\|subj) + (1\|subj:session) + (1\|subj:session:don) gives between-day/don/within variance and ICC | **UNVERIFIABLE** | minor | Nesting is right. One synthetic fit (16×5×3×10) did not converge; don SD 1.85 vs design 3; subj 10.0 vs 8. The don component is weakly identified with 3 dons per session. The §7 sim is planned, not done | — |
| 28 | A §5 | No false-alarm rate for either detector (only the 10% miss cap) | **MISLEADING** | major | OUTLINE has no FAR metric (COMPARISON pt 2 correct). detect.py notes k trades false onsets vs detection; a lead can come from threshold settings | Add a per-detector FAR, or a lead at matched FAR |
| 29 | A §6 | Zenodo 11209324: 17 subj, elbow EMG + angle + torque tracking, CC BY-SA 4.0 (NEEDS DECISION); 7946782: 10 subj, EMG + elbow angle, CC BY 4.0 (FIT); no downloads | **VERIFIED** | — | Zenodo API metadata (no files fetched): 11209324 cc-by-sa-4.0, 17 participants, single/multi-joint tracking, torque; 7946782 cc-by-4.0, 10 subjects, Shimmer3 sEMG + IMU angle. 'biceps/triceps' and 'single-session only' are not confirmed in the description | — |
| 30 | A §6 | Suguru55 repo (Apache-2.0) and Mendeley kg8zc294sh listed as sources looked at | **MISLEADING** | minor | Suguru55 licence status (NEEDS DECISION) is not stated. Nothing is drawn from it and no download | Add 'licence NEEDS DECISION' |
| 31 | A scope | Offline only: no testing, downloads, sizing; ethics gate before any participant; protected values unchanged | **VERIFIED** | — | Every human step is tagged [needs device / ethics / dataset]; no step is presented as happening now. Protected list matches COMMON_RULES. Minor omission: no device-safety prerequisite (B9 / 10 N·m cap) before the assist blocks | — |
| 32 | B §1 | Causal low-pass envelope 'at a few Hz' adds delay of the same order as the lead | **MISLEADING** | minor | fc_out §4: 8 Hz 2nd-order Butterworth = 28.2 ms (0.41× of 68.67). But the project's EMG onset is back-dated by RampOnset (detect.py), so the delay hits trigger/confirm time, not the measured onset_s | True for the trigger time; not for the back-dated onset |
| 33 | B §1 | EMD / EMG-to-motion lead 'tens of ms' [UNVERIFIED] | **UNVERIFIABLE** | minor | Tagged by the author; no source given; not verified here | — |
| 34 | B §1 | Log figures: +10.41 ms at 10 ms rise, −10.75 ms at SNR 3; ML-ramp failed all exponential cells; IMU bias −49 to +271; B9 10°; ~40 N·m/s rejected; gyro = velocity | **VERIFIED** | — | exo-failures.md lines 7, 29–32, 53, 60; detect.py ImuParams mode = 'velocity' | — |
| 35 | B §1 | Benefit capped at ramp × lead: 30 ms × 20 N·m/s ≈ 0.6 N·m | **MISLEADING** | major | Arithmetic 0.600 N·m (pint) is right. 20 N·m/s is unsourced in B (not in exo-failures.md, B's only allowed source). The project's 20 N·m/s is the e-stop/comm-loss DOWN-ramp (exo/SN5_BenchC_rules_RevU.md), not an assist up-ramp limit. 30 ms is not the project lead (68.67 ms → 1.373 N·m; 74.67 → 1.493) | Unsourced assumption; label it ASSUMPTION |
| 36 | B Idea 1 + COMPARISON table | Impulse-gained desk sim on the B9 drive/arm model, tagged [can write now] | **UNSAFE/INFEASIBLE** | major | Torque/arm-model work is outside Charlie's limits (no torque or sizing rounds). Scope drift | Park it as a question for Charlie; not a task |
| 37 | B §2 / COMPARISON | An adaptive baseline + k·SD re-estimated at don 'takes most of' the cross-day drift out | **UNVERIFIABLE** | major | No source and not tagged [UNVERIFIED]. Counter-evidence: detector bias moves with rise time and SNR (+10.41 / −10.75 ms, log line 53), which renormalising the baseline does not remove. COMPARISON uses it to say the outline over-weights #2 | Label it UNVERIFIED; it can't justify de-scoping drift |
| 38 | B §3 | Users lower agonist drive when assisted [UNVERIFIED; lower-limb recollection] | **VERIFIED** | — | Supported for an upper-limb elbow exo by Lenzi 2012 [P1, abstract only]: effort reduced under proportional EMG assist | — |
| 39 | B Idea 2 | A paired EMG−IMU trigger difference at matched FAR needs no ground-truth onset (product question, not physiology) | **VERIFIED** | — | Logic holds; its equal-cost assumption is stated | — |
| 40 | B Idea 3 / COMPARISON | Catch trials (10–20%) measure adaptation 'cleanly'; EMG-only-arms-trigger conflicts with proportional mode | **MISLEADING** | major | fc_out §8: at 10 step trials per block that is 1–2 catch trials; early-vs-late MDD is 28–40 ms per subject and 7–10 ms pooled at n = 16 (≥ the 6 ms margin). Omitted: a triggered architecture raises the gate to 68.67 + confirmation delay (latency.py), with confirmation delay ≥ the 30 ms hold | Needs ≥ 20–40 step trials per block or pooling; state the gate increase |
| 41 | COMPARISON | The outline lacks a FAR metric, a lead timestamp definition, a design for assist-induced shift; cross-user = subject RE only | **VERIFIED** | — | Checked against the OUTLINE text (fc_out §4: no timestamp defined) | — |
| 42 | COMPARISON | '§2 re-estimates the 1.0 s / 12-SD baseline at every don; that is exactly the adaptive threshold' | **MISLEADING** | minor | detect.py: 12 = rest_ratio; the threshold is k = 6 (EMG); the baseline is per trial | — |
| 43 | COMPARISON | Single-session go/no-go first: if session 1 fails H1, sessions 2–5 add nothing | **MISLEADING** | minor | Logic holds under H1's 'all sessions' rule. But per-session power at true lead 74.67 is 0.70 (n = 16, T = 10; fc_out §3), so a one-session go/no-go wrongly stops ~30% of the time. No power or false-stop rate is given | Size the go/no-go (n, T, false-stop rate) |

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

Counts: 23 VERIFIED, 2 WRONG, 11 MISLEADING, 5 UNVERIFIABLE, 2 UNSAFE/INFEASIBLE; 0 critical, 9 major, 11 minor. No critical WRONG or UNSAFE item, so this is not a FAIL. A's handling of the corrected precedents is clean: all 18 abstract-only cites are tagged, and Sommer, MyoPro and Missiroli are used correctly. The major items sit in A's definition of "holding" (H1/H2), the undefined lead timestamp, and B's unsourced torque-ramp reasoning and torque-scope drift. They must be fixed before this outline can serve as a gate-ready plan.

## Top 3 problems
1. **H1 can't pass as written (row 24, major).** "Every session passes with the existing method" fails on shape: the project gate requires the protected 16×3 PLANNED_SHAPE, and it returns passed = False for 16×1 and 16×5 inputs even at a ~120 ms lead. On a per-session bound at a true lead of 74.67 ms (6 ms margin, SDs 8/6/10), P(all 5 sessions pass) is 0.40 at n = 16 and 0.81 at n = 32. The sweep across SD and margin assumptions spans 0.16–0.94, which flips the conclusion.
2. **The lead timestamp is undefined (row 21, major).** The outline doesn't say whether the lead uses the back-dated onset (what the code gates on in proportional mode) or the hold-confirmed time. If it's hold-confirmed, a 74.67 ms true lead leaves 44.67 ms after the 30 ms hold, or 16.43 ms after also subtracting the 28.24 ms envelope delay. Clearing 68.67 ms would then need a true lead of 98.67 or 126.91 ms. B's Idea 3 (a triggered architecture) makes this binding: latency.py adds the confirmation delay to the gate, and neither document says so.
3. **H2's slope bound has the wrong units, and H2 is underpowered (rows 25–26, major/minor).** The slope is in ms/day and E is in ms. As written, a 0.5 ms/day drift (7 ms over 14 d) passes 100% of the time. Even fixed, H2 at zero drift passes 0.12 at n = 16 and 0.79 at n = 32.

Also major: B's "30 ms × 20 N·m/s" uses the project's e-stop down-ramp as an assist limit, with no source given (row 35). B's Idea 1 and COMPARISON's impulse desk sim are torque work and scope drift (row 36). The claim that "baseline re-estimation removes most drift" has no source (row 37). A has no false-alarm metric (row 28) and measures only reaction-time onsets, the detector's best case (row 20). Catch trials at 10–20% are too few to measure adaptation at 10 trials per block (row 40).

## Steering inputs checked (Critique Panel's numbers; not A/B claims)
- **p^5 arithmetic is right:** 0.9 → 0.5905, 0.8 → 0.3277, 0.65 → 0.1160, 0.47 → 0.0229 (CP: 0.59/0.33/0.12/0.02).
- **Independence overstates the penalty.** Sessions share subject effects. At n = 16, T = 10: 0.17 assuming independence vs 0.40 by Monte Carlo with shared subject effects.
- **The p values come from a different level.** They are 16×3×10 study-level powers, not per-session. 0.65/0.47 are from PR #4 r3 (40 studies per cell, before the seed fix). The fixed-seed values are 0.836 at 10 ms and 0.668 at 20 ms rise.
- **74.67 / 68.67 match the project gate** (68.67 + 6 ms margin) and the row-12 sim. The outline cites neither 74.67 nor any power source. Trials per block are "to be fixed by simulation" (§4/§7), so it doesn't say which source it uses.
- **Known project facts** (S18 1.39x n = 6, 200/201 Hz, S6 Holm 0.091, 10 N·m cap): neither A nor B cites them, so there's no conflict.

## Drift flags (one line each)
- B Idea 1 / COMPARISON "impulse gained" desk sim on the B9 drive/arm model: torque/sizing work, outside Charlie's limits.
- None in A: it does no testing, downloads, sizing or torque work, and every human step is gated on ethics.

## Omissions
- A: no false-alarm rate; no slow or self-paced onset condition; fixed block order confounds fatigue and re-don with time; no device-safety prerequisite before the assist blocks; Suguru55 licence status missing; no sample-size target for H1/H2.
- B/COMPARISON: no statement that a triggered architecture raises the gate; no power for the single-session go/no-go; COMPARISON is otherwise a fair account of A (it concedes the encoder point).

## Appendix A: check script (`fc_outline_check.py`)
```python
#!/usr/bin/env python3
"""FC independent check, N1/N7 outline (A) + opinion (B), round 1. SYNTHETIC where simulated.
Run: .venv_fc/bin/python fc_outline_check.py > fc_out.txt
"""
import re, sys, types, warnings
import numpy as np
from scipy import stats, signal
import pint
warnings.filterwarnings("ignore")
import logging
u = pint.UnitRegistry()
ROOT = "/workspace/claude_sessions/20_n1n7-outline"
OUT = open(f"{ROOT}/A_outline/OUTLINE.md").read()
OPN = open(f"{ROOT}/B_opinion/OPINION.md").read()
CMP = open(f"{ROOT}/B_opinion/COMPARISON.md").read()
ABS = open("/workspace/n1n7_precedents/pubmed_abstracts.txt").read()
ss_root = np.random.SeedSequence(20261210)
def hdr(s): print("\n=== " + s)

hdr("1 schedule arithmetic (OUTLINE s1)")
days = np.array([1, 3, 5, 8, 15]); days6 = np.append(days, 22)
gaps = np.diff(days)
print("days", days.tolist(), "span", days[-1]-days[0], "d; >=14:", days[-1]-days[0] >= 14)
print("consecutive gaps", gaps.tolist(), "set", sorted(set(gaps.tolist())), "| outline claims gaps {1,2,3,7}")
print("claimed gaps match:", sorted(set(gaps.tolist())) == [1, 2, 3, 7])
print("gaps from session1", (days[1:]-days[0]).tolist(), "| with day22 span", days6[-1]-days6[0], "d =", (days6[-1]-days6[0])/7, "wk")
print("Akataki: 8 sessions, 2 rest days between -> spacing 3 d, span", 7*3, "d =", 21/7, "wk (if 2-day spacing: span", 14, "d)")

hdr("2 Critique Panel p^n (independence) and sources of p")
for p, cp in [(0.9, .59), (0.8, .33), (0.65, .12), (0.47, .02)]:
    print(f"p={p}: p^5={p**5:.4f} (CP {cp}) round2 match={round(p**5, 2) == cp}")
print("p=0.65/0.47 source: fc_check/pr4/REPORT_pr4_r3.md (40 studies/cell, pre seed-fix); fixed-seed row-12 (sv-followups/docs/row12_power_sim.md): 0.836 @10ms, 0.668 @20ms rise, 16x3x10 STUDY-level")
print("outline mentions 74.67:", "74.67" in OUT, "| mentions 0.65/0.47/0.836/0.668:", any(x in OUT for x in ["0.65", "0.47", "0.836", "0.668"]))
print("outline states trials/block 'to be fixed by simulation' (s4/s7):", "to be fixed by simulation" in OUT)

hdr("3 H1 per-session pass and P(all sessions pass), shared subject effects (MC) vs independence")
# design SDs from project generator (stats.py docstring): subject 8, session 6, trial 10 ms; gate 68.67; margin 6
GATE = 68.67; SD_S, SD_SE, SD_T = 8.0, 6.0, 10.0
def per_session_power_analytic(n, T, margin, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, a=0.05):
    sig = np.sqrt(sdS**2 + sdSe**2 + sdT**2/T); df = n-1
    return stats.nct.sf(stats.t.ppf(1-a, df), df, margin/(sig/np.sqrt(n)))
def mc_all_pass(n, T, margin, K=5, nstud=4000, sdS=SD_S, sdSe=SD_SE, sdT=SD_T, seed=None):
    rng = np.random.default_rng(seed)
    subj = rng.normal(0, sdS, (nstud, n, 1))
    sess = rng.normal(0, sdSe, (nstud, n, K))
    trial_mean = rng.normal(0, sdT/np.sqrt(T), (nstud, n, K))
    x = GATE + margin + subj + sess + trial_mean          # session mean per subject
    m = x.mean(1); s = x.std(1, ddof=1)
    lb = m - stats.t.ppf(0.95, n-1)*s/np.sqrt(n)
    ok = lb > GATE
    return ok.mean(), ok.all(1).mean()
seeds = ss_root.spawn(64); si = 0
rows = []
for n in [8, 16, 24, 32]:
    for T in [10, 20]:
        pa = per_session_power_analytic(n, T, 6.0)
        p1, pall = mc_all_pass(n, T, 6.0, seed=seeds[si]); si += 1
        rows.append((n, T, pa, p1, p1**5, pall))
        print(f"n={n:2d} T={T}: per-session power analytic {pa:.3f} MC {p1:.3f} | indep p^5 {p1**5:.3f} | MC P(all 5 pass) {pall:.3f}")
_, fp_all = mc_all_pass(16, 10, 0.0, seed=seeds[si]); si += 1
p1f, _ = mc_all_pass(16, 10, 0.0, seed=seeds[si]); si += 1
print(f"boundary (true lead 68.67) n=16,T=10: per-session false pass {p1f:.3f}, P(all 5 false-pass) {fp_all:.4f}")

hdr("3b sensitivity sweep, n=16, T=10, K=5 (P all pass)")
for sdS in [4, 8, 12]:
    for sdSe in [3, 6, 9]:
        line = []
        for mg in [3, 6, 9]:
            _, pall = mc_all_pass(16, 10, mg, nstud=2000, sdS=sdS, sdSe=sdSe, seed=seeds[si]); si += 1
            line.append(f"m{mg}:{pall:.2f}")
        print(f"subjSD {sdS} sessSD {sdSe}: " + " ".join(line))

hdr("3c existing gate method (main_ref LeadStats.summarize) on per-session and 5-session inputs")
sys.path.insert(0, "/workspace/main_ref/src")
try:
    from emg_onset_lead.stats import LeadStats, PLANNED_SHAPE
    def mk(nsub, nsess, lead=120.0):
        R = []
        for i in range(nsub):
            for j in range(nsess):
                for t in range(10):
                    R.append(types.SimpleNamespace(subject_id=f"s{i}", session_id=f"d{j}", lead_ms=lead+i*0.3+j*0.1+t*0.05,
                                                   true_lead_ms=lead, emg_confirmation_delay_ms=np.nan))
        return R
    for nsub, nsess in [(16, 1), (16, 3), (16, 5)]:
        r = LeadStats.summarize(mk(nsub, nsess), n_boot=50)
        print(f"PLANNED_SHAPE {PLANNED_SHAPE}; input {nsub}x{nsess} lead~120 ms: pooled pass={r['study'].get('actual')} keys", 
              "| overall passed=", r.get("passed", r.get("pass")), "| matches_planned_shape=", r["study"]["matches_planned_shape"])
except Exception as e:
    print("existing gate import/run failed:", repr(e))

hdr("4 onset timestamp: hold-confirmed usable lead (OUTLINE gives only the 30 ms hold; filter delays from main_ref detect.py)")
def gd_ms(order, fc, fs, f=(0.5, 2, 5)):
    b, a = signal.butter(order, fc, fs=fs)
    w, gd = signal.group_delay((b, a), w=list(f), fs=fs)
    return {fi: round(g/fs*1000, 2) for fi, g in zip(f, gd)}
env = gd_ms(2, 8.0, 2000.0); imu = gd_ms(2, 10.0, 150.0)
print("EMG 8 Hz 2nd-order Butterworth envelope group delay ms @0.5/2/5 Hz:", env)
print("IMU 10 Hz 2nd-order smoothing @150 Hz group delay ms:", imu)
bp = signal.butter(2, [20, 450], btype="band", fs=2000.0)
print("EMG 20-450 Hz band-pass group delay ms @100 Hz:", round(signal.group_delay(bp, w=[100.0], fs=2000.0)[1][0]/2000*1000, 2))
hold = 30.0; d_env = env[0.5]
for L in [74.67, 68.67 + 30.0, 68.67 + 30.0 + d_env]:
    print(f"true lead {L:.2f}: usable if hold-confirmed = L-30 = {L-hold:.2f}; L-30-env_delay({d_env}) = {L-hold-d_env:.2f}; vs gate 68.67 -> short by {68.67-(L-hold-d_env):.2f}")
print("lead needed for hold-confirmed >= 68.67: 68.67+30 =", 68.67+30, "; +env delay =", round(68.67+30+d_env, 2))
print("latency.py: proportional mode required=68.67 (ignores confirmation delay); triggered: 68.67 + measured confirmation delay")
print("outline defines onset timestamp (back-dated / trigger_s / hold-confirmed / confirmation delay):", bool(re.search(r"back-dat|trigger_s|hold-confirm|confirmation delay|onset_s", OUT, re.I)))
print("outline numeric filter delay stated:", bool(re.search(r"group delay|filter delay|\d+(\.\d+)? ?ms (of )?delay", OUT, re.I)))
print("COMPARISON raises timestamp question:", "back-dated threshold crossing" in CMP)

hdr("5 opinion torque arithmetic (pint)")
ramp = 20*u.newton*u.meter/u.second
for dt in [30, 68.67, 74.67]:
    print(f"{dt} ms x 20 N*m/s = {(ramp*dt*u.ms).to(u.newton*u.meter):.3f~P}")
print("as fraction of 10 N*m cap (30 ms):", ((ramp*30*u.ms)/(10*u.newton*u.meter)).to("").m)
print("'20 N' in OPINION:", "20 N" in OPN, "| source: exo/SN5_BenchC_rules_RevU.md = e-stop/comm-loss DOWN-ramp, not an onset up-ramp")

hdr("6 H2 equivalence (TOST via 90% CI) under ZERO true drift, design SDs, E=6 ms")
def h2(n, T, E=6.0, K=5, nstud=3000, drift=0.0, seed=None, sdS=SD_S, sdSe=SD_SE):
    rng = np.random.default_rng(seed)
    x = (rng.normal(0, sdS, (nstud, n, 1)) + rng.normal(0, sdSe, (nstud, n, K))
         + rng.normal(0, SD_T/np.sqrt(T), (nstud, n, K)) + drift*(days[:K]-1))
    d = x[:, :, 1:] - x[:, :, :1]
    m = d.mean(1); s = d.std(1, ddof=1); hw = stats.t.ppf(0.95, n-1)*s/np.sqrt(n)
    ok_changes = ((m-hw) > -E) & ((m+hw) < E)
    # per-subject slope vs days, then population mean slope CI
    tt = days[:K]-days[0]; tc = tt-tt.mean()
    sl = (x*tc).sum(2)/(tc**2).sum(); ms_ = sl.mean(1); ss_ = sl.std(1, ddof=1); hws = stats.t.ppf(0.95, n-1)*ss_/np.sqrt(n)
    ok_slope_ms = ((ms_-hws) > -E) & ((ms_+hws) < E)          # slope (ms/day) vs E in ms -- unit mismatch as written
    span = tt[-1]
    ok_slope_span = ((ms_-hws)*span > -E) & ((ms_+hws)*span < E)  # slope x span vs E
    return ok_changes.all(1).mean(), ok_slope_ms.mean(), ok_slope_span.mean(), (ok_changes.all(1) & ok_slope_span).mean()
for n in [8, 16, 24, 32]:
    a, b, c, dd = h2(n, 10, seed=seeds[si]); si += 1
    print(f"n={n}: P(all 4 changes in +-6) {a:.3f} | P(slope CI in +-6 'ms' as written) {b:.3f} | P(slope*14d in +-6) {c:.3f} | P(H2 both) {dd:.3f}")
a, b, c, dd = h2(16, 10, drift=0.5, seed=seeds[si]); si += 1
print(f"true drift 0.5 ms/day (7 ms over 14 d > E), n=16: slope check as written passes {b:.3f}; slope*span {c:.3f}; changes {a:.3f}")
sdiff = np.sqrt(2*(SD_SE**2 + SD_T**2/10))
print(f"per-subject session change SD = {sdiff:.2f} ms; P(|change|<6) per subject per session = {2*stats.norm.cdf(6/sdiff)-1:.3f}; P(all 4, one subject, indep approx) = {(2*stats.norm.cdf(6/sdiff)-1)**4:.3f}")
print("design ICC across sessions = 8^2/(8^2+6^2) =", 64/100, "| Akataki between-day ICC ~0.80 is EMG AMPLITUDE (isometric), not onset lead")

hdr("7 mixed model recovery (statsmodels MixedLM), one synthetic dataset 16 subj x 5 sess x 3 dons x 10 trials")
import pandas as pd, statsmodels.formula.api as smf
rng = np.random.default_rng(seeds[si]); si += 1
rows = []
for i in range(16):
    a_i = rng.normal(0, 8)
    for j in range(5):
        b_ij = rng.normal(0, 6)
        for k in range(3):
            c = rng.normal(0, 3)
            for t in range(10):
                rows.append((f"s{i}", f"s{i}d{j}", f"s{i}d{j}k{k}", j, 74.67+a_i+b_ij+c+rng.normal(0, 10)))
df = pd.DataFrame(rows, columns=["subj", "sess", "don", "j", "lead"])
import warnings as _w
_w.simplefilter("ignore")
md = smf.mixedlm("lead ~ 1", df, groups="subj", re_formula="1",
                 vc_formula={"sess": "0 + C(sess)", "don": "0 + C(don)"}).fit(reml=True)
print("converged:", md.converged)
print("design SD subj/sess/don/resid = 8/6/3/10; fitted:", "subj", round(float(np.sqrt(md.cov_re.iloc[0, 0])), 2),
      "| vc", dict(zip(md.model.exog_vc.names, np.round(np.sqrt(md.vcomp), 2))), "| resid", round(float(np.sqrt(md.scale)), 2))

hdr("8 catch trials (OPINION idea 3 / COMPARISON): 10-20% of step trials")
for T in [10, 20, 40]:
    for f in [0.10, 0.20]:
        nc = T*f; se = 10/np.sqrt(nc)
        mdd = (stats.norm.ppf(0.975)+stats.norm.ppf(0.8))*np.sqrt(2)*se
        print(f"T={T} step trials/block, {int(f*100)}% catch -> {nc:.0f} catch trials; per-subject early-vs-late MDD (80%/a.05) {mdd:.1f} ms; pooled n=16 {mdd/4:.1f} ms")

hdr("9 citation tagging and quoted numbers vs abstracts")
for pid, name in [(21, "Rainoldi"), (17, "Waris"), (6, "Vidovic"), (3, "Kyranou"), (1, "Lenzi"), (5, "Lobo-Prat")]:
    cites = re.findall(rf"\[P{pid}(?:, abstract only)?\]", OUT)
    print(f"P{pid} {name}: {len(cites)} cites, untagged {sum(c == f'[P{pid}]' for c in cites)}")
OUT_noR2 = OUT.split("## Round 2 changes")[0]
print("Hashemi/Young/Hargrove cited (excluding the Round-2 note):", [n for n in ["Hashemi", "Young", "Hargrove"] if n in OUT_noR2])
print("Missiroli line says NOT a reach precedent:", "Not a reach/tracking precedent" in OUT, "| self-donning lines:", [l.strip()[:70] for l in OUT.splitlines() if "self-donning" in l])
print("Sommer line: UNVERIFIED + not relied on:", bool(re.search(r"Sommer[^\n]*UNVERIFIED[^\n]*nothing in this plan relies", OUT)))
print("Croskery cited:", "Croskery" in OUT, "| Lenzi NEUROExos/1-DOF claimed:", bool(re.search(r"NEUROExos|1-DOF", OUT)), "| Suguru55 used:", "Suguru55" in OUT)
flat = re.sub(r"\s+", " ", ABS)
for q in ["approximately 10% within the same day and 25% between days", "between-day ICC of 0.80", "8 times over 3 weeks with a 2-day rest",
          "ICC>.7", "ICC=.8-.92", "-33% ± 4%", "-31% ± 6%", "seven different performance metrics", "around 1 cm electrode shift",
          "across 5 days", "three day online", "less than 1 min", "sweating", "seven days", "a resting time of 5 minutes may not be sufficient after a contraction at 50% or 70% MVC",
          "fatigue-related increase in EMG root-mean-squared", "learning effect", "discrete position-tracking task", "without requiring any retraining or recalibration",
          "adapt almost instantaneously", "mechanomyogram", "35% and 16% of the models had an R2 > 0.5 and >0.7"]:
    print(f"  abstract contains '{q[:60]}': {q in flat}")

```

## Appendix B: script output (`fc_out.txt`)
```

=== 1 schedule arithmetic (OUTLINE s1)
days [1, 3, 5, 8, 15] span 14 d; >=14: True
consecutive gaps [2, 2, 3, 7] set [2, 3, 7] | outline claims gaps {1,2,3,7}
claimed gaps match: False
gaps from session1 [2, 4, 7, 14] | with day22 span 21 d = 3.0 wk
Akataki: 8 sessions, 2 rest days between -> spacing 3 d, span 21 d = 3.0 wk (if 2-day spacing: span 14 d)

=== 2 Critique Panel p^n (independence) and sources of p
p=0.9: p^5=0.5905 (CP 0.59) round2 match=True
p=0.8: p^5=0.3277 (CP 0.33) round2 match=True
p=0.65: p^5=0.1160 (CP 0.12) round2 match=True
p=0.47: p^5=0.0229 (CP 0.02) round2 match=True
p=0.65/0.47 source: fc_check/pr4/REPORT_pr4_r3.md (40 studies/cell, pre seed-fix); fixed-seed row-12 (sv-followups/docs/row12_power_sim.md): 0.836 @10ms, 0.668 @20ms rise, 16x3x10 STUDY-level
outline mentions 74.67: False | mentions 0.65/0.47/0.836/0.668: False
outline states trials/block 'to be fixed by simulation' (s4/s7): True

=== 3 H1 per-session pass and P(all sessions pass), shared subject effects (MC) vs independence
n= 8 T=10: per-session power analytic 0.427 MC 0.433 | indep p^5 0.015 | MC P(all 5 pass) 0.133
n= 8 T=20: per-session power analytic 0.440 MC 0.441 | indep p^5 0.017 | MC P(all 5 pass) 0.141
n=16 T=10: per-session power analytic 0.705 MC 0.701 | indep p^5 0.170 | MC P(all 5 pass) 0.402
n=16 T=20: per-session power analytic 0.722 MC 0.729 | indep p^5 0.205 | MC P(all 5 pass) 0.431
n=24 T=10: per-session power analytic 0.859 MC 0.862 | indep p^5 0.475 | MC P(all 5 pass) 0.640
n=24 T=20: per-session power analytic 0.872 MC 0.875 | indep p^5 0.512 | MC P(all 5 pass) 0.674
n=32 T=10: per-session power analytic 0.936 MC 0.938 | indep p^5 0.726 | MC P(all 5 pass) 0.808
n=32 T=20: per-session power analytic 0.945 MC 0.945 | indep p^5 0.754 | MC P(all 5 pass) 0.835
boundary (true lead 68.67) n=16,T=10: per-session false pass 0.052, P(all 5 false-pass) 0.0010

=== 3b sensitivity sweep, n=16, T=10, K=5 (P all pass)
subjSD 4 sessSD 3: m3:0.24 m6:0.94 m9:1.00
subjSD 4 sessSD 6: m3:0.05 m6:0.63 m9:0.99
subjSD 4 sessSD 9: m3:0.01 m6:0.24 m9:0.80
subjSD 8 sessSD 3: m3:0.14 m6:0.63 m9:0.95
subjSD 8 sessSD 6: m3:0.07 m6:0.41 m9:0.84
subjSD 8 sessSD 9: m3:0.02 m6:0.18 m9:0.61
subjSD 12 sessSD 3: m3:0.12 m6:0.41 m9:0.76
subjSD 12 sessSD 6: m3:0.07 m6:0.27 m9:0.61
subjSD 12 sessSD 9: m3:0.02 m6:0.16 m9:0.45

=== 3c existing gate method (main_ref LeadStats.summarize) on per-session and 5-session inputs
PLANNED_SHAPE (16, 3); input 16x1 lead~120 ms: pooled pass={'subjects': 16, 'sessions_per_subject_max': 1} keys | overall passed= False | matches_planned_shape= False
PLANNED_SHAPE (16, 3); input 16x3 lead~120 ms: pooled pass={'subjects': 16, 'sessions_per_subject_max': 3} keys | overall passed= True | matches_planned_shape= True
PLANNED_SHAPE (16, 3); input 16x5 lead~120 ms: pooled pass={'subjects': 16, 'sessions_per_subject_max': 5} keys | overall passed= False | matches_planned_shape= False

=== 4 onset timestamp: hold-confirmed usable lead (OUTLINE gives only the 30 ms hold; filter delays from main_ref detect.py)
EMG 8 Hz 2nd-order Butterworth envelope group delay ms @0.5/2/5 Hz: {0.5: np.float64(28.24), 2: np.float64(29.78), 5: np.float64(33.95)}
IMU 10 Hz 2nd-order smoothing @150 Hz group delay ms: {0.5: np.float64(22.23), 2: np.float64(23.05), 5: np.float64(26.33)}
EMG 20-450 Hz band-pass group delay ms @100 Hz: 0.91
true lead 74.67: usable if hold-confirmed = L-30 = 44.67; L-30-env_delay(28.24) = 16.43; vs gate 68.67 -> short by 52.24
true lead 98.67: usable if hold-confirmed = L-30 = 68.67; L-30-env_delay(28.24) = 40.43; vs gate 68.67 -> short by 28.24
true lead 126.91: usable if hold-confirmed = L-30 = 96.91; L-30-env_delay(28.24) = 68.67; vs gate 68.67 -> short by 0.00
lead needed for hold-confirmed >= 68.67: 68.67+30 = 98.67 ; +env delay = 126.91
latency.py: proportional mode required=68.67 (ignores confirmation delay); triggered: 68.67 + measured confirmation delay
outline defines onset timestamp (back-dated / trigger_s / hold-confirmed / confirmation delay): False
outline numeric filter delay stated: False
COMPARISON raises timestamp question: True

=== 5 opinion torque arithmetic (pint)
30 ms x 20 N*m/s = 0.600 m⋅N
68.67 ms x 20 N*m/s = 1.373 m⋅N
74.67 ms x 20 N*m/s = 1.493 m⋅N
as fraction of 10 N*m cap (30 ms): 0.06
'20 N' in OPINION: True | source: exo/SN5_BenchC_rules_RevU.md = e-stop/comm-loss DOWN-ramp, not an onset up-ramp

=== 6 H2 equivalence (TOST via 90% CI) under ZERO true drift, design SDs, E=6 ms
n=8: P(all 4 changes in +-6) 0.002 | P(slope CI in +-6 'ms' as written) 1.000 | P(slope*14d in +-6) 0.197 | P(H2 both) 0.001
n=16: P(all 4 changes in +-6) 0.131 | P(slope CI in +-6 'ms' as written) 1.000 | P(slope*14d in +-6) 0.667 | P(H2 both) 0.123
n=24: P(all 4 changes in +-6) 0.522 | P(slope CI in +-6 'ms' as written) 1.000 | P(slope*14d in +-6) 0.901 | P(H2 both) 0.514
n=32: P(all 4 changes in +-6) 0.789 | P(slope CI in +-6 'ms' as written) 1.000 | P(slope*14d in +-6) 0.973 | P(H2 both) 0.786
true drift 0.5 ms/day (7 ms over 14 d > E), n=16: slope check as written passes 1.000; slope*span 0.022; changes 0.004
per-subject session change SD = 9.59 ms; P(|change|<6) per subject per session = 0.468; P(all 4, one subject, indep approx) = 0.048
design ICC across sessions = 8^2/(8^2+6^2) = 0.64 | Akataki between-day ICC ~0.80 is EMG AMPLITUDE (isometric), not onset lead

=== 7 mixed model recovery (statsmodels MixedLM), one synthetic dataset 16 subj x 5 sess x 3 dons x 10 trials
converged: False
design SD subj/sess/don/resid = 8/6/3/10; fitted: subj 10.03 | vc {'don': np.float64(1.85), 'sess': np.float64(6.8)} | resid 10.36

=== 8 catch trials (OPINION idea 3 / COMPARISON): 10-20% of step trials
T=10 step trials/block, 10% catch -> 1 catch trials; per-subject early-vs-late MDD (80%/a.05) 39.6 ms; pooled n=16 9.9 ms
T=10 step trials/block, 20% catch -> 2 catch trials; per-subject early-vs-late MDD (80%/a.05) 28.0 ms; pooled n=16 7.0 ms
T=20 step trials/block, 10% catch -> 2 catch trials; per-subject early-vs-late MDD (80%/a.05) 28.0 ms; pooled n=16 7.0 ms
T=20 step trials/block, 20% catch -> 4 catch trials; per-subject early-vs-late MDD (80%/a.05) 19.8 ms; pooled n=16 5.0 ms
T=40 step trials/block, 10% catch -> 4 catch trials; per-subject early-vs-late MDD (80%/a.05) 19.8 ms; pooled n=16 5.0 ms
T=40 step trials/block, 20% catch -> 8 catch trials; per-subject early-vs-late MDD (80%/a.05) 14.0 ms; pooled n=16 3.5 ms

=== 9 citation tagging and quoted numbers vs abstracts
P21 Rainoldi: 3 cites, untagged 0
P17 Waris: 3 cites, untagged 0
P6 Vidovic: 4 cites, untagged 0
P3 Kyranou: 2 cites, untagged 0
P1 Lenzi: 3 cites, untagged 0
P5 Lobo-Prat: 3 cites, untagged 0
Hashemi/Young/Hargrove cited (excluding the Round-2 note): []
Missiroli line says NOT a reach precedent: True | self-donning lines: ['- MyoPro home-use study **[NEW, UNVERIFIED]**: it has no daily self-do', '3. **MyoPro (no daily self-donning, no EMG signal analysis):** r1 did ']
Sommer line: UNVERIFIED + not relied on: True
Croskery cited: False | Lenzi NEUROExos/1-DOF claimed: False | Suguru55 used: True
  abstract contains 'approximately 10% within the same day and 25% between days': True
  abstract contains 'between-day ICC of 0.80': True
  abstract contains '8 times over 3 weeks with a 2-day rest': True
  abstract contains 'ICC>.7': True
  abstract contains 'ICC=.8-.92': True
  abstract contains '-33% ± 4%': True
  abstract contains '-31% ± 6%': True
  abstract contains 'seven different performance metrics': True
  abstract contains 'around 1 cm electrode shift': True
  abstract contains 'across 5 days': True
  abstract contains 'three day online': True
  abstract contains 'less than 1 min': True
  abstract contains 'sweating': True
  abstract contains 'seven days': True
  abstract contains 'a resting time of 5 minutes may not be sufficient after a co': True
  abstract contains 'fatigue-related increase in EMG root-mean-squared': True
  abstract contains 'learning effect': True
  abstract contains 'discrete position-tracking task': True
  abstract contains 'without requiring any retraining or recalibration': True
  abstract contains 'adapt almost instantaneously': True
  abstract contains 'mechanomyogram': True
  abstract contains '35% and 16% of the models had an R2 > 0.5 and >0.7': True

```
