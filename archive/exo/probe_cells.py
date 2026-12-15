# Probe-cell worst-case joint torque, Rev B inputs. MVC is an ASSUMPTION (no source), swept.
import numpy as np, calc_revB as C
from calc_revB import P,u
Q=dict(P); Q['m_pay']=0*u.kg; R0=C.compute(Q)
J=(R0['J']+R0['Jref']).to('kg*m^2'); Tg=R0['Tg_max'].to('N*m')  # gravity at 90 deg, no payload
cells=[(0.5,20),(1,30),(1,40),(2,40),(2,60)]
print('J',J,'Tg90',Tg)
for mvc in [40,60,80]:
    T10=0.1*mvc*u('N*m')
    for d,t in cells:
        th=(d*u.deg).to('rad'); T=(t*u.ms).to('s')
        a_mj=(5.7735*th/T**2)/u.rad
        Tin=(J*a_mj).to('N*m'); tot=(Tin+Tg+T10).to('N*m')
        print(mvc, f'{d}deg/{t}ms', round(Tin.m,2), round(tot.m,2), 'OK' if tot<=P['T_cap'] else 'OVER')
