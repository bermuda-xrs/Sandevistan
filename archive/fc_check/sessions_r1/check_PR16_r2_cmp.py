"""FC PR #16 round 2/3 (head fed38af): full rerun of the round-1 comparison (sections 1-7, unchanged logic) plus
section 8 (round-2 items). Compares my independent recomputation (check_PR16_r2_out.json) with the author's scored.json,
tables.md, docs/sd_stress.md, REPORT.md and the PR body; check every prose claim; exact bootstrap replication;
LeadStats.summarize on borderline studies; sensitivity sweep. SYNTHETIC. Read-only."""
import json, re, sys
import numpy as np
from scipy import stats
sys.argv = ["x"]
import check_PR16_r2 as C  # my own functions + raw arrays (no author code)
sys.path.insert(0, f"{C.REPO}/src")
from emg_onset_lead.harness import TrialResult
from emg_onset_lead.stats import LeadStats

B = "/workspace/fc_check/sessions_r1"
ME = json.load(open(f"{B}/check_PR16_r2_out.json"))
TH = json.load(open(f"{C.REPO}/results/sd_stress/scored.json"))
DOC = open(f"{C.REPO}/docs/sd_stress.md").read(); TAB = open(f"{C.REPO}/results/sd_stress/tables.md").read()
REP = open("/workspace/claude_sessions/9_sd-stress/REPORT.md").read(); BODY = open(f"{C.REPO}/pr16_body_r2.md").read()
DONE = open("/workspace/claude_sessions/9_sd-stress/DONE.txt").read()
CN = ["12/4/10", "8/6/10", "10/6/10", "12/6/10", "14/6/10", "16/6/10"]
P, Qn = 74.67, 68.67
mc = {(c["cfg"], c["rise"], c["lead"]): c for c in ME["cells"]}; tc = {(c["cfg"], c["rise"], c["lead"]): c for c in TH["cells"]}
mt = {(t["cfg"], t["lead"]): t for t in ME["true"]}; tt = {(t["cfg"], t["lead"]): t for t in TH["true"]}
flags = []
def chk(name, ok, detail=""):
    print(f"[{'OK ' if ok else 'BAD'}] {name}" + (f" :: {detail}" if detail else ""))
    if not ok: flags.append(name)

print("== 1. scored.json vs my recomputation (all 60 cells + 12 no-detector cells) ==")
d = dict(k=0, sweep=0, nct=0, check=0, miss=0); mx = dict(bias=0, med=0, sd=0, n80=0, lo=0, hi=0, mean=0, sdm=0, eff=0)
for key, m in mc.items():
    t = tc[key]
    for f, g in (("bias", "bias"), ("med", "median_err"), ("sd", "err_sd")): mx[f] = max(mx[f], abs(m[f] - t[g]))
    d["miss"] += (m["n_miss"], m["early"], m["late"]) != (t["n_miss"], t["n_early"], t["n_late"])
    for tag in ("raw", "unb"):
        a, b = m[tag], t[tag]; d["k"] += (a["k"], a["m"]) != (b["k"], b["m"])
        mx["mean"] = max(mx["mean"], abs(a["mean"] - b["mean"])); mx["sdm"] = max(mx["sdm"], abs(a["sd"] - b["sd"]))
        if "need" in a:
            na, nb = a["need"], b["need"]
            d["sweep"] += (na["ks"], na["ms"]) != (nb["ks"], nb["ms"]); d["nct"] += na["nct"] != nb["nct"]
            mx["eff"] = max(mx["eff"], abs(na["eff"] - nb["effect"]))
            if np.isfinite(na["n80"]) and nb["reachable"]:
                mx["n80"] = max(mx["n80"], abs(na["n80"] - nb["n80"]))
                mx["lo"] = max(mx["lo"], abs(na["lo"] / nb["lo"] - 1)); mx["hi"] = max(mx["hi"], abs(na["hi"] / nb["hi"] - 1))
                d["check"] += na["check"] != [nb["check"]["n"], nb["check"]["k"], nb["check"]["m"]]
for key, m in mt.items():
    t = tt[key]; d["k"] += (m["k"], m["m"]) != (t["k"], t["m"])
    if "need" in m:
        mx["n80"] = max(mx["n80"], abs(m["need"]["n80"] - t["need"]["n80"])); d["nct"] += m["need"]["nct"] != t["need"]["nct"]
        mx["lo"] = max(mx["lo"], abs(m["need"]["lo"] / t["need"]["lo"] - 1)); mx["hi"] = max(mx["hi"], abs(m["need"]["hi"] / t["need"]["hi"] - 1))
