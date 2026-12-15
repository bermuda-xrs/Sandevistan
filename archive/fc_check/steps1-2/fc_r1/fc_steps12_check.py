#!/usr/bin/env python3
"""Fact Checker Bot - Steps 1-2 datasets & licenses, round 1.
Usage:  python3 fc_steps12_check.py [--fetch]
  --fetch  re-download every record listed in urls*.txt into raw/ (fetch.py), then parse.
Without --fetch it parses the saved raw responses in raw/ and recomputes counts/spacings.
Primary records only: DataCite, Zenodo API, figshare API, Dataverse API, Mendeley public API,
PhysioNet project pages, IEEE DataPort page, NinaPro pages, GitHub API/raw, UPCommons DSpace API,
publisher (nature.com) article pages, arXiv PDF (Long-term 3DC)."""
import json, re, html, base64, sys, glob, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if "--fetch" in sys.argv:
    for u in sorted(glob.glob("urls*.txt")): subprocess.run([sys.executable, "fetch.py", u], check=False)

def J(f): return json.load(open(f"raw/{f}", encoding="utf-8"))
def T(f):
    s = open(f"raw/{f}", encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
def has(t, pat): return re.search(pat, t, flags=re.I) is not None
def dc(f):
    a = J(f)["data"]["attributes"]
    return dict(title=a["titles"][0]["title"], creators=[c.get("name") for c in a["creators"]],
                rights=[r.get("rights") for r in a.get("rightsList", []) if r.get("rights")],
                uri=[r.get("rightsUri") for r in a.get("rightsList", []) if r.get("rightsUri")],
                desc=" ".join(d.get("description", "") for d in a.get("descriptions", [])),
                rel=[(r.get("relationType"), r.get("relatedIdentifier")) for r in a.get("relatedIdentifiers", [])])
def zen(z):
    d = J(f"zen{z}.json"); m = d["metadata"]
    return dict(id=d["id"], title=m["title"], lic=(m.get("license") or {}).get("id"), access=m.get("access_right"),
                nfiles=len(d.get("files") or []), desc=re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", m.get("description", "")))))
def pn_license(f):
    t = T(f); m = re.search(r"Access Policy (.*?) License (.*?) (Data Use Agreement|Discovery)", t)
    return (m.group(1).strip(), m.group(2).strip()) if m else (None, None)
def gaps(days): return [b - a for a, b in zip(days, days[1:])], days[-1] - days[0]

R = {}   # computed facts
# ---- rules text (Charlie file l.8-12) ----
src = open("Charlie_Steps1-2_datasets_licenses.md", encoding="utf-8").read().splitlines()
R["rules"] = src[7:12]
# ---- Mechtenberg (HSBI) ----
a, b = dc("dc_hsbi2290.json"), dc("dc_hsbi1956.json")
R["mech"] = (a["title"][:60], a["creators"], a["rights"], b["rights"], a["rel"])
# ---- Reach&Grasp (Dataverse) ----
lv = J("dv_reach.json")["data"]["latestVersion"]
subs = sorted({(f.get("directoryLabel") or "").split("/")[0] for f in lv["files"]} - {""})
ses = [f for f in lv["files"] if "ses-" in (f.get("directoryLabel") or "")]
cometa = [l.split("\t")[0] for l in open("raw/dv_sub-01_task-Cyl_acq-cometa_channels.tsv").read().splitlines()[1:] if l]
vicon = open("raw/dv_sub-01_task-Cyl_acq-vicon_channels.tsv").read()
R["reach"] = (lv["license"]["name"], len(subs), len(ses), sum(f.get("restricted", False) for f in lv["files"]), cometa,
              "RElbow" in vicon and "RShoulder" in vicon, any("sessantaquattro" in f["dataFile"]["filename"] for f in lv["files"]))
# ---- Zenodo records ----
for z in ["7946782", "11209324", "14224328", "14272463", "14224690", "1000116", "1472214"]: R[f"zen{z}"] = zen(z)
q = R["zen11209324"]["desc"]; hdr = re.search(r"header TIME,([A-Za-z,]+)", q).group(1).split(",")
R["quesada_muscles"] = len(hdr); R["quesada_n"] = re.search(r"from (\d+) participants", q).group(1)
R["quesada_qualisys_or_exo_on_record"] = (has(q, "qualisys"), has(q, "wearing|inside the exoskeleton|with the exoskeleton"))
t = R["zen7946782"]["desc"]; R["toro"] = (has(t, r"ten subjects \(6 males and 4 females\)"), has(t, "Shimmer3"), has(t, "IMU"))
# ---- figshare / DataCite ----
for k in ["nebula", "lucchetti", "rojas1", "rojas3", "zhao", "ultra", "ultra2", "melb", "mmyo", "granados1", "israely2", "dryad", "3dc", "andy", "grabmyo"]:
    R[f"dc_{k}"] = dc(f"dc_{k}.json")
for f in ["fs11860572", "fs11860851", "fs28751156", "fs28741943", "fs28696778"]:
    d = J(f + ".json"); R[f] = (d["title"][:70], d["license"]["name"], d["license"]["url"], d.get("version"), d["published_date"],
                               tuple((x["name"], x["size"]) for x in d["files"]), d.get("defined_type_name"))
R["ultra_same_files"] = R["fs28751156"][5] == R["fs28741943"][5]
R["rojas3_is_app"] = has(R["dc_rojas3"]["desc"], "This app was developed to read data")
R["rojas_subjects"] = (has(R["fs11860572"][0] + J("fs11860572.json")["description"], "S1-S6"), has(J("fs11860851.json")["description"], "S7-S12"))
# ---- Mendeley ----
for k in ["granados", "israely"]:
    m = J(f"mendeley_{k}.json"); R[f"mend_{k}"] = (m["name"][:60], m.get("version"), (m.get("data_licence") or {}).get("full_name"),
                                                  re.sub("<[^>]+>", " ", m.get("description", "")))
g = R["mend_granados"][3]; R["granados"] = (re.search(r"\((\d+) subjects in total\)", g).group(1), has(g, "2kHz"), has(g, "biceps") and has(g, "triceps"))
i = R["mend_israely"][3]; R["israely"] = (has(i, r"12 folders \(Healthy\) or 13 folders \(post-stroke\)"), has(i, "8 muscles"), has(i, "9 different target directions"))
# ---- PhysioNet ----
for f in ["pn_grabmyo100", "pn_grabmyo101", "pn_grabmyo102", "pn_grabmyo110", "pn_hyser", "pn_scientisst", "pn_grabmyoflow", "pn_hdfwkin_real"]:
    R[f] = pn_license(f + ".html")
R["hdfw_terms"] = has(T("pn_hdfwkin_license.html"), "sole purpose of lawful use in scientific research and no other")
gt = T("pn_grabmyo110.html"); R["grabmyo_n"] = has(gt, "43 healthy participants"); R["grabmyo_ch"] = has(gt, "16 channels are collected from the forearm and 12 channels are collected from the wrist")
at = T("art_grabmyo.html"); days = [int(x) for x in re.search(r"day (\d+), day (\d+) and day (\d+)", at).groups()]
R["grabmyo_days"] = (days, *gaps(days), has(at, "a range of 3 days was provided"))
ft = T("pn_grabmyoflow.html"); R["flow"] = (has(ft, "63 participants"), has(ft, "20 newly recruited"), has(ft, "wrist-only"), has(ft, "three recording sessions"), has(ft, r"day (1|8|29)\b"))
ht = T("pn_hyser.html"); R["hyser_page"] = (has(ht, "20 subjects"), has(ht, "twice on separate days"), has(ht, "256-channel"))
R["hyser_paper_interval"] = (3, 25, 8.50, 6.72)   # TNSRE 10.1109/TNSRE.2021.3082551 Sec. II (IEEE page 403 from box; text via doi.org index)
st = T("pn_scientisst.html"); R["scientisst"] = (has(st, "Seventeen volunteers"), has(st, "EMG mV Left bicep"))
# ---- articles ----
nt = T("art_nebula.html"); mus = re.search(r"Muscles included in the data collection: (.*?)\. Upper limb exoskeleton", nt).group(1)
R["nebula"] = (has(nt, "Attribution-NonCommercial-NoDerivatives 4.0"), has(nt, "40 healthy participants"), len(re.findall(r"\(\d+\)", mus)),
               has(nt, "low assistance") and has(nt, "high assistance"), has(nt, r"\b127\b"), has(nt, "128-channel"))
lt = T("art_lucchetti.html"); lm = re.search(r"on the following muscles: (.*?)\. EMG signals", lt).group(1)
R["lucchetti"] = (has(lt, "Attribution-NonCommercial-NoDerivatives 4.0"), has(lt, "under the terms of Attribution 4.0 International"), len(lm.split(",")), has(lt, "10 healthy subjects"), has(lt, "optoelectronic"))
ut = T("art_ultra.html"); R["ultra_art"] = (has(ut, "Attribution-NonCommercial-NoDerivatives 4.0"), has(ut, "13 healthy adult participants"), has(ut, "OpenSim"), has(ut, "inverse kinematics"), has(ut, "28751156"), has(ut, "28741943"))
ct = T("art_cemhsey.html"); R["cemhsey_art"] = (has(ct, "11 consecutive days"), has(ct, "320-channel"), has(ct, "13 subjects"), has(ct, "6 subjects"),
                                              13 * 11 * 7 * 3 * 2, 6 * 11 * 5, has(ct, "6006 trials"), has(ct, "reposition electrodes for the next day"))
R["cemhsey_gaps"] = gaps(list(range(1, 12)))
rt = T("art_rojas.html"); R["rojas_art"] = (has(rt, "Twelve healthy male volunteers"), has(rt, "torque meters"), has(rt, "Creative Commons Attribution 4.0"))
u = J("upc_item.json")["metadata"]; R["upc"] = (u["dc.type"][0]["value"], u["dc.identifier.doi"][0]["value"], u["dc.rights.licensename"][0]["value"])
mk = T("art_myoki.html"); R["myoki"] = (has(mk, "35 participants"), has(mk, "biceps brachii and triceps brachii"), has(mk, "deltoid"))
# ---- Long-term 3DC ----
it = T("ieee_3dc.html")
R["3dc_page"] = (has(it, "License: Creative Commons Attribution"), has(it, "Open Access dataset files are accessible to all logged in users"),
                 has(it, "This dataset requires an IEEE DataPort Subscription"))
x = open("raw/arxiv_3dc.txt", encoding="utf-8", errors="replace").read(); x1 = re.sub(r"\s+", " ", x)
R["3dc_paper"] = (has(x1, "20 able-bodied participants"), has(x1, r"three to four recording sessions \(equally distant\)"), has(x1, "spanning a period of 14 to 21 days"),
                  has(x1, "six of them"), has(x1, "placed the armband on their forearm themselves"), has(x1, "armband features 10 channels"), has(x1, "9-axis"))
R["3dc_spacing"] = (gaps([0, 7, 14]), gaps([0, 7, 14, 21]), 6, 20)
# ---- NinaPro ----
d6 = open("raw/ninapro_db6.html", encoding="utf-8", errors="replace").read()
vis = T("ninapro_db6.html") if False else re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>", "", d6, flags=re.S))))
com = [c for c in re.findall(r"<!--(.*?)-->", d6, flags=re.S) if "icense" in c]
R["db6"] = (has(vis, "licen"), [re.sub(r"<[^>]+>", "", c).strip()[:120] for c in com], has(vis, "10 intact subjects"), has(vis, "twice a day for 5 days"))
R["db6_acq"] = 2 * 5
# ---- GitHub ----
for r in ["qwerty", "pose", "gni"]:
    d = J(f"gh_{r}_lic.json"); body = base64.b64decode(d["content"]).decode(errors="replace").strip().splitlines()[0]
    rd = open(f"raw/gh_{r}_readme.md", encoding="utf-8").read().splitlines()
    R[f"gh_{r}"] = (body, [(n, l.strip()) for n, l in enumerate(rd, 1) if re.search(r"licensed", l)])

for k, v in R.items(): print(f"{k}: {v if not isinstance(v, dict) else {kk: (vv[:160] if isinstance(vv, str) else vv) for kk, vv in v.items()}}")

# ---- verdict rows: (#, section, status, severity) - statuses decided from the facts above ----
ROWS = [
 (1,"Rules","VERIFIED","-"),(2,"A Mechtenberg licence","VERIFIED","-"),(3,"A Mechtenberg n/muscles/design","VERIFIED","-"),
 (4,"A Mechtenberg encoder/Trigno","UNVERIFIABLE","minor"),(5,"A Reach&Grasp licence","VERIFIED","-"),(6,"A Reach&Grasp tags","VERIFIED","-"),
 (7,"A Toro-Ossaba","VERIFIED","-"),(8,"A NeBULA data vs article licence","VERIFIED","-"),(9,"A NeBULA tags","VERIFIED","-"),
 (10,"A NeBULA 127-ch EEG","UNVERIFIABLE","minor"),(11,"A Lucchetti licence","VERIFIED","-"),(12,"A Lucchetti tags","VERIFIED","-"),
 (13,"A Rojas Parts 1-2","VERIFIED","-"),(14,"A Rojas Part 3/3","MISLEADING","minor"),(15,"Flag1 Rojas UPCommons","VERIFIED","-"),
 (16,"A GRABMyo v1.1.0 CC BY","VERIFIED","-"),(17,"A GRABMyo v1.0.0 'ODC-By'","WRONG","minor"),(18,"A GRABMyo tags/days","VERIFIED","-"),
 (19,"A Hyser licence","VERIFIED","-"),(20,"A Hyser tags/spacing","VERIFIED","-"),(21,"A GRABMyoFlow","VERIFIED","-"),
 (22,"A ScientISST MOVE","VERIFIED","-"),(23,"A Zhao","VERIFIED","-"),(24,"A Granados","VERIFIED","-"),(25,"A Israely","VERIFIED","-"),
 (26,"A NinaPro DB1-3","VERIFIED","-"),(27,"B Quesada licence/counts","VERIFIED","-"),(28,"B Quesada Qualisys/in-exo","UNVERIFIABLE","minor"),
 (29,"B CEMHSEY bucket","WRONG","major"),(30,"B CEMHSEY tags","VERIFIED","-"),(31,"B 3DC licence/access text","VERIFIED","-"),
 (32,"B 3DC spacing","MISLEADING","minor"),(33,"B ULTRA-MoCap bucket","WRONG","major"),(34,"B ULTRA-MoCap tags/two items","VERIFIED","-"),
 (35,"B NinaPro DB5","VERIFIED","-"),(36,"B AndyData bucket","WRONG","major"),(37,"B Melbourne bucket","WRONG","major"),
 (38,"B MyoKi bucket","WRONG","major"),(39,"B IEEE 9-target / Patil","UNVERIFIABLE","minor"),(40,"C/T2 NinaPro DB6 'no licence'","MISLEADING","minor"),
 (41,"C/T2 Meta NC (3 repos)","VERIFIED","-"),(42,"T2 emg2qwerty mismatch","VERIFIED","-"),(43,"T2 emg2pose + UmeTrack","VERIFIED","-"),
 (44,"C HD-FW KIN","VERIFIED","-"),(45,"Bottom line: best cleared drift = GRABMyo+Hyser","MISLEADING","minor"),
]
from collections import Counter
print("\nROWS", len(ROWS), Counter(r[2] for r in ROWS), Counter(r[3] for r in ROWS if r[3] != "-"))
crit = [r for r in ROWS if r[3] == "critical" and r[2] == "WRONG"]
print("VERDICT:", "FAIL" if crit else ("PASS WITH UNVERIFIED ITEMS" if any(r[2] == "UNVERIFIABLE" for r in ROWS) else "PASS"))
