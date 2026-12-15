import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J9=0.333137; Gm=1.050008*9.80665; khi=1.58623; td=0.050
def drop(rd,T0):
    Th=Gm-khi*T0
    Tf=lambda t: T0 if t<td else max(T0-rd*(t-td),0.0)
    s=solve_ivp(lambda t,y:[y[1],(khi*Tf(t)+Th-Gm*math.sin(y[0]))/J9],(0,0.2),[math.pi/2,0],method="DOP853",rtol=1e-10,atol=1e-12,max_step=1e-4)
    return math.degrees(math.pi/2-s.y[0,-1])
for T0 in (5.690,5.689596):
    print(T0, brentq(lambda r: drop(r,T0)-10,60,90,xtol=1e-6))
