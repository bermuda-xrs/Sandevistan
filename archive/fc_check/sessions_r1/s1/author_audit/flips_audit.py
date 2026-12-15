"""SYNTHETIC. test_pass_fail_flips (16x3x4, seed 0, true 40/62/120 -> fail/fail/pass) under the three
SyntheticSource variants from seed_audit.py. Usage: python3 -E -P flips_audit.py <tree>"""
import sys, os, json
sys.argv = sys.argv[:2]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_audit.py")).read().split("out = {}")[0])
res = {}
for name, cls in V.items():
    for tl in (40.0, 62.0, 120.0):
        s = LeadStats.summarize(Harness.run(cls(n_subjects=16, n_sessions=3, n_trials=4, seed=0, true_lead_ms=tl)),
                                n_boot=200)
        res[f"{name}_{tl}"] = dict(passed=bool(s["pass"]), lb=s["pooled"]["lower_bound_ms"])
        print(name, tl, res[f"{name}_{tl}"], flush=True)
json.dump(res, open("flips_audit.json", "w"), indent=1); print("FLIPSDONE")