print("count mismatches:", d); print("max abs diffs:", {k: float(f"{v:.3g}") for k, v in mx.items()}, "(lo/hi are relative; my bootstrap seed differs)")
chk("scored.json counts identical", sum(d.values()) == 0)
chk("scored.json point estimates (bias, n80, effect) within 0.05", max(mx["bias"], mx["n80"], mx["eff"]) < 0.05)
chk("bootstrap CI ends within 8% with an independent seed", max(mx["lo"], mx["hi"]) < 0.08, f"{mx['lo']:.3f}/{mx['hi']:.3f}")
for i, (a, b) in enumerate(zip(ME["realised"], TH["realised"])):
    dd = max(abs(a[k] - b[k]) for k in ("subject", "session", "trial", "sd_mean", "lo", "hi", "design", "mean"))
    chk(f"realised {CN[i]} matches", dd < 1e-9, f"max diff {dd:.1e}")

print("\n== 2. exact replication of the author's bootstrap CI (their seed 20261123, nearest percentile, my fit) ==")
for ci, r, tag in ((0, 10, "raw"), (5, 40, "raw"), (1, 10, "unb")):
    li = 0; x = C.lead(ci, C.RISES.index(r), li)
    if tag == "unb": x = x - mc[(ci, r, P)]["bias"]
    m, q = C.subj(x); C.NBOOT = 1000
    n = C.need(m, q, seed=20261123, theirs=True); t = tc[(ci, r, P)][tag]["need"]
    chk(f"{CN[ci]} {r} ms {tag}: lo/hi {n['lo']:.2f}/{n['hi']:.2f} vs author {t['lo']:.2f}/{t['hi']:.2f}",
        abs(n["lo"] - t["lo"]) < 0.06 and abs(n["hi"] - t["hi"]) < 0.06)

print("\n== 3. LeadStats.summarize on borderline studies (|my lower bound - gate| < 0.3 ms) ==")
nb = mism = 0
for (ci, r, L) in [(0, 10, P), (1, 10, P), (5, 40, P), (1, 10, Qn), (3, 20, Qn)]:
    li = C.LEADS.index(L); x = C.lead(ci, C.RISES.index(r), li); m, q = C.subj(x)
    M = m.reshape(1000, 16); lb = M.mean(1) - stats.t.ppf(0.95, 15) * M.std(1, ddof=1) / 4
    for s in np.flatnonzero(np.abs(lb - C.G) < 0.3)[:40]:
        v = x[s * 16:(s + 1) * 16]
        res = [TrialResult(f"S{i}", f"S{i}-D{j}", f"T{k}", np.nan, np.nan, float(v[i, j, k]), float(v[i, j, k]) - C.G)
               for i in range(16) for j in range(3) for k in range(10)]
        ref = bool(LeadStats.summarize(res, n_boot=1, planned=(16, 3))["pass"]); mine = bool(C.gate(m[s * 16:(s + 1) * 16], q[s * 16:(s + 1) * 16], 16)[0])
        nb += 1; mism += ref != mine
chk(f"my gate == LeadStats.summarize on {nb} borderline studies", mism == 0, f"{mism} mismatches")

print("\n== 4. docs/sd_stress.md tables vs my values ==")
def table(md, title):
    i = md.index(title); rows = []
    for line in md[i:].splitlines()[1:]:
        if line.startswith("|") and not line.startswith("|---"): rows.append([c.strip() for c in line.strip("|").split("|")])
        elif rows and not line.startswith("|"): break
    return rows[1:]
def fneed(n):
    if not (np.isfinite(n["n80"]) and n["eff"] > 0): return "not reachable"
    return f"{n['n80']:.1f} ({n['lo']:.1f}–{n['hi']:.1f})"
sumspec = [("Summary: Power at 16 subjects, with bias", lambda c, r: f"{mc[(c, r, P)]['raw']['k'] / 1000:.3f}", None),
           ("Summary: Power at 16 subjects, bias removed", lambda c, r: f"{mc[(c, r, P)]['unb']['k'] / 1000:.3f}", lambda c: f"{mt[(c, P)]['k'] / 1000:.3f}"),
           ("Summary: Subjects for 0.8 power, with bias", lambda c, r: fneed(mc[(c, r, P)]['raw']['need']), None),
           ("Summary: Subjects for 0.8 power, bias removed", lambda c, r: fneed(mc[(c, r, P)]['unb']['need']), lambda c: fneed(mt[(c, P)]['need'])),
           ("Summary: False pass at 68.67 ms, with bias", lambda c, r: f"{mc[(c, r, Qn)]['raw']['k'] / 1000:.3f}", None),
           ("Summary: False pass at 68.67 ms, bias removed", lambda c, r: f"{mc[(c, r, Qn)]['unb']['k'] / 1000:.3f}", lambda c: f"{mt[(c, Qn)]['k'] / 1000:.3f}")]
