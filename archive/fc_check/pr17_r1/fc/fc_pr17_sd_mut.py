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
