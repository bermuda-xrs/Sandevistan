"""Compare FC rerun of the author's scripts (scratch copy) with the author's raw data and committed results."""
import numpy as np, glob, os, filecmp, json, subprocess
A = '/workspace/claude_sessions/5_causal-detectors/out'; R = '/workspace/fc_check/sessions_r1/src_S5/rerun'
C = '/workspace/fc_check/sessions_r1/src_S5/repo/research/causal_detectors/results'
def same_npz(a, b):
    za, zb = np.load(a), np.load(b)
    if set(za.files) != set(zb.files): return False, 'keys differ'
    bad = [k for k in za.files if not np.array_equal(za[k], zb[k], equal_nan=za[k].dtype.kind == 'f')]
    return not bad, bad[:5]
for sub in ('noise', 'trials', 'artefact'):
    for f in sorted(glob.glob(f'{R}/run/{sub}/*.npz')):
        g = f'{A}/{sub}/' + os.path.basename(f)
        print(sub, os.path.basename(f), 'identical arrays:', same_npz(f, g))
print('equiv.txt identical to committed:', filecmp.cmp(f'{R}/run/equiv.txt', f'{C}/equiv.txt', shallow=False))
for f in ('digest.md', 'tables.md', 'report.json'):
    print(f, 'byte-identical to committed:', filecmp.cmp(f'{R}/results/{f}', f'{C}/{f}', shallow=False))
print(subprocess.run(['diff', f'{R}/results/digest.md', f'{C}/digest.md'], capture_output=True, text=True).stdout[:3000])
