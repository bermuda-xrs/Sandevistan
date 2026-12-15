import os,sys,time
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"/workspace/sv-sdstress/scripts")
import sd_stress as ss, row12_power_sim as sim
# one subject (30 trials): cost of each part, per config, per rise
study,i=1000,0
for ci,c in enumerate(ss.CONFIGS):
    d={k:v[i:i+1] for k,v in ss.scaled_design(study,c,i+1).items()}
    off=sim.offsets(d)[0]; ton,g=d["ton"][0],d["gain"][0]
    t=time.time()
    for j in range(3):
        for k in range(10):
            for L in ss.LEADS: ss.sim.detect_imu(sim.angle_signal(study,i,j,k,ton[j,k],L+off[j,k]))
    print(f"config {ss.cfg_name(c):8s} IMU part, 1 subject (60 detections): {time.time()-t:.2f} s",flush=True)
t=time.time()
for j in range(3):
    for k in range(10):
        for r in ss.RISES: sim.detect_emg(sim.emg_signal(study,i,j,k,r,ton[j,k],g[j]))
print(f"EMG part (config-independent), 1 subject (150 detections): {time.time()-t:.2f} s")
