# FC verdict: S4 "Published variance" (round 1), 2026-11-22 KST

Under check: `/workspace/claude_sessions/4_published-variance/REPORT.md` with `scripts/derive.py` and `out/derive_out.txt` (md5 de93f574…). Repo under test: Sandevistan 504c035 (`/workspace/fc_check/powersim_r1/tree`; `/tmp/fc_pr5` no longer exists, but the tree is the same commit). **All power numbers are SYNTHETIC/ANALYTIC.**

## Method
1. **Independent script** `check_S4.py` (scipy and pint, no author code). It recomputes every [DER] number and parses Almosnino Table 1 from FC's own PMC fetch. It also computes power three ways: FC's own nct, a full 3-level Monte Carlo of the `LeadStats` t-bound on subject means (40,000 studies per cell), and the repo's `SampleSize.power` / `required_subjects`. Output: `check_S4_out.txt`.
2. **Author's script:** `derive.py` was rerun in a scratch copy (`/tmp/fc_s4`). The output is byte-identical to `out/derive_out.txt` (`S4_author_rerun.txt`).
3. **Citations:** FC fetched all 14 by DOI from Europe PMC itself (metadata, plus abstracts or PMC full text) into `src_S4/`. Trigili was read from the PMC article page. Vint, Norman & Komi, Cavanagh & Komi, Howatson, Hopkins, Zhou, Lacourpaille (JEK) and Hug were checked against their PubMed abstracts only. FC got no full text for these, the same as the author.

## Claim table
| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | §1/§E | Analytic power at 16 subj: 8/6/10 0.821 (n80 16); 12/4/10 **0.582** (n80 28); 8/2.5/5 0.874 (14); 20/6/20 0.297 (75) | VERIFIED | — | FC nct = repo `SampleSize.power` (between_var=subj², within_var=sess²+(trial²+2.9²)/10, n_per_subject=3) = report, to 3 dp in all 8 grid cells checked. FC Monte Carlo of the actual t-bound gate: 0.820/0.580/0.875/0.297 (±0.002). `required_subjects` gives 16/28/14/75 | — |
| 2 | §1 | Subject-mean SD 8.92 / 12.37 / 8.20 / 20.63 ms; variance shares 0.804 / 0.151 / 0.045 | VERIFIED | — | Recomputed identically | — |
| 3 | §1 | "False-pass rate is not affected; a t-bound gate holds ~5% for any SD" | VERIFIED (normal, unbiased case) | — | MC at true = gate, 12/4/10, n = 16: 0.0486 | — |
| 4 | §4 caveat | Power ignores detector bias | VERIFIED; the size isn't stated | minor | With FC r1 bias −0.26 / −1.39 ms, power at 12/4/10 is **0.551 / 0.412**, not 0.582. The caveat is present, but the effect is large at 20 ms rise | State it: 0.41–0.55 with bias |
| 5 | Table #1 | Vint 2001: n = 24, elbow flexion, cross-correlation EMD; 83.5±12.9, 70.3±10.0, 68.9±8.7, 66.3±11.5, 60.6±16.6 ms; 3 trials × 10 cycles | VERIFIED | — | PubMed 11404664 abstract, word for word. SD 95% CI 6.8–18.1 recomputed | — |
| 6 | Table #2 | Norman & Komi 1979: biceps conc 41±13, ecc 38±13 / 28±10 ms, EMG→forearm acceleration, n = 10; SD level unknown | VERIFIED | — | PubMed 506761 abstract | — |
| 7 | Table #3 | Cavanagh & Komi 1979: n = 14; 49.5 / 53.9 / 55.5 ms; no SDs in the abstract | VERIFIED | — | PubMed 527577 | — |
| 8 | Table #4 | Dieterich 2017: 10 men, 20 trials, biceps 20–70% MVIC; 96 (42–163) / 48 (7–79) ms; motion first in 17% / 23% of trials | VERIFIED | — | PMC5296741 Table 2 and Results. SD-equivalents 89.7 / 53.4 recomputed | — |
| 9 | Table #5 | Eilfort 2025: n = 29, 14 tasks incl. elbow flexion; onset > baseline + 2 SD; movement > 0.2°; Vicon 200 Hz; median 57.3 (IQR 41.9) / 51.5 (37.1) ms | VERIFIED | — | PMC12135682 §2.1–2.3, §3.3. SD-equivalents 31.1 / 27.5 recomputed | — |
| 10 | Table #6, §3 | Howatson 2009: biceps, 5 days, n = 11, intra-subject CV 3.1–6.5% "for all measures" → session SD 2.3–4.9 ms | VERIFIED (quote); the transfer is an assumption | minor | PubMed 18381243 abstract. 0.031/0.065 × 74.67 = 2.31/4.85. The CV includes within-day trial noise and its mean EMD is unknown, as the author labels | — |
| 11 | Table #7, §F | Almosnino 2009 Table 1 (24 non-protraction rows): subj SD of 3-trial means median 5.10 (3.30–6.51); SEM median 3.95 (2.5–4.8); implied session SD 2.70–3.55 | VERIFIED | — | FC parsed Table 1 from PMC2764695: all 24 triplets match the author's hard-coded table, including L SpL RLB, where the source has a typo (a missing parenthesis). SEM = SD(diff)/√2 and the 3 highest-RFD trials are confirmed in Methods. All derived values match | — |
| 12 | Table #7, §F | "Ratio SEM/subject-SD 0.74 vs 0.72 for our design" cited as support | MISLEADING | minor | Recomputed: 0.742 vs 0.721 for 8/6/10. The **recommended 12/4/10 gives 0.505**. So the one source with paired session and subject SDs fits the current proportions, not the recommended ones (Almosnino's subject SD is ~5 ms) | Say the ratio contradicts 12/4 |
| 13 | Table #8 | Hopkins 2007: 22.8±8.2 ms, ICC(2,1) 0.972, 4 trials, n = 15 → trial SD 1.37–1.39 ms | VERIFIED | — | PubMed 17464778. The abstract says means of the 4 trials were used, so case (a) applies. Recomputed 8.17 / 1.39 | — |
| 14 | Table #9 | Zhou 1995: MVC 38.7 (SEM 1.18) ms, n = 21 → SD 5.41 | VERIFIED | — | PubMed 7768236. Recomputed 5.41, CV 0.140 | — |
| 15 | Table #10 | Chandra 2021: contralateral 25±12 / 45±9 ms; ≤ 18% variation | VERIFIED | — | PMC8868127 Results text | — |
| 16 | Table #11–13 | Lacourpaille PLoS 10.2±1.4–17.2±3.4 ms, n = 10, 5 kHz; Lacourpaille JEK CV 6.8–12.5%, SEM < 0.79 ms, n = 9; Hug 2011 n = 9, Dm 5.57±1.37, EMD ≈ 10 ms | VERIFIED | — | PMC3537731; PubMed 22841482; PubMed 21321958 | — |
| 17 | Table #14 | Trigili 2019: majority vote −0.088 s (−0.101 to −0.057); biceps −0.202 s; 300 ms window | VERIFIED | — | PMC6440169, Results ¶ on Fig. 5 | — |
| 18 | §3 | Voluntary SD range 5.4–13.0, median 10.0; CV-scaled 9.4–11.5 (Vint) up to 24–27 ms | VERIFIED (arithmetic) | minor | Recomputed. The median counts 3 conditions on the same 10 or 24 subjects, plus stroke patients, as separate data points (pseudo-replication) | — |
| 19 | §1/§3 | Subject SD 8 → **12 ms** nominal, "the midpoint of the elbow-flexion evidence" | MISLEADING (wording); the recommendation is defensible | minor | Elbow-flexion SDs from rest: midrange **10.85**, median **11.45**. Median 12.2 only if Vint's from-baseline 16.6 is included. Also, one-session between-subject SDs already contain session and trial variance, so using 12 as a pure subject SD *and* adding session 4 double-counts it: pure ≈ 11.3 ms (conservative direction) | ≈ 11–12 ms; "upper half of the evidence" |
| 20 | §1/§3 | Session SD 6 → **4 ms** | VERIFIED as within the evidence; the direction isn't conservative | minor | Evidence 2.3–4.9 ms (Howatson CV transfer, Almosnino). Lowering it raises power only slightly (0.821 → 0.838 at 4.9). The report itself calls 6 "the conservative edge", and it is the only change that is anti-conservative | Keeping 6 costs nothing |
| 21 | §1/§3 | Trial SD keep 10 ms; power insensitive (1.4/20/30 → 0.835/0.780/0.718) | VERIFIED | — | Recomputed and repo-matched | — |
| 22 | §1 | Whether to act (PLANNED_SHAPE, protected) is flagged, not changed | VERIFIED | — | No repo change. 28 subjects would fail `summarize`'s `planned_shape` gate unless Charlie changes PLANNED_SHAPE | — |
| 23 | §2 | "No published source splits EMG→movement-onset variance into subject/session/trial in one design" | UNVERIFIABLE (negative claim) | minor | FC found none among the cited records, but did not run its own exhaustive search | — |

