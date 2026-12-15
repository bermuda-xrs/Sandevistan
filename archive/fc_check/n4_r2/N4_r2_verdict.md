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

`/workspace/fc_check/n4_r2/fc_n4_r2_check.py` (sha256 7e7647b7…333a). Output: `fc_n4_r2_check_output.txt` (bc1f79a5…a2c). Run with `/workspace/fc_check/.venv_n2/bin/python fc_n4_r2_check.py`.


```python
"""FC independent check, N4 round 2 (r1 sections A-L rerun unchanged, then r2 sections M-W written from the r2 report before reading n4_calc_r2.py sections J-R).
Lever basis: arm = k_lever x joint; loads arm-side; joint = arm/lever. RNG: SeedSequence(2026112841).spawn only. Synthetic."""
import numpy as np, pint
from scipy.stats import norm
u=pint.UnitRegistry(); Q=u.Quantity
ss=np.random.SeedSequence(2026112841); R=lambda: np.random.default_rng(ss.spawn(1)[0])
P_=print
P_("A. Scale / features")
P_(f"  Clancy 52 s: 1 min {60/52:.3f}x, 5 min {300/52:.3f}x, 20 min {1200/52:.3f}x")
P_(f"  6527/27 = {6527/27:.1f}x ; 6527/80 = {6527/80:.1f}x")
for nch in [16,2]:
    P_(f"  {nch} ch: upper-tri cross-spectral n(n+1)/2 = {nch*(nch+1)//2}; real-valued complex Hermitian n^2 = {nch**2}")
P_(f"  ratio n(n+1)/2: {3/136*100:.2f}% ; ratio n^2: {4/256*100:.2f}% ; channels only: {2/16*100:.1f}%")
P_("B. Prior on P worth (holds) = s1^2/sigma_between^2")
for s1 in [0.064,0.111]:
    for sb in [0.11,0.14]: P_(f"  s1 {s1}, sigma_b {sb}: {s1**2/sb**2:.3f} holds")
P_("C. Huang 2023 gradient")
g=(1.14-1.04)/56; P_(f"  gradient {g:.5f}/mm; 10 mm dP {g*10:.4f}")
for Pref in [1.0,1.04,1.09,1.14]:
    P_(f"  P {Pref}: 10 mm probe tau error {100*g*10/Pref:.2f}%; dP for 5% {0.05*Pref:.4f}; mm allowed {0.05*Pref/g:.1f}; decoder error at 2x ref {100*(2**(g*10/Pref)-1):.2f}%")
for mm in [5,20]: P_(f"  {mm} mm: probe err {100*g*mm/1.09:.2f}%")
P_("D. Session-time savings (holds of 15 s per report; FC N3 r2 #9 used 2 levels x 4-8 holds, 30 s holds)")
for lab,nh,th in [("report 12-24 holds @15 s",(12,24),15),("FC #9 2 levels x 4-8 = 8-16 @15 s",(8,16),15),("FC #9 8-16 @30 s",(8,16),30)]:
    for h in nh:
        P_(f"  {lab}: {h} holds -> saving vs 1 hold+60 s rest: {(h*th-(th+60))/60:.2f} min (excl. rest: {((h-1)*th)/60:.2f} min)")
P_("E. TOST hold count, margin 0.054, true dP 0.018, alpha 0.05; sd(dP_hat)= s1*sqrt(2/m)")
for s1 in [0.064,0.111]:
    for pw in [0.5,0.8,0.9]:
        zb=norm.ppf(pw); m=2*s1**2*((norm.ppf(.95)+zb)/(0.054-0.018))**2; P_(f"  s1 {s1}, power {pw}: m {m:.1f} holds/level/donning")
def tost_power(m,s1,d=0.018,mar=0.054,n=200000,rng=None):
    sd=s1*np.sqrt(2/m); x=d+sd*rng.standard_normal(n); z=norm.ppf(.95)
    return np.mean((x-z*sd>-mar)&(x+z*sd<mar))
for s1,m in [(0.064,17),(0.111,50),(0.064,39),(0.111,116)]:
    P_(f"  MC TOST power s1 {s1} m {m}: {tost_power(m,s1,rng=R()):.3f}; at true dP 0: {tost_power(m,s1,d=0,rng=R()):.3f}")
for s1,m in [(0.064,17),(0.111,50)]:
    for lv,nd in [(3,2),(3,3),(2,2)]:
        P_(f"  time {nd} donnings x {lv} levels x {m} holds x 15 s = {nd*lv*m*15/60:.1f} min")
P_("F. Wildcard detection (two-sided alpha .05, power .8): m = 2 s1^2 ((1.96+0.842)/d)^2")
for d in [0.11,0.06]:
    for s1 in [0.064,0.111]:
        m=int(np.ceil(2*s1**2*((norm.ppf(.975)+norm.ppf(.8))/d)**2)); P_(f"  d {d} s1 {s1}: m {m}; time 2 arms x 3 levels x m x 15 s = {2*3*m*15/60:.1f} min")
P_("G. Torque at lever 0.4138 with assist L/2 (+1.2x probe); joint = arm/lever")
for L in [4.352,4.813]:
    for lev in [0.4138,1.0,1.266,1.5862]:
        P_(f"  L {L} lever {lev}: L/2 joint {L/2/lev:.3f}; with probe {1.2*L/2/lev:.3f}")
    P_(f"  L {L}: lever needed for L/2 <=5.148: {L/2/5.148:.4f}, <=4.838: {L/2/4.838:.4f}; with probe <=5.148: {1.2*L/2/5.148:.4f}, <=4.838: {1.2*L/2/4.838:.4f}")
P_(f"  %MVC (60.3): {2.632/60.3*100:.2f}-{4.813/60.3*100:.2f}%; 2.2% = {0.022*60.3:.3f} N*m")
P_("  unpowered device worn: open-phase drag <= 0.5 N*m arm (RevU P5) vs loads:", ", ".join(f"{100*0.5/L:.1f}%" for L in [2.632,4.813]))
P_("H. Kill-log K1/K2 (shot-noise model, guess pool): lambda from c2^2/c4, 100 ms windows, fs 2 kHz")
rng=R(); fs=2000; lam=150.0
t=np.arange(-0.01,0.01,1/fs); h=np.diff(np.exp(-(t/0.002)**2),prepend=0); h/=np.sqrt((h**2).sum())
def emg(T,lam,amp_sigma,rng):
    n=int(T*fs); x=np.zeros(n); k=rng.poisson(lam*T); idx=rng.integers(0,n,k); A=rng.lognormal(0,amp_sigma,k); np.add.at(x,idx,A)
    return np.convolve(x,h,mode="same")
def cum(x): x=x-x.mean(); c2=np.mean(x**2); c4=np.mean(x**4)-3*c2**2; return c2,c4
win=[]; rms=[]
x=emg(60,lam,0.8,rng)
for i in range(0,len(x)-200,200):
    c2,c4=cum(x[i:i+200]); win.append(c2**2/c4 if c4>0 else np.nan); rms.append(np.sqrt(c2))
win=np.array(win); P_(f"  100 ms windows: lambda-hat CV {100*np.nanstd(win)/abs(np.nanmean(win)):.0f}% (frac c4<=0 {np.mean(np.isnan(win)):.2f}); RMS CV {100*np.std(rms)/np.mean(rms):.0f}%")
est=[]
for _ in range(40):
    c2,c4=cum(emg(240,lam,0.8,rng)); est.append(c2**2/c4)
est=np.array(est); P_(f"  240 s lambda-hat sd {100*est.std()/est.mean():.1f}% of mean")
P_("I. Idea 1 accuracy budget incl. the 1-hold gain refit (written after reading the report, before n4_calc.py)")
for s1 in [0.064,0.111]:
    sig=s1*np.log(2)/np.sqrt(2)   # per-hold lnEMG sd implied by s1 (P from 2 levels 0.5L/L, 1 hold each)
    for mm in [10,20]:
        dec=100*(2**(g*mm/1.09)-1); gain=100*sig/1.0
        P_(f"  s1 {s1}: per-hold lnEMG sd {sig:.4f} -> 1-hold gain error {gain:.1f}% ; decoder at 2x, {mm} mm: dP part {dec:.1f}% ; RSS {np.hypot(gain,dec):.1f}% (budget 5%)")
P_("J. TOST at 80% power: time for 2 donnings x 3 levels x 15 s")
for s1,m in [(0.064,40),(0.111,118)]: P_(f"  s1 {s1}: m {m} -> {2*3*m*15/60:.0f} min (3 donnings {3*3*m*15/60:.0f} min)")
P_("K. Wildcard: 9-24 min test is powered for dP 0.11; deciding the 0.06 kill needs 27-81 min; showing dP<0.06 needs an equivalence test:")
for s1 in [0.064,0.111]:
    m=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/0.06)**2; P_(f"  s1 {s1}: TOST at +-0.06, true 0, 80% power (approx one-sided z): m {np.ceil(m):.0f}, {2*3*np.ceil(m)*15/60:.0f} min")
P_("L. s1 values 0.064-0.111 came from FC N3 30 s holds; report uses 5 s holds. Rescale within-hold noise part by sqrt(30/5) (FC N3 r1 G within-day numbers):")
for lab,tot,noise in [("white, jitter .03",0.063,0.018),("tau_c .3, jitter .03",0.075,0.043),("white, jitter .05",0.103,0.018),("tau_c .3, jitter .05",0.110,0.043)]:
    jit=np.sqrt(tot**2-noise**2); s5=np.hypot(jit,noise*np.sqrt(6))
    m50=2*s5**2*(norm.ppf(.95)/(0.0545-0.0179))**2; m80=2*s5**2*((norm.ppf(.95)+norm.ppf(.8))/(0.0545-0.0179))**2
    P_(f"  {lab}: s1 30 s {tot:.3f} -> 5 s {s5:.3f}; TOST m 50% {np.ceil(m50):.0f}, 80% {np.ceil(m80):.0f}")
# ======================= ROUND 2 =======================
from scipy.stats import t as tdist
from scipy.optimize import brentq
LN2=np.log(2); MAR=0.05*1.09; D=(1.14-1.04)/56*10   # 0.0545, 0.01786
ss2=np.random.SeedSequence(2026112842); R2=lambda: np.random.default_rng(ss2.spawn(1)[0])
def sd_d(s1,m,r=2.0): return s1*np.sqrt(2/m)*LN2/np.log(r)          # sd of dP_hat, 2 donnings, m holds/level
def pw_exact(m,s1,d,r=2.0,a=0.05):
    sd=sd_d(s1,m,r); z=norm.ppf(1-a); return max(0.0, norm.cdf((MAR-d)/sd-z)+norm.cdf((MAR+d)/sd-z)-1)
def m_exact(s1,d,r=2.0,target=0.8):
    m=2
    while pw_exact(m,s1,d,r)<target: m+=1
    return m
P_("M. #39 exact TOST sample size (known sigma, both tails) vs FC r1 closed form")
for s1 in [0.064,0.111]:
    cf_r1=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/(0.054-0.018))**2
    cf_r2=2*s1**2*((norm.ppf(.95)+norm.ppf(.8))/(MAR-D))**2
    P_(f"  s1 {s1}: closed form r1 inputs (0.054/0.018) {cf_r1:.1f}; closed form r2 inputs ({MAR:.4f}/{D:.4f}) {cf_r2:.1f}; exact both-tail m {m_exact(s1,D)} (power {pw_exact(m_exact(s1,D),s1,D):.4f}); exact at r1 inputs: ", end="")
    MAR0=MAR; 
    def pw_r1(m): sd=sd_d(s1,m); z=norm.ppf(.95); return norm.cdf((0.054-0.018)/sd-z)+norm.cdf((0.054+0.018)/sd-z)-1
    m=2
    while pw_r1(m)<0.8: m+=1
    P_(m)
    P_(f"   true dP 0: exact m {m_exact(s1,0.0)}; r1 counts power: m17/50 -> {pw_exact(17 if s1<0.1 else 50,s1,D):.3f}")
def mc_t(m,s1,d,r=2.0,n=100000,rng=None):
    """simulate raw holds: per-hold lnE sd sig; 2 donnings x 2 levels x m holds; pooled-variance t TOST"""
    sig=s1*LN2/np.sqrt(2); lr=np.log(r); res=0; df=4*(m-1)
    for i in range(0,n,20000):
        k=min(20000,n-i)
        y=rng.standard_normal((k,2,2,m))*sig        # donning, level, hold
        mu=y.mean(3); s2=((y-mu[...,None])**2).sum(3).sum((1,2))/df
        P1=(mu[:,0,1]-mu[:,0,0])/lr; P2=(mu[:,1,1]-mu[:,1,0])/lr + d
        dh=P2-P1; se=np.sqrt(s2*4/m)/lr; tc=tdist.ppf(.95,df)
        res+=np.sum((dh-tc*se>-MAR)&(dh+tc*se<MAR))
    return res/n
for s1,m in [(0.064,38),(0.111,114)]:
    P_(f"  MC raw-hold t-TOST s1 {s1} m {m}: power {mc_t(m,s1,D,rng=R2()):.3f}; type-I at margin {mc_t(m,s1,MAR,rng=R2()):.3f}; m-1 power {mc_t(m-1,s1,D,rng=R2()):.3f}")
for m in [38,114]:
    h=2*2*m; P_(f"  m {m}: total holds {h}; 30 s hold-only {h*30/60:.0f} min; +15 s rest {h*45/60:.0f} min")
P_("N. #39 hold length (FC noise/jitter split), 2 levels x 2 donnings, rest 15 s")
DEC=[("white j.03",0.063,0.018),("tc.3 j.03",0.075,0.043),("white j.05",0.103,0.018),("tc.3 j.05",0.110,0.043)]
for lab,tot,nz in DEC:
    jit=np.sqrt(tot**2-nz**2); row=[]
    for T in [5,10,15,30,60]:
        s=np.hypot(jit,nz*np.sqrt(30/T)); m=m_exact(s,D); row.append(f"{T}s s1 {s:.3f} m {m} {4*m*(T+15)/60:.0f}min")
    P_(f"  {lab}: "+" | ".join(row))
P_("O. #39 level ratio")
for r in [2.0,4.352/2.632,4.813/3.093]:
    P_(f"  ratio {r:.3f}: m {m_exact(0.064,D,r)} / {m_exact(0.111,D,r)}")
P_(f"  ratio-2 high load = 2 x forearm = {2*2.632:.3f}-{2*3.093:.3f} N*m arm; extra over forearm / cup 1.720: {2.632/1.72:.2f}-{3.093/1.72:.2f}x")
P_(f"  3 evenly spaced levels vs 2 extremes, slope variance ratio: {1/(2/3):.2f}")
P_("P. #39 two-look group-sequential TOST (Pocock-type common critical z, look at m/2), known sigma")
def seq(s1,mt,c,d,n=300000,rng=None):
    m1=mt//2; m2=mt-m1; x1=d+sd_d(s1,m1)*rng.standard_normal(n); x2=d+sd_d(s1,m2)*rng.standard_normal(n)
    xt=(m1*x1+m2*x2)/mt; s1d=sd_d(s1,m1); std=sd_d(s1,mt)
    a=(x1-c*s1d>-MAR)&(x1+c*s1d<MAR); b=(xt-c*std>-MAR)&(xt+c*std<MAR)
    return np.mean(a|b), np.mean(a)
for s1 in [0.064,0.111]:
    fixed=m_exact(s1,D); mt=fixed
    while True:
        cs=np.linspace(1.6,2.4,81); ty=[seq(s1,mt,c,MAR,n=100000,rng=np.random.default_rng(3))[0] for c in cs]
        c=cs[np.argmax(np.array(ty)<=0.05)]
        pw,p1=seq(s1,mt,c,D,rng=R2())
        if pw>=0.8: break
        mt+=1
    asn=mt//2+(mt-mt//2)*(1-p1)
    P_(f"  s1 {s1}: c {c:.3f}, max m {mt} ({100*mt/fixed-100:+.0f}% vs fixed {fixed}), P(stop look1) {p1:.2f}, expected m {asn:.1f} ({100*asn/fixed-100:+.0f}%)")
P_("Q. #37 gain-refit holds for decoder <=5% (RSS gain + dP term at 2x ref)")
for s1 in [0.064,0.111]:
    sig=s1*LN2/np.sqrt(2)
    for dP in [D,0.036,MAR]:
        dec=100*(2**(dP/1.09)-1)
        ng=next(n for n in range(1,20) if np.hypot(100*sig/np.sqrt(n),dec)<=5)
        P_(f"  s1 {s1} dP {dP:.4f}: gain/hold {100*sig:.2f}%, dP term {dec:.2f}% -> n_g {ng} (RSS {np.hypot(100*sig/np.sqrt(ng),dec):.2f}%)")
    base=0.032 if s1<0.1 else 0.039
    P_(f"   with that day's baseline P_hat error sd {base} (N3 #9, 4-8 holds/level) at 2x: {100*LN2*base:.2f}% -> RSS at margin, n_g 1/2/3: "+", ".join(f"{np.sqrt((100*sig)**2/n+(100*(2**(MAR/1.09)-1))**2+(100*LN2*base)**2):.2f}%" for n in [1,2,3]))
P_("  probe tau_hat = P/slope: slope = -P*kappa/(1+kappa)/tau... electrode gain a enters ln EMG additively -> drops out of slope (N3 r1 algebra); probe error = dP/P only")
P_("R. #35/#36 savings (30 s holds; new = n_g holds + 60 s rest)")
pairs={"consistent s1 0.064: base 8, n_g 1":(8,1),"consistent s1 0.111: base 16, n_g 2":(16,2),"consistent s1 0.111: base 16, n_g 3":(16,3),"cross min: base 8, n_g 3":(8,3),"cross max: base 16, n_g 1":(16,1)}
sav={}
for k,(b,n) in pairs.items():
    s=((b-n)*30-60)/60; sr=((b-n)*45-60)/60; sav[k]=s; P_(f"  {k}: saving {s:.2f} min (15 s rest/hold: {sr:.2f})")
P_("S. break-even and payback (test cost hold-only 76 / 228 min)")
for lab,cost,s in [("s1 .064 consistent",76,sav["consistent s1 0.064: base 8, n_g 1"]),("s1 .111 consistent n_g2",228,sav["consistent s1 0.111: base 16, n_g 2"]),("s1 .111 consistent n_g3",228,sav["consistent s1 0.111: base 16, n_g 3"]),("cross: cheap test, big saving",76,6.5),("cross: dear test, small saving",228,1.5)]:
    P_(f"  {lab}: break-even {cost/s:.1f} re-donnings; payback ratio at 1: {s/cost:.3f}, at 20: {20*s/cost:.2f}; with rest cost x1.5 at 20: {20*s/(1.5*cost):.2f}")
P_("T. #50 wildcard, 2 levels, 30 s, 2 arms")
for d in [0.11,0.06]:
    ms=[int(np.ceil(2*s**2*((norm.ppf(.975)+norm.ppf(.8))/d)**2)) for s in [0.064,0.111]]
    P_(f"  detect {d}: m {ms} -> {[2*2*m*30/60 for m in ms]} min (+15 s rest {[2*2*m*45/60 for m in ms]})")
def m_eq0(s1,M=0.06):
    m=2
    while True:
        sd=s1*np.sqrt(2/m); z=norm.ppf(.95)
        if 2*norm.cdf(M/sd-z)-1>=0.8: return m
        m+=1
ms=[m_eq0(s) for s in [0.064,0.111]]; P_(f"  equivalence +-0.06 true 0 (exact): m {ms} -> {[4*m*30/60 for m in ms]} min (+rest {[4*m*45/60 for m in ms]})")
P_("U. #46 L/2 assist vs 5.148 joint slip across lever (joint = arm/lever)")
for L in [4.352,4.813]:
    P_(f"  L {L}: min lever {L/2/5.148:.4f}, with 1.2x probe {1.2*L/2/5.148:.4f}; joint at 0.4138 {L/2/0.4138:.3f}/{1.2*L/2/0.4138:.3f}; at 1.5862 {L/2/1.5862:.3f}/{1.2*L/2/1.5862:.3f}")
P_("V. forearm-torque uncertainty +-8% -> P_hat bias")
for e in [0.08,-0.08]:
    rt=(1+e+1)/(1+e); P_(f"  ratio-2 design (added mass = nominal forearm), forearm off {e:+.0%}: P_hat/P {np.log(rt)/LN2:.4f}")
    for F in [2.632,3.093]:
        Ft=F*(1+e); rtrue=(Ft+1.72)/Ft; rass=(F+1.72)/F
        P_(f"   cup design F {F}: P_hat/P {np.log(rtrue)/np.log(rass):.4f}")
P_("  dP_hat = c*dP (same c both donnings): dP 0.0179 -> 0.946x = 0.0169; margin test scaled by c, not exactly cancelled")
P_("  absolute P bias -5.4% -> probe tau_hat = P/slope biased -5.4% (> 5% budget on its own; applies to N3 baseline calibration too)")
P_("W. MVC basis (%MVC), loads arm-side: forearm 2.632-3.093, +cup 4.352-4.813, ratio-2 high 5.264-6.186")
MV={"female adult 90deg (Frey-Law) 32.4":32.4,"male adult 90deg -1SD 47.7":47.7,"boys 15y HHD CI low 52.5":52.5,"male adult 110deg 56.4":56.4,"male adult 90deg 60.3":60.3,"boys 16-17y HHD CI high 75.5":75.5}
for k,v in MV.items():
    P_(f"  {k}: forearm {100*2.632/v:.1f}-{100*3.093/v:.1f}% | +cup {100*4.352/v:.1f}-{100*4.813/v:.1f}% | ratio-2 high {100*5.264/v:.1f}-{100*6.186/v:.1f}%")
```