for src, md in (("docs", DOC), ("tables.md", TAB)):
    for title, f, g in sumspec:
        rows = table(md, title); bad = []
        for ci, row in enumerate(rows):
            for ri, r in enumerate(C.RISES):
                mine = f(ci, r); got = row[1 + ri]
                if "Subjects" in title and mine != "not reachable":  # CI ends come from a different bootstrap seed
                    ok = got.split(" ")[0] == mine.split(" ")[0]
                else: ok = got == mine
                if not ok: bad.append((CN[ci], r, got, mine))
            if g: 
                mine = g(ci); got = row[-1]
                if not ((got.split(" ")[0] == mine.split(" ")[0]) if "Subjects" in title else got == mine): bad.append((CN[ci], "no det", got, mine))
        chk(f"{src}: {title}", not bad, str(bad[:4]))
rows = table(DOC, "Realised spread of the true leads"); bad = []
for ci, row in enumerate(rows):
    v = ME["realised"][ci]
    mine = [f"{v['subject']:.2f}", f"{v['session']:.2f}", f"{v['trial']:.2f}", f"{v['sd_mean']:.2f} ({v['lo']:.2f}–{v['hi']:.2f})", f"{v['design']:.2f}", f"{v['mean']:+.3f}"]
    if row[1:] != mine: bad.append((row, mine))
chk("docs: realised spread table", not bad, str(bad))
rows = table(DOC, "Detector error, detected - true lead"); bad = []
for row in rows:
    r = int(row[0].split()[0]); L = float(row[1]); m = mc[(1, r, L)]
    mine = [f"{m['bias']:+.2f}", f"{m['med']:+.2f}", f"{m['sd']:.2f}", f"{m['n_miss']}/480000", str(m["early"]), str(m["late"])]
    if row[2:] != mine: bad.append((row, mine))
chk("docs: detector error table (design config)", not bad, str(bad))
dev = {f: max(abs(mc[(c, r, L)][f] - mc[(1, r, L)][f]) for c in range(6) for r in C.RISES for L in (P, Qn)) for f in ("bias", "med", "sd")}
chk("docs: 'other configs differ by at most 0.01 ms' (bias, median, SD)", max(dev.values()) <= 0.01, str({k: round(v, 4) for k, v in dev.items()}))
same = all((mc[k]["n_miss"], mc[k]["early"], mc[k]["late"]) == (87, 13, 1) for k in mc)
chk("87 missed / 13 early / 1 late in every cell", same)
b = [c["bias"] for c in ME["cells"]]
rng = "; ".join(f"{r} ms {min(c['bias'] for c in ME['cells'] if c['rise'] == r):+.2f} to {max(c['bias'] for c in ME['cells'] if c['rise'] == r):+.2f}" for r in C.RISES)
chk("docs: bias range sentence", rng in DOC and f"(all cells {min(b):+.2f} to {max(b):+.2f})" in DOC, rng)

