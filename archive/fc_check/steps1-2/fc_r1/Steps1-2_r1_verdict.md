# Steps 1–2 datasets and licenses, round 1/3: Fact Checker verdict

**Author:** Charlie (via Seren · Projects Manager)
**Source:** `Charlie_Steps1-2_datasets_licenses.md`, 11,534 B, sha256 06354a52a1f8bfc2af2bc329a4a1434b48abcbac5b2f954eff09d37a2c565c96. The original was not edited.
**Checked:** 2026-12-01 (Asia/Seoul).
**Method:**
- Primary records only: DataCite, Zenodo API, figshare API, Dataverse API, Mendeley public API, PhysioNet, IEEE DataPort, NinaPro, GitHub API/raw, UPCommons DSpace API, nature.com articles and arXiv.
- Raw responses are saved in `raw/`. Counts and spacings were recomputed in `fc_steps12_check.py`.
- Bucket rules: file l.8–12, which match the brief. No standalone 2026-11-26 rules document was found.

## Table

| # | Section | Claim | Status | Sev | Evidence | Correct value |
|---|---|---|---|---|---|---|
| 1 | Rules | Buckets as in file l.8–12 | VERIFIED | – | File l.8–12 = brief; no separate 2026-11-26 rules doc found | – |
| 2 | A Mechtenberg | CC BY 4.0, 10.57720/2290 (earlier 1956) | VERIFIED | – | [DataCite 2290](https://api.datacite.org/dois/10.57720/2290), [1956](https://api.datacite.org/dois/10.57720/1956): both CC BY 4.0, same 4 authors | – |
| 3 | A Mechtenberg | 31 healthy; biceps SH/LH, triceps long/lat; 3 postures×2 speeds×3 loads | VERIFIED | – | HSBI descriptor text (n = 31; upper/mid/lower curls; 0.25/0.5 Hz; 0/2/4 kg = 18 conditions) | – |
| 4 | A Mechtenberg | Magnetic rotary encoder; Delsys Trigno | UNVERIFIABLE | minor | HSBI record/PDF now behind HSBI login (box + WebFetch); hardware not in DataCite | Need HSBI descriptor PDF |
| 5 | A Reach&Grasp | CC BY 4.0 (Dataverse) | VERIFIED | – | [Dataverse API](https://dataverse.iit.it/api/datasets/:persistentId/?persistentId=doi:10.48557/L6OWMM): license CC BY 4.0, 0 restricted files | – |
| 6 | A Reach&Grasp | 10 healthy; single session; Vicon elbow/shoulder; upper-arm bipolar + forearm HD | VERIFIED | – | 10 sub- folders, no ses- level; Vicon RElbow/RShoulder JNTANG; Cometa 10 ch (triceps×2, biceps×2, deltoid×3, trap, brachiorad, pronator) + sessantaquattro | – |
| 7 | A Toro-Ossaba | CC BY 4.0, 10, Shimmer3 IMU | VERIFIED | – | [Zenodo 7946782](https://zenodo.org/api/records/7946782): cc-by-4.0, 10 (6M/4F) | – |
| 8 | A NeBULA | Data CC BY 4.0; article CC BY-NC-ND 4.0 | VERIFIED | – | [DataCite](https://api.datacite.org/dois/10.6084/m9.figshare.27301629); [article](https://www.nature.com/articles/s41597-025-05042-4) | – |
| 9 | A NeBULA | 40 healthy; 11 muscles; FREE/LOW/HIGH | VERIFIED | – | Article: 40 participants; Fig.5 lists 11 muscles; unassisted/low/high | – |
| 10 | A NeBULA | 127-ch EEG | UNVERIFIABLE | minor | Article says 128-ch montage, ref FCz; "127" not stated; figshare files 403 | Article: 128-ch montage |
| 11 | A Lucchetti | CC BY 4.0 | VERIFIED | – | [DataCite c.7720187](https://api.datacite.org/dois/10.6084/m9.figshare.c.7720187) CC BY 4.0; [article](https://www.nature.com/articles/s41597-025-06174-3) Data Records says CC BY 4.0 (article itself BY-NC-ND) | – |
| 12 | A Lucchetti | 10+10; marker mocap; 12 EMG | VERIFIED | – | Article: 10 HS + 10 post-stroke; SMART-DX optoelectronic; 12 muscles listed | – |
| 13 | A Rojas | Parts 1–2 CC BY 4.0; 12 males; torque; 10/30/50% | VERIFIED | – | [figshare 11860572](https://api.figshare.com/v2/articles/11860572) S1–S6, [11860851](https://api.figshare.com/v2/articles/11860851) S7–S12, both CC BY 4.0 | – |
| 14 | A Rojas | Part 3/3 11860959 is a data part, "not read" | MISLEADING | minor | [DataCite 11860959](https://api.datacite.org/dois/10.6084/m9.figshare.11860959): CC BY 4.0, a reader *app* (software) | Part 3 = CC BY 4.0 reader app; all data in Parts 1–2 |
| 15 | Flag 1 Rojas | UPCommons BY-NC-ND 3.0 ES = article deposit | VERIFIED | – | [UPCommons API](https://upcommons.upc.edu/server/api/core/items/509082e5-ed6c-45a9-9bfa-f69ec6682754): dc.type Article, DOI s41597-020-00717-6 | – |
| 16 | A GRABMyo | CC BY 4.0 at v1.1.0 | VERIFIED | – | [PhysioNet 1.1.0](https://physionet.org/content/grabmyo/1.1.0/) (also 1.0.1, 1.0.2) | – |
| 17 | A GRABMyo | v1.0.0 was ODC-By | WRONG | minor | [PhysioNet 1.0.0](https://physionet.org/content/grabmyo/1.0.0/): "Open Data Commons Open Database License v1.0" | v1.0.0 = ODbL (would be NEEDS DECISION); use ≥1.0.1 still right |
| 18 | A GRABMyo | 43; days 1, 8, 29; forearm 16 + wrist 12 | VERIFIED | – | [Sci Data](https://www.nature.com/articles/s41597-022-01836-y): gaps 7, 21 d, span 28 (day 29 ±3 d window) | – |
| 19 | A Hyser | ODC-By 1.0 | VERIFIED | – | [PhysioNet hd-semg 2.0.0](https://physionet.org/content/hd-semg/2.0.0/) | – |
| 20 | A Hyser | 20; 2 sessions 3–25 d apart; 256 ch | VERIFIED | – | PhysioNet (20, 2 days, 256-ch); [TNSRE](https://doi.org/10.1109/TNSRE.2021.3082551) text: 3–25 d, mean 8.50±6.72 (IEEE page 403 from box; text via doi.org index) | – |
| 21 | A GRABMyoFlow | CC BY 4.0; 63; 3 sessions; wrist; spacing not stated | VERIFIED | – | [PhysioNet](https://physionet.org/content/grabmyo-flow/1.0.0/): 43+20=63, wrist-only extension; follows original protocol, days not given | – |
| 22 | A ScientISST | CC BY 4.0; 17; 1 ch left biceps | VERIFIED | – | [PhysioNet 1.0.1](https://physionet.org/content/scientisst-move-biosignals/1.0.1/): S9 EMG left bicep | – |
| 23 | A Zhao | CC BY 4.0; 20 stroke + controls; 10 muscles | VERIFIED | – | [DataCite](https://api.datacite.org/dois/10.6084/m9.figshare.19160963) | – |
| 24 | A Granados | CC BY 4.0; 5; biceps/triceps; 2 kHz; angle | VERIFIED | – | [Mendeley API](https://data.mendeley.com/public-api/datasets/kcj85vrhj4) | – |
| 25 | A Israely | CC BY 4.0; 12+13; 8 muscles; 9 directions | VERIFIED | – | [Mendeley API](https://data.mendeley.com/public-api/datasets/f4hh43nd78) v2 | – |
| 26 | A NinaPro DB1–3 | Dryad CC0 | VERIFIED | – | [DataCite](https://api.datacite.org/dois/10.5061/dryad.1k84r): CC0 1.0 | – |
| 27 | B Quesada | CC BY-SA 4.0; 17; 12 muscles; OpenSim | VERIFIED | – | [Zenodo 11209324](https://zenodo.org/api/records/11209324): EMG header = 12 muscles | – |
| 28 | B Quesada | Qualisys; "inside an exoskeleton" | UNVERIFIABLE | minor | Not on Zenodo record; methods paper 10.1177/0278364925141488 not readable | Need methods paper |
| 29 | B CEMHSEY | NEEDS DECISION (Part I/II access unconfirmed) | WRONG | major | Zenodo [Part I v15077957](https://zenodo.org/api/records/15077957), [Part II v15070187](https://zenodo.org/api/records/15070187): open, cc-by-4.0, 10 files each; only old [14224690](https://zenodo.org/api/records/14224690) restricted | FIT |
| 30 | B CEMHSEY | 11 consecutive days; electrodes re-placed daily; 320 ch forearm | VERIFIED | – | [Sci Data](https://www.nature.com/articles/s41597-025-05733-y): 13 GRASP + 6 GESTURE; 10 one-day gaps; 6006/330 trials recomputed | – |
| 31 | B 3DC | "Creative Commons Attribution"; free login vs "requires subscription" | VERIFIED | – | [IEEE DataPort](https://ieee-dataport.org/open-access/long-term-3dc-dataset) shows both texts; DataCite URI CC BY 4.0 | – |
| 32 | B 3DC | 3 sessions over 14 days "(6 to 21 days)" | MISLEADING | minor | [arXiv 1912.09380v2](https://arxiv.org/abs/1912.09380v2): 3 equally spaced sessions over 14 d; 6 of 20 did a 4th (21 d) | Gaps 7, 7 (14 d); 6/20 to 21 d |
| 33 | B ULTRA-MoCap | NEEDS DECISION (licence not seen) | WRONG | major | [figshare 28751156](https://api.figshare.com/v2/articles/28751156) & [28741943](https://api.figshare.com/v2/articles/28741943): both CC BY 4.0 | FIT |
| 34 | B ULTRA-MoCap | 13; Vicon→OpenSim IK; biceps/triceps/deltoid; 2 separate items | VERIFIED | – | [Sci Data](https://www.nature.com/articles/s41597-026-06687-5) (cites 28751156.v1; article BY-NC-ND); items share identical files | – |
| 35 | B NinaPro DB5 | CC BY-ND 4.0; 10; 2 Myo | VERIFIED | – | [Zenodo 1000116](https://zenodo.org/api/records/1000116) | – |
| 36 | B AndyData | NEEDS DECISION (CC BY only per 3rd party) | WRONG | major | [Zenodo 1472214](https://zenodo.org/api/records/1472214): cc-by-4.0, open; 12, PAEXO | FIT |
| 37 | B Melbourne | NEEDS DECISION (licence not visible) | WRONG | major | [DataCite 10.26188/23294693](https://api.datacite.org/dois/10.26188/23294693): CC BY 4.0; 10; 7 muscles | FIT |
| 38 | B MyoKi | NEEDS DECISION (no licence named) | WRONG | major | [figshare 28696778](https://api.figshare.com/v2/articles/28696778): CC BY (4.0); 35; 12 EMG incl. biceps/triceps/deltoid | FIT |
| 39 | B IEEE 9-target / Patil | CC BY 4.0 but paid | UNVERIFIABLE | minor | No DOI/URL given; records not identifiable | Need DOIs |
| 40 | C/T2 DB6 | No licence stated | MISLEADING | minor | [DB6 page](https://ninapro.hevs.ch/instructions/DB6.html): visible none, but source l.408 has commented-out "License: CC BY-ND 4.0" | Not FIT either way; if ND applies → NEEDS DECISION |
| 41 | C/T2 Meta | All three NC | VERIFIED | – | GitHub LICENSE first lines: qwerty/pose BY-NC-SA 4.0, gni BY-NC 4.0 | – |
| 42 | T2 emg2qwerty | LICENSE NC-SA vs README NC | VERIFIED | – | [LICENSE](https://github.com/facebookresearch/emg2qwerty/blob/main/LICENSE) vs README l.117 | – |
| 43 | T2 emg2pose | NC-SA; UmeTrack NC | VERIFIED | – | [README](https://github.com/facebookresearch/emg2pose/blob/main/README.md) l.186, l.190 | – |
| 44 | C HD-FW KIN | Restricted Health Data Licence, research only | VERIFIED | – | [PhysioNet](https://physionet.org/content/hand-kinematics-semg/1.0.0/): RHDL 1.5.0, DUA; "sole purpose of … scientific research" | – |
| 45 | Bottom line | Best cleared drift = GRABMyo + Hyser | MISLEADING | minor | Follows from #29 | CEMHSEY is also cleared and the strongest drift set |

## Overall verdict

**Verdict: PASS WITH UNVERIFIED ITEMS.** 45 claims: 31 VERIFIED, 6 WRONG, 4 MISLEADING, 4 UNVERIFIABLE. 0 critical, 5 major, 9 minor. No record is fabricated. Every DOI/ID resolves to the named dataset. All the major errors put a dataset in a stricter bucket than its licence needs. Nothing gets cleared that shouldn't be.

**Top 3**
1. **CEMHSEY should be FIT, not NEEDS DECISION (#29, #45).** The current Zenodo Part I (v15077957) and Part II (v15070187) are open, CC BY 4.0, with 10 files each. Only the old record 14224690 is restricted. That makes it the strongest cleared drift set: 11 consecutive days, 13 + 6 subjects, 320 ch forearm. So the bottom line "best cleared drift = GRABMyo + Hyser" is incomplete.
2. **Four "licence not seen" sets are CC BY 4.0 on the record, so FIT (#33, #36–38):** ULTRA-MoCap (both figshare items), AndyData (Zenodo), Melbourne (DataCite), MyoKi (figshare). ULTRA-MoCap is a measured-angle (Vicon→OpenSim) N1/N7 candidate. Decision items 2 and 5 can be closed.
3. **Licence wording errors (#17, #40):**
   - GRABMyo v1.0.0 was ODbL (share-alike), not ODC-By. "Use ≥1.0.1" still holds.
   - The NinaPro DB6 page shows no licence, but its source has a commented-out "CC BY-ND 4.0". It is not FIT either way.


## Computed values (from fc_steps12_check.py)

- **GRABMyo:** days [1, 8, 29] → gaps [7, 21], span 28 days. The day-29 session had a ±3-day window.
- **Long-term 3DC:** 3 equally spaced sessions over 14 days → gaps [7, 7]. 6 of 20 participants did a 4th session → gaps [7, 7, 7], span 21. "6 to 21 days" mixes up the 6 participants with the day count.
- **Hyser:** inter-session interval 3–25 days, mean 8.50 ± 6.72 (TNSRE 2021).
- **CEMHSEY:** days 1–11 → 10 gaps of 1 day. Trials: 13×11×7×3×2 = 6006 (GRASP) and 6×11×5 = 330 (GESTURE), both matching the paper.
- **NinaPro DB6:** 2 acquisitions/day × 5 days = 10 per subject, 10 subjects. It is multi-day, but not cleared regardless.
- **Subject counts:**
  - GRABMyoFlow 43 + 20 = 63.
  - Reach&Grasp: 10 subject folders.
  - Rojas: S1–S6 + S7–S12 = 12.
- **Muscle counts:** Quesada EMG header = 12; NeBULA = 11; Lucchetti = 12; Reach&Grasp Cometa = 10 bipolar channels.

## Access notes (what blocked what)

- **figshare API and pages:** intermittent 403s. For NeBULA, Lucchetti, Rojas Part 3, Zhao and Melbourne, the licence was taken from the DataCite record the repository registered. ULTRA-MoCap (both items), MyoKi and Rojas Parts 1–2 were read directly from the figshare API.
- **HSBI:** the record and descriptor PDF now redirect to an HSBI login ("Access Manager"). The licence comes from DataCite. Subject and design details come from the HSBI descriptor text. Sensor hardware (#4) is unverified.
- **IEEE Xplore:** 403 for the Hyser paper. The interval is quoted from the paper text as indexed at doi.org (PhysioNet independently confirms two separate days).
- **Quesada methods paper** (10.1177/0278364925141488): not read (#28).
- **IEEE 9-target reaching and Patil** (#39): Charlie gave no DOI or URL, so the records could not be identified.

## Not checked (out of scope)

The "Not checked yet" list (U-Limb … NinaPro DB7–DB10), and the claim that no public dataset has all three (multi-day + upper-arm EMG + measured elbow angle).

## Appendix A: check script `fc_steps12_check.py`

```python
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
```

## Appendix B: fetcher `fetch.py`

```python
import urllib.request, json, os, sys, time
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) FactCheck/1.0","Accept":"application/json, text/html;q=0.9"}
os.makedirs("raw",exist_ok=True)
def get(name,url,accept=None):
    h=dict(UA)
    if accept: h["Accept"]=accept
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=40); b=r.read(); code=r.status
    except Exception as e:
        b=str(e).encode(); code=getattr(e,'code','ERR')
    open(f"raw/{name}","wb").write(b); print(name,code,len(b),url); return code,b
T=[l.split(None,1) for l in open(sys.argv[1]).read().splitlines() if l.strip()]
for n,u in T: get(n,u.strip()); time.sleep(4)
```
