# Runs an HE script unmodified; any /workspace/exo/<Rev V file> path (read or write) goes to this scratch dir.
import builtins, sys, runpy, pathlib, os
S = pathlib.Path(__file__).parent.resolve()
NAMES = {"SN5_BenchC_rules_RevV.md", "SN5_RevV_out.json", "calc_SN5_RevV.py", "numcheck_SN5_RevV.py", "render_SN5_RevV_md.py", "run_RevV.exit"}
def red(p):
    s = str(p)
    return (S / os.path.basename(s)) if s.startswith("/workspace/exo/") and os.path.basename(s) in NAMES else p
_o = builtins.open
builtins.open = lambda f, *a, **k: _o(red(f), *a, **k)
for m in ("read_text", "write_text", "read_bytes", "write_bytes", "open"):
    orig = getattr(pathlib.Path, m)
    def mk(orig):
        def f(self, *a, **k): return orig(pathlib.Path(red(self)), *a, **k)
        return f
    setattr(pathlib.Path, m, mk(orig))
sys.path.insert(0, "/workspace/exo")
sys.argv = [sys.argv[1]]; runpy.run_path(sys.argv[0], run_name="__main__")