print("\n== 5. prose claims ==")
def fish(k1, k2): return stats.fisher_exact([[k1, 1000 - k1], [k2, 250 - k2]])[1]
row12 = {"power": {10: 209, 20: 167, 30: 100, 40: 59, 80: 3}, "fp": {10: 12, 20: 6, 30: 0, 40: 0, 80: 0}}
ps = {(lab, r): fish(mc[(1, r, L)]["raw"]["k"], row12[lab][r]) for lab, L in (("power", P), ("fp", Qn)) for r in C.RISES}
mn = min(ps, key=ps.get); print("Fisher p:", {f"{k[0]} {k[1]}": round(v, 3) for k, v in ps.items()})
chk("Fisher p range 0.11-1.00, smallest = false pass 20 ms", round(ps[mn], 2) == 0.11 and mn == ("fp", 20) and round(max(ps.values()), 2) == 1.0)
dirs = [mc[(1, r, P)]["raw"]["k"] / 1000 - row12["power"][r] / 250 for r in C.RISES]
print("power here minus row-12 doc, by rise:", [round(v, 3) for v in dirs], "| all lower:", all(v < 0 for v in dirs))
print("8/6/10 10 ms raw power", mc[(1, 10, P)]["raw"]["k"], "CP", C.cp(mc[(1, 10, P)]["raw"]["k"], 1000))
t0 = mt[(0, P)]; print("12/4/10 no detector power", t0["k"], "CP", [round(v, 3) for v in C.cp(t0["k"], 1000)])
chk("12/4/10 no-detector 0.610 (0.579-0.640)", t0["k"] == 610 and [round(v, 3) for v in C.cp(610, 1000)] == [0.579, 0.64])
e80 = [mc[(c, 80, P)]["raw"]["need"]["eff"] for c in range(6)]
print("80 ms with-bias mean lead minus gate by config:", [round(v, 3) for v in e80])
chk("80 ms: 1.87 ms below gate at 12/4/10; 1.85-1.92 over configs", round(-e80[0], 2) == 1.87 and round(-max(e80), 2) == 1.85 and round(-min(e80), 2) == 1.92)
nct_u = mc[(0, 10, P)]["unb"]["need"]["nct"]; nct_t = mt[(0, P)]["need"]["nct"]
print("12/4/10 nct (bias removed 10 ms, no detector):", nct_u, nct_t)
chk("'noncentral-t 28 here' at 12/4/10 bias removed", nct_u == 28)
pw = {c: [mc[(c, r, P)]["unb"]["k"] / 1000 for r in C.RISES] + [mt[(c, P)]["k"] / 1000] for c in range(6)}
nn = {c: [mc[(c, r, P)]["unb"]["need"]["n80"] for r in C.RISES] for c in range(6)}
spread_p = max(max(v[:5]) - min(v[:5]) for v in pw.values()); spread_n = max(max(v) - min(v) for v in nn.values())
vs_nd = max(abs(x - v[5]) for v in pw.values() for x in v[:5])
arg = max(((c, r, abs(pw[c][i] - pw[c][5])) for c in range(6) for i, r in enumerate(C.RISES)), key=lambda z: z[2])
print(f"bias removed: max power spread over rises {spread_p:.3f}; max n80 spread {spread_n:.2f}; max |power - no-detector| {vs_nd:.3f} at {CN[arg[0]]} {arg[1]} ms")
chk("'same at every rise to within 0.01 in power and 0.5 subjects'", spread_p <= 0.01 and spread_n <= 0.5 + 1e-9, f"{spread_p:.3f}, {spread_n:.2f}")
chk("'within 0.01 of the no-detector values'", vs_nd <= 0.01 + 1e-12, f"max {vs_nd:.3f} at {CN[arg[0]]} {arg[1]} ms")
fpb = [mc[(c, r, Qn)]["raw"]["k"] / 1000 for c in range(6) for r in C.RISES]; fpu = [mc[(c, r, Qn)]["unb"]["k"] / 1000 for c in range(6) for r in C.RISES]
chk("false pass with bias 0.000-0.036", (min(fpb), max(fpb)) == (0.0, 0.036)); chk("false pass bias removed 0.038-0.048", (min(fpu), max(fpu)) == (0.038, 0.048))
print("16/6/10 bias-removed FP max", max(mc[(5, r, Qn)]["unb"]["k"] for r in C.RISES), "CP", [round(v, 3) for v in C.cp(48, 1000)])
cps_hi = [C.cp(mc[(c, r, Qn)]["unb"]["k"], 1000)[1] for c in range(6) for r in C.RISES]
print(f"bias-removed FP: CP upper > 0.05 in {sum(h > 0.05 for h in cps_hi)} of 30 cells; max upper {max(cps_hi):.3f}; min upper {min(cps_hi):.4f}")
cpb_hi = [C.cp(mc[(c, r, Qn)]["raw"]["k"], 1000)[1] for c in range(6) for r in C.RISES]
print(f"with-bias FP: CP upper > 0.05 in {sum(h > 0.05 for h in cpb_hi)} of 30 cells; max upper {max(cpb_hi):.4f}")
chk("docs: 'intervals include 0.05 at the larger SDs' (bias removed)", not all(h > 0.05 for h in cps_hi[:10]), "they include 0.05 in every cell, incl. 12/4/10 and 8/6/10")
fpt = [mt[(c, Qn)]["k"] for c in range(6)]; print("no-detector false pass k by config:", fpt, "pooled over configs (paired, not independent)")
ratio = []
for c in range(6):
    for r in C.RISES[:4]:
        for tag in ("raw", "unb"):
            n = mc[(c, r, P)][tag]["need"]; ratio.append((n["nct"] / n["n80"] - 1, CN[c], r, tag, n["nct"], round(n["n80"], 1)))
    n = mt[(c, P)]["need"]; ratio.append((n["nct"] / n["n80"] - 1, CN[c], "nodet", "true", n["nct"], round(n["n80"], 1)))
