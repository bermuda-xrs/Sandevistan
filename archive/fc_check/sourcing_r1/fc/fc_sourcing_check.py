#!/usr/bin/env python3
"""Independent check script for Researchy's sourcing report (written before running calc.py).
Numbers typed here come from the sources as extracted in Sourcing_r1_verdict.md; computations are mine."""
import pint, math, subprocess, sys, os
from math import erf, sqrt
ureg = pint.UnitRegistry(); Q = ureg.Quantity
out=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); out.append(s)
def ncdf(x,m,s): return 0.5*(1+erf((x-m)/(s*sqrt(2))))

p("== A. unit conversions (pint) ==")
p("1 mmHg =", Q(1,'mmHg').to('kPa'))
p("1 N/cm2 =", Q(1,'N/cm**2').to('kPa'))
p("20 kPa =", round(Q(20,'kPa').to('mmHg').magnitude,2), "mmHg =", Q(20,'kPa').to('N/cm**2'))
for m in (10,20,30,50,60): p(f"{m} mmHg = {Q(m,'mmHg').to('kPa').magnitude:.3f} kPa")
p("20 kPa / (60 mmHg in kPa) =", round(20/Q(60,'mmHg').to('kPa').magnitude,2), "x the top Schiele pressure;  20 kPa / (30 mmHg) =", round(20/Q(30,'mmHg').to('kPa').magnitude,2),"x")
for k in (282.0,278.2,237.7): p(f"{k} kPa = {Q(k,'kPa').to('N/cm**2').magnitude:.2f} N/cm2 = {Q(k,'kPa').to('mmHg').magnitude:.0f} mmHg")
p("ISO/TS15066 forearm pressure 180 N/cm2 =", Q(180,'N/cm**2').to('kPa'), "; x2 =", Q(360,'N/cm**2').to('kPa'))
p("Behrens forearm 50 / 140 N/cm2 =", Q(50,'N/cm**2').to('kPa'), "/", Q(140,'N/cm**2').to('kPa'))

p("\n== B. lever arithmetic (DGUV forearm/lower-arm force 160 N, transient x2) ==")
p("lever m | 160 N -> N.m | 320 N -> N.m")
for L in (0.10,0.15,0.20,0.25):
    p(L, (Q(160,'N')*Q(L,'m')).to('N*m').magnitude, (Q(320,'N')*Q(L,'m')).to('N*m').magnitude)

p("\n== C. Kotte conversion check: N.m / 0.264 m ==")
for n,v in (("Askew M",71.1),("Askew F",33.0),("Andrews M",69.2),("Andrews F",40.6)): p(n,v,"N.m ->",round(v/0.264,1),"N")

p("\n== D. Woods ==")
p("231-213 =",231-213,"ms hardware delay;  0.55 ms/yr * (65-18) =",round(0.55*47,1),"ms across the age range")

p("\n== E. Kermavnar 2018 (priority a): where does a 20 kPa fault peak sit? ==")
F=20.0
rng={"discomfort 16-34 (abstract)":(16,34),"painful 20-27 (abstract)":(20,27),"healthy painful 20-42 (2018b abstract)":(20,42),
     "chronic-pain painful 10-18 (2018b)":(10,18),"unbearable <40 (abstract)":(0,40),"healthy unbearable 34-84 (2018b)":(34,84),
     "lower-limb PDT range 16.3-34.1 (thesis ch.3)":(16.3,34.1),"upper-limb PDT range 19.6-34.5 (thesis ch.3)":(19.6,34.5),
     "PTT range 42.7-98.8 (thesis ch.3)":(42.7,98.8)}
for k,(lo,hi) in rng.items():
    pos="inside" if lo<=F<=hi else ("below" if F<lo else "above")
    p(f"20 kPa vs {k}: {pos}; margin to low end {F-lo:+.1f} kPa, to high end {F-hi:+.1f} kPa")
p("rough normal-approx share of subjects with PDT < 20 kPa (illustration only; PDT is skewed):")
for lbl,m,s in (("upper-limb Lemming min-mean 19.6+-13.6",19.6,13.6),("upper-limb Lemming max-mean 34.5+-20.6",34.5,20.6),("lower-limb min-mean 16.3+-11.2",16.3,11.2),("lower-limb max-mean 34.1+-21.0",34.1,21.0)):
    p(f"  {lbl}: {100*ncdf(F,m,s):.0f}%")
