"""FC PR #17 round 1 (draft, fix/final-cleanup @a32f2058, base main 3ec4ef8): independent checks of PR facts, scope,
protected values, text claims, nit probes and the 0.8-power scope. Read-only: git plumbing on a fresh clone, public
GitHub API JSON already fetched to ../api/. SYNTHETIC model numbers throughout."""
import ast, io, json, re, subprocess, sys, tokenize
from datetime import datetime, timezone, timedelta
import numpy as np
ROOT = "/workspace/fc_check/pr17_r1"; REPO = f"{ROOT}/repo"
HEAD = "a32f2058ae2904e75c7cc39d591433f8e0124548"; BASE = "3ec4ef8"
KST = timezone(timedelta(hours=9))
def git(*a): return subprocess.check_output(["git", "-C", REPO, *a], text=True)
def show(rev, path):
    try: return git("show", f"{rev}:{path}")
    except subprocess.CalledProcessError: return None
def kst(z): return datetime.fromisoformat(z.replace("Z", "+00:00")).astimezone(KST).strftime("%Y-%m-%d %H:%M KST")
print("=" * 30, "(0) PR facts")
P = json.load(open(f"{ROOT}/api/pulls_17.json"))
CR = json.load(open(f"{ROOT}/api/commits_{HEAD}_check-runs.json"))
print(f"head {P['head']['sha']} == claimed: {P['head']['sha'] == HEAD}; ref {P['head']['ref']}")
print(f"base {P['base']['sha']} startswith 3ec4ef8: {P['base']['sha'].startswith(BASE)}; base ref {P['base']['ref']}; main at fetch: {git('rev-parse', 'origin/main').strip()}")
print(f"draft {P['draft']}; state {P['state']}; merged {P['merged']}; mergeable {P['mergeable']} / {P['mergeable_state']}; commits {P['commits']}; created {kst(P['created_at'])}")
print(f"API changed_files {P['changed_files']}, +{P['additions']} -{P['deletions']}")
ns = [l.split("\t") for l in git("diff", "--numstat", BASE, HEAD).splitlines()]
print(f"git numstat: {len(ns)} files, +{sum(int(a) for a,_,_ in ns)} -{sum(int(b) for _,b,_ in ns)}; merge-base == base: {git('merge-base', BASE, HEAD).strip().startswith(BASE)}; commits base..head: {git('rev-list', '--count', f'{BASE}..{HEAD}').strip()}")
runs = CR["check_runs"]
print(f"check-runs at head: {CR['total_count']}; " + "; ".join(f"{r['name']} {r['conclusion']} done {kst(r['completed_at'])} (run {r['html_url'].split('/runs/')[1].split('/')[0]})" for r in runs))
print(f"all success: {all(r['conclusion'] == 'success' for r in runs)} ({sum(r['conclusion']=='success' for r in runs)}/{len(runs)})")
print("=" * 30, "(5) changed files, classified")
cls = {}
for a, d, f in ns:
    c = ("test" if f.startswith("tests/") else "doc" if f.startswith("docs/") or f.endswith(".template.md") else
         "result/log" if f.startswith("results/") else "script(new)" if show(BASE, f) is None and f.startswith("scripts/") else "script")
    cls[f] = c; print(f"  {c:12s} +{a:>4s} -{d:>3s} {f}")
print(f"src/ touched: {[f for _,_,f in ns if f.startswith('src/')]}; .github/ touched: {[f for _,_,f in ns if f.startswith('.github')]}; pyproject touched: {'pyproject.toml' in [f for *_, f in ns]}")
PR9 = ["docs/ba15-testplan.md", "scripts/ba15_numcheck.py", "docs/ba15_numbers.json", "scripts/ba15_testplan.template.md"]
print(f"PR #9 files touched: {[f for *_, f in ns if f in PR9 or 'ba15' in f]}")
def code_only(s):
    """source with comments and docstrings removed (AST dump) -> behaviour-relevant text"""
    t = ast.parse(s)
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant) and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.dump(t)
for f in ("scripts/t10_protocol.py", "scripts/sd_stress.py", "scripts/angle_detector_risk.py"):
    b, h = show(BASE, f), show(HEAD, f)
    print(f"  {f}: code (AST, no comments/docstrings) identical base->head: {code_only(b) == code_only(h)}")
