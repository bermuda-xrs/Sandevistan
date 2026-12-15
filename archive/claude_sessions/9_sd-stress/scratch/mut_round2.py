"""FC PR #16 round 1/3: light mutation test of tests/test_sd_stress.py against scripts/sd_stress.py (head 358acf5).
Each mutant is one plausible bug, applied to a scratch copy; killed = test_sd_stress.py fails. SYNTHETIC. Read-only."""
import shutil, subprocess, sys
SRC = "/workspace/sv-sdstress"; DST = "/workspace/claude_sessions/9_sd-stress/scratch/mut"
M = [
 ("t quantile 0.95->0.975", "stats.t.ppf(0.95, c - 1)", "stats.t.ppf(0.975, c - 1)"),
 ("bound > gate -> >=", "(lb > sim.GATE_MS)", "(lb >= sim.GATE_MS)"),
 ("miss cap <= -> <", "<= MAX_MISSED)", "< MAX_MISSED)"),
 ("SD ddof c-1 -> c", "/ (c - 1))", "/ c)"),
 ("miss cap dropped", "& (q.sum(1) / (n * N_SESSIONS * N_TRIALS) <= MAX_MISSED)", ""),
 ("MAX_MISSED 0.10 -> 0.20", "MAX_MISSED = 0.10", "MAX_MISSED = 0.20"),
 ("c>=2 check dropped", "return (c >= 2) & ", "return "),
 ("subject mean = mean of all trials (not of session means)",
  "    return mean, (~ok).sum(axis=(1, 2))", "    mean = np.nanmean(lead, (1, 2))\n    return mean, (~ok).sum(axis=(1, 2))"),
 ("subject SD scaled by session ratio", "so=d[\"so\"] * (cfg[0] / sim.SD_SUBJECT)", "so=d[\"so\"] * (cfg[1] / sim.SD_SESSION)"),
 ("trial SD not rescaled", "eps=d[\"eps\"] * (cfg[2] / sim.SD_TRIAL))", "eps=d[\"eps\"])"),
 ("every config uses design offsets", "a = sim.angle_signal(study, i, j, k, ton[j, k], L + offs[ci][j, k])",
  "a = sim.angle_signal(study, i, j, k, ton[j, k], L + offs[1][j, k])"),
 ("baseline_rest_ok ignored", "res.onset_s if res.baseline_rest_ok and res.onset_s is not None", "res.onset_s if res.onset_s is not None"),
 ("bias removed with wrong sign", "((\"raw\", lead), (\"unb\", lead - bias))", "((\"raw\", lead), (\"unb\", lead + bias))"),
 ("detector error sign flipped", "err = lead - true", "err = true - lead"),
 ("POWER_TARGET 0.8 -> 0.85", "POWER_TARGET = 0.8", "POWER_TARGET = 0.85"),
 ("effect off by 1 ms", "effect, sd = float(np.nanmean(mean) - sim.GATE_MS)", "effect, sd = float(np.nanmean(mean) - sim.GATE_MS - 1.0)"),
 ("bootstrap percentiles 2.5/97.5 -> 5/95", "np.percentile(boot, [2.5, 97.5]", "np.percentile(boot, [5, 95]"),
 ("bootstrap resample size halved", "pick = rng.integers(0, mean.size, mean.size)", "pick = rng.integers(0, mean.size, mean.size // 2)"),
 ("nct alpha 0.05 -> 0.10", "SampleSize.required_subjects(sd**2, 0.0, effect, 0.05,", "SampleSize.required_subjects(sd**2, 0.0, effect, 0.10,"),
 ("crossing in n not sqrt(n)", "return float(root**2) if root > 0 else 0.0", "return float(root) if root > 0 else 0.0"),
 ("probit fit stops after 1 Fisher-scoring iteration", "    for _ in range(100):", "    for _ in range(1):"),
 ("load: duplicate/missing chunk check dropped", "    assert ids.tolist() == list(range(first, first + studies)), \"missing, duplicate or unexpected studies\"\n", ""),
 ("realised session var: no trial correction", "v_se = s.var(-1, ddof=1).mean() - v_tr / N_TRIALS", "v_se = s.var(-1, ddof=1).mean()"),
 ("Fisher two-sided -> greater", "stats.fisher_exact([[c[\"k\"], c[\"m\"] - c[\"k\"]], [k, n - k]])[1]",
  "stats.fisher_exact([[c[\"k\"], c[\"m\"] - c[\"k\"]], [k, n - k]], alternative=\"greater\")[1]"),
 ("ROW12_DOC 10 ms power 209 -> 199", "{\"power\": {10: 209,", "{\"power\": {10: 199,"),
 ("N_GRID drops 512", ", 400, 512)", ", 400)"),
 ("CHUNK 25 -> 24 (overlap-free still?)", "N_STUDIES, STUDY0, CHUNK = 1000, 1000, 25", "N_STUDIES, STUDY0, CHUNK = 1000, 1000, 24"),
 ("sensitivity shift sign flipped", "lead + (m - 6.0)", "lead - (m - 6.0)"),
 ("report claims: CP bound uses lower", "sim.clopper_pearson(x[\"k\"], x[\"m\"])[1] for x in cells", "sim.clopper_pearson(x[\"k\"], x[\"m\"])[0] for x in cells"),
 ("STUDY0 1000 -> 0 (reuses row-12 ids)", "N_STUDIES, STUDY0, CHUNK = 1000, 1000, 25", "N_STUDIES, STUDY0, CHUNK = 1000, 0, 25"),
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
