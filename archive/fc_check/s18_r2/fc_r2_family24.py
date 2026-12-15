"""FC r2: multiplicity if both task aggregations are counted as tests run (24 Spearman tests)."""
import json, numpy as np
o = json.load(open("fc_out/fc_r2_on_author_outputs.json"))
names, ps = [], []
for a in ("mean", "median"):
    for k, v in o[f"trend_task_{a}"].items(): names.append(f"{k}|{a}"); ps.append(v["p"])
ps = np.array(ps); idx = np.argsort(ps); adj = np.empty(len(ps)); run = 0
for r, i in enumerate(idx): run = max(run, min(1, (len(ps) - r) * ps[i])); adj[i] = run
res = {n: (p, round(float(h), 4), round(float(min(1, p * 24)), 4)) for n, p, h in zip(names, ps, adj)}
for n in ("S6_rms_dlog|mean", "S6_mmd2|mean", "S6_rms_dlog|median"): print(n, "p, Holm24, Bonf24:", res[n])
json.dump(res, open("fc_out/fc_r2_family24.json", "w"), indent=1)