## Overall: **PASS**
There is no critical or major WRONG item. Every [DER] and [SYNTHETIC/ANALYTIC] number reproduces three ways: FC's own code, the repo's `SampleSize.power`, and a Monte Carlo of the real gate statistic. Every checked citation says what is claimed. The issues are framing (#12, #19, #20) plus the size of the bias caveat (#4).

## Top 3 problems
1. **The detector-bias caveat hides a big effect (#4).** At the recommended 12/4/10, adding FC r1's bias drops power from 0.582 to **0.551 (10 ms rise) / 0.412 (20 ms rise)**.
2. **Almosnino's structure contradicts the recommended split (#12).** Its SEM/SD ratio of 0.74 fits 8/6/10 (0.72). The recommended 12/4/10 gives 0.505.
3. **The 12 ms subject SD is at the upper half, not the midpoint (#19).** It also double-counts session variance that one-session SDs already contain. Lowering session to 4 (#20) is the only anti-conservative change, and it's on abstract-level evidence.

## Unverified / limits
- Norman & Komi, Cavanagh & Komi, Howatson, Hopkins, Zhou, Vint, Lacourpaille JEK and Hug were checked from abstracts only. FC had no full text, the same as the author.
- Everything is synthetic or analytic and not validated on real EMG.

## Appendix: check script
`/workspace/fc_check/sessions_r1/check_S4.py`. Output: `check_S4_out.txt`. Author rerun: `S4_author_rerun.txt`. Sources: `src_S4/`. Run with `python3 check_S4.py`.
