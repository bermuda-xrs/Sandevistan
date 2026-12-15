<callout icon="📌" color="yellow_bg">
Source: Charlie, Nov 10 2026. Status: unverified (no Fact Checker Bot pass yet). Seren's review notes are at the bottom.
</callout>

# Re-auditing the 10 Exoskeleton Issues: What Is Solved, What Is Misframed, and What Is Still Worth Building (November 2026)

Only three of the original ten issues hold up as research problems: signal drift (#2), evaluation (#10), and a narrow version of intent decoding. The other seven are covered by an industry standard, already handled by textbook engineering, or misframed for an exoskeleton worn by someone with intact sensation. The best AI/ML project is not "decode EMG better." It is "keep an EMG-driven assist controller safe and useful while the signal drifts and while the user adapts to the robot, without labelled recalibration." That problem sits where four of the new issues below overlap.

## TL;DR
- **Survivors:** #2 Drift (B) and #10 Evaluation (B) remain valid. Industry's answer is still manual recalibration, as with Coapt. Exoskeleton standards such as ASTM F48 do not measure long-term EMG robustness. #1 Intent decoding is mostly *solved in research by non-EMG methods* (C). Molinaro et al., *Nature* 2024, estimate joint moments from wearable sensors without EMG. EMG only stays relevant as an add-on signal.
- **Take off the shelf:** #3 Mechanical coupling, #4 Actuation/power, #5 Transparency and #9 Safety have efficient standards (A). Examples are quasi-direct-drive actuators with backdrive torque below 0.5 Nm, commercial hip exoskeletons of about 1.7 kg, 21 CFR 890.3480 and IEC 80601-2-78. #7 Feedback and #8 Noise are misframed or engineering hygiene (D). #6 Precision/tremor is a research result not adopted by industry (C), and industry chose nerve stimulation instead.
- **Recommended core:** (1) drift-aware, *abstaining* label-free adaptation that knows when not to update; (2) modelling and compensating the change in EMG that the exoskeleton's own assistance causes as the user adapts; (3) an open long-term, closed-loop benchmark that replaces offline accuracy. All three can be done with a single-joint elbow exoskeleton, low-cost EMG and public datasets (NinaPro DB6, emg2qwerty, emg2pose, the Meta generic neuromotor dataset).

## 1. Summary verdict table

| # | Original issue | Verdict | One-line reason | Valid? |
|---|---|---|---|---|
| 1 | Intent decoding | **C** (with a D component) | Task-agnostic joint-moment estimation from IMUs and encoders (Georgia Tech, *Nature* 2024) assists across 35+ activities without EMG. Most consumer exoskeletons use no EMG. EMG-only decoding is a misframed goal for exoskeletons. | **No** as framed. A narrow EMG-as-anticipatory-add-on question survives inside new issue N3. |
| 2 | Signal drift / label-free adaptation | **B** | The industry standard is user-initiated recalibration (Coapt) plus supervised adaptation. Unsupervised methods exist but are not replicated across labels, sites or long horizons. | **Yes** |
| 3 | Mechanical coupling | **A** (for single-joint devices) | Passive self-aligning DOFs, soft cuffs and soft exosuits are standard practice. In Sarkisian, Ishmael & Lenzi's 14-subject knee study (IEEE TNSRE 2021), a self-aligning mechanism cut spurious forces and torques by up to 97%. | No |
| 4 | Actuation and power | **A** | QDD/BLDC actuators plus about 72 Wh packs give 1.7–1.8 kg hip devices with 800–1000 W peak power. | No |
| 5 | Transparency | **A** | QDD backdrive torque is 0.2–0.4 Nm, and zero-torque control cuts residual torque about 4×. | No |
| 6 | Precision / tremor | **C** (healthy-user precision: D) | Exoskeleton tremor suppression works in research but is not commercialised: WOTAS gave a consistent 40% tremor-power reduction in 10 patients (Rocon et al., IEEE TNSRE 2007). Industry chose nerve stimulation (Cala). There is no evidence base for precision augmentation in healthy users. | No |
| 7 | Sensory feedback | **D** | The wearer's proprioception is intact and the limb is physically coupled to the device. Even in prostheses, real-life benefits of supplementary feedback are unproven. | No |
| 8 | Noise / interference | **D** | Differential amplification, isolation, filtering and placement guidance are textbook practice. Motion artifact under cuffs is a design constraint, not a research gap. | No |
| 9 | Safety / failure behaviour | **A** | FDA Class II special controls, IEC 80601-2-78, ISO 13482, IEC 60601-1 and ISO 14971 cover classical hazards. The *adaptive-ML* gap is moved to N5. | No (but see N5) |
| 10 | Evaluation | **B** | ASTM F48 test methods, metabolic cost and Fitts'-law tests exist. None measures long-term EMG robustness or closed-loop performance under drift. | **Yes** |

## 2. Detailed audit per issue

### Issue 1: Intent decoding. Verdict C (research solution not adopted), with a strong D component
- **What industry actually does.** Most commercial lower-limb exoskeletons do not use EMG at all. Hypershell markets an "AI MotionEngine" that switches modes from motion sensing. [exoskeletonreport](https://exoskeletonreport.com/product/hypershell-x/) Its product page lists motor torque, battery and weight, not biosignals. [hypershell](https://hypershell.tech/en-us/collections/exoskeleton) Cyberdyne's HAL is the main commercial EMG exception. Its FDA clearance letter (K171909, December 2017) states that "Medical HAL mainly uses surface electromyography bioelectrical signals" to control movement. [cyberdyne](https://www.cyberdyne.jp/wp_uploads/2017/12/171219_FDA_ENG_1.pdf) HAL is a supervised rehabilitation device and was cleared under both 21 CFR 890.3480 and 882.5050. [cyberdyne](https://m.cyberdyne.jp/en/news/6561.html)
- **The research solution.** Molinaro, Scherpereel, Schonhaut, Evangelopoulos, Shepherd and Young (*Nature* 635:337–344, November 2024) built a task-agnostic hip exoskeleton controller. [researchgate](https://www.researchgate.net/publication/385780564_Task-agnostic_exoskeleton_control_via_biological_joint_moment_estimation) [nature](https://www.nature.com/articles/s41586-024-08157-7) A temporal convolutional network estimates the user's *biological joint moment* from onboard sensors and assists in proportion to it. This avoids task classification and gait-phase estimation. [researchgate](https://www.researchgate.net/publication/385780564_Task-agnostic_exoskeleton_control_via_biological_joint_moment_estimation) The earlier *Science Robotics* paper (Molinaro, Kang and Young, 9:eadi8852, 2024) unified walking, stairs and ramps. [nsf](https://par.nsf.gov/biblio/10510245-estimating-human-joint-moments-unifies-exoskeleton-control-reducing-user-effort) [gatech](https://coe.gatech.edu/news/2024/11/no-matter-task-new-exoskeleton-ai-controller-can-handle-it) Luo et al. (*Nature* 630:353–359, June 2024) trained a controller in about 8 h of simulation with no human experiments. It reduced metabolic rate by 24.3%, 13.1% and 15.4% for walking, running and stair climbing versus no exoskeleton. [nature](https://www.nature.com/articles/s41586-024-07382-4) [nih](https://pubmed.ncbi.nlm.nih.gov/38867127/) [semanticscholar](https://www.semanticscholar.org/paper/Experiment-free-exoskeleton-assistance-via-learning-Luo-Jiang/dd63c6adfcbc8184d693ee47fb57b5a8557da83e) A 2026 *Nature Machine Intelligence* Perspective, "A roadmap for end-to-end task-agnostic exoskeleton control", now treats joint-moment estimation as the field's direction. [nature](https://www.nature.com/articles/s42256-026-01297-7)
- **Caveats on that evidence.** A published critique ("Experiment-free learning of exoskeleton assistance remains an unsolved problem") argues that Luo et al.'s 24.3% baseline flatters the result. Its re-analysis against the zero-torque condition and adjusted for device mass gives much lower savings. [researchgate](https://www.researchgate.net/publication/403540897_Experiment-free_learning_of_exoskeleton_assistance_remains_an_unsolved_problem) Treat sim-to-real as promising, not settled.
- **Where EMG still matters.** Scherpereel et al. (*IEEE TBME* 71:2718–2727, 2024) improved joint-moment estimates in real-world tasks by adding EMG and instrumented insoles. [nature](https://www.nature.com/articles/s42256-026-01297-7) EMG's real value is *anticipation* (it precedes force by the electromechanical delay) and *non-cyclic, upper-limb* tasks where gait-phase tricks fail. That is a narrower, valid question, folded into N3.
- **Upper-limb pattern recognition.** Coapt Complete Control is the commercial standard for prostheses. [coaptengineering](https://coaptengineering.com/wp-content/uploads/2026/01/Coapt-Reimbursement-Guide-v6.0.pdf) [coaptengineering](https://coaptengineering.com/wp-content/uploads/2020/03/pattern_recognition_explained.pdf) Its value is established for amputees, who have no limb to measure kinematically. That does not transfer to an exoskeleton user whose limb motion can be sensed directly.
- **Meta's wristband does not change this verdict.** It shows cross-user generalization at the *wrist* for *HCI gestures* (section 4, N4).
- **Bottom line.** Don't make "a better EMG classifier" your contribution. For assist torque, use joint-moment-style estimation. Use EMG where it adds lead time or works where kinematics can't.

### Issue 2: Signal drift and label-free adaptation. Verdict B (standard exists, inadequate). VALID
- **Industry standard.** Coapt's own clinical material describes the approach: "pattern recognition control can adapt to changing conditions by means of recalibration", done by the user while wearing the device. [coaptengineering](https://coaptengineering.com/wp-content/uploads/2020/03/pattern_recognition_explained.pdf) Coapt has added *supervised* adaptive classification that reuses historical EMG. An at-home study (MEC 2022 proceedings) reported that it reduced how often users chose to recalibrate. [unb](https://www.unb.ca/ibme/_assets/documents/mec22proceedings2.pdf) This is still supervised, labelled recalibration, just less often.
- **Research state, 2024–2026.**
  - Online unsupervised adaptation of a latent autoencoder representation (*IEEE TNSRE*, 2025, Imperial/Bath) converged in about 50% of the time of prior methods. It matched supervised adaptation after deliberate electrode shifts in cursor and prosthetic-hand tasks. [imperial](https://spiral.imperial.ac.uk/entities/publication/b36ac4bf-137c-464a-aef0-d4ec63a67590) [nih](https://pubmed.ncbi.nlm.nih.gov/40031560/)
  - A self-calibrating random-forest "plug-and-play" model (*J. Neural Eng.*, 2025) was tested for up to 5 weeks. [researchgate](https://www.researchgate.net/publication/394942530_Unsupervised_Coadaptation_via_Incremental_Learning_for_Myoelectric_Control_Motivation_Review_and_Future_Directions) [iop](https://iopscience.iop.org/article/10.1088/1741-2552/adada0)
  - Context-informed incremental learning (CIIL, 2025) improved usability in VR tasks even though offline accuracy fell. [arxiv](https://arxiv.org/pdf/2505.06064)
  - A 2025 review, "(Un)supervised (Co)adaptation via Incremental Learning for Myoelectric Control", concludes these approaches "are rapidly advancing" robustness. It notes that sudden changes such as a 45° electrode shift remain hard "without reliable labels". [researchgate](https://www.researchgate.net/publication/394942530_Unsupervised_Coadaptation_via_Incremental_Learning_for_Myoelectric_Control_Motivation_Review_and_Future_Directions)
  - Electrode-shift estimation and compensation methods work but "heavily rely on the original electrode location", in the authors' own words. [doi](https://doi.org/10.1109/tnsre.2025.3545818)
- **How big the problem is.** The NinaPro DB6 paper (Palermo, Cognolato, Gijsberts, Müller, Caputo & Atzori, ICORR 2017, pp. 1154–1159) states that "the accuracy obtained by training and testing on acquisitions at different times is on average 27.03% lower than training and testing on the same acquisition" (10 subjects, 5 days, 2 sessions per day); a follow-up paper in *Sensors* cites Palermo's figures as 52.43% within a session versus 25.40% across sessions. Meta's emg2qwerty benchmark (NeurIPS 2024) reports over 50% character error rate for a generic model on a new user without personalization. [arxiv](https://arxiv.org/html/2410.20081v3)
- **Why it is not solved.** No method has shown, across multiple labs, (a) months of label-free operation, (b) protection against pseudo-label error accumulation (self-training on its own mistakes), and (c) a principled rule for *when not to adapt*. Results are mostly in classification, not the continuous torque regression an exoskeleton needs.

### Issue 3: Mechanical coupling. Verdict A (for a single-joint device)
- Standard practice is passive degrees of freedom and soft interfaces. Hypershell's ProX has nine joints, one active and eight passive. [tomsguide](https://tomsguide.com/news/this-ai-powered-exoskeleton-turns-you-into-an-outdoor-adventuring-cyborg) ReWalk's ReStore soft exosuit is FDA-cleared under 21 CFR 890.3480 (K190337). [fda](https://www.accessdata.fda.gov/cdrh_docs/pdf19/K190337.pdf)
- Evidence: in Sarkisian, Ishmael & Lenzi's 14-subject powered-knee study ("Self-Aligning Mechanism Improves Comfort and Performance With a Powered Knee Exoskeleton", *IEEE TNSRE* 29:629–640, 2021), "the spurious forces and torques were reduced by up to 97% when the self-aligning mechanism was unlocked", with up to 15.3% more comfort and 38% better performance. The cost is mass, about 190 g in one design. [researchgate](https://www.researchgate.net/publication/340043104_Design_Development_and_Validation_of_a_Self-Aligning_Mechanism_for_High-Torque_Powered_Knee_Exoskeletons) A 2024 systematic review (Chen, Zhou and Leng, *IEEE TNSRE* 32:3815–3827) catalogues self-alignment, attachment interfaces and customisation as mature design families. [doaj](https://doaj.org/article/b0acbade7ac64a55b459378e74dc3132)
- Residual: quantitative pressure and shear comfort thresholds are less standardised. ISO TC 299 work on a skin-stress test method was reported as in development. [researchgate](https://www.researchgate.net/publication/331055457_ASTM_F48_Formation_and_Standards_for_Industrial_Exoskeletons_and_Exosuits) This is not a good ML contribution. **Use:** a 1-DOF elbow with a passive sliding or rotational DOF at the forearm cuff, wide padded cuffs and hook-and-loop straps.

### Issue 4: Actuation and power. Verdict A
- **QDD reference design.** Yu et al. (*IEEE/ASME TMECH* 2020) built a hip exoskeleton actuator weighing 777 g with an 8:1 gearbox. It gives 17.5 Nm nominal and 42 Nm peak torque, 0.4 Nm backdrive torque and 62.4 Hz torque bandwidth. Torque-tracking RMS error was 5.75–6.35% of peak during walking. [arxiv](https://arxiv.org/pdf/2004.00467) [nih](https://pubmed.ncbi.nlm.nih.gov/33746504/)
- **Consumer state of the art.**
  - Hypershell X Pro S: 800 W, 72 Wh battery, 1.7 kg net (about 2.6 kg total), and a listed max motor torque of 22 N·m. [hypershell](https://hypershell.tech/en-us/collections/exoskeleton)
  - Dnsys X1: 1.6 kg, claimed 40 Nm torque and 25–30 km range. [newatlas](https://newatlas.com/outdoors/dnsys-x1-all-terrain-exoskeleton/)
  - Note: earlier Hypershell marketing quoted 32 N·m "continuous" torque, which conflicts with the current spec sheet's 22 N·m. [exoskeletonreport](https://exoskeletonreport.com/product/hypershell-x/) [hypershell](https://hypershell.tech/en-us/collections/exoskeleton) Treat consumer torque claims as unverified marketing.
- For a single elbow joint (peak biological torque in daily tasks is far below hip loads), off-the-shelf QDD hobby actuators are enough. Torque density is no longer a research bottleneck.

### Issue 5: Transparency. Verdict A
- QDD plus a low-friction transmission is intrinsically transparent. A QDD knee exoskeleton measured about 0.22 N·m backdrive torque (*IEEE T-RO* 2022). [github](https://haosu-robotics.github.io/PDFs/2022_TRO_Modeling_and_Stiffness-Based_Continuous_Torque_Control_of_Lightweight_Quasi-Direct-Drive_Knee_Exoskeletons_for_Versatile_Walking_Assistance.pdf) In a cable-driven QDD knee, zero-impedance control reduced resistance from 0.8 Nm to 0.2 Nm. [github](https://haosu-robotics.github.io/images/Paper/AQuasiDirectDriveCableActuationSystemforAnIntrinsicallySafeKneeExoskeleton.pdf) The standard recipe is current-mode torque control, friction and inertia feedforward, and a zero-torque mode.
- Residual torque of commercial consumer devices is rarely published, which is a transparency-of-reporting gap rather than a technical one.

### Issue 6: Precision and tremor. Verdict C (exoskeleton tremor suppression), D (precision for healthy users)
- **Research solution.** WOTAS, an active wrist and elbow orthosis, was tested in 10 patients with essential tremor, Parkinson's or MS (Rocon et al., *IEEE TNSRE* 15:367–378, 2007), where it could "achieve a consistent 40% of tremor power reduction for all users, being able to attain a reduction ratio in the order of 80% tremor power in specific joints of users with severe tremor." Other lab orthoses report 50–99% suppression, but mostly on robotic tremor simulators or 1–10 subjects. [encyclopedia](https://encyclopedia.pub/entry/8754) [nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC8380769/)
- **What industry adopted instead.** Cala Trio is FDA-cleared wrist-worn nerve stimulation. It is the best-studied device, with 71% tremor-power reduction reported by the device itself and 65% of users reporting better daily functioning. [nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC11568799/) [tremorjournal](https://tremorjournal.org/articles/10.5334/tohm.930) [researchgate](https://www.researchgate.net/publication/385733169_Shaking_Up_Essential_Tremor_Peripheral_Devices_and_Mechanical_Strategies_to_Reduce_Tremor) GyroGlove and passive dampers "mostly lack published clinical trial data", per the 2024 review *Tremor and Other Hyperkinetic Movements*. [steadiwear](https://steadiwear.com/blogs/tremor/best-weighted-gloves-for-tremors-in-2026-honest-comparison) [tremorjournal](https://tremorjournal.org/articles/10.5334/tohm.930) A GyroGlove multi-centre trial (NCT05958030) is listed as ongoing. [gyrogear](https://gyrogear.net/blog/essential-tremor-treatment-options/)
- **Why exoskeleton suppression wasn't adopted:** bulk, cost, and wearer acceptance versus a wristband. Precision augmentation for *healthy* users has no evidence base I could find. **Drop this issue**, unless you later pivot to a tremor population.

### Issue 7: Sensory feedback. Verdict D (misframed)
- Sensinger and Dosen's review (*Frontiers in Neuroscience* 14:345, 2020) concludes that many studies cannot show "meaningful performance improvements in real-life scenarios". The reason is that supplementary feedback competes with vision, the motor plan and other feedback the user already has. [frontiersin](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2020.00345/xml/nlm)
- In a prosthesis the native sensation is *lost*. In an exoskeleton the wearer's proprioception and touch are intact, and the device moves their own limb. Adding vibrotactile feedback about what is already felt has no demonstrated benefit. Only a status or alarm cue is useful, for example "assist off", "adapting" or "fault". That is a one-motor buzzer, not a research problem.

### Issue 8: Noise and interference. Verdict D (engineering hygiene)
- Standard practice: differential or double-differential electrodes with high CMRR, a right-leg drive or reference electrode, bandpass filtering (about 20–450 Hz), notch filtering or adaptive line cancellation, galvanic isolation and battery power (IEC 60601-1 for medical builds), electrode placement per SENIAM, and physical separation and shielding from motor-driver leads. Commercial wireless sensors (e.g., Delsys Trigno) are routinely used next to exoskeletons, including NinaPro DB6's 14-electrode Delsys setup. [arxiv](https://arxiv.org/pdf/2601.04181)
- Real residual: electrodes *under cuffs* pick up motion artifact and pressure-modulated signals. A study on a gastrocnemius-controlled hip exoskeleton names cuff coverage as a key barrier. [nih](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5817084/) Treat this as a design constraint: place electrodes away from cuff edges, and fold cuff-pressure-induced shift into your drift model (Issue 2).

### Issue 9: Safety and failure behaviour. Verdict A (classical hazards)
- **US:** powered lower-extremity exoskeletons are Class II under 21 CFR 890.3480 (product code PHL). [ecfr](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-890/subpart-D/section-890.3480) [vercel](https://volition-eight.vercel.app/) Special controls require biocompatibility, software V&V, electrical safety and EMC, durability bench testing, simulated-use testing of "device commands and safeguard under worst case conditions", and verification of manual overrides. [ecfr](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-890/subpart-D/section-890.3480)
- **International:** IEC 80601-2-78:2019 covers medical robots for rehabilitation, assessment, compensation or alleviation; FDA recognised it in 2021. Its scope sends non-medical personal-care robots to ISO 13482. [fda](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=42931) Also relevant are IEC 60601-1 (electrical), ISO 14971 (risk management), IEC 62304 (software lifecycle) and ISO 13485 (quality systems). ReWalk's 510(k) cites IEC 62304 and IEC 60601-1-11. [fda](https://www.accessdata.fda.gov/cdrh_docs/pdf22/K221696.pdf)
- **Standard engineering:** hard end-stops at anatomical range-of-motion limits, current and torque limits, a watchdog that drops to zero torque on lost EMG or communications, signal-quality gating, and an e-stop.
- **Gap:** none of these standards specifies how to verify a controller whose parameters *change during use*. That is new issue N5.

### Issue 10: Evaluation. Verdict B (standards exist but are inadequate). VALID
- **What exists.**
  - The ASTM F48 suite includes F3323 (terminology), F3427-25 (environment documentation), F3443-20(2025) (load handling), F3444 (user training), F3474 and F3518 (metrics), F3517-21 (movement), F3523-21 (confined space), F3528-21 (gait), F3576-22 (test configuration), and the 2025 additions F3747 (crawling), F3748 (inclines), F3749/F3750 (logistics and tool handling) and F3772 (ladders). [astm](https://www.astm.org/membership-participation/technical-committees/committee-f48/subcommittee-f48/jurisdiction-f4803) [exoskeletonreport](https://exoskeletonreport.com/2024/09/astm-exo-games-2024-a-fusion-of-innovation-education-and-real-world-challenges/)
  - Physiological standards: indirect-calorimetry metabolic cost and EMG reduction.
  - Myoelectric usability: ISO 9241-9 Fitts'-law target acquisition, which has "become a common framework for evaluating closed-loop myoelectric control". [arxiv](https://arxiv.org/html/2610.24802v1)
- **The gap.** Offline accuracy is a poor predictor of usability. [researchgate](https://www.researchgate.net/publication/264085492_On_the_Usability_of_Intramuscular_EMG_for_Prosthetic_Control_A_Fitts'_Law_Approach) [sciencedirect](https://www.sciencedirect.com/science/article/abs/pii/S174680942100731X) In one comparison, offline and online performance "was not correlated to any of the online performance indices" for two of three algorithms. [researchgate](https://www.researchgate.net/publication/262789058_A_real-time_comparison_between_direct_control_sequential_pattern_recognition_control_and_simultaneous_pattern_recognition_control_using_a_Fitts'_law_style_assessment_procedure) Users have controlled systems well "despite offline accuracies below 40%". A 2026 closed-loop study ("Is User Calibration Still Necessary for Continuous Myoelectric Control?") found that calibrated controllers with higher offline accuracy "did not achieve higher online reliability". [arxiv](https://arxiv.org/html/2610.24802v1) No standard protocol tests an EMG-driven assistive device over days with re-donning, fatigue and sweat, against a non-adaptive baseline, in closed loop.

## 3. Solved in research but not adopted by industry (you asked to be told)

1. **Task-agnostic exoskeleton control via biological joint-moment estimation.** Molinaro et al., *Nature* 2024; *Science Robotics* 2024. Evidence: strong, on multiple tasks and users from one lab group, with a 2026 *Nat. Mach. Intell.* roadmap. Why not adopted: it needs large lab-collected training sets (force plates, motion capture), validation across body types, and a regulatory path for a learned controller. Consumer devices use simpler gait-phase heuristics. *Use it as the non-EMG baseline your EMG add-on must beat.*
2. **Learning exoskeleton controllers in simulation.** Luo et al., *Nature* 2024. Evidence: moderate; a single lab, contested metabolic baseline. Why not adopted: sim-to-real fidelity, and the critique above.
3. **Human-in-the-loop optimisation.** Stanford's Collins lab (Zhang et al., *Science* 2017) and follow-ups, including real-world personalisation in *Nature*. Evidence: strong and replicated. Why not adopted: it needs a metabolic cart or long optimisation sessions per user. Not verified in this audit beyond secondary citations.
4. **Active exoskeleton tremor suppression.** WOTAS and successors: a consistent 40% tremor-power reduction across 10 clinical users and about 80% in specific joints of severe-tremor users (Rocon et al., IEEE TNSRE 2007), and up to 98–99% on simulators. Why not adopted: bulk, cost, acceptance. Industry chose peripheral nerve stimulation (Cala Trio, FDA-cleared). [steadiwear](https://steadiwear.com/blogs/tremor/best-weighted-gloves-for-tremors-in-2026-honest-comparison) [nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC11568799/)
5. **Self-aligning joint mechanisms.** Up to 97% reduction in spurious forces and torques (Sarkisian, Ishmael & Lenzi, IEEE TNSRE 2021, 14 subjects). Partially adopted as passive DOFs in consumer exoskeletons. Full spatial self-alignment is rare because of added mass (about 190 g per joint).
6. **Supervised adaptive pattern recognition.** Vidovic et al. covariate-shift LDA adaptation, *IEEE TNSRE*; Coapt's historical-data adaptation. This is the one item *being* adopted, by Coapt, which reinforces that the unsupervised version is what remains open.

## 4. New valid issues found

**N1. Offline metrics don't predict closed-loop assistive performance. Verdict E (open).** Evidence: above, plus the 2025 *IEEE TNSRE* study on feedback-informed screen-guided training. It found that static-gesture training gives higher offline accuracy while dynamic training gives better online usability. [doi](https://doi.org/10.1109/tnsre.2025.3636911) No validated offline proxy exists, especially for *continuous torque* control. Tractability: high. This is pure ML plus a cheap online test.

**N2. Knowing when not to adapt: drift detection, confidence and abstention for label-free adaptation. Verdict E.**
- Unsupervised adapters update every time; the 2025 incremental-learning review flags label-free recovery from sudden shifts as unsolved. No myoelectric paper I found combines calibrated drift detection (distinguishing electrode shift, fatigue and intentional change in strategy), selective pseudo-labelling, and rollback.
- Why it matters: the failure mode is *catastrophic drift*, where wrong pseudo-labels reinforce themselves.
- Tractability: high, using public multi-session datasets.

**N3. Assistance-induced EMG shift and human–controller co-adaptation. Verdict E.**
- Under proportional myoelectric control the user *changes* their muscle activation in response to assistance. In a pneumatic ankle exoskeleton, Gordon & Ferris (*J Biomech* 2007) found that "with practice, subjects reduced soleus recruitment by approximately 35%" over two 30-min sessions, and Sawicki & Ferris (*J Exp Biol* 2008, bilateral) found about a 28% reduction over three sessions. With a commercial Dephy Exoboot under proportional myoelectric control, triceps-surae activity showed "only small non-significant decreases" over 30 minutes (*IEEE OJEMB* 2023). [doi](https://doi.org/10.1109/ojemb.2023.3288469) That is a contradiction in how much and how fast users adapt.
- A 2018 *JNER* study attributed lower muscle activity under timing-based control to "slacking", and noted that a dynamically adjusting gain partly compensates. [biomedcentral](https://jneuroengrehab.biomedcentral.com/articles/10.1186/s12984-018-0379-6)
- So the decoder's input distribution depends on the decoder's own output. That is a closed-loop non-stationarity that standard domain adaptation ignores. The 2025 *TNSRE* co-adaptation paper addresses the user–decoder loop for prostheses and cursors, not for torque assistance that physically changes the muscle demand.
- Tractability: medium-high on a 1-DOF elbow rig.

**N4. Cross-user and cross-hardware generalisation on low-channel, low-cost sensors at non-wrist sites. Verdict E.**
- Meta's generic models (Kaifosh, Reardon et al., *Nature* 645:702–711, 2025) needed a custom 16-channel band and thousands of participants (the preprint cites ">6,500 participants for one network"). They still trail conventional input: 0.88 versus 1.45 gestures/s with a Joy-Con, and 20.9 versus about 36 WPM on a phone keyboard. [springer](https://link.springer.com/article/10.1140/epjs/s11734-026-02169-2) [vrarwiki](https://vrarwiki.com/wiki/Meta_Neural_Band) Twenty minutes of personalisation still gave a 16% improvement in handwriting. [nature](https://www.nature.com/articles/s41586-025-09255-w)
- Results on EMG foundation models are mixed:
  - A December 2025 bioRxiv model (1,667 subjects, 197 h) beat subject-specific baselines (F1 0.697 vs 0.638). [biorxiv](https://www.biorxiv.org/content/10.64898/2025.12.17.694831v1.full.pdf) [biorxiv](https://www.biorxiv.org/content/10.64898/2025.12.17.694831v1.full)
  - A 2026 arXiv benchmark ("Do sEMG Foundation Models Improve Cross-Subject Generalisation?") found that pretraining's benefit "largely disappears under inter-subject evaluation". Classical ML matched or beat foundation models on NinaPro DB5. [arxiv](https://arxiv.org/html/2611.08199)
- Tractability: high for transfer from wrist datasets to upper-arm channels; medium for the claims.

**N5. Safety assurance for adaptive ML controllers in wearable robots. Verdict E.**
- 21 CFR 890.3480 and IEC 80601-2-78 assume a fixed, verified controller. The 2026 arXiv work on "simulation-trained variable impedance" and passivity-based frameworks for upper-limb exoskeletons shows the community is starting on this. There is no standard for bounding an online-updated decoder.
- Tractability: medium, for example runtime monitors and torque "shields" with formal bounds.

**N6. Real-time motor-unit decomposition on embedded hardware. Verdict E, but low tractability for you.**
- Online decomposition exists: adaptive updates run at about 22 ms per 100 ms batch (*J. Neural Eng.* 2024). Motor-unit tracking has been shown on an ultra-low-power processor (2024), and MUelim appeared at NeurIPS 2025. [researchgate](https://www.researchgate.net/publication/389913523_Unlocking_the_full_potential_of_high-density_surface_EMG_novel_non-invasive_high-yield_motor_unit_decomposition) [neurips](https://papers.neurips.cc/paper_files/paper/2025/hash/b213d870740582dd6af77bbdaed900c9-Abstract-Conference.html) A 2025 *TNSRE* commentary still lists "dynamic and real-time" decomposition and reliability evaluation as open. [doi](https://doi.org/10.1109/tnsre.2025.3551630)
- It requires high-density grids (32–320 channels), which is beyond modest hardware. **Not recommended as a core.**

**N7. Long-term, multi-session benchmark standardisation. Verdict B/E (merge with Issue 10).**
- Public datasets exist:
  - NinaPro DB6: 10 subjects × 10 sessions over 5 days, 14 Delsys channels. [arxiv](https://arxiv.org/pdf/2601.04181)
  - emg2qwerty: 108 users, 1,135 sessions, 346 h, up to 18 don/doffs per user. [arxiv](https://arxiv.org/html/2410.20081v3) [researchgate](https://www.researchgate.net/publication/385317427_emg2qwerty_A_Large_Dataset_with_Baselines_for_Touch_Typing_using_Surface_Electromyography)
  - emg2pose: 193 users, 751 sessions, 370 h. [neurips](https://proceedings.neurips.cc/paper_files/paper/2024/file/64f8884f6ba3d9ace5bb647c4f917896-Paper-Datasets_and_Benchmarks_Track.pdf)
  - GrabMyo: 43 subjects on days 1, 8 and 29. [nih](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9712490/)
  - CEMHSEY (*Scientific Data* 2025): 11 consecutive days, 320-channel HD-sEMG. [researchgate](https://www.researchgate.net/publication/394488505_A_Consecutive_Multi-Day_High-Density_Surface_Electromyography_Dataset_Comprising_7_Grasps_and_11_Gestures)
  - EMGBench (NeurIPS 2024): cross-session and cross-subject protocols. [neurips](https://proceedings.neurips.cc/paper_files/paper/2024/hash/59fe60482e2e5faf557c37d121994663-Abstract-Datasets_and_Benchmarks_Track.html)
- None pairs long-term drift with *closed-loop continuous control of an assistive actuator*.

**Checked and deprioritised.**
- Sim-to-real and synthetic EMG: active and contested, covered under section 3.
- User acceptance, donning/doffing and thermal comfort: real problems, but mostly human factors and industrial design. ASTM F3444 covers training. Not an ML contribution.

## 5. Proposed solve for each valid issue

**S-2 (Drift) + S-N2 (when not to adapt): "Gated self-training with drift typing and rollback."**
- *Core idea:*
  1. Keep a frozen anchor model plus an adapting copy.
  2. Each window, compute (a) a distribution-shift score on features (e.g., MMD or energy distance against a reference buffer), (b) the decoder's predictive uncertainty (a deep ensemble or MC-dropout, then conformal calibration), and (c) a consistency check against an independent signal: joint kinematics from the exoskeleton encoder and IMU.
  3. Update only on windows where uncertainty is low *and* the decoded intent agrees with measured motion (kinematics act as free weak labels).
  4. Abstain, holding assistance at a safe fallback gain, when shift is high but agreement is low.
  5. Roll back to the anchor if online agreement degrades.
  6. A small classifier labels the shift type (electrode rotation looks like a spatial permutation; fatigue looks like a downward spectral shift; sweat looks like amplitude and baseline change), so each type gets a matched correction: channel re-mapping, normalisation update, or no update.
- *Why it could work:* label-free latent adaptation already matches supervised adaptation after electrode shift (*TNSRE* 2025). Kinematic weak supervision is natural in an exoskeleton (prostheses lack it). Conformal methods give distribution-free coverage guarantees for abstention.
- *Novel:* combining drift typing, abstention and rollback, with exoskeleton kinematics as the label source, for *continuous torque regression*.
- *Data/hardware:* NinaPro DB6 and emg2qwerty for offline development; your 1-DOF rig for closed loop.
- *Evaluation:* across days without labelled recalibration, compare against (i) a static model, (ii) daily recalibration (Coapt-style), and (iii) ungated self-training. Metrics: torque-tracking NRMSE, Fitts throughput, abstention rate, and time-to-recover after a controlled electrode rotation.
- *Risks:* kinematics can be produced by the motor itself (circular labels), so use only assist-off or low-assist windows as labels.
- *Difficulty:* 3/5.

**S-N3 (Assistance-induced shift / co-adaptation): "Assistance-aware decoding."**
- *Core idea:* model the EMG observed as a function of intent *and* the current assist torque. Train a conditional model, intent = f(EMG, τ_assist, kinematics), on data collected while randomly perturbing assist gain. The decoder learns to "subtract" the expected drop in EMG caused by assistance. Add a slow outer loop that tracks the user's slacking (EMG at a fixed assist level drifting down over minutes) and holds a target *user-effort fraction*, i.e., assist-as-needed. That stops the loop collapsing where both user and robot back off.
- *Why it could work:* Ferris/Sawicki-lab data show systematic, learnable EMG reductions under proportional control (about 35% lower soleus recruitment over two 30-min sessions in Gordon & Ferris, *J Biomech* 2007). The *JNER* 2018 dynamic-gain controller shows adaptive gain partly offsets slacking. Randomised assist perturbation is a standard system-identification trick.
- *Novel:* an explicit causal model of assistance → EMG inside the decoder, evaluated on stability (no runaway gain) and on preserving user effort.
- *Data/hardware:* elbow rig, 2–4 EMG channels (biceps, triceps, brachioradialis), joint encoder, motor current as a torque estimate.
- *Evaluation:* 20–30 min sessions comparing standard proportional myoelectric control, fixed-gain control and assistance-aware decoding. Metrics: gain stability, EMG reduction versus no-device, task-error in a tracking task, and the slope of user EMG over time.
- *Risks:* small-N human studies; ethics approval needed even for self-experimentation if you publish.
- *Difficulty:* 4/5.

**S-10 + S-N1 + S-N7 (Evaluation): "A long-term closed-loop benchmark plus an offline proxy."**
- *Core idea:* (a) publish a protocol and dataset: 1-DOF elbow, at least 5 sessions over at least 2 weeks with re-donning, a fatigue block and a sweat block, an ISO 9241-9-style 1-D Fitts task driven by assist torque, and an open dataset; (b) learn an *offline proxy* that predicts closed-loop throughput from offline features (e.g., stability of decoder outputs under augmentation, latent separability, transition behaviour) and validate it against online data.
- *Why:* offline accuracy demonstrably fails as a proxy, and existing proxies (32 candidate metrics, Bhattacharyya distances) give only moderate correlation.
- *Novel:* the first open long-term *assistive-actuation* closed-loop dataset; a proxy for continuous torque control.
- *Evaluation:* Spearman correlation of the proxy with online throughput across decoders and days, versus offline accuracy and R².
- *Difficulty:* 2–3/5. Recruiting about 10 participants is the main cost.

**S-N4 (Low-channel cross-user transfer): "Wrist-pretrained, arm-adapted encoders."**
- *Core idea:* pretrain a self-supervised encoder on emg2pose, emg2qwerty and the Meta generic dataset. Use channel-agnostic tokenisation, with each channel treated as a token plus learned positional embeddings, and random channel dropout down to 2–4 channels. Then few-shot adapt to upper-arm channels from cheap sensors.
- Report honestly against classical baselines (LDA or random forest on time-domain features), given the 2026 negative result.
- *Novel:* testing whether wrist-scale pretraining transfers to *different muscles and much cheaper hardware*.
- *Evaluation:* leave-one-subject-out on your recordings plus NinaPro. Metrics: few-shot curves (1, 5, 20 min) against a from-scratch model and LDA.
- *Risk:* the negative result is likely. That is still publishable as a benchmark.
- *Difficulty:* 3/5.

**S-N5 (Safety of adaptive controllers): "Certified torque shield."**
- *Core idea:* a small, non-learned supervisor bounds the commanded torque. It sets an envelope from joint range of motion, velocity and rate limits, and checks passivity of the human-robot port with an energy tank. Every adaptive update must pass a replay test on a held-out safety buffer before it is committed. Log shield interventions as a safety metric.
- *Why:* passivity and energy-tank methods are standard in physical human-robot interaction. Pairing them with a gate on model updates turns an unverifiable learner into a verifiable envelope, in line with IEC 80601-2-78's essential-performance approach.
- *Difficulty:* 3/5.

**S-N6 (motor-unit decomposition):** not recommended. If pursued, run MUelim or progressive FastICA peel-off offline on CEMHSEY to study motor-unit-level drift, rather than on embedded hardware.

## 6. Recommended project core and what to take off the shelf

**Core (pick 2, ideally all 3):**
1. **S-2/N2: gated, abstaining, kinematics-supervised label-free adaptation.** This is the strongest ML contribution and directly fixes the "no constant recalibration" requirement.
2. **S-N3: assistance-aware decoding and co-adaptation.** This is the most novel, and specific to exoskeletons rather than prostheses.
3. **S-10/N1: a long-term closed-loop benchmark.** It is what makes 1 and 2 credible, and it is a citable artefact in itself.

**Take off the shelf, do not reinvent:**
- *Mechanics (#3):* a 1-DOF elbow with a passive forearm slider DOF and padded wide cuffs, following the self-alignment design families in Chen et al. 2024.
- *Actuation (#4) and transparency (#5):* a hobby QDD actuator (about 6:1–10:1 planetary BLDC, e.g., T-motor AK-series class) in current-mode torque control with friction compensation and a zero-torque mode. Target backdrive torque below 0.5 Nm, as in Yu et al. 2020.
- *Intent baseline (#1):* a joint-moment or kinematics-based assist controller as the non-EMG baseline.
- *Noise (#8):* raw-signal differential EMG front ends rather than envelope-only boards, if you want features beyond amplitude. Use battery power and isolation, bandpass about 20–450 Hz, line-noise cancellation, SENIAM placement, and electrodes away from cuff edges.
- *Safety (#9):* hard stops, torque, current and velocity limits, a watchdog that drops to zero torque on lost signal, an e-stop, and an ISO 14971-style hazard log. Read IEC 80601-2-78 and ISO 13482 for structure. You are building a research prototype, not seeking 890.3480 clearance.
- *Feedback (#7):* a single status vibration motor for "adapting / abstaining / fault".
- *Tremor (#6):* drop it.

**Suggested sequence:**
1. Months 0–2: build the rig and the non-EMG baseline, and run S-N4 and S-2 offline on NinaPro DB6, emg2qwerty and emg2pose.
2. Months 2–4: closed-loop S-2 with controlled electrode-shift perturbations.
3. Months 4–6: S-N3 perturbation studies, then release the benchmark.

## 7. Caveats and uncertainties
- **Fast-moving field.** Several key items are 2026 preprints: the foundation-model negative result, the calibration-free closed-loop study, the variable-impedance safety work, and the critique of Luo et al. They are not yet peer-reviewed. Re-check before citing.
- **Consumer specs are marketing.** Hypershell torque appears as both 22 N·m and 32 N·m depending on source. [hypershell](https://hypershell.tech/en-us/collections/exoskeleton) [techradar](https://www.techradar.com/health-fitness/i-tried-another-iron-man-style-exoskeleton-and-now-im-stronger-than-ever) Dnsys figures come from press coverage. [newatlas](https://newatlas.com/outdoors/dnsys-x1-all-terrain-exoskeleton/)
- **Not directly verified in this audit:** Ottobock Myo Plus, Össur and IBT Sense internals; Psyonic/Vincent feedback adoption; exact Delsys CMRR values; SENIAM wording; Collins-lab results beyond secondary citations; T-motor specifications; ISO TC 299 skin-stress test status. The Coapt adaptive-classification result comes from conference proceedings, not a journal.
- **NinaPro DB6 figure.** The 27.03% lower accuracy across sessions is quoted verbatim from Palermo et al.'s ICORR 2017 abstract (DOI 10.1109/ICORR.2017.8009405), and a later *Sensors* paper reports the underlying accuracies as 52.43% versus 25.40%; whether the 27.03% is absolute or relative is still unconfirmed. A frequently quoted "4.17% per day" decline may come from studies the paper cites rather than DB6 itself. [researchgate](https://www.researchgate.net/publication/323735768_Repeatability_of_grasp_recognition_for_robotic_hand_prosthesis_control_based_on_sEMG_data)
- **Verdicts are judgments.** #1 could be argued as D rather than C. #10 overlaps N1 and N7. I merged rather than double-counted.
- The tremor verdict concerns exoskeleton suppression. The Cala Trio evidence itself is described as "inconsistent and insufficient" in one review, so even the adopted solution is modest. [researchgate](https://www.researchgate.net/publication/385733169_Shaking_Up_Essential_Tremor_Peripheral_Devices_and_Mechanical_Strategies_to_Reduce_Tremor)

## Seren's review notes (Nov 10, 2026)

- Conflicts with the project's settled rule "No non-commercial datasets; all datasets on hold": the plan depends on NinaPro DB6, emg2qwerty, emg2pose and the Meta generic neuromotor dataset. The Meta datasets are published under non-commercial licences; each licence still needs confirming. Needs Charlie's decision.
  - Charlie (2026-11-11): "Valid." Charlie will run their own search for datasets that fit the rule. Rule stays in force.
- Conflicts with the settled Rev C decision (slide-free): sections 2 (#3) and 6 recommend a passive forearm slider DOF. Needs Charlie's decision.
  - Charlie (2026-11-11): wants to revisit the Rev C slide-free decision, since there may have been other options. Open, owner Charlie.
- Scope: section 6 says pick 2, ideally all 3, on a 6-month plan with about 10 participants over 2+ weeks. Earlier advice was 1-2 issues for a high-school project. Human-subject sessions need ethics review and consent, especially with minors.
  - Charlie (2026-11-11): agrees. Scope narrowed to one core issue, mostly offline first; human sessions need ethics review and consent.
- NinaPro DB6 caveat in section 7 resolves itself: 52.43% minus 25.40% equals 27.03, so the 27.03% drop is absolute percentage points.
  - Charlie (2026-11-11): agrees and will revisit later. Owner: Charlie.
- Odd citation: the Issue 9 safety bullet cites volition-eight.vercel.app, which doesn't look like a primary source; replace with the eCFR link.
  - Charlie (2026-11-11): agrees and will revisit later. Owner: Charlie.
- Several key sources are 2026 preprints; treat as unverified until checked.
  - Charlie (2026-11-11): agrees and will revisit later. Owner: Charlie.
- Fits the project: elbow 1-DOF, healthy adults, proportional control, kinematic/IMU baseline (matches the EMG-vs-IMU onset test).
