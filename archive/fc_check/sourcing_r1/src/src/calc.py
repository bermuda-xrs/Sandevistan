print("ISO/TS15066 (DGUV reproduction) lower arms/wrist: Fs=160 N quasi-static; FT multiplier 2 -> 320 N transient")
for L in (0.10,0.15,0.20):
    print(f"lever {L*1000:.0f} mm: 160 N -> {160*L:.1f} N·m ; 320 N -> {320*L:.1f} N·m")
print("pressure: 1 N/cm2 = 10 kPa  (1 N/1e-4 m2 = 10,000 Pa)")
for n,v in (("ISO/TS15066 forearm muscle quasi-static",180),("ISO/TS15066 forearm transient (x2)",360),("Behrens2022 pinching semi-sharp",50),("Behrens2022 impact semi-sharp",140),("Rojas?? n/a",0)):
    if v: print(f"{n}: {v} N/cm2 = {v*10} kPa")
print("mmHg->kPa x0.133322:", [(m, round(m*0.133322,2)) for m in (10,20,30,60)])
print("Rolke: 520 kPa muscle; PMC8679953 forearm 395-425 kPa -> N/cm2:", 395/10, 425/10)
print("20 kPa assumption = 2 N/cm2 =", 20*0.133322**-1, "mmHg")
