# FC verdict, ROUND 1/3: PR #17 "Final cleanup after #14, #15, #16 (FC leftovers)" (fix/final-cleanup), 2026-12-02 KST

**Under check:** https://github.com/bermuda-xrs/Sandevistan/pull/17. Draft, open, not merged, mergeable/clean. Head `a32f2058ae2904e75c7cc39d591433f8e0124548`, 1 commit on base main `3ec4ef8cb3bd` (= origin/main at fetch). The check is based on the actual diff (`pr17_full.diff`, which matches GitHub's .diff), the source, and FC's own code. It does not rely on the PR text. ALL SYNTHETIC. Read-only: fresh clone `repo/`, worktrees `wt_base/` and `wt_head/`, scratch copies `scratch_*`. No comments, pushes or edits. `gh` is not logged in, so PR and CI data come from the public REST API (unauthenticated).

## Verdict table
| # | Section | Claim | Status | Severity | Evidence | Correct value if wrong |
|---|---|---|---|---|---|---|
| 1 | (0) PR facts | Head a32f2058, base 3ec4ef8, 17 files, draft | VERIFIED | — | API: head SHA matches, base 3ec4ef8cb3bd = merge-base, draft true, 1 commit, 17 files +662/−32. git numstat gives the same. Created 2026-12-01 07:41 KST | — |
| 2 | (0) CI | CI 4/4 green | VERIFIED | — | check-runs at head: test 3.11/3.12 × push run 46529613689 and PR run 46529655847, all success, completed 07:44–07:45 KST 1 Dec | — |
| 3 | (0) suite | 311 passed / 7 xfailed | VERIFIED | — | FC fresh venv at head: **311 passed, 7 xfailed** on py3.13 (167.7 s) and py3.12 (161.5 s). Base 3ec4ef8: **303 passed, 7 xfailed**, so the counts are not the same. Head adds 8 items (1 angle, 4 sd_stress, 3 t10), renames 3 and removes 0. `ruff check` passes on both | — |
| 4 | (1) #14 | ≥ 5 of 41 k fail; worst 0.16121149 ms at k 1.2257 | VERIFIED | — | FC independent sweep (own Radau model, own worst(), PR #9 budget from 335d4e58), all 41 k on 4001×512²: **5/41** fail (0.7743, 0.8141, 1.0398, 1.2257, 1.2655), max **0.16121149 ms** at k 1.2257. Coarse grid 4/41, max 0.16094210. Per-row FC − author ≤ 5.3e-9 ms on both grids. Max ≤ lattice bound 0.16135. Overrun 1.2246e-3 ms (doc "1.2e-03"). JSON adds only `r3.sweep_fine`. Changed: `t10_worst_ms` 0.160942→0.161211 and `t10_over_ms`. No other key changed | — |
| 5 | (1) #14 | `--check` reproduces results and doc | VERIFIED | — | Author's `--check` run unmodified in a scratch git copy: **"OK: results and doc reproduce"**, exit 0. The 3-process fine sweep ran 00:08:48 → 01:05:22 KST (56.6 min, box under load), and the whole run took ~62 min. It wrote nothing (`git status` clean) | — |
| 6 | (1) #14 | SYNTHETIC label; A10 still unsourced | VERIFIED | — | The doc status line says "Every number here is SYNTHETIC". The A10 row is byte-identical base→head: "Arresting torque 15–50 N·m: **ASSUMPTION, no source.**" A repo grep finds no citation for the arrest torque anywhere. (`ba15-testplan.md` A10 is an unrelated PR #9 assumption with the same ID.) The torque value itself stays UNVERIFIABLE (carried) | Source still needed (HE/Charlie) |
| 7 | (1) #14 | "a finer grid can only raise a maximum" (doc §10.1, test docstring, session REPORT) | MISLEADING | nit | The phase grids are not nested: `linspace(…, endpoint=False)`, and 4001 mod 401 = 392. The script's own comment says the 4001 grid misses the drop-at-200 worst case (k 0.8141: −0.02355 on 4001×512² vs −0.02630 coarse; FC PR14 r3). The crossing rows did not drop here (0/41 in FC's run). "At least 5" still holds, because every failing k has a witnessed grid point above U_t. The test's `fine ≥ coarse` per-row assert holds only on this data | "each listed k has a grid point above U_t (witnessed lower bound); grids are not nested" |
| 8 | (2) #15 | "pinned from both sides" reworded | VERIFIED | — | Head: 0 hits anywhere for "pinned from both sides", "pinned both sides", `pinned_both_sides` or "pinned by the tests". Base had them at doc l.44 and in 2 test names, which are now `*_bracketed` with unchanged bodies. The doc now says "brackets … not exact values". Residual names `test_crossing_hold_level_pinned` and `test_burst_length_limit_pinned` do not claim both sides | — |
| 9 | (2) #15 | 5 nits fixed (FC r2 rows 4, 8, 11, 12, 13) | VERIFIED | — | #4: `reasons` caveat (6580/2913) is present. #8: comment "up to 32". #11: "for a 100 ms rise", with a rise-scaling note. #12: "7.5 × P/L". #13: "87.5 to 100 ms"; "90 ms or later" is gone. FC's own probes: rise 100 PASS ≤ 10.0 ms / INVALID 10.5; rise 50 boundary 5.0/5.5 (doc: INVALID at 9.5, valid at 5, both true); rise 200 valid to 20.5. First PASS for a late change 585/587.5/592.5/595 ms = analytic 600 − 7.5·P/L. Spike PASS window 87.5–100 ms is contiguous, with an analytic edge at 87.5. The author's probe script rerun is byte-identical | — |
| 10 | (2) #15 | 3 baseline tests kill 2 more mutants | VERIFIED | info | FC's exact mutants at head. "quiet tol × plateau level" is killed only by `test_baseline_offset_quiet_check_is_relative_to_the_step`. "level ignores base" is killed only by `test_baseline_offset_spike_does_not_hold`. The 3rd test (`normal_step_still_passes`) kills none of the 22. The author's hold-level mutant is a different edit (`CONFIRM_LEVEL*(thr−base)` vs FC's `CONFIRM_LEVEL*thr`); both are killed. All 3 tests pass on head | — |
| 11 | (2) #15 | FC's 22 survivors disclosed; the rest not addressed | VERIFIED | nit | The doc states 34 new mutants / 11 killed / 1 regen-only / 22 survive (2 equivalent) / 20 flip, and cites PR15_r2 row 5. It names 12 of the 22 (10 examples + 2 baseline); the full list is only in FC's verdict. FC rerun of all 34 at head: 13 killed by fast tests (11 + the 2 baseline). The regen test still kills T10_PASS_MS 100→100.5. **20 of the 22 still survive every test** | — |
| 12 | (3) #16 | 4 sensitivity tests kill all 4 FC mutants | VERIFIED | — | FC's exact r2 edits at head: all 4 killed. 10 ms-EMG, 68.67 ms no-detector and config-0 offsets are each killed by `test_sensitivity_rows_…`. SENS_MARGINS 9→10 is killed by 3 tests. On base tests all 4 survive. The 4 tests pass unmutated (4 passed). The 2 other r2 survivors (df from planned n; reachable at ≥ 0) still survive; the PR makes no claim about them. The author's `final_cleanup_mutants.py` rerun is byte-identical | — |
| 13 | (3) #16 | 0.8-power sentence scoped | VERIFIED | — | `sensitivity.md` is unchanged base→head (FC r2 reproduced 288/288). 12/4/10 rows: 10 ms with bias 0.796@8 → 0.871@9; no detector 0.780@7.5 → 0.811@8; 20 ms 0.789@9; 30/40/80 ms 0.599/0.463/0.081@9. The 10 ms row is the only with-bias row ≥ 0.8 by 9 ms. "Do not reach 0.8 at any rise" is now scoped "at the 6 ms margin". Accurate | — |
| 14 | (3) #16 | Stale "NOT PUSHED" lines removed | VERIFIED | — | Repo: 0 hits for "not pushed" / "blocked on the token" at head (also 0 at base; the lines were never in the repo). Session-9 REPORT.md (outside the PR): 0 now; the author's backup had 2 | — |
| 15 | (3) PR body | "DIAG.md acceptance by Charlie: confirmed (2026-11-28, relayed via Seren)" | UNVERIFIABLE | info | Relayed only, so FC cannot check Charlie's words. The session-9 REPORT was edited from "UNCONFIRMED" to "confirmed" on that basis (session file, not in the PR) | Needs Charlie's direct confirmation |
| 16 | (4) protected | 68.67 gate, proportional, 30 ms hold, 6 ms margin, 10 % miss cap, 1.0 s/12-SD, 2000/150 Hz, 16×3, PR #9 thresholds untouched | VERIFIED | — | `src/`, pyproject, CI and all PR #9 files are untouched. Module constants of the 3 touched scripts are equal (only FINE_NPH/FINE_NM added): U_T_S 1.599868e-4, GUARD_DEG 0.0262708, LEADS (74.67, 68.67), t10 thresholds unchanged. `t10_protocol.py` and `sd_stress.py` are AST-identical (comments only). Every changed line matching a protected token is wording, a new test or the mutant script; no value changed. Occurrences of 2000/150/PLANNED_SHAPE/0.15999/0.02627/12 SD/proportional are equal base vs head | — |
| 17 | (5) scope | 17 files; nothing outside scope | VERIFIED | — | 3 docs, 1 template, 6 results/logs, 3 scripts (2 new), 3 tests. The only behaviour change is `angle_detector_risk.py` (round3 adds the fine sweep; `derive` includes it), which is in #14 scope. Tests: 0 deleted, 3 renamed, no new xfail/skip (6 = 6), no tolerance loosened (`_fake_data` defaults keep the old behaviour). API stats = git. mypy not configured. `ruff format` flags 31 files on both (pre-existing, not in CI) | — |
| 18 | (5) docs | Test docstring "several minutes on 3 processes" for `--check` | MISLEADING | nit | The author's own `angle_check.log` shows the fine sweep at 01:56:25 → 02:42:54 (46.5 min); FC rerun: 56.6 min for the sweep, ~62 min total | "about 45+ min on 3 processes" |

