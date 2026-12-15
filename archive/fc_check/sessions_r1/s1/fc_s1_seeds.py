"""FC independent seed audit for de14849 row12_power_sim.py (re-implemented key tree, not imported).
1) every spawn key the sim uses for studies 0-249 -> unique generator state? 2) trailing-zero
behaviour of entropy lists vs spawn keys; 3) old scheme collision reproduced; 4) design SD from raw."""
import numpy as np, glob, itertools
ROOT=20261122
def st(key): return np.random.SeedSequence(ROOT,spawn_key=key).generate_state(4,np.uint64).tobytes()
print("entropy list [5,3] == [5,3,0]:", np.array_equal(np.random.SeedSequence([5,3]).generate_state(4),np.random.SeedSequence([5,3,0]).generate_state(4)))
print("entropy list [1,2,3,4] == [1,2,3,4,0]:", np.array_equal(np.random.SeedSequence([1,2,3,4]).generate_state(4),np.random.SeedSequence([1,2,3,4,0]).generate_state(4)))
print("spawn_key (5,3) == (5,3,0):", st((5,3))==st((5,3,0)), "; (5,) == (5,0):", st((5,))==st((5,0)), "; () vs (0,):", st(())==st((0,)))
seen={}; n=0; dup=[]
for s in range(250):
    for i in range(48):
        keys=[("subj",(s,i,0))]
        for j in range(3):
            keys.append(("sess",(s,i,1+j,0)))
            for k in range(10):
                for c,lab in ((0,"jit"),(1,"emg"),(2,"ang")): keys.append((lab,(s,i,1+j,1+k,c)))
        for lab,key in keys:
            h=st(key); n+=1
            if h in seen: dup.append((key,seen[h]))
            else: seen[h]=key
print(f"keys used: {n}, distinct states: {len(seen)}, collisions: {len(dup)}")
# also cross-check vs root entropy alone and vs prefix nodes (never drawn from, but check)
print("root state collides with any key:", np.random.SeedSequence(ROOT).generate_state(4,np.uint64).tobytes() in seen)
pref=sum(st(k) in seen for k in [(s,) for s in range(250)]+[(s,i) for s in range(250) for i in range(48)])
print("prefix nodes (s,),(s,i) colliding with used keys:",pref)
# legacy scheme collision count for comparison (same design space)
old=[ ([s,i],[s,i,0]) for s in range(1000,1250) for i in range(48)]
print("legacy [seed,i]==[seed,i,0] collisions:",sum(np.array_equal(np.random.SeedSequence(a).generate_state(2),np.random.SeedSequence(b).generate_state(2)) for a,b in old),"of",len(old))
# variance from author's raw
so=[];se=[];eps=[]
for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz")):
    Z=np.load(f); so.append(Z["so"].reshape(-1)); se.append(Z["se"].reshape(-1,3)); eps.append(Z["eps"].reshape(-1,3,10))
so,se,eps=np.concatenate(so),np.concatenate(se),np.concatenate(eps)
sm=(so[:,None,None]+se[:,:,None]+eps).mean(axis=(1,2))
print(f"raw: subjects {so.size}; SD subj {so.std(ddof=1):.3f}, sess {se.std(ddof=1):.3f}, trial {eps.std(ddof=1):.3f}; subject-mean SD {sm.std(ddof=1):.3f} (design {np.sqrt(64+36/3+100/30):.3f}); 95% CI of SD [{sm.std(ddof=1)*np.sqrt((sm.size-1)/__import__('scipy').stats.chi2.ppf(.975,sm.size-1)):.3f},{sm.std(ddof=1)*np.sqrt((sm.size-1)/__import__('scipy').stats.chi2.ppf(.025,sm.size-1)):.3f}]")
print("corr(so,se_j):",[round(float(np.corrcoef(so,se[:,j])[0,1]),4) for j in range(3)], " max|se0/so - 0.75| check: frac(|se0-0.75so|<1e-9) =",float(np.mean(np.abs(se[:,0]-0.75*so)<1e-9)))
# regenerate subject offsets from the key tree independently and compare with raw
r=np.array([np.random.default_rng(np.random.SeedSequence(ROOT,spawn_key=(s,i,0))).normal(0,8) for s in range(250) for i in range(48)])
print("independent regen of subject offsets == raw:", np.allclose(r,so,atol=0,rtol=0))
