# FC gate — S1 seed fix / row-12 power rerun (round 1) — 2026-11-22 (KST)

**ALL DATA SYNTHETIC.**
- **Target:** `/workspace/claude_sessions/1_seed-fix/REPORT.md`, which covers branch `sim/row12-power-seedfix` @ de14849 (local only; `git ls-remote` shows no remote ref).
- **Author artefacts:** `/workspace/powersim/fix/`.
- **FC scratch work:** `/workspace/fc_check/sessions_r1/s1/`, including the `tree/` worktree at de14849. FC changed no repo files and pushed nothing.

## Method
1. **Independent checks first**, all in FC's own code, none of it imported from `row12_power_sim.py`:
   - `fc_s1_seeds.py`: re-implements the spawn-key tree, enumerates every key the sim uses for studies 0–249, checks the zero-padding behaviour, and reads the variance from the raw `so/se/eps` arrays. It also regenerates the subject offsets independently.
   - `fc_s1_score.py`: FC's own pooled t-bound gate, correction, and rise-error sums on the author's raw npz.
   - `fc_s1_analyze.py`: per-study agreement, Clopper-Pearson (CP) intervals, binomial tests with Holm correction, the probit-√n crossing with a 2000× study bootstrap (plus a logit-in-n alternative), Fisher tests against FC powersim_r1 `scored/*.json`, and a lower-bound shift comparison at 30 ms.
   - `fc_s1_misc.py`: outlier and NaN counts, analytic nct power with both SD and robust SD, and the chance offset.
   - `fc_s1_outlier_cf.py`: outlier counterfactual.
   - Own mutation test: legacy seeds put back into a scratch copy.
   - Own `SyntheticSource` re-seeds, as variant A (subject only) and variant B (full spawn tree), each with the full suite.
