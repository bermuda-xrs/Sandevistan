"""Innovator, Rev O margin ideas. Model = HE Rev I fault model (theta''=(k*T+Th-Mr*g*sin(theta)-b*w)/J, Th=Mr*g-k*T0,
clamp start T0=min(6.304,7.899,10/k), 0.1 ms Euler, b_h=0) plus motor damping:
device joint torque = min(active + damping, T0); |damping| <= 5.148 N*m joint (primary slip minimum).
Linkage assumed power-conserving: joint speed = k * arm speed, so arm damping = k^2 * joint damping (ASSUMPTION)."""
import math, json
g=9.80665
J=0.32741227020800007+0.0045+0.04*0.175**2; Mr=1.0430080000000002+0.04*0.175; G=Mr*g
clamp=6.304261267443454; khi=1.5862286754583168; klo=0.4138; Tres=0.5; DCAP=5.148
PATH={"estop":dict(td=0.0,r=20.0,sto=0.150),"comm":dict(td=0.003,r=20.0,sto=0.150),"emg":dict(td=0.050,r=50.0,sto=None)}
KeN=36.65/math.radians(700)          # SN5_Shield_RevB1.md 3.5a: 36.65 V back-EMF at 700 deg/s (joint)
BN=KeN**2/0.6                        # shorted winding, R_ll 0.6 ohm only, no inductance
def run(path,k=khi,T=0.6,deficit=0.0,b_db=0.0,b_v=0.0,r=None,sto="d",dt=1e-4,db_on_emg=True):
    p=PATH[path]; td=p["td"]; r=p["r"] if r is None else r; tsto=p["sto"] if sto=="d" else sto
    T0=min(clamp,7.899,10/k); Th=G-k*T0-deficit
    th=math.pi/2; w=0.0; toff=None; prev=k*T0; jump=0.0; step=None; tcat=None; d200=None; w_at=None
    for i in range(int(round(T/dt))):
        t=i*dt
        A=T0 if t<td else max(T0-r*(t-td),0.0)
        en=not(tsto is not None and t>=tsto)
        if not en:
            if step is None: step=k*A
            A=0.0
        if toff is None and t>=td and A*k<=Tres: toff=t
        wj=-w*k; bj=0.0
        if t>=td and en and b_v>0: bj=b_v
        if (not en) or (path=="emg" and db_on_emg and toff is not None): bj=max(bj,b_db)
        D=max(min(bj*wj,DCAP),-DCAP)
        Tarm=k*min(A+D,T0)
        if i>0: jump=max(jump,abs(Tarm-prev))
        prev=Tarm
        a=(Tarm+Th-G*math.sin(th))/J; w+=a*dt; th+=w*dt
        drop=math.degrees(math.pi/2-th)
        if tcat is None and drop>10: tcat=(i+1)*dt
        if abs((i+1)*dt-0.2)<dt/2: d200=drop; w_at=math.degrees(-w)
    return dict(drop200=d200,catch_ms=None if tcat is None else tcat*1000,step=step,jump=jump,toff=toff,w200=w_at)
ks=[klo+(khi-klo)*i/30 for i in range(31)]
def worst(path,**kw):
    rs=[run(path,k=k,**kw) for k in ks]
    return dict(drop200=max(x["drop200"] for x in rs), catch_ms=min((x["catch_ms"] or 1e9) for x in rs))
def hold_def(path,tc,**kw):
    lo,hi=0.0,6.0
    for _ in range(22):
        m=(lo+hi)/2; c=worst(path,deficit=m,**kw)["catch_ms"]
        if c>=tc*1000: lo=m
        else: hi=m
    return lo
def r_step(path,S=0.5): q=PATH[path]; return (clamp-S/khi)/(q["sto"]-q["td"])
def row(path,**kw):
    o=run(path,**kw); w=worst(path,**kw)
    return dict(drop200_worstk=round(w["drop200"],3), catch_ms_worstk=round(w["catch_ms"],1),
                hold_def_200=round(hold_def(path,0.2,**kw),3), hold_def_220=round(hold_def(path,0.22,**kw),3),
                STO_step_arm=None if o["step"] is None else round(o["step"],3), max_jump_arm_1tick=round(o["jump"],3),
                w200_degps_khi=round(o["w200"],1))
