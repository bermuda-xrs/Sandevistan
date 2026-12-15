# Fact check: Researchy sourcing report, round 2 of 3 (Rev 2)
Checker: Fact Checker Bot. Scope (per Seren): the 15 round-1 flagged rows, checked against Researchy's consolidated Rev 2 wordings, plus anything newly introduced by Rev 2. Rows VERIFIED in round 1 were not re-extracted; Rev 2 values for them were compared against the round-1 table only. This is a check only: no fixes, and no repo, Notion or room actions.

**Overall: PASS WITH UNVERIFIED ITEMS.** All 14 MISLEADING or WRONG rows are resolved (14/14). Row 12 stays UNVERIFIABLE and is correctly labeled. Rev 2 adds 0 major and 3 minor new items; none of them blocks the gate.

## Verdict table (flagged rows + new rows)
| # | sec | claim (Rev 2 wording) | status | sev | evidence | correct value |
|---|---|---|---|---|---|---|
| 7 | 1 | Hugon: biceps EMG drop precedes self-unloading by 0-30 ms; passive: starts 50-80 ms after | VERIFIED | - | [PubMed 7122204](https://pubmed.ncbi.nlm.nih.gov/7122204/) abstract, re-fetched: 'slightly preceded the onset of unloading (0--30 ms)'; 'starting 50--80 ms after weight lift' | - |
| 8 | 1 | Hugon 1982 = PubMed 7122204, doi 10.1007/BF00581412; 4054275 = Dufossé 1985 | VERIFIED | - | PubMed esummary: 7122204 = Hugon, Massion, Wiesendanger, Pflugers Arch 393:292-6 (1982); 4054275 = Dufossé, Hugon, Massion, Exp Brain Res 60:330-4 (1985) | - |
| 9 | 1 | Koike & Yamada: 'five (abstract) vs eleven (methods)', quote no single n; SDs pool trials | VERIFIED (note N1) | minor | [PubMed 17194539](https://pubmed.ncbi.nlm.nih.gov/17194539/) abstract says 'eleven'. Only the OA manuscript abstract says 'five'. Methods: 'Eleven male subjects'. 'SDs pool trials' was my inference ('appear to'), not the paper's statement | Published abstract and Methods: 11; OA manuscript abstract: 5. 'Quote no single n' still holds |
| 12 | 2 | ISO 13482 body: no numeric limit claimed; stays unverified | UNVERIFIABLE | minor | Body is paywalled; the preview cannot show that numbers are absent. Rev 2 now says 'I do not claim it contains no limit' (no overstatement) | Needs purchased ISO 13482:2014 |
| 22 | 3 | Forearm point-probe PPT: ECU 237.7±93.5 (n=47), ECR 278-282 (n=26), Reezigt 395-456 kPa, 1 cm² probe; not cuff pressures | VERIFIED | - | Matches round-1 rows 20, 21, 23 evidence | - |
| 23 | 3 | Reezigt 395-456 kPa | VERIFIED | - | Round-1 extraction: means 407/398/456/420 and 395/425/425 kPa | (range of table means) |
| 25 | 3 | Kermavnar: 16.3-34.1 kPa = lower-limb PDT range, majority ~20-27 kPa, not two tiers; 3 of 13 studies include the upper arm; no elbow/forearm/transient data; 20 kPa at lower edge | VERIFIED (note N3) | minor | Thesis ch.3 (review body copy): quotes found verbatim; 'Three CPA studies were also performed on the upper limb'; '13 studies'. Rev 2 omits the upper-limb PDT range 19.6-34.5 kPa (Lemming 2017), which is the arm-relevant one: 20 kPa is +0.4 kPa above its low end | Upper-limb PDT 19.6-34.5 kPa; PTT 42.7-98.8 kPa (tolerance) |
| 32 | 3 | Bessler 20x fits clinical PPT, not ISO; 1800/20 = 90 kPa vs 16-34 kPa | VERIFIED | - | pint: 180 N/cm² = 1800 kPa; /20 = 90 kPa; ISO/cuff PDT = 53-112x; PPT 238-456 /20 = 11.9-22.8 kPa | - |
| 39 | 4 | Nassour: 7.2 N·m both arms = 3.6 N·m per elbow = 4.5% of MVIC 80±24 N·m; 50% EMG cut = trapezius; biceps 35±6% | VERIFIED | - | [Sci Rep 2021, 10.1038/s41598-021-91702-5](https://www.nature.com/articles/s41598-021-91702-5), re-fetched live this round: '3.6 Nm for each arm' (1.22 bar, bench); 'combined assistance of both Carry arms contributed 7.2 Nm'; 'biceps 35 ± 6%' (all scenarios); 'largest reductions (50%) ... trapezius in the long holding (LH5)'; '80 ± 24 Nm'. pint: 3.6/80 = 4.50% | - |
| 40 | 4 | Pires 3.5-24 N·m plus 270 N·m (72.4 kg, fixed); several are estimates | VERIFIED | - | rev2025.txt Table 21: 'Construction [21] / 270.00 / 72.400 / Fixed'; * and ** marks on estimates | - |
| 42 | 4 | Device cutoffs exist (NEUROExos 10 N·m, 150 N, 400°/s), not injury-derived; no injury-derived elbow-assist limit found | VERIFIED | - | Vitiello et al., [IEEE T-RO 29(1):220-235, Feb 2013, 10.1109/TRO.2012.2211492](https://doi.org/10.1109/TRO.2012.2211492) (Crossref). Re-read the author manuscript ('Paper 12-0220') this round: 'safety loop that switches off the actuation when the force on a cable exceeds 150 N, the joint torque 10 Nm, or the joint speed is greater than 400 deg/s'. The publisher version was not opened. The same paper gives an actuator 'maximum output torque of 15 Nm', which is a capability, not a limit | - |
| 43 | 5 | Knight & Baber: study 1 loads 0.34-2.04 kg, static 10 s EMG, 'n not recorded'; study 2 n=15, 0.20 kg device + weights, totals 0.54/0.88/1.56/2.24 kg | VERIFIED (note N2) | minor | Paper: study 1 'Seven postgraduate research students' (n=7, reported); loads '0.34, 0.68, 1.02, 1.36, 1.70 and 2.04 kg'; '10 s'. Study 2: 'Fifteen ... (8 male, 7 female)'; device-only 0.20 kg condition plus 'total forearm loads 0.54, 0.88, 1.56 and 2.24 kg'. pint: added = 0.34/0.68/1.36/2.04 kg | Study 1 n=7. Study 2 has 5 conditions (0.20 device-only + 4 totals) |
| 44 | 5 | 'A published analogue exists, weak fit': up to 1.5 kg (EMG), <0.54 kg (fatigue rate); type II errors | VERIFIED | - | Quote exact in [full text](https://pure-oai.bham.ac.uk/ws/files/4856336/KnightAppErgs.pdf). EMG became significant at '1.52 kg' (text; tables 1.56) in study 2 and at 1.7 kg in study 1, so 1.5 kg sits only 0.02-0.06 kg under the first significant load. Fit caveat stated | - |
| 46 | 5 | EU-OSHA: 'possibly increases ... still poorly known' | VERIFIED | - | euosha.txt verbatim | - |
| 48 | 5 | Pires masses match; POWERUP 1.5 kg and EAsoftM 0.957 kg fixed | VERIFIED | - | Table 21: both 'Fixed' | - |
| N1 | 1 | Rev 2: Koike 'five (abstract)' | MISLEADING (new) | minor | The version-of-record abstract (PubMed) says eleven; 'five' is only in the OA manuscript abstract | 'OA manuscript abstract 5; published abstract and Methods 11' |
| N2 | 5 | Rev 2: Knight & Baber '2006', study 1 'n not recorded' | MISLEADING (new) | minor | Crossref: Applied Ergonomics 38(2):237-247, print March 2007 (© 2006, online 2006). The paper reports study 1 n=7. Title: 'Assessing the physical loading of wearable computers' | Cite as 2007 (online 2006); study 1 n=7 |
| N3 | 3 | Rev 2: Kermavnar given as lower-limb range only | MISLEADING (new, omission) | minor | Upper-limb PDT 19.6-34.5 kPa is in the same paragraph; 20 kPa is +0.4 kPa above its low end vs +3.7 for lower limb. It supports Rev 2's 'lower edge' statement; it does not contradict it | Add upper-limb PDT 19.6-34.5 kPa |

Other new Rev 2 content was compared with round-1 VERIFIED rows and matches: Choi, Lotti, Woods, DGUV 180 N/cm², 160 N merged cell, ×2, AIS 1 / 100 subjects, Behrens 50+100 and 140+170, Kotte 71.1/33.0/69.2/40.6, Linnenberg abstract-only incl. oxygenation sentence, Mao 30-42 kPa porcine 400-2000 s, Nassour 1.85 kg and 1.2 / 2.7-3.8 kg, arXiv ~0.7 kg, Morrey n=33, IEC 80601 not used. The lever table was recomputed: 16/24/32/40 and 32/48/64/80 N·m. It matches.

## Round-1 flag resolution
| r1 row | r1 status | Rev 2 fix | r2 |
|---|---|---|---|
| 7 | MISLEADING | 'precedes by 0-30 ms' | RESOLVED |
| 8 | WRONG | PMID 7122204 / DOI | RESOLVED |
| 9 | MISLEADING | no single n | RESOLVED (N1 wording) |
| 12 | UNVERIFIABLE | labeled; no absence claim | STILL UNVERIFIABLE |
| 22 | MISLEADING | full 238-456 range by site | RESOLVED |
| 23 | MISLEADING | 395-456 | RESOLVED |
| 25 | MISLEADING | PDT only, not two tiers | RESOLVED (N3 omission) |
| 32 | MISLEADING | 20x vs PPT, not ISO | RESOLVED |
| 39 | MISLEADING (major) | 3.6 per elbow, 4.5%, trapezius/biceps | RESOLVED, primary re-read by FC |
| 40 | MISLEADING | 270 N·m added | RESOLVED |
| 42 | MISLEADING | design cutoffs exist | RESOLVED, primary re-read by FC |
| 43 | MISLEADING | studies split | RESOLVED (N2: n=7, year) |
| 44 | MISLEADING (major) | 1.5 kg / 0.54 kg two criteria | RESOLVED |
| 46 | MISLEADING | 'possibly', 'poorly known' | RESOLVED |
| 48 | MISLEADING | fixed-mount noted | RESOLVED |

Counts: 15 flagged rows: 14 resolved, 1 still UNVERIFIABLE (row 12). New rows: 3 minor MISLEADING (N1-N3), 0 major, 0 critical, 0 WRONG.

Is Rev 2 sufficient as a replacement? Yes. It is a consolidated text report that replaces the three posts and the corrections list, and every flagged row has a wording that no longer overstates. The N1-N3 fixes are one-line text edits and do not block the gate.

Researchy's still-unverified list: Nassour and Vitiello can be removed, because FC re-read both primaries this round (Vitiello: author manuscript, DOI confirmed). Still unverified: ISO/TS 15066 body (used via DGUV), ISO 13482 body (row 12), Linnenberg body, Kermavnar 2018a publisher body (read via the thesis copy), and the Liebert, Elsevier and Wiley/Hindawi full texts.

The cuff-pressure question was not decided; evidence only.

## Top 3 problems
1. N2: Knight & Baber is cited as 2006 and says study 1 'n not recorded'. The version of record is Appl Ergon 38(2), 2007, and study 1 reports n=7.
2. N3: the Kermavnar wording leaves out the upper-limb PDT range of 19.6-34.5 kPa, the one closest to an arm device. 20 kPa is 0.4 kPa above its low end.
3. N1: Koike 'abstract says five' holds only for the OA manuscript. The published abstract says eleven.

## Appendix A: check script (fc_r2_check.py)
```python
#!/usr/bin/env python3
"""FC round-2 check: recompute every number in Researchy Rev 2 for the 15 flagged rows (pint for units)
and grep the quoted source passages from local evidence files. Source values typed here were extracted
from the sources (paths printed); all arithmetic is computed here."""
import pint, re, json, os, html
u = pint.UnitRegistry(); Q = u.Quantity
R1 = "/workspace/fc_check/sourcing_r1"
def p(*a): print(*a)
def has(path, pat, label):
    t = open(path, encoding="utf8", errors="ignore").read()
    if path.endswith(".html"):
        t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)))
    t2 = re.sub(r"\s+", " ", t)
    m = re.search(pat, t2)
    p(f"[{'FOUND' if m else 'MISSING'}] {label}: {os.path.relpath(path, '/workspace/fc_check')}" + (f"  ...{t2[max(0,m.start()-60):m.end()+60]}..." if m else ""))
    return bool(m)

p("== Row 39 Nassour (live Nature HTML ev/nassour.html, re-fetched this round) ==")
N = "ev/nassour.html"
has(N, r"3\.6 Nm for each arm", "3.6 N·m per arm at 1.22 bar (bench)")
has(N, r"combined assistance of both Carry arms contributed 7\.2 Nm", "7.2 N·m = both arms")
has(N, r"35 ± 6% for the biceps", "biceps -35±6% (all scenarios)")
has(N, r"largest reductions \(50%\) were found for the trapezius", "50% = trapezius, long hold")
has(N, r"80 ± 24 Nm", "MVIC 80±24 N·m")
per = Q(7.2, "N*m") / 2; mvic = Q(80, "N*m")
p("per elbow =", per, "; per-elbow/MVIC =", f"{(per/mvic).to('percent'):.2f}", "; both-arms/MVIC =", f"{(Q(7.2,'N*m')/mvic).to('percent'):.2f}")
p("required torque, 5 kg at 0.34 m, both arms:", f"{(Q(5,'kg')*Q(9.81,'m/s**2')*Q(0.34,'m')).to('N*m'):.2f}")

p("\n== Row 42 Vitiello / NEUROExos (author manuscript fc/s/vit.pdf -> ev/vit_flow.txt, 'Paper 12-0220'; DOI via Crossref) ==")
has("ev/vit_flow.txt", r"switches off the actuation when the force on a cable exceeds 150 N, the joint torque 10 Nm, or the joint speed is greater than 400 deg/s", "safety loop 150 N / 10 N·m / 400 deg/s")
has("ev/vit_flow.txt", r"maximum output torque of 15 Nm", "actuator max output 15 N·m (capability, not a limit)")
p("400 deg/s =", f"{Q(400,'deg/s').to('rad/s'):.2f}")

p("\n== Rows 43/44 Knight & Baber (fc/s/kb.pdf -> pdftotext flow mode ev/kb_flow.txt) ==")
K = "ev/kb_flow.txt"
has(K, r"AMC weights of up to 1\.5 kg would be considered safe, whereas using a signiﬁcant increase in the rate of fatigue as a criterion, suggests that the weight of an AMC should be less than 0\.54 kg", "two-criteria quote")
has(K, r"may induce type II errors", "type II errors")
has(K, r"Participants: Seven postgraduate", "study 1 n = 7 (Rev 2 says 'n not recorded')")
has(K, r"static AMC interaction position for 10 s", "study 1 static 10 s")
has(K, r"no added load, 0\.34, 0\.68, 1\.02, 1\.36, 1\.70 and 2\.04 kg", "study 1 loads")
has(K, r"signiﬁcant with a load of 1\.7 kg", "study 1 EMG significant at 1.7 kg")
has(K, r"Fifteen postgraduate students \(8 male, 7", "study 2 n = 15")
has(K, r"\(weighing 0\.20 kg\) only", "study 2 device-only 0.20 kg condition")
has(K, r"total forearm loads 0\.54, 0\.88, 1\.56 and 2\.24 kg", "study 2 totals")
has(K, r"It was not until the AMC weight was 1\.52 kg", "study 2 EMG significant at '1.52' kg (tables say 1.56)")
has(K, r"Applied Ergonomics 38 \(2007\) 237–247", "journal 38 (2007) 237-247")
cr = json.load(open("ev/kb_crossref.json"))["message"]
p("Crossref:", cr["title"][0], "| print", cr.get("published-print"), "| vol", cr["volume"], "issue", cr["issue"], "pp", cr["page"])
dev = Q(0.20, "kg"); steps = [round(0.34*i, 2) for i in range(1, 7)]
p("study 1 steps 0.34*i =", steps, "(matches 0.34..2.04)")
tot = [0.54, 0.88, 1.56, 2.24]
p("study 2 added mass = total - device:", [f"{(Q(t,'kg')-dev).magnitude:.2f}" for t in tot], "kg")
p("1.5 kg assumption vs EMG-significant loads: study2 1.52/1.56 kg ->", [f"{x-1.5:+.2f}" for x in (1.52, 1.56)], "kg; study1 1.70 ->", f"{1.70-1.5:+.2f}")
p("1.5 kg / 0.54 kg =", round(1.5/0.54, 2), "x")

p("\n== Rows 7-9 Hugon / Koike (PubMed efetch this round) ==")
has("ev/hugon_pubmed.txt", r"starting 50--80 ms after weight lift", "passive 50-80 ms")
has("ev/hugon_pubmed.txt", r"slightly preceded the onset of unloading \(0--30 ms\)", "active precedes 0-30 ms")
has("ev/hugon_pubmed.txt", r"0\.5 kg or 1\.0 kg", "loads")
has("ev/hugon_pubmed.txt", r"PMID: 7122204", "PMID 7122204")
has("ev/hugon_pubmed.txt", r"10\.1007/BF00581412", "DOI")
s = json.load(open("ev/pubmed_sum.json"))["result"]["4054275"]
p("PMID 4054275 =", s["authors"][0]["name"], s["pubdate"], s["source"], s["title"][:60])
has("ev/koike_pubmed.txt", r"forearm of eleven subjects", "PUBLISHED (PubMed) abstract: eleven")
has(f"{R1}/fc/s/kk.txt", r"forearm of five subjects", "OA manuscript abstract: five")
has(f"{R1}/fc/s/kk.txt", r"Eleven male subjects", "manuscript Methods: eleven")

p("\n== Rows 22/23/25/32 pressures ==")
iso = Q(180, "N/cm**2").to("kPa")
p("ISO/TS15066 (DGUV) forearm 180 N/cm2 =", iso, "; /20 =", iso/20)
p("ISO / measured cuff PDT 16..34 kPa =", round((iso/Q(34,'kPa')).to('').magnitude), "-", round((iso/Q(16,'kPa')).to('').magnitude), "x")
for k in (237.7, 278.2, 282.0, 395, 456): p(f"PPT {k} kPa /20 = {k/20:.1f} kPa")
T = f"{R1}/fc/s/thesis.txt"
has(T, r"At the lower limb, PDT levels ranged from 16\.3 ± 11\.2 kPa to 34\.1 ± 21\.0 kPa \(Lemming et al\. 2017\), but the majority of the reported PDTs were under 30 kPa \(approximately 20-27 kPa\)", "lower-limb PDT 16.3-34.1, majority ~20-27")
has(T, r"At the upper limb, PDT levels ranged from 19\.6 ± 13\.6 kPa to 34\.5 ± 20\.6 kPa", "upper-limb PDT 19.6-34.5 (omitted in Rev 2)")
has(T, r"performed on the upper limb \(Graven-Nielsen et al\. 2015; Vaegter et al\. 2015; Lemming", "3 studies on upper limb")
has(T, r"total of 13 studies", "13 studies")
for lbl, lo, hi in (("lower-limb PDT", 16.3, 34.1), ("upper-limb PDT", 19.6, 34.5), ("majority", 20, 27)):
    p(f"20 kPa vs {lbl} {lo}-{hi}: {20-lo:+.1f} from low end, {20-hi:+.1f} from high end")
p("20 kPa =", f"{Q(20,'kPa').to('mmHg'):.1f}", "=", Q(20, "kPa").to("N/cm**2"))

p("\n== Rev 2 item 4 lever table (pint) ==")
for L in (0.10, 0.15, 0.20, 0.25):
    p(f"{L:.2f} m: 160 N -> {(Q(160,'N')*Q(L,'m')).to('N*m').magnitude:.0f} N·m ; 320 N -> {(Q(320,'N')*Q(L,'m')).to('N*m').magnitude:.0f} N·m")

p("\n== Rows 40/48 Pires Table 21 (src rev2025.txt) ==")
P = f"{R1}/src/src/rev2025.txt"
has(P, r"Construction \[21\] \| 270\.00 \| Aluminum \| 72\.400 \| Fixed", "270 N·m, 72.4 kg, Fixed")
has(P, r"POWERUP exo \[25\] \| 17\.00 \* \| Plastic \| 1\.500 \| Fixed", "POWERUP 1.5 kg Fixed (torque * = estimate)")
has(P, r"EAsoftM \[27\] \| 9\.00 \*\* \| Plastic \| 0\.957 \| Fixed", "EAsoftM 0.957 kg Fixed")
p("\n== Row 46 EU-OSHA ==")
has(f"{R1}/src/src/euosha.txt", r"possibly increases cardiovascular demands \(Theurel et al\., 2018\), although the effects are still poorly known", "possibly ... poorly known")
```

## Appendix B: script output
```
== Row 39 Nassour (live Nature HTML ev/nassour.html, re-fetched this round) ==
[FOUND] 3.6 N·m per arm at 1.22 bar (bench): sourcing_r2/ev/nassour.html  ...re of 1.22 bar corresponds to an elbow assistance torque of 3.6 Nm for each arm. For reference, for a mean forearm length of 0.34 m, holdin...
[FOUND] 7.2 N·m = both arms: sourcing_r2/ev/nassour.html  ... the wrist (flexor carpi radialis). Surprisingly, while the combined assistance of both Carry arms contributed 7.2 Nm of the required 16.7 Nm to hold the 5 kg load, almost no fa...
[FOUND] biceps -35±6% (all scenarios): sourcing_r2/ev/nassour.html  ... ). When considering all scenarios, mean EMG was reduced by 35 ± 6% for the biceps brachii ( \(p=0.00059\) ), 37 ± 10% for the brachioradialis...
[FOUND] 50% = trapezius, long hold: sourcing_r2/ev/nassour.html  ...14% for the trapezius pars transversa ( \(p=0.0013\) ). The largest reductions (50%) were found for the trapezius in the long holding (LH5) scenario. With increased loads du...
[FOUND] MVIC 80±24 N·m: sourcing_r2/ev/nassour.html  ...l MVIC pre- and post-tests of all subjects, was found to be 80 ± 24 Nm. The MVIC decreased from pre- to post-test due to fatigue i...
per elbow = 3.6 meter * newton ; per-elbow/MVIC = 4.50 percent ; both-arms/MVIC = 9.00 percent
required torque, 5 kg at 0.34 m, both arms: 16.68 meter * newton

== Row 42 Vitiello / NEUROExos (author manuscript fc/s/vit.pdf -> ev/vit_flow.txt, 'Paper 12-0220'; DOI via Crossref) ==
[FOUND] safety loop 150 N / 10 N·m / 400 deg/s: sourcing_r2/ev/vit_flow.txt  ... The NEUROExos control system implements a safety loop that switches off the actuation when the force on a cable exceeds 150 N, the joint torque 10 Nm, or the joint speed is greater than 400 deg/s. In addition, in order to detect possible failures of the f...
[FOUND] actuator max output 15 N·m (capability, not a limit): sourcing_r2/ev/vit_flow.txt  ...-b shows an exploded view of the driving block, which has a maximum output torque of 15 Nm. This unit is composed by the driving pulley (radius of 19 ...
400 deg/s = 6.98 radian / second

== Rows 43/44 Knight & Baber (fc/s/kb.pdf -> pdftotext flow mode ev/kb_flow.txt) ==
[FOUND] two-criteria quote: sourcing_r2/ev/kb_flow.txt  ...AMC weight may induce type II errors. Using this criterion, AMC weights of up to 1.5 kg would be considered safe, whereas using a signiﬁcant increase in the rate of fatigue as a criterion, suggests that the weight of an AMC should be less than 0.54 kg. 4. Generating guidelines for wearable computer musculoskel...
[FOUND] type II errors: sourcing_r2/ev/kb_flow.txt  ...of a signiﬁcant increase of EMG as a cut-off for AMC weight may induce type II errors. Using this criterion, AMC weights of up to 1.5 kg would be...
[FOUND] study 1 n = 7 (Rev 2 says 'n not recorded'): sourcing_r2/ev/kb_flow.txt  ...mmendations of Jörgensen et al. (1988) and Jonsson (1982). Participants: Seven postgraduate research students (5 male, 2 female) from the University of...
[FOUND] study 1 static 10 s: sourcing_r2/ev/kb_flow.txt  ... procedure involved the participants holding their arm in a static AMC interaction position for 10 s, during which samples of EMG were recorded. The AMC interac...
[FOUND] study 1 loads: sourcing_r2/ev/kb_flow.txt  ...e weight of a proposed AMC. The seven load conditions were: no added load, 0.34, 0.68, 1.02, 1.36, 1.70 and 2.04 kg. The loads used were lead weights sewn into padded wrist be...
[FOUND] study 1 EMG significant at 1.7 kg: sourcing_r2/ev/kb_flow.txt  ...ncrease in muscle activity due to added forearm load became signiﬁcant with a load of 1.7 kg [biceps: t(6) ¼ 3.4, po0.05; deltoid-medial: t(6) ¼ 2.8, po...
[FOUND] study 2 n = 15: sourcing_r2/ev/kb_flow.txt  ...f fatigue resulted in a lower cut-off weight. Participants: Fifteen postgraduate students (8 male, 7 female) from the University of Birmingham participated in t...
[FOUND] study 2 device-only 0.20 kg condition: sourcing_r2/ev/kb_flow.txt  ...erent weights of AMC. These conditions were the PalmTM VIIx (weighing 0.20 kg) only, and the PalmTM VIIx with wrist weights to give total forea...
[FOUND] study 2 totals: sourcing_r2/ev/kb_flow.txt  ...20 kg) only, and the PalmTM VIIx with wrist weights to give total forearm loads 0.54, 0.88, 1.56 and 2.24 kg. The wrist weights used were of the same design as those us...
[FOUND] study 2 EMG significant at '1.52' kg (tables say 1.56): sourcing_r2/ev/kb_flow.txt  ...ncluding signs of fatigue developing in the forearm region. It was not until the AMC weight was 1.52 kg that a signiﬁcant increase in EMG activity between conditio...
[FOUND] journal 38 (2007) 237-247: sourcing_r2/ev/kb_flow.txt  ... investigate. Download date: 02. Dec. 2026 ARTICLE IN PRESS Applied Ergonomics 38 (2007) 237–247 www.elsevier.com/locate/apergo Assessing the physical loadi...
Crossref: Assessing the physical loading of wearable computers | print {'date-parts': [[2007, 3]]} | vol 38 issue 2 pp 237-247
study 1 steps 0.34*i = [0.34, 0.68, 1.02, 1.36, 1.7, 2.04] (matches 0.34..2.04)
study 2 added mass = total - device: ['0.34', '0.68', '1.36', '2.04'] kg
1.5 kg assumption vs EMG-significant loads: study2 1.52/1.56 kg -> ['+0.02', '+0.06'] kg; study1 1.70 -> +0.20
1.5 kg / 0.54 kg = 2.78 x

== Rows 7-9 Hugon / Koike (PubMed efetch this round) ==
[FOUND] passive 50-80 ms: sourcing_r2/ev/hugon_pubmed.txt  ...loading was followed by a reduction of biceps EMG activity, starting 50--80 ms after weight lift, and by an upward deflection of the forearm. With 'active' ...
[FOUND] active precedes 0-30 ms: sourcing_r2/ev/hugon_pubmed.txt  ... unloading, however, a reduction of the biceps EMG activity slightly preceded the onset of unloading (0--30 ms). This reduction of the 'actively' unloading arm occurred at...
[FOUND] loads: sourcing_r2/ev/hugon_pubmed.txt  ... required to maintain stable elbow flexion against loads of 0.5 kg or 1.0 kg. Unloading was affected either 'passively' by the experimen...
[FOUND] PMID 7122204: sourcing_r2/ev/hugon_pubmed.txt  ...during the mechanical perturbation. DOI: 10.1007/BF00581412 PMID: 7122204 [Indexed for MEDLINE]...
[FOUND] DOI: sourcing_r2/ev/hugon_pubmed.txt  ...1. Pflugers Arch. 1982 Jun;393(4):292-6. doi: 10.1007/BF00581412. Anticipatory postural changes induced by active unloading ...
PMID 4054275 = Dufossé M 1985 Exp Brain Res Postural forearm changes induced by predictable in time or v
[FOUND] PUBLISHED (PubMed) abstract: eleven: sourcing_r2/ev/koike_pubmed.txt  ...y an electromagnetic torque motor system was applied to the forearm of eleven subjects during trials. The trials were divided into an anticipated ...
[FOUND] OA manuscript abstract: five: sourcing_r1/fc/s/kk.txt  ...y an electromagnetic torque motor system was applied to the forearm of five subjects during trials. The trials were divided into an anticipated ...
[FOUND] manuscript Methods: eleven: sourcing_r1/fc/s/kk.txt  ...set of the reflex response were used. Materials and Methods Eleven male subjects (age range, 18–36 years) with no history of any overall ner...

== Rows 22/23/25/32 pressures ==
ISO/TS15066 (DGUV) forearm 180 N/cm2 = 1800.0 kilopascal ; /20 = 90.0 kilopascal
ISO / measured cuff PDT 16..34 kPa = 53 - 112 x
PPT 237.7 kPa /20 = 11.9 kPa
PPT 278.2 kPa /20 = 13.9 kPa
PPT 282.0 kPa /20 = 14.1 kPa
PPT 395 kPa /20 = 19.8 kPa
PPT 456 kPa /20 = 22.8 kPa
[FOUND] lower-limb PDT 16.3-34.1, majority ~20-27: sourcing_r1/fc/s/thesis.txt  ...essed by CPA indicates a common pattern across the studies. At the lower limb, PDT levels ranged from 16.3 ± 11.2 kPa to 34.1 ± 21.0 kPa (Lemming et al. 2017), but the majority of the reported PDTs were under 30 kPa (approximately 20-27 kPa). PTT levels ranged from 42.7 ± 11.6 (Manafi-Khanian et al. ...
[FOUND] upper-limb PDT 19.6-34.5 (omitted in Rev 2): sourcing_r1/fc/s/thesis.txt  ...nian et al. 2016) to 90.5 ± 18.0 kPa (Lemming et al. 2017). At the upper limb, PDT levels ranged from 19.6 ± 13.6 kPa to 34.5 ± 20.6 kPa (Lemming et al. 2017), and PTT levels from 69.1 ± 16.1 kPa ...
[FOUND] 3 studies on upper limb: sourcing_r1/fc/s/thesis.txt  ...al. 2016; Lemming et al. 2017). Three CPA studies were also performed on the upper limb (Graven-Nielsen et al. 2015; Vaegter et al. 2015; Lemming et al. 2017). Participants were tested in the supine (Polia...
[FOUND] 13 studies: sourcing_r1/fc/s/thesis.txt  ...ional eligible study,(Jespersen et al. 2007) resulting in a total of 13 studies being included in the review. Figure 9 illustrates the sear...
20 kPa vs lower-limb PDT 16.3-34.1: +3.7 from low end, -14.1 from high end
20 kPa vs upper-limb PDT 19.6-34.5: +0.4 from low end, -14.5 from high end
20 kPa vs majority 20-27: +0.0 from low end, -7.0 from high end
20 kPa = 150.0 millimeter_Hg = 2.0 newton / centimeter ** 2

== Rev 2 item 4 lever table (pint) ==
0.10 m: 160 N -> 16 N·m ; 320 N -> 32 N·m
0.15 m: 160 N -> 24 N·m ; 320 N -> 48 N·m
0.20 m: 160 N -> 32 N·m ; 320 N -> 64 N·m
0.25 m: 160 N -> 40 N·m ; 320 N -> 80 N·m

== Rows 40/48 Pires Table 21 (src rev2025.txt) ==
[FOUND] 270 N·m, 72.4 kg, Fixed: sourcing_r1/src/src/rev2025.txt  ...elogram exo [19] | 12.00 * | Aluminum | >2.650 | Portable | Construction [21] | 270.00 | Aluminum | 72.400 | Fixed | Gravity compensation Exo [22] | 8.00 * | Aluminum | 4.200...
[FOUND] POWERUP 1.5 kg Fixed (torque * = estimate): sourcing_r1/src/src/rev2025.txt  ... | Reconfigurable exo [24] | 24.00 | Aluminum | - | Fixed | POWERUP exo [25] | 17.00 * | Plastic | 1.500 | Fixed | Elbow-wrist exo [26] | - | Aluminum | 3.000 | Portable | ...
[FOUND] EAsoftM 0.957 kg Fixed: sourcing_r1/src/src/rev2025.txt  ... | Elbow-wrist exo [26] | - | Aluminum | 3.000 | Portable | EAsoftM [27] | 9.00 ** | Plastic | 0.957 | Fixed | Parallel-actuated [28] | - | Aluminum | 1.860 | Fixed | N...

== Row 46 EU-OSHA ==
[FOUND] possibly ... poorly known: sourcing_r1/src/src/euosha.txt  ...ady been shown that the additional weight of an exoskeleton possibly increases cardiovascular demands (Theurel et al., 2018), although the effects are still poorly known. A previous investigation revealed the impacts of weight on...
```

Evidence files: ev/ (nassour.html, hugon_pubmed.txt, koike_pubmed.txt, pubmed_sum.json, kb_crossref.json, kb_flow.txt, vit_flow.txt); source PDFs sha256: kb.pdf 371eb9cd...6f8121, vit.pdf be83ef97...44f8b51a.
