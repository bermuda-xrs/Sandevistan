import ast,subprocess,sys
def src(rev,p): return subprocess.run(["git","-C","repo","show",f"{rev}:{p}"],capture_output=True,text=True,check=True).stdout
def strip(t):
    m=ast.parse(t)
    for n in ast.walk(m):
        if isinstance(n,(ast.Module,ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) and isinstance(n.body[0].value.value,str):
            n.body=n.body[1:] or [ast.Pass()]
    return ast.dump(m)
for p in ["scripts/row12_power_sim.py","tests/test_row12_power_sim_seeds.py"]:
    print(p,"AST identical ignoring docstrings:",strip(src("de14849",p))==strip(src("pr6",p)), "| identical incl docstrings:",ast.dump(ast.parse(src("de14849",p)))==ast.dump(ast.parse(src("pr6",p))))
