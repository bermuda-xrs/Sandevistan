import pint, math; u=pint.UnitRegistry()
need=4.8380; Tsmax=1.1980; fwdfac=5.1485/1.0839  # N_cap*eta_cap from my Rev B model
print("fwdfac",fwdfac)
for t in [0.05,0.10,50/480]:
    Tsmin=Tsmax*(1-t)/(1+t); f=Tsmin*fwdfac
    print(f"upstream t={t:.4f}: fwd_min {f:.4f} margin {f/need-1:+.4f}")
# max tol upstream: Tsmax*(1-t)/(1+t)*fwdfac=need
r=need/(Tsmax*fwdfac); print("upstream max tol",(1-r)/(1+r))
for Tm in [6.304,6.3052]:
    r=(1-50/480)/(1+50/480); print("pair",Tm,"stock min",Tm*r, Tm*r/need-1)
for d_in in [0.625,0.75,0.875]:
    d=(d_in*u.inch).to(u.m)
    for T in [3.1526,6.3052]:
        tau=(16*T*u.N*u.m/(math.pi*d**3)).to(u.MPa)
        print(f"bore {d_in}in {d.to(u.mm):.2f} T {T}: tau {tau:.3f}")
