import importlib.util, sys, numpy as np
root=sys.argv[1]
spec=importlib.util.spec_from_file_location("t10",root+"/scripts/t10_protocol.py"); t10=importlib.util.module_from_spec(spec); spec.loader.exec_module(t10)
N=t10.tm.size; REPS=10
for kind,NS in (("independent random walk x1.0",3000),("common-mode random walk x0.05",5000)):
    ni=npass=0
    for s in range(NS):
        if kind.startswith("indep"):
            g=np.random.default_rng(1000+s); x=np.cumsum(g.standard_normal((REPS,N)),1)
        else:
            g=np.random.default_rng(5000+s); w=np.cumsum(g.standard_normal(N))*0.05; x=np.tile(w,(REPS,1))+g.standard_normal((REPS,N))*0.001
        r=t10.assist_arrived(x); ni+=r["status"]!="INVALID"; npass+=r["passed"]
    print(f"{kind}: {NS} draws, not INVALID {ni}, PASS {npass}")
