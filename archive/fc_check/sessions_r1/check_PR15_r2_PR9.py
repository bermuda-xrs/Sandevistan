"""FC PR #15 round 2/3, #9 part at head 8210348: (A) numcheck OK + --write leaves tree clean + 44 tests in a scratch archive;
(B) JSON 2d78cbd->head: only added keys, no existing value changed; (C) independent recompute of the new numbers
(p_study_contact_ut, data rate, 47.95 label) with scipy/pint from the JSON inputs; (D) plan text checks for the 5 nits.
SYNTHETIC. Read-only (scratch archive in /tmp)."""
import json, subprocess, tempfile, os, re
import numpy as np, pint
from scipy.stats import norm
U = pint.UnitRegistry()
R = "/workspace/fc_check/sessions_r1/src_PR15_r2/repo"
git = lambda *a: subprocess.run(["git", "-C", R, *a], capture_output=True, text=True, check=True).stdout
print("== A. numcheck in scratch archive at 8210348")
tmp = tempfile.mkdtemp(prefix="fc15r2_pr9_")
subprocess.run(f"git -C {R} archive 8210348 | tar -x -C {tmp}", shell=True, check=True)
subprocess.run(["git", "init", "-q"], cwd=tmp); subprocess.run("git add -A && git -c user.email=f@x -c user.name=f commit -qm s", shell=True, cwd=tmp)
for args in (["scripts/ba15_numcheck.py"], ["scripts/ba15_numcheck.py", "--write"]):
    r = subprocess.run(["python3", *args], cwd=tmp, capture_output=True, text=True)
    print(" ", " ".join(args), "rc", r.returncode, "| tail:", r.stdout.strip().splitlines()[-1:] , r.stderr.strip()[-200:])
print("  git status after --write:", repr(subprocess.run(["git", "status", "--porcelain"], cwd=tmp, capture_output=True, text=True).stdout))
r = subprocess.run(["python3", "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_ba15_numcheck.py"], cwd=tmp, capture_output=True, text=True, env=dict(os.environ, PYTHONPATH="src"))
print("  numcheck tests:", r.stdout.strip().splitlines()[-1])
print("\n== B. JSON 2d78cbd -> head")
a, b = json.loads(git("show", "2d78cbd:docs/ba15_numbers.json")), json.loads(git("show", "8210348:docs/ba15_numbers.json"))
def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, p + "/" + k)
    else: yield p, o
fa, fb = dict(flat(a)), dict(flat(b))
print("  removed keys:", sorted(set(fa) - set(fb)))
print("  added keys:", sorted(set(fb) - set(fa)))
print("  changed values:", [k for k in fa if k in fb and fa[k] != fb[k]])
print("\n== C. independent recompute")
s = b["syn"]; rig = s["hw"]["rig"]; ut = s["hw"]["budget"]["u_t_ms"]; sd = s["fc_sd"]; lo = s["lo"]; N0 = 59
for lab, mu in (("nominal hold", s["fc_mean"]), ("zero hold", s["mean_h0"])):
    pc = norm.sf(rig["t_stop_gov"], mu, sd)
    for tag, edge in (("edge", lo), ("edge-U_t", lo - ut)):
        pdr = norm.sf(edge, mu, sd)
        # exact: P(first DROP among 59 is a stop contact) = sum_k (1-pd)^(k-1) * pc, k=1..59
        ex = sum((1 - pdr) ** (k - 1) * pc for k in range(1, N0 + 1))
        print(f"  {lab:12s} {tag:9s}: mu {mu:.4f} edge {edge:.5f} pd {pdr:.6f} pc {pc:.6f} -> P(study ends on contact) {ex:.6f} ({100*ex:.2f} %)"
              f" | JSON {s['feas']['contact'][lab]['p_study_contact' + ('_ut' if tag != 'edge' else '')]:.6f}")
# Monte Carlo cross-check (catch times normal, study halts at first DROP)
rng = np.random.default_rng(15); K = 400_000
for lab, mu in (("nominal hold", s["fc_mean"]), ("zero hold", s["mean_h0"])):
    tc = rng.normal(mu, sd, (K, N0)); drop = tc > lo - ut; anyd = drop.any(1); first = drop.argmax(1)
    hit = anyd & (tc[np.arange(K), first] > rig["t_stop_gov"]); p = hit.mean()
    print(f"  MC {lab} edge-U_t: {p:.5f} +- {1.96*np.sqrt(p*(1-p)/K):.5f}")
rate = (14 * 15 * U.kHz * 4 * U.byte).to("MB/s"); print(f"  data rate 14 ch x 15 kHz x 4 B = {rate:.4f}; per 10 s {(rate * 10 * U.s).to('MB'):.3f}")
print(f"  window-edge p {s['p_lo_same_mean']:.6f} -> {100*s['p_lo_same_mean']:.2f} %")
print("\n== D. plan text at head")
md = git("show", "8210348:docs/ba15-testplan.md")
for pat in ("48 %", "47.95 %", "Rejected by Charlie", "8.97 % to 11.77 %", "9.05 % to 11.86 %", "0.84 MB/s", "8.4 MB", "sham ratio", "A21", "exactly 59 released"):
    print(f"  {pat!r}: {len(re.findall(re.escape(pat), md))} occurrence(s)", [l.strip()[:140] for l in md.splitlines() if pat in l][:2] if pat in ("48 %", "sham ratio") else "")
tpl = git("show", "8210348:scripts/ba15_testplan.template.md")
print("  template mentions p_study_contact_ut:", "p_study_contact_ut" in tpl, "| data_mb_s:", "data_mb_s" in tpl)