**Counts (18 rows):** 15 VERIFIED, 2 MISLEADING (#7, #18), 1 UNVERIFIABLE (#15), 0 WRONG, 0 UNSAFE. Severity: **0 critical, 0 major, 0 minor**, 3 nit (#7, #11, #18), 2 info (#10, #15). Carried: A10 arrest-torque source (UNVERIFIABLE since PR #14).

## Overall: **PASS WITH UNVERIFIED ITEMS**
- Every numeric claim reproduces in FC's own code: the 41-k sweep matches to 5e-9 ms on both grids, the nit probes match analytic values, and both mutant sets were rerun.
- The author's scripts (`--check`, probes, mutants) rerun byte-identical or OK. The suite (311/7) and CI 4/4 are confirmed. Protected values and PR #9 thresholds are untouched.
- No critical, major or minor issue. Items left open: two wording nits (#7, #18); disclosed residual test weakness (#11); one relayed decision (#15); and the carried A10 source.

## Top 3 problems
1. **#11 / #10 (nit, disclosed): 20 of FC's 22 surviving t10 mutants still survive** (QUIET_TOL 0.09/0.11, tail tol 0.13, CONFIRM_LEVEL 0.65/0.70, K_NOISE 8/12, MIN_STEP 0.6, TAIL drops last 10, hold counts pre-T0 hits, …). Only 2 of the 3 new baseline tests kill anything. This is disclosed honestly, but the guard thresholds are still bracketed, not pinned.
2. **#7 (nit): "a finer grid can only raise a maximum" is false for these non-nested phase grids.** The script itself says the 4001 grid misses the drop worst case. The "≥ 5 of 41" count is correct, but for a different reason (witnessed fails). The per-row `fine ≥ coarse` test assert holds only on this data.
3. **#15 / #6 (UNVERIFIABLE): relayed decisions and an unsourced input.** DIAG.md acceptance is relayed only, and the session file was edited on that basis. The A10 arrest torque (15–50 N·m) still has no source.

Round tally: PR #17 is at round 1 of 3. Merging is Charlie's decision and is outside this check.

## Appendix: check scripts and outputs (all under /workspace/fc_check/pr17_r1/)
- `fc/fc_pr17_check.py` → `fc/fc_pr17_check_out.txt`: PR facts, scope, AST diff, protected-token hunk scan, JSON key diff, text claims, nit probes, 0.8-power table.
- `fc/fc_pr17_sweep.py` → `fc/fc_pr17_sweep_out.txt`, `fc_pr17_sweep.json`: independent 41-k sweep (both grids) and diff vs author.
- `fc/fc_pr17_t10_mut.py` → `fc/fc_pr17_t10_mut_out.txt`: FC's 34 PR15-r2 mutants plus the author's hold-level variant at head.
- `fc/fc_pr17_sd_mut.py` → `fc/fc_pr17_sd_mut_out.txt`: FC's 4 PR16-r2 sensitivity mutants (+2 info) at head and base.
- `fc/fc_pr17_consts.py` → `fc/fc_pr17_consts_out.txt`: module constants base vs head.
- Runs: `runs/pytest_head.txt`, `pytest_head_py312.txt`, `pytest_base.txt`, `ruff.txt`, `collect_*.txt`, `author_check.{out,err}`, `author_t10_probes.txt`, `author_mutants.txt`. API JSON in `api/`. Diffs: `pr17_full.diff`, `pr17_github.diff`.

### Full independent check script: fc/fc_pr17_check.py
```python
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
```

### Full independent sweep script: fc/fc_pr17_sweep.py (execs FC's own model/worst() from /workspace/fc_check/sessions_r1/check_PR14_r3_budget.py)
```python
"""FC PR #17 round 1: independent recount of the 41-k crossing sweep (joint - pivot, two 17-bit channels, PR #9 chain).
Independent side = FC's own drop model (Radau) and worst() from FC's PR #14 code (check_PR14_r3_budget.py), PR #9
budget read by `git show 335d4e58:docs/ba15_numbers.json` from a fresh clone. Grids: the PR's coarse 401x64x64 and its
fine 4001x512x512, all 41 k. Then a diff against the author's committed results/angle_detector_risk.json (r3.sweep,
r3.sweep_fine) at head a32f2058."""
import json, sys, time
import numpy as np
from multiprocessing import Pool
FCROOT = "/workspace/fc_check/pr17_r1"
src = open("/workspace/fc_check/sessions_r1/check_PR14_r3_budget.py").read()
src = src.replace('REPO = f"{FC}/src_PR14_r3/repo"', f'REPO = "{FCROOT}/repo"')
exec(src.split("tpart = (1 / 15000")[0])  # model, PR #9 budget, worst()
KLO, KHI = 0.7344681196147431, 1.2655318803852569
def job(a):
    kv, nph, nm = a
    t = time.time(); r = worst(kv, nph=nph, nm=nm); return (kv, nph, nm) + r + (time.time() - t,)
if __name__ == "__main__":
    ks = np.linspace(KLO, KHI, 41)
    A = json.load(open(f"{FCROOT}/wt_head/results/angle_detector_risk.json"))["r3"]
    aks = [r["k"] for r in A["sweep"]["rows"]]
    print(f"U_t {U_t:.10f} ms; guard {GU:.10f} deg; author k grid == FC k grid: max |dk| {max(abs(a-b) for a,b in zip(aks, ks)):.2e}")
    jobs = [(float(k), 401, 64) for k in ks] + [(float(k), 4001, 512) for k in ks]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as P:
        rr = P.map(job, jobs, chunksize=1)
    co = {round(r[0], 12): r for r in rr if r[1] == 401}; fi = {round(r[0], 12): r for r in rr if r[1] == 4001}
    acr = A["sweep"]["rows"]; afr = A["sweep_fine"]["rows"]
    print("k | FC 401x64 | author 401x64 | d | FC 4001x512 | author 4001x512 | d | FC result fine")
    mx_dc = mx_df = 0.0; fcf = []; fcc = []
    for i, k in enumerate(ks):
        c = co[round(float(k), 12)]; f = fi[round(float(k), 12)]
        ac = acr[i]["t10_err_max_ms"]; af = afr[i]["t10_err_max_ms"]
        mx_dc = max(mx_dc, abs(c[3] - ac)); mx_df = max(mx_df, abs(f[3] - af))
        if f[3] > U_t: fcf.append(round(float(k), 4))
        if c[3] > U_t: fcc.append(round(float(k), 4))
        print(f"  {k:.4f} | {c[3]:.8f} | {ac:.8f} | {c[3]-ac:+.1e} | {f[3]:.8f} | {af:.8f} | {f[3]-af:+.1e} | {'FAIL' if f[3] > U_t else 'pass'}"
              f"{'  fine<coarse' if f[3] < c[3] - 1e-12 else ''}")
    fw = max(fi.values(), key=lambda r: r[3]); cw = max(co.values(), key=lambda r: r[3])
    print(f"FC coarse: {len(fcc)}/41 fail at {fcc}; max {cw[3]:.8f} ms at k {cw[0]:.4f}")
    print(f"FC fine:   {len(fcf)}/41 fail at {fcf}; max {fw[3]:.8f} ms at k {fw[0]:.4f}")
    print(f"author coarse: {A['sweep']['n_t10_fail']}/41 at {[round(x,4) for x in A['sweep']['fail_ks']]}; max {A['sweep']['t10_max_ms']:.8f} at k {A['sweep']['t10_max_k']:.4f}")
    print(f"author fine:   {A['sweep_fine']['n_t10_fail']}/41 at {[round(x,4) for x in A['sweep_fine']['fail_ks']]}; max {A['sweep_fine']['t10_max_ms']:.8f} at k {A['sweep_fine']['t10_max_k']:.4f}; n_coarse_only_fail {A['sweep_fine']['n_coarse_only_fail']}; grid '{A['sweep_fine']['grid']}'")
    print(f"max |FC - author|: coarse {mx_dc:.2e} ms, fine {mx_df:.2e} ms")
    print(f"phase grids nested? 401 vs 4001 endpoint=False: 4001 % 401 = {4001 % 401} (nested only if 0); mounts 512 % 64 = {512 % 64}")
    nlow = [(round(float(k),4)) for k in ks if fi[round(float(k),12)][3] < co[round(float(k),12)][3] - 1e-12]
    print(f"k where FC fine < FC coarse (non-nesting can lower a max): {nlow}")
    lb = A["lattice_bound_ms"]["two_channel"]
    print(f"fine max <= lattice bound {lb:.6f}: {fw[3] <= lb}; worst fine margin over U_t {fw[3]-U_t:.3e} ms; smallest failing margin {min(r[3]-U_t for r in fi.values() if r[3]>U_t):.3e} ms")
    json.dump({"coarse": {str(k): v[3] for k, v in co.items()}, "fine": {str(k): v[3] for k, v in fi.items()}}, open(f"{FCROOT}/fc/fc_pr17_sweep.json", "w"), indent=1)
    print(f"elapsed per fine k (s): mean {np.mean([r[5] for r in fi.values()]):.0f}")
```

### Mutation scripts: fc/fc_pr17_sd_mut.py
```python
"""FC PR #17 round 1 @a32f2058: re-apply FC's PR #16 round-2 sensitivity mutants (exact edits from check_PR16_r2_mut.py)
to a scratch copy of head scripts/sd_stress.py; run tests/test_sd_stress.py in full (no -x) and the 4 new tests alone.
Also the 2 other PR #16 r2 survivors (equivalent-on-this-data; not claimed). Also the same 4 mutants against the BASE
3ec4ef8 test file (should survive there). Read-only on the clone; scratch only."""
import shutil, subprocess, sys
ROOT = "/workspace/fc_check/pr17_r1"
NEW = ["test_sensitivity_rows_use_each_rise_each_config_and_the_74_67_ms_lead", "test_sensitivity_margin_grid_is_the_documented_one",
       "test_committed_sensitivity_table_matches_the_main_tables_at_6_ms", "test_committed_sensitivity_values_quoted_in_the_docs"]
M = [
 ("N: sensitivity rows all use the 10 ms rise EMG", "(_D[\"imu\"][:, ci, 0] - _D[\"emg\"][:, ri]) * 1000.0)\n                for ri, r in enumerate(RISES)]",
  "(_D[\"imu\"][:, ci, 0] - _D[\"emg\"][:, 0]) * 1000.0)\n                for ri, r in enumerate(RISES)]"),
 ("N: sensitivity no-detector row at 68.67 ms", "rows.append((\"no detector\", LEADS[0] + _D[\"off\"][:, ci]))", "rows.append((\"no detector\", LEADS[1] + _D[\"off\"][:, ci]))"),
 ("N: sensitivity no-detector row uses config 0 offsets", "rows.append((\"no detector\", LEADS[0] + _D[\"off\"][:, ci]))", "rows.append((\"no detector\", LEADS[0] + _D[\"off\"][:, 0]))"),
 ("N: SENS_MARGINS 9.0 -> 10.0", "SENS_MARGINS = (5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 9.0)", "SENS_MARGINS = (5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 10.0)"),
 ("(info) N: gate df from planned n", "stats.t.ppf(0.95, c - 1)", "stats.t.ppf(0.95, n - 1)"),
 ("(info) N: reachable when effect >= 0", "if effect <= 0:\n        return out", "if effect < 0:\n        return out"),
]
def run(dst, k=None):
    cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_sd_stress.py"] + (["-k", k] if k else [])
    p = subprocess.run(cmd, cwd=dst, capture_output=True, text=True, env={"PYTHONPATH": "src", "PATH": "/usr/bin:/bin"})
    failed = sorted({l.split("::")[1].split(" ")[0] for l in p.stdout.splitlines() if l.startswith("FAILED")})
    return p.returncode, (p.stdout.strip().splitlines() or [""])[-1], failed
for tag, src in (("HEAD a32f2058", f"{ROOT}/wt_head"), ("BASE 3ec4ef8", f"{ROOT}/wt_base")):
    dst = f"{ROOT}/scratch_mut_sd_{tag.split()[0].lower()}"
    shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    orig = open(f"{dst}/scripts/sd_stress.py").read()
    rc, last, f = run(dst); print(f"== {tag}: unmutated: rc {rc} {last} {f}"); assert rc == 0
    if tag.startswith("HEAD"):
        rc, last, f = run(dst, " or ".join(NEW)); print(f"   4 new tests alone, unmutated: rc {rc} {last}")
    for name, a, b in M:
        assert orig.count(a) == 1, (name, orig.count(a))
        open(f"{dst}/scripts/sd_stress.py", "w").write(orig.replace(a, b))
        rc, last, f = run(dst)
        extra = ""
        if tag.startswith("HEAD"):
            rc2, last2, f2 = run(dst, " or ".join(NEW)); extra = f" | 4 new tests only: {'KILLED' if rc2 else 'SURVIVED'} {f2}"
        print(f"{'KILLED  ' if rc else 'SURVIVED'} | {name} | {last} | failing {f}{extra}")
    open(f"{dst}/scripts/sd_stress.py", "w").write(orig)
```
(fc/fc_pr17_t10_mut.py = FC's check_PR15_r2_t10_mut_more.py repointed to wt_head, plus a baseline_offset-only pass and the author's hold-level variant; full text in the file.)
