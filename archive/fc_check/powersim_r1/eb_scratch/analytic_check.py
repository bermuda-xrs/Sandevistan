"""SYNTHETIC: analytic cross-check (stats.SampleSize-style nct power), design SD 8/6/10, measured mean detector bias."""
import sys; sys.path.insert(0,"/workspace/sv-powersim/src")
from emg_onset_lead.stats import SampleSize
for rise,bias in ((10,-0.26),(20,-1.39)):
    eff=74.67-68.67+bias
    row=[f"{n}:{SampleSize.power(64,36+100/10,eff,.05,n,3):.3f}" for n in (16,24,32,48)]
    print(f"rise {rise} effect {eff:.2f} ms |",*row,"| req n(0.8) =",SampleSize.required_subjects(64,36+100/10,eff,.05,.8,3))
    row=[f"t{t}:{SampleSize.power(64,36+100/t,eff,.05,16,3):.3f}" for t in (10,20,30,1000)]
    print("   16 subjects, trials/session:",*row)
