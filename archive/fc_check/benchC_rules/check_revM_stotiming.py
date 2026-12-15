import math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J9=0.333137; Gm=1.050008*9.80665; khi=1.58623; T0=min(6.304,10/khi)
def drop(r,td,sto,te=0.2):
    Th=Gm-khi*T0
    def Tf(t):
        if sto is not None and t>=sto: return 0
        return T0 if t<td else max(T0-r*(t-td),0)
    s=solve_ivp(lambda t,y:[y[1],(khi*Tf(t)+Th-Gm*math.sin(y[0]))/J9],(0,te),[math.pi/2,0],method="DOP853",rtol=1e-10,atol=1e-12,max_step=1e-4)
    return math.degrees(math.pi/2-s.y[0,-1])
for ts in (0.0,0.05,0.1,0.13,0.14,0.15,0.153):
    print(ts, drop(20,0,ts), drop(20,0.003,ts))
print("earliest", brentq(lambda t:drop(20,0,t)-10,0,0.15), brentq(lambda t:drop(20,0.003,t)-10,0,0.15))
print(drop(50,0.05,None))
print("no ramp STO150", drop(0,0,0.15), "comm", drop(0,0.003,0.15))
print("no ramp STO150 catch at", brentq(lambda te: drop(1e-9,0,0.15,te)-10,0.15,0.4))
print("earliest@210", brentq(lambda t:drop(20,0,t,0.21)-10,0,0.15), brentq(lambda t:drop(20,0.003,t,0.21)-10,0,0.15))
for ts in (0.14,0.145):
    print("catch10 at sto",ts, brentq(lambda te: drop(20,0,ts,te)-10,0.18,0.4), brentq(lambda te: drop(20,0.003,ts,te)-10,0.18,0.4))
