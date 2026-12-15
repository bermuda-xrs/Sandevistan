# FC independent check of HE §3.5e side table (inputs: Researchy datasheet values as posted)
import pint, math
u=pint.UnitRegistry()
need=4.838*u.N*u.m; cap=6.3191*u.N*u.m; sports=1066*u.deg/u.s
V={"18":18*u.V,"21.6":21.6*u.V,"25.2":25.2*u.V}
lo_ratio=(18/22.3)/(0.105*9)
M={"RevC":dict(KtN=3.0,R=0.6,eta=0.855),
 "AK80-9":dict(Kt=0.105,N=9,R=0.170,Tpk=18,Trat=9,Irat=10.3,Vr=[48]),
 "AK70-10":dict(Kt=0.095,N=10,R=0.272,Tpk=24.8,Trat=8.3,Irat=8.8,Vr=[24,48]),
 "AK60-6":dict(Kt=0.078,N=6,R=0.202,Tpk=9,Trat=3,Irat=6.5,Vr=[24])}
print("lo_ratio",round(lo_ratio,4))
for n,a in M.items():
    hi=a.get("KtN",a.get("Kt",0)*a.get("N",0))*u.N*u.m/u.A
    lo=hi*lo_ratio
    w={k:(v/hi).to(u.rad/u.s).to(u.deg/u.s).m for k,v in V.items()}
    marg=(V["18"]/hi*u.rad).to(u.deg/u.s)/sports-1
    b=(hi**2/(a["R"]*u.ohm)).to(u.N*u.m*u.s/u.rad*u.rad**2)
    out=f"{n}: KtN {hi.m:.4f}/{lo.m:.4f} onset {[round(x,1) for x in w.values()]} margin18 {marg.m:+.4f} damp {b.m:.4f}"
    if n=="RevC":
        out+=f" I_nom {(need/(hi*0.855)).to(u.A).m:.4f} I_worstlo_eta0.90 {(need/(lo*0.90)).to(u.A).m:.4f}"
    else:
        I=(need/(lo*0.90)).to(u.A).m
        out+=f" I_need {I:.4f} ({I/a['Irat']:.4f} rated) need/Trat {need.m/a['Trat']:.4f} Tpk/cap {a['Tpk']/cap.m:.4f} over24 {25.2/24-1:+.4f} nom/maxVr {21.6/max(a['Vr']):.4f}"
    print(out)
# Rev B1 100mm figures (fixed setting, k100=1.586, Ts set at eta 0.95)
Tcl=10/1.586; Ncap=5
Ts=Tcl*0.95/Ncap
for e in [0.95,0.90,0.85]: print("eta",e,"100mm",round(Ts*Ncap/e*1.586,4))