R={"KeN":KeN,"BN_joint":BN,"BN_arm_khi":BN*khi**2,"BN_arm_klo":BN*klo**2}
R["base"]={p:row(p) for p in PATH}
# Idea 1: dynamic brake (phases shorted through R_ext) at STO only, e-stop and comm; EMG unchanged
R["I1"]={}
for bj in (2.0,3.7,6.0):
    R["I1"][str(bj)]={p:row(p,b_db=bj,db_on_emg=False) for p in PATH}
    R["I1"][str(bj)]["Rext_ohm"]=KeN**2/bj-0.6
# Idea 2: voltage-mode ramp + matched DB (same damping before and after STO), all paths
R["I2"]={}
for bj in (3.7,7.0,15.0):
    R["I2"][str(bj)]={p:row(p,b_db=bj,b_v=bj) for p in PATH}
    R["I2"][str(bj)+"_fast"]={p:row(p,b_db=bj,b_v=bj,r=r_step(p)) for p in ("estop","comm")}
R["I2_fast_rates"]={p:r_step(p) for p in ("estop","comm")}
R["I2_fast_T09_ms"]={p:min(PATH[p]["td"]+(clamp-Tres/khi)/r_step(p),0.15)*1000 for p in ("estop","comm")}
# I2 fast, tolerances: rate +-5 %, STO band 142/160
R["I2_15_fast_tol"]={}
for p in ("estop","comm"):
    for nm,kw in (("r+5_sto_early",dict(r=r_step(p)*1.05,sto=0.142 if p=="comm" else 0.148)),("r-5_sto_late",dict(r=r_step(p)*0.95,sto=0.160)),("r-5_sto_150",dict(r=r_step(p)*0.95))):
        o=run(p,b_db=15.0,b_v=15.0,**kw); w=worst(p,b_db=15.0,b_v=15.0,**kw)
        R["I2_15_fast_tol"][p+"_"+nm]=dict(catch_ms_worstk=round(w["catch_ms"],1),step=round(o["step"],3))
# post-fault drag on voluntary arm motion (arm side, k_hi), and lowering speed with full 10 N*m deficit and no catch
R["drag_arm_Nm_30_60degps_khi"]={str(bj):[round(min(bj*khi**2*math.radians(v),DCAP*khi),2) for v in (30,60)] for bj in (2.0,3.7,7.0,15.0)}
R["lowering_speed_degps_khi"]={str(bj):round(math.degrees(10.0/(bj*khi**2)),1) for bj in (2.0,3.7,7.0,15.0)}
# Obvious lever (not an idea): later STO, rate 20
R["late_STO"]={}
for ts in (0.150,0.160,0.175,0.185,0.195):
    R["late_STO"][str(ts)]={p:dict(catch_ms=round(worst(p,sto=ts)["catch_ms"],1),step=round(run(p,sto=ts)["step"],3)) for p in ("estop","comm")}
# convergence of key Idea-2 numbers at 0.01 ms (k_hi)
R["conv_I2_15_fast_khi"]={p:{"dt1e-4":round(run(p,b_db=15,b_v=15,r=r_step(p))["catch_ms"],2),"dt1e-5":round(run(p,b_db=15,b_v=15,r=r_step(p),dt=1e-5)["catch_ms"],2)} for p in ("estop","comm")}
R["conv_I1_3.7_khi"]={p:{"dt1e-4":round(run(p,b_db=3.7,db_on_emg=False)["catch_ms"],2),"dt1e-5":round(run(p,b_db=3.7,db_on_emg=False,dt=1e-5)["catch_ms"],2)} for p in ("estop","comm")}
json.dump(R,open("/workspace/inn/margin_revO_final_out.json","w"),indent=1); print(json.dumps(R,indent=1))
