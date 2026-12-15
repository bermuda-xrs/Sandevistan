import math, numpy as np, io, contextlib
ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(open('check_sn5_revB.py').read().split('# ---- runaway reference')[0], ns)
Tc,P,cl_fwd_min,cl_bd_max,need=ns['Tc'],ns['P'],ns['cl_fwd_min'],ns['cl_bd_max'],ns['need']
eta,eta_bd,N=0.855,0.80,30
for I in (1.605,1.985,2.346):
    fmin=0.1*I*0.95*N*eta; fmax=0.1*I*1.05*N*eta; bd=0.1*I*1.05*N/eta_bd; lbd=0.1*I*0.95*N/eta_bd
    lf=min(fmin,cl_fwd_min); lb=min(lbd,cl_bd_max)
    clip=float(np.mean(np.abs(Tc)>np.where(P>=0,lf,lb)))
    print(f"I={I}: fwd_min {fmin:.4f} fwd_max {fmax:.4f} bd_drive_max {bd:.4f} need {need:.4f} clip_drive+clutch {clip*100:.3f}% slips_at_full_assist {fmax>cl_fwd_min}")
for nm,ktn in (('AK80-9',0.105*9),('AK70-10',0.095*10),('AK60-6',0.078*6),('AK80-9 pk',0.807)):
    print(nm, ktn, [round(math.degrees(V/ktn)) for V in (18,21.6,25.2)], 'margin vs 1066 at 18V %.2f%%'%((math.degrees(18/ktn)/1066-1)*100))