2. **Author code in scratch:**
   - `simulate --studies 100:104` gives 28/28 arrays bit-identical to `raw_100.npz`.
   - `score` plus `report` on the author's raw gives `scored.json` and `tables.md` **identical** to the author's.
   - `seed_audit.py` and `flips_audit.py` re-run on de14849 give logs identical to the author's.
   - Full pytest at de14849 (venv 3.12, `PYTHONPATH=src`).

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed) | Correct value |
|---|---|---|---|---|---|---|
| 1 | Header | Head de14849 from 504c035; diff touches only docs/, scripts/, tests/; not pushed | VERIFIED | — | `git diff --stat 504c035 de14849` shows 3 files (docs, scripts, tests). No remote ref. | — |
| 2 | Seeding | Spawn-key tree removes the [seed,i] ≡ [seed,i,0] collision and has no new collisions | VERIFIED | — | 1,128,000 keys used (12,000 subject, 36,000 session, 360,000 × 3 trial streams), all distinct. The root and the prefix nodes (s,), (s,i) collide with nothing. Spawn key (5,3) ≠ (5,3,0). The legacy scheme collides 12,000 of 12,000. FC's independent regeneration of subject offsets equals the raw `so` exactly. | — |
| 3 | Seeding | Mechanism: "SeedSequence drops trailing zeros" | MISLEADING | minor | The real mechanism is that short entropy lists are **zero-padded to the 4-word pool**. So [5,3] ≡ [5,3,0] and [1,2,3] ≡ [1,2,3,0], but [1,2,3,4] ≠ [1,2,3,4,0]. FC's r1 report used the same wording; FC owns that. | "Entropy lists shorter than 4 words are zero-padded, so trailing zeros up to length 4 collide" |
| 4 | Variance | Realised SD 7.953/6.013/9.978; subject-mean SD 8.871 vs 8.907; all corr ≈ 0 | VERIFIED | — | Same numbers from raw (12,000 subjects). The 95% χ² CI for the subject-mean SD is 8.760–8.985 and contains 8.907. corr(so, se_j) = −0.0011/+0.0077/+0.0006. No session-0 offset equals 0.75·so. | — |
| 5 | Power vs subjects | 16…48-subject pass counts at 10/20 ms (e.g. 209/250, 167/250 at 16) | VERIFIED | — | FC's independent gate matches on 58 pass/fail keys × 250 studies with 0 mismatches. The author's code re-run is identical. | — |
| 6 | Crossing | 0.8 at 14.7 subj (12.4–16.8) at 10 ms; 22.8 (20.2–25.4) at 20 ms; 10 ms is an extrapolation | VERIFIED | — | FC fit: 14.74 (12.34–16.75) and 22.84 (20.19–25.47). Logit-in-n gives 14.59 / 23.08. At 10 ms the first grid point is already ≥ 0.8, so the extrapolation label is correct. Trials 442/685 = 30 × point. | — |
| 7 | Crossing | Planning reading ≈17 (10 ms) and ≈25 (20 ms) is "safer"; the 16-subject design reaches 0.8 "only at 10 ms here" | VERIFIED, with caveat | minor | Analytic recompute: 0.788 / 0.626, n(0.8) = 17 / 25. The robust detector SD gives the same n. The sim point estimate at 16 subj is 0.836, but its CP CI (0.784–0.880) does not exclude < 0.8, so "reaches 0.8" is a point-estimate statement. | "Point estimate 0.836 (CI 0.784–0.880)" |
| 8 | Baseline five-row | Power 0.836/0.668/0.400/0.236/0.012; false pass 0.048/0.024/0/0/0; err −0.25/−1.38/−3.01/−3.95/−7.96 | VERIFIED | — | Independent recompute is identical, CIs included. | — |
| 9 | Correction | Corrected power 0.980/0.964/0.944/0.936/0.868; corrected false pass 0.276/0.172/0.092/0.088/0.060; rise err +17.8±15.9 … −0.8±21.4; cutoff table | VERIFIED | — | Identical in FC's scorer. One-sided p: 9.5e-32 / 1.7e-12 / 0.0039 / 0.0078 / 0.27. Holm-adjusted: 0 / 0 / 0.012 / 0.016 / 0.27. "Holm leaves 10–40 ms below 0.05" holds. No cutoff gives false pass ≤ 0.05 at 10–20 ms (lowest is 31 and 25 out of 250 at 80 Hz). | — |
| 10 | Agreement with FC | "No uncorrected power or false-pass cell differs (Fisher p ≥ 0.17)"; corrected power higher at 30 ms (p = 0.003) and 80 ms (p = 0.048) of 20 | VERIFIED | minor | FC's recompute against `powersim_r1/scored/*.json`: the minimum over 15 cells (uncorrected power plus all false-pass cells) is **0.1708**. Over all 20 the minimum is 0.0028 (30 ms corrected), just above Bonferroni 0.0025, and 2 cells have p < 0.05. **Added by FC:** at 30 ms the lower-bound shift vs FC is the same uncorrected (+0.617 ms) and corrected (+0.639 ms; Welch p 0.022 / 0.018). The gap therefore comes from the shared offset and noise draw, not from a difference in correction code. That supports the author's "opposite chance offsets" reading, which the author had left "only partly explained". | — |
| 11 | Chance offset | First-16-subject offsets average +0.20 ms (SE 0.14, z 1.4); "centred" rows are post hoc | VERIFIED | — | +0.202 ms. The design SE of 0.141 gives z 1.43; the empirical SE of 0.130 gives z 1.55. They are labelled post hoc, not used as replacements. | — |
| 12 | Outliers | 11 of 359,947 detected 10 ms trials have err −0.5 to −1.4 s from early IMU onsets; 53 NaN of 360,000; at 16 subj, 2 of 4 affected studies flip to fail | VERIFIED | minor (open risk) | 11 found (min −1397.0 ms), 53 NaN. The counterfactual reproduces pass [F,F,T,T] → [T,T,T,T]. This is a real detector-robustness issue (IMU firing on noise); it is open, not a report error. | — |
| 13 | Repo scope | Merged `SyntheticSource` (src/sources.py:56–62) has the same collision (10.55 ms over 640 subjects); README quotes 8.91 for `run --synthetic` | VERIFIED | major (open, out of S1 scope) | The `seed_audit.py` re-run is identical: corr 1.0, ratio 0.75, SD 10.553. README lines 191–193 cite 8.91 ms. The fix belongs in `src/` and is not in this branch. | — |
| 14 | PR #4 bounds | The bounds don't depend on between-subject spread (lead err −3.879/−3.907/−3.996; delay 46.56/46.56/47.36; guard band; pass/fail flips unchanged) | VERIFIED | — | The author's `seed_audit` and `flips_audit` re-run on de14849 give byte-identical logs. Flips: 40/62 fail and 120 passes under all three variants (62 ms lower bound 49.88 / 56.25 / 56.65). | — |
| 15 | Tests | 101 passed, 7 xfailed at head; 101/7 with `SyntheticSource` re-seeded | VERIFIED | — | FC run at de14849 (3.12): 101 passed, 7 xfailed. FC's own re-seeds of `src/sources.py`: A (subject only) 101/7 and B (full spawn tree) 101/7. That is 94 PR #4-era tests plus the 7 new ones, and it matches FC's earlier 94/7 at 504c035. | — |
| 16 | Tests | Mutation: old seeding gives 2 failed / 5 passed | VERIFIED | — | FC's own mutation of `draw_design` fails exactly `test_variance_components_match_design` and `test_no_session_offset_correlated_with_subject` (2 failed, 5 passed). | — |
| 17 | Run record | Script edited between chunks; chunks bit-identical; 250-study target fixed before launch; interim peek didn't change it | VERIFIED (bit-identity) / UNVERIFIABLE (process) | minor | FC re-simulated a middle chunk (studies 100–103, which the author did not test): 28/28 arrays identical. The pre-registration and interim-peek statements can't be checked from artefacts. | — |
| 18 | Withdrawals | Round-1 numbers withdrawn; the "detector noise" explanation was wrong | VERIFIED | — | Consistent with FC powersim r1, which found the seed defect. | — |

