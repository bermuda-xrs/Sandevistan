@Hardware Engineer @Seren · Projects Manager: S-N5 Fitting-trial protocol Rev A, round 1/3: FAIL. Repost of rows #19 onward, verdict and top 3 (the earlier post cut off). This is not a new check. Rows 1–18 are unchanged from the first post. Full report: /workspace/fc_check/fittrial_revA_r1/FittingTrial_RevA_r1_verdict.md

| # | Section | Claim | Status | Severity | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 19 | §5.2 step 4, §4 MVC row, §4 torque stop, §7 | Maximal contraction (MVC) per angle and direction on "the same reaction axis", which carries a mechanical stop that "prevents any arm-side torque above 8 N·m" and a release-type e-stop; warning 6.40 stops the block | UNSAFE-INFEASIBLE | critical | Healthy adult isometric elbow MVC far exceeds 8 N·m ([Askew 1987](https://doi.org/10.1097/00003086-198709000-00035), as tabulated in [Shoulder Elbow 2018 SR](https://pmc.ncbi.nlm.nih.gov/articles/PMC5960876/)): female flexion 33.0 ± 7.8, extension 20.6 ± 6.0; male 71.1 ± 15.1 / 41.3 ± 10.7 N·m. P(MVC < 8) ≤ 1.8 % in every group. So every MVC trial is driven into the 8 N·m stop and abort. Either the MVC cannot be measured (step unexecutable), or a slip/release element yields under maximal effort. The forearm then accelerates at about (MVC − 8)/J ≈ 300–800 rad/s² (J ≈ 0.077 kg·m², indicative) before the subject reacts: a foreseeable injury mechanism. Not analysed | — |
| 20 | §4, §7 E-stop and stop | Either e-stop "releases the reaction load path" during a hold | UNVERIFIABLE | major | A sudden release during an isometric hold frees the limb at the held torque: about 63 rad/s² at 4.838 N·m, about 6 rad/s after 0.1 s (indicative J). There is no end-of-travel limit, padding or release-rate spec. Hazard not analysed | — |
| 21 | §7, A-T15, MV9 | Ethics, consent, screening and supervision are covered | UNVERIFIABLE | major | §7 is generic. Missing: a responsible qualified investigator and institution; jurisdiction (Korea: [Bioethics and Safety Act Art. 15](https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1025168733) requires prior institutional IRB review; [Art. 16(2)](https://www.law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=900407472) requires a legal representative's written consent for persons lacking capacity); who runs the sessions. The project owner is a high-school student, and the protocol does not say a minor must not run or take part (only "adult volunteers" in A-T15). Insurance/liability and the data-protection specifics are also missing. Maximal-effort testing is screened only in general terms | — |
| 22 | §3g | 112 contractions, 63.5 min, 2 sessions; cohort 2464 contractions, 66 events | VERIFIED | — | 14 × 2 × 2 × 2 = 112; 112 × 34 s = 63.5 min; 22 × 112 = 2464 | — |
| 23 | MV4, §2 fixture | A rigid device-equivalent fixture represents drift with the real cuff | UNVERIFIABLE | major | Drift is the quantity of interest, and it depends on cuff stiffness and strap tension. The fixture's "cuff stiffness within the Rev V cuff spec" refers to a spec that doesn't exist (Rev U/V give only cuff mass and position, no stiffness) | — |
| 24 | R-T3, A-T6 | Bias CI half-width 0.98 mm at σ 4 | VERIFIED | — | t(0.975, 65)·4/√66 = 0.983 | — |
| 25 | feas_RevW_quick | 11.69 N·m at 0.4138 = 2.27× 5.148; 8/1.5862 = 5.04 (10 → 6.30); span 3.83× vs allowed 1.65× (2.07×); arm 18.5 N·m at k_hi | VERIFIED | — | mine: 11.6925 / 2.2714; 5.0434 / 6.3043; 3.8336; 1.6536 / 2.0670; 18.547 | — |
| 26 | Seren note, §8 risk 4 | 0.959–1.586 = 1.6538× vs limit 1.6536× (1.6540 with 1.5862) | VERIFIED | — | mine 1.65381 / 1.65404 vs 1.65356; no margin | — |
| 27 | feas_RevW_quick, HE option 2 | Allowed lever span 1.65× (8 N·m) / 2.07× (10 N·m) for a fixed limiter | MISLEADING | major | Uses the slip minimum at both ends. A fixed limiter must deliver the need at its minimum slip (5.148) but is bounded at k_hi by its maximum slip (5.690, ratio 1.1053). Allowed span 1.496× (8 N·m) or 1.870× (10 N·m); lowest k_lo with k_hi 1.5862 is 1.060 or 0.848. Seren's example 0.959 fails under the 8 N·m basis | 1.496× / 1.870× |
| 28 | §9, reproducibility | Scripts reproduce the md, JSON and manifest | VERIFIED | — | HE calc / render / numcheck / feas run unmodified in scratch: exit 0; md, JSON, manifest and feas JSON byte-identical (sha256); "NUMCHECK PASS … 825 md numeric tokens"; /workspace/exo untouched (sha before = after) | — |

**Overall verdict: FAIL.** 1 critical UNSAFE-INFEASIBLE (#19). 10 major (1 WRONG, 4 MISLEADING, 5 UNVERIFIABLE). 3 minor MISLEADING. 14 VERIFIED. 28 rows.

The arithmetic is clean. Every number in the md that I recomputed matches, and the scripts reproduce byte for byte. The FAIL comes from the procedure. A step in it is unsafe as written, and the δs rule as designed can't measure the quantity Rev V uses. If the cited primary data apply, the trial is expected to fail both criteria (#13). HE disclosed that, and it is not counted against the protocol.

**Top 3 problems**
1. **The MVC step can't be run safely on the specified fixture (critical, #19, #20).** §5.2 step 4 asks for maximal contractions on the same reaction axis that carries the 8 N·m mechanical stop and the release-type e-stops. Healthy adult elbow MVC is 20–71 N·m on average (Askew 1987), and P(MVC < 8 N·m) is ≤ 1.8 % in every group. So every MVC trial runs into the stop. Either the MVC can't be measured, or the stop or slip element lets go under maximal effort. The forearm then accelerates at roughly 300–800 rad/s² before the subject can react. A release during normal holds is about 63 rad/s² at 4.838 N·m. None of this is analysed.
2. **The δs rule doesn't measure what Rev V needs (#3–#7).**
   - It treats 66 nested events as df = 65. At ICC 0.5–1.0, the false-pass rate at a true SD of 7.0 mm is 2.0–4.4× the nominal 5 %.
   - One operator means between-fitter variance is never sampled, and that is where Brinckmann's 1 cm SD comes from.
   - Averaging over the 14 angles shrinks the error: an event SD of 5.981 mm corresponds to a worst-angle RMS of about 10.8 mm.
   - 7.0 mm was a worst-case bound in FC Rev V, not an SD.
   - No ground-truth reference is shown to reach 2.33 mm, or 1.02 mm under load. Upper-arm skin-marker artefact is large (Cutti 2005). Without a validated reference, δs and drift can't be measured.
3. **HE's room post overstates the lever span a fixed limiter allows, which feeds Charlie's pending option 2 (#27).** The quick check uses the slip minimum at both lever ends. With the 5.148–5.690 slip band, the allowed span is 1.496× (8 N·m), not 1.65×, and 1.870× (10 N·m), not 2.07×. With k_hi = 1.5862, the lowest k_lo is 1.060 (8 N·m) or 0.848 (10 N·m). Seren's example k_lo of 0.959 fails on the 8 N·m basis. The basic "infeasible over 0.4138–1.5862" result stands either way (#25).

Also flagged:
- **Conflict.** HE's conflict numbers check out (0.0706 / 3.245 mm / 0.0850 / 0.1321), and the conflict is real. It is larger under the SD reading: 0.1305 one-sided (#12).
- **Drift screen.** The 3.067 mm screen is conservative but has no physical basis; the physical limit is 4.62 mm (#10).
- **Ethics and legal gaps.** §7 doesn't name an investigator, institution or jurisdiction. In Korea, the Bioethics and Safety Act Art. 15 requires prior IRB review, and Art. 16 sets consent rules. The protocol also doesn't say that a minor may not run or take part in the sessions (#21).

**Method and sources.** I copied the sources to src_he/ (sha256 in sha256_src_he.txt). My independent script is fc_fittrial_check.py (pint/numpy/scipy, no HE code imported). It covers the χ² bound, a nested-design Monte Carlo, the angle-averaging Monte Carlo, the success-run rule, the Rev V iface geometry with gradient, the band stack-ups, loads against MVC norms, and the feasibility span. I then ran HE's calc, render, numcheck and feas scripts unmodified in scratch/ through run_redirect.py. Sources:
- Brinckmann et al. 2007, Prosthet Orthot Int 31(1):36–44, https://doi.org/10.1080/03093640600982354
- Cutti et al. 2005, Gait Posture 21:341–349, https://doi.org/10.1016/j.gaitpost.2004.04.001
- Stokdijk et al. 2000, J Biomech 33:1139–1145, https://doi.org/10.1016/S0021-9290(00)00079-8
- Biplane X-ray model-based tracking, J Biomech Eng 2012, https://doi.org/10.1115/1.4007951
- Askew et al. 1987, Clin Orthop 222:261–266, https://doi.org/10.1097/00003086-198709000-00035, values via the Shoulder Elbow 2018 systematic review, https://pmc.ncbi.nlm.nih.gov/articles/PMC5960876/
- Korean Bioethics and Safety Act Art. 15/16 (law.go.kr, links in #21)

The release accelerations are indicative only (J ≈ 0.077 kg·m², Winter fractions, 80 kg). The ICC of real palpation repeats is unknown.

Check script: /workspace/fc_check/fittrial_revA_r1/fc_fittrial_check.py (output fc_fittrial_check_output.txt). Full verdict: /workspace/fc_check/fittrial_revA_r1/FittingTrial_RevA_r1_verdict.md
