"""FC PR #11 text/number check (SYNTHETIC). Parses the head docs and PR body; recomputes group ranges, kill count
(one-sided 95% CP lower bound from the counts, scipy), and the diagnostic table against FC check_S3_diag_out.txt."""
import re, sys, json, numpy as np
from scipy import stats
H = '/workspace/fc_check/sessions_r1'
doc = open(f'{H}/src_PR11/repo/docs/ml-ramp-onset-results.md').read()
body = open(f'{H}/src_PR11/PR_BODY_live.md').read()
rows = []
for ln in doc[doc.index('### Primary table'):].splitlines():
    m = re.match(r'\| (smooth|exp) \| (\d+) \| (\d) \| ([+-]\d+\.\d+) ± [\d.]+ \|.*\| (\d+)/1000 = [\d.]+ \([^)]*\) \| (\d+)/1000 = ([\d.]+) \([^)]*\) \| ([\d.]+) \| (\*\*KILL\*\*|no) \|', ln)
    if m: rows.append(dict(shape=m[1], rise=int(m[2]), snr=int(m[3]), bias=float(m[4]), pw=int(m[5]), fp=int(m[6]), lb=float(m[8]), kill=m[9] != 'no'))
print('primary rows parsed:', len(rows))
bad = 0
for r in rows:
    lb = stats.beta.ppf(0.05, r['fp'], 1000 - r['fp'] + 1)      # one-sided 95% CP lower bound
    if abs(lb - r['lb']) > 5e-5 or (lb > 0.05) != r['kill']: bad += 1; print('  MISMATCH', r, lb)
print('CP LB recomputed and kill flags consistent:', bad == 0, '| kills', sum(r['kill'] for r in rows), 'of', len(rows))
def grp(sel):
    g = [r for r in rows if sel(r)]
    return dict(n=len(g), bias=(min(r['bias'] for r in g), max(r['bias'] for r in g)),
                fp=(min(r['fp'] for r in g) / 1000, max(r['fp'] for r in g) / 1000), kills=sum(r['kill'] for r in g),
                power_killed=[r['pw'] / 1000 for r in g if r['kill']])
print('exp all:', grp(lambda r: r['shape'] == 'exp'))
print('smooth 10:', grp(lambda r: r['shape'] == 'smooth' and r['rise'] == 10))
print('smooth 20-80:', grp(lambda r: r['shape'] == 'smooth' and r['rise'] > 10))
pk = [r['pw'] / 1000 for r in rows if r['kill']]; print('power in killed cells range', min(pk), max(pk))
w = max(rows, key=lambda r: r['fp']); print('worst cell', w)
lo, hi = stats.beta.ppf(0.025, w['fp'], 1000 - w['fp'] + 1), stats.beta.ppf(0.975, w['fp'] + 1, 1000 - w['fp'])
print(f'worst two-sided CP {lo:.3f}-{hi:.3f}')
# PR body table
for ln in body.splitlines():
    if ln.startswith('| Exp') or ln.startswith('| Smooth'): print('PR body:', ln)
# diagnostic table vs FC output
fc = {}
for ln in open(f'{H}/check_S3_diag_out.txt'):
    m = re.match(r'(lin|exp|smooth)\s+(\d+) SNR (\d) \| ([+-][\d.]+) ± ([\d.]+) \(n=\d+\) \| ([+-][\d.]+) ± ([\d.]+)', ln)
    if m: fc[(m[1], int(m[2]), int(m[3]))] = (m[4], m[5], m[6], m[7])
name = {'linear': 'lin', 'smoothstep': 'smooth', 'exponential': 'exp'}
ok = 0; n = 0
for ln in doc.splitlines():
    m = re.match(r'\s*\| (linear|smoothstep|exponential) (\d+) ms \| ([+-][\d.]+) ± ([\d.]+) / ([+-][\d.]+) ± ([\d.]+) \| ([+-][\d.]+) ± ([\d.]+) / ([+-][\d.]+) ± ([\d.]+) \|', ln)
    if not m: continue
    k = name[m[1]]; R = int(m[2])
    for snr, full, unf in ((3, (m[3], m[4]), (m[7], m[8])), (5, (m[5], m[6]), (m[9], m[10]))):
        n += 1; ok += fc[(k, R, snr)] == (*full, *unf)
print(f'docs diagnostic cells matching FC check_S3_diag_out.txt exactly: {ok}/{n}')
sh = [float(v[0]) - float(v[2]) for v in fc.values()]
print(f'pipeline minus unfiltered over {len(sh)} FC cells: all negative {all(s < 0 for s in sh)}, range {min(sh):.2f}..{max(sh):.2f}, median {np.median(sh):.3f}')
print('docs L158 old phrase present:', 'early reading comes from the burst shape' in doc)
chk = open(f'{H}/src_PR11/repo/scripts/ml_ramp_row12_checks.py').read()
print('checks docstring still says "should be read against it":', 'should be read against it' in chk)
print('"sign-in" in docs:', 'sign-in' in doc)