print("nct/fit - 1: min", [round(ratio_ := min(ratio)[0], 4)] + list(min(ratio)[1:]), "max", [round(max(ratio)[0], 4)] + list(max(ratio)[1:]))
neg = [x for x in ratio if x[0] < 0.01]
chk("'noncentral-t counts are 1% to 10% above the fit'", not neg and max(ratio)[0] <= 0.105, f"{len(neg)} cells below +1%: " + "; ".join(f"{x[1]} {x[2]} {x[3]} nct {x[4]} vs fit {x[5]} ({100 * x[0]:+.1f}%)" for x in sorted(neg)[:6]))
big = max(ratio, key=lambda z: z[4]); print("largest nct:", big[1:])
chk("largest nct 368 vs 335 at 16/6/10 40 ms", big[4] == 368 and big[1] == "16/6/10" and big[2] == 40)
chkp = [mc[(c, r, P)][t]["need"]["check"] for c in range(6) for r in C.RISES for t in ("raw", "unb") if "check" in mc[(c, r, P)][t]["need"]]
pp = [k / m for _, k, m in chkp]; print(f"power at ceil(n): {min(pp):.3f}-{max(pp):.3f} over {len(pp)} cells")
chk("power at ceil(n) 0.75-0.85", round(min(pp), 2) >= 0.75 and round(max(pp), 2) <= 0.85)
mx80 = max(n for c in range(6) for r in C.RISES for t in ("raw", "unb") if np.isfinite(n := mc[(c, r, P)][t]["need"]["n80"]))
chk("largest fitted count 335.1, none above 512", round(mx80, 1) == 335.1)
chk("31 studies at n=512; 47 at ceil(335.1)", 16000 // 512 == 31 and 16000 // int(np.ceil(mx80)) == 47)
chi = []
for c in range(6):
    for r in C.RISES:
        for t in ("raw", "unb"):
            n = mc[(c, r, P)][t]["need"]
            if n["b"] is None or n["eff"] <= 0: continue
            pr = np.clip(stats.norm.cdf(n["b"][0] + n["b"][1] * np.sqrt(C.GRID)), 1e-12, 1 - 1e-12)
            ks, ms = np.array(n["ks"]), np.array(n["ms"]); chi.append(stats.chi2.sf(np.sum((ks - ms * pr) ** 2 / (ms * pr * (1 - pr))), 18))
chk(f"chi2 p<0.01 in 0 of 54 fits", len(chi) == 54 and sum(p < 0.01 for p in chi) == 0, f"{sum(p < 0.01 for p in chi)} of {len(chi)}; min p {min(chi):.3f}")
binf = sum(mc[(c, r, P)][t]["need"].get("boot_inf", 0) for c in range(6) for r in C.RISES for t in ("raw", "unb"))
chk("0 non-rising bootstrap fits (my bootstrap)", binf == 0)
chk("no subject without usable trials", all(mc[k][t]["nsubj_missing"] == 0 for k in mc for t in ("raw", "unb")))
chk("max missed fraction 0.00018", f"{87 / 480000:.5f}" == "0.00018")
print("\n-- count vs variance of a subject mean (bias removed, 10 ms; 6/10 sweep) --")
for c in range(1, 6):
    sdm = ME["realised"][c]["sd_mean"]; n = nn[c][0]
    print(f"{CN[c]}: n80 {n:.1f}, sd_mean {sdm:.2f}, n80/sd_mean^2 {n / sdm**2:.4f}, n80/subject SD^2 {n / C.CFG[c][0]**2:.4f}")
print("\n-- session-4 analytic 28 at 12/4/10 (power 0.582 at 16) --")
s4 = open("/workspace/claude_sessions/4_published-variance/REPORT.md").read()
print([l for l in s4.splitlines() if "Recommended 12/4/10" in l])
print("my nct at SD 12.37, effect 6:", C.nct_n(6.0, 12.37), "| at design 12.356:", C.nct_n(6.0, 12.355835))

print("\n== 6. cross-document number agreement (REPORT.md, PR body, DONE.txt, docs) ==")
nums = {"power_124": [f"{mc[(0, r, P)]['raw']['k'] / 1000:.3f}" for r in C.RISES],
        "n80_124_10": fneed(mc[(0, 10, P)]["raw"]["need"]).split(" ")[0], "n80_124_20": fneed(mc[(0, 20, P)]["raw"]["need"]).split(" ")[0]}
print(nums)
for name, txt in (("REPORT", REP), ("PR body", BODY), ("DONE", DONE)):
    chk(f"{name}: 12/4/10 power string", " / ".join(nums["power_124"]) in txt or "/".join(nums["power_124"]) in txt.replace(" / ", "/")
        or "| 12/4/10 | " + " | ".join(nums["power_124"]) + " |" in txt)
    chk(f"{name}: 28.8 (27.4-32.1) and 43.9 (40.5-49.1)", "28.8 (27.4-32.1)" in txt and "43.9 (40.5-49.1)" in txt)
chk("PR body: bias range -0.26 to -7.95", "-0.26 to -7.95" in BODY, f"all-cell range is {min(b):+.2f}..{max(b):+.2f}; design config {mc[(1, 10, P)]['bias']:+.2f}..{mc[(1, 80, P)]['bias']:+.2f}")
chk("PR body: bias removed 0.832 to 0.406, 15.1 to 46.5", "0.832 to 0.406" in BODY and "15.1 to 46.5" in BODY)
chk("PR body: Fisher p >= 0.11", "p >= 0.11" in BODY)
chk("PR body: 0.610 with no detector", "0.610 even with no detector" in BODY)
chk("REPORT: 12/4/10 bias removed 0.597-0.606, 26.5-26.6",
    (min(pw[0][:5]), max(pw[0][:5])) == (0.597, 0.606) and (round(min(nn[0]), 1), round(max(nn[0]), 1)) == (26.5, 26.6))
print(f"REPORT: 'no-detector 12/4/10 ... 26.3 (25.1-29.3)': mine {fneed(mt[(0, P)]['need'])} (CI from my seed); author {tt[(0, P)]['need']['n80']:.1f} ({tt[(0, P)]['need']['lo']:.1f}-{tt[(0, P)]['need']['hi']:.1f})")
r124, r86 = ME["realised"][0], ME["realised"][1]
chk("REPORT: realised 12.40 (12.27-12.54) design 12.36; 8.93 (8.84-9.03) design 8.91",
    f"{r124['sd_mean']:.2f} ({r124['lo']:.2f}-{r124['hi']:.2f})" == "12.40 (12.27-12.54)" and f"{r124['design']:.2f}" == "12.36"
    and f"{r86['sd_mean']:.2f} ({r86['lo']:.2f}-{r86['hi']:.2f})" == "8.93 (8.84-9.03)" and f"{r86['design']:.2f}" == "8.91")
print("code constants: ROW12_DOC in sd_stress.py vs docs/row12_power_sim.md table:")
src = open(f"{C.REPO}/scripts/sd_stress.py").read(); r12 = open(f"{C.REPO}/docs/row12_power_sim.md").read()
rows = table(r12, "Baseline five-row table"); docv = {int(r[0].split()[0]): (int(r[1].split("/")[0]), int(r[2].split("/")[0])) for r in rows}
chk("ROW12_DOC constants == row-12 doc table", all(docv[r] == (row12["power"][r], row12["fp"][r]) for r in C.RISES) and "{10: 209, 20: 167, 30: 100, 40: 59, 80: 3}" in src)
chk("row-12 doc: 14.7 (12.4-16.8) and about 17 at 10 ms", "**14.7 (12.4-16.8)**" in r12 and "about **17 subjects at 10 ms" in r12)

print("\n== 7. sensitivity sweep (point estimates; shift = change of the true margin, applied to detected leads) ==")
for delta in (-1.0, -0.5, 0.0, 0.5, 1.0, 2.0, 3.0, 4.0):
    row = []
    for ci, r, tag in ((0, 10, "raw"), (0, 10, "nodet"), (1, 10, "raw"), (1, 20, "raw"), (0, 80, "raw")):
        x = (P + C.OFF[:, ci]) if tag == "nodet" else C.lead(ci, C.RISES.index(r), 0)
        m, q = C.subj(x + delta); row.append(f"{CN[ci]} {r if tag != 'nodet' else 'nodet'}: {C.gate_fast(m, q, 16).mean():.3f}")
    print(f"margin {6 + delta:4.1f} ms | power@16 " + " | ".join(row))
print("-- probit fit choices for n80 (with bias; author CI in brackets) --")
for ci, r in ((0, 10), (1, 10), (5, 40), (0, 40)):
    n = mc[(ci, r, P)]["raw"]["need"]; ks, ms = np.array(n["ks"]), np.array(n["ms"]); g = np.array(C.GRID, float)
    out = {}
    for lab, sel in (("all", g > 0), ("n<=64", g <= 64), ("n>=16", g >= 16), ("n in 0.2-0.98 power", (ks / ms > 0.2) & (ks / ms < 0.98))):
        if sel.sum() < 2: out[lab] = None; continue
        x = np.sqrt(g[sel]); kk, mm = ks[sel].astype(float), ms[sel].astype(float)
        from scipy import optimize
        bb = optimize.minimize(C.nll, [-3, 1], args=(x, kk, mm), method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000)).x
        out[lab] = round(C.n80(bb), 1)
    lg = optimize.minimize(lambda b: -np.sum(ks * np.log(np.clip(1 / (1 + np.exp(-(b[0] + b[1] * np.sqrt(g)))), 1e-15, 1)) + (ms - ks) * np.log(np.clip(1 - 1 / (1 + np.exp(-(b[0] + b[1] * np.sqrt(g)))), 1e-15, 1))), [-3, 1], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=20000)).x
    out["logit"] = round(float(((np.log(4) - lg[0]) / lg[1]) ** 2), 1)
    t = tc[(ci, r, P)]["raw"]["need"]; print(f"{CN[ci]} {r} ms: {out} [author {t['n80']:.1f} ({t['lo']:.1f}-{t['hi']:.1f})]")


