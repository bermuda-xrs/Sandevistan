import sys,time,importlib.util
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
spec=importlib.util.spec_from_file_location("s","/workspace/sv-sdstress/scripts/row12_power_sim.py");s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
d=s.draw_design(0,2);off=s.offsets(d)
t=time.time();
for k in range(10): s.draw_design(0,1)
print("design/subject",(time.time()-t)/10)
te=ti=tg=ta=0;n=0
for k in range(10):
  ton,g=d['ton'][0,0,k],d['gain'][0,0]
  t=time.time();x=s.emg_signal(0,0,0,k,20,ton,g);tg+=time.time()-t
  t=time.time();e=s.detect_emg(x);te+=time.time()-t
  t=time.time();y=s.angle_signal(0,0,0,k,ton,74.67+off[0,0,k]);ta+=time.time()-t
  t=time.time();im=s.detect_imu(y);ti+=time.time()-t
  t=time.time();s.rise_estimate(x)
print("emg sig",tg/10,"emg det",te/10,"ang sig",ta/10,"imu det",ti/10,"rise_est last",time.time()-t)