# function-level diff for angle_detector_risk.py
def funcs(s): return {n.name: ast.dump(n) for n in ast.parse(s).body if isinstance(n, (ast.FunctionDef,))}
fb, fh = funcs(show(BASE, "scripts/angle_detector_risk.py")), funcs(show(HEAD, "scripts/angle_detector_risk.py"))
print(f"  angle_detector_risk.py functions: added {sorted(set(fh)-set(fb))}, removed {sorted(set(fb)-set(fh))}, changed {sorted(k for k in fb if k in fh and fb[k]!=fh[k])}")
print("=" * 30, "(5) test-file diff: removed lines, xfail/skip, tolerances")
for f in [f for *_, f in ns if f.startswith("tests/")]:
    d = git("diff", "-U0", BASE, HEAD, "--", f)
    rem = [l[1:] for l in d.splitlines() if l.startswith("-") and not l.startswith("---")]
    add = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")]
    print(f"  {f}: -{len(rem)} +{len(add)}")
    for l in rem: print(f"     - {l.strip()[:150]}")
    for tok in ("xfail", "skip", "approx", "abs=", "rel=", "pytest.mark"):
        nb, nh = show(BASE, f).count(tok), show(HEAD, f).count(tok)
        if nb != nh: print(f"     token {tok!r}: base {nb} -> head {nh}")
tb = sum(show(BASE, f).count("xfail") for f in git("ls-tree", "-r", "--name-only", BASE, "tests").split())
th = sum(show(HEAD, f).count("xfail") for f in git("ls-tree", "-r", "--name-only", HEAD, "tests").split())
print(f"  'xfail' occurrences in tests/: base {tb}, head {th}")
print("=" * 30, "(4) protected values: every changed line (+/-) in base..head matched against the tokens")
TOK = {"68.67 ms gate": r"68\.67", "proportional mode": r"proportional", "30 ms hold": r"(?i)hold[^|\n]{0,20}\b30\b|\b30\s*ms hold|HOLD_MS",
       "6 ms margin": r"(?i)6(\.0)?\s*ms (protected )?margin|MARGIN_MS|LEADS|74\.67", "10% miss cap": r"(?i)miss[_ ]?(cap|frac|max)|10\s*% miss|MISS",
       "1.0 s / 12-SD baseline": r"(?i)12[- ]SD|BASE_S|K_SD|1\.0 s baseline", "2000/150 Hz defaults": r"\b2000\b|\b150\s*Hz|FS_EMG|FS_IMU|fs_emg|fs_imu",
       "16x3 PLANNED_SHAPE": r"PLANNED_SHAPE|16\s*[x×]\s*3", "PR #9 thresholds": r"U_T_S|GUARD_DEG|0\.15999|0\.02627|W10_MIN|u_t_ms|ang_unc_deg|0\.1599868|0\.0262707"}
full = git("diff", "-U0", BASE, HEAD)
cur = None; hits = {k: [] for k in TOK}
for l in full.splitlines():
    if l.startswith("+++ b/"): cur = l[6:]; continue
    if l.startswith("--- "): continue
    if l[:1] in "+-" and cur and not cur.endswith(".json"):
        for k, rx in TOK.items():
            if re.search(rx, l): hits[k].append((cur, l[:1], l[1:].strip()[:170]))
for k, v in hits.items():
    print(f"  [{k}] {len(v)} changed lines")
    for f, s, t in v: print(f"     {s} {f}: {t}")
# value-level: every 68.67 / 74.67 / 2000 / 150 / 0.15999.. numeric occurrence count, base vs head, outside the JSON
for rx in (r"68\.67", r"74\.67", r"\b2000\b", r"\b150\b", r"PLANNED_SHAPE", r"0\.15999", r"0\.02627", r"\b12\b.{0,3}SD", r"proportional"):
    def cnt(rev):
        n = 0
        for f in git("ls-tree", "-r", "--name-only", rev).split():
            if f.endswith((".py", ".md", ".toml", ".yml", ".txt")):
                s = show(rev, f) or ""; n += len(re.findall(rx, s))
        return n
    print(f"  occurrences of /{rx}/ in tracked .py/.md/.toml/.yml/.txt: base {cnt(BASE)} head {cnt(HEAD)}")
src_diff = git("diff", "--stat", BASE, HEAD, "--", "src", "pyproject.toml", ".github", "scripts/sd_stress_sim.py", "scripts/ba15_numcheck.py")
print(f"  diff stat of src/, pyproject, .github, ba15_numcheck: {src_diff.strip() or 'EMPTY'}")
print("=" * 30, "(1) angle JSON key diff and doc numbers")
def flat(o, p=""):
    if isinstance(o, dict):
        r = {}
        for k, v in o.items(): r.update(flat(v, f"{p}.{k}" if p else k))
        return r
    if isinstance(o, list) and o and isinstance(o[0], (dict, list)):
        r = {}
        for i, v in enumerate(o): r.update(flat(v, f"{p}[{i}]"))
        return r
    return {p: o}
