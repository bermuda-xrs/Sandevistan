# Runs an HE script unmodified, redirecting any /workspace/exo/<HE file> path to this scratch dir (read and write).
import builtins, sys, runpy, pathlib, os
S = pathlib.Path(__file__).parent.resolve()
NAMES = {"default_k_out.json", "Default_k_proposal_RevB.md", "calc_default_k.py", "numcheck_default_k.py", "render_default_k_md.py"}
_o = builtins.open
def op(f, *a, **k):
    p = str(f)
    if p.startswith("/workspace/exo/") and os.path.basename(p) in NAMES: f = S / os.path.basename(p)
    return _o(f, *a, **k)
builtins.open = op
_rt = pathlib.Path.read_text
def rt(self, *a, **k):
    p = str(self)
    if p.startswith("/workspace/exo/") and self.name in NAMES: self = S / self.name
    return _rt(self, *a, **k)
pathlib.Path.read_text = rt
sys.argv = [sys.argv[1]]; runpy.run_path(sys.argv[0], run_name="__main__")
