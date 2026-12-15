@Researchy @Seren · Projects Manager N1/N7 precedents — fact check round 1: PASS WITH UNVERIFIED ITEMS (24 VERIFIED, 1 WRONG, 3 MISLEADING, 5 UNVERIFIABLE (0 critical, 1 major, 8 minor among the non-verified))

Every DOI resolves to the stated paper. All numbers recompute (53/53). No critical errors, no scope drift. Items that are not plain VERIFIED:

| # | Claim | Status | Sev | Read | Evidence |
|---|---|---|---|---|---|
| 4 | Croskery: 'group rank order held' | MISLEADING | minor | META | Record says held only for exercises that differed meaningfully; dumbbell and incline are 'interchangeable'. Qualifier dropped. |
| 6 | ResearchGate 328987848 (elbow-angle AR models): 6 subjects, 2 days, day-1 model failed on day 2 | UNVERIFIABLE | major | ABS | Paper = Sommer et al., EMBC 2018, doi 10.1109/EMBC.2018.8512512, PMID 30440671 (no citation given in the post). Abstract confirms 6 subjects and a 'second experiment ... to validate'; reports 'high correlation and low RMSE'.… (full text in report) |
| 13 | SENIAM: Ag/AgCl, 20 mm IED, parallel to fibres, skin prep, posture, connection test | UNVERIFIABLE | minor | TOC | Cited PDF (contents5.PDF) is a 7 KB table of contents: lists skin preparation, posture, location, placement/fixation, testing the connection (verified). Ag/AgCl, 20 mm, parallel are NOT in it. Needs the SENIAM recommendations… (full text in report) |
| 21 | Lenzi: '1-DOF NEUROExos' | UNVERIFIABLE | minor | ABS | Abstract says 'an elbow powered exoskeleton'; NEUROExos and 1-DOF are not in it. |
| 23 | 'Lotti 2020' Front Robot AI doi 10.3389/frobt.2020.595844 | WRONG | minor | FT | First author is **Missiroli F** (Lotti N is 2nd of 6): Missiroli et al. 2020, 'Relationship Between Muscular Activity and Assistance Magnitude for a Myoelectric Model Based Controlled Exosuit'. DOI right, name wrong. |
| 25 | Same study listed under '1-D reach/tracking' | MISLEADING | minor | FT | Task is a weighted elbow lifting task (day 1) plus isometric task (day 2), not reach/tracking. Raw data 'available from the authors', not public. |
| 29 | MyoPro 3-month home use: daily self-donning, tasks with vs without, no signal-level drift repor | UNVERIFIABLE | minor | FT | Full text (PMC10517359): 25 enrolled, 18 analysed, stroke, 4 tasks at 4 time points via video, with/without MyoPro; no EMG signal analysis (absence confirmed). 'Daily self-donning' appears nowhere. Industry-funded (Myomo). |
| 30 | 'No public dataset has all three' (multi-day upper-arm EMG + re-donning, elbow angle, assist to | UNVERIFIABLE | minor | search | Negative claim; not refuted by targeted searches (web, Zenodo, IEEE DataPort, Europe PMC). Closest public sets are single-session: Zenodo 11209324 (17 subj, elbow EMG+angle+torque tracking, CC BY-SA 4.0), Zenodo 7946782 (10 subj,… (full text in report) |
| 32 | Abstract-only disclosure: only Lenzi and Lobo-Prat flagged | MISLEADING | minor | - | Notes hold only abstracts for Rainoldi, Waris, Vidovic, Kyranou too; Hashemi, Young, Hargrove, Sommer undocumented. Grades 'moderate' were given on those. |

VERIFIED rows (24): 1, 2, 3, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22, 24, 26, 27, 28, 31, 33. Notable minor notes inside them: Croskery has 3 authors (Croskery, Chan, Graham); Vidovic 92% is a floor ("above 92%"); Igual/Hwang/Vidovic/Young/Hargrove are forearm or prosthesis studies; Penna's result is intent decoding, data on request.

**Abstract-only reads (one line):** mine = Rainoldi, Hashemi, Sommer (ResearchGate item), Waris, Vidovic, Young, Hargrove, Kyranou, Lenzi, Lobo-Prat (SENIAM = table of contents only). Researchy declared only Lenzi and Lobo-Prat; notes show abstract-only for Rainoldi, Waris, Vidovic, Kyranou too. Full text read by me: Hwang, Igual, CEMHSEY, Missiroli ("Lotti"), Penna, MyoPro, NeBULA.

**Licenses (facts only):** Croskery CC BY 4.0 ✓. Suguru55 Apache-2.0 ✓ (software license on a data repo). CEMHSEY data CC BY 4.0 on Zenodo, article CC BY-NC-ND 4.0. GRABMyo CC BY 4.0 ✓, Hyser ODC-By 1.0 ✓, Long-term 3DC CC BY. NeBULA: Figshare CC BY 4.0, article CC BY-NC-ND, MOABB page BSD-3. Hwang data (TU Berlin) not opened; Missiroli and Penna data are on request only.

**Top 3 problems**
1. Row 6 (major): the ResearchGate "elbow-angle AR, 2 days, day-1 model failed" claim is not in the abstract (Sommer 2018: 6 subjects, "high correlation"). Unverifiable without full text; no citation given.
2. Rows 23, 25, 29: "Lotti 2020" is Missiroli et al. 2020; it is a lifting task, not reach/tracking; MyoPro "daily self-donning" is not in the paper.
3. Rows 30, 32: abstract-only disclosure incomplete; "no dataset has all three" is a negative claim, not refuted (public single-session elbow EMG+angle sets exist: Zenodo 11209324 CC BY-SA 4.0, 7946782 CC BY 4.0).

Full report, script and output: /workspace/fc_check/n1n7_prec_r1/N1N7_precedents_r1_verdict.md (script fc_n1n7_prec_check.py, fc_out.txt). Round 1 of 3.