jb, jh = flat(json.loads(show(BASE, "results/angle_detector_risk.json"))), flat(json.loads(show(HEAD, "results/angle_detector_risk.json")))
add = sorted(set(jh) - set(jb)); rem = sorted(set(jb) - set(jh)); chg = sorted(k for k in jb if k in jh and jb[k] != jh[k])
print(f"  JSON: added {len(add)} keys (prefixes {sorted({re.sub(r'\[\d+\].*', '[]', k) for k in add})}), removed {rem}, changed {[(k, jb[k], jh[k]) for k in chg]}")
R3 = json.loads(show(HEAD, "results/angle_detector_risk.json"))["r3"]
sf = R3["sweep_fine"]; sc = R3["sweep"]
print(f"  r3.sweep (coarse): {sc['n_t10_fail']}/{sc['n']} fail at {[round(x,4) for x in sc['fail_ks']]}; max {sc['t10_max_ms']!r} at k {sc['t10_max_k']:.4f}; grid {sc.get('grid')}")
print(f"  r3.sweep_fine: {sf['n_t10_fail']}/{sf['n']} fail at {[round(x,4) for x in sf['fail_ks']]}; max {sf['t10_max_ms']!r} (8 dp {sf['t10_max_ms']:.8f}) at k {sf['t10_max_k']:.4f}; grid {sf['grid']}; coarse-only {sf['n_coarse_only_fail']}")
print(f"  r3.t10_worst_ms {R3['t10_worst_ms']!r}; t10_over_ms {R3['t10_over_ms']!r} (doc says 1.2e-03); lattice bound {R3['lattice_bound_ms']}")
doc = show(HEAD, "docs/angle_detector_risk.md"); docb = show(BASE, "docs/angle_detector_risk.md")
for s in ("0.16121", "at least 5 of 41", "no fewer than 5 of 41", "0.16094", "4 of 41", "1.2e-03", "9.6e-04", "SYNTHETIC", "a finer grid can only raise a maximum", "lower bound"):
    print(f"  doc count {s!r}: base {docb.count(s)} head {doc.count(s)}")
print("  SYNTHETIC label on the doc status line (head):", "Every number here is SYNTHETIC" in doc.splitlines()[2])
# A10
for rev in (BASE, HEAD):
    a10 = [l for l in (show(rev, "docs/angle_detector_risk.md") or "").splitlines() if l.startswith("| A10")]
    print(f"  A10 row @{rev[:7]}: {a10}")
print("=" * 30, "(2)/(3) text claims")
t10b, t10h = show(BASE, "docs/t10-assist-arrived.md"), show(HEAD, "docs/t10-assist-arrived.md")
pb, ph = show(BASE, "scripts/t10_protocol.py"), show(HEAD, "scripts/t10_protocol.py")
allh = {f: show(HEAD, f) for f in git("ls-tree", "-r", "--name-only", HEAD).split() if f.endswith((".py", ".md", ".txt", ".json", ".log"))}
for phr in ("pinned from both sides", "pinned both sides", "pinned_both_sides", "pinned by the tests", "NOT PUSHED", "not pushed", "blocked on the token"):
    print(f"  {phr!r}: head files containing it: {[f for f, s in allh.items() if s and phr.lower() in s.lower()]}")
print(f"  t10 doc 'reasons' disclosure present: {'not for the returned `reasons` list' in t10h}; '6580 and 2913' {('6580 and 2913' in t10h)}")
print(f"  nit 8: comment 'up to 31' base {pb.count('step/SD up to 31')} head {ph.count('step/SD up to 31')}; 'up to 32' head {ph.count('step/SD up to 32')}")
print(f"  nit 11: '100 ms rise' in comment {('For a 100 ms rise' in ph)}, doc {('For a 100 ms rise' in t10h)}")
print(f"  nit 12: '7.5 x P/L' comment {('7.5 x P/L' in ph)}, doc '7.5 × P/L' {t10h.count('7.5 × P/L')}")
print(f"  nit 13: '87.5 to 100' comment {('87.5 to 100' in ph)}, doc {('87.5 to 100' in t10h)}; '90 ms or later' head {ph.count('90 ms or later') + t10h.count('90 ms or later')}")
m22 = re.search(r"22 survive every test", t10h); print(f"  22-survivor disclosure: {bool(m22)}; '34 new mutants' {('34 new mutants' in t10h)}; cites row 5 {('row 5' in t10h)}")
ex = re.search(r"Examples: (.*?)\. Final cleanup", t10h).group(1); print(f"  named examples: {ex}")
print("=" * 30, "(2) nit probes, own traces + analytic (guard = system under test)")
import importlib.util
spec = importlib.util.spec_from_file_location("t10p", f"{ROOT}/wt_head/scripts/t10_protocol.py"); t10 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
FS, T0 = t10.FS, t10.T0; n = len(t10.tm); t = np.arange(n) / FS   # own time axis
assert np.allclose(t, t10.tm)
def rep(x, k=10): return np.repeat(x[None, :], k, 0)
def lin(start_ms, rise_ms): return np.clip((t - T0 - start_ms * 1e-3) / (rise_ms * 1e-3), 0.0, 1.0)
print(f"  FS {FS} Hz, T0 {T0} s, record end {(n-1)/FS - T0:.4f} s after T0")
for rise in (50, 100, 200):
    st = []
    for D in np.arange(0.0, 25.01, 0.5):
        st.append((D, t10.assist_arrived(rep(lin(-D, rise)))["status"]))
    lastok = max(D for D, s in st if s == "PASS"); firstbad = min(D for D, s in st if s != "PASS")
    print(f"  pre-T0 ramp rise {rise:3d} ms: last PASS D {lastok} ms, first non-PASS {firstbad} ms (analytic D/R=0.10 -> {0.1*rise} ms); at 9.5 {dict(st)[9.5]}, 12 {dict(st)[12.0]}, 5 {dict(st)[5.0]}")
