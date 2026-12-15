"""Mutation check: each mutant of ba15_numcheck.py must fail its tests. Works on a scratch copy."""
import shutil, subprocess, sys
from pathlib import Path
src = Path("/workspace/sv-ba15"); tmp = Path("/workspace/claude_sessions/11_ba15-testplan/mut"); shutil.rmtree(tmp, ignore_errors=True)
for d in ("scripts", "docs", "tests"): shutil.copytree(src/d, tmp/d, ignore=shutil.ignore_patterns("__pycache__"))
f = tmp/"scripts/ba15_numcheck.py"; orig = f.read_text()
M = [("binom.cdf(c, n, p) > alpha", "binom.cdf(c, n, p) >= 1.2*alpha"), ("return 1 + (m - 1) * Fr(icc)", "return 1 + m * Fr(icc)"),
     ("G * math.cos(x[0])", "G"), ("if t < td else", "if t <= -1 else"), ("q = p + (1 - p) * float(icc)", "q = p + float(icc)"),
     ("f = (1 - icc) / icc", "f = 1 / icc"), ("STOP_DEG = 10.0, 200.0, 15.0", "STOP_DEG = 10.1, 200.0, 15.0"),
     ("if d <= i)", "if d <= i + 1)"), ("if d > i}", "if d >= i}"), ("acc[0] = 1.0", "acc[0] = 0.9"), ("FC_P = (0.20, 0.33)", "FC_P = (0.02, 0.33)")]
n = 0; M = M[7:]
for a, b in M:
    assert a in orig, a
    f.write_text(orig.replace(a, b, 1))
    try: r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "tests/test_ba15_numcheck.py"], cwd=tmp, capture_output=True, text=True, timeout=45); k = r.returncode != 0
    except subprocess.TimeoutExpired: k = "timeout"
    n += bool(k); print("KILLED (timeout)" if k == "timeout" else "KILLED " if k else "SURVIVED", a, "->", b)
f.write_text(orig); print(f"{n}/{len(M)} killed")
