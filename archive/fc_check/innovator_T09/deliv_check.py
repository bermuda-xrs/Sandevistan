exec(open('/workspace/fc_check/innovator_T09/check_innovator_T09.py').read().split('# ---- claim 1')[0])
print('estop_rmax_deliv', rmax_b9(T_deliv,0.0,True), 'comm', rmax_b9(T_deliv,t_comm,False), 'estop40', drop(T_deliv,lin(40),0,True)[0])
