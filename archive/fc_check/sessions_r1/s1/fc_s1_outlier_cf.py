"""FC counterfactual: 16-subject 10 ms studies with a |err|>20 ms trial; rescore with that trial set to the study's median error."""
import numpy as np, glob
from fc_s1_score import gate
raw=[dict(np.load(f)) for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz"))]
for r in (10,20):
  out=[]
  for Z in raw:
    for q,st in enumerate(Z["studies"]):
        off=Z["so"][q][:,None,None]+Z["se"][q][:,:,None]+Z["eps"][q]; ld=Z[f"lead_r{r}_L74.67"][q][:16].copy(); e=ld-74.67-off[:16]
        bad=np.isfinite(e)&(np.abs(np.nan_to_num(e))>20)
        if bad.any():
            p0=gate(ld,16)[0]; ld[bad]=74.67+off[:16][bad]+np.nanmedian(e); p1=gate(ld,16)[0]; out.append((int(st),p0,p1))
  print(f"r{r} n=16: studies {[o[0] for o in out]}; pass with outlier {[o[1] for o in out]}; pass with median error {[o[2] for o in out]}")
