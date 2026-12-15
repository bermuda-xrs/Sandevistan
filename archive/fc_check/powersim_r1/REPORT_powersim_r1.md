# FC gate — Engineer Bot synthetic row-12 power sim (powersim r1) — 2026-11-22 (KST)

**ALL DATA SYNTHETIC.** Under check: `/workspace/powersim-results.md` plus `/workspace/powersim/` (ps_study.py, raw/*.json, final_tables.py, analytic_check.py). System under test: Sandevistan main **504c035** (FC worktree `tree/`). EB ran on 67c4845. The only `src/` difference is a comment in detect.py (`git diff 67c4845 504c035 -- src`), so the detector and gate are identical.

## Method (what FC did)
1. **Own simulator** (`fc_sim.py`, numpy/scipy/pint), written from the stated design rather than copied from ps_study.py:
   - 16·k × 3 × 10 trials, subject/session/trial SD 8/6/10 ms, smoothstep EMG burst, SNR 15·U(0.7,1.3), min-jerk 60° / 0.5 s angle.
   - Seeds `[tag, rise, study, subj, sess(,trial)]` with tags 777/778/779/780. These are disjoint from EB's seeds.
   - The project's `Harness.run` is the system under test. FC wrote its own 10–90% rise estimator, with the fraction solved numerically (0.60840) and cutoffs 20/40/80 plus an extra 120 Hz.
2. **Gate** (`fc_gate.py`): the project's `LeadStats.summarize(planned=(n,3))`, plus an independent re-implementation of the pooled t-bound. The two were asserted equal on every scored study, with 0 mismatches.
3. **Run sizes (study counts):**
   - False pass at 68.67: 250 per rise.
   - Power 10/20 ms: 120 nested 48-subject studies, scored at 16, 20, …, 48 subjects.
   - Power 30/40/80 at 16 subjects: 120 per rise.
   - Sensitivity: SNR 5·U and a second seed set B, 100 studies each.
   - The planned 200–300/cell runs were cut to 120 for the power cells to finish on time. The false-pass cells (the kill question) kept 250.
4. **EB's own code:**
   - `ps_study.py` was re-run in a scratch copy on 504c035 for 48 studies (rise 10 and 80, seeds 1000–1023, true 68.67). It matched EB's raw output to the bit: max |Δ| 0, 0 pass mismatches (`eb_rerun_diff.txt`).
   - `final_tables.py` was re-run on EB's raw data and its output is byte-identical to EB's tables.
5. **Statistics** (`fc_stats_eb.py`, `fc_analyze.py`):
   - Clopper-Pearson 95% intervals, one-sided exact binomial test against 0.05 with Holm correction, and paired McNemar tests.
   - The 0.8 crossing comes from a probit-in-√n binomial maximum-likelihood fit. Its CI is a 1000–2000× bootstrap over studies, which keeps the nesting correlation.

## Root-cause finding: the generator does not have the stated variance
EB's `ps_study.py` is a copy of **FC's own** `fc4_study.py`. Both seed the subject offset with `default_rng([seed,i])` and the session with `default_rng([seed,i,j])`.
- numpy's SeedSequence drops trailing zeros, so `[seed,i,0] ≡ [seed,i]`. Session 0's offset is therefore exactly **0.75 × the subject offset** (corr 1.0000, ratio 0.7500; `variance_check.txt`).
- As a result, the SD of a subject-mean true lead is **10.57 ms** (expected 10.55) instead of the design **8.91 ms**. FC's generator gives 8.84.
- This one defect explains:
  - EB's "sim 0.72 vs analytic 0.79" gap. nct power at 10.55 ms is 0.666 / 0.508 at 16 subjects (`fc_analytic.py`).
  - The study-mean SD of ~2.6 ms in FC's earlier reports (design value: 2.23).
- **FC's own earlier row-12 baseline (0.65/0.47) carries the same defect.** FC owns this. Earlier FC row-12 power numbers need the same relabel.

## Verdict table
| # | Section | Claim | Status | Severity | Evidence (recomputed) | Correct value |
|---|---|---|---|---|---|---|
| 1 | Setup | Row 12 at 1.6x, gate 68.67 ms, 200 studies/cell, smoothstep | VERIFIED | minor | `assert short_burst_peak==1.6`; `required_ms`=68.67. Raw files have 200 per cell. The scratch re-run is bit-identical. Note: EB ran on 67c4845, not 504c035, but `src` differs only by a comment. | — |
| 2 | Generator | "Subject/session/trial SD 8/6/10 ms" (the design behind every number) | WRONG | **critical** | The seed collision makes session-0 offset = 0.75·subject offset. Realized subject-mean SD is 10.57 ms, not 8.91 (+18.6%; variance +40%). The same defect is in FC's fc4_study.py. | Independent offsets, e.g. no zero as the last seed element (decision and fix are EB's, not FC's) |
| 3 | Part 1 | Power at 16/32/48 subj: 0.72/0.92/0.98 (10 ms), 0.54/0.825/0.915 (20 ms) | WRONG for the stated design (reproduces only under the defect) | major | EB code reproduces exactly. FC design-correct, 120 studies each: 10 ms **0.800 / 0.983 / 1.000**; 20 ms **0.675 / 0.858 / 0.983**. With the defect emulated in FC's pool: 0.59/0.93/0.98 and 0.59/0.79/0.89, consistent with EB. Analytic at 8.91 ms: 0.79/0.97/0.997 and 0.63/0.89/0.97. | 10 ms ≈0.80/0.98/1.00; 20 ms ≈0.68/0.86/0.98 |
| 4 | Part 1 | Interpolated 0.8 crossing ≈21–23 subj (10 ms), ≈30–31 (20 ms) | WRONG (design) / MISLEADING (precision) | major | Design-correct probit-√n fit over 9 simulated points: **17.0 subj (95% 14.3–19.4) at 10 ms; 25.3 (21.5–29.1) at 20 ms**. Analytic: 17 / 25. On EB's own data, the 3-point probit fit with seed bootstrap gives 20.4 (17.2–23.3) and **31.4 (27.2–35.8)**. The stated ranges are just two point estimates (linear and probit, from 16 & 32 only) with no CI, and the 20 ms range sits below EB's own 3-point estimate. | ≈17 (14–19) and ≈25 (22–29) subjects under the stated design |
| 5 | Part 1 | 3-point interpolation is defensible; which form | VERIFIED with caveat | minor | Probit-in-√n fits EB's 3 points well (χ² p = 0.96 / 0.39). Linear-in-subjects overshoots because the curve is concave (22.4 vs 20.4). EB actually used only the 16 & 32 points. The CI, not the 3 points, is the problem. | Report the probit fit with a bootstrap CI |
| 6 | Baseline | FC's 16-subj 0.65/0.47 (40 studies) vs EB 0.72/0.54 (200) | VERIFIED (consistent) | minor | The 40 shared seeds (1000–1039) give an identical lower bound per study at all 5 rises (max Δ 0). EB's extra 160 seeds pass 0.738 / 0.556. Fisher p = 0.33 / 0.38, and FC's CP CIs (0.48–0.79 / 0.32–0.64) contain EB's values. The difference is Monte Carlo only. Both carry the #2 defect. | — |
| 7 | Part 2 | Corrected power 0.915/0.90/0.80/0.80/0.745 at 10/20/30/40/80 ms | VERIFIED under EB's generator; MISLEADING vs design | minor | Defect-emulated: 0.925/0.858/0.742/0.733/0.717. Design-correct: 0.975/0.925/0.842/0.875/0.783 (n = 120). The uncorrected values follow the #3 pattern. Moot if the correction is killed. | ≈0.98/0.93/0.84/0.88/0.78 (design) |
| 8 | Part 2 | Corrected false pass at 68.67: 0.19/0.145/0.085/0.08/0.06 | VERIFIED (numbers); 10 ms understated | minor | EB raw recount is exact. FC independent design-correct (n = 250): **0.264 (0.210–0.323) / 0.152 (0.110–0.203) / 0.120 (0.082–0.167) / 0.088 (0.056–0.130) / 0.036 (0.017–0.067)**. Defect-emulated at 10 ms: 0.204. The defect hides about 0.06 of the 10 ms inflation (wide SE dilutes the over-correction). Uncorrected: 0.044/0.012/0.004/0/0. | 10 ms ≈0.26 under design |
| 9 | Part 2 | "Correction inflates false passes above 0.05 at every rise" | MISLEADING | minor | EB n = 200, one-sided binomial: 10 ms p = 1.4e-12; 20 ms 3.0e-7; 30 ms 0.024; 40 ms 0.044; **80 ms 0.30**. Holm: 30/40 ms p = 0.07/0.09. FC's independent n = 250: 30 ms p = 1e-5, 40 ms 0.008, **80 ms 0.036 (p 0.88)**. Paired McNemar (EB): the correction only ever adds passes (30/27/17/16/12 vs 0), p ≤ 5e-4. | Inflated at 10–40 ms (established at 10/20, confirmed at 30/40 by FC's independent run); **not shown at 80 ms** |
| 10 | Part 2 | Rise estimate reads high: +17.8 ms (10), +12.4 ms (20), SD 16–21 ms | VERIFIED | — | FC's independent estimator: +17.8 ± 15.8, +12.4 ± 16.7, +8.9 ± 17.5, +6.5 ± 18.2, −0.9 ± 21.4. Noise-free analysis: the 40 Hz zero-phase low-pass alone adds +11.4 / +6.3 ms at 10/20 ms; noise adds the rest (`fc_rise_floor.txt`). Doc says 0.6084, code uses 0.608 (0.07%, negligible). | — |
| 11 | Part 2 | No cutoff (20/40/80 Hz) gives power ≥ 0.8 and false pass ≤ 0.05 at 10–20 ms | VERIFIED (robust) | — | Holds in FC's runs. FC's extra 120 Hz cutoff also fails: false pass pooled over seed sets A+B is 0.097 (0.068–0.133) at 10 ms and 0.080 (0.054–0.114) at 20 ms. Holds at SNR 5·U (40 Hz: 0.25 / 0.20) and on seed set B (0.22 / 0.16). | — |
| 12 | Part 1 | Analytic gap explained by "detector noise adds variance the design SD omits" | WRONG | major | Detector error (~2.9 ms/trial) adds only 2.9²/30 ≈ 0.28 ms² to a subject mean. The gap is the #2 seed defect: nct at 10.55 ms gives 0.666 / 0.508 at 16 subjects, matching the sim. | Cause = generator variance defect |
| 13 | Framing | Correction as a gate method | UNSAFE (direction) | major | The correction only moves leads up (anti-conservative). It turns 12–30 failing studies per 200 into passes, and none the other way. It is a back-dated, offline-lead estimate, so it says nothing about live `detect_lead_ms` delay. Its coefficients (−0.109, +0.51) were fitted on the same synthetic smoothstep and are unpropagated. | — |

## Overall: **FAIL**
Item #2 is a critical WRONG: the simulated design isn't the stated 8/6/10 design, and the same defect sits in FC's own earlier generator. Because of it, every Part 1 power number and the subject counts are wrong for the stated design (#3, #4, #12). The direction is conservative: power is understated and the required number of subjects is overstated by roughly 6–10.

The Part 2 kill evidence survives and is stronger under the correct design.

## Top 3 problems
1. **Seed-collision variance defect (critical, shared with FC's fc4_study.py).** Subject-mean SD is 10.55 ms, not 8.91. All of EB's synthetic power and subject-count numbers, and FC's earlier row-12 power baseline (0.65/0.47), are for a harder design than stated.
2. **The 0.8 crossing is wrong and has no stated uncertainty.**
   - Design-correct: ≈17 subjects (14–19) at 10 ms and ≈25 (22–29) at 20 ms.
   - On EB's own data, the real 95% range is about 17–23 and 27–36, not "21–23 / 30–31".
3. **"Inflates at every rise" overstates 80 ms**, which is p = 0.30 (EB) and 0.036 observed (FC). At 10 ms the defect understates the inflation (0.19 vs 0.26).

## Direct answer: do the false-pass data justify killing the correction?
**Yes, for this correction as specified (10–90% envelope estimator, fixed −0.109/+0.51) used as a row-12 gate method.**
- At the short rises the gate most needs, false pass is far above 0.05 and the 95% CIs exclude 0.05:
  - EB: 0.19 / 0.145, p ≤ 3e-7.
  - FC design-correct: 0.26 / 0.15.
- The excess is confirmed at 30/40 ms by FC's independent run (0.12 / 0.088).
- It doesn't flip with cutoff (20/40/80/120 Hz), SNR (5·U), seed set, or generator variance. Every cutoff that brings 10–20 ms false pass near 0.05 also loses the power gain at long rises (80 Hz: 0.64 at 80 ms; 120 Hz: 0.42).
- Because the correction only ever converts fails into passes, the excess false pass is the relevant (unsafe-direction) kill criterion.

What the data do *not* show:
- Excess false pass at 80 ms.
- That every rise-correction concept fails. The bias comes from the estimator (filter floor plus noise), and fixing it would be a redesign, which is not FC's call.

All of this concerns the offline back-dated lead only and does nothing about live `detect_lead_ms` delay.

## Unverified / limits
- Power cells use 120 studies, not 200 (CIs shown). The defect emulation (`EBVAR=1`) shifts session-0 trials post hoc and assumes the detector error is shift-invariant in distribution. Per trial, the error is not exactly shift-invariant because of 150 Hz IMU quantization (`shift_check.txt`: mean Δ −0.19 / +0.006 ms). The emulation is labeled approximate and is used only to explain the EB-vs-FC gap.
- Exponential and linear burst shapes were not run. Everything is synthetic and not validated on real EMG.

## Files
`/workspace/fc_check/powersim_r1/`:
- Scripts: `fc_sim.py`, `fc_gate.py`, `fc_analyze.py` (writes `fc_tables.md`), `fc_stats_eb.py` (writes `fc_stats_eb.txt`), `fc_analytic.py`, `fc_rise_floor.py`, `shift_check.py`.
- Check outputs: `variance_check.txt`, `eb_rerun_diff.txt`.
- Data: `raw/*.npz` (per-trial) and `scored/*.json`.
- `eb_scratch/` is the scratch copy of EB's scripts plus the re-run. `tree/` is the 504c035 worktree.

## Appendix: check script

### fc_sim.py
```python
"""FC independent synthetic row-12 trial simulator (SYNTHETIC ONLY). Written from the stated design,
not from Engineer Bot's ps_study.py. System under test: Sandevistan main 504c035 Harness.run (detectors).
Per trial it stores true lead, measured lead (harness), and an independent 10-90% envelope rise estimate.
Usage: python3 fc_sim.py <rise_ms> <n_subj> <n_studies> <seed_tag> <snr_scale> <out.npz> [shape] [nproc] [true_lead_ms=74.67]
Seeds: default_rng([seed_tag, rise_ms, study, subj, sess, trial]) -- disjoint from EB's [1000+k,i,j,k+1]."""
import sys, os, numpy as np, pint
from multiprocessing import Pool
from scipy import signal
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,"tree","src"))
from emg_onset_lead.sources import Trial
from emg_onset_lead.harness import Harness
from emg_onset_lead.detect import EmgParams
assert EmgParams().short_burst_peak == 1.6
u=pint.UnitRegistry()
FS_EMG=(2*u.kHz).to(u.Hz).magnitude; FS_IMU=(150*u.Hz).magnitude
T_LEN=(4*u.s).magnitude; BASE_LEAD=(74.67*u.ms).to(u.s).magnitude   # composition re-centres later
SD_SUBJ,SD_SESS,SD_TRIAL=8.0,6.0,10.0   # ms
NSESS,NTR=3,10
CUTS=(20,40,80,120)
# smoothstep 10-90% span as a fraction of full rise: solve 3r^2-2r^3 = 0.1 / 0.9
from scipy.optimize import brentq
ss=lambda r,y: 3*r*r-2*r**3-y
FRAC_SMOOTH=brentq(ss,0,1,args=(0.9,))-brentq(ss,0,1,args=(0.1,))
BP=signal.butter(2,[20,450],btype="bandpass",fs=FS_EMG,output="sos")
LP={c:signal.butter(2,c,btype="lowpass",fs=FS_EMG,output="sos") for c in CUTS}
def minjerk(x): x=np.clip(x,0,1); return x**3*(10-15*x+6*x*x)
def rise1090(emg, frac):
    rect=np.abs(signal.sosfiltfilt(BP,emg)); out=[]
    i0,i1=int(0.3*FS_EMG),int(1.3*FS_EMG); itop=emg.size-int(1.0*FS_EMG)
    for c in CUTS:
        e=signal.sosfiltfilt(LP[c],rect); b=np.median(e[i0:i1]); t=np.median(e[itop:])
        lo,hi=b+0.1*(t-b),b+0.9*(t-b); a=np.nonzero(e>=hi)[0]
        if t<=b or a.size==0: out.append(np.nan); continue
        j=a[0]; bl=np.nonzero(e[:j]<=lo)[0]
        out.append(np.nan if bl.size==0 else (j-bl[-1])/FS_EMG*1e3/frac)
    return out
def make_emg(rng, rise_s, ton, amp, shape):
    te=np.arange(int(T_LEN*FS_EMG))/FS_EMG
    if shape=="smooth":
        r=np.clip((te-ton)/rise_s,0,1); r=r*r*(3-2*r)
    elif shape=="exp":   # tau = rise/2.197 so 10-90% of exp = rise*1.0 (ln9=2.197); onset = start of exp
        tau=rise_s/np.log(9); r=np.where(te>=ton,1-np.exp(-(te-ton)/tau),0.0)
    return (1+(amp-1)*r)*rng.normal(0,1,te.size)
def job(a):
    rise_ms,nsub,study,tag,snr,shape,BASE=a
    rows=[]; trials=[]
    for i in range(nsub):
        so=np.random.default_rng([tag,int(rise_ms),study,i,99]).normal(0,SD_SUBJ)
        for j in range(NSESS):
            rs=np.random.default_rng([tag,int(rise_ms),study,i,j,99]); se=rs.normal(0,SD_SESS); g=rs.uniform(0.7,1.3)
            for k in range(NTR):
                rng=np.random.default_rng([tag,int(rise_ms),study,i,j,k])
                lead=BASE+so+se+rng.normal(0,SD_TRIAL); ton=rng.uniform(1.5,2.5); tm=ton+lead/1e3
                emg=make_emg(rng,rise_ms/1e3,ton,snr*g,shape)
                ti=np.arange(int(T_LEN*FS_IMU))/FS_IMU; ang=20+60*minjerk((ti-tm)/0.5)+rng.normal(0,0.3,ti.size)
                frac=FRAC_SMOOTH if shape=="smooth" else 0.8 if shape=="lin" else 1.0
                rows.append([i,j,k,lead,g]+rise1090(emg,frac))
                trials.append(Trial(f"S{i}",f"S{i}-D{j}",f"T{k}",FS_EMG,emg,FS_IMU,ang,{"true_lead_ms":lead}))
    res=Harness.run(trials)
    meas=np.array([r.lead_ms for r in res]); tl=np.array([r.true_lead_ms for r in res])
    R=np.array(rows,float); assert np.allclose(R[:,3],tl)
    return np.column_stack([np.full(len(R),study),R[:,:5],meas,R[:,5:]])
if __name__=="__main__":
    rise,nsub,ns,tag,snr,out=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
    shape=sys.argv[7] if len(sys.argv)>7 else "smooth"; npr=int(sys.argv[8]) if len(sys.argv)>8 else 8; base=float(sys.argv[9]) if len(sys.argv)>9 else 74.67
    with Pool(npr) as p: parts=p.map(job,[(rise,nsub,s,tag,snr,shape,base) for s in range(ns)],chunksize=1)
    A=np.vstack(parts)
    np.savez_compressed(out,data=A,cols=np.array(["study","subj","sess","trial","true","g","meas"]+[f"rest{c}" for c in CUTS]),
                        rise=rise,nsub=nsub,tag=tag,snr=snr,shape=shape,base=base,frac=FRAC_SMOOTH)
    print("done",out,A.shape,"FRAC_SMOOTH=%.5f"%FRAC_SMOOTH)
```

### fc_gate.py
```python
"""Score FC trial pools with the project's LeadStats.summarize gate (main 504c035), plus an independent
re-implementation of the pooled t-bound gate that must agree. Correction: lead_c = lead - (-0.109*rise_est + 0.51).
Usage: python3 fc_gate.py <in.npz> <nsub_list,comma> <out.json>"""
import sys, os, json, numpy as np
from multiprocessing import Pool
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,"tree","src"))
from emg_onset_lead.harness import TrialResult
from emg_onset_lead.stats import LeadStats
GATE=68.67; CUTS=(20,40,80,120)
def own_gate(subj,sess,lead,nsub):
    ok=np.isfinite(lead); miss=1-ok.mean()
    sm=[]
    for i in range(nsub):
        ses=[lead[(subj==i)&(sess==j)&ok] for j in range(3)]
        ses=[v.mean() for v in ses if v.size]; sm.append(np.mean(ses))
    sm=np.array(sm); lb=sm.mean()-stats.t.ppf(.95,nsub-1)*sm.std(ddof=1)/np.sqrt(nsub)
    return bool(lb>GATE and miss<=0.10), float(lb)
def score(args):
    A,nsubs=args; out={}
    for n in nsubs:
        B=A[A[:,1]<n]; subj,sess,tr,true,meas=B[:,1],B[:,2],B[:,3],B[:,4],B[:,6]
        var={"raw":meas}
        for ci,c in enumerate(CUTS):
            re=B[:,7+ci]; fill=np.nanmedian(re) if np.isfinite(re).any() else 0.0
            re=np.where(np.isfinite(re),re,fill); var[f"c{c}"]=meas-(-0.109*re+0.51)
        for k,lead in var.items():
            res=[TrialResult(f"S{int(a)}",f"S{int(a)}-D{int(b)}",f"T{int(t)}",0.,0.,float(l),float(l)-GATE,float(tl))
                 for a,b,t,l,tl in zip(subj,sess,tr,lead,true)]
            s=LeadStats.summarize(res,n_boot=1,planned=(n,3)); p=bool(s["pass"]); lb=s["pooled"]["lower_bound_ms"]
            po,lbo=own_gate(subj,sess,lead,n); assert p==po and abs(lb-lbo)<1e-9,(n,k,p,po,lb,lbo)
            out[f"{n}_{k}"]=dict(passed=p,lb=lb,err=float(np.nanmean(lead-true)),miss=float(np.isnan(lead).mean()))
        for ci,c in enumerate(CUTS):
            e=B[:,7+ci]-RISE; out[f"{n}_rerr{c}"]=dict(sum=float(np.nansum(e)),sumsq=float(np.nansum(e**2)),n=int(np.isfinite(e).sum()),nfail=int(np.isnan(e).sum()))
    return out
if __name__=="__main__":
    Z=np.load(sys.argv[1]); A=Z["data"]; RISE=float(Z["rise"]); nsubs=[int(x) for x in sys.argv[2].split(",")]
    if os.environ.get("EBVAR")=="1":
        # Emulate the EB / old-FC seed-scheme defect (SeedSequence drops trailing zeros, so session-0
        # offset = 0.75 x subject offset). Regenerate this pool's own so/se, then shift session-0 trials
        # by (0.75*so - se0); measured lead shifted by the same amount (detector error assumed shift-invariant
        # in distribution; see shift_check.txt). Approximate emulation, not a re-simulation.
        tag=int(Z["tag"]); r=int(RISE)
        for row in range(A.shape[0]):
            if A[row,2]!=0: continue
            st,i=int(A[row,0]),int(A[row,1])
            so=np.random.default_rng([tag,r,st,i,99]).normal(0,8); se0=np.random.default_rng([tag,r,st,i,0,99]).normal(0,6)
            d=0.75*so-se0; A[row,4]+=d; A[row,6]+=d
    studies=[A[A[:,0]==s] for s in np.unique(A[:,0])]
    with Pool(int(os.environ.get("NPROC","8"))) as p: res=p.map(score,[(S,nsubs) for S in studies],chunksize=4)
    json.dump(dict(file=sys.argv[1],rise=RISE,base=float(Z["base"]),snr=float(Z["snr"]),tag=int(Z["tag"]),studies=res),open(sys.argv[3],"w"))
    print("done",sys.argv[3],len(res))
```

### fc_analyze.py
```python
"""Build FC tables from scored/*.json (SYNTHETIC). CP CIs, one-sided binomial vs 0.05, Holm,
probit-in-sqrt(n) crossing with study-bootstrap CI, rise-estimate error, sensitivity."""
import json, os, glob, numpy as np
from scipy import stats, optimize
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def cp(k,n): return (0.0 if k==0 else stats.beta.ppf(.025,k,n-k+1), 1.0 if k==n else stats.beta.ppf(.975,k+1,n-k))
def f(k,n): lo,hi=cp(k,n); return f"{k}/{n} = {k/n:.3f} ({lo:.3f}–{hi:.3f})"
def ld(p): return json.load(open(p))["studies"] if os.path.exists(p) else None
def K(S,key): return sum(s[key]["passed"] for s in S), len(S)
def rerr(S,n,c):
    N=sum(s[f"{n}_rerr{c}"]["n"] for s in S); sm=sum(s[f"{n}_rerr{c}"]["sum"] for s in S); ss=sum(s[f"{n}_rerr{c}"]["sumsq"] for s in S)
    m=sm/N; return m,np.sqrt((ss-N*m*m)/(N-1)),sum(s[f"{n}_rerr{c}"]["nfail"] for s in S)
def merr(S,key): return np.mean([s[key]["err"] for s in S])
L=[]; p=L.append; CUTS=(20,40,80,120)
p("# FC tables (SYNTHETIC, design-correct generator, Sandevistan main 504c035 harness + LeadStats gate)\n")
# ---- Part 1
NS=(16,20,24,28,32,36,40,44,48)
def fitx(ns,ks,N):
    x=np.sqrt(np.array(ns,float))
    def nll(b):
        q=np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-12,1-1e-12); return -np.sum(ks*np.log(q)+(N-ks)*np.log(1-q))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-9,fatol=1e-11,maxiter=8000)).x
    return ((stats.norm.ppf(.8)-b[0])/b[1])**2, b
rng=np.random.default_rng(2026)
for tagname,prefix in (("design-correct",""),("EB seed-scheme variance emulated","ebvar_")):
    p(f"## Part 1 — pass rate vs subjects, true 74.67, gate 68.67 ({tagname})\n")
    p("| Rise | "+" | ".join(f"{n} subj" for n in NS)+" |"); p("|---|"+"---|"*len(NS))
    for rise in (10,20):
        S=ld(f"scored/{prefix}pw48_r{rise}.json")
        if S is None: p(f"| {rise} ms | (missing) |"); continue
        M=np.array([[s[f"{n}_raw"]["passed"] for n in NS] for s in S],float); N=len(S)
        p(f"| {rise} ms | "+" | ".join(f(int(k),N) for k in M.sum(0))+" |")
        x,b=fitx(NS,M.sum(0),N); x3,_=fitx((16,32,48),M[:,[0,4,8]].sum(0),N)
        bs=[fitx(NS,M[rng.integers(0,N,N)].sum(0),N)[0] for _ in range(1000)]
        bs3=[fitx((16,32,48),M[rng.integers(0,N,N)][:,[0,4,8]].sum(0),N)[0] for _ in range(1000)]
        pk=M.sum(0)/N; i=np.argmax(pk>=.8); lin=NS[i-1]+(NS[i]-NS[i-1])*(.8-pk[i-1])/(pk[i]-pk[i-1]) if i>0 else float('nan')
        L.insert(len(L),f"\n  - {rise} ms crossing of 0.8: probit-sqrt(n) on all 9 points = {x:.1f} subj (study-bootstrap 95% {np.percentile(bs,2.5):.1f}–{np.percentile(bs,97.5):.1f}); 3-point (16/32/48) fit = {x3:.1f} ({np.percentile(bs3,2.5):.1f}–{np.percentile(bs3,97.5):.1f}); linear between bracketing grid points = {lin:.1f}\n")
    p("")
# ---- Part 2
for title,pre,lab in (("Power at true 74.67 (row 12), 16x3x10","pw","Power"),("False pass at true 68.67, 16x3x10 (nominal 0.05)","fp","False pass")):
    for tagname,prefix in (("design-correct",""),("EB-variance emulated","ebvar_")):
        p(f"## {title} — {tagname}\n")
        p(f"| Rise | Uncorrected | err (ms) | "+" | ".join(f"Corrected {c} Hz" for c in CUTS)+" | corr. err 40 Hz (ms) | rise-est err 40 Hz mean±SD (ms) | one-sided binom p(>0.05), uncorr / 40 Hz |")
        p("|---|---|---|"+"---|"*len(CUTS)+"---|---|---|")
        for rise in (10,20,30,40,80):
            fn=f"scored/{prefix}pw48_r{rise}.json" if (pre=="pw" and rise in (10,20)) else f"scored/{prefix}{pre}{'16' if pre=='pw' else ''}_r{rise}.json"
            S=ld(fn)
            if S is None: p(f"| {rise} ms | (missing {fn}) |"); continue
            k,N=K(S,"16_raw"); cells=[f(*K(S,f"16_c{c}")) for c in CUTS]; m,sd,nf=rerr(S,16,40)
            k40,_=K(S,"16_c40")
            pv=f"{stats.binomtest(k,N,.05,alternative='greater').pvalue:.2g} / {stats.binomtest(k40,N,.05,alternative='greater').pvalue:.2g}" if pre=="fp" else "—"
            p(f"| {rise} ms | {f(k,N)} | {merr(S,'16_raw'):+.2f} | "+" | ".join(cells)+f" | {merr(S,'16_c40'):+.2f} | {m:+.1f} ± {sd:.1f} (fail {nf}) | {pv} |")
        p("")
# rise-estimate error all cutoffs
p("## Rise-estimate error (est − true), pooled over all trials of the FP pool, mean ± SD (ms)\n")
p("| Rise | "+" | ".join(f"{c} Hz" for c in CUTS)+" |"); p("|---|"+"---|"*len(CUTS))
for rise in (10,20,30,40,80):
    S=ld(f"scored/fp_r{rise}.json")
    if S: p(f"| {rise} ms | "+" | ".join("%+.1f ± %.1f"%rerr(S,16,c)[:2] for c in CUTS)+" |")
p("")
# sensitivity
p("## Sensitivity (false pass at 68.67, 16x3x10, design-correct)\n")
p("| Run | Rise | Uncorrected | "+" | ".join(f"Corr {c} Hz" for c in CUTS)+" | rise-est err 40 Hz |"); p("|---|---|---|"+"---|"*len(CUTS)+"---|")
for lab,pre in (("SNR 5·U(0.7,1.3)","fp_snr5"),("seed set B (tag 780)","fp_seedB")):
    for rise in (10,20):
        S=ld(f"scored/{pre}_r{rise}.json")
        if S: p(f"| {lab} | {rise} ms | {f(*K(S,'16_raw'))} | "+" | ".join(f(*K(S,f'16_c{c}')) for c in CUTS)+" | %+.1f ± %.1f |"%rerr(S,16,40)[:2])
# pooled FP over seeds A+B at 10/20
p("")
for rise in (10,20):
    A=ld(f"scored/fp_r{rise}.json"); B=ld(f"scored/fp_seedB_r{rise}.json")
    if A and B:
        S=A+B; p(f"- Pooled seed sets A+B, {rise} ms: uncorrected {f(*K(S,'16_raw'))}; corrected 40 Hz {f(*K(S,'16_c40'))}; 80 Hz {f(*K(S,'16_c80'))}; 120 Hz {f(*K(S,'16_c120'))}")
open("fc_tables.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
```

### fc_stats_eb.py
```python
"""FC stats on Engineer Bot's raw outputs (no simulation): CP CIs, one-sided binomial vs 0.05,
paired McNemar corrected vs uncorrected, interpolation of the 0.8 crossing with seed bootstrap."""
import json, numpy as np
from scipy import stats, optimize
RAW="/workspace/fc_check/powersim_r1/eb_scratch/raw"
def cp(k,n,a=.05): return (0.0 if k==0 else stats.beta.ppf(a/2,k,n-k+1), 1.0 if k==n else stats.beta.ppf(1-a/2,k+1,n-k))
def binom_gt(k,n,p0=.05): return stats.binomtest(k,n,p0,alternative="greater").pvalue
D={L:json.load(open(f"{RAW}/p2_L{L}.json")) for L in ("74.67","68.67")}
print("== EB false pass @68.67 (n=200), one-sided binomial H1: rate>0.05; Holm over 5 rises (corrected, 40 Hz)")
ps=[]
for rise in (10,20,30,40,80):
    rs=[r for r in D["68.67"] if r["rise"]==rise]; n=len(rs)
    for key in ("raw","c20","c40","c80"):
        k=sum(r[key]["passed"] for r in rs); lo,hi=cp(k,n); p=binom_gt(k,n)
        if key=="c40": ps.append((rise,p))
        print(f"rise {rise:2d} {key:4s} {k:3d}/{n} = {k/n:.3f}  CP95 [{lo:.3f},{hi:.3f}]  p(>0.05) = {p:.2e}")
    a=np.array([r["raw"]["passed"] for r in rs]); b=np.array([r["c40"]["passed"] for r in rs])
    n01=int((~a&b).sum()); n10=int((a&~b).sum())
    print(f"          paired: corr-only passes {n01}, uncorr-only {n10}, exact McNemar p = {stats.binomtest(n01,n01+n10,.5).pvalue if n01+n10 else 1:.2e}")
ps.sort(key=lambda x:x[1]); m=len(ps)
print("Holm (c40):",[(r,round(min(1,p*(m-i)),4)) for i,(r,p) in enumerate(ps)])
# interpolation
print("\n== 0.8 crossing (EB data)")
P1={n:json.load(open(f"{RAW}/p1_n{n}.json")) for n in (16,32,48)}
def fit_probit(ns,ks,N):
    x=np.sqrt(ns)
    def nll(b):
        p=np.clip(stats.norm.cdf(b[0]+b[1]*x),1e-9,1-1e-9); return -np.sum(ks*np.log(p)+(N-ks)*np.log(1-p))
    b=optimize.minimize(nll,[-3,1],method="Nelder-Mead",options=dict(xatol=1e-8,fatol=1e-10,maxiter=5000)).x
    return b,((stats.norm.ppf(.8)-b[0])/b[1])**2
rng=np.random.default_rng(12345)
for rise in (10,20):
    tabs={n:{r["seed"]:r["raw"]["passed"] for r in P1[n] if r["rise"]==rise} for n in P1}
    seeds=sorted(tabs[16]); M=np.array([[tabs[n][s] for n in (16,32,48)] for s in seeds],float); N=len(seeds)
    ks=M.sum(0); ns=np.array([16,32,48.])
    b,x3=fit_probit(ns,ks,N); b2,x2=fit_probit(ns[:2],ks[:2],N)
    p=ks/N; lin=16+16*(.8-p[0])/(p[1]-p[0])
    # nonparametric bootstrap over seeds (keeps the nesting correlation)
    bs3=[];bslin=[]
    for _ in range(2000):
        idx=rng.integers(0,N,N); kk=M[idx].sum(0); pp=kk/N
        bs3.append(fit_probit(ns,kk,N)[1])
        bslin.append(16+16*(.8-pp[0])/(pp[1]-pp[0]) if pp[1]>pp[0] else np.nan)
    q=lambda v:np.nanpercentile(v,[2.5,97.5])
    print(f"rise {rise}: k={ks.astype(int)}  probit-sqrt 3pt fit: pred {np.round(stats.norm.cdf(b[0]+b[1]*np.sqrt(ns)),3)}, crossing {x3:.1f} subj, 95% seed-bootstrap [{q(bs3)[0]:.1f},{q(bs3)[1]:.1f}]")
    print(f"         2pt probit-sqrt {x2:.1f}; 2pt linear {lin:.1f} subj, bootstrap 95% [{q(bslin)[0]:.1f},{q(bslin)[1]:.1f}]")
    # 3pt goodness of fit
    pred=stats.norm.cdf(b[0]+b[1]*np.sqrt(ns)); chi=np.sum((ks-N*pred)**2/(N*pred*(1-pred)))
    print(f"         3pt probit chi2 (1 df) = {chi:.2f}, p = {stats.chi2.sf(chi,1):.3f}")
# FC 16-subject baseline vs EB
print("\n== FC 40-study baseline vs EB 200")
for rise,kf in ((10,26),(20,19)):
    rs=[r for r in D["74.67"] if r["rise"]==rise]; k=sum(r["raw"]["passed"] for r in rs)
    k_ext=sum(r["raw"]["passed"] for r in rs if r["seed"]>=1040)
    print(f"rise {rise}: FC {kf}/40={kf/40:.3f} CP{np.round(cp(kf,40),3)}; EB {k}/200={k/200:.3f} CP{np.round(cp(k,200),3)}; EB seeds 1040-1199 only: {k_ext}/160={k_ext/160:.3f}; Fisher p(FC 40 vs EB new 160)={stats.fisher_exact([[kf,40-kf],[k_ext,160-k_ext]])[1]:.3f}")
```

### fc_analytic.py
```python
"""Analytic nct power (one-sided t on subject means) under the design SD (8.91 ms) vs the SD the
EB/old-FC seed scheme actually generates (10.55 ms). Effect = 74.67-68.67 + mean detector bias."""
import numpy as np; from scipy import stats
def pw(eff,sd,n): df=n-1; return stats.nct.sf(stats.t.ppf(.95,df),df,eff/(sd/np.sqrt(n)))
det=2.9**2/30   # per-trial detector error SD ~2.9 ms (FC r3b err_sd), averaged over 30 trials
for lab,sd0 in (("design 8.91",np.sqrt(64+12+100/30)),("EB-scheme 10.55",np.sqrt(1.25**2*64+8+100/30))):
    sd=np.sqrt(sd0**2+det)
    for rise,b in ((10,-0.26),(20,-1.39)):
        e=6+b; ps=[pw(e,sd,n) for n in (16,24,32,48)]; need=next(n for n in range(2,200) if pw(e,sd,n)>=.8)
        print(f"{lab:16s} rise {rise}: power n16/24/32/48 = "+"/".join(f"{p:.3f}" for p in ps)+f"; n for 0.8 = {need}")
```

### fc_rise_floor.py
```python
"""Noise-free explanation of the rise-estimate bias: 10-90% of LP-filtered (zero-phase) amplitude profile."""
import numpy as np; from scipy import signal
FE=2000.; F=0.6084
for c in (20,40,80,120):
    lp=signal.butter(2,c,btype="lowpass",fs=FE,output="sos"); row=[]
    for R in (10,20,30,40,80):
        t=np.arange(8000)/FE; r=np.clip((t-2)/(R/1e3),0,1); a=1+14*r*r*(3-2*r)
        e=signal.sosfiltfilt(lp,a); b,tp=e[600:2600].mean(),e[-2000:].mean()
        i90=np.argmax(e>=b+.9*(tp-b)); i10=np.nonzero(e[:i90]<=b+.1*(tp-b))[0][-1]
        row.append(f"R{R}: est {(i90-i10)/FE*1e3/F:5.1f} (err {(i90-i10)/FE*1e3/F-R:+5.1f})")
    print(f"LP {c:3d} Hz |"," | ".join(row))
```

### Key outputs
```
FC generator: SD of subject-mean TRUE lead = 8.84 ms (design sqrt(64+36/3+100/30) = 8.91); n=4000
EB/fc4_study seed scheme: corr(subject offset, session-0 offset) = 1.0000, ratio se0/so = 0.7500
EB/fc4_study seed scheme: SD of subject-mean true lead = 10.57 ms (implied sqrt(1.25^2*64+2*36/9+100/30) = 10.55)
SeedSequence([s,i]) == SeedSequence([s,i,0]): True
EB ps_study.py re-run in scratch on tree 504c035 vs EB raw p2_L68.67.json: 48 studies (rise 10 & 80, seeds 1000-1023), max |diff| in lb / rise-err = 0, pass mismatches = 0
design 8.91      rise 10: power n16/24/32/48 = 0.791/0.921/0.972/0.997; n for 0.8 = 17
design 8.91      rise 20: power n16/24/32/48 = 0.628/0.791/0.887/0.970; n for 0.8 = 25
EB-scheme 10.55  rise 10: power n16/24/32/48 = 0.666/0.826/0.913/0.981; n for 0.8 = 23
EB-scheme 10.55  rise 20: power n16/24/32/48 = 0.508/0.666/0.779/0.909; n for 0.8 = 34
LP  20 Hz | R10: est  37.8 (err +27.8) | R20: est  41.1 (err +21.1) | R30: est  46.0 (err +16.0) | R40: est  51.0 (err +11.0) | R80: est  83.8 (err  +3.8)
LP  40 Hz | R10: est  21.4 (err +11.4) | R20: est  26.3 (err  +6.3) | R30: est  32.9 (err  +2.9) | R40: est  42.7 (err  +2.7) | R80: est  80.5 (err  +0.5)
LP  80 Hz | R10: est  13.1 (err  +3.1) | R20: est  21.4 (err  +1.4) | R30: est  31.2 (err  +1.2) | R40: est  41.1 (err  +1.1) | R80: est  80.5 (err  +0.5)
LP 120 Hz | R10: est  11.5 (err  +1.5) | R20: est  21.4 (err  +1.4) | R30: est  31.2 (err  +1.2) | R40: est  41.1 (err  +1.1) | R80: est  80.5 (err  +0.5)
rise 10: max|err diff| = 5.883 ms, frac exactly equal(<1e-9) 0.000, mean diff -0.1920, nan mismatch 0
rise 80: max|err diff| = 5.863 ms, frac exactly equal(<1e-9) 0.000, mean diff +0.0063, nan mismatch 0
```