print("\n== 8. round-2 items (text of fed38af docs / tables.md / sensitivity.md / PR body / REPORT) ==")
SEN = open(f"{C.REPO}/results/sd_stress/sensitivity.md").read()
docs_flat = DOC.replace("\n", " ")
# 8a Claim checks section, recomputed from my cells
grp = {"with bias": [mc[(c, r, Qn)]["raw"]["k"] for c in range(6) for r in C.RISES],
       "bias removed": [mc[(c, r, Qn)]["unb"]["k"] for c in range(6) for r in C.RISES],
       "no detector": [mt[(c, Qn)]["k"] for c in range(6)]}
for name, ks in grp.items():
    ups = [C.cp(k, 1000)[1] for k in ks]
    line = (f"- False pass at 68.67 ms, {name}: {len(ks)} cells, point {min(ks) / 1000:.3f}-{max(ks) / 1000:.3f}, "
            f"CP upper bound {min(ups):.4f}-{max(ups):.4f}; upper bound above 0.05 in {sum(u > 0.05 for u in ups)} of {len(ups)} cells.")
    chk(f"Claim checks FP {name}: '{line[2:]}' in tables.md", line in TAB)
gaps = [(abs(mt[(c, P)]["k"] - mc[(c, r, P)]["unb"]["k"]) / 1000, CN[c], r) for c in range(6) for r in C.RISES]
g = max(gaps); chk(f"Claim checks gap {g[0]:.3f} ({g[1]}, {g[2]} ms)", f"largest gap {g[0]:.3f} ({g[1]}, {g[2]} ms rise)" in TAB)
for name, cells in (("with bias", [mc[(c, r, P)]["raw"]["need"] for c in range(6) for r in C.RISES]),
                    ("bias removed", [mc[(c, r, P)]["unb"]["need"] for c in range(6) for r in C.RISES]),
                    ("no detector", [mt[(c, P)]["need"] for c in range(6)])):
    q = [d["nct"] / d["n80"] for d in cells if d["eff"] > 0 and d["nct"] and np.isfinite(d["n80"])]
    line = f"- Noncentral-t count over fitted count, {name}: {len(q)} cells, {(min(q) - 1) * 100:+.1f}% to {(max(q) - 1) * 100:+.1f}%."
    chk(f"Claim checks nct {name}: {line[40:]}", line in TAB)
