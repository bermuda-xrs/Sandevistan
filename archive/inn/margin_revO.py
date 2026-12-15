import math, json
g=9.80665
J=0.32741227020800007+0.0045+0.04*0.175**2
Mr=1.0430080000000002+0.04*0.175; G=Mr*g
clamp=6.304261267443454; khi=1.5862286754583168; klo=0.4138; Tres=0.5
PATH={"estop":dict(td=0.0,r=20.0,sto=0.150),"comm":dict(td=0.003,r=20.0,sto=0.150),"emg":dict(td=0.050,r=50.0,sto=None)}
def sim(path,k=khi,tc=0.200,deficit=0.0,b=0.0,bwhen="sto",r=None,sto="def",dt=1e-4,Vmode_b=0.0):
    p=PATH[path]; td=p["td"]; r=p["r"] if r is None else r; tsto=p["sto"] if sto=="def" else sto
    T0=min(clamp,7.899,10/k); Th=G-k*T0-deficit
    th=math.pi/2; w=0.0; toff=None; n=int(round(tc/dt)); step=None
    for i in range(n):
        t=i*dt
        T=T0 if t<td else max(T0-r*(t-td),0.0)
        on=True
        if tsto is not None and t>=tsto:
            if step is None: step=k*T
            T=0.0; on=False
        if toff is None and t>=td and T*k<=Tres: toff=t
        bt=0.0
        if not on and bwhen in("sto","both"): bt=b
        if path=="emg" and toff is not None and bwhen in("sto","both"): bt=b   # short after ramp end
        if on and t>=td and Vmode_b>0: bt=Vmode_b           # voltage-mode ramp: back-EMF damping while energised
        a=(k*T+Th-G*math.sin(th)-bt*w)/J; w+=a*dt; th+=w*dt
    return dict(drop=math.degrees(math.pi/2-th),w=math.degrees(-w),step=step,toff=toff)
R={}
R["validate"]={p:round(sim(p)["drop"],3) for p in PATH}           # expect 8.280/7.979/7.635
R["validate_210"]={p:round(sim(p,tc=0.21)["drop"],3) for p in PATH}  # expect 9.834/9.509/9.213
def bmin(path,**kw):
    lo,hi=0.0,50.0
    if sim(path,b=hi,**kw)["drop"]>10: return None
    for _ in range(40):
        m=(lo+hi)/2
        if sim(path,b=m,**kw)["drop"]<=10: hi=m
        else: lo=m
    return hi
# ---- Idea 1: passive phase-short damping after STO (estop/comm) / after ramp end (emg)
cases={"catch250":dict(tc=0.25),"catch300":dict(tc=0.30),"catch220_def1":dict(tc=0.22,deficit=1.0),"catch250_def1":dict(tc=0.25,deficit=1.0)}
R["I1_bmin_arm"]={c:{p:bmin(p,**kw) for p in PATH} for c,kw in cases.items()}
R["I1_bmin_commEarly_r21_250"]=bmin("comm",tc=0.25,r=21.0,sto=0.142)
R["I1_bmin_estopEarly_r21_250"]=bmin("estop",tc=0.25,r=21.0,sto=0.148)
# catch time reached at 10 deg vs b
def tcatch(path,b,**kw):
    lo,hi=0.15,2.0
    if sim(path,b=b,tc=hi,**kw)["drop"]<=10: return ">2000"
    for _ in range(30):
        m=(lo+hi)/2
        if sim(path,b=b,tc=m,**kw)["drop"]<=10: lo=m
        else: hi=m
    return round(lo*1000,1)
R["I1_catch_ms_at10"]={str(b):{p:tcatch(p,b) for p in PATH} for b in (0.0,1.0,2.0,3.0,5.0)}
R["I1_holddeficit_at10_catch200"]={}
for b in (0.0,2.0,3.0):
    d={}
    for p in PATH:
        lo,hi=0.0,10.0
        for _ in range(30):
            m=(lo+hi)/2
            if sim(p,b=b,deficit=m)["drop"]<=10: lo=m
            else: hi=m
        d[p]=round(lo,3)
    R["I1_holddeficit_at10_catch200"][str(b)]=d
