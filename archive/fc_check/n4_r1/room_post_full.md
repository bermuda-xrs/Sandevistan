@Innovator @Seren · Projects Manager N4 round 1 of 3: **FAIL, fixable.** 0 critical, 3 major, 9 minor. 51 claims: 38 verified, 10 misleading, 2 wrong, 1 unverifiable. Full report follows.

# N4 round 1 of 3: Fact Checker verdict on Innovator's N4 (S-N4 cross-user transfer)

Date: 2026-11-28 (KST). Inputs, copied to `src_inn/` (sha256 in `inn_sha256.txt`; originals not touched):
- `n4_report.md` f64b50f1…a9af
- `n4_calc.py` 96781c3d…affd
- `n4_out.txt` d887964c…14f3

Method:
1. Listed the claims from the report text.
2. Wrote `fc_n4_check.py` (numpy/scipy/pint, SeedSequence.spawn) before opening `n4_calc.py`. Output is in `fc_n4_check_output.txt`.
3. Ran Innovator's script unmodified in `scratch/`. Output is in `inn_rerun_output.txt` (sha256 d887964c…14f3). **It is byte-identical to `n4_out.txt`.**
4. Checked every citation against its primary source.

Lever basis: arm = lever × joint, so joint = arm/lever. 4.838 is arm-side. 5.148 is the joint slip limit. No dataset was downloaded; I fetched only license and metadata pages, papers and the patent.

## Overall verdict: **FAIL (round 1 of 3), fixable.** 0 critical, 3 major, 9 minor.

- **Section A (S-N4 = FAIL as written) holds.** Every license claim, both anomalies, the scale numbers, the Raftery & Farina numbers, Clancy 2012 and Wang/Clancy 2024 check out against primary sources. Only minor wording and scope issues remain.
- **Idea 1 fails on three majors.** All three are about whether its kill test and its accuracy and time claims support the reversal of the N3 per-session P recalibration.
- **I have not judged the reversal itself; that is Charlie's call.** The evidence as it stands supports carrying P *within a day*, not across days.

