import pint, math; u=pint.UnitRegistry(); Q=u.Quantity
M=Q(80,"kg"); L=Q(0.27,"m"); mfa=0.016*M; mh=0.006*M; rfa=0.43*L; rh=L+Q(0.06,"m"); md=Q(0.3,"kg"); rd=Q(0.12,"m")
J=(mfa*(rfa**2+(0.303*L)**2)+mh*rh**2+md*rd**2).to("kg*m^2"); Jr=Q(5e-6*900,"kg*m^2")
print("J limb+dev",J,"total",J+Jr)
for th,T in ((0.5,40),(0.5,60),(1,60),(1,20),(2,20)):
    t=math.radians(th); TT=T/1000
    for name,k in (("bang-bang",4),("min-jerk",10/math.sqrt(3))):
        a=Q(k*t/TT**2,"1/s^2"); print(th,T,name,"Jtot",round(((J+Jr)*a).to("N*m").m,3),"J0.065",round((Q(0.065,"kg*m^2")*a).to("N*m").m,3))
