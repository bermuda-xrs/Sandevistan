import math, json, importlib.util, sys, io, contextlib
spec=importlib.util.spec_from_file_location("m","/workspace/inn/margin_revO.py")
# reuse sim without rerunning main: exec only defs
src=open("/workspace/inn/margin_revO.py").read().split("R={}")[0]
ns={}; exec(src,ns); sim=ns["sim"]; khi=ns["khi"]; klo=ns["klo"]; PATH=ns["PATH"]; clamp=ns["clamp"]
R={}
def tcatch(path,**kw):
    lo,hi=0.15,3.0
    if sim(path,tc=hi,**kw)["drop"]<=10: return ">3000"
    for _ in range(30):
        m=(lo+hi)/2
        if sim(path,tc=m,**kw)["drop"]<=10: lo=m
        else: hi=m
    return round(lo*1000,1)
def hdef(path,tc=0.2,**kw):
    lo,hi=0.0,10.0
    for _ in range(30):
        m=(lo+hi)/2
        if sim(path,deficit=m,tc=tc,**kw)["drop"]<=10: lo=m
        else: hi=m
    return round(lo,3)
# Idea 1 (post-STO / post-ramp short only), b_arm at k_hi
R["I1"]={}
for b in (5.0,7.0,9.0,12.0):
    R["I1"][str(b)]={p:{"catch_ms":tcatch(p,b=b),"hold_def_200":hdef(p,b=b),"hold_def_210":hdef(p,b=b,tc=0.21),"drop220":round(sim(p,b=b,tc=0.22)["drop"],3)} for p in PATH}
R["I1_commEarly_r21_b9"]=tcatch("comm",b=9.0,r=21.0,sto=0.142)
R["I1_estopEarly_r21_b9"]=tcatch("estop",b=9.0,r=21.0,sto=0.148)
# Idea 2: voltage-mode ramp (damping while energised) + phase short after STO / ramp end, same b
R["I2"]={}
for b in (5.0,9.0,15.0):
    R["I2"][str(b)]={p:{"catch_ms":tcatch(p,b=b,bwhen="both",Vmode_b=b),"hold_def_200":hdef(p,b=b,bwhen="both",Vmode_b=b)} for p in PATH}
# Idea 2b: with damping in both phases, ramp e-stop/comm fast enough that STO step <= 0.5 N*m arm
def r_for_step(path,S):
    p=PATH[path]; return (clamp-S/khi)/(p["sto"]-p["td"])
R["I2b"]={}
for b in (9.0,15.0,25.0):
    R["I2b"][str(b)]={p:{"r":round(r_for_step(p,0.5),2),"step":round(sim(p,b=b,bwhen="both",Vmode_b=b,r=r_for_step(p,0.5))["step"],3),"drop200":round(sim(p,b=b,bwhen="both",Vmode_b=b,r=r_for_step(p,0.5))["drop"],3),"catch_ms":tcatch(p,b=b,bwhen="both",Vmode_b=b,r=r_for_step(p,0.5))} for p in ("estop","comm")}
# k scan, b_arm = k^2 * b_joint (power-conserving linkage assumption)
def worst(bj,**kw):
    out={}
    ks=[klo+(khi-klo)*i/30 for i in range(31)]
    for p in PATH:
        v=[(sim(p,k=k,b=k*k*bj,**kw)["drop"],k) for k in ks]; d,kw_=max(v); out[p]=[round(d,3),round(kw_,3)]
    return out
for bj in (3.06,3.6):
    R[f"kscan_I1_bj{bj}_catch250"]=worst(bj,tc=0.25)
    R[f"kscan_I2_bj{bj}_catch250"]=worst(bj,tc=0.25,bwhen="both",Vmode_b=None) if False else None
# I2 k-scan
def worst2(bj,**kw):
    out={}; ks=[klo+(khi-klo)*i/30 for i in range(31)]
    for p in PATH:
        v=[(sim(p,k=k,b=k*k*bj,bwhen="both",Vmode_b=k*k*bj,**kw)["drop"],k) for k in ks]; d,kw_=max(v); out[p]=[round(d,3),round(kw_,3)]
    return out
R["kscan_I2_bj3.6_catch250"]=worst2(3.6,tc=0.25)
R["kscan_I2_bj6_catch300"]=worst2(6.0,tc=0.30)
# terminal lowering speed with full deficit (no catch), and drag on voluntary motion
R["terminal_speed_degps"]={str(b):round(math.degrees(10.0/b),1) for b in (5.0,9.0,15.0)}
R["drag_Nm_at_30_60_degps"]={str(b):[round(b*math.radians(30),2),round(b*math.radians(60),2)] for b in (5.0,9.0,15.0)}
KeN=ns.get("KeN",36.65/math.radians(700)); KeN=36.65/math.radians(700)
R["Rext_ohm_for_barm_khi"]={str(b):round(KeN**2/(b/khi**2)-0.6,3) for b in (7.7,9.0,15.0)}
R["barm_khi_short_Rll_only"]=round(KeN**2/0.6*khi**2,2)
R["barm_klo_short_Rll_only"]=round(KeN**2/0.6*klo**2,2)
# primary slip cap: damping torque at the arm can't exceed slip max 5.6896 joint (x k)
R["slip_cap_arm_khi"]=round(5.6896*khi,3)
# Wildcard: onset cue dip d (N*m arm) over 10 ms, then the normal ramp; cost at 200 ms catch and break-even catch advance
def cue(path,d,tc):
    p=PATH[path]; td=p["td"]; r=p["r"]
    import math as m
    J=ns["J"]; G=ns["G"]; k=khi; T0=min(clamp,7.899,10/k); Th=G-k*T0
    th=m.pi/2; w=0.0; dt=1e-4
    for i in range(int(round(tc/dt))):
        t=i*dt
        Tarm=k*T0
        if t>=td: Tarm=k*max(T0-r*(t-td),0.0)-d*min(1.0,(t-td)/0.01)
        if p["sto"] is not None and t>=p["sto"]: Tarm=0.0
        Tarm=max(Tarm,0.0)
        a=(Tarm+Th-G*m.sin(th))/J; w+=a*dt; th+=w*dt
    return m.degrees(m.pi/2-th)
R["W_cue"]={}
for d in (0.5,1.0,2.0):
    row={}
    for p in PATH:
        base=sim(p)["drop"]; c200=cue(p,d,0.2)
        lo,hi=0.10,0.20
        for _ in range(30):
            mm=(lo+hi)/2
            if cue(p,d,mm)<=base: lo=mm
            else: hi=mm
        row[p]={"drop200":round(c200,3),"base":round(base,3),"catch_needed_ms_to_break_even":round(lo*1000,1),"catch_for_10deg_ms":None}
        lo,hi=0.10,0.40
        for _ in range(30):
            mm=(lo+hi)/2
            if cue(p,d,mm)<=10: lo=mm
            else: hi=mm
        row[p]["catch_for_10deg_ms"]=round(lo*1000,1)
    R["W_cue"][str(d)]=row
# convergence 0.01 ms on I1 b=9 catch-time
R["conv_I1_b9_catch_dt1e-5"]={}
for p in PATH:
    lo,hi=0.15,0.5
    for _ in range(25):
        mm=(lo+hi)/2
        if sim(p,b=9.0,tc=mm,dt=1e-5)["drop"]<=10: lo=mm
        else: hi=mm
    R["conv_I1_b9_catch_dt1e-5"][p]=round(lo*1000,1)
json.dump(R,open("/workspace/inn/margin_revO_b_out.json","w"),indent=1,default=str)
print(json.dumps(R,indent=1,default=str))
