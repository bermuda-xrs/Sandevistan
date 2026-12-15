# N1/N7 outline r3 (A) + opinion r3 (B): fact check, round 3 of 3 (final)

- **Checked:** A = `/workspace/claude_sessions/22_n1n7-outline-r3/OUTLINE_r3.md` (sha256 12d48652…), B = `OPINION_r3.md` (c16befc5…), `CHANGES.md` (37c9b77b…), `scripts/r3_check.py` (606e3197…) → `results/r3_out.txt` (23452f42…).
- **Author:** Claude Code session 22, via Engineer Bot. **Checker:** Fact Checker Bot. **Date:** 2026-12-10 (KST).
- **Method:** the r2 script was copied to `fc_outline_r3_check.py`, pointed at the r3 inputs, and rerun in full (sections 0–13 as in r2) with new sections 14–19: large-replicate settlement of every differing number (400 000 studies for option sims and Stage-1; 80 000 for H2; 100 000 for H1), own-seed sensitivity sweep at don SD 3, Williams/Latin rebuild, stale-text scan, scope scan, and a scratch rerun of the author's script. numpy/scipy (analytic noncentral-t + Monte Carlo), statsmodels, pint. **All simulated numbers SYNTHETIC.** FC seeds `SeedSequence(202612103).spawn`. Nothing downloaded, repo untouched, nothing posted.
- **Author's script:** run in `scratch_author/`: exit 0, output **byte-identical** to `results/r3_out.txt` (md5 a565f83d, as CHANGES states).

