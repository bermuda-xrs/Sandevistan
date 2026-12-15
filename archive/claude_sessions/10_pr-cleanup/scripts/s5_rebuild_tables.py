"""Rebuild S5 results/{digest,tables}.md from the committed report.json with the committed run_sim.py (SYNTHETIC)."""
import json, sys
from pathlib import Path
D = Path("/workspace/sv-s5/research/causal_detectors"); sys.path[:0] = ["/workspace/sv-s5/src", "/workspace/sv-s5/tests", str(D)]
import run_sim
rep = json.loads((D / "results/report.json").read_text())
out = Path(sys.argv[1]) if len(sys.argv) > 1 else D / "results"
run_sim.tables(rep, out / "tables.md"); run_sim.digest(rep, out / "digest.md")
