"""N3 r2 addendum: probe headroom vs lever k_lev (joint = arm/k_lev), Rev U reading. probe = d*tau_h, open loop."""
NEED, SLIP = 4.838, 5.148
for L1 in [4.727, 4.813]:
  for mult in [1, 2]:
    L = mult*L1
    for kd, a in [(0.58, 1.4), (0.58, 1.0)]:
      s = kd*a/(1+kd*a)
      for klev in [1.5862, 1.0, 0.4138]:
        base = s*L/klev
        for lim, nm in [(NEED, "4.838"), (SLIP, "5.148")]:
          dmax = (lim*klev - s*L)/((1-s)*L)
          print(f"L1 {L1} {mult}x k {kd} a {a} lever {klev}: assist-only joint {base:.3f}; max probe depth for {nm}: {dmax:.3f} (probe {max(dmax,0)*(1-s)*L:.3f} N*m arm)")
