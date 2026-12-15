import math
need,cap=4.838,6.3052; c=(need+cap)/2; band=(cap-need)/2/c
print("center",c,"band",band)
for a in (0.0022,0.0024):
    th=a*20; up=(1+th)*1.03; dn=(1-th)*(1-0.03)
    print(f"a={a}: +{(up-1)*100:.2f}% -{(1-dn)*100:.2f}% peak={c*up:.4f} under cap {(cap-c*up)/cap*100:.2f}% min={c*dn:.4f} over need {(c*dn-need)/need*100:.2f}%")
    for te in (0.0556,):
        u2=up*(1+te); d2=dn*(1-te)
        print(f"   +eta: +{(u2-1)*100:.2f}% -{(1-d2)*100:.2f}% peak {c*u2:.4f} vs cap; min {c*d2:.4f} vs need; RSS {math.hypot((up-1),te)*100:.2f}%")
    t_hi=(1+band)/up-1; t_lo=1-(1-band)/dn
    print(f"   max eta tol: upper {t_hi*100:.2f}%  lower {t_lo*100:.2f}%")
eta=(0.95-0.85)/2/0.90; print("eta tol",eta)
