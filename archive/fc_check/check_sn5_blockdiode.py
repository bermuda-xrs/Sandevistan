import math
Ke=Kt=0.1;N=30;eb=0.8;R=0.6;C=1e-3;Vb=25.2;Ilim=1.6049*1.05
for d in (700,1066):
    w=math.radians(d);V=Ke*N*w;print(d,'dps bus',round(V,2),'V  E_cap',round(0.5*C*(V**2-Vb**2),3),'J')
for a in (200,1000):
    I=C*Ke*N*a;print('alpha',a,'T_j no eta',round(Kt*I*N,2),'with eta_bd',round(Kt*I*N/eb,2))
E60=0.5*C*(60**2-Vb**2);Pin=Kt*Ilim*N/eb*math.radians(360)*eb  # elec power at Ilim, 360 dps
Pcu=Ilim**2*R;print('cap 25.2->60V absorbs',round(E60,3),'J; braking elec power',round(Pin,1),'W, Cu loss',round(Pcu,2),'W; time to 60V',round(E60/(Pin-Pcu)*1e3,1),'ms')
print('runaway ext+payload stop KE 5.09 J vs cap headroom',round(E60,2),'J')
