# FC independent check: S-N5 Bench-Test Procedures Rev B (+ T09 vs H16)
import math, pint
u=pint.UnitRegistry(); Q=u.Quantity
T_b=Q(10/1.586,'N*m')            # joint bound (10 N·m arm / k100 1.586), verified earlier
cap=Q(min(7.90,8/1.266),'N*m'); need=Q(4.838036096752376,'N*m')
Kt=Q(0.1,'N*m/A'); Ncap=5; Npl=6; ec=0.95; ecb=0.95; tc=0.05; brk=1.0; eta=0.855; itol=0.05
w=Q(700,'deg/s')
Ts_max=T_b*ecb/Ncap; Ts_nom=Ts_max/((1+tc)*brk); Ts_min=Ts_nom*(1-tc)
print('T01 band',Ts_min,Ts_max)
print('T03 P joint-side',(T_b*w).to('W'),' clutch-side',(Ts_max*w*Ncap).to('W'))
print('T04b ecb_min',(need*(1+tc)*brk/((1-tc)*T_b*ec)).to(''),' ecs_floor',math.sqrt((need*(1+tc)*brk/((1-tc)*T_b)).to('').m))
I_ab=(Ts_max/(Npl*Kt)).to('A'); print('abort I',I_ab)
KtN=Kt*Ncap*Npl
lo=(18/22.3)/(0.105*9)
for nm,I in [('nom',need/(KtN*eta)),('Kt-5%',need/(KtN*eta*(1-itol))),('lo spread eta.90',need/(KtN*lo*0.90)),('lo spread eta.855',need/(KtN*lo*eta))]:
    I=I.to('A'); print(f'T06 I for need {nm} {I:.4f~P} over abort? {I>I_ab}')
I_lim=(cap*0.95/KtN/(1+itol)).to('A'); print('Rev A I_lim',I_lim,' fwd T at I_lim',(KtN*I_lim*eta).to('N*m'))
print('T06 fwd T at abort I nominal',(KtN*I_ab*eta).to('N*m'))
for k in (1.0,1.25,1.266):
    c=min(7.90,8/k); t=0.05+(c-0.5/k)/40
    print(f'T09 k={k} t_off {t*1000:.1f} ms margin {200-t*1000:.1f} ms')
print('torque cell >= ',2*T_b)
