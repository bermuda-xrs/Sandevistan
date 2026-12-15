exec(open('/workspace/fc_check/innovator_T09/check_innovator_T09.py').read().split('# ---- claim 1')[0])
import json; o={}
for t1ms in (1,10,25,40,49):
    t1=t1ms/1000; p=two(10,40,t_det-t1); t=toff_prof(clamp,p,t1); o[f"opt2_10_40_first_suspect_{t1ms}ms_margin"]=(t_lim-t)*1e3
o["opt3_c400_tdet_flip_ms"]=brentq(lambda td:(t_lim-toff_prof(clamp,concave(100,400),td))*1e3,0.05,0.12)*1e3
o["opt2_10_40_tdet_flip_ms"]=brentq(lambda td:(t_lim-toff_prof(clamp,two(10,40,td-tick),tick))*1e3,0.05,0.12)*1e3
o["opt1_r60_emg_drop_khi_cons_clampcmd"]=drop(clamp,lin(60),t_det,model="cons",k=k_hi,deliv=T_deliv)[0]
print(json.dumps(o,indent=1)); json.dump(o,open('/workspace/fc_check/innovator_T09/fc_out_extra2.json','w'),indent=1)
