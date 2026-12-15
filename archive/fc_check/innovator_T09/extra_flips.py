import sys; sys.argv=['x']
exec(open('/workspace/fc_check/innovator_T09/check_innovator_T09.py').read().split('# ---- claim 1')[0])
out={}
out['estop_rmax_clamp']=rmax_b9(clamp,0.0,True)
out['comm_rmax_clamp']=rmax_b9(clamp,t_comm,False)
for nm,T0,p,td,sto in (("estop40_assist",T_assist,lin(40),0.0,True),("emg60_clamp",clamp,lin(60),t_det,False),
                       ("emg80_clamp",clamp,lin(80),t_det,False),("opt2_10_40",clamp,two(10,40,t_det-tick),tick,False),
                       ("opt3_c400",clamp,concave(100,400),t_det,False),("comm40_assist",T_assist,lin(40),t_comm,False)):
    out['t_react_flip_'+nm]=brentq(lambda tr: drop(T0,p,td,sto,t_end=tr)[0]-10,0.15,0.3,xtol=1e-6)*1e3
# k at which consistent-model estop/comm at rd40 hits 10 deg
out['k_flip_estop40']=brentq(lambda k: drop(T_assist/k,lin(40),0.0,True,model='cons',k=k)[0]-10,1.0,1.6,xtol=1e-6)
out['k_flip_comm40']=brentq(lambda k: drop(T_assist/k,lin(40),t_comm,False,model='cons',k=k)[0]-10,1.0,1.6,xtol=1e-6)
out['t_det_flip_r60_ms']=(t_lim-(clamp-Tres/k_hi)/60)*1e3
out['rate_flip_r60']=(clamp-Tres/k_hi)/(t_lim-t_det)
import json; print(json.dumps(out,indent=1)); json.dump(out,open('/workspace/fc_check/innovator_T09/fc_out_extra.json','w'),indent=1)
