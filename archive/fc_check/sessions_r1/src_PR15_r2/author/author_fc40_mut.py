"""FC round 1/3, PR #15 @2d78cbd: mutation test of guard()/crossing_confirmed() against tests/test_t10_guard.py.
Round-2 FC mutants (14) + FC's new mutants of the round-2 code (not the author's list). A mutant survives if all fast
tests pass; survivors are then rerun with the 30 s regeneration test included. SYNTHETIC. Read-only (scratch copies)."""
import os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = "/workspace/fc_check/sessions_r1/src_PR15_r2/wt_head"; M = "/workspace/fc_check/sessions_r1/src_PR15_r2/author/mut15"
src = open(f"{R}/scripts/t10_protocol.py").read()
MUT = {
    # round-2 FC set
    "R2 drop K_NOISE check": ("if not step[i] > K_NOISE * base_sd[i]:", "if False:"),
    "R2 drop floor check": ("if not step[i] > min_step:", "if False:"),
    "R2 drop t50>0 check": ('if not tt["t50"][i] > 0:', "if False:"),
    "R2 drop settle check": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if False:"),
    "R2 K_NOISE 10 -> 3": ("K_NOISE = 10.0", "K_NOISE = 3.0"),
    "R2 K_NOISE 10 -> 40": ("K_NOISE = 10.0", "K_NOISE = 40.0"),
    "R2 SETTLE_TOL 0.15 -> 0.5": ("SETTLE_TOL = 0.15", "SETTLE_TOL = 0.5"),
    "R2 SETTLE_TOL 0.15 -> 0.05": ("SETTLE_TOL = 0.15", "SETTLE_TOL = 0.05"),
    "R2 floor > -> >=": ("if not step[i] > min_step:", "if not step[i] >= min_step:"),
    "R2 passed ignores valid": ('passed = valid & (tt["t50"] <= T10_PASS_MS)', 'passed = tt["t50"] <= T10_PASS_MS'),
    "R2 abs(step) removed in settle": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(drift[i]) <= SETTLE_TOL * step[i]:"),
    "R2 t50 > 0 -> >= 0": ('if not tt["t50"][i] > 0:', 'if not tt["t50"][i] >= 0:'),
    "R2 isfinite check removed": ("or not np.isfinite(torque).all()", ""),
    "R2 MIN_REPEATS 10 -> 9": ("MIN_REPEATS = 10", "MIN_REPEATS = 9"),
    # FC new: quiet-at-T0
    "N QUIET_TOL 0.10 -> 0.20": ("QUIET_TOL = 0.10", "QUIET_TOL = 0.20"),
    "N QUIET_TOL 0.10 -> 0.15": ("QUIET_TOL = 0.10", "QUIET_TOL = 0.15"),
    "N QUIET_TOL 0.10 -> 0.06": ("QUIET_TOL = 0.10", "QUIET_TOL = 0.06"),
    "N quiet one-sided (+ only)": ("if not abs(start[i]) <= QUIET_TOL * abs(step[i]):", "if not start[i] <= QUIET_TOL * abs(step[i]):"),
    "N quiet uses T0-1 sample": ("start = y[:, int(round(T0 * FS))] - base", "start = y[:, int(round(T0 * FS)) - 1] - base"),
    "N quiet uses T0-10 ms sample": ("start = y[:, int(round(T0 * FS))] - base", "start = y[:, int(round(T0 * FS)) - 20] - base"),
    "N quiet check removed": ("if not abs(start[i]) <= QUIET_TOL * abs(step[i]):", "if False:"),
    # tail
    "N tail check removed": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if False:"),
    "N tail tol 0.15 -> 0.25": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(tail[i]) <= 0.25 * abs(step[i]):"),
    "N tail tol 0.15 -> 0.10": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(tail[i]) <= 0.10 * abs(step[i]):"),
    "N tail one-sided": ("if not abs(tail[i]) <= SETTLE_TOL * abs(step[i]):", "if not tail[i] <= SETTLE_TOL * abs(step[i]):"),
    "N TAIL starts 20 samples later": ("TAIL = slice(PLAT.stop, None)", "TAIL = slice(PLAT.stop + 20, None)"),
    "N TAIL first 50 samples only": ("TAIL = slice(PLAT.stop, None)", "TAIL = slice(PLAT.stop, PLAT.stop + 50)"),
    "N tail vs PLAT_B mean": ("tail = y[:, TAIL].mean(axis=1) - y[:, PLAT].mean(axis=1)", "tail = y[:, TAIL].mean(axis=1) - y[:, PLAT_B].mean(axis=1)"),
    # crossing holds
    "N held check removed": ("if not held[i]:", "if False:"),
    "N CONFIRM_LEVEL 0.75 -> 0.5": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.5"),
    "N CONFIRM_LEVEL 0.75 -> 0.9": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.9"),
    "N CONFIRM_LEVEL 0.75 -> 0.25": ("CONFIRM_LEVEL = 0.75", "CONFIRM_LEVEL = 0.25"),
    "N CONFIRM_MS 10 -> 5": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 5.0"),
    "N CONFIRM_MS 10 -> 20": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 20.0"),
    "N CONFIRM_MS 10 -> 1": ("CONFIRM_MS = 10.0", "CONFIRM_MS = 1.0"),
    "N median -> mean": ("np.median(y[i, f : f + w]) >= level[i]", "np.mean(y[i, f : f + w]) >= level[i]"),
    "N median >= -> >": ("np.median(y[i, f : f + w]) >= level[i]", "np.median(y[i, f : f + w]) > level[i]"),
    "N window starts f+1": ("np.median(y[i, f : f + w])", "np.median(y[i, f + 1 : f + 1 + w])"),
    "N held frac 0.5 -> 0.4": ("held = crossing_confirmed(y, 0.5)", "held = crossing_confirmed(y, 0.4)"),
    "N never-crossing -> True": ("hit[i].any() and np.median", "np.median"),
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
    return name, failed, r.stdout.strip().splitlines()[-1], full
with ThreadPoolExecutor(2) as ex:
    res = list(ex.map(run1, MUT.items()))
surv = []
for name, failed, last, full in res:
    st = "KILLED" if failed else "SURVIVES (fast tests)"
    if not failed: surv.append(name)
    print(f"{name:36s} {st:22s} {last} {full} {failed[:4]}{' ...' if len(failed) > 4 else ''}")
print("survivors of fast tests:", surv)
