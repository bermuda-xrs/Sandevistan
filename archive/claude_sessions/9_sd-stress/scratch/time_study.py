import os,sys,time
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,"/workspace/sv-sdstress/scripts")
import sd_stress as ss
import numpy as np
for study in (1000,1075):
    t=time.time(); 
    for i in range(16):
        t1=time.time(); ss.simulate_subject((study,i))
        if i<2: print(f"study {study} subject {i}: {time.time()-t1:.2f} s",flush=True)
    print(f"study {study} total (1 process): {time.time()-t:.1f} s",flush=True)
