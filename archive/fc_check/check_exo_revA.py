"""Fact Checker Bot - independent check of EMG Elbow Exo Rev A (Hardware Engineer). Written from the package's formulas/inputs, not copied."""
import numpy as np, pint, math
u=pint.UnitRegistry(); Q=u.Quantity; g=Q(9.80665,"m/s^2")
def run(mb=80, mpay=2.0, af=0.5, apk=1000):
    M=Q(mb,"kg"); L=Q(0.27,"m")
    mfa=0.016*M; mh=0.006*M; rfa=0.43*L; rh=L+Q(0.06,"m"); rp=L+Q(0.08,"m")
    mp=Q(mpay,"kg"); md=Q(0.30,"kg"); rd=Q(0.12,"m")
    Mr=mfa*rfa+mh*rh+mp*rp+md*rd; Tg=(Mr*g).to("N*m")  # sin(90)=1
    J=(mfa*(rfa**2+(0.303*L)**2)+mh*rh**2+mp*rp**2+md*rd**2).to("kg*m^2")
    a=Q(apk,"deg/s^2").to("rad/s^2").m*Q(1,"1/s^2")
    Tin=(J*a).to("N*m"); Treq=Tg+Tin; Tas=af*Treq
    return dict(Mr=Mr.to("kg*m"),Tg=Tg,J=J,Tin=Tin,Treq=Treq,Tas=Tas,capSF=(Q(10,"N*m")/Tas).to(""),a=a,md=md,rd=rd)
R=run(); print({k:(round(v.m,4) if hasattr(v,'m') else v) for k,v in R.items()})
for mb in (60,100,120): r=run(mb=mb); print("m_body",mb,"T_as",round(r["Tas"].m,3),"capSF",round(r["capSF"].m,3))
# drivetrain
N=30; eta=0.9*0.95; Jr=Q(1e-5,"kg*m^2"); a=R["a"]
Tm=(Q(10,"N*m")/(N*eta)+Jr*a*N).to("N*m"); I=(Tm/Q(0.1,"N*m/A")).to("A")
for V in (21.6,18.0):
    w=((Q(V,"V")-I*Q(0.6,"ohm"))/Q(0.1,"V*s")).m*Q(1,"rad/s"); wm=(Q(180,"deg/s").to("rad/s")*N)
    print("V",V,"w_avail rpm",round(w.to("rpm").m,1),"need",round(wm.to("rpm").m,1),"SF",round((w/wm).to("").m,3))
print("Tm",Tm,"I",I,"Pcu",(I**2*Q(0.6,"ohm")).to("W"))
print("thermal Tm_rms",(Q(5,"N*m")/(N*eta)).to("N*m"),"SF",(Q(0.35,"N*m")/(Q(5,"N*m")/(N*eta))).to(""))
# planetary output torque at clutch slip (clutch between planetary and 5:1 capstan)
for lbl,T in (("slip fwd",Q(15,"N*m")/(5*0.95)),("slip backdriven",Q(15,"N*m")*0.95/5),("ideal",Q(15,"N*m")/5)):
    print("planetary out at",lbl,T.to("N*m"),"vs BOM rating 2.37 ->",bool(T.m<=2.37))
print("2.37 reproduced as Tm*6:",(Tm*6).to("N*m"))
# transparency
Tf=(Q(0.01,"N*m")*N/0.8).to("N*m"); Ti=(Jr*N**2*a).to("N*m")
Tfc=Tf*0.5+Ti; print("felt uncomp",(Tf+Ti),"with comp",Tfc)
Tdev_g=(R["md"]*g*R["rd"]).to("N*m"); Tdev_i=(R["md"]*R["rd"]**2*a).to("N*m")
print("device fore-side gravity",Tdev_g,"inertia",Tdev_i,"felt total w/ comp",(Tfc+Tdev_g+Tdev_i),"limit 0.5")
# cuff pressures
A=Q(0.06*0.10,"m^2")
for lbl,r in (("forearm r=0.20",Q(0.20,"m")),("upper cuff centre uc_dist+l/2=0.11",Q(0.11,"m"))):
    for T in (10,15):
        p=(Q(T,"N*m")/r/A).to("kPa"); print(lbl,"T",T,"p",round(p.m,2),"SF vs 20kPa",round(20/p.m,3))
