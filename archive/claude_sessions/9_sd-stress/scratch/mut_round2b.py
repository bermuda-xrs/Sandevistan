"""FC PR #16 round 1/3: light mutation test of tests/test_sd_stress.py against scripts/sd_stress.py (head 358acf5).
Each mutant is one plausible bug, applied to a scratch copy; killed = test_sd_stress.py fails. SYNTHETIC. Read-only."""
import shutil, subprocess, sys
SRC = "/workspace/sv-sdstress"; DST = "/workspace/claude_sessions/9_sd-stress/scratch/mut"
M = [
 ("bound > gate -> >=", "(lb > sim.GATE_MS)", "(lb >= sim.GATE_MS)"),
 ("c>=2 check dropped", "return (c >= 2) & ", "return "),
 ("bootstrap percentiles 2.5/97.5 -> 5/95", "np.percentile(boot, [2.5, 97.5]", "np.percentile(boot, [5, 95]"),
]
orig = open(f"{SRC}/scripts/sd_stress.py").read()
shutil.rmtree(DST, ignore_errors=True); shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns(".git", ".ruff_cache", ".pytest_cache", "__pycache__"))
def run():
    p = subprocess.run(["/workspace/venvs/py312/bin/python", "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "tests/test_sd_stress.py"],
                       cwd=DST, capture_output=True, text=True, env={"PYTHONPATH": "src", "PATH": "/usr/bin:/bin"})
    return p.returncode, (p.stdout.strip().splitlines() or [""])[-1]
rc, last = run(); print("baseline:", rc, last); assert rc == 0
killed = 0
for name, a, b in M:
    assert orig.count(a) == 1, (name, orig.count(a))
    open(f"{DST}/scripts/sd_stress.py", "w").write(orig.replace(a, b))
    rc, last = run(); k = rc != 0; killed += k
    print(f"{'KILLED ' if k else 'SURVIVED'} | {name} | {last}")
open(f"{DST}/scripts/sd_stress.py", "w").write(orig)
print(f"killed {killed} of {len(M)}")
