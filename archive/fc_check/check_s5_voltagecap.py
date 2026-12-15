import pint; u=pint.UnitRegistry()
Ts=7.90*u.N*u.m; lim=8*u.N*u.m
for w0d in (360,540):
    w0=(w0d*u.deg/u.s).to(u.rad/u.s); b=(Ts/w0).to(u.N*u.m*u.s/u.rad)
    fwd={w:(Ts*(1-w/w0d)).m for w in (90,180)}
    # arm drives joint opposite to commanded torque: back-EMF adds to V_bus, I=(V+Ke*w)/R
    rev={w:(Ts*(1+w/w0d)).m for w in (45,90,180,w0d)}
    wcross=( (lim/Ts-1)*w0d )
    print(w0d, f"b={b.m:.3f}", {k:round(v,3) for k,v in fwd.items()}, "reverse:",{k:round(v,3) for k,v in rev.items()}, f"exceeds 8 N·m above {wcross:.2f} deg/s reverse")