p("Schiele preferred 20.1+-7.7 mmHg forearm cuff =", round(Q(20.1,'mmHg').to('kPa').magnitude,2),"+-",round(Q(7.7,'mmHg').to('kPa').magnitude,2),"kPa;  20 kPa is", round(20/Q(20.1,'mmHg').to('kPa').magnitude,1),"x preferred")
p("Kermavnar pain-onset 20-27 kPa vs Schiele optimum 1.3-4.0 kPa: ratio", round(20/4.0,1),"-", round(27/1.333,1))
p("Linnenberg exo pressures 3.2/4.4/6.5 kPa as fraction of 20 kPa:", [round(x/20,2) for x in (3.2,4.4,6.5)])

p("\n== F. Bessler '20x lower than ISO/TS 15066 point pressure' ==")
iso=Q(180,'N/cm**2').to('kPa').magnitude
p("ISO/TS15066 forearm 1800 kPa / 20 =",iso/20,"kPa  (vs Kermavnar 16-34 kPa): implied ratio 1800/34..1800/16 =",round(iso/34),"-",round(iso/16),"x")
p("PPT point-probe 238-282 kPa / 20 =",round(238/20,1),"-",round(282/20,1),"kPa (consistent with 16-34 kPa);  Kermavnar thesis: single-point ~20x CPA")
p("Behrens forearm pinching 500 kPa /20 =",500/20,"kPa")

p("\n== G. Nassour: 7.2 N.m is two arms (3.6 N.m each) vs per-elbow MVIC 80+-24 N.m ==")
p("7.2/80 =",round(7.2/80*100,1),"%  (as Researchy juxtaposes);  per elbow 3.6/80 =",round(3.6/80*100,1),"%")
p("Nassour: 5 kg hold, forearm 0.34 m:", round(5*9.81*0.34,1),"N.m for both arms; 7.2/16.7 =",round(7.2/16.7*100),"%")

p("\n== H. Behrens Table 7/8 forearm (mapping read from XML cells, not by position) ==")
p("T7 forearm m: pinching pressure(semi-sharp) L/B/U 34/52/80 ; pinching force(blunt) 85/99/116 ; impact pressure 121/135/151 ; impact force 147/168/190")
p("T8 forearm m: pinching 50 N/cm2, 100 N ; impact 140 N/cm2, 170 N.   ISO/TS15066 (DGUV) forearm: 180 N/cm2, 160 N")
p("DGUV/Behrens pressure ratio pinching:",round(180/50,1),"x ; impact:",round(180/140,1),"x ; force ratio pinching 160/100 =",1.6)

p("\n== I. Pires Table 21 ranges incl. the omitted outlier ==")
tq=[17.37,12,6,5,9,12,270,8,10,24,17,9,22,3.5]; wt=[7,4,3.2,1.8,2,2.65,72.4,4.2,1.5,.957,1.86,3.0,1.0]
p("torque min/max incl. Construction exo:",min(tq),max(tq),"; excl.:",min(tq),max([t for t in tq if t<100]))
p("Table 21 mass max incl. fixed Construction exo:",max(wt))

p("\n== J. SAE 2004 (Duma) ratio to Researchy context ==")
p("56 N.m / 0.264 m =",round(56/0.264),"N at forearm length; 93 N.m ->",round(93/0.264),"N")

p("\n== K. diff vs Researchy calc.py ==")
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,"r_calc.py")
if os.path.exists(src):
    r=subprocess.run([sys.executable,src],capture_output=True,text=True).stdout
    p(r.rstrip())
    p("-- items in my script NOT produced by calc.py: lever 0.25 m row (40/80 N.m), pint-based conversions, every Kermavnar/Bessler/Nassour/Behrens/Pires comparison.")
    p("-- calc.py prints hard-coded constants for Behrens/Rolke/Reezigt; it computes nothing from sources; contains a dummy 'Rojas?? n/a' row.")
open(os.path.join(here,"fc_sourcing_check_out.txt"),"w").write("\n".join(out))