for L in (0.5, 0.6, 1.0, 1.5, 2.0):
    first = None
    for tt in np.arange(540.0, 600.01, 0.5):
        y = (t >= T0 + 0.020).astype(float) + L * (t >= T0 + tt * 1e-3)
        if t10.assist_arrived(rep(y))["status"] == "PASS": first = tt; break
    # analytic: tail mean over [550,600) ms carries L*(600-tt)/50; INVALID iff > 0.15*P (P=1)
    tail_n = int(round(0.050 * FS)); an = 600 - 0.15 * 50 / L
    print(f"  late change L/P {L}: first PASS {first} ms, blind span {None if first is None else 600 - first} ms; 7.5 P/L = {7.5/L:.2f}; analytic first PASS {an:.2f} ms")
base = t10.assist_arrived(rep(lin(40, 140)))
win = []
for s in np.arange(70.0, 115.01, 0.5):
    x = rep(lin(40, 140)); x[0, int(round((T0 + s * 1e-3) * FS))] += 8.0
    win.append((s, t10.assist_arrived(x)["status"]))
ps = [s for s, st in win if st == "PASS"]
print(f"  spike on ramp 40/140 (no spike {base['status']} t50 {base['t50']:.2f}): PASS window {min(ps)}-{max(ps)} ms, contiguous {len(ps) == int((max(ps)-min(ps))/0.5)+1}; 85 {dict(win)[85.0]}, 100.5 {dict(win)[100.5]}; analytic hold edge s+5 ms at 37.5 %: {40 + 0.375*140 - 5:.1f} ms")
print("=" * 30, "(3) 0.8-power sentence vs committed results/sd_stress/sensitivity.md")
sens = show(HEAD, "results/sd_stress/sensitivity.md"); print(f"  sensitivity.md identical base/head: {sens == show(BASE, 'results/sd_stress/sensitivity.md')}")
hdr = [l for l in sens.splitlines() if l.startswith("| SD |")][0]; margins = [float(x.strip().split()[0]) for x in hdr.split("|")[3:-1]]
rows = {}
for l in sens.splitlines():
    if l.startswith("| ") and ("ms rise" in l or "no detector" in l):
        p = [x.strip() for x in l.split("|")[1:-1]]; rows[(p[0], p[1])] = [int(c.split("/")[0]) / int(c.split("/")[1].split()[0]) for c in p[2:]]
print(f"  margins {margins}")
for (cfg, r), v in rows.items():
    if cfg == "12/4/10":
        cross = next((m for m, p in zip(margins, v) if p >= 0.8), None)
        print(f"  12/4/10 {r:24s}: " + " ".join(f"{m:g}:{p:.3f}" for m, p in zip(margins, v)) + f"  -> first margin >= 0.8: {cross}")
wb = [r for (c, r) in rows if c == "12/4/10" and "with bias" in r and rows[(c, r)][margins.index(9.0)] >= 0.8]
print(f"  12/4/10 with-bias rows reaching 0.8 by 9 ms: {wb}")
sdh = show(HEAD, "docs/sd_stress.md"); print(f"  doc: 'between 8 and 9 ms' {sdh.count('between 8 and 9 ms')}, 'between 7.5 and 8 ms' {sdh.count('between 7.5 and 8 ms')}, '0.789 at 9 ms' {sdh.count('0.789 at 9 ms')}")
for l in sdh.splitlines():
    if "reaches 0.8" in l or "crosses 0.8" in l or "0.8 between" in l: print("   >", l[:400])
