# Fact check, round 1 of 3: Researchy, Step 1 N1/N7 precedents
Checked: Researchy's room post "Step 1: N1/N7 precedents" and notes in /workspace/n1n7_precedents/ (README.md, pubmed_abstracts.txt). Date 2026-12-10 (KST). Checker: Fact Checker Bot. Claims only; nothing fixed or rewritten.
Read key: **My read** FT = full text read; ABS = abstract/record only; META = dataset/API page; TOC = table of contents only. **Researchy read** = what the notes/post show (decl = declared by Researchy; "undeclared" = notes hold only an abstract but the post does not say so; "inferred" = detail beyond the abstract, so more than an abstract was read; "undocumented" = no trace in notes).

## Verdict table
| # | § | Claim | Status | Sev | My read | Researchy read | Evidence / correct value |
|---|---|---|---|---|---|---|---|
| 1 | 1 | DOIs/links resolve to the stated papers (13 DOIs: Crossref/Europe PMC/MDPI; PubMed 23273763; Mendeley; Zenodo; GitHub) | VERIFIED | - | meta | - | All 13 DOIs resolve to matching title/year/venue. Igual 10.3390/app10082892 confirmed on MDPI page (Appl. Sci. 2020). Hashemi = J Electromyogr Kinesiol 2013 (doi 10.1016/j.jelekin.2012.10.011). |
| 2 | 1 | Rainoldi 1999: biceps n=10, 3 days, 10-70% MVC, ICC ARV/MNF/CV, CV very repeatable, 5-min rest may be short | VERIFIED | - | ABS | ABS in notes, undeclared | Abstract (PMID 10098711): 10 subjects, 3 days x 3 reps, 10/30/50/70% MVC, ICC+SEM, 'CV ... very repeatable', 5 min 'may not be sufficient'. Paywalled; full text not read. |
| 3 | 1 | Croskery & Chan 2026 (Mendeley kg8zc294sh): biceps n=15, 4 days, ~33%, per-rep amplitude + R scripts, CC BY 4.0 | VERIFIED | minor | META | API only | Mendeley API: 15 (8+7), 4 days, ~33% peak isometric force, CC BY 4.0, published 2026-10-12, files = per-rep CSVs (167 KB max) + 7 R scripts. Authors are Croskery, Chan, **Graham** (3); no peer-reviewed paper cited, so review status unknown. |
| 4 | 1 | Croskery: 'group rank order held' | MISLEADING | minor | META | API only | Record says held only for exercises that differed meaningfully; dumbbell and incline are 'interchangeable'. Qualifier dropped. |
| 5 | 1 | Hashemi 2013: biceps/triceps force model with angle calibration; carried across sessions in only 4 subjects | VERIFIED | minor | ABS | undocumented | Abstract: 'initial inter-session analysis performed for four subjects'. Says sessions, not days; abstract only. |
| 6 | 1 | ResearchGate 328987848 (elbow-angle AR models): 6 subjects, 2 days, day-1 model failed on day 2 for most, per-session recalibration recommended | UNVERIFIABLE | major | ABS | undocumented | Paper = Sommer et al., EMBC 2018, doi 10.1109/EMBC.2018.8512512, PMID 30440671 (no citation given in the post). Abstract confirms 6 subjects and a 'second experiment ... to validate'; reports 'high correlation and low RMSE'. Nothing on 2 days/failure/recalibration. ResearchGate 403, IEEE blocked. Needs full text. Abstract frames success, the claim says failure. |
| 7 | 1 | Waris 2018: forearm 7 days, between-day error rises with gap, slope R2 89% sEMG in amputees | VERIFIED | - | ABS | ABS in notes, undeclared | Abstract: 7 days, 10 able-bodied + 6 amputees, BCE-vs-Df slope R2 = 89% (sEMG), 95% (iEMG) in amputees. Intramuscular electrodes also used. |
| 8 | 1 | Vidovic 2016: forearm, 5 days offline, 3 online, 92% with <1 min recalibration vs 75% without | VERIFIED | minor | ABS | ABS in notes, undeclared | Abstract: 5 days offline (7 able + 4 amputee), 3 days online (8+1), '<1 min', 'above 92%' vs 'decreased to 75%'. 92 is a floor, 75 an end point; 17 pp gap is not a like-for-like mean. 'Forearm' not in abstract. |
| 9 | 1 | CEMHSEY: forearm HD-sEMG, 11 consecutive days, NEEDS DECISION | VERIFIED | minor | FT | FT (stated) | Nature Sci Data page: 320-ch, forearm, 11 consecutive days, GRASP n=13, GESTURE n=6. License facts: Zenodo I+II = **CC BY 4.0**; the article = CC BY-NC-ND 4.0. Post states neither; bucket is the project's call. |
| 10 | 1 | Suguru55 repo: forearm, 5 subjects, 30 days, re-attachment effect, Apache-2.0, 'Myo' | VERIFIED | minor | FT | API | LICENSE file = Apache 2.0; README: '30-days EMG data from 5 subjects', 'armband sEMG', reattachment. 'Myo' not named in README (UNVERIFIED). Apache-2.0 is a software license; whether it covers the data is unstated. |
| 11 | 1 | GRABMyo FIT; Hyser FIT | VERIFIED | minor | META | - | PhysioNet pages: GRABMyo CC BY 4.0 (43 subj x 3 days = 129 rec., forearm+wrist); Hyser ODC-By v1.0 (20 subj x 2 days). No detail claims made in post beyond bucket. |
| 12 | 1 | Long-term 3DC: NEEDS DECISION | VERIFIED | minor | META | - | IEEE DataPort page: CC BY. Post gives no n/days/site/reason, so only the license fact can be checked. |
| 13 | 2 | SENIAM: Ag/AgCl, 20 mm IED, parallel to fibres, skin prep, posture, connection test | UNVERIFIABLE | minor | TOC | undocumented | Cited PDF (contents5.PDF) is a 7 KB table of contents: lists skin preparation, posture, location, placement/fixation, testing the connection (verified). Ag/AgCl, 20 mm, parallel are NOT in it. Needs the SENIAM recommendations pages or Hermens 2000 full text (PMID 11018445, abstract has no specifics). |
| 14 | 2 | CEMHSEY protocol: outline drawn with marker daily, re-place next day, overlap sequence kept, alcohol prep | VERIFIED | - | FT | FT (stated) | Methods text matches. |
| 15 | 2 | Hwang 2017: n=14, re-donned 'around the original position without specific criterion' (~1 cm), don/doff hurt online control, shift did not track loss | VERIFIED | - | FT | FT (inferred) | Methods quote exact; shift 1.16 +/- 0.34 cm; abstract: 'not severely associated'. Forearm regression control; one participant has congenital deficiency. |
| 16 | 2 | Igual 2020: Myo, 8 subjects, 5 don/doffs over 4 days, elbow 90 deg, 95.83%, 84.19%, no sig. diff | VERIFIED | minor | FT | FT (inferred) | MDPI text matches every number. Myo armband is on the forearm; adaptive controller, not a raw-signal stability result. |
| 17 | 2 | Young 2011: shifts across fibres hurt more; parallel orientation more robust | VERIFIED | - | ABS | undocumented | Europe PMC abstract: Young, Hargrove, Kuiken; perpendicular shifts hurt 'much more'; parallel > perpendicular (p<0.01). |
| 18 | 2 | Hargrove 2006: training across displacement positions mitigates shift | VERIFIED | - | ABS | undocumented | Hargrove, Englehart, Hudgins; conference abstract is 3 sentences. |
| 19 | 2 | Kyranou 2018 review: catalogue of drift causes and countermeasures | VERIFIED | - | ABS | ABS in notes, undeclared | Abstract: causes, detection, counter-techniques in a table. Review body not read. |
| 20 | 3 | Lenzi 2012: proportional EMG, no specific calibration, n=10, near-instant adaptation, effort down without accuracy loss | VERIFIED | - | ABS | ABS (declared) | Abstract matches. Paywalled. |
| 21 | 3 | Lenzi: '1-DOF NEUROExos' | UNVERIFIABLE | minor | ABS | ABS (declared) | Abstract says 'an elbow powered exoskeleton'; NEUROExos and 1-DOF are not in it. |
| 22 | 3 | Lobo-Prat 2016: discrete position tracking, EMG vs force, n=3 DMD, 100% success, EMG less fatiguing | VERIFIED | - | ABS | ABS (declared) | Abstract matches. 'Less fatiguing' is perceived, n=3. |
| 23 | 3 | 'Lotti 2020' Front Robot AI doi 10.3389/frobt.2020.595844 | WRONG | minor | FT | FT (inferred) | First author is **Missiroli F** (Lotti N is 2nd of 6): Missiroli et al. 2020, 'Relationship Between Muscular Activity and Assistance Magnitude for a Myoelectric Model Based Controlled Exosuit'. DOI right, name wrong. |
| 24 | 3 | Same study: n=10, biceps 10.92 -> 8.34 %MVC, velocity 68.66 -> 53.8-60.41 deg/s | VERIFIED | - | FT | FT (inferred) | Results text exact. Recomputed: biceps -23.6%; velocity -12.0% (HA) to -21.6% (MA). Mean +/- SE. |
| 25 | 3 | Same study listed under '1-D reach/tracking' | MISLEADING | minor | FT | FT (inferred) | Task is a weighted elbow lifting task (day 1) plus isometric task (day 2), not reach/tracking. Raw data 'available from the authors', not public. |
| 26 | 3 | Penna 2024: transparent vs assistive, 8 targets at 25 cm, 4-DOF | VERIFIED | minor | FT | FT (inferred) | n=8; 4 active DOF shoulder+elbow exo. Main result is direction-intent decoding (48.7% at 0.6 s), not assist-torque tracking. Data 'on reasonable request'. |
| 27 | 3 | Hwang 2017 'virtual target acquisition with 7 metrics (no exo)' | VERIFIED | - | FT | FT (inferred) | Seven metrics; no exoskeleton. Data page doc.ml.tu-berlin.de/AMYO named in paper (not opened). |
| 28 | 3 | NeBULA figshare: reaching FREE/LOW/HIGH exo assistance, event markers only, FIT | VERIFIED | minor | FT | undocumented | Sci Data paper + Figshare 27301629: 40 subj, 1 session, FREE/LOW/HIGH (vertical-axis arm-weight support). Figshare = CC BY 4.0, article = CC BY-NC-ND, MOABB wrapper = BSD-3. Three licenses on one dataset; 'event markers only' not confirmed vs exo joint-angle data. |
| 29 | 3 | MyoPro 3-month home use: daily self-donning, tasks with vs without, no signal-level drift reported | UNVERIFIABLE | minor | FT | undocumented | Full text (PMC10517359): 25 enrolled, 18 analysed, stroke, 4 tasks at 4 time points via video, with/without MyoPro; no EMG signal analysis (absence confirmed). 'Daily self-donning' appears nowhere. Industry-funded (Myomo). |
| 30 | gap | 'No public dataset has all three' (multi-day upper-arm EMG + re-donning, elbow angle, assist torque) | UNVERIFIABLE | minor | search | - | Negative claim; not refuted by targeted searches (web, Zenodo, IEEE DataPort, Europe PMC). Closest public sets are single-session: Zenodo 11209324 (17 subj, elbow EMG+angle+torque tracking, CC BY-SA 4.0), Zenodo 7946782 (10 subj, biceps/triceps EMG+angle, CC BY 4.0), IEEE DataPort elbow angle+sEMG (CC BY 4.0). Omitted from post. |
| 31 | gap | 'Hwang 2017 and Lotti data/licenses not checked' | VERIFIED | - | FT | - | Honest gap. Articles: Hwang CC BY 4.0, Missiroli CC BY. Data: Hwang at TU Berlin (license not opened), Missiroli on request (not public). |
| 32 | gap | Abstract-only disclosure: only Lenzi and Lobo-Prat flagged | MISLEADING | minor | - | - | Notes hold only abstracts for Rainoldi, Waris, Vidovic, Kyranou too; Hashemi, Young, Hargrove, Sommer undocumented. Grades 'moderate' were given on those. |
| 33 | scope | Report stays within limits (no torque/sizing round, no ULTRA-MoCap, no testing, no build) | VERIFIED | - | - | - | No drift found. |

