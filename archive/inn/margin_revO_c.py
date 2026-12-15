import math, json
src=open("/workspace/inn/margin_revO.py").read().split("R={}")[0]; ns={}; exec(src,ns)
sim=ns["sim"]; khi=ns["khi"]; klo=ns["klo"]; PATH=ns["PATH"]; clamp=ns["clamp"]
R={}
ks=[klo+(khi-klo)*i/30 for i in range(31)]
def worst(fn):
    return {p:round(max(fn(p,k) for k in ks),3) for p in PATH}
R["kscan_I1_bj3.7_catch250"]=worst(lambda p,k: sim(p,k=k,b=k*k*3.7,tc=0.25)["drop"])
R["kscan_I1_bj3.7_catch200_def1"]=worst(lambda p,k: sim(p,k=k,b=k*k*3.7,deficit=1.0)["drop"])
bn=(36.65/math.radians(700))**2/0.6
R["b_joint_natural"]=round(bn,2)
R["kscan_I2nat_I1bj3.7_catch300"]=worst(lambda p,k: sim(p,k=k,b=k*k*3.7,bwhen="both",Vmode_b=k*k*bn,tc=0.30)["drop"])
# I2b natural voltage-mode damping during the ramp, DB 3.7 after STO, rates for 0.5 N*m step
def rs(p,S=0.5): q=PATH[p]; return (clamp-S/khi)/(q["sto"]-q["td"])
R["I2b_nat"]={}
for p in ("estop","comm"):
    r=rs(p); R["I2b_nat"][p]={"r":round(r,2),
      "worstk_drop200":round(max(sim(p,k=k,r=r,b=k*k*3.7,bwhen="both",Vmode_b=k*k*bn)["drop"] for k in ks),3),
      "worstk_drop250":round(max(sim(p,k=k,r=r,b=k*k*3.7,bwhen="both",Vmode_b=k*k*bn,tc=0.25)["drop"] for k in ks),3),
      "worstk_drop300":round(max(sim(p,k=k,r=r,b=k*k*3.7,bwhen="both",Vmode_b=k*k*bn,tc=0.30)["drop"] for k in ks),3),
      "worstk_drop250_def1":round(max(sim(p,k=k,r=r,b=k*k*3.7,bwhen="both",Vmode_b=k*k*bn,tc=0.25,deficit=1.0)["drop"] for k in ks),3),
      "step_khi":round(sim(p,r=r)["step"],3)}
# winding temperature: 0-40 C vs 20 C calibration, start torque error if V0 is fixed (not taken from the live loop)
a=0.00393
R["Vmode_start_torque_err_pct"]={"0C":round((1/(1+a*-20)-1)*100,2),"40C":round((1/(1+a*20)-1)*100,2)}
R["Vmode_start_step_arm_Nm"]={kk:round(10.0*abs(v)/100,3) for kk,v in R["Vmode_start_torque_err_pct"].items()}
# T09 literal: passive torque at the arm at 200 ms on EMG path (Idea 1, b_arm 9.3 at k_hi)
o=sim("emg",b=khi*khi*3.7); R["emg_DB_passive_torque_at200_Nm"]=round(khi*khi*3.7*math.radians(o["w"]),3); R["emg_w200_degps"]=round(o["w"],1)
print(json.dumps(R,indent=1))
json.dump(R,open("/workspace/inn/margin_revO_c_out.json","w"),indent=1)