## Verdict table

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | A §1b | Gaps 2, 2, 3, 7 (+7); from session 1 2, 4, 7, 14 | **VERIFIED** | — | fc_out §1 | — |
| 2 | A §0 | Bhat [P13] offline per-participant NN regression, 35%/16% | **VERIFIED** | — | fc_out §9 | — |
| 3 | A §2, B §2 | Baseline per trial; 12 = rest_ratio; k = 6/5 | **VERIFIED** | — | detect.py; "12-SD" survives only in the protected-values list and B's quote of its own r1 error (fc_out §13) | — |
| 4 | A §1a | Stage-1 power, don SD 0 / 3: 0.705 / 0.675 (n16), 0.794 / 0.766 (20), 0.812 / 0.785 (21), 0.829 / 0.802 (22), 0.859 / 0.834 (24), 0.936 / 0.919 (32); false GO ≈ 0.05 | **VERIFIED** | — | fc_out §3, §14b: analytic and MC (400 000) agree to ≤ 0.002 (n=21 don 0: 0.8123; n=22 don 3: 0.8036) | — |
| 5 | A §1a, §8 item 2 | ≥ 0.8 needs ≥ 21 (don 0), ≥ 22 (don 3) | **VERIFIED** | — | fc_out §14b: n=20 0.794 → n=21 0.812 (don 0); n=21 0.785 → n=22 0.8025 (don 3). The don-3 result is a boundary case (+0.0025) and holds only under the one-don-per-session assumption: with the don effect averaged over 3 dons (SD 1.73) the answer is 21 | — |
| 6 | A §1a, B §1/pt 2 | Def B at true 74.67: Stage-1 P(GO) 0.000; Def A powers return at 104.67 / 132.91 (0.675 / 0.834 / 0.919) | **VERIFIED** | — | fc_out §3 (Def B rows), §4 (98.67, 126.91, 104.67, 132.91, 44.67, 16.43, 28.24 all reproduce) | — |
| 7 | A §1a | Sensitivity table; n = 24 falls below 0.8 at subject SD > 8.75, session SD > 6.97, don SD > 4.64 (9.25 / 7.58 with don 0) | **VERIFIED** | — | fc_out §15b: identical roots (8.75 / 6.97 / 4.64); subject 10 → n24 0.741, n for 0.8 = 29; session 9 → 0.720, 30; both → 0.645, 36 | — |
| 8 | A §1a, §8 item 2, B pt 2 | Option (i) overall P(GO) 0.678 (don 0) / 0.649 (don 3) | **VERIFIED** | — | fc_out §14, 400 000 studies: 0.6776 (SE 0.0007) / 0.6475 (SE 0.0008) | — |
| 9 | A §1a, B pt 2 | Option (ii) overall P(GO) 0.819 / 0.808, equal to the gate alone; no gate-passer stopped | **VERIFIED** | — | fc_out §14: 0.8217 / 0.8101 (analytic gate-alone 0.8225 / 0.8100); P(stop) 0.00007 / 0.00009 | — |
| 10 | A §1a | Share of gate-passing studies screened out by (i): 17.2% (don 0), 19.7% (don 3) | **VERIFIED** | — | fc_out §14: 17.5% / 20.1% of gate-passers (SE 0.0007); 14.4% / 16.3% of all studies | — |
| 11 | A §1a table + bullet, §8 item 2, B pt 2 | "FC2: 15.1%" placed in the "studies that would pass the gate but are stopped" column; the gap to 17.2% attributed to "Monte Carlo and seed noise on a ratio" | **MISLEADING** | minor | fc_out §14: my r2 0.151 was the **fraction of all studies** screened out (P(16×3 pass but screened out) 0.151), not of gate-passers; as a fraction of passers it was 0.151/0.823 = 18.3% (first r2 run 17.2%). My r2 sentence "15% of studies that would pass" was wrong in wording; the author inherited it. The cause of the gap is the denominator, not noise | Compare like with like: 14.4% of all studies = 17.5% of gate-passers (don 0). The author's 17.2% / 19.7% are the correct passer-based figures |
| 12 | A §5c | H1 cells: r1 rule 0.404 / 0.339 and 0.801 / 0.759 (FP 0.0015 / 0.0021); H1-S single-session 0.708 / 0.674, 0.935 / 0.918 (FP 0.048 / 0.051); any-of-5 0.932 / 0.995, FP 0.159 / 0.165; H1-P 0.854 / 0.842, 0.986 / 0.984 (FP 0.047 / 0.052) | **VERIFIED** | — | fc_out §15 (100 000): all5 0.397 / 0.340, 0.808 / 0.759; single 0.706 / 0.675, 0.936 / 0.919; any5 FP 0.159 / 0.165 (don 3: 0.165 / 0.162); pooled 0.851 / 0.840, 0.988 / 0.985; all within MC noise | — |
| 13 | A §5c | H1-S: "Pass rule: none", single-session power only, misread-as-any FP flagged "not a valid 5% test" | **VERIFIED** | — | Text and numbers; boundary any-of-5 FP 0.154–0.165 | — |
| 14 | A §5c | H1-P is "the only H1 row above with a pass rule that holds 5% at the boundary and ≥ 0.8 power at n = 16" | **MISLEADING** | minor | The protected 16×3 row in the same table also has a pass rule, FP 0.048 and power 0.836 at n = 16 (10 ms rise, [row12]); it is the shipped gate and a detector-level sim, and at 20 ms rise it is 0.668 | Say "only candidate H1 row outside the protected shape", or drop "only" |
| 15 | A §5c | Protected 16×3 false pass "0.048 at 10 ms rise, 0.024 at 20 ms rise, both n = 16" | **VERIFIED** | — | row12 doc (12/250, 6/250); old "n = 16 / 32" header gone | — |
| 16 | A §5c | H2 P(both): n = 32 don 3 0.628; n = 32 don 0 0.783; n = 40 0.823; n = 16 0.052; drift tables | **VERIFIED** | — | fc_out §14c (80 000): 0.6356 (SE 0.0017), 0.7825, 0.8242. Author 0.628 is z = −1.34 vs FC-large (N 8 000): noise | 0.636 ± 0.002 at n = 32 |
| 17 | A §5c, §8 item 4 | "~40 subjects give P(H2) ≥ 0.8 if E = 6" | **VERIFIED** | — | fc_out §14c: n = 36 0.740, 38 0.786, 40 0.824. Under the author's one-don-per-session assumption (stated, conservative): with the don effect averaged over 3 dons n = 36 gives 0.824 and n = 32 0.737 (fc_out §14d) | — |
| 18 | A §5c | Session SD 9 → H2 P(both) 0.113; subject SD 10 → 0.637 (noise) | **VERIFIED** | — | fc_out §15b: 0.110 (session 9), 0.639 base; don 6 → 0.250; E = 3 → 0.000 | — |
| 19 | A preamble, §1a, §5c, §7, §8; B | Def A label on every Stage-1 / H1 / option power | **VERIFIED** | — | fc_out §12, §17: global note, "Def A" in the §1a heading, the H1 heading, §7 and §8; 18 mentions in A, 5 in B | — |
| 20 | A §1c | Williams 6-sequence: 6/6 ordered pairs vs 3/6; assist→next SE multiplier 3.28 vs 5.21 at 16 × 5 | **VERIFIED** | — | fc_out §16 (own rebuild): 6/6 vs 3/6; 3.28 vs 5.21 (n = 16, K = 5), 3.28 vs 5.20 (n = 32). Pair counts 26–27 vs the author's 26–28 depend only on sequence order. A says 16 is not a multiple of 6 (counts 4–6 at 16 × 1) and states the first-order-only limit | — |
| 21 | A §1c | List heading "r2 order (ASSUMPTION)" above the new Williams step | **MISLEADING** | minor | fc_out §16: stale label; the step text says r3 and replaces the Latin square | Cosmetic |
| 22 | A §1c | Fatigue/sweat still confounded with time-in-session (limit stated; linear covariate + fresh-reference block) | **VERIFIED** | — | fc_out §10: core blocks separable from time (rank 4/4, 5/5); with all 6 blocks, linear time 7/7 but categorical position 8/11, i.e. fatigue/sweat are separable only under a linear time trend, which the text says | — |
| 23 | A §5b, B Idea 2 | Matched FAR: per hour (+ per 1000 windows); FAR_0 = EMG rest FAR at k = 6; range 0.1–10 × FAR_0, ≥ 9 log levels; fixed encoder/mocap reference never swept; FAR_0 = 0 → 95% upper bound; IMU treated as competitor in the sweep | **VERIFIED** | — | fc_out §11: all five elements present and mutually consistent; the range is flagged ASSUMPTION (no source) | — |
| 24 | B §1 | EMD "tens of ms" [UNVERIFIED], no source read | **UNVERIFIABLE** | minor | Tagged explicitly. The only pointer (MDPI 2024 citing Norman & Komi 1979, 20–80 ms) is second-hand and unopened; no decision rests on it | Needs the Norman & Komi / MDPI text |
| 25 | B §3, §4 | PWM/cuff artefacts and "user-agnostic trigger" [UNVERIFIED]; #4 ranking rests partly on the second | **UNVERIFIABLE** | minor | Explicitly tagged "memory claim; no source found", and the dependence of the #4 ranking is stated | — |
| 26 | B §1 | fc-evidence.md row 2 says MDPI 2024 cites Norman & Komi 1979 for 20–80 ms EMG-to-force vs its own ~215 ms | **VERIFIED** | — | fc_out §17: file lines 12 and 11 | — |
| 27 | A §7 | Slow-onset sim "still to do" | **UNVERIFIABLE** | minor | Still unrun (no slow-onset number in r3_out.txt). Row12's detector-level powers (0.836 → 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms) are cited and the text says all Stage-1/H1/option powers are step-task best case, Gaussian, without detector error. The size of the drop for options (i)/(ii) is not quantified | — |
| 28 | A §5d | Don component weakly identified; one fit did not converge | **VERIFIED** | — | fc_out §7: this seed set, rep 1 did not converge and gave don SD 1.74 (2 of 3 converged, don 2.97–3.12 vs 3) | — |
| 29 | A §5e | Catch trials ≥ 8 per half: MDD 14.0 / 3.5 / 2.5 ms | **VERIFIED** | — | fc_out §8 (unchanged). Optimistic (trial noise only): pooled MDD 6.9 ms at subject×half SD 6 | — |
| 30 | A, B | Abstract-only tags; quoted precedent figures; Suguru55 and Zenodo licence flags; MyoPro 18 analysed | **VERIFIED** | — | fc_out §9, §13: 0 untagged; 19/19 quoted strings found | — |
| 31 | A, B scope | No torque/sizing/impulse task; Idea 1 parked; 20 N·m/s withdrawn; offline/synthetic only; 10 N·m cap and B9 sign-off kept; protected values unchanged | **VERIFIED** | — | fc_out §5, §13, §18 | — |
| 32 | A §8 | Def A/B, offline vs real-time gate, E, Stage-1 n, Idea 1, shape deviation all left OPEN; H1-P labelled "not a decision" | **VERIFIED** | — | fc_out §18. The one assumption that shapes the sizes (one don per session) is disclosed and conservative (row 17) | — |
| 33 | CHANGES | Author's script reproduces | **VERIFIED** | — | fc_out §19: byte-identical, md5 a565f83d | — |