chk("Claim checks detector dev 0.006/0.013/0.004 ms", f"mean error {dev['bias']:.3f} ms, median error {dev['med']:.3f} ms, error SD {dev['sd']:.3f} ms" in TAB,
    f"{dev['bias']:.4f}/{dev['med']:.4f}/{dev['sd']:.4f}")
# 8b corrected prose
chk("docs: 'within 0.013 of the no-detector power (largest gap 12/4/10, 40 ms rise'", "within 0.013 of the no-detector power (largest gap 12/4/10, 40 ms rise" in DOC)
chk("docs: old 'within 0.01 of the no-detector values' gone", "within 0.01 of the no-detector values" not in DOC)
chk("docs: nct '+0.6% to +9.8%'", "+0.6% to +9.8% above the fit" in DOC and "1% to 10% above the fit" not in DOC)
chk("docs: detector header 0.006 mean / 0.013 median / 0.004 SD", "at most 0.006 ms in the mean, 0.013 ms in the median and 0.004 ms in the SD" in DOC and "differ by at most 0.01 ms)" not in DOC)
chk("docs: false-pass reworded (bias removed 0.0518-0.0631 all 30, consistent, not shown <=0.05)",
    "0.0518-0.0631 in **all 30 cells**" in DOC and "do not show a rate at or below 0.05" in DOC and "False pass stays at or below nominal" not in DOC)
chk("docs: no-detector FP 0.0529-0.0598 in all 6", "no detector: 0.0529-0.0598 in all 6" in DOC)
chk("PR body: FP wording (<=0.0495 shown; 0.0518-0.0631 consistent, not shown)", "at most 0.0495 in all 30 cells" in BODY and "0.0518-0.0631 in all 30 cells" in BODY and "does not show <= 0.05" in BODY)
chk("PR body: old 'False pass is at or below nominal at every SD' gone", "False pass is at or below nominal" not in BODY)
# 8c smoke run disclosure
sm = json.load(open("/workspace/claude_sessions/9_sd-stress/scratch/smoke.json"))
chk("smoke.json: 8 studies, ids 900000-, head afafe8b, same configs and grid as c818622",
    sm["n_studies"] == 8 and sm["first"] == 900000 and sm["sim_head"][0].startswith("afafe8b")
    and [tuple(c) for c in sm["configs"]] == C.CFG and sm["n_grid"] == C.GRID)
chk("docs/PR body/REPORT disclose smoke run (900000-900007, afafe8b)", all("900000-900007" in t and "afafe8b" in t for t in (DOC, BODY, REP)))
chk("docs: heading no longer 'fixed before any result existed'", "fixed before any result existed" not in DOC and "fixed before the 1000-study run" in DOC)
# 8d session-4 caveats vs S4_verdict
S4V = open(f"{B}/S4_verdict.md").read()
for a, b in (("midrange 10.85 ms, median 11.45 ms", "midrange **10.85**, median **11.45**"), ("about 11.3 ms", "pure ≈ 11.3 ms"),
             ("(2.3-4.9 ms)", "2.3–4.9 ms"), ("0.74, which fits 8/6/10 (0.72), not 12/4/10 (0.505)", "0.505"), ("keeping 6 ms costs nothing", "Keeping 6 costs nothing")):
    chk(f"S4 caveat quoted in docs: '{a}' (S4_verdict has '{b}')", a in DOC and b in S4V)
