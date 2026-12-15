"""Fact Checker Bot independent check of S-N5 Shield Rev B (Hardware Engineer, 2026-11-11), round 2 of 3.
Own model from stated formulas + Rev C inputs. Does not import calc_SN5 / calc_revC."""
import math, numpy as np, pint
u=pint.UnitRegistry(); Q=u.Quantity; g=9.80665
# ---- inputs (Rev B sec 0 + Rev C) ----
Kt=Q(0.10,'N*m/A'); R=Q(0.60,'ohm'); Npl=6; Ncap=5; N=Npl*Ncap; eta=0.90*0.95; eta_bd=0.80; itol=0.05
Vmin,Vnom,Vmax=[Q(6*v,'V') for v in (3.0,3.6,4.2)]
k=1.266; k100=1.586; Tcap_m=Q(7.90,'N*m'); Tarm_op=Q(8,'N*m'); Tarm_hard=Q(10,'N*m')
eta_cap=0.95; eta_cap_bd=0.95; ctol=0.05; brk=1.00
w700=Q(700,'deg/s').to('rad/s'); w1066=Q(1066,'deg/s').to('rad/s')
m=80; mfa=0.016*m; mh=0.006*m; L=0.27; cfa=0.430*L; rg=0.303*L; rh=L+0.06; rp=L+0.08
mpay=2.0; mdev=0.30; rdev=0.12; Jrot=0.5e-5; mcarr=0.04; smid=0.175
o={}
# ---- arm model, no double count ----
Jarm=mfa*(cfa**2+rg**2)+mh*rh**2+mpay*rp**2+mdev*rdev**2
J1=Jarm+Jrot*N**2+mcarr*smid**2; Mr1=mfa*cfa+mh*rh+mpay*rp+mdev*rdev+mcarr*smid
J0=J1-mpay*rp**2; Mr0=Mr1-mpay*rp; Mrm=mfa*cfa+mh*rh
o.update(J1=J1,Mr1=Mr1,J0=J0,Mr0=Mr0,Mrm=Mrm)
cap=min(Tcap_m,Tarm_op/k).to('N*m'); o['cap']=cap.m; o['cap_arm']=(cap*k).m
# ---- normal replay ----
dt=1e-3; a,b=math.radians(20),math.radians(110); D=b-a; Tm=1.875*D/math.radians(180); o['Tm']=Tm
t=np.arange(0,Tm,dt); x=t/Tm
s=10*x**3-15*x**4+6*x**5; sd=(30*x**2-60*x**3+30*x**4)/Tm; sdd=(60*x-180*x**2+120*x**3)/Tm**2
th=np.concatenate([a+D*s,b-D*s]*20); w=np.concatenate([D*sd,-D*sd]*20); al=np.concatenate([D*sdd,-D*sdd]*20)
Tc=0.5*(J1*al+Mr1*g*np.sin(th)); need=np.abs(Tc).max(); o['need']=need; o['Tc0']=Tc[0]
# ---- current limit (Rev A kept) ----
I_lim=(cap*eta_bd/(Kt*N*(1+itol))).to('A'); o['I_lim']=I_lim.m
fwd_min=(Kt*I_lim*(1-itol)*N*eta).to('N*m').m; bd_lim=(Kt*I_lim*(1-itol)*N/eta_bd).to('N*m').m
o['fwd_min_drive']=fwd_min
# ---- clutch sizing ----
Tcl=min(cap,Tarm_hard/k100).to('N*m').m; o['T_cl']=Tcl
Tsmax=Tcl*eta_cap_bd/Ncap; Tsnom=Tsmax/((1+ctol)*brk); Tsmin=Tsnom*(1-ctol)
o.update(Ts_max=Tsmax,Ts_nom=Tsnom,Ts_min=Tsmin)
cl_fwd_min=Tsmin*Ncap*eta_cap; cl_fwd_max=Tsmax*Ncap*eta_cap; cl_bd_max=Tsmax*Ncap/eta_cap_bd
o.update(cl_fwd_min=cl_fwd_min,cl_fwd_max=cl_fwd_max,cl_bd_max=cl_bd_max,cl_arm=cl_bd_max*k,cl_arm100=cl_bd_max*k100,
         cl_margin=cl_fwd_min/need-1,cl_nom_j_drive=Tsnom*Ncap*eta_cap)
