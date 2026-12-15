# Rev O margin ideas, capped model: device joint torque = min(active + damping, T0); damping joint <= Dcap
import math, json
g=9.80665
J=0.32741227020800007+0.0045+0.04*0.175**2; Mr=1.0430080000000002+0.04*0.175; G=Mr*g
clamp=6.304261267443454; khi=1.5862286754583168; klo=0.4138; Tres=0.5
PATH={"estop":dict(td=0.0,r=20.0,sto=0.150),"comm":dict(td=0.003,r=20.0,sto=0.150),"emg":dict(td=0.050,r=50.0,sto=None)}
bn=(36.65/math.radians(700))**2/0.6   # natural shorted-winding damping, joint, R only
def sim(path,k=khi,tc=0.2,deficit=0.0,bj_db=0.0,bj_v=0.0,r=None,Dcap=5.148,dt=1e-4,sto="d"):
    p=PATH[path]; td=p["td"]; r=p["r"] if r is None else r; tsto=p["sto"] if sto=="d" else sto
    T0=min(clamp,7.899,10/k); Th=G-k*T0-deficit
    th=math.pi/2; w=0.0; toff=None; prev=k*T0; jump=0.0; peak=0.0; step=None
    for i in range(int(round(tc/dt))):
        t=i*dt
        A=T0 if t<td else max(T0-r*(t-td),0.0)
        energ=not(tsto is not None and t>=tsto)
        if not energ:
            if step is None: step=k*A
            A=0.0
        if toff is None and t>=td and A*k<=Tres: toff=t
        wj=-w*k                      # joint speed (falling positive), power-conserving linkage
        bj=0.0
        if t>=td and energ and bj_v>0: bj=bj_v                   # voltage-mode ramp
        if (not energ) or (path=="emg" and toff is not None): bj=max(bj,bj_db)   # DB after STO / after EMG ramp end
        D=min(bj*wj, Dcap) if wj>0 else max(bj*wj,-Dcap)
        Tj=min(A+D,T0)
        Tarm=k*Tj
        if i>0: jump=max(jump,abs(Tarm-prev))
        prev=Tarm; peak=max(peak,Tarm if t>=td else 0)
        a=(Tarm+Th-G*math.sin(th))/J; w+=a*dt; th+=w*dt
    return dict(drop=math.degrees(math.pi/2-th),w=math.degrees(-w),step=step,toff=toff,jump=jump)
ks=[klo+(khi-klo)*i/30 for i in range(31)]
def wk(p,**kw): return max(sim(p,k=k,**kw)["drop"] for k in ks)
def tcatch(p,**kw):
    lo,hi=0.15,1.5
    if wk(p,tc=hi,**kw)<=10: return ">1500"
    for _ in range(22):
        m=(lo+hi)/2
        if wk(p,tc=m,**kw)<=10: lo=m
        else: hi=m
    return round(lo*1000,1)
def hdef(p,tc=0.2,**kw):
    lo,hi=0.0,6.0
    for _ in range(22):
        m=(lo+hi)/2
        if wk(p,tc=tc,deficit=m,**kw)<=10: lo=m
        else: hi=m
    return round(lo,3)
def rs(p,S=0.5): q=PATH[p]; return (clamp-S/khi)/(q["sto"]-q["td"])
R={"bn_joint":round(bn,2)}
cfg={"base":{},
     "I1_DB3.7":dict(bj_db=3.7),
     "I2_Vnat_DB3.7":dict(bj_db=3.7,bj_v=bn),
     "I2b_Vnat_DB3.7_fast":"fast"}
for name,c in cfg.items():
    row={}
    for p in PATH:
        kw=dict(c) if c!="fast" else dict(bj_db=3.7,bj_v=bn,r=(rs(p) if p!="emg" else None))
        o=sim(p,**kw)
        row[p]={"drop200_khi":round(o["drop"],3),"worstk_drop200":round(wk(p,**kw),3),"catch_ms_worstk":tcatch(p,**kw),
                "hold_def_200":hdef(p,**kw),"hold_def_220":hdef(p,tc=0.22,**kw),"drop250_worstk":round(wk(p,tc=0.25,**kw),3),
                "STO_step_khi":None if o["step"] is None else round(o["step"],3),"max_1tick_jump_arm":round(o["jump"],3),"r":kw.get("r",PATH[p]["r"]),
                "toff_ms":None if o["toff"] is None else round(o["toff"]*1000,1)}
    R[name]=row
# fast-ramp (comm early edge 142 ms, rate +5%) robustness for I2b
R["I2b_comm_early_r+5"]= {"catch_ms":tcatch("comm",bj_db=3.7,bj_v=bn,r=rs("comm")*1.05,sto=0.142)}
R["I2b_rate-5_step"]={p:round(sim(p,bj_db=3.7,bj_v=bn,r=rs(p)*0.95)["step"],3) for p in ("estop","comm")}
R["I2b_rate-5_step_160"]={p:round(sim(p,bj_db=3.7,bj_v=bn,r=rs(p)*0.95,sto=0.160)["step"],3) for p in ("estop","comm")}
R["I2b_T09_ms"]={p:round(min(PATH[p]["td"]+(clamp-Tres/khi)/rs(p),0.15)*1000,1) for p in ("estop","comm")}
R["conv"]={p:round(sim(p,bj_db=3.7,bj_v=bn,dt=1e-5,tc=0.25)["drop"],3) for p in PATH}
R["conv_1e-4"]={p:round(sim(p,bj_db=3.7,bj_v=bn,tc=0.25)["drop"],3) for p in PATH}
json.dump(R,open("/workspace/inn/margin_revO_d_out.json","w"),indent=1); print(json.dumps(R,indent=1))
