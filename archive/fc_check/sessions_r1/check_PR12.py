"""FC PR #12 check (SYNTHETIC). (1) Regenerate tables.md and digest.md from the committed report.json with the head
run_sim.py text functions and compare to the committed files. (2) Pull the PR-body numbers out of tables.md/digest.md."""
import sys, json, re, difflib, tempfile, os
R = '/workspace/fc_check/sessions_r1/src_PR12/repo'
sys.path[:0] = [f'{R}/src', f'{R}/research/causal_detectors']
import run_sim as RS
res = f'{R}/research/causal_detectors/results'
rep = json.load(open(f'{res}/report.json'))
td = tempfile.mkdtemp()
RS.tables(rep, __import__('pathlib').Path(td) / 'tables.md'); RS.digest(rep, __import__('pathlib').Path(td) / 'digest.md')
for f in ('tables.md', 'digest.md'):
    a, b = open(f'{res}/{f}').read(), open(f'{td}/{f}').read()
    print(f'{f}: regenerated from report.json == committed: {a == b}')
    if a != b: print(''.join(list(difflib.unified_diff(a.splitlines(1), b.splitlines(1)))[:40]))
dg = open(f'{res}/digest.md').read()
print('--- digest.md (first 60 lines) ---'); print('\n'.join(dg.splitlines()[:60]))
print('--- equiv.txt ---'); print(open(f'{res}/equiv.txt').read())
print('prod_trigger white per_min', rep['prod_trigger']['val']['per_min'] if 'val' in rep['prod_trigger'] else rep['prod_trigger'])
print('prod_artefact', rep.get('prod_artefact'))
print('report.json top keys', list(rep)[:30])

# ---- PR-body numbers, parsed from digest.md (no hand arithmetic)
def block(name):
    s = dg[dg.index(f'## target `{name}`'):]; s = s[:s.index('\n## ', 5)] if '\n## ' in s[5:] else s
    rows = {}
    for ln in s.splitlines():
        c = [x.strip() for x in ln.strip('|').split('|')]
        if len(c) == 14 and c[0] not in ('detector',) and not c[0].startswith('---'): rows[c[0]] = c
    return rows
T = block('trigger'); C = block('commit')
num = lambda x: float(x.split()[0])
gain = {k: [float(g) - 100.0 for g in v[4].split(' / ')] for k, v in T.items()}
lat = {k: [num(v[i]) for i in (1, 2, 3)] for k, v in T.items()}
FAST = ['cusum_r2', 'cusum_r3', 'glr_w50', 'glr_w100', 'bocpd', 'rms25', 'rms50']
SLOW = ['env8_h10', 'env20_h10', 'env40_h5', 'tkeo20_h10', 'tkeo40_h5']
f = lambda L: (min(L), max(L))
print('PR body "36-40 ms earlier" fast-family saving vs hold:', f([g for k in FAST for g in gain[k]]))
print('PR body "12.6-32.6 ms after onset":', f([x for k in FAST for x in lat[k]]))
print('PR body "17-33 ms" shorter envelopes + TKEO:', f([g for k in SLOW for g in gain[k]]))
print('production trigger latency SNR3/5/15:', lat['env8_h30'], 'gain', T['env8_h30'][4])
fl20 = {k: float(v[10]) for k, v in T.items()}
print('+20% floor FA/min:', {k: fl20[k] for k in ['cusum_r2', 'glr_w50', 'glr_w100', 'rms25', 'rms50']},
      'range', f([fl20[k] for k in ['cusum_r2', 'glr_w50', 'glr_w100', 'rms25', 'rms50']]),
      'prod', fl20['env8_h30'], 'bocpd', fl20['bocpd'], 'cusum_r3', fl20['cusum_r3'])
art = {k: int(v[11].split('/')[0]) for k, v in T.items()}
print('artefact x5: prod', art['env8_h30'], 'fast family range', f([art[k] for k in FAST]))
miss = [k for k, v in C.items() if 'target outside CI' in v[7]]
print(f'commit target: {len(miss)} of {len(C)} with target outside held-out CI: {miss}')
