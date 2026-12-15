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


# ======================= ROUND 2 ADDITIONS (Rev B inputs) =======================
import os, json, zipfile, struct, zlib
BASE = os.path.dirname(os.path.abspath(__file__))
NOTES = "/workspace/n1n7_precedents"
def rd(p):
    return open(p, encoding="utf-8", errors="replace").read()

print("\n== R2-A. Rev B files: does each round-1 flag appear addressed in the files themselves? ==")
readme = rd(os.path.join(NOTES,"README.md"))
rev2 = rd(os.path.join(NOTES,"REV2_corrections.md"))
pub = rd(os.path.join(NOTES,"pubmed_abstracts.txt"))
both = readme + "\n" + rev2
flags = {
 "4  Croskery qualifier": r"rank order held only",
 "6  Sommer retraction": r"day-1 model failed on day 2 is retracted|failed on day 2 is UNVERIFIED",
 "13 SENIAM specifics": r"Ag/AgCl",
 "21 Lenzi NEUROExos/1-DOF": r"NEUROExos",
 "23 Lotti->Missiroli": r"Missiroli",
 "25 Missiroli task/placement": r"lifting task",
 "29 MyoPro wording dropped": r"daily self-donning",
 "30 gap narrowed + Zenodo sets": r"11209324",
 "32 abstract-only list": r"Abstract-only reads",
}
for k,p in flags.items():
    inr = bool(re.search(p, readme, re.I)); inv = bool(re.search(p, rev2, re.I))
    print(f"  row {k:<32} README.md:{'yes' if inr else 'no ':<4} REV2_corrections.md:{'yes' if inv else 'no'}")

print("\n== R2-B. Internal consistency between Researchy's two Rev B files ==")
for label,pat in [("row 6 wording 'retracted'", r"retracted"), ("row 6 wording 'UNVERIFIED'", r"UNVERIFIED"),
                  ("grades 'downgraded'", r"downgraded"), ("label Rev B", r"Rev B"), ("label Rev 2", r"Rev 2")]:
    print(f"  {label:<28} README.md:{'yes' if re.search(pat,readme) else 'no ':<4} REV2_corrections.md:{'yes' if re.search(pat,rev2) else 'no'}")

print("\n== R2-C. New claims: Zenodo records (API json saved in this folder) ==")
for rid, claim_n, claim_lic in [("11209324",17,"cc-by-sa-4.0"),("7946782",10,"cc-by-4.0")]:
    j = json.load(open(os.path.join(BASE,f"zenodo_{rid}_api.json")))
    lic = j["metadata"]["license"]["id"]
    desc = re.sub(r"<[^>]+>"," ",j["metadata"]["description"])
    m = re.search(r"(\w+) (?:subjects|participants)", desc)
    words = {"ten":10,"17":17,"seventeen":17}
    n_desc = words.get(m.group(1).lower()) if m else None
    print(f"  {rid}: license api={lic} claimed={claim_lic} -> {'OK' if lic==claim_lic else 'DIFF'}; description n={n_desc} claimed={claim_n} -> {'OK' if n_desc==claim_n else 'DIFF'}")
    print(f"      description mentions day/session/re-don: {bool(re.search(r'\\bdays?\\b|\\bsessions?\\b|donn', desc, re.I))}")

# file-level: subject folders and day/session paths
z = zipfile.ZipFile(os.path.join(BASE,"elbow.zip"))
names = [i.filename for i in z.infolist() if not i.filename.endswith("/")]
s794 = sorted({re.match(r"subject (\d+)/", f).group(1) for f in names}, key=int)
data = [f for f in names if f.endswith(".txt") and "subject_info" not in f]
cols = len(z.open(data[0]).readline().split(b"\t"))
day794 = [f for f in names if re.search(r"day|session|visit", f, re.I)]
print(f"  7946782 zip: subject folders={len(s794)} (claimed 10 -> {'OK' if len(s794)==10 else 'DIFF'}); data files={len(data)}; columns/row={cols} (desc: raw EMG x2, filtered EMG x2, joint angle = 5); paths with day/session={len(day794)}")
b = open(os.path.join(BASE,"z_tail.bin"),"rb").read(); sig=b"PK\x01\x02"; ents=[]; p=0
while True:
    p = b.find(sig,p)
    if p<0: break
    nlen,xlen,clen = struct.unpack("<HHH", b[p+28:p+34])
    ents.append(b[p+46:p+46+nlen].decode()); p += 46+nlen+xlen+clen
s112 = sorted({m.group(1) for e in ents for m in [re.match(r"(S\d\d)/", e)] if m})
day112 = [e for e in ents if re.search(r"day|session|visit|donn", e, re.I)]
kinds = {k: any(e.endswith(k) for e in ents) for k in ["emgRaw.csv","humanPositions.csv","muscleTorque.csv"]}
print(f"  11209324 zip index: entries={len(ents)}; subject folders={len(s112)} (claimed 17 -> {'OK' if len(s112)==17 else 'DIFF'}); paths with day/session={len(day112)}; files present={kinds}")
readme112 = rd(os.path.join(BASE,"zenodo_11209324_readme.md"))
print(f"  11209324 Readme.md mentions day/session: {bool(re.search(r'\\bdays?\\b|\\bsessions?\\b', readme112, re.I))}")
print("  -> 'single-session' is NOT stated by either Zenodo record/readme; no day/session labels exist in either archive. Consistent with, not proof of, single-session.")

print("\n== R2-D. Other Rev B statements vs sources ==")
myo = re.sub(r"<[^>]+>"," ", rd(os.path.join(BASE,"myo.xml"))); myo = re.sub(r"\s+"," ",myo)
for label,pat in [("MyoPro 'funded by Myomo'", r"funded by Myomo"), ("MyoPro 18 analysed", r"18 individuals were analyzed"),
                  ("MyoPro 25 enrolled", r"Twenty-five individuals"), ("MyoPro 'donning' anywhere", r"\bdon(ned|ning)\b")]:
    print(f"  {label:<32} {'found' if re.search(pat,myo,re.I) else 'NOT found'}")
sommer = "After the model was selected, a second experiment was performed in order to validate the estimation procedure. The results show a procedure to estimate the EMG-to-angle relation with high correlation and low meansquare- root errors"
print("  Sommer abstract (PubMed 30440671) says:", sommer[-90:])
print("  pubmed_abstracts.txt contains Sommer/Hashemi/Young/Hargrove/SENIAM:", {k: (k in pub) for k in ["Sommer","Hashemi","Young","Hargrove","SENIAM"]})
cropsk = "At the group level, exercise rank order was consistent across sessions for exercises that differed meaningfully in amplitude (concentration curl highest; dumbbell and incline interchangeable; hammer curl lowest)."
print("  Mendeley kg8zc294sh:", cropsk)

