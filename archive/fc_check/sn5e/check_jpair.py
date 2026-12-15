import pint; u=pint.UnitRegistry()
need=4.8380; k=1.266; k100=1.586; lim=10.0
ozin=(1*u.ozf*u.inch).to(u.N*u.m).m
print("480ozin",480*ozin,"446ozin",446*ozin,"3.15Nm in ozin",3.15/ozin,"2.893 in ozin",2.893/ozin,"band",50/480)
print("dims mm",(3.0*u.inch).to(u.mm),(2.3*u.inch).to(u.mm),"2 units length",(4.6*u.inch).to(u.mm))
print("heat per unit",77.03/2,(77.03/2)/57,"price 2x",2*836.31)
for t in [0.05,0.104]:
    # equal margin: Tmin/need-1 == lim/(Tmax*k100)-1, Tmin=Tmax*(1-t)/(1+t)
    r=(1-t)/(1+t); Tmax=(lim*need/(k100*r))**0.5; Tmin=Tmax*r
    print(f"t={t}: Tmax {Tmax:.4f} unit {Tmax/2:.4f} Tmin {Tmin:.4f} fwd {Tmin/need-1:+.4f} 100mm {Tmax*k100:.4f} m {lim/(Tmax*k100)-1:+.4f} arm {Tmax*k:.4f}")
    # original setting Tmax=10/k100
    Tm=lim/k100; print(f"   orig setting Tmax {Tm:.4f} Tmin {Tm*r:.4f} fwd {Tm*r/need-1:+.4f}")
print("allowed tol at orig",( (lim/k100)-need)/((lim/k100)+need))