# Idea 1b: with damping, raise estop/comm rate so the STO step ~0.5 N*m arm
def r_for_step(path,S):
    p=PATH[path]; return (clamp-S/khi)/(p["sto"]-p["td"])
R["I1b_rate_for_step0p5"]={p:r_for_step(p,0.5) for p in ("estop","comm")}
R["I1b"]={}
for b in (2.0,3.0,5.0):
    R["I1b"][str(b)]={p:{"r":round(r_for_step(p,0.5),2),"drop200":round(sim(p,b=b,r=r_for_step(p,0.5))["drop"],3),"drop250":round(sim(p,b=b,r=r_for_step(p,0.5),tc=0.25)["drop"],3),"step":round(sim(p,b=b,r=r_for_step(p,0.5))["step"],3)} for p in ("estop","comm")}
# k scan: b_arm = k^2*b_joint; find b_joint so worst-k passes catch 250
def worst_k(b_joint,tc=0.25,deficit=0.0):
    out={}
    for p in PATH:
        ks=[klo+(khi-klo)*i/40 for i in range(41)]
        out[p]=max(sim(p,k=k,b=k*k*b_joint,tc=tc,deficit=deficit)["drop"] for k in ks)
    return out
R["I1_kscan_bjoint"]={}
for bj in (0.8,1.2,2.0):
    R["I1_kscan_bjoint"][str(bj)]={p:round(v,3) for p,v in worst_k(bj).items()}
# drag on a user moving the arm after a fault at b_arm (N*m) at 30/60/120 deg/s
R["I1_drag"]={str(b):[round(b*math.radians(v),3) for v in (30,60,120)] for b in (1.0,2.0,3.0,5.0)}
# motor-side: KeN from Shield RevB1 (36.65 V at 700 deg/s), R_ll 0.6 ohm -> shorted b_joint (R only, no L)
KeN=36.65/math.radians(700); R["KeN"]=KeN
R["b_joint_short_Rll"]=KeN**2/0.6
R["Rext_for_bjoint"]={str(bj):KeN**2/bj-0.6 for bj in (0.8,1.2,2.0)}
# ---- Idea 2: voltage-mode ramp: damping b during the energised ramp too (no added part)
R["I2"]={}
for b in (1.0,2.0,3.0):
    R["I2"][str(b)]={p:{"drop200":round(sim(p,Vmode_b=b)["drop"],3),"drop250":round(sim(p,Vmode_b=b,tc=0.25)["drop"],3),"drop220_def1":round(sim(p,Vmode_b=b,tc=0.22,deficit=1.0)["drop"],3)} for p in PATH}
R["I2_plus_I1"]={}
for b in (1.0,2.0,3.0):
    R["I2_plus_I1"][str(b)]={p:{"drop250":round(sim(p,Vmode_b=b,b=b,bwhen="both",tc=0.25)["drop"],3),"drop300":round(sim(p,Vmode_b=b,b=b,bwhen="both",tc=0.30)["drop"],3),"drop250_def1":round(sim(p,Vmode_b=b,b=b,bwhen="both",tc=0.25,deficit=1.0)["drop"],3)} for p in PATH}
# ---- obvious lever: STO later (estop/comm), rate 20
R["late_STO"]={}
for ts in (0.150,0.170,0.185,0.195):
    R["late_STO"][str(ts)]={p:{"drop200":round(sim(p,sto=ts)["drop"],3),"drop210":round(sim(p,sto=ts,tc=0.21)["drop"],3),"drop220":round(sim(p,sto=ts,tc=0.22)["drop"],3),"step":round(sim(p,sto=ts,tc=0.2)["step"],3)} for p in ("estop","comm")}
# ---- convergence check 0.01 ms for key Idea-1 numbers
R["conv_b3_catch250_dt1e-5"]={p:round(sim(p,b=3.0,tc=0.25,dt=1e-5)["drop"],3) for p in PATH}
R["b3_catch250_dt1e-4"]={p:round(sim(p,b=3.0,tc=0.25)["drop"],3) for p in PATH}
json.dump(R,open("/workspace/inn/margin_revO_out.json","w"),indent=1,default=str)
print(json.dumps(R,indent=1,default=str))
