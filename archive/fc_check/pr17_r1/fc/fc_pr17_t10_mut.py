"""FC PR #17 round 1 @a32f2058 (rerun of FC PR #15 r2 script, inputs repointed): mutation test of guard()/crossing_confirmed() against tests/test_t10_guard.py.
FC's ADDITIONAL mutants for round 2 (34, new; none in the author's or FC's earlier 40). A mutant survives if all fast
tests pass; survivors are then rerun with the 30 s regeneration test included. SYNTHETIC. Read-only (scratch copies)."""
import os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = "/workspace/fc_check/pr17_r1/wt_head"; M = "/workspace/fc_check/pr17_r1/scratch_mut_t10"
src = open(f"{R}/scripts/t10_protocol.py").read()
MUT = {
    # FC round-2 additions (new in PR15 r2): thresholds moved inside the pinned brackets, comparison edges, baseline-offset bugs
    "X QUIET_TOL 0.10 -> 0.09": ("QUIET_TOL = 0.10", "QUIET_TOL = 0.09"),
    "X QUIET_TOL 0.10 -> 0.11": ("QUIET_TOL = 0.10", "QUIET_TOL = 0.11"),
    "X quiet <= -> <": ("if not abs(start[i]) <= QUIET_TOL", "if not abs(start[i]) < QUIET_TOL"),
    "X quiet offset not minus base": ("start = y[:, int(round(T0 * FS))] - base", "start = y[:, int(round(T0 * FS))]"),
    "X quiet tol x plateau level": ("if not abs(start[i]) <= QUIET_TOL * abs(step[i]):", "if not abs(start[i]) <= QUIET_TOL * abs(y[i, PLAT].mean()):"),
    "X tail tol 0.15 -> 0.13": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(tail[i]) <= 0.13 * abs(step[i]):"),
    "X tail tol 0.15 -> 0.16": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(tail[i]) <= 0.16 * abs(step[i]):"),
    "X tail <= -> <": ("if not abs(tail[i]) <= SETTLE_TOL", "if not abs(tail[i]) < SETTLE_TOL"),
    "X tail vs baseline-step": ("tail = y[:, TAIL].mean(axis=1) - y[:, PLAT].mean(axis=1)", "tail = y[:, TAIL].mean(axis=1) - base - step"),
    "X tail vs PLAT_A mean": ("tail = y[:, TAIL].mean(axis=1) - y[:, PLAT].mean(axis=1)", "tail = y[:, TAIL].mean(axis=1) - y[:, PLAT_A].mean(axis=1)"),
    "X TAIL starts 20 samples early": ("TAIL = slice(PLAT.stop, None)", "TAIL = slice(PLAT.stop - 20, None)"),
    "X TAIL drops last 10 samples": ("TAIL = slice(PLAT.stop, None)", "TAIL = slice(PLAT.stop, -10)"),
    "X settle-halves tol 0.15 -> 0.25": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(drift[i]) <= 0.25 * abs(step[i]):"),
    "X settle-halves tol 0.15 -> 0.10": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(drift[i]) <= 0.10 * abs(step[i]):"),
    "X CONFIRM_LEVEL 0.75 -> 0.70": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.70"),
    "X CONFIRM_LEVEL 0.75 -> 0.65": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.65"),
    "X CONFIRM_LEVEL 0.75 -> 0.80": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.80"),
    "X CONFIRM_MS 10 -> 8": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 8.0"),
    "X CONFIRM_MS 10 -> 9": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 9.0"),
    "X CONFIRM_MS 10 -> 12": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 12.0"),
    "X CONFIRM_MS 10 -> 11": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 11.0"),
    "X level ignores base": ("level = base + CONFIRM_LEVEL * (thr - base)", "level = CONFIRM_LEVEL * thr"),
    "X hold hit ignores T0": ("hit = (y >= thr[:, None]) & (tm >= T0)[None, :]\n    first = hit.argmax(axis=1)", "hit = (y >= thr[:, None])\n    first = hit.argmax(axis=1)"),
    "X hold uses thr from PLAT_B": ("thr = base + frac * (y[:, PLAT].mean(axis=1) - base)", "thr = base + frac * (y[:, PLAT_B].mean(axis=1) - base)"),
    "X held frac 0.5 -> 0.55": ("held = crossing_confirmed(y, 0.5)", "held = crossing_confirmed(y, 0.55)"),
    "X K_NOISE 10 -> 12": ("K_NOISE = 10.0", "K_NOISE = 12.0"),
    "X K_NOISE 10 -> 8": ("K_NOISE = 10.0", "K_NOISE = 8.0"),
    "X MIN_STEP 0.5 -> 0.6": ("MIN_STEP = 0.5", "MIN_STEP = 0.6"),
    "X MIN_STEP 0.5 -> 0.4": ("MIN_STEP = 0.5", "MIN_STEP = 0.4"),
    "X base_sd ddof 1 -> 0": ("base_sd = y[:, BASE].std(axis=1, ddof=1)", "base_sd = y[:, BASE].std(axis=1, ddof=0)"),
    "X step from PLAT_B": ("step = y[:, PLAT].mean(axis=1) - base", "step = y[:, PLAT_B].mean(axis=1) - base"),
    "X pass <= -> <": ('passed = valid & (tt["t50"] <= T10_PASS_MS)', 'passed = valid & (tt["t50"] < T10_PASS_MS)'),
    "X T10_PASS_MS 100 -> 100.5": ("T10_PASS_MS = 100.0", "T10_PASS_MS = 100.5"),
    "X BASE starts at 0.30 s": ("BASE = slice(int(0.15 * FS), int(T0 * FS))", "BASE = slice(int(0.30 * FS), int(T0 * FS))"),
}
def run1(item):
    name, (a, b) = item
    assert src.count(a) == 1, name
    d = f"{M}/{''.join(c if c.isalnum() else '_' for c in name)}"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(f"{d}/scripts"); shutil.copytree(f"{R}/tests", f"{d}/tests")
    shutil.copytree(f"{R}/docs", f"{d}/docs")
    open(f"{d}/scripts/t10_protocol.py", "w").write(src.replace(a, b))
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_t10_guard.py", "-k", "not committed"],
                       cwd=d, capture_output=True, text=True)
    failed = sorted({l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")})
    full = ""
    if not failed:
        r2 = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_t10_guard.py", "-k", "committed"],
                            cwd=d, capture_output=True, text=True)
        full = " | regeneration test: " + r2.stdout.strip().splitlines()[-1]
    r3 = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_t10_guard.py", "-k", "baseline_offset"],
                        cwd=d, capture_output=True, text=True)
    f3 = sorted({l.split("::")[1].split(" ")[0] for l in r3.stdout.splitlines() if l.startswith("FAILED")})
    return name, failed, r.stdout.strip().splitlines()[-1], full + f" | baseline_offset-only: {r3.stdout.strip().splitlines()[-1]} {f3}"
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(run1, MUT.items()))
surv = []
for name, failed, last, full in res:
    st = "KILLED" if failed else "SURVIVES (fast tests)"
    if not failed: surv.append(name)
    print(f"{name:36s} {st:22s} {last} {full} {failed[:4]}{' ...' if len(failed) > 4 else ''}")
print("survivors of fast tests:", surv)

# author's variant of the hold-level mutant (results/final_cleanup/mutants.txt) differs textually from FC's; run it too
for name, (a, b) in {"AUTHOR level = CONFIRM_LEVEL * (thr - base)": ("level = base + CONFIRM_LEVEL * (thr - base)", "level = CONFIRM_LEVEL * (thr - base)")}.items():
    print(run1((name, (a, b))))
R22 = [n for n in surv if n != "X T10_PASS_MS 100 -> 100.5"]
print("FC r2 survivors of every test (22):", len(R22) if False else "see PR15 r2 list")