chk("docs: 12/4/10 vs 12/6/10 0.569 vs 0.555 matches data", f"{mc[(0, 10, P)]['raw']['k'] / 1000:.3f} against {mc[(3, 10, P)]['raw']['k'] / 1000:.3f}" in DOC)
# 8e DIAG unconfirmed
diag = [l for l in REP.splitlines() if "DIAG.md" in l and "accepted" in l]
chk("REPORT: every line that says DIAG.md was accepted also says UNCONFIRMED", bool(diag) and all("UNCONFIRMED" in l for l in diag), f"{len(diag)} line(s)")
chk("docs/PR body: no unqualified 'accepted by Charlie'", "accepted by Charlie" not in DOC and "accepted by Charlie" not in BODY)
# 8f sensitivity.md fully recomputed with my gate
bad = []; ncell = 0
for line in SEN.splitlines():
    if not line.startswith("| ") or line.startswith("| SD") : continue
    f = [x.strip() for x in line.strip("|").split("|")]; ci = CN.index(f[0])
    base = (P + C.OFF[:, ci]) if f[1] == "no detector" else C.lead(ci, C.RISES.index(int(f[1].split()[0])), 0)
    for mg, cell in zip((5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0), f[2:]):
        m, q = C.subj(base + (mg - 6.0)); k = int(C.gate_fast(m, q, 16).sum()); lo, hi = C.cp(k, 1000); ncell += 1
        mine = f"{k}/1000 = {k / 1000:.3f} ({lo:.3f}–{hi:.3f})"
        if cell != mine: bad.append((f[0], f[1], mg, cell, mine))
chk(f"sensitivity.md: all {ncell} cells recomputed by my gate", not bad and ncell == 6 * 6 * 8, str(bad[:3]))
at6 = all(f"{mc[(c, r, P)]['raw']['k']}/1000" in SEN for c in range(6) for r in C.RISES)
chk("sensitivity at 6.0 ms reproduces the main power tables", at6)
def sens(ci, row, mg):
    base = (P + C.OFF[:, ci]) if row == "nodet" else C.lead(ci, C.RISES.index(row), 0)
    m, q = C.subj(base + (mg - 6.0)); return int(C.gate_fast(m, q, 16).sum())
v = {(ci, row, mg): sens(ci, row, mg) for ci in (0, 1) for row in (10, "nodet") for mg in (5.5, 6.0, 7.5, 8.0, 9.0)}
print("my sensitivity points:", {f"{CN[k[0]]} {k[1]} {k[2]}": x for k, x in v.items()})
chk("docs: 8/6/10 0.807 (0.781-0.831) at 6 ms, 0.738 (0.710-0.765) at 5.5 ms",
    v[(1, 10, 6.0)] == 807 and v[(1, 10, 5.5)] == 738 and "0.807 (0.781-0.831)" in DOC and "0.738 (0.710-0.765)" in DOC
    and [round(x, 3) for x in C.cp(738, 1000)] == [0.71, 0.765])
chk("docs: 12/4/10 with bias 0.796 (0.770-0.821) at 8 ms, 0.871 at 9 ms; no detector 0.811 at 8 ms",
    v[(0, 10, 8.0)] == 796 and v[(0, 10, 9.0)] == 871 and v[(0, "nodet", 8.0)] == 811 and "0.796 (0.770-0.821) at an 8 ms margin and 0.871 at 9 ms; with no detector 0.811 at 8 ms" in DOC)
cross_nd = [mg for mg in (5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0) if sens(0, "nodet", mg) >= 800][0]
print(f"12/4/10 no detector first margin with power >= 0.8: {cross_nd} ms (7.5 ms: {sens(0, 'nodet', 7.5)}/1000)")
chk("docs/PR body: '12/4/10 crosses / reaches 0.8 between 8 and 9 ms' holds for every 12/4/10 row incl. no detector",
    cross_nd > 8.0, f"no-detector row crosses between 7.5 and 8 ms ({sens(0, 'nodet', 7.5)} -> {v[(0, 'nodet', 8.0)]}); the 8-9 ms statement is for the 10 ms with-bias row only")
chk("docs: 'This PR does not claim the design reaches 0.8'", "This PR does not claim the design reaches 0.8" in DOC)
# 8g stale or new text
stale = [l[:90] for l in REP.splitlines() if any(x in l for x in ("NOT PUSHED", "not available until pushed", "blocked on the token"))]
chk("REPORT: no stale pre-push status lines", not stale, "; ".join(stale))
chk("PR body test count 230 passed, 7 xfailed", "230 passed, 7 xfailed" in BODY)
print("\nFLAGS:", flags)
