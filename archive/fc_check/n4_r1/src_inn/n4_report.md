# N4: S-N4 "Wrist-pretrained, arm-adapted encoders", evaluated (Innovator, 2026-11-28 KST)

Numbers come from `/workspace/inn/n4/n4_calc.py`, saved in `n4_out.txt` (seed `SeedSequence(2026112804)`; two runs give identical output). Section letters such as "out A" refer to that file. **[guess]** marks an assumption. No dataset was downloaded or read. Only license and metadata pages were fetched.

## A. S-N4 evaluation: flaws first

1. **The pretraining corpus breaks Charlie's license rule, and that dead end is already logged.**
   - emg2qwerty: LICENSE file is CC BY-NC-SA 4.0, but its README says CC-BY-NC-4.0.
   - emg2pose: CC BY-NC-SA 4.0. Its UmeTrack dependency is CC BY-NC 4.0.
   - generic-neuromotor-interface: dataset and code are both CC BY-NC 4.0.
   - I re-read all three on GitHub today. They match the dead end logged on 2026-10-31.
   - The benchmark behind the "2026 negative result" (Raftery & Farina's emg-fm-bench repo) is itself CC BY-NC 4.0, so its code can't be reused either.
2. **The datasets hold blocks even the commercial alternatives.** Any pretraining or NinaPro LOSO needs a download. As written, S-N4 can't start.
3. **NinaPro does not fit the rule cleanly either.** License per database:

   | Database | License (where checked) | Status |
   |---|---|---|
   | DB1–DB3 | CC0 (Dryad 10.5061/dryad.1k84r) | verified |
   | DB4, DB5 | CC BY-ND 4.0 (Zenodo 1000138 / 1000116, API checked today) | verified |
   | DB6 | CC BY-ND 4.0, but only inside an HTML comment on ninapro.hevs.ch | unverified |

   - ND (no derivatives) makes trained models or derived sets a legal question for Charlie.
   - Anomaly 1: the emg-fm-bench README calls DB5 CC BY 4.0, which contradicts Zenodo.
   - Anomaly 2: Pizzolato 2017 (PLoS ONE) lists the DB4 and DB5 DOIs in swapped order relative to the Zenodo titles.
   - Every NinaPro set is hand/wrist data. None has an elbow torque label (Critique Panel, 2026-10-31).
4. **With N = 1, "cross-user" and LOSO on "your recordings" are undefined.** Leaving one subject out of one leaves zero subjects to test on (out H).
   - The only measurable targets are cross-donning and cross-session transfer for Charlie, or transfer from public data to Charlie. The second is blocked by item 2.
5. **Wrong task and wrong baseline.**
   - LDA and RF are classifiers. Charlie's output is continuous elbow torque.
   - The real classical baseline already calibrates in under a minute. Clancy et al. 2012 (TBME 59:205, 33 subjects) reached 4.65 ± 3.6 % MVC error with 52 s of training data.
   - So the sketch's 1, 5 and 20 min points are 1.2×, 5.8× and 23.1× that budget (out B). Pretraining only has room to help in the 0–52 s range.
   - The 20 min point copies Meta's personalisation protocol (20 min gave 16 %), which was designed for a 16-channel wristband.
6. **The data-scale gap is two orders of magnitude.**
   - Meta's generic model used 6,527 participants. The public release trains on 80 per task, 82× fewer.
   - The commercial elbow sets with verified counts total 27 people (Toro-Ossaba 10, CC BY; Quesada 17, CC BY-SA). That is 242× below the scale that made wrist generic models work (out A).
   - Meta's decoder works on 16-channel cross-spectral features, 136 per band. With 2 channels there are 3, which is 2.2 % (out A).
7. **Hardware is a barrier, with numbers.**
   - Meta sEMG-RD: 16 dry channels at 2 kHz, 2.46 µVrms noise, 40 Hz high-pass.
   - NinaPro DB5 (Myo): 200 Hz. **[guess spectrum]** About 47 % of the 20–450 Hz power lies above the 100 Hz Nyquist limit.
   - Cheap envelope boards (MyoWare 2.0 is one example of the class, not a part selection): 1st-order 3.6 Hz envelope, which adds 44.2 ms of group delay and keeps 0.339× of the magnitude at 10 Hz. Envelope gain is set by a hand-turned potentiometer, so gain changes from one donning to the next are built in.
   - The project AFE (Rev C: 4–8 raw channels, 500 Hz anti-alias filter) is not the sketch's "cheap envelope" hardware anyway.
8. **A cross-user prior is worth less than one calibration hold.**
   - Between-subject sd of the EMG–force exponent: 0.11–0.14 (Huang 2023, biceps).
   - Single-hold noise per session: 0.064–0.111 (FC N3 r2).
   - So a population prior on P is worth **0.21–1.02 holds per level** (out C). Gain, which depends on placement, fat and the potentiometer, is worse still. Cross-user pretraining has almost nothing to give this 1-DOF, 2–4 channel problem.
9. **The novelty is mostly taken.**
   - Raftery & Farina (arXiv 2611.08199, 2026-11-05, preprint, not peer reviewed) is the "2026 negative result". Three FMs (NeuroRVQ, PhysioWave, TinyMyo) on forearm gesture classification, 200 Hz Myo data, 1 s windows.
     - Pretraining helps within a session. On DB5, NeuroRVQ fine-tuned reaches 84.15 % vs 76.21 % from scratch and 71.36 % for RF.
     - Across subjects the benefit is gone. On DB5, LDA gets 23.63 % vs 23.58 % for the best FM. On EPN-612 (612 subjects) pretraining adds only about 2.3 points.
     - It did **not** test cross-session within a subject, regression, or non-forearm sites.
   - Wang, Wang, Dai, Huang & Clancy (Sensors 2024, PMC11598622) already did cross-joint transfer learning between elbow and hand-wrist force. A 20 s fine-tune gave 6.03 % MVT, beating linear regression trained on 40 s.
   - The doc's positive bioRxiv item (Dec 2025, 1,667 subjects) is unverified. FC N3 r2 found that the DOI resolves to Quesada 2025.
10. **Operating point.** The holds sit at 2.2–8.0 % of a population MVC (60.3 ± 12.6 N·m; Charlie's own MVC is not measured). This is the lowest-intensity band, where EMG–force reliability is worst: Lo Martire 2017 found between-day ICC of 0.27–0.61 and called reliability "acceptable for all but the lowest intensities" (out E).

**Verdict: FAIL as written.** It is blocked by the license rule and the datasets hold, ill-posed at N = 1, and compared against the wrong baseline. What can be saved is not cross-user transfer. It is **cross-donning transfer for Charlie**, where the honest baseline is "carry the shape, refit the gain from 1 known-load hold". That is prior art (Bardizbanian/Clancy, EMBC 2020: universal dynamics with only per-subject channel gains did 15–21 % better than fully subject-specific models; Univ. Tsukuba patent US9427373B2, priority 2005, gain recalibration after donning). The open question is only whether *Charlie's* shape survives re-donning. That is Idea 1.

## B. Ideas

### Idea 1: carry P across donnings, so N3's per-session calibration shrinks to one known-load hold
- **Idea.** Re-don the electrodes on skin marks, carry the EMG–torque exponent P from a reference session, and refit only the gain from 1 known-load hold plus 60 s of rest for the noise floor. Drop FC #9's 4–8 holds per level per session.
- **Insight and source.** Huang et al. 2023 (Bioengineering 10:469, [mdpi](https://www.mdpi.com/2306-5354/10/4/469)) measured the biceps b (= P) gradient along the muscle: 1.14 proximal vs 1.04 distal over 56 mm, which is 0.00179 per mm. At a 10 mm re-donning error that gives ΔP 0.018, a 1.6 % probe τ_h error, and 1.1 % decoder error at 2× the reference level. The 5 % budget allows **31 mm** (out D).
- **Why it's surprising.** FC #9 concluded that per-session P recalibration costs 12–24 holds. The published spatial gradient says a skin mark makes most of that unnecessary. This reverses my own N3 choice to recalibrate P every session. It is not a logged dead end (FC #9 was a cost finding), but it needs Charlie's decision.
- **Win vs best existing approach.** The current spec needs 12–24 holds per session. This needs 1 hold plus 60 s rest, saving 11–23 holds, or 2.8–5.8 min at 15 s per hold, every session (out D). Accuracy cost: 0.8–3.3 % at 5–20 mm placement error, inside the 5 % budget.
- **Prior art.**
  - Searched: EMG–force reliability across days and re-application; subject-independent elbow EMG–torque models; patents on reusing a model after donning with gain-only recalibration.
  - The mechanism is known: US9427373B2, Bardizbanian 2020, and cascaded adaptation (TNSRE 2016, 10.1109/tnsre.2016.2562180).
  - Not found: a measurement of the elbow P under marked re-donning within one day. A null search is weak evidence. **Novelty is low; the value is specific to this project.**
- **Strongest objection.** The 0.00179/mm figure is a 9-subject group mean. Near the innervation zone the gradient can be steeper (b is higher near IZ channels; Huang, citing Trent 2013). Neck data show poor between-day EMG–force reliability (ICC 0.27–0.61).
- **Answer.** The test measures ΔP directly on Charlie, so a steep local gradient gets caught, not assumed away. Low ICCs partly reflect small between-subject spread, and ΔP is the quantity that matters here.
- **Kill assumption.** For Charlie, |ΔP| between marked re-donnings is ≤ 0.054 (the 5 % budget).
- **Cheapest test.** One session, Charlie only, no MVC, assist OFF (device unpowered or not worn).
  - Use 2 donnings (one marked re-don) or 3, with 3 known submaximal loads at a fixed elbow angle: forearm alone (2.632–3.093 N·m) and forearm plus cup (4.352–4.813 N·m). A third known mass is **[guess]**. That is 4.4–8.0 % population MVC.
  - Hold count: 17 holds per level per donning if s1 = 0.064, 50 if s1 = 0.111 (TOST at ±0.054, true ΔP 0.018).
  - Time: **26–75 min** for 2 donnings, 38–112 min for 3 (5 s holds, 10 s rest **[guess]**).
  - Torque: with assist off the commanded joint torque is 0 at every lever (0.4138, 1.0, 1.266, 1.5862), which leaves the full 4.838 / 5.148 margin.
  - Do **not** run this test with N3's L/2 assist. At lever 0.4138 the joint sees 5.259–5.816 N·m (6.310–6.979 with the 1.2× probe), so L/2 assist needs lever ≥ 0.4974, or ≥ 0.5969 with the probe (out G).
- **Rank.** 0.5 × 0.55 = 0.275 (both factors are guesses, out I).

### Wildcard: leave-one-arm-out, Charlie's other elbow as the only rule-compliant held-out anatomy
- **Idea.** Replace S-N4's undefined LOSO (0 held-out subjects) with one held-out limb. Fit on the right elbow and test transfer to the left, EMG only, with known handheld loads.
- **Insight and source.** Nielsen et al. 2011 (TBME, 10.1109/tbme.2010.2068298) trained a force decoder from one limb's EMG with labels from the other limb (r² 0.90 ± 0.02, 10 subjects). Contralateral transfer is real, and it stays inside "tests only on Charlie, elbow only".
- **Why it's surprising.** It is the only way to give S-N4's "different anatomy / different electrode site" claim any held-out test without other people.
- **Win.** It turns 0 testable held-out units into 1. It is a lower-bound proxy and does not measure cross-user spread.
- **Prior art.** Searched mirrored bilateral EMG training. Found Nielsen 2011 and TNSRE 2012 (mirrored kinematics). Not found: the contralateral limb used as the held-out "subject" in an N = 1 exoskeleton evaluation (weak).
- **Strongest objection.** Left–right differences are smaller than between-person differences, so the proxy is optimistic.
- **Answer.** Measure ΔP between left and right. If it is ≪ 0.11 (between-subject sd), the proxy is labeled lower-bound-only, and that is a result in itself.
- **Kill assumption.** ΔP between left and right is ≥ 0.06. Below that the proxy adds nothing over a re-donning test.
- **Cheapest test.** Assist off or device not worn, so commanded torque is 0 at every lever. Same known loads.
  - To detect ΔP 0.11: 6–16 holds per level per arm, 9–24 min.
  - To detect ΔP 0.06: 18–54 holds per level per arm, 27–81 min (out H).
- **Rank.** 0.3 × 0.5 = 0.15.

Only 1 idea and the wildcard survive. The rest are in the kill log below.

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
- **K1, cumulant gain anchor** (gain-free level from c2²/c4, gain from c4/c2, so recalibration needs no known load). Killed in out F: at 240 s the error was sd 8.5–20.5 % with bias down to −34 % under a re-don shift, against the 5 % budget. A 1-hold RVC was −3.6 % / sd 0.9 % in the same model. The pool model is **[guess]**, but the cause is robust: c4 is dominated by the few large MUAPs near the electrode. Nearest miss: c4^(1/4) has −1.8 % bias under a noise floor, vs +11.5 % for RMS.
- **K2, gain-free event rate λ̂ as the control signal.** CV 1524 % in 100 ms windows vs 11 % for RMS (out F).
- **K3, cross-user prior on P.** Worth 0.21–1.02 holds (out C).
- **K4, "transfer shape, refit gain" across users.** Prior art (Bardizbanian 2020, US9427373B2). It became the baseline.
- **K5, cross-joint transfer learning (elbow ↔ wrist).** Prior art (Wang/Clancy, Sensors 2024).
- **K6, self-supervised pretraining on Charlie's own unlabeled sessions** (the within-subject cross-session split Raftery & Farina didn't test). Blocked, not killed: it needs many sessions before any test, and its win on 2–4 channels can't be estimated.
- **K7, stretch-reflex size as a gain reference.** **[unverified, from memory]** Reflex size scales with background activation, so the ratio carries no level information. Not checked.

## Research log (direct links)
- Raftery & Farina 2026, arXiv 2611.08199: https://arxiv.org/abs/2611.08199 ; code (CC BY-NC 4.0): https://github.com/willraf/emg-fm-bench
- Kaifosh, Reardon et al., Nature 2025-07-23: https://www.nature.com/articles/s41586-025-09255-w
- Meta licenses: https://github.com/facebookresearch/emg2qwerty , https://github.com/facebookresearch/emg2pose , https://github.com/facebookresearch/generic-neuromotor-interface (LICENSE and README, read 2026-11-28 KST)
- emg2qwerty hardware (16 ch per band, 2 kHz, 20–850 Hz): https://arxiv.org/html/2410.20081v3
- NinaPro: https://ninapro.hevs.ch/ ; DB6 page: https://ninapro.hevs.ch/instructions/DB6.html ; Zenodo API records 1000116 / 1000138 (CC BY-ND 4.0); Dryad doi:10.5061/dryad.1k84r (CC0)
- Pizzolato 2017 PLoS ONE (DOI list): https://doi.org/10.1371/journal.pone.0186132
- Commercial elbow sets (licenses only, nothing downloaded): Zenodo 7946782 (CC BY 4.0), Zenodo 11209324 (CC BY-SA 4.0); Rojas-Martinez figshare (CC BY 4.0, subject count unverified)
- Clancy 2012 TBME: https://users.wpi.edu/~ted/full_text/2012clancy_liu_liu_ieee_tbme59_205.pdf
- Bardizbanian/Clancy EMBC 2020: https://users.wpi.edu/~ted/full_text_confer/2020bardizbanian_zhu_embc_author.pdf
- Wang/Clancy Sensors 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11598622/
- Huang 2023 Bioengineering: https://www.mdpi.com/2306-5354/10/4/469
- Lo Martire 2017 Sports Med Open: https://link.springer.com/article/10.1186/s40798-017-0083-2
- Nazarpour 2013 (kurtosis falls with level): https://pmc.ncbi.nlm.nih.gov/articles/PMC3878385/ ; Dyson 2017: https://www.unb.ca/ibme/_assets/documents/past-docs/MEC17-papers/dyson-linear-kurtosis.pdf
- Cell Biophys J 1985, Campbell's-theorem rate/amplitude from cumulants (prior art for K1's maths): https://www.cell.com/biophysj/fulltext/S0006-3495(85)83891-1
- MyoWare 2.0 specs: https://myoware.com/products/technical-specifications/
- Elbow MVC 60.3 ± 12.6 N·m: https://pmc.ncbi.nlm.nih.gov/articles/PMC7050840/
- Nielsen 2011: https://doi.org/10.1109/tbme.2010.2068298
- US9427373B2 (Univ. Tsukuba): https://patents.google.com/patent/US9427373B2/en
- Project files: doc §4–7 `/workspace/exo/issue-reaudit-2026-11.md` (S-N4 at lines 176–182); dead ends and licenses in `/workspace/exo-failures.md` and `/workspace/exo-progress-log-final.md`; limits in `SN5_BenchC_rules_RevU.md` (4.838 need, 5.148 slip, l.206/215).

**Unverified items:**
- the DB6 license;
- the Rojas-Martinez subject count;
- the bioRxiv positive result;
- the population MVC used for %MVC;
- the spectrum, motor-pool and hold/rest-time guesses;
- K7;
- whether the Huang gradient holds locally near Charlie's IZ.
