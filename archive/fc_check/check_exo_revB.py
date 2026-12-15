"""Fact Checker Bot - independent full recheck of EMG Elbow Exo Rev B (round 2). Own formulas; Rev B inputs."""
import numpy as np, pint, math
u=pint.UnitRegistry(); Q=u.Quantity; g=Q(9.80665,"m/s^2")
P=dict(mb=80,L=0.27,mpay=2.0,af=0.5,apk=1000,md=0.30,rd=0.12,Jr=5e-6,Tf=0.01,fc=0.5,gc=0.9,
       e_raw=100,adj=120,e_res=15,slider=40,uc_dist=0.06,uc_w=0.08,uc_l=0.13,plr=5.0,SF=1.5)
def core(mb=P["mb"],apk=P["apk"],Jr=P["Jr"],Tf=P["Tf"],fc=P["fc"],gc=P["gc"]):
    M=Q(mb,"kg"); L=Q(P["L"],"m"); mfa=0.016*M; mh=0.006*M; rfa=0.43*L; rh=L+Q(0.06,"m"); rp=L+Q(0.08,"m")
    mp=Q(P["mpay"],"kg"); md=Q(P["md"],"kg"); rd=Q(P["rd"],"m")
    Tg=((mfa*rfa+mh*rh+mp*rp+md*rd)*g).to("N*m")
    J=(mfa*(rfa**2+(0.303*L)**2)+mh*rh**2+mp*rp**2+md*rd**2).to("kg*m^2")
    a=Q(apk,"deg/s^2").to("rad/s^2").m*Q(1,"1/s^2"); Tas=P["af"]*(Tg+J*a).to("N*m")
    N=30; eta=0.9*0.95; Jq=Q(Jr,"kg*m^2")
    Tm=(Q(10,"N*m")/(N*eta)+Jq*a*N).to("N*m"); I=(Tm/Q(0.1,"N*m/A")).to("A")
    Tfj=(Q(Tf,"N*m")*N/0.8).to("N*m"); Ti=(Jq*N**2*a).to("N*m")
    Tdg=(md*g*rd).to("N*m"); Tdi=(md*rd**2*a).to("N*m")
    felt=Tfj*(1-fc)+Ti+Tdi+Tdg*(1-gc); unc=Tfj+Ti+Tdi+Tdg
    return dict(Tg=Tg,J=J,Tas=Tas,capSF=(Q(10,"N*m")/Tas).to(""),Tm=Tm,I=I,Pcu=(I**2*Q(0.6,"ohm")).to("W"),
                felt=felt,felt_SF=(Q(0.5,"N*m")/felt).to(""),unc=unc,Ti=Ti,Tdg=Tdg,Tdi=Tdi)
R=core()
for k,v in R.items(): print(k, round(v.m,4), v.u)
# speed
for V in (21.6,18.0):
    w=((Q(V,"V")-R["I"]*Q(0.6,"ohm"))/Q(0.1,"V*s")).m*Q(1,"rad/s"); wm=Q(180,"deg/s").to("rad/s")*30
    print("V",V,"rpm",round(w.to("rpm").m,1),"SF",round((w/wm).to("").m,3))
# planetary
Tpl=Q(15,"N*m")/(5*0.95); print("planetary at slip",Tpl.to("N*m"),"SF vs",P["plr"],(Q(P["plr"],"N*m")/Tpl).to(""))
# cuffs
for lbl,r,A in (("forearm",0.20,0.06*0.10),("upper",P["uc_dist"]+P["uc_l"]/2,P["uc_w"]*P["uc_l"])):
    for T in (10,15):
        p=(Q(T,"N*m")/Q(r,"m")/Q(A,"m^2")).to("kPa"); print(lbl,"r",r,"T",T,"F",round(T/r,2),"p",round(p.m,2),"SF",round(20/p.m,3))
# misalignment
def smax(e): return 2*e*math.sin(math.radians(62.5))
print("raw slip",smax(P["e_raw"]),"x1.5",1.5*smax(P["e_raw"]),"adjust SF",P["adj"]/P["e_raw"],"vs SF_req",P["SF"])
print("residual slip",smax(P["e_res"]),"slider SF",P["slider"]/smax(P["e_res"]),"rigid F",2000*smax(P["e_res"])/1000)
dth=np.radians(np.arange(0,125.01,0.1)); tr=[]
for phi in np.radians(np.arange(0,360,1)): tr.append(np.abs(P["e_res"]*(np.sin(phi-dth)-np.sin(phi))).max())
tr=np.array(tr); print("unabsorbed transverse at e=15: best",round(tr.min(),2),"worst",round(tr.max(),2),"mm; best-case F",round(2000*tr.min()/1000,2),"N")
for e in (15,20,25): print("e",e,"slider SF",round(P["slider"]/smax(e),3))
# transparency sensitivity incl. combined
for kw in (dict(),dict(Jr=1e-5),dict(Tf=0.02),dict(gc=0.7),dict(fc=0.25),dict(apk=2000),dict(gc=0.8,fc=0.4)):
    r=core(**kw); print("transp",kw,round(r["felt"].m,4),"SF",round(r["felt_SF"].m,3))
for mb in (60,100,120): print("m_body",mb,"capSF",round(core(mb=mb)["capSF"].m,3))
# unchanged-from-RevA items
print("stop pin load cap/clutch",10/0.02,15/0.02,"N")
print("T4 0.37 vs model",(Q(0.01,"N*m")*30/0.8).to("N*m"))
# mass & cost
link=8e-3*25e-3*0.22*2700; m=[0.15,0.12,0.15,link,link,0.24,0.08,0.06,0.05,0.08,0.05]; print("arm mass",sum(m))
print("cost",sum([150,120,150,200,60,400,80,120,60,100,60]))
print("rev",2000*2*125/360*365*3)
