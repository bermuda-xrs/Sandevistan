## Fact Checker Bot round 1 verdict (2026-11-11)

Fact Checker Bot S-N5 Rev A round 1 of 3: FAIL. Critical: (#1) the 360°/s max back-drive speed is WRONG; elbow flexion reaches 500–700°/s (Adamovich 1997 [https://doi.org/10.1152/jn.1997.77.3.1460](https://doi.org/10.1152/jn.1997.77.3.1460)), use at least 700°/s. (#2) The drive current limit is UNSAFE as a hard cap: above ~363–432°/s, back-EMF exceeds the bus and diode current flows regardless of the limit (61 N·m at 600°/s/21.6 V, 94 N·m at 700°/s), even with STO. Major: (#5) the 0.35% replay clip is misleading; with the hardware limit included, 50.6% is clipped vs ≤1%, so R1 is a failed requirement. (#8) The energy tank's 2 W constant refill makes it a power limit, not passivity. (#9) The 8 N·m arm limit assumes fixed k; at the 100 mm offset it's 10.02 N·m (needs the marker test). (#12) The runaway pass rule is misleading. (#15) Drop margins are marginal on unsourced S10/S12. (#24) η_bd and (#25) the driver are unverifiable. Minor: wording (18.8 V is below 21.6 V), start-up transient, J double-counted (correct 0.3331), rollback unsimulated. VERIFIED: I_lim 1.605 A and related numbers, fault off-times, runaway table, voltage-cap numbers, rise times, gate 299 windows, logging.

`/workspace/fc_check/check_sn5.py`:

```python
"""Fact Checker Bot independent check of S-N5 Shield Rev A (Hardware Engineer, 2026-11-11).
Own model from stated formulas + Rev C inputs. Does not import calc_SN5 / calc_revC."""
import math, numpy as np, pint
u=pint.UnitRegistry(); Q=u.Quantity; g=9.80665
# ---- inputs as stated in package / Rev C parameter block ----
Kt=0.10; Ke=0.10; R=0.60; N=6*5; eta=0.90*0.95; eta_bd=0.80; tol=0.05
Vnom=6*3.6; Vmax=6*4.2; Vmin=6*3.0   # Vmin: 3.0 V/cell Li-ion cutoff (typical, assumption)
k=1.266; k100=1.586; Tcap_m=7.90; Tarm=8.0; Tclutch=15.0
m=80; mfa=0.016*m; mh=0.006*m; L=0.27; cfa=0.430*L; rg=0.303*L; rh=L+0.06; rp=L+0.08
mpay=2.0; mdev=0.30; rdev=0.12; Jrot=0.5e-5; mcarr=0.04; smid=0.175
out={}
cap=min(Tcap_m,Tarm/k); out['cap']=cap; out['cap_arm']=cap*k; out['clutch_arm']=Tclutch*k
out['arm_at_k100_with_cap_fixed_at_fit']=cap*k100
# inertia / gravity
Jarm=mfa*(cfa**2+rg**2)+mh*rh**2+mpay*rp**2+mdev*rdev**2
Jref=Jrot*N**2; Jdev_pkg=mdev*rdev**2+mcarr*smid**2
J1=Jarm+Jref+Jdev_pkg; out['J1_pkg_method']=J1; out['J1_no_double_count']=Jarm+Jref+mcarr*smid**2
Mr1=mfa*cfa+mh*rh+mpay*rp+mdev*rdev; out['Mr1']=Mr1
J0=J1-mpay*rp**2; Mr0=Mr1-mpay*rp; out['J0']=J0; out['Mr0']=Mr0
Mrm=mfa*cfa+mh*rh; out['Mr_model']=Mrm
# ---- current limit hard cap ----
I=cap*eta_bd/(Kt*N*(1+tol)); out['I_lim']=I
out['Tbd_max']=Kt*I*(1+tol)*N/eta_bd; out['Tfwd_min']=Kt*I*(1-tol)*N*eta; out['Tfwd_nom']=Kt*I*N*eta
If=cap/(Kt*N*eta); out['I_fwd']=If; out['Tbd_fwdsized']=Kt*If*(1+tol)*N/eta_bd; out['Tarm_bd_fwdsized']=out['Tbd_fwdsized']*k
# back-EMF at 360 deg/s, and speed where uncontrolled diode current exceeds I_lim
def wj_deg(Vb, Ilim): return math.degrees((Vb+Ilim*R)/(Ke*N))
out['Vbemf_360']=Ke*math.radians(360)*N
for nm,Vb in (('Vmin',Vmin),('Vnom',Vnom),('Vmax',Vmax)):
    out[f'w_diode_onset_{nm}']=math.degrees(Vb/(Ke*N)); out[f'w_exceed_Ilim_{nm}']=wj_deg(Vb,I*(1+tol))
for wd in (500,600,700,1066):
    wm=math.radians(wd)*N; E=Ke*wm; Iu=max((E-Vnom)/R,0); out[f'Tbd_uncontrolled_{wd}dps_Vnom']=Kt*Iu*N/eta_bd
    Iu=max((E-Vmin)/R,0); out[f'Tbd_uncontrolled_{wd}dps_Vmin']=Kt*Iu*N/eta_bd
# regen
P=out['Tbd_max']*math.radians(360); out['P_regen']=P; E=P*0.1; out['dV_100ms']=math.sqrt(Vmax**2+2*E/1e-3)-Vmax
out['KE_rotor_240']=0.5*Jref*math.radians(240)**2; out['KE_arm0_240']=0.5*J0*math.radians(240)**2
# ---- voltage cap option ----
Vc=cap*R/(Kt*N*eta); w0=Vc/(Ke*N); out['Vcap']=Vc; out['w0_vcap_dps']=math.degrees(w0)
out['Tbd_vcap_360']=cap*(1+math.radians(360)/w0); out['cold_fac']=1/(1-0.00393*40); out['Tstall_cold']=cap*out['cold_fac']; out['Tstall_regfail']=cap*Vmax/Vc
# ---- rate / latency ----
out['t_half_ms']=0.5*cap/150*1e3; out['t_full_ms']=cap/150*1e3
# ---- min-jerk normal replay ----
dt=1e-3; a,b=math.radians(20),math.radians(110); D=b-a; Tm=1.875*D/math.radians(180); out['Tm']=Tm
t=np.arange(0,Tm,dt); x=t/Tm
s=10*x**3-15*x**4+6*x**5; sd=(30*x**2-60*x**3+30*x**4)/Tm; sdd=(60*x-180*x**2+120*x**3)/Tm**2
th=np.concatenate([a+D*s,b-D*s]*2); w=np.concatenate([D*sd,-D*sd]*2); al=np.concatenate([D*sdd,-D*sdd]*2)
Tc=0.5*(J1*al+Mr1*g*np.sin(th)); out['Tc_peak']=np.abs(Tc).max(); out['Tc0']=Tc[0]
out['frac_over_Tfwd_min']=np.mean(np.abs(Tc)>out['Tfwd_min']); out['frac_over_Tfwd_nom']=np.mean(np.abs(Tc)>out['Tfwd_nom'])
out['dTc_max_rate']=np.abs(np.diff(Tc)).max()/dt
# rate-limit-only replay from T=0 start, to see where the 1.60 N*m deviation comes from
T=0.0; dev=[]
for c in Tc:
    d=c-T; r=150 if not (c*T>=0 and abs(c)<abs(T)) else 1000
    T=T+max(-r*dt,min(r*dt,d)); dev.append(abs(T-c))
dev=np.array(dev); out['dev_max']=dev.max(); out['dev_max_idx']=int(dev.argmax()); out['dev_after_100ms']=dev[100:].max()
out['clip_frac_rate_only']=np.mean(dev>1e-9)
# ---- faults at 90 deg hold ----
T0=min(0.5*Mr1*g,cap); out['T0']=T0; rd=50; resid=0.5/k
for kind,tdet in (('comm',0.003),('emg',0.050),('estop',0.0)):
    out[f'{kind}_off_ms']=(tdet+(T0-resid)/rd)*1e3
    if kind!='estop': out[f'{kind}_off_fromcap_ms']=(tdet+(cap-resid)/rd)*1e3
    for bh in (0.1,0.0):
        h=1e-4; tt=0; thh=math.pi/2; ww=0; Tdev=T0; Th=Mr1*g-T0
        while tt<0.2-1e-12:
            if tt>=tdet: Tdev=max(Tdev-rd*h,0)
            if kind=='estop' and tt>=0.150: Tdev=0
            aa=(Tdev+Th-Mr1*g*math.sin(thh)-bh*ww)/J1; ww+=aa*h; thh+=ww*h; tt+=h
        out[f'{kind}_drop_deg_bh{bh}']=math.degrees(math.pi/2-thh)
# ---- update gate, logging ----
out['n_win']=math.ceil(math.log(0.05)/math.log(0.99)); out['t_buf_s']=out['n_win']*10
out['log_Bps']=1000*32; out['log_sess_MB']=1000*32*3*3600/1e6; out['log_sum_kB']=32*3*3600/1e3
# ---- passivity: allowed injection over a 3 h session with constant refill ----
out['E_allowed_3h_J']=4.044+2.0*3*3600
for kk,v in out.items(): print(f"{kk:32s} {v:.4f}" if isinstance(v,float) else f"{kk:32s} {v}")

# ---- independent runaway sim of the stated shield stages 1-4 (tank omitted: package says it never bound) ----
def run(sign,payload,mode,bh=0.1,h=1e-4,tsim=3.0):
    J=J1 if payload else J0; M=Mr1 if payload else Mr0
    lo,hi=math.radians(5),math.radians(130); zone=math.radians(15); ws,wh=math.radians(180),math.radians(240)
    th=math.radians(20 if sign>0 else 110); w=0.0; T=0.0; wmax=0; KE=0; dtc=1e-3; nxt=0; tt=0
    while tt<tsim:
        if tt>=nxt-1e-12:
            nxt+=dtc
            if mode=='off': T=0.0
            elif mode=='raw': T=sign*cap
            else:
                Tn=max(-cap,min(cap,sign*100.0))
                f=min(max(((hi-th) if Tn>0 else (th-lo))/zone,0),1); Tn*=f
                if abs(w)>ws:
                    if Tn*w>0: Tn*=min(max((wh-abs(w))/(wh-ws),0),1)
                    Tn-=math.copysign(min(2.0*(abs(w)-ws),cap),w); Tn=max(-cap,min(cap,Tn))
                r=1000 if (Tn*T>=0 and abs(Tn)<abs(T)) else 150
                T=T+max(-r*dtc,min(r*dtc,Tn-T))
        a=(T-M*g*math.sin(th)-bh*w)/J; w+=a*h; th+=w*h; tt+=h
        if th>=hi or th<=lo: KE=max(KE,0.5*J*w*w); th=min(max(th,lo),hi); w=0.0
        wmax=max(wmax,abs(w))
    return math.degrees(wmax),KE
print("runaway (deg/s, stopKE J): case shield / off / cap-only")
for sg,nm in ((1,'flex'),(-1,'ext')):
    for pl in (False,True):
        r=[run(sg,pl,m) for m in ('shield','off','raw')]
        print(f"{nm} payload={pl}: "+" | ".join(f"{a:.0f} {b:.3f}" for a,b in r))
```
