"""Is FC mutant T2 (list seeding with +1 offsets) really collision-free? Own code. SYNTHETIC."""
import numpy as np
from numpy.random import SeedSequence
S = [0, 1, 2, 3, 7, 2**32 - 1, 2**32, 2**32 + 1, 2**40]
keys = {}
for seed in S:
    for s in range(16):
        keys.setdefault(tuple(SeedSequence([seed, s]).generate_state(4)), []).append((seed, "subj", s))
        for ss in range(3):
            keys.setdefault(tuple(SeedSequence([seed, s, ss + 1]).generate_state(4)), []).append((seed, "sess", s, ss))
            for t in range(10):
                keys.setdefault(tuple(SeedSequence([seed, s, ss + 1, t + 1]).generate_state(4)), []).append((seed, "trial", s, ss, t))
dup = [v for v in keys.values() if len(v) > 1]
print(f"T2 over STREAM_SEEDS: {len(dup)} colliding stream pairs; e.g. {dup[:3]}")
dup0 = [v for v in dup if all(x[0] < 2**32 for x in v)]
print(f"  pairs with both seeds < 2**32: {len(dup0)}")
