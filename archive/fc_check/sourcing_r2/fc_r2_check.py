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