## Overall: **PASS**
- No critical or major item is wrong in S1's own claims. Every number traces to a script output and recomputes independently.
- The seed fix removes the collision, creates no new one across the 1.128 M streams used, and recovers the design SD (8.871 vs 8.907 ms, CI includes it).
- Open risks carried forward, not counted against S1:
  - #13: the merged `SyntheticSource` still has the collision, and README quotes 8.91 ms for it.
  - #12: early IMU onsets on noise.

## Top 3 problems
1. **The bug is still in merged `src`** (#13, major, outside S1's scope). `SyntheticSource` still has session 0 = 0.75 × subject, so `run --synthetic` spread is 10.55 ms, not the 8.91 the README claims. PR #4's bounds and tests are unaffected (#14, #15).
2. **Early IMU onsets on noise** (#12, open risk). These are 11 trials of −0.5 to −1.4 s error that flip 2 of 4 affected 16-subject studies. The detector doesn't reject them; real-data behaviour is unknown.
3. **Wording and precision nits** (#3, #7, #10):
   - The mechanism is zero-padding to the 4-word pool, not general stripping of trailing zeros.
   - "16 subjects reaches 0.8 at 10 ms" is a point estimate (CI 0.784–0.880).
   - The 30 ms corrected-power gap is explained by a shared offset (equal lower-bound shift uncorrected and corrected) and needn't stay "only partly explained".

## Files
`/workspace/fc_check/sessions_r1/s1/`:
- Scripts: `fc_s1_seeds.py`, `fc_s1_score.py`, `fc_s1_analyze.py`, `fc_s1_misc.py`, `fc_s1_outlier_cf.py`.
- Outputs: `fc_s1_seeds.txt`, `fc_s1_analyze.txt`, `fc_s1_misc.txt`, `fc_s1_outlier_cf.txt`, `pad_check.txt`, `resim_diff.txt`, `mutation_fc.txt`, `pytest_de14849.log`, `pytest_reseed_{A,B}.log`, `author_rerun/`, `author_audit/`.

## Appendix: check script

### fc_s1_seeds.py
```python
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
```

### fc_s1_score.py
```python
"""FC independent scorer of the author's raw npz (own pooled t-bound gate, own correction, own CP/probit/bootstrap).
Does not import row12_power_sim.py. Gate: subject means of session means of detected trials; LB = mean - t.95*sd/sqrt(n)
> 68.67 and missed fraction <= 0.10 (LeadStats semantics, planned shape = simulated)."""
import numpy as np, glob, json
from scipy import stats, optimize
from multiprocessing import Pool
GATE=68.67; CUTS=(20,40,80); RISES=(10,20,30,40,80); NG=tuple(range(16,49,4))
def gate(lead,n):
    L=lead[:n]; ok=np.isfinite(L); miss=1-ok.mean()
    with np.errstate(invalid="ignore"):
        sess=np.nansum(np.where(ok,L,0),axis=2)/ok.sum(axis=2)        # (n,3) session means
    sm=np.nanmean(sess,axis=1)
    lb=sm.mean()-stats.t.ppf(.95,n-1)*sm.std(ddof=1)/np.sqrt(n)
    return bool(lb>GATE and miss<=0.10), float(lb)
def one(Z):
    off=Z["so"][:,None,None]+Z["se"][:,:,None]+Z["eps"]; o={}
    for r in (10,20):
        for n in NG: o[f"pw_r{r}_n{n}"]=gate(Z[f"lead_r{r}_L74.67"],n)[0]
    for r in RISES:
        for L in (74.67,68.67):
            ld=Z[f"lead_r{r}_L{L}"][:16]; tr=(L+off)[:16]; o[f"raw_r{r}_L{L}"],o[f"lb_raw_r{r}_L{L}"]=gate(ld,16)
            o[f"err_r{r}_L{L}"]=float(np.nanmean(ld-tr))
            for ci,c in enumerate(CUTS):
                re=Z[f"rest_r{r}"][:16][...,ci]; re=np.where(np.isfinite(re),re,np.nanmedian(re))
                lc=ld-(-0.109*re+0.51); o[f"c{c}_r{r}_L{L}"],o[f"lb_c{c}_r{r}_L{L}"]=gate(lc,16); o[f"cerr{c}_r{r}_L{L}"]=float(np.nanmean(lc-tr))
        for ci,c in enumerate(CUTS):
            e=Z[f"rest_r{r}"][:16][...,ci]-r; o[f"rerr{c}_r{r}"]=(float(np.nansum(e)),float(np.nansum(e*e)),int(np.isfinite(e).sum()))
    return o
if __name__=="__main__":
    per=[]
    for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz")):
        Z=dict(np.load(f)); per+=[{k:v[i] for k,v in Z.items() if k!="studies"}|{"study":int(Z["studies"][i])} for i in range(len(Z["studies"]))]
    with Pool(6) as p: S=p.map(one,per,chunksize=4)
    ids=[q["study"] for q in per]; assert sorted(ids)==list(range(250))
    for s,i in zip(S,ids): s["study"]=i
    json.dump(S,open("fc_s1_scored.json","w")); print("scored",len(S))
```

### fc_s1_analyze.py
```python
"""FC analysis: per-study agreement with author's scored.json, recomputed tables, crossings+CI,
binomial tests, Fisher vs FC powersim_r1 outputs, LB comparison at 30 ms corrected."""
import json, numpy as np
from scipy import stats, optimize
F=json.load(open("fc_s1_scored.json")); F={s["study"]:s for s in F}
A=json.load(open("/workspace/powersim/fix/scored.json")); AS={s["study"]:s for s in A["studies"]}
keys=[k for k in AS[0] if isinstance(AS[0][k],bool)]
mism={k:sum(F[i][k]!=AS[i][k] for i in range(250)) for k in keys}
print(f"pass/fail keys compared: {len(keys)} x 250 studies; total mismatches {sum(mism.values())}", {k:v for k,v in mism.items() if v})
errd=max(abs(F[i][k]-AS[i][k]) for i in range(250) for k in AS[0] if k.startswith(("err_","cerr")))
print(f"max |diff| mean lead err / corrected err: {errd:.2e}")
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def f(k,n): lo,hi=cp(k,n); return f"{k}/{n}={k/n:.3f} ({lo:.3f}-{hi:.3f})"
S=[F[i] for i in range(250)]; N=250
NG=tuple(range(16,49,4))
def fit(ns,ks,N):
    x=np.sqrt(np.array(ns,float))
    nll=lambda b:-np.sum(ks*np.log(np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-12,1-1e-12))+(N-ks)*np.log(np.clip(1-stats.norm.cdf(b[0]+b[1]*x),1e-12,1)))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-11,maxiter=8000)).x
    return ((stats.norm.ppf(.8)-b[0])/b[1])**2,b
rng=np.random.default_rng(777)
print("\n== Power vs subjects (true 74.67)")
for r in (10,20):
    M=np.array([[s[f"pw_r{r}_n{n}"] for n in NG] for s in S],float); ks=M.sum(0)
    print(f"r{r}: "+"  ".join(f"{n}:{int(k)}" for n,k in zip(NG,ks)))
    x,b=fit(NG,ks,N); bs=[fit(NG,M[rng.integers(0,N,N)].sum(0),N)[0] for _ in range(2000)]
    # logit-in-n alternative form
    xs=np.array(NG,float); nll=lambda c:-np.sum(ks*np.log(np.clip(1/(1+np.exp(-(c[0]+c[1]*xs))),1e-12,1))+(N-ks)*np.log(np.clip(1-1/(1+np.exp(-(c[0]+c[1]*xs))),1e-12,1)))
    c=optimize.minimize(nll,[-1,.2],method="Nelder-Mead").x; xl=(np.log(4)-c[0])/c[1]
    print(f"   0.8 crossing probit-sqrt(n): {x:.2f} subj, 95% study-bootstrap [{np.percentile(bs,2.5):.2f},{np.percentile(bs,97.5):.2f}]; alt logit-in-n: {xl:.2f}; first grid point already >=0.8: {ks[0]/N>=.8}")
print("\n== Five-row baseline + corrected (16x3x10)")
for r in (10,20,30,40,80):
    kp=sum(s[f"raw_r{r}_L74.67"] for s in S); kf=sum(s[f"raw_r{r}_L68.67"] for s in S)
    kpc=sum(s[f"c40_r{r}_L74.67"] for s in S); kfc=sum(s[f"c40_r{r}_L68.67"] for s in S)
    t=np.array([s[f"rerr40_r{r}"] for s in S],float).sum(0); m=t[0]/t[2]; sd=np.sqrt((t[1]-t[2]*m*m)/(t[2]-1))
    pb=lambda k:stats.binomtest(k,N,.05,alternative="greater").pvalue
    print(f"r{r}: power {f(kp,N)} | FP {f(kf,N)} p={pb(kf):.2g} | err {np.mean([s[f'err_r{r}_L74.67'] for s in S]):+.2f} | corr power {f(kpc,N)} | corr FP {f(kfc,N)} p={pb(kfc):.2g} | cerr {np.mean([s[f'cerr40_r{r}_L74.67'] for s in S]):+.2f} | rise err {m:+.1f}±{sd:.1f}")
    print("      cutoffs (power/FP): "+"; ".join(f"{c} Hz {sum(s[f'c{c}_r{r}_L74.67'] for s in S)}/{sum(s[f'c{c}_r{r}_L68.67'] for s in S)}" for c in (20,40,80)))
# Holm over 5 primary FP p
ps=sorted([(r,stats.binomtest(sum(s[f'c40_r{r}_L68.67'] for s in S),N,.05,alternative='greater').pvalue) for r in (10,20,30,40,80)],key=lambda x:x[1])
print("Holm-adjusted corrected FP p:",[(r,round(min(1,p*(5-i)),4)) for i,(r,p) in enumerate(ps)])
print("\n== Fisher vs FC powersim_r1 (two-sided)")
R1="/workspace/fc_check/powersim_r1/scored/"
def ld(p): return json.load(open(R1+p))["studies"]
rows=[]
for r in (10,20,30,40,80):
    pw=ld(f"pw48_r{r}.json") if r in (10,20) else ld(f"pw16_r{r}.json"); fp=ld(f"fp_r{r}.json")
    for lab,FC,key_fc,key_a in (("power raw",pw,"16_raw",f"raw_r{r}_L74.67"),("power c40",pw,"16_c40",f"c40_r{r}_L74.67"),
                                ("FP raw",fp,"16_raw",f"raw_r{r}_L68.67"),("FP c40",fp,"16_c40",f"c40_r{r}_L68.67")):
        a=sum(s[key_a] for s in S); b=sum(s[key_fc]["passed"] for s in FC); nb=len(FC)
        p=stats.fisher_exact([[a,N-a],[b,nb-b]])[1]; rows.append((lab,r,a,b,nb,p))
for lab,r,a,b,nb,p in rows: print(f"{lab:10s} r{r}: author {a}/250  FC {b}/{nb}  p={p:.4f}")
unc=[p for lab,r,a,b,nb,p in rows if lab in("power raw","FP raw","FP c40")]
print(f"min p over uncorrected power + all FP cells (15): {min(unc):.4f}; min over all 20: {min(p for *_,p in rows):.4f}; count p<0.05: {sum(p<.05 for *_,p in rows)}; Bonferroni 0.05/20={0.05/20}")
# LB comparison at 30 ms corrected, author vs FC
lbA=np.array([s["lb_c40_r30_L74.67"] for s in S]); lbF=np.array([s["16_c40"]["lb"] for s in ld("pw16_r30.json")])
print(f"\n30 ms corrected LB: author mean {lbA.mean():.3f} sd {lbA.std(ddof=1):.3f}; FC mean {lbF.mean():.3f} sd {lbF.std(ddof=1):.3f}; Welch p={stats.ttest_ind(lbA,lbF,equal_var=False).pvalue:.3f}; KS p={stats.ks_2samp(lbA,lbF).pvalue:.3f}")
lbA=np.array([s["lb_raw_r30_L74.67"] for s in S]); lbF=np.array([s["16_raw"]["lb"] for s in ld("pw16_r30.json")])
print(f"30 ms raw LB: author mean {lbA.mean():.3f} sd {lbA.std(ddof=1):.3f}; FC mean {lbF.mean():.3f} sd {lbF.std(ddof=1):.3f}; Welch p={stats.ttest_ind(lbA,lbF,equal_var=False).pvalue:.3f}")
```

### fc_s1_misc.py
```python
"""FC: outlier counts and analytic nct power from the author's raw (independent)."""
import numpy as np, glob
from scipy import stats
raw=[dict(np.load(f)) for f in sorted(glob.glob("/workspace/powersim/fix/raw/raw_*.npz"))]
cat=lambda k: np.concatenate([z[k] for z in raw])
off=cat("so")[:,:,None,None]+cat("se")[:,:,:,None]+cat("eps")
for r in (10,20):
    e=cat(f"lead_r{r}_L74.67")-74.67-off; fin=np.isfinite(e)
    big=np.argwhere(fin & (np.abs(np.nan_to_num(e))>20))
    ef=e[fin]; q=np.percentile(ef,[25,75])
    print(f"r{r}: trials {e.size}, NaN {int((~fin).sum())}, detected {int(fin.sum())}, |err|>20ms {len(big)} (min err {ef.min():.1f}), mean err {ef.mean():+.3f}, SD {ef.std(ddof=1):.2f}, IQR/1.349 {(q[1]-q[0])/1.349:.2f}")
    sd0=np.sqrt(64+36/3+100/30); 
    for lab,sde in (("SD incl outliers",ef.std(ddof=1)),("robust SD",(q[1]-q[0])/1.349)):
        sd=np.sqrt(sd0**2+sde**2/30); eff=6+ef.mean()
        pw=lambda n: stats.nct.sf(stats.t.ppf(.95,n-1),n-1,eff/(sd/np.sqrt(n)))
        need=next(n for n in range(2,300) if pw(n)>=.8)
        print(f"   analytic ({lab} {sde:.2f}): subj-mean SD {sd:.3f}; power 16/24/32/48 = {[round(pw(n),3) for n in (16,24,32,48)]}; n(0.8)={need}")
# study-mean offset at n=16 (chance shift claim +0.20 ms)
m16=off[:,:16].mean(axis=(1,2,3)); print(f"mean of 16-subject study-mean offset {m16.mean():+.3f} ms, SE {m16.std(ddof=1)/np.sqrt(len(m16)):.3f}, z {m16.mean()/(m16.std(ddof=1)/np.sqrt(len(m16))):+.2f}")
```

### fc_s1_outlier_cf.py
```python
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
```

### Key outputs
```
entropy list [5,3] == [5,3,0]: True
entropy list [1,2,3,4] == [1,2,3,4,0]: False
spawn_key (5,3) == (5,3,0): False ; (5,) == (5,0): False ; () vs (0,): False
keys used: 1128000, distinct states: 1128000, collisions: 0
root state collides with any key: False
prefix nodes (s,),(s,i) colliding with used keys: 0
legacy [seed,i]==[seed,i,0] collisions: 12000 of 12000
raw: subjects 12000; SD subj 7.953, sess 6.013, trial 9.978; subject-mean SD 8.871 (design 8.907); 95% CI of SD [8.760,8.985]
corr(so,se_j): [-0.0011, 0.0077, 0.0006]  max|se0/so - 0.75| check: frac(|se0-0.75so|<1e-9) = 0.0
independent regen of subject offsets == raw: True
[1,0,0]==default_rng(1): True
[1,2,3]==[1,2,3,0]: True
re-simulated studies [np.int64(100), np.int64(101), np.int64(102), np.int64(103)] with committed de14849 script in FC scratch worktree; arrays compared 28 ; non-identical: []
pass/fail keys compared: 58 x 250 studies; total mismatches 0 {}
max |diff| mean lead err / corrected err: 0.00e+00

== Power vs subjects (true 74.67)
r10: 16:209  20:223  24:235  28:239  32:242  36:247  40:248  44:250  48:250
   0.8 crossing probit-sqrt(n): 14.74 subj, 95% study-bootstrap [12.34,16.75]; alt logit-in-n: 14.59; first grid point already >=0.8: True
r20: 16:167  20:189  24:206  28:217  32:228  36:228  40:234  44:239  48:245
   0.8 crossing probit-sqrt(n): 22.84 subj, 95% study-bootstrap [20.19,25.47]; alt logit-in-n: 23.08; first grid point already >=0.8: False

== Five-row baseline + corrected (16x3x10)
r10: power 209/250=0.836 (0.784-0.880) | FP 12/250=0.048 (0.025-0.082) p=0.6 | err -0.25 | corr power 245/250=0.980 (0.954-0.993) | corr FP 69/250=0.276 (0.222-0.336) p=9.5e-32 | cerr +2.27 | rise err +17.8±15.9
      cutoffs (power/FP): 20 Hz 249/153; 40 Hz 245/69; 80 Hz 241/31
r20: power 167/250=0.668 (0.606-0.726) | FP 6/250=0.024 (0.009-0.052) p=0.99 | err -1.38 | corr power 241/250=0.964 (0.933-0.983) | corr FP 43/250=0.172 (0.127-0.225) p=1.7e-12 | cerr +1.64 | rise err +12.4±16.8
      cutoffs (power/FP): 20 Hz 249/121; 40 Hz 241/43; 80 Hz 236/25
r30: power 100/250=0.400 (0.339-0.464) | FP 0/250=0.000 (0.000-0.015) p=1 | err -3.01 | corr power 236/250=0.944 (0.908-0.969) | corr FP 23/250=0.092 (0.059-0.135) p=0.0039 | cerr +0.72 | rise err +8.9±17.7
      cutoffs (power/FP): 20 Hz 246/72; 40 Hz 236/23; 80 Hz 213/14
r40: power 59/250=0.236 (0.185-0.294) | FP 0/250=0.000 (0.000-0.015) p=1 | err -3.95 | corr power 234/250=0.936 (0.898-0.963) | corr FP 22/250=0.088 (0.056-0.130) p=0.0078 | cerr +0.62 | rise err +6.6±18.4
      cutoffs (power/FP): 20 Hz 245/61; 40 Hz 234/22; 80 Hz 208/13
r80: power 3/250=0.012 (0.002-0.035) | FP 0/250=0.000 (0.000-0.015) p=1 | err -7.96 | corr power 217/250=0.868 (0.820-0.907) | corr FP 15/250=0.060 (0.034-0.097) p=0.27 | cerr +0.16 | rise err -0.8±21.4
      cutoffs (power/FP): 20 Hz 241/35; 40 Hz 217/15; 80 Hz 166/5
Holm-adjusted corrected FP p: [(10, np.float64(0.0)), (20, np.float64(0.0)), (30, np.float64(0.0117)), (40, np.float64(0.0155)), (80, np.float64(0.2712))]

== Fisher vs FC powersim_r1 (two-sided)
power raw  r10: author 209/250  FC 96/120  p=0.3862
power c40  r10: author 245/250  FC 117/120  p=0.7177
FP raw     r10: author 12/250  FC 11/250  p=1.0000
FP c40     r10: author 69/250  FC 66/250  p=0.8404
power raw  r20: author 167/250  FC 81/120  p=0.9066
power c40  r20: author 241/250  FC 111/120  p=0.1226
FP raw     r20: author 6/250  FC 3/250  p=0.5038
FP c40     r20: author 43/250  FC 38/250  p=0.6275
power raw  r30: author 100/250  FC 39/120  p=0.1708
power c40  r30: author 236/250  FC 101/120  p=0.0028
FP raw     r30: author 0/250  FC 1/250  p=1.0000
FP c40     r30: author 23/250  FC 30/250  p=0.3836
power raw  r40: author 59/250  FC 26/120  p=0.7919
power c40  r40: author 234/250  FC 105/120  p=0.0693
FP raw     r40: author 0/250  FC 0/250  p=1.0000
FP c40     r40: author 22/250  FC 22/250  p=1.0000
power raw  r80: author 3/250  FC 0/120  p=0.5540
power c40  r80: author 217/250  FC 94/120  p=0.0480
FP raw     r80: author 0/250  FC 0/250  p=1.0000
FP c40     r80: author 15/250  FC 9/250  p=0.2955
min p over uncorrected power + all FP cells (15): 0.1708; min over all 20: 0.0028; count p<0.05: 2; Bonferroni 0.05/20=0.0025

30 ms corrected LB: author mean 71.777 sd 2.226; FC mean 71.138 sd 2.506; Welch p=0.018; KS p=0.273
30 ms raw LB: author mean 68.046 sd 2.225; FC mean 67.429 sd 2.501; Welch p=0.022
r10: trials 360000, NaN 53, detected 359947, |err|>20ms 11 (min err -1397.0), mean err -0.257, SD 5.70, IQR/1.349 3.01
   analytic (SD incl outliers 5.70): subj-mean SD 8.968; power 16/24/32/48 = [np.float64(0.788), np.float64(0.919), np.float64(0.971), np.float64(0.997)]; n(0.8)=17
   analytic (robust SD 3.01): subj-mean SD 8.924; power 16/24/32/48 = [np.float64(0.791), np.float64(0.921), np.float64(0.972), np.float64(0.997)]; n(0.8)=17
r20: trials 360000, NaN 53, detected 359947, |err|>20ms 12 (min err -1396.7), mean err -1.384, SD 5.56, IQR/1.349 2.61
   analytic (SD incl outliers 5.56): subj-mean SD 8.965; power 16/24/32/48 = [np.float64(0.626), np.float64(0.789), np.float64(0.886), np.float64(0.969)]; n(0.8)=25
   analytic (robust SD 2.61): subj-mean SD 8.920; power 16/24/32/48 = [np.float64(0.629), np.float64(0.792), np.float64(0.888), np.float64(0.97)]; n(0.8)=25
mean of 16-subject study-mean offset +0.202 ms, SE 0.130, z +1.55
r10 n=16: studies [63, 76, 157, 175]; pass with outlier [False, False, True, True]; pass with median error [True, True, True, True]
r20 n=16: studies [63, 76, 157, 175]; pass with outlier [False, False, True, True]; pass with median error [False, True, True, True]
=========================== short test summary info ============================
FAILED tests/test_row12_power_sim_seeds.py::test_variance_components_match_design
FAILED tests/test_row12_power_sim_seeds.py::test_no_session_offset_correlated_with_subject
2 failed, 5 passed in 3.22s
==> s1/pytest_de14849.log <==
101 passed, 7 xfailed in 78.64s (0:01:18)
exit 0

==> s1/pytest_reseed_A.log <==
101 passed, 7 xfailed in 75.50s (0:01:15)
exit 0

==> s1/pytest_reseed_B.log <==
101 passed, 7 xfailed in 74.63s (0:01:14)
exit 0
```
