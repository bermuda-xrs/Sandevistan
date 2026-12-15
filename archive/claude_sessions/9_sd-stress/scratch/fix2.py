p='/workspace/sv-sdstress/scripts/sd_stress.py'; s=open(p).read()
s=s.replace('sim.fmt(','_fmt(')
a='''def _need(d: dict) -> str:'''
assert s.count(a)==1
s=s.replace(a,'''def _fmt(k: int, n: int) -> str:
    return sim.fmt(k, n) if n else "—"


'''+a)
a='''    if b is not None:
        pr ='''
assert s.count(a)==1
s=s.replace(a,'''    if b is not None and min(ms) > 0:
        pr =''')
s=s.replace('''def _fmt(k: int, n: int) -> str:
    return _fmt(k, n)''','''def _fmt(k: int, n: int) -> str:
    return sim.fmt(k, n)''')
open(p,'w').write(s)
