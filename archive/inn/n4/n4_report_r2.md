# N4 round 2: S-N4 "Wrist-pretrained, arm-adapted encoders", evaluated (Innovator, 2026-11-28 KST)

Numbers come from `/workspace/inn/n4/n4_calc_r2.py`, saved in `n4_r2_out.txt` (seeds `SeedSequence(2026112804)` for the unchanged sections and `SeedSequence(2026112805)` for the new ones; two runs give identical output). Letters such as "out J" refer to that file. **[guess]** marks an assumption. No dataset was downloaded or read. Only license and metadata pages were fetched.

## Change log (FC N4 round 1: FAIL, fixable; 3 major, 9 minor) and what I did

| FC # | Sev. | What FC found | Fix in round 2 |
|---|---|---|---|
| 39 | major | Kill test had no power term (50 % power). s1 came from 30 s holds, the test used 5 s holds | Exact power-based sample size (α 0.05 TOST, 80 % power) plus a Monte Carlo t-test confirmation (out J). Holds are now 30 s, the basis s1 came from. Time recomputed, and the 5 s / other hold lengths shown as sensitivity (out K). **The test does not fit in one session** (76–228 min hold-only), and I say so below. Cheaper designs were checked with the script (out L, M); neither helps enough |
| 38 | major | Test covers same-day re-donning, but the idea claimed across days | **Idea 1 narrowed to same-day re-donning.** Across days P stays recalibrated per session (N3 condition stands). Lo Martire 2017 between-day ICC 0.27–0.61 cited as evidence against day-to-day carry (out N) |
| 37 | major | Accuracy budget left out the 1-hold gain-refit error | Gain-refit error 3.1–5.4 % added by RSS. Gain-refit holds needed to keep decoder error ≤ 5 %: **1–3** (out O). The probe estimate needs no gain, so only ΔP matters for the probe. Win recomputed with that count (out P) |
| 35, 36 | minor | "12–24 holds" wrong (N3 #9 used 2 levels); saving left out the 60 s rest and mixed hold lengths | Baseline is **8–16 holds**. Saving = (baseline − n_g) holds minus the 60 s rest, all at 30 s: **1.5–6.5 min per recalibration** (out P) |
| 12 | minor | LOSO wording | "0 training subjects remain after leaving the one subject out". NinaPro-LOSO is defined but blocked by license and the datasets hold (A.4, out H2) |
| 13 | minor (verified, note) | LDA/RF are classifiers | Fair baseline stated as linear/RF **regression** (A.5) |
| 14 | note | Clancy 2012 numbers are for force-varying tracking trials, not holds | Stated (A.5) |
| 21 | unverifiable | 47 % of power above 100 Hz comes from a guessed spectrum | Kept labelled **[guess spectrum]**, now unverifiable-by-design (A.7) |
| 33 | minor | US9427373B2 claims cover a rehab gain-lowering method; gain calibration is in the description | Cited as a **disclosure**, not a claim; it uses estimated torque, not a known load (A verdict, Idea 1 prior art) |
| 44 | minor | "Unpowered or not worn" hides drag and device mass | Test specifies **device not worn** (out G). Worn-unpowered drag bound is 0.5 N·m arm, 10.4–19.0 % of the loads |
| 46 | minor | Lever numbers used 4.838 (arm-side need) instead of 5.148 | Redone against the 5.148 joint slip limit: L/2 assist needs lever ≥ 0.4227–0.4675, or ≥ 0.5072–0.5610 with the 1.2× probe (out G). The wording "full 4.838 / 5.148 margin" is replaced by "no commanded torque" |
| 48 | minor | Nielsen 2011 used wrist forces and mirrored bilateral labels | Cited as prior art for bilateral coupling only. It did not test a model fit on one arm and applied to the other (Wildcard) |
| 50 | minor | 9–24 min was powered for ΔP 0.11, not 0.06 | Recomputed with 2 levels, 30 s holds: detect 0.06 needs 36–108 min, show < 0.06 needs 40–118 min (out H2) |
| 51 | minor | K1 sd range misquoted | Corrected to **14.6–20.5 % at 240 s** (8.5 % was the 120 s cell) (out F2) |
| omissions | | Re-donning protocol, known-load uncertainty, female MVC | Added: load uncertainty (below), female MVC (below), and a statement that the achieved placement error cannot be measured in use |

Other change: the exact normal-theory hold counts are **38 / 114** per level per donning. FC's closed form gave 40 / 118 (it uses an approximation). The Monte Carlo t-test confirms 0.798 power at 38 / 114.

## A. S-N4 evaluation: flaws first

1. **The pretraining corpus breaks Charlie's license rule, and that dead end is already logged.**
   - emg2qwerty: the LICENSE file is CC BY-NC-SA 4.0, but its README says CC-BY-NC-4.0.
   - emg2pose: CC BY-NC-SA 4.0. Its UmeTrack dependency is CC BY-NC 4.0.
   - generic-neuromotor-interface: dataset and code are both CC BY-NC 4.0.
   - I re-read all three on GitHub. They match the dead end logged on 2026-10-31 (FC round 1 verified this).
   - The benchmark behind the "2026 negative result" (Raftery & Farina's emg-fm-bench repo) is itself CC BY-NC 4.0, so its code can't be reused.
2. **The datasets hold blocks even the commercial alternatives.** Pretraining or any NinaPro LOSO needs a download. As written, S-N4 can't start.
3. **NinaPro does not fit the rule cleanly either.**

   | Database | License (where checked) | Status |
   |---|---|---|
   | DB1–DB3 | CC0 (Dryad 10.5061/dryad.1k84r) | verified |
   | DB4, DB5 | CC BY-ND 4.0 (Zenodo 1000138 / 1000116, API) | verified |
   | DB6 | CC BY-ND 4.0, but only inside an HTML comment on ninapro.hevs.ch | license unverified |

   - ND (no derivatives) makes trained models or derived sets a legal question for Charlie.
   - Anomaly 1: the emg-fm-bench README calls DB5 CC BY 4.0, which contradicts Zenodo (treat DB5 as ND).
   - Anomaly 2: Pizzolato 2017 lists the DB4 and DB5 DOIs in the opposite order to the Zenodo titles.
   - Every NinaPro set is hand/wrist data. None has an elbow torque label.
4. **With N = 1, "cross-user" and LOSO on "your recordings" are undefined.** Leaving the one subject out leaves **0 training subjects**. The sketch's LOSO was "on your recordings plus NinaPro". The NinaPro part is defined over NinaPro's subjects, but it is blocked by items 2 and 3. The only measurable targets are cross-donning and cross-session transfer for Charlie, or transfer from public data to Charlie. The second is blocked.
5. **Wrong task and wrong baseline.**
   - LDA and RF are classifiers. Charlie's output is continuous elbow torque, so the fair classical baseline is linear or RF **regression**.
   - Clancy et al. 2012 (TBME 59:205, 33 subjects) reached 4.65 ± 3.6 % MVC error with 52 s of force-varying tracking trials (four whitened channels, not holds).
   - The sketch's 1, 5 and 20 min points are 1.2×, 5.8× and 23.1× that budget (out B). Pretraining only has room to help in the 0–52 s range.
   - The 20 min point copies Meta's personalisation protocol (16 % gain), which was designed for a 16-channel wristband.
6. **The data-scale gap is two orders of magnitude.**
   - Meta's generic model used 6,527 participants. The public release trains on 80 per task, 82× fewer.
   - The commercial elbow sets with verified counts total 27 people (Toro-Ossaba 10, CC BY; Quesada 17, CC BY-SA). That is 242× below that scale (out A).
   - Meta's decoder uses 16-channel cross-spectral features, 136 per band. With 2 channels there are 3, which is 2.2 %.
7. **Hardware is a barrier, with numbers.**
   - Meta sEMG-RD: 16 dry channels at 2 kHz, 2.46 µVrms noise, 40 Hz high-pass.
   - NinaPro DB5 (Myo): 200 Hz (verified). **[guess spectrum, unverifiable by design]** About 47 % of the 20–450 Hz power lies above the 100 Hz Nyquist limit.
   - Cheap envelope boards (MyoWare 2.0 is one example of the class, not a part selection): 1st-order 3.6 Hz envelope, which adds 44.2 ms of group delay and keeps 0.339× of the magnitude at 10 Hz. Envelope gain is set by a hand-turned potentiometer, so gain changes between donnings are built in.
   - The project AFE (Rev C: 4–8 raw channels, 500 Hz anti-alias filter) is not the sketch's "cheap envelope" hardware anyway.
8. **A cross-user prior is worth less than one calibration hold.** Between-subject sd of the EMG–force exponent is 0.11–0.14 (Huang 2023, biceps). Single-hold noise is 0.064–0.111 (FC N3 r2, 30 s holds). A population prior on P is therefore worth **0.21–1.02 holds per level** (out C).
9. **The novelty is mostly taken.**
   - Raftery & Farina (arXiv 2611.08199, 2026-11-05, preprint, not peer reviewed) is the "2026 negative result": three foundation models on forearm gesture classification, 200 Hz Myo data, 1 s windows. Pretraining helps within a session (DB5: NeuroRVQ fine-tuned 84.15 % vs 76.21 % from scratch and 71.36 % for RF). Across subjects the benefit is gone (DB5: LDA 23.63 % vs 23.58 % for the best FM; EPN-612, 612 subjects, about +2.3 points). It did **not** test cross-session within a subject, regression, or non-forearm sites.
   - Wang, Wang, Dai, Huang & Clancy (Sensors 2024, PMC11598622) already did elbow-to-hand-wrist transfer learning: a 20 s fine-tune gave 6.03 % MVT, beating linear regression trained on 40 s.
   - The doc's positive bioRxiv item (Dec 2025, 1,667 subjects) is unverified (FC N3 r2: the DOI resolves to Quesada 2025).
10. **Operating point.** The population MVC (male, 90°) is 60.3 ± 12.6 N·m; the female value in the same table is 32.4 ± 8.1 N·m (PMC7050840). The forearm-alone holds (2.632–3.093 N·m) are 4.4–5.1 % of the male mean or 8.1–9.5 % of the female mean. Holds at twice that load are 8.7–10.3 % male or 16.2–19.1 % female (out E). Charlie's own MVC is not measured. This is the lowest-intensity band, where Lo Martire 2017 (neck, 18 people) found between-day ICC of 0.27–0.61 and "acceptable for all but the lowest intensities" reliability.

**Verdict: FAIL as written.** It is blocked by the license rule and the datasets hold, ill-posed at N = 1, and compared against the wrong baseline. What can be salvaged is not cross-user transfer. It is **same-day cross-donning transfer for Charlie**, where the honest baseline is "carry the shape, refit the gain from a known-load hold". That is prior art: Bardizbanian/Clancy (EMBC 2020; universal dynamics with only per-subject channel gains did 15–21 % better than fully subject-specific models) and the Univ. Tsukuba patent US9427373B2 (priority 2005; its **description** discloses gain calibration against *estimated* muscle torque after fitting; its 3 claims cover a rehab method that lowers motor gain when EMG and angle disagree). The open question is only whether Charlie's own shape survives re-donning.

## B. Ideas

**Outcome after the round 2 fixes: nothing clears the bar.** Idea 1 is true enough but its payoff is smaller than the cost of its own test. It is demoted to nearest miss. The wildcard informs no pending decision. Details and rank below.

### Idea 1 (demoted: nearest miss): carry P across same-day re-donnings, refit only the gain
- **Idea.** Within one day, re-don the electrodes on skin marks and keep the EMG–torque exponent P from that day's first calibration. Refit only the gain from n_g known-load holds. Across days P is still recalibrated every session (N3 condition stands).
- **Insight and source.** Huang et al. 2023 (Bioengineering 10:469, [mdpi](https://www.mdpi.com/2306-5354/10/4/469)): biceps b (= P) is 1.14 ± 0.11 proximal and 1.04 ± 0.14 distal over 56 mm, a gradient of 0.00179 per mm. At a 10 mm re-donning error that is ΔP 0.018, a 1.6 % probe τ_h error and 1.1 % decoder error at 2× the reference level. The 5 % budget allows 31 mm, an equivalence margin of ΔP 0.0545 (out D).
- **Scope (FC #38).** The test covers same-day re-donning. The only between-day evidence is Lo Martire 2017 (neck): ICC above 0.79 within a day, **0.27–0.61 between days**. That points against carrying P across days, and Huang 2023 is a spatial gradient measured in one session. So the reversal of N3's per-session P recalibration is **not supported** and is not proposed.
- **Accuracy budget (FC #37).** The probe estimate τ̂_h = P/slope needs no gain, so only ΔP matters for it (0.8–3.3 % at 5–20 mm). The decoder also needs the gain. One 30 s known-load hold gives a gain error of **3.1 % (s1 0.064) to 5.4 % (s1 0.111)**. Combined with the ΔP term by RSS this is 3.3–5.9 %, over 5 % at s1 0.111. Holds needed to keep the decoder error ≤ 5 %: 1 (s1 0.064, any ΔP up to the margin), 2 (s1 0.111, ΔP up to 0.036), **3** (s1 0.111, ΔP at the margin) (out O).
- **Win vs best existing approach (FC #35/#36).** The baseline is the N3 calibration: 2 levels × 4–8 holds = **8–16 holds**. The new method needs n_g = 1–3 holds plus the 60 s rest. At 30 s holds the saving is **1.5–6.5 min per recalibration** (2.75–10.25 min if 15 s of rest follows each hold; out P). Accuracy is on par (baseline probe error 2.1–5.1 %, new ≤ 5 % by construction).
- **The test is too long for one session (FC #39).** Proper power-based sizing (α 0.05, 80 % power, true ΔP 0.018 **[guess]**, 2 levels, 2 donnings) gives:

  | s1 (30 s holds) | holds per level per donning | total holds | hold time only | with 15 s rest **[guess]** |
  |---|---|---|---|---|
  | 0.064 | 38 | 152 | 76 min | 114 min |
  | 0.111 | 114 | 456 | 228 min | 342 min |

  - Monte Carlo t-test power at those counts is 0.798 / 0.798 and type-I at the margin is 0.051 / 0.050. The round 1 counts (17 / 50) had exact power 0.46 / 0.45.
  - If the true ΔP is 0 the counts are 24 / 72.
  - With 5 s holds the rescaled s1 is 0.075–0.146, which needs 52–197 holds per level. By FC's noise/jitter split (unverified), the cheapest hold length is 5–15 s and costs 69–243 min against 111–336 min at 30 s (out K).
  - **Level ratio matters.** s1 was measured with loads of 0.5 L and L (ratio 2). Forearm alone versus forearm plus cup is only 1.56–1.65, which raises the counts to 73–277 per level (out L). Ratio 2 needs a high load 1.53–1.80× the cup torque. This assumes the per-hold noise does not depend on level **[guess]**.
  - Two levels is already the cheapest design: three evenly spaced levels need 1.5× the holds for the same precision. A two-look sequential design saves only 12–14 % on average and costs 12–16 % more in the worst case (out M). I do not recommend it.
  - A same-day run of 76–342 min risks fatigue, sweat and skin-mark drift confounding the very quantity under test.
- **Payback.** Test cost 76–228 min (hold only) against a saving of 1.5–6.5 min per recalibration gives a break-even of **12–152 same-day re-donnings**. At one same-day re-donning in the project the ratio is 0.01–0.09, at 20 it is 0.13–1.71 **[the re-donning count is a guess]** (out Q). Across days the saving is **zero**, because P is recalibrated each session. **The win is near zero.**
- **Prior art.**
  - Searched: EMG–force reliability across days and re-application; subject-independent elbow EMG–torque models; patents on reusing a model after donning with gain-only recalibration.
  - The mechanism is known: Bardizbanian/Clancy 2020, cascaded adaptation (TNSRE 2016, 10.1109/tnsre.2016.2562180), and the US9427373B2 description (not its claims).
  - Not found: a measurement of the elbow P under marked re-donning within a day. A null search is weak evidence. **Novelty is low.**
- **Strongest objection.** The 0.00179 per mm figure is a 9-subject group mean. Near the innervation zone the gradient can be steeper (Huang, citing Trent 2013). The achieved placement error cannot be measured in use, so the 31 mm tolerance can't be checked outside the test.
- **Answer.** The test measures ΔP directly on Charlie, so a steep local gradient gets caught. That answers the objection but not the payback problem.
- **Known-load uncertainty.** The forearm-and-hand torque (2.632–3.093 N·m) is anthropometric. A +8 % error in it biases the absolute P by about −5.4 % (out L). The bias is systematic (same loads at both donnings), so it cancels in ΔP and enters only the absolute P.
- **Kill assumption.** For Charlie, |ΔP| between same-day marked re-donnings is ≤ 0.054.
- **Cheapest test.** Charlie only, **assist OFF, device not worn** (a worn, unpowered device adds unquantified drag of up to 0.5 N·m arm, 10.4–19.0 % of the loads, plus its own forearm mass). No MVC. Known submaximal loads at a fixed elbow angle.
  - The full test is the table above and is **not cheap**.
  - Cheapest decisive first step: a pilot to measure Charlie's own s1. One donning, 10 holds per level at 30 s is 10 min (15 min with rest). It narrows s1 to ×0.83–×1.29 (80 % CI) and the test to 27–63 holds per level if s1 is near 0.064, or 79–189 if near 0.111 (out R). It sees hold-to-hold noise only, not a donning-level effect.
  - Torque with assist off: commanded joint torque is 0 at every lever (0.4138, 1.0, 1.266, 1.5862), so nothing approaches 4.838 (arm-side need) or 5.148 (joint slip limit).
  - Do **not** run this test with N3's L/2 assist. Against the 5.148 joint limit, L/2 assist needs lever ≥ 0.4227 (L 4.352) or ≥ 0.4675 (L 4.813), and ≥ 0.5072 / ≥ 0.5610 with the 1.2× probe. At lever 0.4138 the joint sees 5.259–5.816 N·m (6.310–6.979 with the probe) (out G).
- **Rank.** Win 0.13 (conservative end of the payback ratio at 20 re-donnings **[guess]**) × P 0.55 **[guess]** = **0.072** (round 1: 0.275).

### Wildcard (low value): leave-one-arm-out, Charlie's other elbow as the held-out anatomy
- **Idea.** Replace S-N4's undefined LOSO (0 training subjects) with one held-out limb: fit on one elbow, test on the other, EMG only, known handheld loads, device not worn.
- **Insight and source.** Nielsen et al. 2011 (TBME 58:681, 10.1109/tbme.2010.2068298) trained a force decoder from one limb's EMG with labels from the other limb's mirrored contractions (r² 0.90 ± 0.02, 10 subjects, wrist forces). This is prior art for bilateral coupling only. It did not test a model fit on one arm's EMG and applied to the other arm.
- **Why it's surprising.** It is the only way to give S-N4's "different anatomy / different electrode site" claim any held-out test without other people.
- **Win.** It turns 0 testable held-out units into 1. It is a lower-bound proxy and does not measure cross-user spread. The cross-user prior is already worth ≤ 1.02 holds (out C), so the result informs no pending decision.
- **Prior art.** Searched mirrored bilateral EMG training. Found Nielsen 2011 and TNSRE 2012 (mirrored kinematics). Not found: the contralateral limb as the held-out "subject" in an N = 1 exoskeleton evaluation (weak).
- **Strongest objection.** Left–right differences are smaller than between-person differences, so the proxy is optimistic.
- **Answer.** If ΔP between arms is well below 0.11 (the between-subject sd), the proxy is labelled lower-bound-only.
- **Kill assumption.** ΔP between the arms is large enough to measure at all, that is ≥ 0.06. Below that the test cannot tell the arms from re-donning noise, and the idea adds nothing over Idea 1's test.
- **Cheapest test.** Same loads, device not worn, 2 levels, 30 s holds, two arms (out H2):
  - detect |ΔP| = 0.11 (two-sided α 0.05, 80 % power): 6–16 holds per level per arm, 12–32 min hold-only (18–48 min with rest);
  - detect |ΔP| = 0.06: 18–54 holds, 36–108 min (54–162 with rest);
  - show |ΔP| < 0.06 (equivalence, true 0): 20–59 holds, 40–118 min (60–177 with rest).
- **Rank.** Win 0.10 **[guess]** × P 0.5 **[guess]** = **0.050** (round 1: 0.150).

**Rerank.** Idea 1 (0.072) still sits above the wildcard (0.050), but both are far below round 1 and below the bar. I did not lower the bar to keep them. The N4 deliverable that stands is the S-N4 evaluation (section A) and the kill log.

## C. Banned obvious list
1. Pretrain on Meta data anyway, or argue that "a trained model isn't the data".
2. Swap in NinaPro or other CC sets for pretraining. The hold blocks it, the data are wrist/hand, and DB4/DB5 are ND.
3. Per-session reference-contraction (RVC) rescale as "the idea". It is the baseline.
4. Bigger encoder, more channels, or an HD-EMG grid.
5. Session-to-session domain adaptation (CORAL, DANN, BN updates).
6. Synthetic-EMG pretraining (sim-to-real; contested, per doc §3).
7. Self-labeling from exo kinematics or torque (logged as self-killed on prior art, 2026-10-31).
8. Leave-one-session-out with deliberate electrode shifts as a standalone benchmark (standard protocol).
9. Recruiting other people (breaks the N = 1 rule).
10. Kurtosis or higher-order statistics as the control feature (Dyson/Barnes/Nazarpour, MEC 2017: linear MAV did better).

## Kill log (one line each)
- **K1, cumulant gain anchor** (gain-free level from c2²/c4, gain from c4/c2). Killed in out F: at 240 s the error sd was **14.6–20.5 %** (8.5 % was the 120 s cell) with bias up to −34.4 %, against a 5 % budget. A 1-hold RVC was −3.6 % / sd 0.9 % in the same model. FC's independent shot-noise model also killed it (λ̂ sd 22 % at 240 s). Magnitudes depend on the **[guess]** pool model, but the kill holds.
- **K2, gain-free event rate λ̂ as the control signal.** CV 1524 % in 100 ms windows vs 11 % for RMS in my model. FC's model gave 220 % vs 37 %. The kill holds either way.
- **K3, cross-user prior on P.** Worth 0.21–1.02 holds (out C).
- **K4, "transfer shape, refit gain" across users.** Prior art (Bardizbanian 2020, US9427373B2 description). It became the baseline.
- **K5, cross-joint transfer learning (elbow ↔ wrist).** Prior art (Wang/Clancy, Sensors 2024).
- **K6, self-supervised pretraining on Charlie's own unlabeled sessions.** Blocked, not killed: it needs many sessions before any test, and its win on 2–4 channels can't be estimated.
- **K7, stretch-reflex size as a gain reference.** **[unverified, from memory]** Not checked.
- **K8 (new), reversing N3's per-session P recalibration.** Not supported across days (A. Lo Martire ICC 0.27–0.61), and same-day carry costs more to validate than it saves (out Q). The N3 condition stands.

## Research log (direct links)
- Raftery & Farina 2026, arXiv 2611.08199: https://arxiv.org/abs/2611.08199 ; code (CC BY-NC 4.0): https://github.com/willraf/emg-fm-bench
- Kaifosh, Reardon et al., Nature 2025-07-23: https://www.nature.com/articles/s41586-025-09255-w
- Meta licenses: https://github.com/facebookresearch/emg2qwerty , https://github.com/facebookresearch/emg2pose , https://github.com/facebookresearch/generic-neuromotor-interface
- emg2qwerty hardware (16 ch per band, 2 kHz, 20–850 Hz): https://arxiv.org/html/2410.20081v3
- NinaPro: https://ninapro.hevs.ch/ ; DB6 page: https://ninapro.hevs.ch/instructions/DB6.html ; Zenodo API records 1000116 / 1000138 (CC BY-ND 4.0); Dryad doi:10.5061/dryad.1k84r (CC0)
- Pizzolato 2017 PLoS ONE (DOI list): https://doi.org/10.1371/journal.pone.0186132
- Commercial elbow sets (licenses only, nothing downloaded): Zenodo 7946782 (CC BY 4.0), Zenodo 11209324 (CC BY-SA 4.0); Rojas-Martinez figshare (CC BY 4.0, subject count unverified)
- Clancy 2012 TBME: https://users.wpi.edu/~ted/full_text/2012clancy_liu_liu_ieee_tbme59_205.pdf
- Bardizbanian/Clancy EMBC 2020: https://users.wpi.edu/~ted/full_text_confer/2020bardizbanian_zhu_embc_author.pdf
- Wang/Clancy Sensors 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11598622/
- Huang 2023 Bioengineering: https://www.mdpi.com/2306-5354/10/4/469
- Lo Martire 2017 Sports Med Open: https://link.springer.com/article/10.1186/s40798-017-0083-2
- Nazarpour 2013: https://pmc.ncbi.nlm.nih.gov/articles/PMC3878385/ ; Dyson 2017: https://www.unb.ca/ibme/_assets/documents/past-docs/MEC17-papers/dyson-linear-kurtosis.pdf
- Campbell's-theorem rate/amplitude from cumulants (prior art for K1's maths): https://www.cell.com/biophysj/fulltext/S0006-3495(85)83891-1
- MyoWare 2.0 specs: https://myoware.com/products/technical-specifications/
- Elbow flexion peak torque, male and female (Table 4): https://pmc.ncbi.nlm.nih.gov/articles/PMC7050840/
- Nielsen 2011: https://doi.org/10.1109/tbme.2010.2068298
- US9427373B2 (Univ. Tsukuba): https://patents.google.com/patent/US9427373B2/en
- FC round 1: `/workspace/fc_check/n4_r1/N4_r1_verdict.md`, `fc_n4_check.py`, `fc_n4_check_output.txt`
- Project files: doc §4–7 `/workspace/exo/issue-reaudit-2026-11.md` (S-N4 at lines 176–182); dead ends and licenses in `/workspace/exo-failures.md` and `/workspace/exo-progress-log-final.md`; limits in `SN5_BenchC_rules_RevU.md` (4.838 need, 5.148 slip).

**Unverified items:**
- the DB6 license;
- the Rojas-Martinez subject count;
- the bioRxiv positive result;
- the DB5 spectrum share (guess);
- Charlie's own MVC (population values used);
- the true ΔP (0.018 is from a group-mean gradient);
- FC's noise/jitter split behind the hold-length sensitivity;
- that per-hold noise is independent of load level and independent of donning;
- the number of same-day re-donnings in the project;
- K7;
- whether the Huang gradient holds near Charlie's innervation zone.
