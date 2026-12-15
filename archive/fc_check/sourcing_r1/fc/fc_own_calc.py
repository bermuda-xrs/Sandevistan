# Independent calc (written before running Researchy's calc.py)
import pint
ureg = pint.UnitRegistry()
Q = ureg.Quantity
out=[]
def p(*a): 
    s=" ".join(str(x) for x in a); print(s); out.append(s)
# unit conversions
p("1 mmHg in kPa:", Q(1,'mmHg').to('kPa'))
p("1 N/cm2 in kPa:", Q(1,'N/cm**2').to('kPa'))
p("20 kPa in mmHg:", Q(20,'kPa').to('mmHg'))
p("20 kPa in N/cm2:", Q(20,'kPa').to('N/cm**2'))
for m in (10,20,30,50,60):
    p(f"{m} mmHg = {Q(m,'mmHg').to('kPa'):.3f}  = {Q(m,'mmHg').to('N/cm**2'):.3f}")
p("1.3 kPa / 4.0 kPa / 2.7 kPa in mmHg:", [round(Q(x,'kPa').to('mmHg').magnitude,2) for x in (1.3,4.0,2.7)])
p("180 N/cm2 in kPa:", Q(180,'N/cm**2').to('kPa'), " x2 =", Q(360,'N/cm**2').to('kPa'))
p("180 N/cm2 in mmHg:", Q(180,'N/cm**2').to('mmHg'))
# pain thresholds -> mmHg & N/cm2
for k in (282.0,278.2,237.7):
    p(f"{k} kPa = {Q(k,'kPa').to('N/cm**2'):.2f} = {Q(k,'kPa').to('mmHg'):.0f}")
# lever table
p("lever | 160N->Nm | 320N->Nm")
for L in (0.10,0.15,0.20,0.25):
    t=(Q(160,'N')*Q(L,'m')).to('N*m'); T=(Q(320,'N')*Q(L,'m')).to('N*m')
    p(f"{L} m: {t:.1f}  {T:.1f}")
# Kotte conversion with 26.4 cm
p("Kotte: N·m -> N at 0.264 m")
for n,v in (("Askew M",71.1),("Askew F",33.0),("Andrews M",69.2),("Andrews F",40.6)):
    p(n, v, "N·m ->", round(v/0.264,1),"N")
# Woods: 231-213 = hardware delay; ageing 0.55 ms/yr over 18-65
p("231-213 =",231-213, "ms; 0.55 ms/yr x 47 yr =",round(0.55*47,1),"ms")
# Reaction-time budget sums for context
p("stretch reflex 22+-2 ; 62+-8 ms")