r=Tcl*eta_cap*eta_cap_bd/(need*brk); o['spread_allow']=r; o['tol_req']=(r-1)/(r+1)
o['ecb_floor']=need*(1+ctol)*brk/((1-ctol)*Tcl*eta_cap); o['sym_floor']=math.sqrt(need*(1+ctol)*brk/((1-ctol)*Tcl))
for e_ in (0.85,0.90,0.95,0.98): o[f'sym_{e_}']=Tcl*e_**2*(1-ctol)/((1+ctol)*brk)
for e_ in (0.85,0.90): o[f'resized_ecb_{e_}_fwdmin']=Tcl*e_/Ncap/(1+ctol)*(1-ctol)*Ncap*eta_cap
# FIXED setting (Ts_max set assuming 0.95) when actual capstan back-drive efficiency differs
for e_ in (0.98,0.95,0.92,0.90,0.85):
    Tj=Tsmax*Ncap/e_; o[f'fixed_bd_joint_ecb{e_}']=Tj; o[f'fixed_bd_arm100_ecb{e_}']=Tj*k100; o[f'fixed_bd_arm_ecb{e_}']=Tj*k
o['tol10_fwdmin']=Tsmax/1.10*0.90*Ncap*eta_cap; o['brk11_fwdmin']=Tsmax/(1.05*1.1)*0.95*Ncap*eta_cap
Ts_k100=(Tarm_op/k100).to('N*m').m*eta_cap_bd/Ncap; o['k100_inuse_fwdmin']=Ts_k100/1.05*0.95*Ncap*eta_cap
o['I_slip']=(Q(Tsmax,'N*m')/(Npl*Kt)).to('A').m
o['P_joint_700']=(Q(cl_bd_max,'N*m')*w700/u.rad).to('W').m
o['P_clutch_700_shaft']=(Q(Tsmax,'N*m')*w700*Ncap/u.rad).to('W').m
o['revC_15Nm_arm_tol5']=15*1.05*k; o['revC_15Nm_arm_tol10']=15*1.10*k
# ---- clipping with drive limit and clutch ----
P=Tc*w
def clip(lf,lb):
    lim=np.where(P>=0,lf,lb); return float(np.mean(np.abs(Tc)>lim))
o['clip_fwdonly']=float(np.mean(np.abs(Tc)>fwd_min))
o['clip_revA']=clip(fwd_min,bd_lim)
o['clip_revA_clutch']=clip(min(fwd_min,cl_fwd_min),min(bd_lim,cl_bd_max))
If=(cap/(Kt*N*eta)/(1+itol)).to('A'); o['I_fwd_sized']=If.m; fwdF=(Kt*If*(1-itol)*N*eta).to('N*m').m
o['clip_R1_clutch']=clip(min(fwdF,cl_fwd_min),cl_bd_max)
cl10=Tsmax/1.10*0.90*Ncap*eta_cap; o['clip_R1_clutch_tol10']=clip(min(fwdF,cl10),cl_bd_max)
# ---- tank (no refill): drain = max depletion with unbounded tank over one cycle ----
Pn=(Tc-Mrm*g*np.sin(th))*w; E=0; Emin=0
for p in Pn[:2*len(t)]:
    E=min(E-p*dt,0.0); Emin=min(Emin,E)
o['drain']=-Emin; o['E_max']=1.5*o['drain']
E=o['E_max']; Em=E
for p in Pn: E=min(E-p*dt,o['E_max']); Em=min(Em,E)
o['tank_min_20cyc']=Em
# ---- diode onset ----
KeN=(Kt*N).to('V*s/rad')
for nm,V in (('min',Vmin),('nom',Vnom),('max',Vmax)):
    o[f'onset_{nm}']=(V/KeN).to('deg/s').m; o[f'exceed_{nm}']=((V+I_lim*R)/KeN).to('deg/s').m
