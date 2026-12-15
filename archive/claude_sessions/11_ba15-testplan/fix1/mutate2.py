"""Mutants of the new code; each must fail tests/test_ba15_numcheck.py. One process, scratch copy."""
import shutil, subprocess, sys
from pathlib import Path
src = Path("/workspace/sv-ba15"); tmp = Path("/workspace/claude_sessions/11_ba15-testplan/fix1/mut"); shutil.rmtree(tmp, ignore_errors=True)
for d in ("scripts", "docs", "tests"): shutil.copytree(src/d, tmp/d, ignore=shutil.ignore_patterns("__pycache__"))
f = tmp/"scripts/ba15_numcheck.py"; orig = f.read_text()
M = [("sample=0.40,", "sample=0.50,"), ("T_CAP_DEV = 7.898894154818326", "T_CAP_DEV = 7.8"), ("RIG = dict(th_stroke=10.0", "RIG = dict(th_stroke=12.0"),
     ("ti = TOL_MODEL_MS * INPUT_SHARE", "ti = TOL_MODEL_MS"), ("rig[\"T_abs_peak\"] = rig[\"T_abs_ideal\"] * RIG[\"abs_profile\"]", "rig[\"T_abs_peak\"] = rig[\"T_abs_ideal\"]"),
     ("fs = math.ceil(fs_min / FS_STEP_KHZ) * FS_STEP_KHZ", "fs = math.floor(fs_min / FS_STEP_KHZ) * FS_STEP_KHZ"),
     ("N_MIN_CELL, T_RESET_MIN = 0.15, 0.1, 10, 1.0", "N_MIN_CELL, T_RESET_MIN = 0.15, 0.1, 9, 1.0"), ("HOLD_FRACS = (0.0, 0.5, 1.0)", "HOLD_FRACS = (0.0, 0.25, 1.0)"),
     ("(kcap + A[\"hold_nom\"]) * th_u", "kcap * th_u"), ("bud[\"ang_unc_deg\"] = enc_res + w200_max", "bud[\"ang_unc_deg\"] = w200_max")]
n = 0
for a, b in M:
    assert a in orig, a
    f.write_text(orig.replace(a, b, 1))
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "tests/test_ba15_numcheck.py"], cwd=tmp, capture_output=True, text=True, timeout=60); k = r.returncode != 0
    except subprocess.TimeoutExpired: k = True
    n += k; print("KILLED " if k else "SURVIVED", a[:50], "->", b[:50])
print(f"{n}/{len(M)} killed")