## r2 flag → resolved?

| r2 row | Flag | Resolved? | Evidence (r3) |
|---|---|---|---|
| 8 (major) | Option (i) overall P(GO) missing | **Yes** | Rows 8–10: 0.678 / 0.649, (ii) 0.819 / 0.808, screen-out 17.5% / 20.1% of passers. Residual wording issue: the "FC2 15.1%" comparison (row 11, minor) |
| 7 | "≥ 24" should be ≥ 21 | **Yes** | Row 5: ≥ 21 (don 0), ≥ 22 (don 3); no "≥ 24" left in A |
| 22 | Sims omit don SD 3 | **Yes** | Rows 4, 7, 16–18: all sizing rerun at don 3; flips reported (n = 24 < 0.8 at subject 8.75 / session 6.97 / don 4.64; H2 n = 32 0.636, ~40 needed; session 9 → 0.11) |
| 11 | H1-S has no pass rule | **Yes** | Row 13: "Pass rule: none", single-session label, any-of-5 FP 0.154–0.165 flagged invalid |
| 14 | 0.048 / 0.024 column mislabelled | **Yes** | Row 15 |
| 5 | Latin square leaves carryover unbalanced | **Yes** | Row 20: Williams 6/6 pairs; first-order-only limit stated. Stale heading (row 21, minor) |
| 18 | Def A not labelled | **Yes** | Rows 6, 19 |
| 25 | Matched-FAR point undefined | **Yes** | Row 23 |
| 34, 35 | Three memory claims unverified | **Still unverified, correctly tagged** | Rows 24–26: no source found offline; dependence stated |
| r2 "still to do" | Slow-onset sim | **Not done** | Row 27: still a to-do; the best-case limit is stated |
| r2 row 18 partial | Fatigue/sweat separable only under linear time | **Partly, limit stated** | Row 22 (unchanged by design) |
| r2 row 28 partial | FAR | **Yes (now defined)** | Row 23 |

## Author's differing numbers: noise or real?

Replicates: author 20 000 studies per option/Stage-1 sim and 8 000 for H2; FC r2 4 000 (option sims), 1 500 (H2 sweep), 3 000 (H2 table); FC r3 reference runs 400 000 / 80 000 (SE ≈ 0.0007 / 0.0017). Same model, same gate (t lower bound on subject means, 16×3×10; session-1 test on 16×1), same don convention (one don per session, don SD 3 added in full).

| Number | Author | FC2 / other | FC r3 large run (SE) | Verdict |
|---|---|---|---|---|
| (i) overall P(GO), don 0 | 0.678 (SE 0.0033) | 0.672 (SE 0.0074; 0.681 in my first r2 run) | 0.6776 (0.0007) | **Noise**: author z = +0.12; author vs FC2 z = −0.74 |
| (i) overall P(GO), don 3 | 0.649 | — | 0.6475 (0.0008) | **Noise** (z = +0.43) |
| Screen-out of gate-passers, don 0 / 3 | 17.2% / 19.7% | "15.1%" | 17.5% / 20.1% (0.07 pts) | **Definitional**: FC2's 0.151 was a fraction of all studies (14.4% in the large run), not of gate-passers; as a share of passers FC2 was 18.3% (first run 17.2%). Author's passer-based figures are correct (z = −1.2 each). The outline calls the gap "Monte Carlo and seed noise on a ratio" and puts 15.1% in a passer column (row 11, MISLEADING minor). The original wording error in the r2 verdict was mine |
| (ii) overall P(GO), don 0 / 3 | 0.819 / 0.808 | 0.828 (don 0) | 0.8217 / 0.8101 (0.0006); analytic 0.8225 / 0.8100 | **Noise**: author z = −0.98 / −0.74; FC2 z = +1.05; author vs FC2 z = +1.37. Gate alone and (ii) coincide, as the text says |
| Stage-1 n for 0.8 | ≥ 21 (don 0), ≥ 22 (don 3) | ≥ 21 (r2) | analytic 21 (0.794 → 0.812) and 22 (0.785 → 0.8025); MC 400 000: 0.8123, 0.8036 | **Not a difference; confirmed.** n = 22 is a boundary case (+0.0025) and depends on the one-don-per-session assumption; averaged dons give 21 |
| H2 P(both) n = 32, don 3 | 0.628 (SE 0.0054) | 0.645 (SE 0.0124) | 0.6356 (0.0017) | **Noise**: author z = −1.34, FC2 z = +0.75 (both within 2 SE). True value 0.636 ± 0.002 |
| H2 P(both) n = 40, don 3 | 0.823 | — | 0.8242 (0.0013) | **Noise** (z = −0.28) |
| H2 P(both) n = 32, don 0 | 0.783 | 0.795 (3 000) | 0.7825 (0.0015) | **Noise** (z = +0.10; FC2 +1.66) |

