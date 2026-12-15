"""Mutation check for the T10 guard tests. Copies scripts/ + tests/test_t10_guard.py + docs/t10 from the repo
into work/mut/<name>/, applies one source mutation to t10_protocol.py, runs pytest, records per-test outcome."""
import re, shutil, subprocess, sys
from pathlib import Path
REPO = Path(sys.argv[1]); W = Path(__file__).parent / "mut"; PY = sys.argv[2]
V = "    valid = np.array([not r for r in reasons])"
MUT = {
    "none": [],
    "guard_removed": [(V, "    valid = np.ones(len(y), bool)  # MUTANT")],
    "noise_check_removed": [("if not step[i] > K_NOISE * base_sd[i]:", "if False:")],
    "floor_removed": [("if not step[i] > min_step:", "if False:")],
    "after_T0_removed": [('if not tt["t50"][i] > 0:', "if False:")],
    "settle_removed": [("if not abs(drift[i]) <= SETTLE_TOL * abs(step[i]):", "if False:")],
    "sign_removed": [("if not step[i] > K_NOISE * base_sd[i]:", "if not abs(step[i]) > K_NOISE * base_sd[i]:"),
                     ("if not step[i] > min_step:", "if not abs(step[i]) > min_step:")],
    "sign_and_after_T0_removed": [("if not step[i] > K_NOISE * base_sd[i]:", "if not abs(step[i]) > K_NOISE * base_sd[i]:"),
                                  ("if not step[i] > min_step:", "if not abs(step[i]) > min_step:"),
                                  ('if not tt["t50"][i] > 0:', "if False:")],
}
for name, reps in MUT.items():
    d = W / name
    shutil.rmtree(d, ignore_errors=True)
    (d / "tests").mkdir(parents=True); (d / "docs").mkdir()
    shutil.copytree(REPO / "scripts", d / "scripts"); shutil.copytree(REPO / "docs" / "t10", d / "docs" / "t10")
    shutil.copy(REPO / "tests" / "test_t10_guard.py", d / "tests")
    p = d / "scripts" / "t10_protocol.py"; s = p.read_text()
    for a, b in reps:
        assert s.count(a) == 1, (name, a); s = s.replace(a, b)
    p.write_text(s)
    args = [PY, "-m", "pytest", "-q", "-rA", "-p", "no:cacheprovider", "tests/test_t10_guard.py"]
    if name not in ("none", "guard_removed"):
        args += ["-k", "not committed_outputs"]
    out = subprocess.run(args, cwd=d, capture_output=True, text=True).stdout
    res = re.findall(r"^(PASSED|FAILED) tests/test_t10_guard.py::(\S+)", out, re.M)
    failed = [t for o, t in res if o == "FAILED"]
    print(f"== {name}: {len(res) - len(failed)} passed, {len(failed)} failed")
    for t in failed: print(f"   FAILED {t}")
