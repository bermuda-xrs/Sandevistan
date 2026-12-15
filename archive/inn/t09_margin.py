import math
g=9.80665
J=0.32741227020800007+0.0045+0.04*0.175**2
Mr=1.0430080000000002+0.04*0.175
G=Mr*g; T_assist=0.5*G
clamp=6.304261267443454; k=1.5862286754583168; Tres=0.5
tdet=0.050; tlim=0.200; tsto=0.150; tr=0.200; dt=1e-4
def sim(T0, prof, td, sto=False, t_end=tr):
    th=math.pi/2; w=0.0; Th=G-T0; toff=None; n=int(round(t_end/dt))
    for i in range(n):
        t=i*dt
        T=T0 if t<td else max(prof(T0,t-td),0.0)
        if sto and t>=tsto: T=0.0
        if toff is None and t>=td and T*k<=Tres: toff=t
        a=(T+Th-G*math.sin(th))/J; w+=a*dt; th+=w*dt
    return math.degrees(math.pi/2-th), toff, math.degrees(-w)
lin=lambda r:(lambda T0,s:T0-r*s)
def maxrate(T0,td,sto,lim=10.0,lo=1.0,hi=2000.0):
    for _ in range(50):
        m=(lo+hi)/2
        if sim(T0,lin(m),td,sto)[0]<=lim: lo=m
        else: hi=m
    return lo
print("G=%.4f N*m  T_assist=%.4f  J=%.5f"%(G,T_assist,J))
# validate vs HE: estop max rate at assist start should be ~48.90
print("VALIDATE estop max rate (assist start): %.3f"%maxrate(T_assist,0.0,True))
# baseline T09 (analytic like HE)
t09=lambda td,r: td+(clamp-Tres/k)/r
print("baseline T09 t_off=%.3f ms margin=%.3f ms"%(t09(tdet,40)*1e3,(tlim-t09(tdet,40))*1e3))
# baseline drops
for T0n,T0 in (("assist",T_assist),("clamp",clamp)):
    for kind,td,sto in (("estop",0.0,True),("emg",tdet,False)):
        d,to,wv=sim(T0,lin(40),td,sto); print(f"baseline rd40 {kind} start={T0n}: drop={d:.3f} deg, w@200ms={wv:.1f} deg/s")
print()
# OPTION 1: separate rate for EMG-loss path (e-stop keeps <=48.90)
for T0n,T0 in (("assist",T_assist),("clamp",clamp)):
    r=maxrate(T0,tdet,False); print(f"OPT1 max EMG-path rate for drop<=10 deg, start={T0n}: {r:.2f} N*m/s")
r1=min(maxrate(T_assist,tdet,False),maxrate(clamp,tdet,False))
for r in (60,80,r1*0.9):
    to=t09(tdet,r); d=max(sim(T_assist,lin(r),tdet)[0],sim(clamp,lin(r),tdet)[0])
    print(f"OPT1 rate={r:.2f}: T09 t_off={to*1e3:.2f} ms margin={(tlim-to)*1e3:.2f} ms, worst EMG drop={d:.3f} deg")
print()
# OPTION 2: provisional ramp from first suspect sample (td=1 ms tick), cancel if signal returns
for r in (20,30,40):
    td=0.001; to=t09(td,r)
    d=max(sim(T_assist,lin(r),td)[0],sim(clamp,lin(r),td)[0])
    print(f"OPT2 provisional ramp rate={r}: t_off={to*1e3:.2f} ms margin={(tlim-to)*1e3:.2f} ms worst drop={d:.3f} deg; false-alarm dip over 50 ms={r*0.05:.2f} N*m")
# two-stage: provisional r_a until tdet, then r_b
def two(ra,rb,td0=0.001):
    def p(T0,s):
        if s<tdet-td0: return T0-ra*s
        return T0-ra*(tdet-td0)-rb*(s-(tdet-td0))
    return p
for ra,rb in ((10,40),(20,40),(20,48.9)):
    pr=two(ra,rb); d=max(sim(T_assist,pr,0.001)[0],sim(clamp,pr,0.001)[0]); to=sim(clamp,pr,0.001,t_end=0.3)[1]
    print(f"OPT2b provisional {ra} then {rb}: t_off={to*1e3:.2f} ms margin={(tlim-to)*1e3:.2f} ms worst drop={d:.3f} deg, false-alarm dip={ra*(tdet-0.001):.3f} N*m")
print()
# OPTION 3 (check): concave hold-then-fall profile, same peak slope cap
def concave(rmax,c):
    # T = T0 - c*s^2 until slope hits rmax, then linear at rmax
    s1=rmax/(2*c)
    def p(T0,s):
        return T0-c*s*s if s<s1 else T0-c*s1*s1-rmax*(s-s1)
    return p
for rmax,c in ((100,400),(150,600)):
    pr=concave(rmax,c); to=sim(clamp,pr,tdet,t_end=0.3)[1]
    dA=sim(T_assist,pr,tdet); dC=sim(clamp,pr,tdet)
    dlate=sim(clamp,pr,tdet,t_end=0.25)[0]
    print(f"OPT3 concave c={c} rmax={rmax}: t_off={to*1e3:.2f} ms margin={(tlim-to)*1e3:.2f}; drop@200={max(dA[0],dC[0]):.2f} deg w@200={dC[2]:.0f} deg/s; drop@250 if no catch={dlate:.2f}")
print("\n--- robustness ---")
for r in (40,60,80):
    for T0n,T0 in (("assist",T_assist),("clamp",clamp)):
        d2,_,w2=sim(T0,lin(r),tdet); d25=sim(T0,lin(r),tdet,t_end=0.25)[0]
        print(f"EMG path r={r} start={T0n}: drop@200={d2:.2f} w@200={w2:.0f} deg/s drop@250(no catch)={d25:.2f}")
# estop at 48.9 for reference at 250
print("estop r=40 assist drop@250=%.2f"%sim(T_assist,lin(40),0.0,True,t_end=0.25)[0])
# option1 r=60 sensitivity
for nm,td,r,tr_ in (("t_det+20%",tdet*1.2,60,Tres),("rate-10%",tdet,54,Tres),("Tres-50%",tdet,60,0.25),("1ms tick",tdet+0.001,60,Tres)):
    to=td+(clamp-tr_/k)/r; print(f"OPT1 r=60 {nm}: margin={(tlim-to)*1e3:.2f} ms")
# combined opt1 (60) + opt2b provisional 10
pr=two(10,60); to=sim(clamp,pr,0.001,t_end=0.3)[1]; d=max(sim(T_assist,pr,0.001)[0],sim(clamp,pr,0.001)[0])
print(f"COMBO prov10 then 60: t_off={to*1e3:.2f} margin={(tlim-to)*1e3:.2f} drop@200={d:.2f}")
# OPT2b sensitivity: 10 then 40 margin to tick & params
