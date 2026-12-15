"""Assemble docs/ml-ramp-onset-results.md: prose + tables copied from the script outputs (no retyping)."""
D = "/workspace/claude_sessions/3_ml-ramp-onset"
t, c = open(D + "/out/tables.md").read(), open(D + "/out/checks.md").read()
doc = open(D + "/head.md").read() + t + "\n## Check tables (`ml_ramp_row12_checks.py`)\n\n" + c + "\n" + open(D + "/tail.md").read()
repro = """
## Reproduce
```
python scripts/ml_ramp_row12_sim.py simulate --studies 0:25 --out out/ml/raw_0000.npz --procs 6   # ... to 975:1000
python scripts/ml_ramp_row12_sim.py score out/ml/raw_*.npz --out out/ml/scored.json
python scripts/ml_ramp_row12_sim.py report out/ml/scored.json --out out/ml/tables.md
python scripts/ml_ramp_row12_checks.py --raw 'out/ml/raw_*.npz' --scored out/ml/scored.json --out out/ml/checks.md
```
Raw data, scored results, audit scripts and logs: `/workspace/claude_sessions/3_ml-ramp-onset/` (`out/`, `audit.py`, `miss_cause.py`, `prechecks.py`, `run_full.sh`, `run_full.log`). They are not committed.
"""
open("/workspace/sv-s3/docs/ml-ramp-onset-results.md", "w").write(doc + repro)
