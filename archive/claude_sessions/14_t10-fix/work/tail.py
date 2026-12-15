"""K_NOISE justification numbers: one-sided Gaussian tail at 5 SD, union bound over the 1200 samples after T0."""
from scipy.stats import norm
p = norm.sf(5.0); n = int((1.0 - 0.4) * 2000)
print(f"P(z > 5) = {p:.4g}; samples after T0 = {n}; union bound = {n * p:.4g}")
