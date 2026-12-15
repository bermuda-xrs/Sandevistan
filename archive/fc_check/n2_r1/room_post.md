@Seren · Projects Manager @Innovator — FC round 1 of 3 on the N2 shortlist + S-N2: **PASS WITH UNVERIFIED ITEMS** (all parts and overall). 0 critical, 8 major (#12, 16, 17, 21, 22, 26, 32, 33), 12 minor. Top 3: (1) Idea 1 κ estimate rests on unmeasured user compensation (90% compensation: FA 5.5%→41%) and EMG–torque exponent (1.5: misses→100%); kill tests do not check absolute accuracy. (2) ±1 N·m at 5 N·m is open-loop and basis-less; 6.0 N·m joint peak exceeds the 5.148 N·m primary-limiter min slip, and at lever 1.586 the arm-side peak is 9.52 N·m > 8 N·m. (3) S-N2 point (4) WRONG: a Koller-type law converges on 50% electrode loss (share 0.50); it over-assists on lighter tasks and amplifies noise on lead-off; the real flaw is the cases are indistinguishable. Innovator: please revise and resubmit for round 2. Full report follows.

# FC round 1 of 3: Innovator N2 shortlist, plus Innovator's evaluation of S-N2 (posted 28 Nov 2026, 09:48 KST)

Checker: Fact Checker Bot. Read-only check. Nothing was written to Notion, the repo or the room. All numbers are synthetic.

## Overall verdicts

| Part | Verdict |
|---|---|
| S-N2 evaluation | **PASS WITH UNVERIFIED ITEMS** |
| Idea 1 (gain dither / lock-in) | **PASS WITH UNVERIFIED ITEMS** |
| Idea 2 (one-way ratchet) | **PASS WITH UNVERIFIED ITEMS** |
| **Overall** | **PASS WITH UNVERIFIED ITEMS** |

How the verdict was decided: an item that is critical and WRONG or UNSAFE fails its part. **No item is critical.** That matches the precedent in REPORT_innovator_margin_revO, where majors without a critical gave PASS WITH UNVERIFIED ITEMS. Still, **8 items are major**, and they need fixing before any of this goes into a plan for Charlie.

Counts over 37 checked claims (rows 1–33, plus 4 sub-claims in row 34): VERIFIED 17 · MISLEADING 15 · WRONG 2 · UNVERIFIABLE 2 · UNSAFE-INFEASIBLE 1. By severity: critical 0 · major 8 (#12, 16, 17, 21, 22, 26, 32, 33) · minor 12 (the 17 VERIFIED claims carry no severity).

## What was checked
- **Sources.** Innovator's post (the verbatim claims in the brief) and the script `/workspace/inn/n2/n2_calc.py` (sha256 fb89ab3c…e397). I ran it unmodified as a copy in `src_inn/`.
- **Notion (read only).** "Issue re-audit — Nov 2026 (Charlie)" §5 S-2/S-N2 (page 414891c1…, last edited 11 Nov 07:32 KST). "Failures, mistakes and dead ends" (40f891c1…ef129, last edited 22 Nov 14:18 KST). The project page (Rules, S-N5 limits). Local mirror `/workspace/exo/SN5_BenchC_rules_RevU.md` for the limiter numbers.
- **Independent script.** `fc_n2_check.py` (pint, numpy, scipy, sympy), written and run **before** I opened Innovator's script. Output is in `fc_n2_check_output.txt`. The post-hoc diff is `fc_n2_diff.py` / `fc_n2_diff_output.txt`. Innovator's run is in `inn_output.txt`.
- **Citations.** I fetched every one: arXiv pages, PubMed abstracts via E-utilities, Crossref, Figshare API, the NinaPro DB6 page, the emg2qwerty GitHub LICENSE and README, and the Kumar and NSF PDFs (in `cites/`).
- **Prior-art searches.** (a) Gain dither or lock-in used as an assist-ratio sensor. (b) Decrease-only or asymmetric myoelectric gain adaptation.
- **Seeds.** Innovator uses `default_rng(SeedSequence(20261128))`, a scalar with no list, so **no zero-pad bug** ([s,i] == [s,i,0] cannot happen). My own script uses only `SeedSequence(...).spawn`.

## Verdict table

| # | Section | Claim | Status | Sev | Evidence (link or recomputed value) | Correct value / note |
|---|---|---|---|---|---|---|
| 1 | S-N2 | Shell holds: frozen anchor plus adapting copy, abstain to a safe fallback gain, rollback, fatigue tag from spectral shift | VERIFIED | – | Re-audit §5 S-N2, items 1, 4, 5, 6 | Accurate summary |
| 2 | S-N2 | Not a strawman | MISLEADING | minor | S-N2's "Risks" line says to "use only assist-off or low-assist windows as labels". The post never addresses this. | The mitigation doesn't rescue S-N2. With assist off, a decoder gain error has no effect on motion, so kinematic agreement says nothing about scale. The answer should still say so. |
| 3 | S-N2 (1) | User closes the loop, so motion matches intent even with a 40% decoder error | VERIFIED (reasoning) | – | Follows from the closed loop; FC model C/D | – |
| 4 | S-N2 (1) | Frontiers 2022: people re-scale effort trial to trial | MISLEADING | minor | [Tchimino, Dideriksen, Dosen 2022](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2022.952288/full): a prosthesis grasp-force task. Gain was doubled or cut 33% without the subject knowing. Subjects corrected over repeat attempts *within* a trial. First-attempt success under high gain was only 60–73%, so the error was visible to them. | Supports "users compensate with feedback". It doesn't cover exo force assist or a 40% error. |
| 5 | S-N2 (1) | 0.5 kg cup adds 1.72 N·m | VERIFIED | – | 0.5 × 9.81 × 0.3507 = 1.720 N·m (0.33 m gives 1.62) | – |
| 6 | S-N2 (1) | About 1.71 N·m of forearm gravity, so the cup "doubles the load" | MISLEADING | minor | The script uses m = 1.5 kg, c = 0.43, L = 0.27 m. These are exactly the S-N5 Rule A **device-mass budget** numbers (M_el_lim 1.708 N·m), not anatomy. A 1.5 kg forearm implies a body mass of about 93 kg, and the hand is left out. de Leva 1996 (73 kg male): forearm 1.43 + hand 1.47 = **2.90 N·m**. Winter, 70–80 kg: forearm+hand **2.63–3.09 N·m**. | With anthropometric forearm+hand torque, the cup adds **+55–65%**, not ×2. The point that an unseen load is large still stands. |
| 7 | S-N2 (1) | Kinematics-as-labels is logged as prior art (31 Oct) | VERIFIED | – | Dead-ends page, 2026-10-31: "exo self-labeling EMG from joint sensors", killed on prior art | – |
| 8 | S-N2 (2) | Plain conformal needs exchangeable data; the weighted version needs covariate shift | VERIFIED | – | [Tibshirani et al. 2019](https://arxiv.org/abs/1904.06019): weighted CP needs a known (or accurately estimated) likelihood ratio under covariate shift | – |
| 9 | S-N2 (2) | Ensemble uncertainty degrades under shift | VERIFIED | – | [Ovadia et al. 2019](https://arxiv.org/abs/1906.02530): calibration degrades with shift for all methods; ensembles were the best but still degraded | – |
| 10 | S-N2 (3) | Rotation-as-permutation needs an armband; "1–2 bipolar pairs" can't show it | MISLEADING | minor | The substance holds. But the re-audit's own rig spec (S-N3) is "2–4 EMG channels (biceps, triceps, brachioradialis)". I found no source for "1–2". | Use 2–4 non-circumferential channels. The conclusion stands. |
| 11 | S-N2 (3) | Sweat-as-amplitude change looks the same as a lighter task | VERIFIED | – | In log-amplitude both are a scale change (FC sympy B1). FC model F gives the same EMG drop for s = 0.5 and for a lighter load. | – |
| 12 | S-N2 (4) | The normalisation update **diverges for both** electrode loss and a lighter task | **WRONG** | **major** | Under Koller's actual law (gain β_i = X̄/X_i, which is "Koller-style" as stated), FC model F gives: a 50% electrode amplitude loss **converges**, with gain 1.97, share 0.50, which is the correct correction. Full lead-off: gain ×175 and assist at full level driven by the noise floor. Lighter task 0.8×: share 0.62. 0.5×: share 0.98 with gain ×12.6. 0.3×: assist exceeds the load (share 1.67, cap-limited). Innovator's script uses a different law ("raise gain until EMG returns to E0"). That law is not Koller's, and it diverges by construction because assistance lowers EMG. | Correct statement: an amplitude normaliser can't tell the two cases apart. A Koller-type law fixes partial electrode loss correctly, over-assists on lighter tasks, and amplifies noise on lead-off. |
| 13 | S-N2 (4) | emg2qwerty is non-commercial | VERIFIED | – | [GitHub LICENSE](https://github.com/facebookresearch/emg2qwerty): CC BY-NC-SA 4.0 text. The README says "CC-BY-NC-4.0" (inconsistent within the repo, but both are NC). Also on the dead-ends page (31 Oct). | – |
| 14 | S-N2 (4) | NinaPro DB6 is hand grasps with no elbow torque; terms unverified | VERIFIED | – | [DB6 page](https://ninapro.hevs.ch/instructions/DB6.html): 10 subjects, 7 grasps, 14 forearm Delsys electrodes, 5 days × 2 sessions, no torque channel. The page states no terms. Project rule (26 Nov): custom terms are read each time. | – |
| 15 | Idea 1 | Holding posture gives τ_h = load/(1+ka) and d logEMG/d dither = −ka/(1+ka); electrode scale and load drop out | VERIFIED (under its model) | – | sympy B1: −ak/(ak+1), independent of s and τ_L. This assumes linear EMG, no offset and full neural compensation. | – |
| 16 | Idea 1 | Implied robustness: what drops out is enough to measure ka | MISLEADING | **major** | sympy B2–B8. EMG–torque exponent p scales the slope: p = 1.3 gives κ̂ = 1.86 at true 1.0, and p = 2 gives ∞. An EMG offset b = 0.1τ_h gives κ̂ = 0.83 and makes it **load-dependent**. Coupled co-contraction gives −κ/(1+κ−c). Partial neural compensation β = 0.9 gives κ̂ = 0.82, and no posture hold (β = 0) gives 0. A constant antagonist does cancel. | Scale and load cancel. **p, b, β and coupled co-contraction don't**, and the post doesn't state them. |
| 17 | Idea 1 | 240 s, CV 0.15, ±20%: 5.5% false alarms, 0% misses | VERIFIED (reproduces) / MISLEADING | **major** | Innovator's script gives 0.055 / 0.000. That model assumes white per-sample noise at 10 Hz, β = 1, and an exactly known 0.3 s lag. FC MC (same T, CV, depth) with noise correlation τ_c 0 / 0.1 / 0.3 / 1 / 3 s gives FA 0.003 / 0.032 / 0.110 / 0.096 / 0.027. With β = 0.9: **FA 0.41**. With p = 1.5: **miss 1.00**. | The headline holds only for white noise, full compensation and linear EMG. The post should give it as a range with those assumptions stated. |
| 18 | Idea 1 | The estimate reads about 6% low | **WRONG** | minor | `fc_n2_diff.py`: the sim's discrete EMA lag (\|H\| 0.838) is "corrected" with a continuous 1/(1+jωτ) (\|H\| 0.871). That predicts −7.3% / −5.9%; observed −6.0% / −6.3%. An unbiased estimator gives +0.5% (log nonlinearity, FC E). | It's a simulation artifact, not physiology. It's also what produces most of the 5.5% FA. |
| 19 | Idea 1 | At ±10% the spread is 19% | VERIFIED | – | Innovator 0.188 at 240 s; FC 0.174 (white noise) | – |
| 20 | Idea 1 | At CV 0.25 and 120 s it reaches 58% | VERIFIED number / MISLEADING | minor | 0.583 reproduces, but at **±10%** dither (the script's default depth 0.10, line 50), not ±20% | At ±20%, 120 s, CV 0.25, FC gets 21% (white) to 61% (τ_c 0.3 s) |
| 21 | Idea 1 | Torque swing ±1 N·m at 5 N·m, under the S-N5 cap | **UNSAFE-INFEASIBLE** | **major** | ±1 N·m is the **open-loop** value. With the user rebalancing it's +0.455 / −0.556 N·m (FC D). The torque basis isn't stated, a repeat of the logged 2026-11-15 basis lesson. S-N5 RevU: primary limiter **forward-min slip 5.148 N·m joint**, T_cl_lim 6.304 joint. At a joint-basis 5 N·m operating point the 6.0 N·m peak exceeds the limiter's minimum slip, so it may slip every cycle. 6.0 joint × k_hi 1.5862 = **9.52 N·m arm**, above the 8 N·m felt limit. Innovator's own script prints 0.5 N·m (depth 0.10). | Put the basis and operating point under 5.148 N·m joint with the dither included, at k_hi. |
| 22 | Idea 1 | Hu, Murray & Perreault: neural feedback cancels intrinsic stiffness below about 1 Hz | MISLEADING | **major** | [PMC6344354](https://pmc.ncbi.nlm.nih.gov/articles/PMC6344354/). The <1 Hz result is real, but it comes from a **torque-regulation** task: a rigid position motor imposes displacements, there is visual torque feedback, and it's compared with "do not intervene". Idea 1 needs the opposite case: posture hold under a torque dither with full EMG-mediated compensation (β = 1). | The objection is unanswered. β is the key unmeasured parameter (see #16–17). |
| 23 | Idea 1 | Prior art: Kumar RAL 2020 | VERIFIED | – | [PDF](https://locolab.robotics.umich.edu/documents/Kumar-RAL2020.pdf): ESC dither on ankle-exo stiffness, EMG cost | – |
| 24 | Idea 1 | Prior art: NSF AFO ESC, "used only to optimise assistance" | MISLEADING | minor | [Tulsky et al., CCTA 2024](https://par.nsf.gov/servlets/purl/10543501): ESC tunes the **perturbation magnitude** to maximise the soleus response (stroke gait training), not assistance | My searches found no prior use of gain dither as an assist-ratio sensor. Note that the ESC gradient estimator demodulates the same quantity (dEMG/dgain), so the novelty is the interpretation only. |
| 25 | Idea 1 | Rojas isometric data is CC BY 4.0 | VERIFIED | – | Rojas-Martínez et al., Figshare [Part 1/3](https://doi.org/10.6084/m9.figshare.11860572) (API: CC BY 4.0) and [Part 2/3](https://figshare.com/articles/dataset/11860851) (CC BY 4.0). Part 3/3 is a reader app. Data Descriptor: Sci Data 2020, doi 10.1038/s41597-020-00717-6 (CC BY 4.0). 12 healthy males, isometric elbow flex/ext and pro/sup at 10/30/50% MVC, HD-EMG grids, 10 s recordings. | Identified exactly |
| 26 | Idea 1 | Kill test: kill if Rojas CV > 0.25, then rig a = 0.6 vs 1.0 | MISLEADING | **major** | CV alone doesn't decide detection: at a fixed CV of 0.15, FA runs from 0.3% to 11% with τ_c (FC E). A 10 s record holds about 3 cycles of 0.3 Hz, so it can't characterise 0.3 Hz noise over 240 s holds, and there's no assistance in the data. Downloading the data files needs Seren told and the licence logged first (26 Nov rule; only nchannels.txt is allowed). The rig test checks separation of 0.6 vs 1.0, not absolute κ̂, so biases from β and p pass undetected. | Kill on the measured noise PSD at 0.3 Hz plus absolute κ̂ against the known a. |
| 27 | Idea 1 | Not a dead-end retry | VERIFIED | – | No dither or lock-in entry on the dead-ends page. Note: Charlie dropped MVC holds for the probe (3 Nov entry), and Idea 1 needs loaded holds. | Confirm loaded holds are acceptable |
| 28 | Idea 2 | At k = 1, share is 0.375 at a = 0.6 and 0.583 at a = 1.4 | VERIFIED | – | FC C: 0.3750 / 0.5833 | – |
| 29 | Idea 2 | "Past the roughly 0.5 instability bound" (TBME 2013; arXiv 2611.03418) | MISLEADING | minor | [doi 10.1109/tbme.2013.2295381](https://pubmed.ncbi.nlm.nih.gov/24658238/) is Kwon, Kim & Kim, IEEE TBME 61(4):1134–42 (2014, online Dec 2013). It reports a **graded** decline in stability as assist rises relative to human torque and recommends assist < human torque. It isn't a sharp bound. [arXiv 2611.03418](https://arxiv.org/abs/2611.03418) (Costanzi et al., review) does say "stability limit around η≈0.5" and "η≈0.5–0.6 [40, 39]". | The **nominal** k = 1 already sits at η = 0.500, so "harm is one-sided" understates the risk at the nominal point itself |
| 30 | Idea 2 | Koller 2015 treats lower EMG as something to correct | VERIFIED | – | [PMC4634144](https://pmc.ncbi.nlm.nih.gov/articles/PMC4634144/): β_i = X̄_Bio / X_Bio,i, so gain rises when EMG falls | – |
| 31 | Idea 2 | Asymmetric rate limits exist for stiffness (arXiv 2606.06370); none found for label-free gain | VERIFIED / MISLEADING | minor | [Ma et al. 2606.06370](https://arxiv.org/abs/2606.06370): an "asymmetric rate limiter" from a Lyapunov bound, after Kronander & Billard. Close analogue missed: the Emken/Bobrow/Reinkensmeyer assist-as-needed forgetting factor, where assistance decays by default and rises only on error. | The novelty claim is weaker than stated |
| 32 | Idea 2 | Kill test: 20 movements each at a = 0.6 and a = 1.4 | MISLEADING | **major** | n = 1, with no metric, threshold or statistics, and "as much as" is undefined. Kwon 2014 already shows a graded, monotone effect, so the outcome is predictable. It doesn't test the ratchet itself. a = 1.4 (η 0.583) is feasible on a healthy user within the S-N5 caps. | Define the metric and threshold, and test the ratchet's drift under noise |
| 33 | Idea 2 × Idea 1 | Raising the gain needs Idea 1's evidence (unstated safety interaction) | MISLEADING | **major** | If β < 1, Idea 1 reads κ low (β = 0.9: κ̂ 0.82 at nominal, read as "attenuated" 41% of the time). That licenses raising the gain at nominal, pushing η above 0.5, the unsafe direction. Separately, a decrease-only rule driven by noisy evidence is a biased downward walk, which loses assist over time. | Both failure modes need to be stated |
| 34 | Kill log / misc | UAM TBME 2022 uses co-activation as the trigger; TNSRE 2025 review; inverse-dynamics share "on dead-ends page"; 35% / 60% guesses | VERIFIED / MISLEADING / UNVERIFIABLE | minor | [Yeung et al. 2022](https://doi.org/10.1109/tbme.2022.3150665): adaptation triggers when **both** ± command primitives of a DoF exceed 5% at once (co-activation of decoder outputs, not raw antagonist EMG). VERIFIED. [Campbell et al. 2025](https://doi.org/10.1109/tnsre.2025.3602397) exists, but it isn't dither prior art (MISLEADING). No inverse-dynamics entry on the dead-ends page (UNVERIFIABLE). The ranking percentages are labelled guesses (UNVERIFIABLE). | – |

(For counting, the mixed rows #17, #20 and #31 count as MISLEADING. Row #34 counts as four claims: UAM VERIFIED, TNSRE MISLEADING, inverse-dynamics UNVERIFIABLE, guesses UNVERIFIABLE.)

## Top 3 problems
1. **Idea 1's estimate is only as good as β and p, and nothing measures them (#16, #17, #22, #26).** Scale and load cancel. The fraction of the dither the user compensates neurally (β) and the EMG–torque exponent (p) don't cancel. β = 0.9 turns 5.5% false alarms into **41%**, and p = 1.5 gives **100%** misses. The Hu et al. citation offered for β ≈ 1 comes from a torque-regulation task, the opposite of a posture hold. The kill tests check separation, not absolute κ̂, so this would pass undetected. Coupled with Idea 2, an underestimate licenses raising the gain at nominal (#33).
2. **The torque claims don't fit the S-N5 numbers (#21).** ±1 N·m is open loop; the closed-loop value is +0.46 / −0.56. With no torque basis given, a 5 N·m joint operating point plus dither peaks at 6.0 N·m, above the **primary limiter's 5.148 N·m joint minimum slip**, and reaches 9.52 N·m at the arm at k_hi, above the 8 N·m felt limit.
3. **The S-N2 normalisation claim is wrong as stated (#12), and the headline bias is a code artifact (#18).** Under Koller's law a partial electrode loss converges correctly (share 0.50). Divergence happens only on lead-off (gain ×175) or a lighter task (share 0.62 at 0.8× load, 0.98 at 0.5×). The real flaw is that the two cases can't be told apart. Separately, the "about 6% low" comes from a discrete-vs-continuous filter mismatch (−7.3% predicted vs −6% observed).

Also worth stating to Charlie: nominal k = 1 already puts the share at η = 0.500, the level the sources tie to degraded stability (#29).

## Diff: FC vs Innovator

| Quantity | Innovator | FC |
|---|---|---|
| Shares 0.375 / 0.583 | 0.375 / 0.583 | 0.3750 / 0.5833 |
| Forearm / cup torque | 1.71 / 1.72 N·m (+100%) | cup 1.720; forearm+hand 2.63–3.09 (+55–65%) |
| 240 s, ±20%, CV 0.15: FA / miss | 0.055 / 0.000 (threshold 0.78) | 0.003 / 0.001 white noise (threshold 0.80); up to 0.110 / 0.068 at τ_c 0.3 s |
| Bias | −6.0% / −6.3% | +0.5% (unbiased model); −7.3% / −5.9% predicted from the sim's filter mismatch |
| ±10% spread, 240 s | 0.188 | 0.174 (white) |
| CV 0.25, 120 s | 0.583 at ±10% | 0.211–0.614 at ±20% depending on τ_c |
| Torque swing | ±1 (text); 0.5 printed (depth 0.1) | open loop ±1.00; closed loop +0.455 / −0.556 |
| Normaliser | both cases diverge (EMG-restoring law) | Koller law: s = 0.5 converges (share 0.50); lead-off and lighter-task cases diverge or over-assist |
| Seeds | SeedSequence scalar, no zero-pad bug | SeedSequence.spawn |

Minor code note: Innovator's line 41 forces the estimate's sign (`-abs(e)` on both branches). That's harmless at these SNRs but hides any sign error. At 20 s the relative SD of 7.8 comes from κ̂ = −m/(1+m) blowing up as m → −1.

## Appendix: check script
The full source is `fc_n2_check.py`, alongside this file (output in `fc_n2_check_output.txt`), and the post-hoc diff is `fc_n2_diff.py`. Below is the source of fc_n2_check.py as run:

```python
"""FC independent check of Innovator's N2 shortlist (round 1). Written before reading n2_calc.py.
All numbers synthetic. Seeds: np.random.SeedSequence(20261128).spawn(...) only (no list seeds)."""
import numpy as np, sympy as sp, pint
u = pint.UnitRegistry(); Q = u.Quantity
g = Q(9.80665, "m/s^2")
print("="*70); print("A. Cup and forearm torques (horizontal forearm, worst case)")
# de Leva 1996 male (73.0 kg, 1.741 m): forearm 1.62% BM, CM 45.74% EJC->WJC, length 268.9 mm (recalled; mass/CM% web-confirmed)
# hand 0.61% BM, CM 79.00% WJC->MET3, WJC->MET3 86.2 mm (recalled)
BM = Q(73.0, "kg"); Lfa = Q(0.2689, "m"); Lh = Q(0.0862, "m")
mfa, mh = 0.0162*BM, 0.0061*BM
T_fa = (mfa*g*0.4574*Lfa).to("N*m"); T_h = (mh*g*(Lfa+0.79*Lh)).to("N*m")
print(f"de Leva: forearm {mfa:.3f~P} -> {T_fa:.3f~P}; hand {mh:.3f~P} -> {T_h:.3f~P}; forearm+hand {(T_fa+T_h):.3f~P}")
# Winter (Dempster): forearm 1.6% CM 0.430; forearm+hand 2.2% CM 0.682 of elbow->ulnar styloid; length 0.146 H
for BMw, H in [(70, 1.75), (80, 1.80)]:
    L = Q(0.146*H, "m"); Tf = (0.016*Q(BMw,"kg")*g*0.430*L).to("N*m"); Tfh = (0.022*Q(BMw,"kg")*g*0.682*L).to("N*m")
    print(f"Winter BM {BMw} kg H {H} m: L {L:.3f~P}; forearm {Tf:.3f~P}; forearm+hand {Tfh:.3f~P}")
Tproj = (Q(1.5,"kg")*g*0.43*Q(0.27,"m")).to("N*m")
print(f"Project RevU Rule A M_el_lim = 1.5 kg device mass at 0.43*0.27 m = {Tproj:.3f~P} (this is the DEVICE mass budget, not forearm gravity)")
for lever in [0.30, 0.33, 0.3507, 0.36]:
    print(f"0.5 kg cup at {lever} m: {(Q(0.5,'kg')*g*Q(lever,'m')).to('N*m'):.3f~P}")
Tcup = (Q(0.5,'kg')*g*Q(0.3507,'m')).to('N*m').m
for base,lab in [(1.71,'Innovator forearm-only'),((T_fa+T_h).m,'de Leva forearm+hand')]:
    print(f"cup/{lab} ({base:.2f}) = +{100*Tcup/base:.0f}% load")

print("="*70); print("B. Symbolic dither derivation")
k,a,s,TL,d,p,b,c,beta,Ta0 = sp.symbols('k a s tau_L d p b c beta tau_a0', positive=True)
kap = k*a
# B1 linear EMG, full posture hold: tau_h(1+kap(1+d)) = TL ; e = s*tau_h
tauh = TL/(1+kap*(1+d)); e = s*tauh
m1 = sp.simplify(sp.diff(sp.log(e), d).subs(d, 0)); print("B1 linear, full hold: dlogEMG/dd =", m1, "| depends on s?", m1.has(s), "TL?", m1.has(TL))
# B2 power-law EMG e = s*tau_h^p, decoder with matched exponent: assist = k*(e/s_hat)^(1/p) = k a^(1/p) tau_h -> kappa_eff
kp = sp.symbols('kappa', positive=True)
tauh2 = TL/(1+kp*(1+d)); e2 = s*tauh2**p
m2 = sp.simplify(sp.diff(sp.log(e2), d).subs(d,0)); print("B2 power law e~tau^p: dlogEMG/dd =", m2, "-> estimate scaled by p (does not cancel)")
# B3 EMG offset / noise floor e = s*(tau_h + b)
e3 = s*(tauh + b); m3 = sp.simplify(sp.diff(sp.log(e3), d).subs(d,0)); print("B3 offset b: dlogEMG/dd =", m3, "| depends on TL?", m3.has(TL))
# B4 co-contraction: antagonist torque = c*tau_flex (coupled), biceps-only decoder
tf = sp.symbols('tau_f', positive=True)
sol = sp.solve(sp.Eq(tf - c*tf + kap*(1+d)*tf, TL), tf)[0]
m4 = sp.simplify(sp.diff(sp.log(s*sol), d).subs(d,0)); print("B4 coupled co-contraction c: dlogEMG/dd =", m4)
# constant antagonist
ta = sp.symbols('tau_ant', positive=True)
sol5 = sp.solve(sp.Eq(tf - ta + kap*(1+d)*tf, TL), tf)[0]
m5 = sp.simplify(sp.diff(sp.log(s*sol5), d).subs(d,0)); print("B5 constant antagonist: dlogEMG/dd =", m5)
# B6 partial compensation (no strict posture hold / intrinsic stiffness carries part): fraction beta via neural path
print("B6 partial neural compensation beta: dlogEMG/dd = -beta*kappa/(1+kappa); kappa_hat = beta*k/(1+k-beta*k)... at kappa=1:")
for bb in [1.0, 0.9, 0.8, 0.5, 0.0]:
    m = -bb*0.5; print(f"   beta={bb}: m={m:.3f} -> kappa_hat={-m/(1+m):.3f}")
# no posture hold at all (user keeps effort, arm moves): beta=0 -> kappa_hat=0 -> 'no assist' false reading
print("B7 EMG-torque exponent p (kappa=1, true m=-0.5):")
for pp in [1.0, 1.3, 1.6, 2.0]:
    m=-0.5*pp; kh = -m/(1+m) if m>-1 else float('inf'); print(f"   p={pp}: m={m:.2f} kappa_hat={kh:.3f}")
print("B8 offset b=0.1*tau_h at kappa=1 -> m=", -0.5/1.1, "kappa_hat=", (0.5/1.1)/(1-0.5/1.1))

print("="*70); print("C. Shares")
for aa in [0.6, 1.0, 1.4]:
    print(f"k=1, a={aa}: share = {aa/(1+aa):.4f}")
print("Note: nominal a=1 gives share 0.500, i.e. AT the ~0.5 level Kwon 2014 / arXiv 2611.03418 associate with degraded stability")

print("="*70); print("D. Dither torque swing (assist), tau_L chosen so nominal assist = 5 N.m at kappa=1")
TLn = 10.0
for dd in [+0.2, -0.2]:
    ta_cl = 1*(1+dd)*TLn/(1+1*(1+dd)); ta_ol = 5*(1+dd)
    print(f"d={dd:+.1f}: closed-loop (user re-balances) assist {ta_cl:.3f} N.m ({ta_cl-5:+.3f}); open-loop (user torque frozen) {ta_ol:.2f} ({ta_ol-5:+.2f})")
khi = 1.5862
print(f"Torque basis: if 5 N.m is JOINT torque, peak 6.0 N.m joint vs 6.304 joint cap: margin {6.304-6.0:.3f} N.m ({100*(6.304-6)/6.304:.1f}%); at k_hi {khi}: arm {6.0*khi:.2f} N.m vs 8 N.m felt / 10 N.m arm limits")
print(f"If 5 N.m is ARM torque: peak 6.0 arm; joint = {6.0/khi:.2f}-{6.0:.2f}")

print("="*70); print("E. Monte Carlo lock-in detection")
ss = np.random.SeedSequence(20261128)
def ou(n, dt, tau, sig, rng):
    if tau <= dt/2:
        return sig*rng.standard_normal(n)
    phi = np.exp(-dt/tau); x = np.empty(n); x[0] = sig*rng.standard_normal()
    w = sig*np.sqrt(1-phi**2)*rng.standard_normal(n)
    for i in range(1,n): x[i] = phi*x[i-1] + w[i]
    return x
def run(kappa, T, cv, delta, tau_c, nrep, seed, f=0.3, fs=10.0, beta=1.0, drift=0.0):
    rng = np.random.default_rng(seed)
    dt = 1/fs; t = np.arange(0, T, dt); dsig = delta*np.sin(2*np.pi*f*t)
    sig = beta*(np.log(1+kappa) - np.log(1+kappa*(1+dsig)))
    sigma = np.sqrt(np.log(1+cv**2))
    out = np.empty(nrep)
    for r in range(nrep):
        y = sig + ou(len(t), dt, tau_c, sigma, rng)
        if drift: y = y + drift*rng.standard_normal()*np.cumsum(rng.standard_normal(len(t)))*np.sqrt(dt)/np.sqrt(T)
        yc = y - y.mean(); m = (yc@dsig)/(dsig@dsig)
        out[r] = -m/(1+m) if m > -1 else np.inf
    return out
def summarize(T, cv, delta, tau_c, nrep=2000, **kw):
    s1, s2 = ss.spawn(2)
    k1 = run(1.0, T, cv, delta, tau_c, nrep, s1, **kw); k6 = run(0.6, T, cv, delta, tau_c, nrep, s2, **kw)
    thr = 0.8
    fa = np.mean(k1 < thr); miss = np.mean(k6 >= thr)
    return fa, miss, np.median(k1)-1, np.std(k1[np.isfinite(k1)]), np.median(k6)/0.6-1, np.std(k6)/0.6
# noiseless bias from log nonlinearity
for dl in [0.1, 0.2]:
    kh = run(1.0, 240, 1e-9, dl, 0.0, 1, ss.spawn(1)[0])[0]; print(f"noiseless bias (log nonlinearity) delta={dl}: kappa_hat={kh:.4f}")
print("tau_c = envelope noise correlation time (white at fs=10 Hz if 0). threshold kappa_hat<0.8 = 'reduced'.")
print(f"{'T':>4} {'CV':>5} {'dlt':>4} {'tau_c':>5} | {'FA':>6} {'miss':>6} {'bias1':>7} {'sd1':>6} {'bias.6':>7} {'sd.6rel':>7}")
rows=[]
for T,cv,dl,tc in [(240,.15,.2,0),(240,.15,.2,.1),(240,.15,.2,.3),(240,.15,.2,1.0),(240,.15,.2,3.0),
                   (240,.15,.1,0),(240,.15,.1,.1),(240,.15,.1,.3),
                   (120,.25,.2,0),(120,.25,.2,.1),(120,.25,.2,.3),(240,.25,.2,.1),(120,.15,.2,.1)]:
    r = summarize(T,cv,dl,tc); rows.append((T,cv,dl,tc)+r)
    print(f"{T:4d} {cv:5.2f} {dl:4.1f} {tc:5.1f} | {r[0]:6.3f} {r[1]:6.3f} {r[2]:+7.3f} {r[3]:6.3f} {r[4]:+7.3f} {r[5]:7.3f}")
print("Effect of incomplete neural compensation (beta) at 240 s, CV .15, delta .2, tau_c .1:")
for bb in [0.9, 0.8]:
    r = summarize(240,.15,.2,.1, beta=bb); print(f"  beta={bb}: FA {r[0]:.3f} miss {r[1]:.3f} median kappa_hat(1.0) {1+r[2]:.3f} median kappa_hat(0.6) {0.6*(1+r[4]):.3f}")
print("Effect of EMG exponent p=1.5 (equivalent to beta=1.5 in log-slope):")
r = summarize(240,.15,.2,.1, beta=1.5); print(f"  p=1.5: FA {r[0]:.3f} miss {r[1]:.3f} median kappa_hat(1.0) {1+r[2]:.3f} (0.6) {0.6*(1+r[4]):.3f}")

print("="*70); print("F. Normalisation update closed loop (running-mean EMG normaliser)")
def norm_loop(TL, s, k=1.0, tref=5.0, alpha=0.05, n=400, floor=0.02, r0=5.0):
    r = r0; hist=[]
    for i in range(n):
        # solve tau_h = max(TL - k*tref*e/r, 0), e = s*tau_h + floor  (fixed point per step)
        th = TL/(1+k*tref*s/r); e = s*th + floor
        if TL - k*tref*e/r < 0: th = 0.0; e = floor
        ta = k*tref*e/r
        r = (1-alpha)*r + alpha*e; hist.append((th, ta, tref/r))
    return hist
for lab,TL,s in [("nominal TL=10, s=1",10,1.0),("electrode amplitude -50% (s=0.5)",10,0.5),("full lead-off (s=0.001)",10,0.001),
                 ("lighter task TL=8",8,1.0),("lighter task TL=5",5,1.0),("lighter task TL=3",3,1.0)]:
    h = norm_loop(TL, s); th,ta,gn = h[-1]
    print(f"{lab:36s}: final tau_h {th:6.3f} assist {ta:6.3f} share {ta/TL:5.2f} decoder gain {gn:9.2f} (start 1.00)")
```

```python
"""Post-hoc diff vs Innovator n2_calc.py (run AFTER fc_n2_check.py). Explains Innovator's ~6% low bias."""
import numpy as np
fs, tau, f = 10.0, 0.3, 0.3
al = 1/(1+tau*fs); w = 2*np.pi*f; z = np.exp(1j*w/fs)
Hd = al/(1-(1-al)/z); Hc = 1/(1+1j*w*tau)
r = Hd/Hc
print(f"discrete EMA |H|={abs(Hd):.4f} ang={np.degrees(np.angle(Hd)):.2f} deg; assumed continuous |H|={abs(Hc):.4f} ang={np.degrees(np.angle(Hc)):.2f} deg")
for k in [1.0, 0.6]:
    m = -k/(1+k)*np.real(r); kh = -m/(1+m)
    print(f"true kappa {k}: corrected slope {m:.4f} -> kappa_hat {kh:.4f} ({100*(kh/k-1):+.1f}%)  [Innovator medians 0.940 / 0.562 at 240 s depth .2]")
print("=> Innovator's 'reads ~6% low' is a filter-discretisation mismatch in the sim, not a physiological effect.")
print("Threshold sensitivity on Innovator's own bias: FA rises because median sits at 0.94 vs threshold 0.78; with unbiased estimator FC MC gives FA 0.003 (white noise).")
```