No real error found in any of the author's numbers. The only definitional discrepancy runs through my r2 wording.

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

Counts (33 rows): 27 VERIFIED, 0 WRONG, 3 MISLEADING, 3 UNVERIFIABLE, 0 UNSAFE/INFEASIBLE; 0 critical, 0 major, 6 minor. No critical WRONG or UNSAFE item, so not a FAIL. The nine r2 flags are fixed in text and numbers, with one still-open item (the slow-onset sim) and the three memory claims still unsourced but correctly tagged. Every number the author reported reproduces within Monte Carlo noise; the one real gap is a denominator mix-up that started in my own r2 report. The three MISLEADING rows are wording. Round limit reached; the open items go to Charlie.

Scope drift: none. Idea 1 is parked, the 20 N·m/s claim is gone, no torque or sizing task exists, nothing is tested or downloaded, S-N5 is not touched. The six open calls are all marked OPEN.

## Top 3 problems
1. **Every power number is a best case and the slow-onset sim was never run (row 27).** Stage-1, H1 and options (i)/(ii) are Gaussian with no detector error and a step task. Row12's detector-level powers fall from 0.836 to 0.400 / 0.236 / 0.012 at 30 / 40 / 80 ms rise. The outline says options would be lower, but not by how much. Charlie is choosing n and the go/no-go form on the optimistic figures.
2. **The sizes hang on assumptions that Charlie can't check yet (rows 5, 7, 17, 18).** Subject SD 10 moves the Stage-1 n from 22 to 29, session SD 9 to 30 and H2 at n = 32 to 0.11, subject 12 to 36. The don-3 answer of n = 22 sits at 0.8025 and goes to 21 if the don effect is averaged over 3 dons (then H2 needs about 36, not 40). These SDs come from stats.py design values, not data.
3. **Wording that misstates how the numbers compare (rows 11, 14, 21).** "FC2 15.1%" is set against passer-based figures and the gap is called noise (it is the denominator; my r2 phrase was the cause). "Only H1 row with a pass rule…" ignores the protected 16×3 row, and §1c still has an "r2 order" heading. Also still unsourced: EMD, PWM/cuff and "user-agnostic" (rows 24–25, tagged).

## Appendix: check script (full), `fc_outline_r3_check.py`