o['bemf_700']=(KeN*w700).to('V').m
for ktn in (3.0,0.8):
    o[f'onset_nom_KtN{ktn}']=math.degrees(21.6/ktn)
# ---- voltage cap, regen ----
Vc=cap.m*R.m/(3.0*eta); w0=Vc/3.0; o['Vcap']=Vc; o['Tbd_vcap_700']=cap.m*(1+w700.m/w0); o['regen_700']=cap.m*w700.m
# ---- rate ----
o['t_half_ms']=0.5*cap.m/150*1e3
# ---- faults, 90 deg hold, payload, b_h 0, rate_dn 40 ----
T0=min(0.5*Mr1*g,cap.m); o['T0']=T0; rd=40; resid=0.5/k
for kind,tdet in (('comm',0.003),('emg',0.050),('estop',0.0)):
    o[f'{kind}_off_ms']=(tdet+(T0-resid)/rd)*1e3
    if kind!='estop': o[f'{kind}_off_fromcap_ms']=(tdet+(cap.m-resid)/rd)*1e3
    for rdx in (40,50):
        h=1e-4; tt=0; q=math.pi/2; ww=0; Td=T0; Th=Mr1*g-T0
        while tt<0.2-1e-12:
            if tt>=tdet: Td=max(Td-rdx*h,0)
            if kind=='estop' and tt>=0.150: Td=0
            aa=(Td+Th-Mr1*g*math.sin(q))/J1; ww+=aa*h; q+=ww*h; tt+=h
        o[f'{kind}_drop_deg_rd{rdx}']=math.degrees(math.pi/2-q)
o['n_win']=math.ceil(math.log(0.05)/math.log(0.99)); o['log_sess_MB']=1000*32*3*3600/1e6
for kk,v in o.items(): print(f"{kk:30s} {v:.4f}" if isinstance(v,float) else f"{kk:30s} {v}")
# ---- runaway reference (b_h 0) ----
def run(sign,payload,mode,h=1e-4,tsim=3.0):
    J=J1 if payload else J0; M=Mr1 if payload else Mr0; c=cap.m
    lo,hi=math.radians(5),math.radians(130); zone=math.radians(15); ws,wh=math.radians(180),math.radians(240)
    q=math.radians(20 if sign>0 else 110); w_=0.0; T=0.0; wmax=0; KE=0; nxt=0; tt=0
    while tt<tsim:
        if tt>=nxt-1e-12:
            nxt+=1e-3
            if mode=='off': T=0.0
            elif mode=='raw': T=sign*c
            else:
                Tn=max(-c,min(c,sign*100.0)); f=min(max(((hi-q) if Tn>0 else (q-lo))/zone,0),1); Tn*=f
                if abs(w_)>ws:
                    if Tn*w_>0: Tn*=min(max((wh-abs(w_))/(wh-ws),0),1)
                    Tn-=math.copysign(min(2.0*(abs(w_)-ws),c),w_); Tn=max(-c,min(c,Tn))
                rr=1000 if (Tn*T>=0 and abs(Tn)<abs(T)) else 150
                T=T+max(-rr*1e-3,min(rr*1e-3,Tn-T))
        aa=(T-M*g*math.sin(q))/J; w_+=aa*h; q+=w_*h; tt+=h
        if q>=hi or q<=lo: KE=max(KE,0.5*J*w_*w_); q=min(max(q,lo),hi); w_=0.0
        wmax=max(wmax,abs(w_))
    return math.degrees(wmax),KE
for sg,nm in ((1,'flex'),(-1,'ext')):
    for pl in (False,True):
        print(f"runaway {nm} payload={pl}: "+" | ".join(f"{a_:.0f} {b_:.3f}" for a_,b_ in (run(sg,pl,mm) for mm in ('shield','off','raw'))))
