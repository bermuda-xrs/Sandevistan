import pint, json
u=pint.UnitRegistry()
need_arm=4.838*u.N*u.m      # arm-side need (calc_SN5 l.141)
arm_max=10*u.N*u.m          # arm-side clamp ceiling (existing)
arm_cap=8*u.N*u.m           # FC #24 firmware cap
lim=5.148*u.N*u.m           # current joint limiter min
clamp=6.304*u.N*u.m         # current joint clamp
klo,khi=0.4138,1.5862
out={}
out['joint_need_at_klo']=(need_arm/klo).m
out['joint_need_at_khi']=(need_arm/khi).m
out['lever_span_ratio']=khi/klo
out['arm_window_ratio_cap8']=(arm_cap/need_arm).m
out['arm_window_ratio_max10']=(arm_max/need_arm).m
# fixed joint limiter L must satisfy L*k>=need_arm at klo and L*k<=arm_cap at khi
Lmin=need_arm/klo; Lmax_cap=arm_cap/khi; Lmax_10=arm_max/khi
out['L_min_joint']=Lmin.m; out['L_max_joint_cap8']=Lmax_cap.m; out['L_max_joint_10']=Lmax_10.m
out['feasible_fixed_cap8']=bool(Lmin<=Lmax_cap); out['feasible_fixed_10']=bool(Lmin<=Lmax_10)
out['limiter_scale_needed']=(Lmin/lim).m
out['arm_at_khi_if_L_min']=(Lmin*khi).m
# widest lever range a fixed limiter can cover with cap 8: khi/klo <= cap/need
out['k_lo_min_given_khi_cap8']=(need_arm*khi/arm_cap).m
out['k_hi_max_given_klo_cap8']=(arm_cap*klo/need_arm).m
json.dump(out,open('feas_RevW_quick.json','w'),indent=1); print(json.dumps(out,indent=1))
