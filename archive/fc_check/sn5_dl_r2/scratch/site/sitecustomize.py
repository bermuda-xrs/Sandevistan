# Redirect any /workspace/exo/<HE DailyLiving file> read/write to the scratch dir (inherited by subprocesses via PYTHONPATH).
import builtins, pathlib, os, sys
S = pathlib.Path("/workspace/fc_check/sn5_dl_r2/scratch")
NAMES = {"SN5_DailyLiving_Package_RevB.md", "SN5_DailyLiving_RevB_out.json", "calc_SN5_DailyLiving_RevB.py",
         "numcheck_SN5_DailyLiving_RevB.py", "render_SN5_DailyLiving_RevB_md.py"}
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
# subprocess.run([python, "/workspace/exo/calc..."]) -> scratch copy
import subprocess
_r = subprocess.run
def run(args, *a, **k):
    if isinstance(args, (list, tuple)): args = [str(red(x)) for x in args]
    return _r(args, *a, **k)
subprocess.run = run
_ins = sys.path.insert