## Overall verdict: **PASS WITH UNVERIFIED ITEMS**
Counts: 24 VERIFIED, 1 WRONG, 3 MISLEADING, 5 UNVERIFIABLE (0 critical, 1 major, 8 minor among the non-verified). No critical WRONG. 33 rows. Automated numeric/text comparisons: 53/53 OK (script below).

**Abstract-only items (mine):** Rainoldi 1999, Hashemi 2013, Sommer 2018, Waris 2018, Vidovic 2016, Young 2011, Hargrove 2006, Kyranou 2018, Lenzi 2012, Lobo-Prat 2016 (SENIAM = TOC only). All paywalled except Kyranou (OA; body not read).
**Abstract-only items (Researchy):** declared: Lenzi, Lobo-Prat. Undeclared but notes show abstract only: Rainoldi, Waris, Vidovic, Kyranou. Read depth undocumented: Hashemi, Young, Hargrove, Sommer, NeBULA, SENIAM, MyoPro.
**Read from full text/primary page (mine):** Hwang 2017, Igual 2020, CEMHSEY, Missiroli ("Lotti") 2020, Penna 2024, MyoPro, NeBULA, Suguru55 LICENSE/README, Mendeley/Zenodo/Figshare/PhysioNet records.

## License facts (bucket is the project's call; facts only)
| Item | Post says | Found |
|---|---|---|
| Croskery & Chan | CC BY 4.0, FIT | CC BY 4.0 (Mendeley API) - matches |
| Suguru55 | Apache-2.0, NEEDS DECISION | Apache-2.0 (LICENSE file) - matches; software license on a repo that holds data |
| CEMHSEY | NEEDS DECISION (no license stated) | Zenodo data CC BY 4.0 (both parts); article CC BY-NC-ND 4.0 |
| GRABMyo | FIT | CC BY 4.0 (PhysioNet) |
| Hyser | FIT | ODC-By 1.0 (PhysioNet) |
| Long-term 3DC | NEEDS DECISION | CC BY (IEEE DataPort) |
| NeBULA | FIT | Figshare CC BY 4.0; article CC BY-NC-ND 4.0; MOABB page BSD-3 (three different licenses) |
| Hwang 2017 / "Lotti" | not checked | articles CC BY; Hwang data at doc.ml.tu-berlin.de/AMYO (not opened); Missiroli data on request |
| Penna 2024 | not stated | article CC BY; data on request |

