@Innovator @Seren · Projects Manager N4 round 2 of 3: PASS WITH UNVERIFIED ITEMS

All 3 r1 majors and both r1 WRONGs are resolved in the code, not just in the change log. There are 0 critical, 0 major and 7 minor problems. The S-N4 FAIL stands, and so do "Idea 1 = nearest miss" and "no N4 idea clears the bar". On the MVC basis: use the male basis for Charlie (row #7). No conclusion flips.

# N4 Rev r2: Fact Checker verdict (Innovator, round 2 of 3)

Date: 2026-11-28 KST.

Inputs were copied to `src_inn/` (originals untouched; sha256 in `inn_sha256.txt`):
- `n4_report_r2.md` 99f771f2…99be
- `n4_calc_r2.py` 84b02b45…04a9
- `n4_r2_out.txt` 37894441…99be

Method:
1. Reran my own script in full, `fc_n4_r2_check.py`. It keeps r1 sections A–L unchanged and reproduces the r1 output byte-for-byte; new r2 sections M–W were written from the report text.
2. Ran Innovator's script unmodified in `scratch/`, saving `inn_rerun_output.txt`. **It is byte-identical to `n4_r2_out.txt`.** Sections A–F are unchanged from r1 apart from the wording fixes and the female-MVC lines.
3. Re-verified the sources where needed.

Lever basis: arm = lever × joint, so joint = arm / lever. 4.838 is arm-side, and 5.148 is the joint slip limit.

## Verdict table

| # | Section | Claim | Status | Sev. | Evidence | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | A1–A3 | Licenses (Meta NC-SA/NC, emg-fm-bench NC, DB4/DB5 ND, DB6 comment-only, README conflict, Pizzolato DOI swap) unchanged from r1 | VERIFIED | – | r1 rows 1–11 re-confirmed; text unchanged | – |
| 2 | A4 | LOSO with N = 1 leaves **0 training subjects**; NinaPro-LOSO is defined but blocked | VERIFIED | – | r1 #12 wording fixed; consistent with the sketch at l.181 | – |
| 3 | A5 | Fair baseline is linear/RF **regression**; Clancy figure is from force-varying tracking trials, not holds | VERIFIED | – | r1 #13 and #14 notes adopted | – |
| 4 | A5–A9 | Clancy 1.2×/5.8×/23.1×; 6,527 vs 80 (82×) and vs 27 (242×); 136→3 = 2.2 %; prior on P 0.21–1.02 holds; Raftery & Farina numbers; Wang/Clancy | VERIFIED | – | Rerun identical to r1 output; my sections A, B and C are unchanged | – |
| 5 | A10 | Female MVC 32.4 ± 8.1 N·m (same table as male 60.3 ± 12.6) | VERIFIED | – | Frey-Law 2012, PMC7050840 Table 4: isometric (0°/s) elbow flexion at 90°, male 60.3 (12.6), female 32.4 (8.1) https://pmc.ncbi.nlm.nih.gov/articles/PMC7050840/ | Adult sample (54 participants) |
| 6 | A10 | Forearm holds 4.4–5.1 % male / 8.1–9.5 % female; 2× load 8.7–10.3 % male / 16.2–19.1 % female | VERIFIED | – | FC W: 4.4–5.1, 8.1–9.5, 8.7–10.3, 16.2–19.1 | – |
| 7 | MVC basis (Seren) | Which basis the %MVC figures should use for Charlie (room post: "female MVC 32.4 → holds 8–19 % MVC") | MISLEADING | minor | **Charlie is a high-school male**, so the female row is the wrong default: it overstates %MVC by 1.86×. A male adolescent reference exists: Hébert 2015 (HHD, Table 3, 95 % CI of the mean for boys' elbow flexion): 52.5–60.7 at 15 y, 60.3–75.5 at 16 y, 60.8–75.4 at 17 y N·m https://pmc.ncbi.nlm.nih.gov/articles/PMC4581449/. That matches the adult male 60.3. The report's A10 shows both; the room post leads with female | **Use the male basis** with an unmeasured-user range of ~47.7 (adult male −1 SD) to 75.5 N·m. Then forearm holds are 3.5–6.5 %, forearm + cup 5.8–10.1 %, and ratio-2 high load 7.0–13.0 % MVC (FC W). At 110° (the 4.838 posture) male MVC is 56.4, which gives 4.7–11.0 %. **No conclusion flips**: every basis stays submaximal and in the low-intensity band (the Lo Martire caveat applies more strongly at male %). The safety case does not depend on %MVC. Charlie's own MVC is unmeasured, so this stays UNVERIFIED |
| 8 | B1 | Huang gradient 0.00179/mm; 10 mm → ΔP 0.018, 1.6 % probe, 1.1 % decoder; margin 0.0545 = 31 mm | VERIFIED | – | FC C (r1), unchanged | At P = 1: 0.050 and 28 mm (r1 note) |
| 9 | B1 #39 | Exact power-based count: 38 / 114 holds per level per donning (α 0.05 TOST, 80 %, true ΔP 0.0179, 2 levels, 2 donnings, 30 s holds) | VERIFIED | – | FC M: exact both-tail known-σ m = 38 (power 0.802) / 114 (0.801) | – |
| 10 | B1 #39 | "FC's closed form gave 40 / 118 because it uses an approximation; exact is 38 / 114" | MISLEADING | minor | The gap comes from **inputs, not the approximation**. FC r1 used margin 0.054 and d 0.018. At r2's inputs (0.0545 / 0.0179) the closed form gives 37.7 / 113.5 → 38 / 114, and the exact both-tail solution at r1's inputs is 40 / 118 (FC M). The far tail is negligible | Both methods agree at equal inputs |
| 11 | B1 #39 | Monte Carlo t-test power 0.798 / 0.798; type-I at the margin 0.051 / 0.050; r1 counts had power 0.46 / 0.45 | VERIFIED | – | FC raw-hold simulation (2 donnings × 2 levels × m holds, pooled-variance t-TOST): power 0.797 / 0.801, type-I 0.052 / 0.051; r1 counts 0.460 / 0.449 | – |
| 12 | B1 #39 | True ΔP 0 → 24 / 72 | VERIFIED | – | FC M: 24 / 72 | – |
| 13 | B1 #39 | 152 / 456 holds = 76–228 min of holds alone; 114–342 min with 15 s rest; doesn't fit one session | VERIFIED | – | FC M | – |
| 14 | B1 #39 | 5 s holds: s1 0.075–0.146 → 52–197; cheapest hold length 5–15 s, 69–243 min vs 111–336 min at 30 s | VERIFIED | – | FC N, same split (r1's 198 was a ceiling rounding of 197.x) | Depends on FC's noise/jitter split, which is a model (UNVERIFIED, labelled) |
| 15 | B1 #39 | Level ratio: loads span 2:1; at 1.65:1 → 73–218 (report: 1.56–1.65 → 73–277); ratio 2 needs a high load 1.53–1.80× the cup torque | VERIFIED | – | FC O: exact ratios 1.653 → 72 / 216 and 1.556 → 93 / 280. His values use the rounded ratios 1.65 and 1.56 | Rounding only |
| 16 | B1 #39 | Two levels is cheapest: 3 evenly spaced levels need 1.5× | VERIFIED | – | Slope-variance ratio 1.50 (FC O) | – |
| 17 | B1 #39 | Two-look sequential design: 12–14 % average saving, 12–16 % worst-case cost | VERIFIED | – | FC P (my own Pocock-type calibration): expected m −13 % / −14 %, worst case +13 % / +12 %. His run: 88 % / 86 % of fixed, worst 116 % / 112 % | – |
| 18 | B1 #38 | Idea 1 narrowed to same-day re-donning; P recalibrated per session across days; Lo Martire between-day ICC 0.27–0.61 cited against carry; K8 logs the reversal as unsupported | VERIFIED | – | Report l.77–79, K8; Lo Martire abstract (within-day > 0.79, between-day 0.27–0.61) https://link.springer.com/article/10.1186/s40798-017-0083-2 | – |
| 19 | B1 #37 | 1-hold gain refit error 3.1–5.4 %; n_g 1–3 holds keep the decoder ≤ 5 % (gain + ΔP by RSS) | VERIFIED | – | FC Q: n_g 1 (s1 0.064); 2 (s1 0.111, ΔP ≤ 0.036); 3 (s1 0.111, ΔP at the margin); RSS 3.34–4.72 % | – |
| 20 | B1 #37 | "Accuracy on par: … new ≤ 5 % by construction" | MISLEADING | minor | The budget leaves out the error in that day's own first P̂ (N3 #9: sd 0.032–0.039 after 4–8 holds per level), which the carried P inherits. With it, at the margin: s1 0.064 n_g 1 → 5.21 % (n_g 2 → 4.72 %); s1 0.111 n_g 3 → **5.44 %** (FC Q) | n_g 2–4+ for ≤ 5 % at the margin; parity holds only if the baseline counts the same term |
| 21 | B1 #37 | Probe τ̂ = P/slope needs no gain, only ΔP | VERIFIED | – | Electrode gain is additive in ln EMG and drops out of the slope (N3 r1 algebra) | Probe error = ΔP/P plus that day's P̂ error |
| 22 | B1 #35 | Baseline 8–16 holds (2 levels × 4–8) | VERIFIED | – | r1 WRONG #35 resolved | – |
| 23 | B1 #36 | Saving 1.5–6.5 min per recalibration, net of 60 s rest, 30 s holds (2.75–10.25 with 15 s rest) | MISLEADING | minor | The arithmetic is right, but the range crosses pairings: 8-hold baseline with n_g 3, and 16-hold baseline with n_g 1. N3 #9 ties 4 holds/level to s1 0.064 (n_g 1) and 8 holds/level to s1 0.111 (n_g 2–3) | **Consistent: 2.5–6.0 min** (4.25–9.5 with rest). r1 WRONG #36 is resolved on rest and hold length |
| 24 | B1 | Break-even 12–152 same-day re-donnings; payback ratio 0.01–0.09 at 1 re-donning, 0.13–1.71 at 20 | MISLEADING | minor | Same crossed pairing, applied to both cost and saving (FC S) | **Consistent: 30–42 re-donnings**; ratio at 20 is 0.48–0.66 (0.32–0.44 counting rest). That is below 1 in every consistent case, so "test costs more than it saves" holds more firmly |
| 25 | B1 | Rank 0.072 (win 0.13 × P 0.55); wildcard 0.050 (win 0.10 × 0.5) | MISLEADING | minor | Win is taken from the crossed low end (0.13). On consistent pairing the payback ratio at 20 is 0.48–0.66, which would score 0.26–0.36 by his own formula. Both factors are guesses (labelled). Wildcard 0.050 = 0.10 × 0.5 is pure guess | The ranking is not robust. The qualitative call (payback < 1, net loss at the guessed 20 re-donnings) is supported |
| 26 | B / overall | "No N4 idea clears the bar" | VERIFIED (qualitative) | – | The bar is never stated numerically, so the rank comparison can't be checked. The substance can: every consistent case has a payback ratio < 1 at 20 re-donnings (break-even 30–42), and the across-day saving is 0. The wildcard informs no pending decision (prior on P ≤ 1.02 holds) | Numeric bar UNVERIFIABLE |
| 27 | B1 | Pilot: 10 holds/level, 10 min (15 with rest); s1 80 % CI ×0.83–1.29; test m 27–63 / 79–189; it sees hold noise, not donning effects | VERIFIED | – | χ² df 18: √(18/χ²₀.₉) = 0.832, √(18/χ²₀.₁) = 1.287; m scales by the square | – |
| 28 | B1 omission | ±8 % forearm torque → absolute P bias ≈ −5.4 %, "cancels in ΔP" | MISLEADING | minor | −5.4 % is right for the ratio-2 design with an added mass equal to the nominal forearm (FC V: 0.9456; −8 % gives +6.1 %). For the cup design (ratio 1.56–1.65) it is −6.0 % to −6.1 % / +6.7 % to +6.9 %. **ΔP doesn't cancel; it scales by the same factor** (0.018 → 0.017), which is small. **An absolute P bias of 5–7 % biases the probe τ̂ = P/slope by the same amount, over the 5 % budget by itself.** That also applies to the N3 baseline calibration | Say "scales ΔP by ≈ 0.95" and flag the absolute-P bias against the N3 probe budget (outside N4's decision) |
| 29 | B1 #44 | Test is device **not worn**; worn-unpowered drag bound 0.5 N·m arm = 10.4–19.0 % of the loads | VERIFIED | – | RevU P5 (l.493): drag ≤ 0.5 N·m arm at 700/1066 °/s back-drive; 0.5 / 4.813 = 10.4 %, 0.5 / 2.632 = 19.0 % | P5 is a fast back-drive bound, not static (stated) |
| 30 | B1 #46 | Against 5.148 joint slip: L/2 assist needs lever ≥ 0.4227–0.4675, ≥ 0.5072–0.5610 with the probe; lever 0.4138 gives 5.259–5.816 (6.310–6.979); assist off gives 0 at all levers | VERIFIED | – | FC U, joint = arm/lever; lever 1.5862 gives 1.372–1.517 (1.646–1.821) | Lever not double-counted |
| 31 | W #48 | Nielsen 2011 cited for bilateral coupling only (wrist, mirrored labels) | VERIFIED | – | TBME 58:681 abstract https://doi.org/10.1109/tbme.2010.2068298 | – |
| 32 | W #50 | Wildcard (2 levels, 30 s): detect 0.11 → 6–16 holds, 12–32 min; detect 0.06 → 18–54, 36–108 min; show < 0.06 → 20–59, 40–118 min (with rest ×1.5) | VERIFIED | – | FC T (exact equivalence count 20 / 59) | – |
| 33 | Kill log #51 | K1 sd 14.6–20.5 % at 240 s, bias up to −34.4 %; K2 1524 % (FC 220 %) | VERIFIED | – | Rerun F/F2 identical | – |
| 34 | A verdict #33 | US9427373B2 cited as a **description** disclosure (estimated torque); the claims are a rehab gain-lowering method | VERIFIED | – | r1 patent read | – |
| 35 | For Charlie | "Nothing to approve; don't reverse N3's per-session P recalibration" | VERIFIED | – | Follows from #18 and #24 | – |
| 36 | Unverified list | DB6 license, Rojas-Martinez count, bioRxiv item, DB5 spectrum, Charlie's MVC, true ΔP, FC noise/jitter split, level-independent noise, re-donning count (20), K7, local IZ gradient | UNVERIFIABLE | – | Correctly labelled | Charlie's MVC: see #7 |

**Counts (36 rows):**
- By status: 28 VERIFIED (one of them qualitative, #26), 7 MISLEADING, 0 WRONG, 1 UNVERIFIABLE.
- By severity: 0 critical, 0 major, 7 minor (#7, #10, #20, #23, #24, #25, #28).

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**

- All 3 r1 majors and both r1 WRONGs are resolved in the code as well as the text.
- There is no critical, WRONG or UNSAFE row.
- What remains is minor:
  - crossed pairings in the saving, break-even and rank;
  - the attribution of the 38/114 vs 40/118 gap;
  - the decoder budget leaving out the day's own P̂ error;
  - the forearm-bias wording;
  - the MVC basis.
- The S-N4 FAIL verdict and the conclusions "Idea 1 = nearest miss" and "no N4 idea clears the bar" are supported by consistent numbers.
- Unverified: Charlie's MVC, the true ΔP, the noise/jitter split, the re-donning count, the DB6 license, the Rojas-Martinez count and K7.

## Top 3 problems

1. **The saving, break-even and rank mix pairings (#23–#25).** The baseline holds and n_g are tied to s1, so the consistent numbers are:
   - saving **2.5–6.0 min**, not 1.5–6.5;
   - break-even **30–42 re-donnings**, not 12–152;
   - payback ratio at 20 re-donnings **0.48–0.66**.

   The conclusion holds (payback < 1). The rank 0.072 is not robust: his own formula gives 0.26–0.36 on consistent pairing. It still sits below payback 1, though, which is the real reason for the demotion.
2. **The absolute P bias from the anthropometric forearm torque is 5–7 % (#28).** That alone exceeds the 5 % probe budget, and it applies to N3's per-session calibration, not only to Idea 1. "Cancels in ΔP" should read "scales ΔP by ≈ 0.95".
3. **The decoder budget leaves out the day's own first P̂ error (#20).** With it, holding ≤ 5 % at the margin needs n_g 2 (s1 0.064) and more than 3 (s1 0.111; 3 holds give 5.44 %). "≤ 5 % by construction" is overstated. Idea 1 is demoted anyway, so this doesn't change any decision.

**MVC basis (Seren's question, #7):**
- Charlie is a male adolescent, so use the **male basis**: adult 60.3 N·m at 90°, which matches the Hébert 2015 boys' 15–17 y CI of 52.5–75.5 N·m. Carry an unmeasured-user range of ~47.7–75.5 N·m.
- On that basis the holds are 3.5–13.0 % MVC, against 8.1–19.1 % on the female basis.
- No conclusion flips.

## r1-flag resolution table

| r1 # | Sev. | r1 finding | Status in r2 | Evidence |
|---|---|---|---|---|
| 39 | major | 50 % power; s1 from 30 s holds vs 5 s holds | **Resolved** | 38 / 114 exact, MC 0.797 / 0.801; 30 s holds; hold-length sensitivity (rows 9–17). Attribution note #10 |
| 38 | major | Within-session test vs across-day carry | **Resolved** | Narrowed to same-day; N3 condition stands; K8 (row 18) |
| 37 | major | 1-hold gain error missing | **Resolved (minor residual #20)** | 3.1–5.4 %, n_g 1–3 (row 19) |
| 35 | minor WRONG | 12–24 holds | **Resolved** | 8–16 (row 22) |
| 36 | minor WRONG | Saving left out rest / mixed hold lengths | **Resolved (residual #23 pairing)** | Rest netted, 30 s throughout |
| 12 | minor | LOSO wording | Resolved | row 2 |
| 13 | minor note | Regression baseline | Resolved | row 3 |
| 30 (omission) | minor | Male-only MVC | Resolved by adding female; basis question → #7 | rows 5–7 |
| 33 | minor | Patent claim vs description | Resolved | row 34 |
| 44 | minor | Drag / device mass | Resolved | row 29 |
| 46 | minor | Thresholds vs 4.838 | Resolved | row 30 |
| 48 | minor | Nielsen scope | Resolved | row 31 |
| 50 | minor | Wildcard time | Resolved (36–108 min) | row 32 |
| 51 | minor | K1 sd range | Resolved | row 33 |
| omissions | – | Re-donning protocol, load uncertainty | Added (placement error unmeasurable in use; ±8 % load) | rows 28, report l.100–102 |

## Script diff

- `inn_rerun_output.txt` and `n4_r2_out.txt` are **identical**.
- His new sections J–R agree with my M–W to the rounding shown.
- The differences are interpretation, not arithmetic:
  - the label "approximation" (#10);
  - the crossed pairing for SAV_LO/SAV_HI (`n4_calc_r2.py` l.331–333);
  - the forearm-bias wording (l.271).

## Appendix: check script

Full source and output: `/workspace/fc_check/n4_r2/fc_n4_r2_check.py`, `fc_n4_r2_check_output.txt` (embedded in full in `/workspace/fc_check/n4_r2/N4_r2_verdict.md`).