# misalignment: relative displacement in forearm frame = (R(-dth)-I) e ; slider takes axial comp only
e=10.0; dth=np.radians(np.arange(0,125.01,0.1)); worst_trans=[]
for phi in np.radians(np.arange(0,360,1)):
    ax=e*(np.cos(phi-dth)-np.cos(phi)); tr=e*(np.sin(phi-dth)-np.sin(phi))
    worst_trans.append(np.abs(tr).max())
worst_trans=np.array(worst_trans)
print("|slip| max",2*e*math.sin(math.radians(62.5)),"mm; transverse (unabsorbed) best-case phi",round(worst_trans.min(),2),"worst",round(worst_trans.max(),2),"mm")
print("tissue force from best-case transverse k=2000N/m:",round(2000*worst_trans.min()/1000,2),"N")
for e2 in (10,100): print("e",e2,"mm -> |slip| max",round(2*e2*math.sin(math.radians(62.5)),1),"mm vs slider 30")
# link, bolts, bearing
Iz=8*25**3/12; sig=15000*12.5/Iz; print("Iz",Iz,"sig MPa",sig,"SF",276/sig,"tip defl",(15/0.22)*220**3/(3*68900*Iz))
Fb=75*(30+10)/20; L10=(4360/Fb)**3*1e6; rev=2000*2*125/360*365*3
print("F_b",Fb,"L10 (C=4.36kN SKF)",L10,"life rev",rev,"SF",L10/rev, "| pkg C=4000:",(4000/Fb)**3*1e6)
print("bolt tau",75/(2*8.78),"allow",0.6*580)
print("stop pin load at cap",10/0.02,"N, at clutch",15/0.02,"N (r_stop 20 mm)")
# filter, latency, battery, stack, ramp, mass, cost
print("AAF dB @25k",10*math.log10(1+(25000/500)**8),"@450",10*math.log10(1+(450/500)**8))
print("latency ms",100/2+5+2+0.35/30*1000)
E=15*3; print("E",E,"pack",E/0.8,"cells kg",E/0.8/200,"pack kg",E/0.8/200*1.3)
t=np.array([0.05,0.0125,0.10,0.02]); print("WC",t.sum(),math.degrees(t.sum()/20),"RSS",math.sqrt((t**2).sum()),math.degrees(math.sqrt((t**2).sum())/20))
print("ramp",10/0.3)
link=8e-3*25e-3*0.22*2700; m=[0.15,0.12,0.15,link,link,0.2,0.06,0.05,0.08,0.05]; print("link kg",link,"arm mass",sum(m))
print("cost",sum([150,120,150,200,60,400,80,120,60,100]))
print("rotor term ratio (100/30)^2",(100/30)**2,"Jref/J",(Jr*N**2/R["J"]).to(""))
# clearance: package puts upper cuff at y=-60 with forearm at 0deg also along -y (folded). Corrected: upper arm along +y.
def clr(sign):
    pu=np.array([49.0,sign*60.0]); best=(1e9,0)
    for t in np.radians(np.arange(5,130.01,0.1)):
        d=np.array([math.sin(t),-math.cos(t)]); n=np.array([math.cos(t),math.sin(t)])
        pf=d*120+n*44; dist=np.linalg.norm(pf-pu); best=min(best,(dist,math.degrees(t)))
    return best
print("clearance as packaged (upper arm -y)",clr(-1),"corrected (upper arm +y)",clr(+1))
print("forearm cuff prox edge from r_cuff-l/2:",200-50,"mm vs fc_prox 120 mm in sweep")
p20=Q(20,"mmHg").to("kPa"); print("20 mmHg =",p20,"; 20 kPa / 20 mmHg =",(Q(20,"kPa")/p20).to(""))