```python
#!/usr/bin/env python3
"""FC independent check, N1/N7 outline r3 (A = OUTLINE_r3) + opinion r3 (B = OPINION_r3), ROUND 3 (final).
Derived from the r2 script fc_outline_r2_check.py (sections 0-13 rerun in full on r3 inputs) plus r3 sections 14-20.
ALL SIMULATED NUMBERS ARE SYNTHETIC. Seeds: SeedSequence(202612103).spawn (independent of the author's 2112102026).
Run: /workspace/fc_check/n1n7_outline_r1/.venv_fc/bin/python fc_outline_r3_check.py > fc_out.txt
"""
import re, sys, types, warnings, hashlib
import numpy as np
from scipy import stats, signal
import pint
warnings.filterwarnings("ignore")
u = pint.UnitRegistry()
BT = chr(96)
ROOT = "/workspace/claude_sessions/22_n1n7-outline-r3"
OUT = open(f"{ROOT}/OUTLINE_r3.md").read()
OPN = open(f"{ROOT}/OPINION_r3.md").read()
CHG = open(f"{ROOT}/CHANGES.md").read()
R3O = open(f"{ROOT}/results/r3_out.txt").read()
ABS = open("/workspace/n1n7_precedents/pubmed_abstracts.txt").read()
DET = open("/workspace/main_ref/src/emg_onset_lead/detect.py").read()
ROW12 = open("/workspace/sv-followups/docs/row12_power_sim.md").read()
ss_root = np.random.SeedSequence(202612103)
seeds = iter(ss_root.spawn(400))
def hdr(s): print("\n=== " + s)
def flat(s): return re.sub(r"\s+", " ", s)
FO, FP, FC_ = flat(OUT), flat(OPN), flat(CHG)

hdr("0 inputs (sha256)")
for f in ["OUTLINE_r3.md", "OPINION_r3.md", "CHANGES.md", "scripts/r3_check.py", "results/r3_out.txt"]:
    print(hashlib.sha256(open(f"{ROOT}/{f}", "rb").read()).hexdigest()[:16], f)

hdr("1 schedule arithmetic (OUTLINE_r3 s1b) [r1 row 1-2]")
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
    print(f"OUTLINE_r3 '{tok}' contexts:", ctx)
print("row12 false pass 0.048/0.024 at 10/20 ms rise (n=16):", "12/250 = 0.048" in ROW12 and "6/250 = 0.024" in ROW12,
      "| mean lead err -0.25 .. -7.96:", "-0.25" in ROW12 and "-7.96" in ROW12)
print("r3: 16x3 false-pass pair labelled by rise time, n=16:", "0.048 at 10 ms rise, 0.024 at 20 ms rise, both n = 16" in FO, "| old 'n = 16 / 32' header still present:", "False pass at true 68.67 (n = 16 / 32)" in FO)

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
print("  OUTLINE_r3 states don weakly identified + non-convergence:", "weakly identified" in FO and "did not converge" in FO)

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
print("  OUTLINE quotes them:", "~2/1000" in OUT and "0.016/h → 0.008/h" in OUT, "| r3 FAR unit per hour:", "false onsets **per hour**" in FO, "| 'per minute' left:", "per minute" in FO)
print("  matched-FAR level/range/reference specified (FAR_0 at EMG k=6; 0.1-10 x FAR_0; >=9 log levels; fixed reference never swept; FAR_0=0 rule):", all(x in FO for x in ["FAR_0", "0.1 × FAR_0 to 10 × FAR_0", "at least 9 log-spaced", "never swept", "one-sided 95% upper bound on FAR_0"]))
print("  k swept for each detector incl. IMU (the lead reference moves with k):", "sweeping each detector's k" in FO)

hdr("12 consistency: values used in several places")
for k in ["0.700", "0.853", "0.937", "0.708", "0.935", "0.854", "0.986", "0.404", "0.801", "0.679", "0.783", "0.836", "0.668", "0.429", "9.59", "0.516", "0.938", "0.048"]:
    print(f"  '{k}': OUTLINE {FO.count(k)} | OPINION {FP.count(k)} | CHANGES {FC_.count(k)} | r2_out {R3O.count(k)}")
print("  s1a power heading names Def A:", "Power and false-stop rate, Def A" in FO, "| global Def A note:", "Every Stage-1 / H1 / option power in this outline is a Def A figure" in FO)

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


# ------------------------------------------------------------------ r3 sections
import subprocess, shutil, os
from scipy import optimize
def se_p(p, N): return float(np.sqrt(p*(1-p)/N))
def zdiff(a, na, b, nb):
    return (a-b)/np.sqrt(se_p(a, na)**2 + se_p(b, nb)**2)

hdr("14 SETTLING the author-vs-FC2 differences: large-rep joint sims (16x3x10 Gaussian, t on subject means), FC r3 seeds")
def joint(sdD, lead, N=400000, chunk=20000, dscale=1.0):
    acc = dict(g3=0, s1=0, fut=0, o1=0, o2=0, out=0)
    for _ in range(N//chunk):
        x = draw(16, 3, 10, lead, nstud=chunk, sdD=sdD*dscale)
        s1 = tlb(x[..., 0], 1) > GATE; fut = tub(x[..., 0], 1) < GATE; g3 = tlb(x.mean(2), 1) > GATE
        acc["g3"] += g3.sum(); acc["s1"] += s1.sum(); acc["fut"] += fut.sum()
        acc["o1"] += (s1 & g3).sum(); acc["o2"] += (~fut & g3).sum(); acc["out"] += (g3 & ~s1).sum()
    return {k: v/N for k, v in acc.items()}, N
JR = {}
for sdD, lab, dsc in [(0.0, "don0", 1.0), (3.0, "don3", 1.0), (3.0, "don3_avg3dons", 1/np.sqrt(3))]:
    r, N = joint(sdD, TRUE_A_ := 74.67, dscale=dsc); JR[lab] = r
    print(f"  {lab} N={N}: P(gate alone) {r['g3']:.4f} (SE {se_p(r['g3'],N):.4f}) | (i) screen GO {r['s1']:.4f}, overall {r['o1']:.4f} (SE {se_p(r['o1'],N):.4f}) | "
          f"screened-out as fraction of ALL studies {r['out']:.4f}; as fraction of GATE-PASSERS {r['out']/r['g3']:.4f} (SE {np.sqrt(r['out']/r['g3']*(1-r['out']/r['g3'])/(r['g3']*N)):.4f}) | "
          f"(ii) P(stop) {r['fut']:.5f}, overall {r['o2']:.4f} (SE {se_p(r['o2'],N):.4f})")
print("  analytic Gaussian 16x3x10 gate alone: don0", round(tpow(16, sig_pooled(10, 3), 6.0), 4), "| don3 (one don per session)", round(tpow(16, sig_pooled(10, 3, sdD=3.0), 6.0), 4))
print("  MY r2 numbers (r2 script: draw nstud=4000, one run): option(i) overall 0.672 (also 0.681 in first run), 'P(16x3 pass but screened out)' 0.151 = fraction of ALL studies; P(16x3 pass) 0.823")
print(f"  => my r2 '15.1%' re-expressed as a fraction of gate-passers = 0.151/0.823 = {0.151/0.823:.3f}  (first r2 run: 0.141/0.822 = {0.141/0.822:.3f})")
print(f"  author's 17.2% / 19.7% are fractions of gate-passers (author script: (g3 & ~s1).mean()/g3.mean()). Large-rep FC: don0 {JR['don0']['out']/JR['don0']['g3']:.3f}, don3 {JR['don3']['out']/JR['don3']['g3']:.3f}")
print("  z-scores (author value vs FC large-rep value; combined SE from author N=20000, FC N=400000):")
AU = {"(i) overall don0": (0.678, JR['don0']['o1']), "(i) overall don3": (0.649, JR['don3']['o1']), "(ii) overall don0": (0.819, JR['don0']['o2']), "(ii) overall don3": (0.808, JR['don3']['o2']),
      "gate alone don0": (0.819, JR['don0']['g3']), "gate alone don3": (0.808, JR['don3']['g3'])}
for k, (a, mine) in AU.items(): print(f"    {k}: author {a} vs FC-large {mine:.4f}: z = {zdiff(a, 20000, mine, 400000):+.2f}")
so0, so3 = JR['don0']['out']/JR['don0']['g3'], JR['don3']['out']/JR['don3']['g3']
print(f"    screen-out of passers don0: author 0.172 vs FC-large {so0:.4f}: z = {(0.172-so0)/np.sqrt(0.172*0.828/(0.819*20000)):+.2f} | don3: author 0.197 vs {so3:.4f}: z = {(0.197-so3)/np.sqrt(0.197*0.803/(0.808*20000)):+.2f}")
print("  FC r2 values vs FC-large (FC r2 N=4000 per sim): (i) don0 0.672:", f"z = {zdiff(0.672, 4000, JR['don0']['o1'], 400000):+.2f}", "| (ii) don0 0.828:", f"z = {zdiff(0.828, 4000, JR['don0']['o2'], 400000):+.2f}",
      "| screen-out FC r2 as of-all 0.151 vs FC-large of-all", f"{JR['don0']['out']:.4f}: z = {zdiff(0.151, 4000, JR['don0']['out'], 400000):+.2f}")
print(f"  FC r2 vs author directly: (i) 0.672 (N 4000) vs 0.678 (N 20000): z = {zdiff(0.672, 4000, 0.678, 20000):+.2f}; (ii) 0.828 vs 0.819: z = {zdiff(0.828, 4000, 0.819, 20000):+.2f}")

hdr("14b Stage-1 n for 0.80: analytic nct vs large MC, don 0 and don 3 (author: n>=21 / n>=22)")
for sdD in (0.0, 3.0):
    ns = [n for n in range(10, 60) if tpow(n, sig_session(10, sdD=sdD), 6.0) >= 0.8]
    print(f"  don {sdD:.0f}: smallest analytic n with power >= 0.80: {ns[0]}; power at n-1, n: {tpow(ns[0]-1, sig_session(10, sdD=sdD), 6.0):.4f}, {tpow(ns[0], sig_session(10, sdD=sdD), 6.0):.4f}")
    for n in (ns[0]-1, ns[0]):
        N = 400000; c = 0
        for _ in range(N//20000): c += (tlb(draw(n, 1, 10, 74.67, nstud=20000, sdD=sdD)[..., 0], 1) > GATE).sum()
        print(f"     MC n={n}: {c/N:.4f} (SE {se_p(c/N, N):.4f})")
print("  margin of the don-3 n=22 pass: 0.802 vs 0.8 is +0.002 (about 3 decimal places of slack), i.e. n = 22 is a boundary case; 'n >= 22' holds only under the one-don-per-session assumption.")
n_avg = [n for n in range(10, 60) if tpow(n, np.sqrt(64+36+9/3+100/10), 6.0) >= 0.8][0]
print(f"  if the session estimate averaged 3 dons (don SD 3/sqrt(3)): smallest n = {n_avg}")

hdr("14c H2 P(both) at zero drift, don 3 (author: n=32 0.628, n=40 0.823; FC r2 0.645 at 1500 studies; 0.628 at 8000 by author)")
def h2big(n, sdD, N=80000, chunk=8000):
    acc = 0.0; accs = 0.0; accc = 0.0
    for _ in range(N//chunk):
        _, a, b, c, _ = h2(n, drift=0.0, sdD=sdD, nstud=chunk); acc += c; accs += a; accc += b
    return acc/(N//chunk), accs/(N//chunk), accc/(N//chunk), N
H2R = {}
for n, sdD in [(32, 3.0), (36, 3.0), (38, 3.0), (40, 3.0), (32, 0.0)]:
    both, sp, ch, N = h2big(n, sdD); H2R[(n, sdD)] = both
    print(f"  n={n} don {sdD:.0f}: span {sp:.4f} changes {ch:.4f} both {both:.4f} (SE {se_p(both, N):.4f}, N={N})")
for lab, a, na, key in [("author n=32 don3 0.628 (N 8000)", 0.628, 8000, (32, 3.0)), ("FC r2 n=32 don3 0.645 (N 1500)", 0.645, 1500, (32, 3.0)),
                        ("author n=40 don3 0.823 (N 8000)", 0.823, 8000, (40, 3.0)), ("author n=32 don0 0.783 (N 8000)", 0.783, 8000, (32, 0.0)), ("FC r2 n=32 don0 0.795 (N 3000)", 0.795, 3000, (32, 0.0))]:
    print(f"  {lab}: FC-large {H2R[key]:.4f}: z = {zdiff(a, na, H2R[key], 80000):+.2f}")
print("  r3 text says ~40 subjects give P(H2) >= 0.8:", f"n=36 {H2R[(36,3.0)]:.3f}, n=38 {H2R[(38,3.0)]:.3f}, n=40 {H2R[(40,3.0)]:.3f}")


hdr("14d sensitivity to the one-don-per-session assumption (A §5d has 3 dons per session): don effect averaged over 3 dons = SD 3/sqrt(3)")
d_eff = 3.0/np.sqrt(3)
for n in (32, 36, 40):
    both, sp, ch, N = h2big(n, d_eff, N=40000)
    print(f"  H2 n={n}: P(both) {both:.4f} (SE {se_p(both, N):.4f}) with effective don SD {d_eff:.2f}  (one-don: {H2R.get((n, 3.0), float('nan')):.4f})")
print(f"  Stage-1 smallest n for 0.8 with effective don {d_eff:.2f}: {[n for n in range(10, 60) if tpow(n, sig_session(10, sdD=d_eff), 6.0) >= 0.8][0]} | option (i) overall {JR['don3_avg3dons']['o1']:.4f}, (ii) {JR['don3_avg3dons']['o2']:.4f}, screened out of passers {JR['don3_avg3dons']['out']/JR['don3_avg3dons']['g3']:.4f}")

hdr("15 H1 pass-rule table recomputed (don 0 and don 3, N=100000 each, Def A true 74.67)")
def h1big(n, sdD, lead, N=100000, chunk=10000):
    r = dict(single=0, all5=0, any5=0, pool=0)
    for _ in range(N//chunk):
        x = draw(n, 5, 10, lead, nstud=chunk, sdD=sdD); per = tlb(x, 1) > GATE
        r["single"] += per.mean()*chunk; r["all5"] += per.all(1).sum(); r["any5"] += per.any(1).sum(); r["pool"] += (tlb(x.mean(2), 1) > GATE).sum()
    return {k: v/N for k, v in r.items()}
for sdD in (0.0, 3.0):
    for n in (16, 32):
        a = h1big(n, sdD, 74.67); b_ = h1big(n, sdD, 68.67)
        print(f"  don {sdD:.0f} n={n}: power single {a['single']:.3f} all5 {a['all5']:.3f} any5 {a['any5']:.3f} pooled {a['pool']:.3f} | boundary FP single {b_['single']:.3f} all5 {b_['all5']:.4f} any5 {b_['any5']:.3f} pooled {b_['pool']:.3f}")
print("  text cells to compare: r1-rule 0.404/0.339, 0.801/0.759, FP 0.0015/0.0021 | H1-S 0.708/0.674, 0.935/0.918, FP 0.048/0.051 | any-of-5 0.932/0.995, FP 0.159/0.165 | H1-P 0.854/0.842, 0.986/0.984, FP 0.047/0.052")
print("  H1-S row labelled 'Pass rule: none' and single-session:", "Pass rule: none" in FO and "single-session power" in FO, "| 'not a valid 5% test':", "Not a valid 5% test" in FO)

hdr("15b sensitivity sweep with don SD 3 base (analytic Stage-1 / H1-P; H2 MC 40000), flips vs 0.80")
def s1(n, sdS=8.0, sdSe=6.0, sdD=3.0, T=10, m=6.0): return tpow(n, sig_session(T, sdS, sdSe, SD_T, sdD, 1), m)
def hp(n, sdS=8.0, sdSe=6.0, sdD=3.0, T=10, m=6.0): return tpow(n, sig_pooled(T, 5, sdS, sdSe, SD_T, sdD, 1), m)
def nmin(**kw):
    for n in range(4, 400):
        if s1(n, **kw) >= 0.8: return n
for lab, kw in [("base 8/6/3", {}), ("subject 10", {"sdS": 10.0}), ("subject 12", {"sdS": 12.0}), ("session 9", {"sdSe": 9.0}), ("session 3", {"sdSe": 3.0}), ("don 0", {"sdD": 0.0}), ("don 6", {"sdD": 6.0}),
                ("T=5", {"T": 5}), ("T=40", {"T": 40}), ("margin 3", {"m": 3.0}), ("margin 9", {"m": 9.0}), ("subj10+sess9", {"sdS": 10.0, "sdSe": 9.0})]:
    print(f"  {lab:14s}: Stage-1 n16 {s1(16, **kw):.3f} n21 {s1(21, **kw):.3f} n22 {s1(22, **kw):.3f} n24 {s1(24, **kw):.3f} n32 {s1(32, **kw):.3f} | n for 0.8 {nmin(**kw)} | H1-P n16 {hp(16, **kw):.3f} n32 {hp(32, **kw):.3f}")
for lab, kw in [("base", {}), ("session 9", {"sdSe": 9.0}), ("session 3", {"sdSe": 3.0}), ("don 0", {"sdD": 0.0}), ("don 6", {"sdD": 6.0}), ("T=40", {"T": 40}), ("E=3", {"E": 3.0}), ("E=9", {"E": 9.0})]:
    both = np.mean([h2(32, drift=0.0, nstud=8000, **({k: v for k, v in kw.items()} | ({"sdD": 3.0} if "sdD" not in kw else {})))[3] for _ in range(5)])
    print(f"  H2 n=32 {lab:10s}: P(both) {both:.3f}")
r_ = [optimize.brentq(lambda v: tpow(24, sig_session(10, sdS=v, sdD=3.0), 6.0)-0.8, 6, 14), optimize.brentq(lambda v: tpow(24, sig_session(10, sdSe=v, sdD=3.0), 6.0)-0.8, 4, 12), optimize.brentq(lambda v: tpow(24, sig_session(10, sdD=v), 6.0)-0.8, 1, 12)]
print("  n=24 falls below 0.8 at subject SD >", [round(x, 2) for x in r_][0], "| session SD >", round(r_[1], 2), "| don SD >", round(r_[2], 2), "(author 8.75 / 6.97 / 4.64)")

hdr("16 Williams vs Latin: independent rebuild of ordered-pair counts, position balance, and carryover SE (own code)")
import itertools
LATs = [("T","A","R"), ("A","R","T"), ("R","T","A")]; WILs = list(itertools.permutations("TAR"))
def rows_of(seqs, n, K):
    out = []
    for s_ in range(n):
        for d_ in range(K):
            o = seqs[(s_*K + d_) % len(seqs)]
            for p, bl in enumerate(o): out.append((bl, p, o[p-1] if p else None))
    return out
def carry_se(seqs, n, K):
    rw = rows_of(seqs, n, K)
    X = np.array([[1.0, 1.0*(b_=="A"), 1.0*(b_=="R"), 1.0*(p==1), 1.0*(p==2), 1.0*(pr=="A"), 1.0*(pr=="R")] for b_, p, pr in rw])
    V = np.linalg.inv(X.T @ X); return np.sqrt(np.diag(V) * len(rw))
for nm, sq in [("Latin", LATs), ("Williams", WILs)]:
    for n, K in [(16, 1), (16, 5), (32, 5)]:
        rw = rows_of(sq, n, K); pc = {}
        for b_, p, pr in rw:
            if pr: pc[(pr, b_)] = pc.get((pr, b_), 0) + 1
        se = carry_se(sq, n, K)
        print(f"  {nm:8s} n={n} K={K}: pairs {len(pc)}/6 counts {sorted(pc.values())[0]}-{sorted(pc.values())[-1]} | SE mult prev=A {se[5]:.2f}, prev=R {se[6]:.2f} | position counts by block (pos0): {[sum(1 for b_,p,_ in rw if p==0 and b_==x) for x in 'TAR']}")
print("  A states Williams gives 'all 6 orders' (needed for 3 conditions: odd t requires 2t sequences):", all(x in FO for x in ["TAR, ART, RTA, RAT, TRA, ATR", "all six orders"]))
print("  A states first-order-only carryover limit + 16 not a multiple of 6:", "first-order" in FO and "16 is not a multiple of 6" in FO)
print("  stale label 'r2 order (ASSUMPTION)' still on the block-order list:", "**r2 order (ASSUMPTION):**" in FO)

hdr("17 r3 text consistency / stale text greps")
print("  '>= 24' / '≥ 24' mentions:", [FO[m.start()-60:m.end()+40] for m in re.finditer("≥ 24", FO)])
print("  '~32' mentions:", [FO[m.start()-60:m.end()+60] for m in re.finditer("~32", FO)])
print("  FC2 15.1% placement:", [FO[m.start()-140:m.end()+40] for m in re.finditer("15\\.1%", FO)][:2])
print("  'Monte Carlo and seed noise on a ratio' wording present:", "Monte Carlo and seed noise on a ratio" in FO)
print("  EMD/PWM/user-agnostic tags:", "no source read in this offline session" in FP, "memory claim; no source found" in FP, "Placing #4 last rests partly on this unsourced claim" in FP)
fe = open("/workspace/archive-pages/fc-evidence.md").read()
print("  fc-evidence.md row 2 pointer (Norman & Komi 1979, 20-80 ms EMD, ~215 ms kinematic) exists:", all(x in fe for x in ["Norman & Komi 1979", "20–80 ms", "215"]))
print("  slow-onset sim still listed as to-do:", "Slow-onset sim: add self-paced/slow-ramp bursts" in FO, "| any slow-onset result number in r3_out:", bool(re.search(r"slow|rise", R3O, re.I)))
print("  Def A labels: global note", "Def A target (§5a). Every Stage-1 / H1 / option power in this outline is a Def A figure unless marked Def B" in FO,
      "| '(Def A' occurrences A/B:", FO.count("Def A"), FP.count("Def A"))
print("  s5c H1 recommendation sentence 'only H1 row ... pass rule ... >= 0.8 power at n=16' present:", "the only H1 row above with a pass rule that holds 5% at the boundary and ≥ 0.8 power at n = 16" in FO, "(protected 16x3 row, detector-level, also 0.836 at 10 ms rise n=16 with FP 0.048)")
print("  Def A power numbers: H1-S/H1-P rows mix don-0 MC (r2 4000 studies) and don-3 MC (r3 20000): '0.708 / 0.674' vs r3 §3 don-0 single-session 0.706 and analytic 0.705")

hdr("18 scope / silent-pick scan")
for name, txt in [("OUTLINE", OUT), ("OPINION", OPN)]:
    hits = [l.strip()[:140] for l in txt.splitlines() if re.search(r"impulse|desk sim|arm model|sizing|actuator", l, re.I) and re.search(r"can write now", l)]
    print(f"  {name} '[can write now]' lines with torque/sizing/impulse: {len(hits)}")
print("  Section 8 lists all six open calls as OPEN:", all(x in FO for x in ["Def A vs Def B", "offline vs real-time gate", "**E** (item 4)", "**Stage-1 n** (item 2)", "**Idea 1** (item 9)", "planned-shape deviation"]))
print("  recommendation H1-P marked 'not a decision':", "Recommendation (not a decision)" in FO)
print("  10 N*m cap / B9 sign-off prerequisite kept:", "10 N·m cap" in FO)

hdr("19 author script r3_check.py rerun in scratch copy and diff vs results/r3_out.txt")
sd = "/workspace/fc_check/n1n7_outline_r3/scratch_author"; os.makedirs(sd, exist_ok=True)
shutil.copy(f"{ROOT}/scripts/r3_check.py", sd)
res = subprocess.run(["/workspace/venvs/py312/bin/python", "-I", "r3_check.py"], cwd=sd, capture_output=True, text=True)
open(f"{sd}/r3_out_rerun.txt", "w").write(res.stdout)
print("  exit", res.returncode, "| byte-identical to author's results/r3_out.txt:", res.stdout == R3O, "| md5", hashlib.md5(res.stdout.encode()).hexdigest()[:8], "(CHANGES says a565f83d)")
print("  author reps: draw NSTUD=20000 (sections 1-3, option sims), h2 nstud=8000, section 0 2000 studies; FC r2 reps: 4000 (draw) and 1500 (3b H2) / 3000 (6 H2)")

```
