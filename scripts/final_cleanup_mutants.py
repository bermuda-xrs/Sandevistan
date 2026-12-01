"""Re-run the mutants this PR's new tests are meant to kill (final cleanup). Output: results/final_cleanup/mutants.txt.

Each mutant is a one-line edit of a script, copied into a scratch tree (symlinks to results/ docs/ and the other
scripts) with the committed tests copied beside it. A mutant is KILLED if a test fails.
Usage: PYTHONPATH=src python scripts/final_cleanup_mutants.py <scratch-dir>   (scratch dir must not exist)
"""
# ruff: noqa: E501

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MUTANTS = [
    # (name, script, old, new, test file, -k)
    (
        "t10 FC#5 quiet tol scaled by plateau level",
        "t10_protocol.py",
        "abs(start[i]) <= QUIET_TOL * abs(step[i])",
        "abs(start[i]) <= QUIET_TOL * abs(y[i, PLAT].mean())",
        "test_t10_guard.py",
        "baseline",
    ),
    (
        "t10 FC#5 hold level without the baseline",
        "t10_protocol.py",
        "level = base + CONFIRM_LEVEL * (thr - base)",
        "level = CONFIRM_LEVEL * (thr - base)",
        "test_t10_guard.py",
        "baseline",
    ),
    (
        "sd_stress sensitivity: all rises read the 10 ms EMG",
        "sd_stress.py",
        '(_D["imu"][:, ci, 0] - _D["emg"][:, ri]) * 1000.0',
        '(_D["imu"][:, ci, 0] - _D["emg"][:, 0]) * 1000.0',
        "test_sd_stress.py",
        "sensitivity",
    ),
    (
        "sd_stress sensitivity: no-detector row at 68.67 ms",
        "sd_stress.py",
        'LEADS[0] + _D["off"][:, ci]',
        '(LEADS[0] - 6.0) + _D["off"][:, ci]',
        "test_sd_stress.py",
        "sensitivity",
    ),
    (
        "sd_stress sensitivity: no-detector row on config-0 offsets",
        "sd_stress.py",
        'LEADS[0] + _D["off"][:, ci]',
        'LEADS[0] + _D["off"][:, 0]',
        "test_sd_stress.py",
        "sensitivity",
    ),
    (
        "sd_stress SENS_MARGINS 9 -> 10",
        "sd_stress.py",
        "8.0, 9.0)  # ms",
        "8.0, 10.0)  # ms",
        "test_sd_stress.py",
        "sensitivity",
    ),
]


def main(scratch):
    scratch = Path(scratch)
    (scratch / "tests").mkdir(parents=True)
    (scratch / "scripts").mkdir()
    for d in ("results", "docs"):
        os.symlink(ROOT / d, scratch / d)
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
    for name, script, old, new, tfile, k in MUTANTS:
        for f in (ROOT / "scripts").glob("*.py"):
            dst = scratch / "scripts" / f.name
            if dst.is_symlink() or dst.exists():
                dst.unlink()
            os.symlink(f, dst)
        src = (ROOT / "scripts" / script).read_text()
        assert src.count(old) == 1, (name, old)
        dst = scratch / "scripts" / script
        dst.unlink()
        dst.write_text(src.replace(old, new))
        (scratch / "tests" / tfile).write_text((ROOT / "tests" / tfile).read_text())
        r = subprocess.run(
            [sys.executable, "-m", "pytest", f"tests/{tfile}", "-q", "-k", k, "-p", "no:cacheprovider"],
            cwd=scratch,
            env=env,
            capture_output=True,
            text=True,
        )
        failed = [ln for ln in r.stdout.splitlines() if ln.startswith("FAILED")]
        print(
            f"{'KILLED  ' if r.returncode == 1 and failed else 'SURVIVES'} {name}  ({len(failed)} failing tests)"
        )


if __name__ == "__main__":
    main(sys.argv[1])
