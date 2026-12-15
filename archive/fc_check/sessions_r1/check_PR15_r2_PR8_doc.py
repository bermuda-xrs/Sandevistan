"""FC PR #15: (1) the count-test docstring examples actually run; (2) test bodies of tests/test_synthetic_source_seeds.py
unchanged 0700330 -> 8210348 except docstrings (AST); (3) whole-file diff. SYNTHETIC. Read-only."""
import ast, subprocess, numpy as np
R = "/workspace/fc_check/sessions_r1/src_PR15_r2/repo"
show = lambda c, p: subprocess.run(["git", "-C", R, "show", f"{c}:{p}"], capture_output=True, text=True, check=True).stdout
P = "tests/test_synthetic_source_seeds.py"
def strip(src):
    t = ast.parse(src)
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and n.body and isinstance(n.body[0], ast.Expr) \
                and isinstance(getattr(n.body[0], "value", None), ast.Constant) and isinstance(n.body[0].value.value, str):
            n.body = n.body[1:] or [ast.Pass()]
    return ast.dump(t)
a, b = show("0700330", P), show("8210348", P)
print("AST without docstrings identical:", strip(a) == strip(b))
fa = {n.name: ast.dump(n) for n in ast.parse(a).body if isinstance(n, ast.FunctionDef)}
fb = {n.name: ast.dump(n) for n in ast.parse(b).body if isinstance(n, ast.FunctionDef)}
print("functions with any AST change (incl docstring):", [k for k in fa if fa[k] != fb.get(k)])
print(subprocess.run(["git", "-C", R, "diff", "0700330", "8210348", "--", P], capture_output=True, text=True).stdout)
# docstring examples
ss = np.random.SeedSequence(12345).spawn(2)[1]
g1 = np.random.Generator(np.random.PCG64(ss)); print("Generator(PCG64(spawned ss)) runs:", type(g1).__name__, g1.normal(size=2))
g2 = np.random.Generator(np.random.PCG64(7)); print("Generator(PCG64(seed)) runs:", g2.normal(size=1))
try:
    np.random.Generator(ss); print("Generator(SeedSequence) runs (unexpected)")
except Exception as e: print("old example Generator(SeedSequence) still fails:", type(e).__name__, e)
print("default_rng(ss) == Generator(PCG64(ss)) streams:", np.array_equal(np.random.default_rng(ss).normal(size=5), np.random.Generator(np.random.PCG64(ss)).normal(size=5)))