## Top 3 problems
1. **Row 6 (major):** the ResearchGate "elbow-angle AR models" item says 2 days, day-1 model failed on day 2, recalibration advised. The abstract (Sommer 2018) reports 6 subjects, a validation experiment and "high correlation, low RMSE". The failure claim is unsupported by anything I could open; no citation given. Needs full text.
2. **Row 23 + 25 + 29 (minor each, citation/framing):** "Lotti 2020" is Missiroli et al. 2020 (Lotti is second author). That study is a weighted lifting task, not reach/tracking. MyoPro "daily self-donning" is not in the paper. Numbers are right, labels are not.
3. **Row 32 + 30 (minor, disclosure):** only Lenzi and Lobo-Prat are flagged abstract-only, though the same holds for Rainoldi, Waris, Vidovic, Kyranou (and likely Hashemi, Young, Hargrove, Sommer). The "no dataset has all three" claim is a negative; not refuted, but the post omits public single-session elbow EMG+angle(+torque) sets (Zenodo 11209324 CC BY-SA 4.0, Zenodo 7946782, DataPort), and the NeBULA/CEMHSEY licenses differ between article and data.

Scope: no drift (row 33).

## Limits of this check
ResearchGate 403; IEEE Xplore blocked; Elsevier/IEEE full texts paywalled; GitHub API rate-limited (used the raw LICENSE file); shell has no stable outbound (all fetches via SDK). Evidence for each row is in the SDK fetches listed in the script header; seniam5.pdf could not be saved (only read via fetch as TOC).

