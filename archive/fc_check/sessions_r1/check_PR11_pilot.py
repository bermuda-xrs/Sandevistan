"""FC PR #11: rerun of the session-3 pilot studies 100000-100011 with head 126e56d code vs the stored pilot.npz."""
import numpy as np
a = np.load('/workspace/claude_sessions/3_ml-ramp-onset/pilot.npz'); b = np.load('/workspace/fc_check/sessions_r1/src_PR11/rerun/pilot_head.npz')
print('keys stored', sorted(a.files), 'rerun', sorted(b.files))
for k in sorted(set(a.files) & set(b.files)):
    x, y = a[k], b[k]
    same = x.shape == y.shape and np.array_equal(x, y, equal_nan=True)
    md = np.nanmax(np.abs(x.astype(float) - y.astype(float))) if x.shape == y.shape else None
    print(f'{k}: shape {x.shape} vs {y.shape}; bit-identical {same}; max |diff| {md}')
