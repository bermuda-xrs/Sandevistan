"""FC round 2, PR #13 @88e46e36: mutate guard() and run tests/test_t10_guard.py (minus the 30 s regeneration test)
against each mutant in a scratch copy. A mutant 'survives' if every test passes. SYNTHETIC. Read-only."""
import os, shutil, subprocess, sys
R = "/workspace/sv-r2minors"; M = "/workspace/claude_sessions/16_r2-minors/fc_reruns/out/mut13"
src = open(f"{R}/scripts/t10_protocol.py").read()
MUT = {
    "drop K_NOISE check": ("if not step[i] > K_NOISE * base_sd[i]:", "if False:"),
    "drop floor check": ("if not step[i] > min_step:", "if False:"),
    "drop t50>0 check": ('if not tt["t50"][i] > 0:', "if False:"),
    "drop settle check": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if False:"),
    "K_NOISE 10 -> 3": ("K_NOISE = 10.0", "K_NOISE = 3.0"),
    "K_NOISE 10 -> 40": ("K_NOISE = 10.0", "K_NOISE = 40.0"),
    "SETTLE_TOL 0.15 -> 0.5": ("SETTLE_TOL = 0.15", "SETTLE_TOL = 0.5"),
    "SETTLE_TOL 0.15 -> 0.05": ("SETTLE_TOL = 0.15", "SETTLE_TOL = 0.05"),
    "floor > -> >=": ("if not step[i] > min_step:", "if not step[i] >= min_step:"),
    "passed ignores valid (round-1 bug)": ('passed = valid & (tt["t50"] <= T10_PASS_MS)', 'passed = tt["t50"] <= T10_PASS_MS'),
    "abs(step) removed in settle": ("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if not abs(drift[i]) <= SETTLE_TOL * step[i]:"),  # RERUN PATCH: pattern made unique, the tail check now also uses SETTLE_TOL * abs(step[i])
    "t50 > 0 -> t50 >= 0": ('if not tt["t50"][i] > 0:', 'if not tt["t50"][i] >= 0:'),
    "isfinite check removed": ("or not np.isfinite(torque).all()", ""),
    "MIN_REPEATS 10 -> 9": ("MIN_REPEATS = 10", "MIN_REPEATS = 9"),
}
for name, (a, b) in MUT.items():
    assert src.count(a) == 1, name
    d = f"{M}/{name.replace(' ', '_').replace('>', 'gt').replace('(', '').replace(')', '')}"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(f"{d}/scripts"); shutil.copytree(f"{R}/tests", f"{d}/tests")
    open(f"{d}/scripts/t10_protocol.py", "w").write(src.replace(a, b))
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_t10_guard.py",
                        "-k", "not committed"], cwd=d, capture_output=True, text=True)
    last = r.stdout.strip().splitlines()[-1]
    failed = sorted({l.split("::")[1].split(" ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")})
    print(f"{name:38s} {'KILLED' if r.returncode else 'SURVIVED'} | {last} | {failed}")
