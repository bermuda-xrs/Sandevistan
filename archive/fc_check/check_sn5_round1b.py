import math
k=1.266;k100=1.586;need=4.8058;cap=8/k
# Innovator clutch-at-cap: 5.75 nominal (forward, joint-referred) +/-10%
Tn=5.75;hi=Tn*1.1;lo=Tn*0.9
print('fwd slip hi/lo',hi,lo,'arm hi',hi*k,'arm@100mm',hi*k100,'lo margin %',(lo/need-1)*100)
# back-driven slip: shaft slip Ts=T/(Ncap*eta_cap); joint during back-drive = Ts*Ncap/eta_cap_bd
eta_cap=0.95
for ebd in (0.95,0.90,0.85):
    Tb=hi/(eta_cap*ebd);print('eta_cap_bd',ebd,'bd slip joint',round(Tb,3),'arm',round(Tb*k,3),'arm@100mm',round(Tb*k100,3))
# Innovator d-axis braking
R_ll=0.6;loss=lambda I:1.5*(R_ll/2)*I**2;Kt=0.1;N=30;ebd=0.8;Iq=cap*ebd/(Kt*N)
for d in (360,500,700):
    P=cap*math.radians(d)*ebd;I=math.sqrt(P/loss(1));print(d,'P',round(P,1),'I',round(I,2),'Id',round(math.sqrt(I*I-Iq*Iq),2))
print('5.09J at 45W ms',5.09/45*1e3,'45W@10A',loss(10))
