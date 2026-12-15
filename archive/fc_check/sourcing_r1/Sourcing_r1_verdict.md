# Fact check: Researchy sourcing report (5 constraints) - round 1 of 3
Checker: Fact Checker Bot. Scope: original post, item-5 tail, addendum (incl. Choi correction). Check only; no fixes, no repo/Notion/room action.

## Verdict table
| # | sec | claim | status | sev | evidence | correct value |
|---|---|---|---|---|---|---|
| 1 | 1 | Woods 2015 (10.3389/fnhum.2015.00131): n=1469, 18-65 y, visual simple RT 231 ms, 213 ms hardware-corrected, +0.55 ms/yr | VERIFIED | - | DOI resolves to Woods, Wyma, Yund et al.; PMC4374455 abstract + Table 1 (SD 27 ms between subjects) | - |
| 2 | 1 | Shemmell 2009 (10.1523/jneurosci.0892-09.2009): biceps stretch reflex 22+-2 ms short, 62+-8 ms long latency | VERIFIED | minor | PMC2791059 Results: 'short-latency 22 +- 2 ms (mean +- SD) ... long-latency 62 +- 8 ms'; n=8 per experiment, stretch at 5% MVC (n not in claim) | - |
| 3 | 1 | PMC2932821 (Shemmell, Krutky, Perreault 2010): fastest voluntary biceps reaction 90-100 ms, citing Hammond 1956 | VERIFIED | minor | PMC2932821 intro: 'begin 90-100 ms following an auditory or proprioceptive go signal (Hammond 1956)'. Secondary citation of a 1956 value | - |
| 4 | 1 | Crago, Houk, Hasan 1976: 70-320 ms latent period; 10-50 ms longer if direction unknown; 23 subjects; +-5% MVC steps | VERIFIED | minor | DOI 10.1152/jn.1976.39.5.925 = PubMed 978238 (same paper). Abstract: 23 subjects, 10% MVC base, steps to 15%/5%, 'latent period 70 to 320 ms', 'longer (10-50 ms)'. Latency is of instruction-dependent triggered reactions measured from force/acceleration, not an EMG onset | - |
| 5 | 1 | Choi 2024 (PMC10875692) CORRECTION: assist applied, not removed; triceps EMG constant until 200 ms after assist began; n=10 males | VERIFIED | minor | Abstract: 'EMG amplitudes in the TB muscle were relatively constant until 200 ms after power assistance'; 10 male right-handed participants. Paper's own term 'torque release' = the participant's isometric torque released as the dynamometer lever arm starts rotating, so the correction is right but the paper itself uses 'release' | - |
| 6 | 1 | Hugon et al 1982: biceps EMG drop 50-80 ms after passive unloading, 0.5 or 1.0 kg | VERIFIED | - | Primary found: Hugon, Massion, Wiesendanger, Pflugers Arch 393:292-296, doi 10.1007/BF00581412, PubMed 7122204. Abstract: loads 0.5/1.0 kg; 'Passive unloading ... biceps EMG reduction starting 50-80 ms after weight lift'. Subject count not in abstract (not claimed) | - |
| 7 | 1 | Hugon: 'self-unloaded 0-30 ms earlier' | MISLEADING | minor | Abstract: with active unloading the biceps EMG reduction 'slightly preceded the onset of unloading (0-30 ms)'. It precedes the load release by 0-30 ms; it is not 0-30 ms earlier than the 50-80 ms passive latency | Biceps EMG drop starts 0-30 ms BEFORE the self-triggered unloading (anticipatory), vs 50-80 ms AFTER passive unloading |
| 8 | 1 | Hugon citation 'PubMed 4054275' | WRONG | minor | PubMed 4054275 = Dufosse, Hugon, Massion 1985 Exp Brain Res (follow-up, 1 kg, adds predictable/key-press unloading). Researchy flagged it 'follow-up, not re-opened'; the quoted numbers do match the 1982 primary, not the follow-up | Hugon 1982 = PubMed 7122204 / doi 10.1007/BF00581412 |
| 9 | 1 | Koike & Yamada (10.1016/j.neulet.2006.10.058): n=5; biceps onset 59+-34 (unanticipated) / 49+-31 (anticipated) ms; triceps 94+-44 / 70+-42 ms | MISLEADING | minor | Numbers match the OA manuscript (Hokkaido repo PDF): Bb UAN 0.059+-0.034 s, AN 0.049+-0.031; Tb UAN 0.094+-0.044, AN 0.070+-0.042. But the source contradicts itself on n: manuscript abstract 'five subjects'; Methods and PubMed abstract 'Eleven male subjects'. SDs appear to pool trials (60 data points per subject), not subjects. Published Neurosci Lett Jan 2007 (online Dec 2006) | n=5 (abstract) vs n=11 (Methods): source inconsistent; state both |
| 10 | 1 | Lotti et al: electromechanical delay 55.5 ms (lit. value); 60.7 and 147.9 ms are controller computation delays | VERIFIED | - | src/lotti.txt: EMD '55.5 ms according to the literature [39]' (physiological range 30-100 ms); myoprocessor 60.71+-6.46 ms, dynamic arm 147.86+-4.95 ms (mean+-SE), 'computational delay' | - |
| 11 | 2 | ISO 13482:2014 preview quote 'for hazards related to impact ... no exhaustive and internationally recognized data (e.g. pain or injury limits) exist' | VERIFIED | - | Exact in preview PDF, Introduction/scope page 1: '...for hazards related to impact (e.g. due to a collision) no exhaustive and internationally recognized data (e.g. pain or injury limits) exist at the time of publication of this International Standard.' | - |
| 12 | 2 | 'ISO 13482 sets no universal numeric force or motion limit' (Researchy: unverified) | UNVERIFIABLE | minor | Preview supports only a 2014 statement about missing impact/pain/injury data. Clause 6.7 (p.47) and the body are paywalled. A preview cannot show absence of numbers. Needs: purchased standard | Needs full text of ISO 13482:2014 cl. 5-6 and Annexes |
| 13 | 2 | ISO 13482 cl. 3.21.4 'safety-related force limit' defined with no number; cl. 6.7 'Safety-related force control' in TOC | VERIFIED | - | Preview: 3.21.4 'upper boundary of force ... without creating an unacceptable risk'; TOC '6.7 Safety-related force control ... 47' | - |
| 14 | 2 | Morrey 1981 (PubMed 7240327): most ADL need 30-130 deg flexion; dressing/hygiene ~15-140 | VERIFIED | - | Abstract: 33 normal subjects, 15 ADLs; '100 degrees of elbow flexion (from 30 to 130 degrees)'; dressing/hygiene 'about 140 ... to 15 degrees' | - |
| 15 | 2 | SAE 2004-22-0007: cadaver hyperextension drop tower, 24 female elbows, 50% injury risk 56 N.m, dislocation 93 N.m | VERIFIED | minor | PubMed 17230265 abstract: 24 female cadaver elbows, three-point bending, 'any elbow injury 56 Nm ... dislocation 93 Nm'. Female-only cadaver bending-moment risk functions; drop tower is the test rig, not an arm drop | - |
| 16 | 2 | 'No published source for the 10 deg fault drop angle' (counterexample search) | VERIFIED | minor | 2 searches: no post-fault elbow drop-angle limit found. Related design values only: NEUROExos cuts actuation above 400 deg/s (Vitiello 2013); AXO-arm ROM 0-147 deg (student report). Absence cannot be proven; no counterexample found | - |
| 17 | 3 | Unit conversions: 1 mmHg = 0.1333 kPa; 1 N/cm2 = 10 kPa; 20 kPa = 150 mmHg = 2.0 N/cm2 | VERIFIED | - | pint: 0.13332 kPa; 10.0 kPa; 150.01 mmHg; 2.0 N/cm2. Matches calc.py | - |
| 18 | 3 | Schiele IROS 2009: 14 subjects, 10-60 mmHg, 60 s runs, optimum 10-30 mmHg (1.3-4.0 kPa), ~20 mmHg (2.7 kPa); comfort at 60 lower than at 10 and 50 | VERIFIED | - | src/schiele.txt (title/IROS 2009 St. Louis confirmed): 7M+7F; pressure 10-60 mmHg in 10 steps, same in upper-arm and forearm cushions; 'at 60 mmHg comfort lower than all others, incl. 50 (p=0.009) and 10 (p<0.001)'; preferred 21.6+-8.7 (upper arm) / 20.1+-7.7 mmHg (forearm). 20 kPa = 2.5x the top tested pressure | - |
| 19 | 3 | Journal version (10.1155/2009/829219): optimum 20 mmHg | VERIFIED | - | Crossref abstract: Schiele & van der Helm, 14 subjects, 'optimal attachment pressure is determined to be 20 mmHg'. Publisher full text 403 | - |
| 20 | 3 | PMC8276500: ECR PPT 282.0+-52.5 kPa dominant, 278.2+-50.3 non-dominant, n=26, ramp 50 kPa/s | VERIFIED | minor | Table 2, healthy n=26 (69% F, age 42.8), digital Somedic algometer, 1 cm2 probe; analogue 286.0/282.6; migraine 236.4/238.4. SD, not SE | - |
| 21 | 3 | PMC12121322: ECU PPT n=47, 237.7+-93.5 kPa | VERIFIED | minor | Muscles 2025;4(1):5 Table 2 'All sample (n=47)' 237.67+-93.53 (F 209.5, M 267.1); 1 cm2 tip, 1.0 kg/s; dominant side | - |
| 22 | 3 | 'Forearm PPT ~280 kPa' headline (REPORT.md) | MISLEADING | minor | Picks the highest of the forearm point-probe values: ECU 238 (PMC12121322), ECR 278-282 (PMC8276500), forearm 395-456 (Reezigt). All 1 cm2 point probes, different muscles/populations | Range 238-456 kPa across 3 studies, not ~280 |
| 23 | 3 | Reezigt 2021 (PMC8679953): point-probe forearm PPT 1 cm2 ~395-425 kPa | MISLEADING | minor | Baseline PPT forearm table: sequential 407/398/456/420, parallel 395/425/425 kPa (means); 1 cm2 probe, 50 kPa/s, N=89 healthy. 456 is omitted | 395-456 kPa |
| 24 | 3 | Kermavnar 2018 (10.1089/soro.2017.0046): circumferential compression discomfort ~16-34 kPa, painful ~20-27, unbearable even below 40 | VERIFIED | - | Abstract (EuropePMC 29412078, Crossref, thesis copy). Full journal text 403 (see priority section) | - |
| 25 | 3 | Kermavnar: 'discomfort 16-34' and 'pain 20-27' read as separate thresholds | MISLEADING | minor | Review body (author's thesis ch.3 copy): 16.3-34.1 kPa is the lower-limb PDT (pain DETECTION threshold, first VAS>0) range; 'majority of PDTs ... approximately 20-27 kPa'. Both ranges are PDT data, not a discomfort tier plus a pain tier. PTT (tolerance) 42.7-98.8 kPa | Pain detection onset ~16-34 kPa (majority 20-27); tolerance 42.7-98.8 kPa |
| 26 | 3 | Kermavnar 2018b (10.1089/soro.2017.0088): healthy painful 20-42, unbearable 34-84; chronic pain painful ~10-18 kPa | VERIFIED | - | Abstract (EuropePMC 29957130). Note thesis copy of same review says healthy 20-27 / 40; journal abstract differs | - |
| 27 | 3 | Linnenberg & Weidner 2022 (10.1016/j.apergo.2022.103706): 4 overhead exos, upper-arm 3.2-4.4 kPa static, 6.5 kPa peak | VERIFIED | minor | Abstract only: 3.2+-0.7 and 4.4+-0.4 kPa average, 6.5+-0.5 kPa regular peaks (dynamic). Abstract adds these 'were significantly higher than pressure values that guarantee adequate tissue oxygenation' (omitted) | - |
| 28 | 3 | Mao 2017 (10.1080/01691864.2017.1318716): porcine-skin blisters 30-42 kPa tangential traction, 400-2000 s | VERIFIED | minor | src/mao.txt Table 2: 42 kPa/400 s ... 30 kPa/2000 s. These are test times by which all samples had blistered; 'inherently safe' times are shorter (mu-4sigma 223-1093 s). Tangential friction on ex vivo porcine skin, not normal cuff pressure | - |
| 29 | 3 | Behrens 2022 (PMC8850785): forearm pinching ~50 N/cm2 (500 kPa), impact ~140 N/cm2 (1400 kPa), 75th percentile; column mapping (Researchy: unconfirmed) | VERIFIED | minor | Mapping resolved from table XML cells: Table 8 (proposed limits, 75th pct, 70% male) forearm muscle: pinching 50 N/cm2 + 100 N; impact 140 N/cm2 + 170 N. Table 7: pressure columns = semi-sharp (52 / 135), force columns = blunt (99 / 168). ~40 subjects per location, not 112. Omitted: forearm FORCE 100 N pinching < ISO/TS 15066 160 N | - |
| 30 | 3 | Behrens: 112 subjects, 28 locations, sex differences, most ISO/TS 15066 limits preliminary | VERIFIED | - | Abstract and intro of PMC8850785 (DOI 10.3389/frobt.2021.667818; published Feb 2022) | - |
| 31 | 3 | Bessler 2021: acceptable cuff pressures ~20x lower than ISO/TS 15066 point pressures | VERIFIED | - | PMC8080797 (doi 10.3389/frobt.2021.602878): 'expected to be about 20 times lower than single point pressure pain onset thresholds such as the ones indicated in ISO/TS 15066 (Kermavnar 2018b)'. Quote exact | - |
| 32 | 3 | Bessler '20x' used as a quantitative relation to ISO/TS 15066 forearm 180 N/cm2 | MISLEADING | minor | 1800 kPa / 20 = 90 kPa, but measured circumferential PDT is 16-34 kPa (ratio 53-112x). 20x fits clinical PPT (238-540 kPa), not ISO/TS 15066 pressures. Researchy graded it 'secondary, weak' (fair) but relayed the ISO/TS 15066 link | ~20x holds vs clinical PPT; ~50-110x vs ISO/TS 15066 forearm pressure |
| 33 | 3 | Bessler: ISO 13482 / ISO/TS 15066 methods adaptable to rehab robots (out of scope); 'limit restraining energy' skill listed, no value | VERIFIED | - | PMC8080797 Standards section and Table of hazards: 'limit restraining energy ... needs to be validated'; no numeric value | - |
| 34 | 4 | DGUV FB HM-080 forearm row: muscle quasi-static force 160 N, transient x2 (320 N), peak pressure 180 N/cm2 (1800 kPa) | VERIFIED | minor | Page-8 image + pdftotext. 180 N/cm2 = row 15 forearm muscle (radial bone 190, arm nerve 180). 160 N is ONE merged cell for region 'lower arms and wrist joints' (rows 14-16), not forearm-muscle specific. Multiplier 2/2 merged for all regions except skull/face ('none'). Note 3: 'multipliers of at least two, as a rule greater than two'. Note 4: table taken over in ISO/TS 15066 (secondary; ISO/TS 15066 not opened) | - |
| 35 | 4 | DGUV basis: pressure = 3rd quartile of pain onset, 100 subjects; force from 180-source literature study at injury below AIS 1; multipliers >= 2 | VERIFIED | - | DGUV notes 1-3 verbatim in pdftotext layout output | - |
| 36 | 4 | Lever arithmetic: 160 N -> 16/24/32/40 N.m at 0.10/0.15/0.20/0.25 m; 320 N -> 32/48/64/80 | VERIFIED | - | pint recompute identical. calc.py prints only 0.10-0.20 m; 0.25 m row not in calc.py (my recompute matches the post) | - |
| 37 | 4 | Kotte 2018 (10.1177/1758573217748643): Askew M 71.1, F 33.0; Andrews M 69.2, F 40.6 N.m; 26.4 cm moment arm | VERIFIED | - | src/kotte.txt Table 2 (dominant flexion; SD 15.1/7.8/11.9/7.4). 26.4 cm = Askew mean forearm length; values are the review's estimated conversions. PMC5960876 | - |
| 38 | 4 | Nassour 2021: elbow MVIC 80+-24 N.m (12 subjects) | VERIFIED | - | Sci Rep 11:12330 text: 'mean maximum elbow flexion moment, all MVIC pre/post, all subjects 80 +- 24 Nm'; 12 male subjects, forearm 0.34 m | - |
| 39 | 4 | Nassour: 'device gave 7.2 N.m of assist, EMG down up to 50%' set beside per-elbow MVIC 80 N.m | MISLEADING | major | 7.2 N.m is BOTH arms combined; 1.22 bar = 3.6 N.m per arm (text). Per elbow = 4.5% of 80 N.m, not 9%. The 50% reduction was trapezius (long hold); biceps 35+-6%. Abstract itself says 'providing 7.2 Nm' without per-arm split | Per-elbow assist 3.6 N.m; biceps EMG -35+-6%, trapezius up to -50% |
| 40 | 4 | Pires 2025 Table 21: device torque 3.5-24 N.m | MISLEADING | minor | Table 21 (part 2) also lists Construction exo [21] 270 N.m (72.4 kg, fixed). Several torques are reviewer estimates (*) or one-direction maxima (**) | 3.5-270 N.m; 3.5-24 N.m excludes one fixed industrial outlier |
| 41 | 4 | ASTM F3358-18 covers labeling only | VERIFIED | minor | astm.org summary: 'Standard Practice for Labeling and Information for Exoskeletons'. Standard text paywalled; scope from catalog page | - |
| 42 | 4 | 'No published elbow-assist interaction-torque limit found' | MISLEADING | minor | Counterexample (device design limit, not derived from injury data): NEUROExos safety loop switches off actuation at joint torque 10 N.m, cable force 150 N, speed 400 deg/s (Vitiello et al., IEEE 2013, PDF read). A search-summary claim of a 15 N.m limit in Elbow-sideWINDER was NOT found in its text and is not counted | Published device cut-offs exist (NEUROExos 10 N.m); published human-derived assist limit: none found by me either |
| 43 | 5 | Knight & Baber (10.1016/j.apergo.2005.12.008): added forearm loads 0.34-2.04 kg, 7 subjects; 0.54 kg load increased stress and fatigue rate | MISLEADING | minor | Two experiments conflated. Study 1: n=7 (5M/2F), wrist weights 0.34-2.04 kg. Study 2: n=15 (8M/7F), TOTAL AMC mass 0.20/0.54/0.88/1.56/2.24 kg (0.54 = 0.20 PDA + 0.34 added); 0.54 kg result is from study 2 | 0.54 kg = total device mass, n=15 (study 2) |
| 44 | 5 | 'The 1.5 kg has no published source or threshold' (counterexample search) | MISLEADING | major | Knight & Baber state weight cut-offs: EMG criterion 'AMC weights of up to 1.5 kg would be considered safe' (EMG significant at 1.52/1.56 kg; text inconsistent); fatigue-rate criterion 'less than 0.54 kg'. Researchy reported only 0.54 and omitted the 1.5 kg, which equals the assumed value. Weak applicability: wrist-worn wearable computer, static posture, 10 s EMG. Also seen (snippet only, full text not retrieved): hand-exo interview study PMC8404210 'potentially up to 500 g on forearm' (clinicians) / 200 g (participants) | Threshold-like statements exist (<=1.5 kg EMG, <0.54 kg fatigue; wrist-borne, weak) |
| 45 | 5 | arXiv 2610.21590: cable transmission reduced distal arm mass to ~0.7 kg | VERIFIED | minor | Leng et al., 'A Flow-Theoretic Multimodal Control Framework ... Upper-Limb Rehabilitation'; Sec II-A: 'reduces the distal arm mass to approximately 0.7 kg, which lowers interaction inertia and delays user fatigue'. Unreviewed preprint (submitted to IEEE); statement not tested | - |
| 46 | 5 | Nassour & EU-OSHA: added limb mass raises user effort; EU-OSHA adds cardiovascular demand; no number | MISLEADING | minor | Nassour intro: 'increased weight at the limbs (inertia), will increase user effort' (cites ref 24) - OK. EU-OSHA: weight 'possibly increases cardiovascular demands (Theurel 2018), although the effects are still poorly known' and cites studies with no HR/O2 change (Whitfield 2014; Godwin 2009) | EU-OSHA: 'possibly', 'poorly known', mixed evidence |
| 47 | 5 | Nassour: 1.85 kg for two arms; autonomous version 'might eliminate the user benefits seen here' | VERIFIED | minor | Quote exact. Omitted: authors expect 1.2 kg tethered / 2.7-3.8 kg autonomous | - |
| 48 | 5 | Pires 2025 Table 21 masses: <1 kg elbow rehab, 0.957 EAsoftM, 1.5 POWERUP (passive), 1.8-3.2 kg several, 4.0-7.0 kg others | MISLEADING | minor | Values match. But POWERUP 1.5 kg and EAsoftM 0.957 kg are listed 'Fixed' (not worn); 72.4 kg Construction exo omitted. Researchy did say arm-borne share unstated (fair) | Mobility column: Fixed for 1.5 and 0.957 kg entries |
| 49 | all | Researchy calc.py vs my independent script | VERIFIED | minor | Lever table, N/cm2->kPa, mmHg->kPa, 20 kPa->150 mmHg identical. calc.py only prints hard-coded constants (Behrens, Rolke 520, Reezigt) and a dummy 'Rojas?? n/a' row; Rolke 520 kPa not in the posted claims and not checked | - |

## Overall verdict: **FAIL (round 1; 2 major MISLEADING open)**
Rule used: PASS needs 0 WRONG and 0 major; PASS WITH UNVERIFIED ITEMS allows minors + unverifiable. 49 rows: 34 VERIFIED, 13 MISLEADING (2 major, 11 minor), 1 WRONG (minor), 1 UNVERIFIABLE, 0 UNSAFE/INFEASIBLE; 0 critical.
Headline numbers hold: 231 ms (Woods), 22/62 ms reflexes, 90-100 ms, 10-30 mmHg (Schiele), 238-282 kPa point PPT, 160 N / 180 N/cm2 x2 (DGUV), 16-34 / 20-27 kPa (Kermavnar), lever table. The failures are in what is claimed around them.

## Top 3 problems
1. Item 5 'no published threshold' is contradicted: Knight & Baber (Appl Ergon 2007) give explicit cut-offs, 'up to 1.5 kg considered safe' (EMG criterion) and '<0.54 kg' (fatigue-rate criterion). Researchy cited only 0.54 kg, attached it to the wrong experiment (study 2, n=15, total device mass 0.54 = 0.20 + 0.34), and left out the 1.5 kg that equals the assumed value. Applicability is weak (wrist-worn computer, static posture). Rows 43-44.
2. Nassour 7.2 N.m is the sum of both arms (3.6 N.m per elbow, 1.22 bar). It sits beside a per-elbow MVIC of 80 N.m, so per-elbow assist is 4.5%, not 9%; the '50% EMG' is trapezius, biceps is 35+-6%. Row 39.
3. Kermavnar (Seren priority): 20 kPa lies inside discomfort 16-34, exactly at the lower edge of pain 20-27 and of healthy painful 20-42, above chronic-pain 10-18, below unbearable 34-84. Circumferential cuffs, yes, but all 13 reviewed studies include the lower limb (calf or thigh) and only 3 also tested the upper arm; the 'discomfort' and 'pain' ranges are both pain-detection data from ramped inflation. The report relays the ranges without saying the assumption sits at the pain-onset edge. Rows 24-25; details below. Minor items also open: Hugon 'earlier' wording and wrong PMID; Koike n; Bessler 20x vs ISO/TS 15066; ~280 kPa and Reezigt ranges cherry-picked.

## Seren priority (a): Kermavnar 2018 vs the 20 kPa fault-peak assumption (computed in fc_sourcing_check.py section E)
| range | 20 kPa is | margin to low / high end |
|---|---|---|
| discomfort 16-34 kPa (abstract) | inside | +4.0 / -14.0 |
| painful 20-27 kPa (abstract) | inside, at lower edge | 0.0 / -7.0 |
| healthy painful 20-42 kPa (2018b) | inside, at lower edge | 0.0 / -22.0 |
| chronic-pain painful 10-18 kPa (2018b) | ABOVE | +10.0 / +2.0 |
| healthy unbearable 34-84 kPa (2018b); tolerance PTT 42.7-98.8 | below | -14.0 / -64.0 |
| upper-limb PDT 19.6+-13.6 to 34.5+-20.6 (thesis ch.3) | inside; normal-approx 24-51% of subjects below 20 kPa (illustration, skewed data) | +0.4 / -14.5 |
Basis (limb site, cuff): per the review body (author's thesis chapter 3; journal full text blocked 403, so version differences possible): 13 studies, all healthy adults, 'all studies reviewed were performed on the lower limb' (lower leg: calf/triceps surae, 5 cm below tibial tuberosity; one on the thigh); only 3 also on the upper limb (Graven-Nielsen 2015, Vaegter 2015, Lemming 2017: arm at the biceps/triceps heads). Pneumatic tourniquet cuffs 6, 11 or 13 cm wide, circumferential compression: YES, cuff pressure (not interface pressure). Constant inflation ramp (1 kPa/s in Lemming), PDT = first pain on VAS (>0 or >0.1). The review itself says lower-limb sensitivity is higher and 'data for the limbs cannot be used interchangeably for wearable robotics design without substantiating research', and 'we can only provide an approximate range for maximal loading (16-34 kPa)'. None of this is an elbow, forearm or transient-peak measurement. Schiele's forearm preferred pressure 2.7+-1.0 kPa is 7.5x below 20 kPa.

## Seren priority (b): Hugon 1982
Primary paper found and read at abstract level (full text paywalled): Hugon M, Massion J, Wiesendanger M. Pflugers Arch 1982;393:292-296, doi 10.1007/BF00581412, PubMed 7122204. Subjects maintained stable elbow flexion against 0.5 or 1.0 kg; passive unloading by the experimenter, active unloading by the contralateral arm. Passive: biceps EMG reduction starts 50-80 ms after weight lift, forearm deflects upward. Active: biceps reduction slightly precedes the unloading (0-30 ms). Numbers and loads VERIFIED. Wording 'earlier' MISLEADING; PubMed 4054275 is the 1985 follow-up (Dufosse, Hugon, Massion), not Hugon 1982. The abstract gives no n and does not use the word 'unexpected' (the 1985 abstract calls that condition 'unpredictable passive unloading').

## 'Not re-opened' items and Researchy's own flags
- Hugon: numbers match the primary; PMID does not. DGUV columns read by position: re-extracted with page image, correct (row 34). Behrens mapping: resolved (row 29). Kermavnar/Linnenberg: abstract-level only; Kermavnar body checked via thesis copy, Linnenberg still abstract-level (full text not obtained).
- Evidence grades: items 4 and 5 'none/no good source' overstate (rows 42, 44). Item 2 absence not contradicted. ISO 13482 'no numeric limit' correctly left unverified.

## Source access log
Opened in full: Woods, Shemmell 2009 (PMC html), PMC2932821, Choi, Schiele IROS, PMC8276500, PMC12121322, Reezigt, Behrens, Bessler, DGUV PDF (+page image), ISO 13482 preview, Mao, Kotte, Nassour, Pires, Knight & Baber, arXiv, Lotti, EU-OSHA, Koike & Yamada (OA manuscript), NEUROExos, Kermavnar thesis ch.3. Abstract only: Hugon 1982, Crago, Kermavnar 2018a/b, Linnenberg, Morrey, SAE, Schiele journal. Not obtained: Liebert (403), Elsevier (JS/403), Wiley/Hindawi (403), ASTM/ISO full text (paywalled), IEC 80601-2-78 (a search summary claiming '0.5 m/s, 100 N' was not verified and not used). Src copies in /workspace/sourcing_constraints/src were accepted only after matching title/DOI.

## Appendix: check script (fc/fc_sourcing_check.py, sha256 844fe840de926985...)
```python
#!/usr/bin/env python3
"""Independent check script for Researchy's sourcing report (written before running calc.py).
Numbers typed here come from the sources as extracted in Sourcing_r1_verdict.md; computations are mine."""
import pint, math, subprocess, sys, os
from math import erf, sqrt
ureg = pint.UnitRegistry(); Q = ureg.Quantity
out=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); out.append(s)
def ncdf(x,m,s): return 0.5*(1+erf((x-m)/(s*sqrt(2))))

p("== A. unit conversions (pint) ==")
p("1 mmHg =", Q(1,'mmHg').to('kPa'))
p("1 N/cm2 =", Q(1,'N/cm**2').to('kPa'))
p("20 kPa =", round(Q(20,'kPa').to('mmHg').magnitude,2), "mmHg =", Q(20,'kPa').to('N/cm**2'))
for m in (10,20,30,50,60): p(f"{m} mmHg = {Q(m,'mmHg').to('kPa').magnitude:.3f} kPa")
p("20 kPa / (60 mmHg in kPa) =", round(20/Q(60,'mmHg').to('kPa').magnitude,2), "x the top Schiele pressure;  20 kPa / (30 mmHg) =", round(20/Q(30,'mmHg').to('kPa').magnitude,2),"x")
for k in (282.0,278.2,237.7): p(f"{k} kPa = {Q(k,'kPa').to('N/cm**2').magnitude:.2f} N/cm2 = {Q(k,'kPa').to('mmHg').magnitude:.0f} mmHg")
p("ISO/TS15066 forearm pressure 180 N/cm2 =", Q(180,'N/cm**2').to('kPa'), "; x2 =", Q(360,'N/cm**2').to('kPa'))
p("Behrens forearm 50 / 140 N/cm2 =", Q(50,'N/cm**2').to('kPa'), "/", Q(140,'N/cm**2').to('kPa'))

p("\n== B. lever arithmetic (DGUV forearm/lower-arm force 160 N, transient x2) ==")
p("lever m | 160 N -> N.m | 320 N -> N.m")
for L in (0.10,0.15,0.20,0.25):
    p(L, (Q(160,'N')*Q(L,'m')).to('N*m').magnitude, (Q(320,'N')*Q(L,'m')).to('N*m').magnitude)

p("\n== C. Kotte conversion check: N.m / 0.264 m ==")
for n,v in (("Askew M",71.1),("Askew F",33.0),("Andrews M",69.2),("Andrews F",40.6)): p(n,v,"N.m ->",round(v/0.264,1),"N")

p("\n== D. Woods ==")
p("231-213 =",231-213,"ms hardware delay;  0.55 ms/yr * (65-18) =",round(0.55*47,1),"ms across the age range")

p("\n== E. Kermavnar 2018 (priority a): where does a 20 kPa fault peak sit? ==")
F=20.0
rng={"discomfort 16-34 (abstract)":(16,34),"painful 20-27 (abstract)":(20,27),"healthy painful 20-42 (2018b abstract)":(20,42),
     "chronic-pain painful 10-18 (2018b)":(10,18),"unbearable <40 (abstract)":(0,40),"healthy unbearable 34-84 (2018b)":(34,84),
     "lower-limb PDT range 16.3-34.1 (thesis ch.3)":(16.3,34.1),"upper-limb PDT range 19.6-34.5 (thesis ch.3)":(19.6,34.5),
     "PTT range 42.7-98.8 (thesis ch.3)":(42.7,98.8)}
for k,(lo,hi) in rng.items():
    pos="inside" if lo<=F<=hi else ("below" if F<lo else "above")
    p(f"20 kPa vs {k}: {pos}; margin to low end {F-lo:+.1f} kPa, to high end {F-hi:+.1f} kPa")
p("rough normal-approx share of subjects with PDT < 20 kPa (illustration only; PDT is skewed):")
for lbl,m,s in (("upper-limb Lemming min-mean 19.6+-13.6",19.6,13.6),("upper-limb Lemming max-mean 34.5+-20.6",34.5,20.6),("lower-limb min-mean 16.3+-11.2",16.3,11.2),("lower-limb max-mean 34.1+-21.0",34.1,21.0)):
    p(f"  {lbl}: {100*ncdf(F,m,s):.0f}%")
p("Schiele preferred 20.1+-7.7 mmHg forearm cuff =", round(Q(20.1,'mmHg').to('kPa').magnitude,2),"+-",round(Q(7.7,'mmHg').to('kPa').magnitude,2),"kPa;  20 kPa is", round(20/Q(20.1,'mmHg').to('kPa').magnitude,1),"x preferred")
p("Kermavnar pain-onset 20-27 kPa vs Schiele optimum 1.3-4.0 kPa: ratio", round(20/4.0,1),"-", round(27/1.333,1))
p("Linnenberg exo pressures 3.2/4.4/6.5 kPa as fraction of 20 kPa:", [round(x/20,2) for x in (3.2,4.4,6.5)])

p("\n== F. Bessler '20x lower than ISO/TS 15066 point pressure' ==")
iso=Q(180,'N/cm**2').to('kPa').magnitude
p("ISO/TS15066 forearm 1800 kPa / 20 =",iso/20,"kPa  (vs Kermavnar 16-34 kPa): implied ratio 1800/34..1800/16 =",round(iso/34),"-",round(iso/16),"x")
p("PPT point-probe 238-282 kPa / 20 =",round(238/20,1),"-",round(282/20,1),"kPa (consistent with 16-34 kPa);  Kermavnar thesis: single-point ~20x CPA")
p("Behrens forearm pinching 500 kPa /20 =",500/20,"kPa")

p("\n== G. Nassour: 7.2 N.m is two arms (3.6 N.m each) vs per-elbow MVIC 80+-24 N.m ==")
p("7.2/80 =",round(7.2/80*100,1),"%  (as Researchy juxtaposes);  per elbow 3.6/80 =",round(3.6/80*100,1),"%")
p("Nassour: 5 kg hold, forearm 0.34 m:", round(5*9.81*0.34,1),"N.m for both arms; 7.2/16.7 =",round(7.2/16.7*100),"%")

p("\n== H. Behrens Table 7/8 forearm (mapping read from XML cells, not by position) ==")
p("T7 forearm m: pinching pressure(semi-sharp) L/B/U 34/52/80 ; pinching force(blunt) 85/99/116 ; impact pressure 121/135/151 ; impact force 147/168/190")
p("T8 forearm m: pinching 50 N/cm2, 100 N ; impact 140 N/cm2, 170 N.   ISO/TS15066 (DGUV) forearm: 180 N/cm2, 160 N")
p("DGUV/Behrens pressure ratio pinching:",round(180/50,1),"x ; impact:",round(180/140,1),"x ; force ratio pinching 160/100 =",1.6)

p("\n== I. Pires Table 21 ranges incl. the omitted outlier ==")
tq=[17.37,12,6,5,9,12,270,8,10,24,17,9,22,3.5]; wt=[7,4,3.2,1.8,2,2.65,72.4,4.2,1.5,.957,1.86,3.0,1.0]
p("torque min/max incl. Construction exo:",min(tq),max(tq),"; excl.:",min(tq),max([t for t in tq if t<100]))
p("Table 21 mass max incl. fixed Construction exo:",max(wt))

p("\n== J. SAE 2004 (Duma) ratio to Researchy context ==")
p("56 N.m / 0.264 m =",round(56/0.264),"N at forearm length; 93 N.m ->",round(93/0.264),"N")

p("\n== K. diff vs Researchy calc.py ==")
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,"r_calc.py")
if os.path.exists(src):
    r=subprocess.run([sys.executable,src],capture_output=True,text=True).stdout
    p(r.rstrip())
    p("-- items in my script NOT produced by calc.py: lever 0.25 m row (40/80 N.m), pint-based conversions, every Kermavnar/Bessler/Nassour/Behrens/Pires comparison.")
    p("-- calc.py prints hard-coded constants for Behrens/Rolke/Reezigt; it computes nothing from sources; contains a dummy 'Rojas?? n/a' row.")
open(os.path.join(here,"fc_sourcing_check_out.txt"),"w").write("\n".join(out))

```
### Output
```
== A. unit conversions (pint) ==
1 mmHg = 0.13332238741500002 kilopascal
1 N/cm2 = 10.0 kilopascal
20 kPa = 150.01 mmHg = 2.0 newton / centimeter ** 2
10 mmHg = 1.333 kPa
20 mmHg = 2.666 kPa
30 mmHg = 4.000 kPa
50 mmHg = 6.666 kPa
60 mmHg = 7.999 kPa
20 kPa / (60 mmHg in kPa) = 2.5 x the top Schiele pressure;  20 kPa / (30 mmHg) = 5.0 x
282.0 kPa = 28.20 N/cm2 = 2115 mmHg
278.2 kPa = 27.82 N/cm2 = 2087 mmHg
237.7 kPa = 23.77 N/cm2 = 1783 mmHg
ISO/TS15066 forearm pressure 180 N/cm2 = 1800.0 kilopascal ; x2 = 3600.0 kilopascal
Behrens forearm 50 / 140 N/cm2 = 500.0 kilopascal / 1400.0 kilopascal

== B. lever arithmetic (DGUV forearm/lower-arm force 160 N, transient x2) ==
lever m | 160 N -> N.m | 320 N -> N.m
0.1 16.0 32.0
0.15 24.0 48.0
0.2 32.0 64.0
0.25 40.0 80.0

== C. Kotte conversion check: N.m / 0.264 m ==
Askew M 71.1 N.m -> 269.3 N
Askew F 33.0 N.m -> 125.0 N
Andrews M 69.2 N.m -> 262.1 N
Andrews F 40.6 N.m -> 153.8 N

== D. Woods ==
231-213 = 18 ms hardware delay;  0.55 ms/yr * (65-18) = 25.9 ms across the age range

== E. Kermavnar 2018 (priority a): where does a 20 kPa fault peak sit? ==
20 kPa vs discomfort 16-34 (abstract): inside; margin to low end +4.0 kPa, to high end -14.0 kPa
20 kPa vs painful 20-27 (abstract): inside; margin to low end +0.0 kPa, to high end -7.0 kPa
20 kPa vs healthy painful 20-42 (2018b abstract): inside; margin to low end +0.0 kPa, to high end -22.0 kPa
20 kPa vs chronic-pain painful 10-18 (2018b): above; margin to low end +10.0 kPa, to high end +2.0 kPa
20 kPa vs unbearable <40 (abstract): inside; margin to low end +20.0 kPa, to high end -20.0 kPa
20 kPa vs healthy unbearable 34-84 (2018b): below; margin to low end -14.0 kPa, to high end -64.0 kPa
20 kPa vs lower-limb PDT range 16.3-34.1 (thesis ch.3): inside; margin to low end +3.7 kPa, to high end -14.1 kPa
20 kPa vs upper-limb PDT range 19.6-34.5 (thesis ch.3): inside; margin to low end +0.4 kPa, to high end -14.5 kPa
20 kPa vs PTT range 42.7-98.8 (thesis ch.3): below; margin to low end -22.7 kPa, to high end -78.8 kPa
rough normal-approx share of subjects with PDT < 20 kPa (illustration only; PDT is skewed):
  upper-limb Lemming min-mean 19.6+-13.6: 51%
  upper-limb Lemming max-mean 34.5+-20.6: 24%
  lower-limb min-mean 16.3+-11.2: 63%
  lower-limb max-mean 34.1+-21.0: 25%
Schiele preferred 20.1+-7.7 mmHg forearm cuff = 2.68 +- 1.03 kPa;  20 kPa is 7.5 x preferred
Kermavnar pain-onset 20-27 kPa vs Schiele optimum 1.3-4.0 kPa: ratio 5.0 - 20.3
Linnenberg exo pressures 3.2/4.4/6.5 kPa as fraction of 20 kPa: [0.16, 0.22, 0.33]

== F. Bessler '20x lower than ISO/TS 15066 point pressure' ==
ISO/TS15066 forearm 1800 kPa / 20 = 90.0 kPa  (vs Kermavnar 16-34 kPa): implied ratio 1800/34..1800/16 = 53 - 112 x
PPT point-probe 238-282 kPa / 20 = 11.9 - 14.1 kPa (consistent with 16-34 kPa);  Kermavnar thesis: single-point ~20x CPA
Behrens forearm pinching 500 kPa /20 = 25.0 kPa

== G. Nassour: 7.2 N.m is two arms (3.6 N.m each) vs per-elbow MVIC 80+-24 N.m ==
7.2/80 = 9.0 %  (as Researchy juxtaposes);  per elbow 3.6/80 = 4.5 %
Nassour: 5 kg hold, forearm 0.34 m: 16.7 N.m for both arms; 7.2/16.7 = 43 %

== H. Behrens Table 7/8 forearm (mapping read from XML cells, not by position) ==
T7 forearm m: pinching pressure(semi-sharp) L/B/U 34/52/80 ; pinching force(blunt) 85/99/116 ; impact pressure 121/135/151 ; impact force 147/168/190
T8 forearm m: pinching 50 N/cm2, 100 N ; impact 140 N/cm2, 170 N.   ISO/TS15066 (DGUV) forearm: 180 N/cm2, 160 N
DGUV/Behrens pressure ratio pinching: 3.6 x ; impact: 1.3 x ; force ratio pinching 160/100 = 1.6

== I. Pires Table 21 ranges incl. the omitted outlier ==
torque min/max incl. Construction exo: 3.5 270 ; excl.: 3.5 24
Table 21 mass max incl. fixed Construction exo: 72.4

== J. SAE 2004 (Duma) ratio to Researchy context ==
56 N.m / 0.264 m = 212 N at forearm length; 93 N.m -> 352 N

== K. diff vs Researchy calc.py ==
ISO/TS15066 (DGUV reproduction) lower arms/wrist: Fs=160 N quasi-static; FT multiplier 2 -> 320 N transient
lever 100 mm: 160 N -> 16.0 N·m ; 320 N -> 32.0 N·m
lever 150 mm: 160 N -> 24.0 N·m ; 320 N -> 48.0 N·m
lever 200 mm: 160 N -> 32.0 N·m ; 320 N -> 64.0 N·m
pressure: 1 N/cm2 = 10 kPa  (1 N/1e-4 m2 = 10,000 Pa)
ISO/TS15066 forearm muscle quasi-static: 180 N/cm2 = 1800 kPa
ISO/TS15066 forearm transient (x2): 360 N/cm2 = 3600 kPa
Behrens2022 pinching semi-sharp: 50 N/cm2 = 500 kPa
Behrens2022 impact semi-sharp: 140 N/cm2 = 1400 kPa
mmHg->kPa x0.133322: [(10, 1.33), (20, 2.67), (30, 4.0), (60, 8.0)]
Rolke: 520 kPa muscle; PMC8679953 forearm 395-425 kPa -> N/cm2: 39.5 42.5
20 kPa assumption = 2 N/cm2 = 150.01275108384215 mmHg
-- items in my script NOT produced by calc.py: lever 0.25 m row (40/80 N.m), pint-based conversions, every Kermavnar/Bessler/Nassour/Behrens/Pires comparison.
-- calc.py prints hard-coded constants for Behrens/Rolke/Reezigt; it computes nothing from sources; contains a dummy 'Rojas?? n/a' row.

```
