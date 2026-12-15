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
