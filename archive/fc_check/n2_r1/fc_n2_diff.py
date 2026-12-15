"""Post-hoc diff vs Innovator n2_calc.py (run AFTER fc_n2_check.py). Explains Innovator's ~6% low bias."""
import numpy as np
fs, tau, f = 10.0, 0.3, 0.3
al = 1/(1+tau*fs); w = 2*np.pi*f; z = np.exp(1j*w/fs)
Hd = al/(1-(1-al)/z); Hc = 1/(1+1j*w*tau)
r = Hd/Hc
print(f"discrete EMA |H|={abs(Hd):.4f} ang={np.degrees(np.angle(Hd)):.2f} deg; assumed continuous |H|={abs(Hc):.4f} ang={np.degrees(np.angle(Hc)):.2f} deg")
for k in [1.0, 0.6]:
    m = -k/(1+k)*np.real(r); kh = -m/(1+m)
    print(f"true kappa {k}: corrected slope {m:.4f} -> kappa_hat {kh:.4f} ({100*(kh/k-1):+.1f}%)  [Innovator medians 0.940 / 0.562 at 240 s depth .2]")
print("=> Innovator's 'reads ~6% low' is a filter-discretisation mismatch in the sim, not a physiological effect.")
print("Threshold sensitivity on Innovator's own bias: FA rises because median sits at 0.94 vs threshold 0.78; with unbiased estimator FC MC gives FA 0.003 (white noise).")
