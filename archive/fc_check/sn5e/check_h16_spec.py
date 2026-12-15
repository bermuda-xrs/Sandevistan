import math, pint
u=pint.UnitRegistry(); Q=u.Quantity
# H16: emg_off vs k (formula from Rev B1 line 565, own implementation)
Tcap=Q(7.90,'N*m'); Top=Q(8,'N*m'); Tres=Q(0.5,'N*m'); rd=Q(40,'N*m/s'); tdet=Q(50,'ms'); lim=Q(200,'ms')
def toff(k,rd=rd,tdet=tdet):
    cap=min(Tcap,Top/k); return (tdet+(cap-Tres/k)/rd).to('ms')
for k in [1.0,1.05,1.1,1.15,1.2,1.25,1.266,1.3,1.4,1.586]:
    t=toff(k); print(f"k={k:.3f} t_off={t:.1f~P} {'PASS' if t<=lim else 'FAIL'}")
# bisection for flip k
lo,hi=1.0,1.266
for _ in range(60):
    m=(lo+hi)/2
    if toff(m)<=lim: hi=m
    else: lo=m
print("flip k =",round(hi,4))
# rate_dn needed at k=1 and t_det allowed at k=1
cap1=min(Tcap,Top/1)
print("k=1 rate_dn needed:",((cap1-Tres)/(lim-tdet)).to('N*m/s'))
print("k=1 t_det allowed:",(lim-(cap1-Tres)/rd).to('ms'))
# Spec sheet checks
w=Q(1066,'deg/s').to('rad/s'); V=Q(18,'V')
Ke=(V/w).to('V*s/rad'); print("Ke max",Ke, " I for 4.838:",(Q(4.838,'N*m')/Q(Ke.m,'N*m/A')).to('A'))
need=4.838; cap=6.304
print("band +/- %:",(cap-need)/2/((cap+need)/2)*100, "center",(cap+need)/2)
print("joint bound min(cap,10/1.586):",min(cap,10/1.586))
for T in (6.3052,7.90):
  for tau in (85.05,):
    d=(16*Q(T,'N*m')/(math.pi*Q(tau,'MPa')))**(1/3); print("shaft d at",T,tau,d.to('mm'))
print("magnet band use: 6.3+4.9=",6.3+4.9," left:",13.16-11.2)