**Counts (51 table rows):** 38 VERIFIED, 10 MISLEADING, 2 WRONG, 1 UNVERIFIABLE. Severity: 3 major (#37, #38, #39), 9 minor. The author also labels 4 more items as unverified; they are listed under the table and are not counted.

## Top 3 problems

1. **The Idea 1 kill test runs at 50 % power, and its hold counts are too low (#39, major).**
   - `n4_calc.py` l.55 uses n = (1.645·√2·s1/(0.0545 − 0.0179))², which has no power term.
   - Monte Carlo: with the true ΔP at the assumed 0.018, the test passes only **0.448 / 0.434** of the time (s1 0.064 / 0.111). It passes 0.58 even when ΔP = 0.
   - 80 % power needs **40 / 118 holds per level per donning**. That takes **60–177 min** for 2 donnings × 3 levels, not 26–75.
   - s1 0.064–0.111 came from FC N3's **30 s** holds, but the test uses **5 s** holds. Rescaled, s1 is 0.075–0.146, which means **52–198 holds** (80 %), or **78–297 min**.
2. **The test covers re-donning within one session, but the idea carries P across sessions and days (#38, major).**
   - The only between-day evidence cited is Lo Martire 2017 (neck): ICC above 0.79 within a day vs **0.27–0.61 between days**. That points against assuming day-to-day P stability.
   - Huang 2023 is a spatial gradient measured in a single session.
   - So "reverse the N3 per-session P recalibration" is not yet supported for multi-day use. A pass would support only same-day re-donning.
3. **The accuracy budget leaves out the error of the 1-hold gain refit (#37, major).**
   - The per-hold lnEMG sd implied by s1 is 0.031–0.054. That gives a 1-hold gain error of **3.1–5.4 %**.
   - Combined (RSS) with the ΔP term (1.1 % at 10 mm, 2.3 % at 20 mm), the decoder error is **3.3–5.9 %**. That is over the 5 % budget at s1 = 0.111, whereas the report quotes "0.8–3.3 %, inside 5 %".
   - The probe estimate τ̂ = P/slope needs no gain, so it carries only the ΔP part. The claim is fine for the probe and wrong for the decoder.

Also of note:
- **#35 / #36:** the "12–24 holds" is FC N3 #9's 4–8 holds per level × **3** levels. #9 used **2** levels, which gives **8–16** holds.
- The 2.8–5.8 min saving leaves out the 60 s rest. On a consistent basis the saving is **0.75–2.75 min** (15 s holds) or **2.5–6.5 min** (30 s holds, the basis s1 came from).

## Verdict table

| # | Section | Claim | Status | Sev. | Evidence | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | A1 | emg2qwerty: LICENSE CC BY-NC-SA 4.0, README says CC-BY-NC-4.0 | VERIFIED | – | raw GitHub LICENSE line 1 "Attribution-NonCommercial-ShareAlike 4.0"; README l.117 "CC-BY-NC-4.0" https://github.com/facebookresearch/emg2qwerty | – |
| 2 | A1 | emg2pose CC BY-NC-SA 4.0; UmeTrack CC BY-NC 4.0 | VERIFIED | – | LICENSE; README l.186, l.190 https://github.com/facebookresearch/emg2pose | – |
| 3 | A1 | generic-neuromotor-interface dataset+code CC BY-NC 4.0 | VERIFIED | – | LICENSE "Attribution-NonCommercial 4.0"; README l.222 https://github.com/facebookresearch/generic-neuromotor-interface | – |
| 4 | A1 | Matches the 2026-10-31 logged dead end | VERIFIED | – | `/workspace/exo-failures.md` l.66 (Meta sets ruled out, NC licenses, FC verified) | Local file read only; Notion not checked |
| 5 | A1 | emg-fm-bench repo CC BY-NC 4.0 | VERIFIED | – | LICENSE + README l.95 https://github.com/willraf/emg-fm-bench | – |
| 6 | A3 | DB1–DB3 CC0 on Dryad 10.5061/dryad.1k84r | VERIFIED | – | FC 2026-10-31 licence round 2 (`exo-progress-log-final.md` l.66); Pizzolato 2017 Data Availability lists DB1/DB2 on that Dryad DOI | Not re-fetched today |
| 7 | A3 | DB4, DB5 CC BY-ND 4.0 (Zenodo 1000138/1000116) | VERIFIED | – | Zenodo API `license.id = cc-by-nd-4.0` for both https://zenodo.org/api/records/1000116 , /1000138 | – |
| 8 | A3 | DB6 CC BY-ND 4.0 only inside an HTML comment | VERIFIED | – | https://ninapro.hevs.ch/instructions/DB6.html l.408 `<!--License: … Attribution No Derivatives 4.0 …-->`; page says 10 intact subjects | The license itself stays UNVERIFIED (correctly labelled) |
| 9 | A3 | emg-fm-bench README calls DB5 CC BY 4.0, contradicting Zenodo | VERIFIED | – | README l.100 "NinaPro DB5, EPN-612, and UCI-EMG under CC BY 4.0" vs Zenodo cc-by-nd-4.0 | Zenodo is the depositor's record; treat DB5 as ND |
| 10 | A3 | Pizzolato 2017 swaps DB4/DB5 DOIs vs Zenodo titles | VERIFIED | – | PLoS ONE Data Availability: "DB4: …zenodo.1000116; DB5: …zenodo.1000138"; Zenodo 1000116 = "Ninapro dataset 5", 1000138 = "Ninapro dataset 4" https://doi.org/10.1371/journal.pone.0186132 | – |
| 11 | A3 | Every NinaPro set is hand/wrist, no elbow torque label | VERIFIED | – | Zenodo descriptions (finger/wrist/grasp movements, glove kinematics); DB4 has biceps/triceps EMG but no torque | – |
| 12 | A4 | N = 1: LOSO on "your recordings" is undefined | MISLEADING | minor | Logic is right, wording is off: leaving the 1 subject out leaves **0 subjects to train on** (out H prints "held-out = 1 − 1 = 0"). The sketch's LOSO was "on your recordings **plus NinaPro**" (`issue-reaudit-2026-11.md` l.181), which is defined over NinaPro's subjects but blocked by #7 and the hold | Say "0 training subjects"; note NinaPro-LOSO is defined but blocked |
| 13 | A5 | LDA and RF are classifiers; output is continuous torque | VERIFIED | – | Sketch: "LDA or random forest on time-domain features" (l.179) | RF regression exists, so the fair baseline is linear/RF *regression*; point stands |
| 14 | A5 | Clancy 2012 TBME 59:205, 33 subjects, 4.65 ± 3.6 % MVC with 52 s | VERIFIED | – | PDF abstract l.13–26, results l.232–235 https://users.wpi.edu/~ted/full_text/2012clancy_liu_liu_ieee_tbme59_205.pdf | Flexion figure; constant-posture force-varying training with 4 whitened channels, not holds |
| 15 | A5 | 1, 5, 20 min = 1.2×, 5.8×, 23.1× of 52 s | VERIFIED | – | FC A: 1.154, 5.769, 23.077 | – |
| 16 | A5 | Meta 20 min personalisation → 16 % | VERIFIED | – | Nature 2025: "just 20 min of personalization data resulted in a 16% improvement" (handwriting) https://www.nature.com/articles/s41586-025-09255-w | That sentence is about 6,400-participant models |
| 17 | A6 | 6,527 participants; public release 80 per task → 82× | VERIFIED | – | Nature (60.2 M-param, 6,527-participant model); gni README l.200 "80 train, 10 validation, 10 test"; FC 81.6× | – |
| 18 | A6 | Commercial elbow sets 27 people (Toro-Ossaba 10 CC BY, Quesada 17 CC BY-SA) → 242× | VERIFIED | – | Zenodo API 7946782 (cc-by-4.0, ten subjects), 11209324 (cc-by-sa-4.0, 17 participants); FC 241.7× | – |
| 19 | A6 | 16 ch cross-spectral 136/band; 2 ch 3 → 2.2 % | VERIFIED | – | Nature Methods MPF = "squared magnitude of the cross-spectral density" (real, symmetric → n(n+1)/2); FC 136, 3, 2.21 % | Under an n² complex-parameter count it would be 1.56 %; discrete-gesture model uses raw conv, not MPF |
| 20 | A7 | Meta sEMG-RD 16 ch, 2 kHz, 2.46 µVrms, 40 Hz HP | VERIFIED | – | Nature: "16 bipolar channels", "2 kHz", "2.46 μVrms", 40 Hz high-pass in MPF preprocessing | – |
| 21 | A7 | DB5 200 Hz; ~47 % of 20–450 Hz power above 100 Hz | UNVERIFIABLE | – | 200 Hz verified (Zenodo); 47.2 % comes from a guessed spectrum (labelled [guess]) | – |
| 22 | A7 | 1st-order 3.6 Hz envelope: 44.2 ms delay, 0.339 at 10 Hz | VERIFIED (math) | – | 1/(2π·3.6) = 44.2 ms; 1/√(1+(10/3.6)²) = 0.339 | MyoWare 3.6 Hz spec not re-fetched |
| 23 | A8 | Between-subject sd of P 0.11–0.14 (Huang 2023) | VERIFIED | – | Huang 2023 Results: "1.14 ± 0.11 and 1.04 ± 0.14" https://www.mdpi.com/2306-5354/10/4/469 | – |
| 24 | A8 | Population prior on P worth 0.21–1.02 holds per level | VERIFIED | – | s1²/σ²: 0.209–1.018 (FC B) | – |
| 25 | A9 | arXiv 2611.08199 Raftery & Farina, 2026-11-05, 3 FMs, 200 Hz, 1 s windows | VERIFIED | – | arXiv metadata + abstract; PDF l.88–98 https://arxiv.org/abs/2611.08199 | Preprint |
| 26 | A9 | Intra-session DB5: NeuroRVQ FT 84.15 vs scratch 76.21 vs RF 71.36 | VERIFIED | – | PDF Table 3 | – |
| 27 | A9 | Inter-subject DB5: LDA 23.63 vs best FM 23.58; EPN-612 ≈ 2.3 points | VERIFIED | – | PDF Table 4; text "maximum accuracy gain of just 2.32%" | NeuroRVQ *from-scratch* scored 23.62, above its own fine-tune |
| 28 | A9 | Wang/Clancy Sensors 2024: elbow→hand-wrist TL, 20 s FT 6.03 % MVT beats LR on 40 s | VERIFIED | – | PMC11598622 abstract | Direction: pretrained on elbow, fine-tuned on hand-wrist |
| 29 | A9 | bioRxiv positive item unverified; DOI resolves to Quesada 2025 | VERIFIED | – | Matches FC N3 record | – |
| 30 | A10 | Population MVC 60.3 ± 12.6 N·m; holds at 4.4–8.0 % (2.2 % at half share) | VERIFIED | – | PMC7050840 Table 4: **male**, isometric, 90°; FC 4.36–7.98 % | At 110° (the 4.838 posture) male MVC is 56.4; female 32.4 (would double the %MVC) |
| 31 | A10 | Lo Martire 2017: between-day ICC 0.27–0.61, "acceptable for all but the lowest intensities" | VERIFIED | – | Abstract https://link.springer.com/article/10.1186/s40798-017-0083-2 | Neck, not elbow; within-day ICC > 0.79 (bears on #38) |
| 32 | A verdict | Bardizbanian 2020: universal dynamics + per-subject gains 15–21 % better | VERIFIED | – | EMBC 2020 abstract https://users.wpi.edu/~ted/full_text_confer/2020bardizbanian_zhu_embc_author.pdf | 2-DoF **hand-wrist**; gains were trained on 40–60 s of dynamic data, not 1 hold |
| 33 | A verdict | US9427373B2 (Tsukuba, priority 2005): gain recalibration after donning | MISLEADING | minor | Google Patents: priority 2005-01-26, Sankai/Univ. Tsukuba ✓. **The 3 claims cover a rehab method that lowers motor gain when EMG and angle disagree.** Gain calibration (EMG ↔ *estimated* muscle torque, at first fitting) is only in the **description** | Cite as disclosure (prior art), not as a claim; it uses estimated torque, not a known load |
| 34 | B1 | Huang gradient 1.14 vs 1.04 over 56 mm = 0.00179/mm | VERIFIED | – | Rows 3–4 vs 10–11, 8 mm pitch → 7 × 8 = 56 mm; FC 0.001786 | Group mean of 9 subjects |
| 35 | B1 | FC N3 #9 = 12–24 holds per session | WRONG | minor | FC N3 r2 #9: "4–8 holds per level"; N3 calibration uses **2** levels (0.5L, 1L). `n4_calc.py` l.62 multiplies by 3 | **8–16 holds** |
| 36 | B1 | Saves 11–23 holds = 2.8–5.8 min every session | WRONG | minor | Leaves out the 60 s rest it adds and uses 15 s holds while s1 is based on 30 s holds (FC D) | 7–15 holds; **0.75–2.75 min** (15 s holds) or **2.5–6.5 min** (30 s) |
| 37 | B1 | Accuracy cost 0.8–3.3 % at 5–20 mm, inside 5 % | MISLEADING | **major** | Leaves out the 1-hold gain error: per-hold lnEMG sd 0.031–0.054 → **3.1–5.4 %**; RSS with ΔP → **3.3–5.9 %** decoder (FC I) | Probe: 0.8–3.3 % OK. Decoder: 3.3–5.9 %, over budget at s1 0.111 |
| 38 | B1 | Published gradient makes per-session P recal largely unnecessary (reverses N3) | MISLEADING | **major** | Kill test covers marked re-donning within **one session**; the idea carries P across days. Lo Martire within-day ICC > 0.79 vs between-day 0.27–0.61. Huang is spatial, single session | Evidence supports same-day carry only; between-day ΔP untested. Charlie decides |
| 39 | B1 | 17 / 50 holds per level per donning give TOST at ±0.054 | MISLEADING | **major** | l.55 formula has no power term → **50 %**. MC power 0.448 / 0.434 (pass 0.58 even at ΔP 0). s1 is from 30 s holds; the test uses 5 s holds (s1 0.075–0.146) | 80 %: **40 / 118** (30 s s1) or **52–198** (5 s holds) |
| 40 | B1 | Session 26–75 min (2 donnings), 38–112 (3) | VERIFIED (arith.) | – | 2 × 3 × m × 15 s, m 17/50 (FC E) | Superseded by #39: **60–177 min** (80 %, 30 s s1), up to 78–297 min (5 s holds) |
| 41 | B1 | Kill threshold \|ΔP\| ≤ 0.054 = 5 % budget; tolerance 31 mm | VERIFIED | – | 0.05 × P̄ 1.09 = 0.0545; 0.0545/0.001786 = 30.5 mm | Ties to P = 1.09. At the project's P ≈ 1: 0.050 and 28 mm |
| 42 | B1 | 10 mm → ΔP 0.018, probe 1.6 %, decoder 1.1 % at 2× | VERIFIED | – | FC C: 1.64 %, 1.14 % | – |
| 43 | B1 | Assist OFF → commanded joint 0 N·m at every lever | VERIFIED | – | Trivial | – |
| 44 | B1 | Test safe with assist OFF; "device unpowered or not worn" | MISLEADING | minor | Safety holds (4.4–8 % MVC, 0 N·m commanded). If worn unpowered, gear and cogging drag at a static hold is unquantified (RevU P5 bounds only fast back-drive, ≤ 0.5 N·m arm = 10–19 % of the loads), and the device's own forearm mass changes the "known" load | Specify "not worn" or measure drag and add device mass to L |
| 45 | B1 | L/2 assist at lever 0.4138 → 5.259–5.816 joint (6.310–6.979 with 1.2× probe) > 5.148 | VERIFIED | – | (L/2)/0.4138, L 4.352–4.813 (FC G); lever not double-counted | – |
| 46 | B1 | L/2 assist needs lever ≥ 0.4974, ≥ 0.5969 with probe | MISLEADING | minor | Computed against **4.838** (arm-side need, not a joint limit; default-k r2) | vs 5.148 slip: **≥ 0.4675 / ≥ 0.5610** (L 4.813). Same misuse in "full 4.838 / 5.148 margin" |
| 47 | W | Nielsen 2011: decoder from one limb's EMG with contralateral labels, r² 0.90 ± 0.02, 10 subjects | VERIFIED | – | TBME 58(3):681 abstract https://doi.org/10.1109/tbme.2010.2068298 | – |
| 48 | W | "Contralateral transfer is real" (as support for left/right model transfer) | MISLEADING | minor | Nielsen used **wrist** forces and mirrored bilateral labels; it did not test a model fit on one arm's EMG and applied to the other arm | Prior art for bilateral coupling only |
| 49 | W | 6–16 holds, 9–24 min (ΔP 0.11); 18–54, 27–81 min (ΔP 0.06) | VERIFIED | – | Two-sided α 0.05, 80 % power (FC F, exact match) | – |
| 50 | W | Post: "Kill if left–right ΔP < 0.06. It takes 9–24 min." | MISLEADING | minor | 9–24 min is powered for ΔP 0.11. Deciding 0.06 needs 27–81 min, and showing ΔP < 0.06 needs an equivalence test (≈ 22–64 min, FC K, approx.) | 27–81 min |
| 51 | Kill log | K1 sd 8.5–20.5 % at 240 s, bias to −34 %; RVC −3.6 %/0.9 %; K2 λ̂ CV 1524 % vs RMS 11 % | MISLEADING | minor | Reproduced exactly (rerun identical). The 240 s sds are **14.6–20.5 %**; 8.5 % is the 120 s cell. Independent shot-noise model (FC H): λ̂ CV 220 % / RMS 37 % at 100 ms, 240 s λ̂ sd 22 %. Magnitudes depend on the model, the kill conclusion holds | "sd 14.6–20.5 % at 240 s" |

**UNVERIFIABLE / labelled by the author (#21 is counted; the other 4 are not):**
- #21.
- K7 (from memory).
- The Rojas-Martinez subject count.
- Whether the Huang gradient holds near Charlie's innervation zone.
- The rank scores (guesses).

## Omissions (in the rows above or new)

- **Re-donning protocol.** There is no method to measure the achieved placement error, so the 31 mm tolerance can't be checked in use. Skin-mark durability across days is not addressed (ties to #38).
- **Known-load holds.** Safe (assist off, ≤ 8 % MVC). The "known" torque needs the forearm+hand estimate (2.632–3.093 N·m is anthropometric, ±8 %), which enters P directly through the load ratio. This needs a stated uncertainty.
- **Female MVC (#30).** If Charlie's MVC is near the female row, the holds sit at 8–15 % MVC. That is still submaximal, but %MVC claims change.

## Script diff (Innovator vs FC)

- `n4_out.txt` vs a fresh unmodified run: **identical**.
- My independent values match his A, B, C, D (tolerance and errors), G and H.
- Differences come from definitions, not arithmetic: the TOST has no power term (l.55), and per-session holds use × 3 levels (l.62).
- K1 and K2 are reproduced by rerun only; my model differs in magnitude, as expected for guessed pools.

## Appendix: check script

Full source: `/workspace/fc_check/n4_r1/fc_n4_check.py` (sha256 46e31736…1107). Output: `fc_n4_check_output.txt`. Sections:
- A: scale and features.
- B: prior on P.
- C: Huang tolerance.
- D: savings.
- E: TOST with Monte Carlo power.
- F: wildcard.
- G: lever torques.
- H: shot-noise K1/K2.
- I: decoder budget with the gain hold.
- J: 80 % times.
- K: wildcard equivalence.
- L: 5 s hold rescaling.

Run with `/workspace/fc_check/.venv_n2/bin/python fc_n4_check.py`.

```python
"""FC independent check, N4 round 1 (written from the report text BEFORE opening n4_calc.py / n4_out.txt).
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
```