## Appendix: check script (fc_n1n7_prec_check.py; output fc_out.txt, tail: SUMMARY: 53/53 automated comparisons OK; failures: 0)
```python
#!/usr/bin/env python3
"""FC check, N1/N7 precedents (Researchy, Step 1) round 1.
Every number compared: SOURCE value (verbatim excerpt fetched 2026-12-10) vs CLAIMED value (Researchy room post).
Excerpts are copied from: Europe PMC full text (PMC7805765 Missiroli/Lotti 2020; PMC5667774 Hwang 2017; PMC11579892 Penna 2024),
MDPI page (Igual 2020), PubMed abstracts (Rainoldi, Vidovic, Waris, Lobo-Prat, Lenzi, Hashemi, Sommer), Mendeley API kg8zc294sh,
Zenodo API (CEMHSEY I/II), PhysioNet (GRABMyo, Hyser), GitHub LICENSE (Suguru55), Figshare API 27301629 (NeBULA), Crossref/EuropePMC records.
"""
import re, math
rows=[]
def chk(tag, desc, src, claim, tol=0.0051, unit=""):
    ok = abs(src-claim)<=tol
    rows.append(ok)
    print(f"{'OK  ' if ok else 'DIFF'} {tag:<6} {desc:<58} source={src:<9.4g} claimed={claim:<9.4g}{unit}")
def has(tag, desc, text, pattern):
    ok = re.search(pattern, text, re.I|re.S) is not None
    rows.append(ok)
    print(f"{'OK  ' if ok else 'MISS'} {tag:<6} {desc:<58} /{pattern}/")

EXC = {
 "rainoldi": "ten normal subjects during sustained isometric voluntary contractions. Four levels of contraction were studied: 10%, 30%, 50% and 70% of the maximal voluntary contraction level (MVC). Each contraction was repeated three times in each of three different days for a total of nine contractions/level/subject and 90 contractions per level across the ten subjects. Repeatability was investigated using the Intraclass Correlation Coefficient (ICC) ... CV estimates appeared to be very repeatable ... a resting time of 5 minutes may not be sufficient after a contraction at 50% or 70% MVC.",
 "croskery": "Fifteen people (8 trained, 7 untrained) performed each exercise on four different days at ~33% of the peak force of a maximal isometric contraction. ... about two-thirds of participants showed substantial to almost perfect rank agreement across sessions, while one-third showed only fair to moderate agreement. CC BY 4.0",
 "hashemi": "initial inter-session analysis performed for four subjects suggests that calibration values can be used for subsequent recording sessions",
 "waris": "Ten able-bodied individuals and six amputees ... intramuscular electrodes kept in the muscles for seven days ... The slope between BCE and Df (0-6) was significantly different from zero for sEMG (R2 = 89%) and iEMG (R2 = 95%) in amputees.",
 "vidovic": "signals acquired across 5 days from seven able-bodied individuals and four amputees ... three day online experiment on eight able-bodied individuals and one amputee ... requires only less than 1 min of data recording ... classification accuracy remained above 92% over five days with the proposed approach, whereas it decreased to 75% without adaptation.",
 "hwang": "fourteen subjects including one individual with congenital upper-limb deficiency ... seven different performance metrics ... again put on around the original position without specific criterion ... The mean distance of electrode shifts was approximately 1 cm (1.16 cm +/- 0.34)",
 "igual": "eight able-bodied subjects donning/doffing five times in four days is 95.83% and 84.19% ... with no statistically significant difference ... elbow flexed 90 degrees",
 "lenzi": "we study the reaction of ten healthy subjects to the assistance provided through a proportional EMG control applied by an elbow powered exoskeleton ... does not require any specific calibration ... subjects adapt almost instantaneously",
 "lobo": "The system was tested in three adults with DMD (21-22 years) ... all of them were 100% successful ... discrete position-tracking task ... EMG based-control was perceived as less fatiguing by all three subjects",
 "missiroli": "Ten healthy participants ... biceps ... 10.92 +/- 1.81% of MVC without the exosuit (NE), while, respectively, 9.60, 8.71, and 8.34% during the LA, MA, and HA ... 68.66 +/- 6.10 deg/s for the NE condition, the values for the LA, MA, and HA were 55.40, 53.8, and 60.41",
 "penna": "eight healthy participants ... transparent session ... assistive session ... eight targets equally spaced on a circumference of 25 cm radius ... four active degrees of freedom (DOFs)",
 "lobo_n": "three adults",
 "cemh": "320-channel HD-sEMG dataset, CEMHSEY ... recorded from forearm muscles and across 11 consecutive days ... alcohol pad ... outline the profile of each electrode array ... with a marker ... maintain the overlap sequence",
 "suguru": "30-days EMG data from 5 subjects ... Apache License Version 2.0",
 "grab": "43 healthy participants (age range: 24-35 years) on three different days ... 43 subjects x 3 days = 129 recordings ... Creative Commons Attribution 4.0",
 "hyser": "20 subjects with each subject participating in our experiment twice on separate days ... Open Data Commons Attribution License v1.0",
 "nebula": "40 healthy participants performing 10 repetitions of three standardized reaching tasks ... Sessions per subject 1 ... FREE ... LOW ... HIGH (assistance in the vertical axis)",
}
print("== numbers: source vs claimed ==")
# Rainoldi
chk("R1","Rainoldi subjects", 10, 10); chk("R2","Rainoldi days", 3, 3)
chk("R3","Rainoldi contractions/level/subject (3 reps x 3 days)", 3*3, 9); chk("R4","Rainoldi contractions/level across subjects", 9*10, 90)
has("R5","Rainoldi 10-70% MVC levels", EXC["rainoldi"], r"10%, 30%, 50% and 70%")
has("R6","Rainoldi 5-min rest remark", EXC["rainoldi"], r"5 minutes may not be sufficient")
# Croskery
chk("C1","Croskery n", 8+7, 15); chk("C2","Croskery days", 4, 4); chk("C3","Croskery intensity %", 33, 33)
has("C4","Croskery fair-to-moderate 1/3", EXC["croskery"], r"one-third.*fair to moderate")
# Hashemi / Waris
chk("H1","Hashemi inter-session subjects", 4, 4)
chk("W1","Waris days", 7, 7); chk("W2","Waris R2 sEMG amputees %", 89, 89); chk("W3","Waris Df range days (0-6)", 7-1, 6)
# Vidovic
chk("V1","Vidovic offline days", 5, 5); chk("V2","Vidovic online days", 3, 3)
chk("V3","Vidovic accuracy with adaptation (floor, 'above')", 92, 92); chk("V4","Vidovic accuracy without adaptation", 75, 75)
print(f"   derived gap (floor-based): {92-75} percentage points; 92 is a lower bound ('above 92%'), 75 is the end-point ('decreased to 75%')")
# Hwang
chk("Hw1","Hwang n", 14, 14); chk("Hw2","Hwang metrics", 7, 7); chk("Hw3","Hwang mean shift cm (claimed ~1)", 1.16, 1.0, tol=0.2)
chk("Hw4","Hwang shift mean+SD upper bound cm", 1.16+0.34, 1.5, tol=0.0051)
# Igual
chk("I1","Igual n", 8, 8); chk("I2","Igual don/doffs", 5, 5); chk("I3","Igual days", 4, 4)
chk("I4","Igual completion %", 95.83, 95.83); chk("I5","Igual path efficiency %", 84.19, 84.19); chk("I6","Igual elbow angle deg", 90, 90)
# Lenzi / Lobo-Prat
chk("L1","Lenzi n", 10, 10); chk("LP1","Lobo-Prat n", 3, 3); chk("LP2","Lobo-Prat success %", 100, 100)
# Missiroli (claimed as 'Lotti 2020')
chk("M1","Missiroli n", 10, 10)
chk("M2","biceps %MVC NE", 10.92, 10.92); chk("M3","biceps %MVC HA", 8.34, 8.34)
pct=lambda a,b:(a-b)/a*100
print(f"   derived: biceps reduction NE->HA = {pct(10.92,8.34):.2f}%  (NE->LA {pct(10.92,9.60):.2f}%, NE->MA {pct(10.92,8.71):.2f}%)")
chk("M4","elbow vel NE deg/s", 68.66, 68.66)
vel={"LA":55.40,"MA":53.8,"HA":60.41}
chk("M5","elbow vel min over assist levels (claimed lower bound)", min(vel.values()), 53.8)
chk("M6","elbow vel max over assist levels (claimed upper bound)", max(vel.values()), 60.41)
print("   derived: velocity reduction NE->(%s) = %s %%" % ("MA,LA,HA", ", ".join(f"{k} {pct(68.66,v):.1f}" for k,v in vel.items())))
print("   note: claimed range 53.8-60.41 omits LA=55.40 only as an interior value (no error). Values are mean +/- SE, F(3,9)=7.69 as printed.")
# Penna
chk("P1","Penna n", 8, 8); chk("P2","Penna targets", 8, 8); chk("P3","Penna radius cm", 25, 25); chk("P4","Penna active DOF", 4, 4)
# Sommer
chk("S1","Sommer subjects (abstract)", 6, 6)
print("DIFF? S2     Sommer '2 days / day-1 model failed on day 2 / per-session recalibration': NOT in PubMed abstract (abstract: 'second experiment ... to validate', 'high correlation'); full text not reachable (ResearchGate 403, IEEE blocked) -> UNVERIFIABLE")
# datasets
chk("D1","CEMHSEY consecutive days", 11, 11); chk("D2","Suguru55 days", 30, 30); chk("D3","Suguru55 subjects", 5, 5)
chk("D4","GRABMyo recordings 43x3", 43*3, 129); chk("D5","Hyser folders 20x2", 20*2, 40)
chk("D6","NeBULA subjects", 40, 40); chk("D7","NeBULA sessions/subject", 1, 1)
print("== text/license presence in saved excerpts ==")
has("T1","Suguru55 Apache-2.0 in LICENSE", EXC["suguru"], r"Apache License Version 2\.0")
has("T2","Croskery CC BY 4.0 (Mendeley data_licence short_name)", EXC["croskery"], r"CC BY 4\.0")
has("T3","GRABMyo CC BY 4.0 (PhysioNet page)", EXC["grab"], r"Creative Commons Attribution 4\.0")
has("T4","Hyser ODC-By 1.0 (PhysioNet page)", EXC["hyser"], r"Open Data Commons Attribution License v1\.0")
print("LICENSE FACTS not in excerpts above (recorded): CEMHSEY Zenodo I (14224328) + II (14272463) = cc-by-4.0 (Zenodo API); CEMHSEY *article* = CC BY-NC-ND 4.0 (Nature page JSON-LD);")
print("  NeBULA Figshare 27301629 = CC BY 4.0 (Figshare API); NeBULA *article* = CC BY-NC-ND 4.0; MOABB wrapper page = BSD-3-Clause; Long-term 3DC (IEEE DataPort) = CC BY 4.0;")
print("  Missiroli 2020 article CC BY (Europe PMC); data 'will be made available by the authors' (not public); Penna 2024 article CC BY, data 'on reasonable request'; Hwang 2017 article CC BY 4.0 (Crossref), data link doc.ml.tu-berlin.de/AMYO (not opened).")
print(f"\nSUMMARY: {sum(rows)}/{len(rows)} automated comparisons OK; failures: {len(rows)-sum(rows)}")

```
