"""FC PR #15 round 2/3: full rerun of check_PR10_r2.py at PR #15 head 8210348 (main = 0700330) + section I (FC low IMU-rate recompute). SYNTHETIC.
Parts:
 A. Independent rate-shift recompute (FC pairing/stats from check_PR10_rates.py) at head 8210348.
 B. Independent low-rate CLI recompute (subprocess CLI, FC parses trials.csv / summary.json itself).
 C. Independent recompute of the test-suite draws (seeds 0-1) behind the test-file comment.
 D. Author's scripts/dataset_rates_check.py from a FRESH clone (no PYTHONPATH), procs 1 and 2; diff vs A-C.
 E. README / PR body / test-comment numbers vs D output, string-exact after the README's own rounding.
 F. CLI boundary tests for --fs-imu and --fs-emg; boundaries derived with pint + Fraction.
 G. Defaults: main afafe8b vs head CLI trials.csv bytes in 4 configs; explicit 2000/150 == default.
 H. Python-API path for too-low rates (README: "raises a ValueError").
"""
import subprocess, sys, os, json, csv, hashlib, re, shutil, tempfile
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
from scipy import stats
import pint

H = '/workspace/fc_check/sessions_r1'
S = f'{H}/src_PR15_r2'
HEAD = f'{S}/wt_head'; MAIN = f'{S}/wt_main'
OUT = f'{S}/out10'; os.makedirs(OUT, exist_ok=True)
PY = sys.executable
RATES = [(2000., 150.), (1000., 125.), (2048., 125.), (2000., 125.), (1000., 150.)]
SRCS = ('SyntheticSource', 'MinJerkSource')
CODE = r'''
import sys, json, numpy as np
from emg_onset_lead import Harness, SyntheticSource, MinJerkSource
cls = {"SyntheticSource": SyntheticSource, "MinJerkSource": MinJerkSource}[sys.argv[1]]
fe, fi = float(sys.argv[2]), float(sys.argv[3]); seeds = range(int(sys.argv[4]), int(sys.argv[5]))
x = [[(r.lead_ms - r.true_lead_ms) if r.lead_ms is not None else float("nan") for r in
      Harness.run(cls(n_subjects=4, n_sessions=3, n_trials=6, seed=s, fs_emg=fe, fs_imu=fi))] for s in seeds]
print(json.dumps(np.asarray(x, float).tolist()))
'''
def job(a):
    c, fe, fi, s0, s1 = a
    r = subprocess.run([PY, '-c', CODE, c, str(fe), str(fi), str(s0), str(s1)],
                       env={**os.environ, 'PYTHONPATH': f'{HEAD}/src', 'OMP_NUM_THREADS': '1'}, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    return a, np.array(json.loads(r.stdout), float)

def cli(tree, args, out):
    shutil.rmtree(out, ignore_errors=True)
    return subprocess.run([PY, '-m', 'emg_onset_lead', 'run', '--synthetic', *args, '--out', out],
                          env={**os.environ, 'PYTHONPATH': f'{tree}/src'}, capture_output=True, text=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]

if __name__ == '__main__':
    R = {}
    jobs = [(c, fe, fi, 100, 116) for c in SRCS for fe, fi in RATES] + \
           [(c, fe, fi, 0, 2) for c in SRCS for fe, fi in RATES[:3]]
    with Pool(8) as p: res = dict(p.map(job, jobs))
    # ---- A
    print('== A. FC paired rate check at head 8210348 (seeds 100-115, 4x3x6)')
    shifts, ratios, cis0, miss = [], [], [], []
    A = {}
    for c in SRCS:
        b = res[(c, 2000., 150., 100, 116)]
        for fe, fi in RATES[1:]:
            x = res[(c, fe, fi, 100, 116)]; d = np.nanmean(x - b, axis=1)
            tt = stats.t.ppf(.975, d.size - 1); se = d.std(ddof=1) / np.sqrt(d.size); m = d.mean()
            sd_b, sd_x = np.nanstd(b, ddof=1), np.nanstd(x, ddof=1)
            shifts.append(abs(m)); ratios.append(sd_x / sd_b); cis0.append(m - tt * se <= 0 <= m + tt * se)
            miss += [int(np.isnan(b).sum()), int(np.isnan(x).sum())]
            row = (f'| {c} | {fe:g}/{fi:g} | {np.nanmean(b):+.2f} -> {np.nanmean(x):+.2f} | {m:+.2f} ({m - tt*se:+.2f}..{m + tt*se:+.2f}) | '
                   f'{sd_b:.2f} -> {sd_x:.2f} | {sd_x/sd_b:.3f} | {np.isnan(b).sum()} / {np.isnan(x).sum()} of {b.size} |')
            A[(c, fe, fi)] = row; print(row)
    A_sum = (f'Max |shift| {max(shifts):.3f} ms; every 95% CI contains 0: {all(cis0)}; per-trial SD change '
             f'{100*(min(ratios)-1):+.1f}% to {100*(max(ratios)-1):+.1f}%; misses per cell {min(miss)}-{max(miss)} of {16*72}.')
    print(A_sum)
    R['A'] = dict(max_shift=max(shifts), sd_lo=100*(min(ratios)-1), sd_hi=100*(max(ratios)-1), cis0=all(cis0), miss=[min(miss), max(miss)])
    # cross-check vs round-1 main+#10 numbers (round-1 out file)
    r1 = open(f'{H}/check_PR10_rates_out.txt').read().split('== main+#10')[1]
    r1nums = re.findall(r'shift ([+-]\d+\.\d+) \(([+-]\d+\.\d+)\.\.([+-]\d+\.\d+)\); SD (\d+\.\d+) -> (\d+\.\d+)', r1)
    mine = [re.findall(r'\| ([+-]\d+\.\d+) \(([+-]\d+\.\d+)\.\.([+-]\d+\.\d+)\) \| (\d+\.\d+) -> (\d+\.\d+)', A[k])[0] for k in A]
    print('A vs round-1 main+#10 (all 8 rows, shift/CI/SD strings identical):', r1nums == mine)
    # ---- C
    print('== C. FC recompute of test-suite draws (seeds 0-1, 4x3x6)')
    C = {}
    for c in SRCS:
        for fe, fi in RATES[:3]:
            e = res[(c, fe, fi, 0, 2)].ravel(); ok = e[np.isfinite(e)]
            C[(c, fe, fi)] = f'| {c} | {fe:g}/{fi:g} | {ok.mean():+.2f} | {ok.std(ddof=1):.2f} | {e.size-ok.size} / {e.size} |'
            print(C[(c, fe, fi)])
    # test asserts per (cls, seed?) -- check how the test computes err: per seed or pooled?
    # ---- B
    print('== B. FC low-rate CLI recompute at head (2x1x3, seed 0)')
    B = {}
    for fe in (2000., 100., 50., 45.):
        o = f'{OUT}/B_{fe:g}'; r = cli(HEAD, ['--subjects', '2', '--sessions', '1', '--trials', '3', '--fs-emg', f'{fe:g}'], o)
        rows = list(csv.DictReader(open(f'{o}/trials.csv')))
        lead = np.array([float(x['lead_ms']) for x in rows]); true = np.array([float(x['true_lead_ms']) for x in rows])
        subj = {}
        for x, l in zip(rows, lead):
            if np.isfinite(l): subj.setdefault(x['subject_id'], []).append(l)
        mos = np.mean([np.mean(v) for v in subj.values()])
        pooled = json.load(open(f'{o}/summary.json'))['pooled']
        B[fe] = dict(rc=r.returncode, mean_subj=mos, mean_trials=np.nanmean(lead), true=true.mean(), miss=int(np.isnan(lead).sum()),
                     n=len(rows), summ=pooled.get('mean_lead_ms'), summ_miss=pooled.get('n_missed'))
        print(f' fs_emg {fe:g}: rc {r.returncode}; mean of subject means {mos:.2f}; mean of trials {np.nanmean(lead):.2f}; '
              f'summary pooled {pooled.get("mean_lead_ms"):.2f}; true mean {true.mean():.2f}; missed {np.isnan(lead).sum()}/{len(rows)}')
    R['B'] = {str(k): {kk: (float(vv) if isinstance(vv, (float, np.floating)) else vv) for kk, vv in v.items()} for k, v in B.items()}
    # ---- D
    print('== D. Author script from a fresh clone, no PYTHONPATH')
    tmp = tempfile.mkdtemp(prefix='pr10clean_')
    subprocess.run(['git', 'clone', '-q', f'{S}/repo', f'{tmp}/c'], check=True)
    subprocess.run(['git', '-C', f'{tmp}/c', 'checkout', '-q', '82103483384e53a8fbc9af99a4e0659a7b8359a5'], check=True)
    st = subprocess.run(['git', '-C', f'{tmp}/c', 'status', '--porcelain', '--ignored'], capture_output=True, text=True).stdout
    print(' fresh clone clean before run:', st.strip() == '')
    env = {k: v for k, v in os.environ.items() if k != 'PYTHONPATH'}
    outs = {}
    for procs in ('1', '2'):
        r = subprocess.run([PY, 'scripts/dataset_rates_check.py', '--procs', procs, '--out', f'{OUT}/author_p{procs}.md'],
                           cwd=f'{tmp}/c', env=env, capture_output=True, text=True)
        print(f' procs {procs}: rc {r.returncode}; stderr tail: {r.stderr.strip()[-200:]!r}')
        outs[procs] = open(f'{OUT}/author_p{procs}.md').read()
        open(f'{OUT}/author_p{procs}_stdout.txt', 'w').write(r.stdout)
    print(' procs 1 vs 2 byte-identical:', outs['1'] == outs['2'], '; stdout == --out file:', open(f'{OUT}/author_p1_stdout.txt').read().rstrip('\n') == outs['1'].rstrip('\n'))
    st2 = subprocess.run(['git', '-C', f'{tmp}/c', 'status', '--porcelain'], capture_output=True, text=True).stdout
    print(' tracked tree unchanged after run:', st2.strip() == '', repr(st2[:200]))
    au = outs['1']
    # A rows identical (FC row format == author row format by construction of columns) -> compare numbers
    num = lambda s: re.findall(r'[+-]?\d+\.\d+|\b\d+\b', s)
    au_rows = [l for l in au.splitlines() if l.startswith('| SyntheticSource') or l.startswith('| MinJerkSource')]
    au_p1 = au_rows[:8]; au_p3 = au_rows[8:]
    print(' part1 rows numerically identical to FC A:', [num(x) for x in au_p1] == [num(A[k]) for k in A])
    print(' part3 rows numerically identical to FC C:', [num(x) for x in au_p3] == [num(C[k]) for k in C])
    print(' part1 summary line identical to FC A:', A_sum in au)
    p2 = re.findall(r'^\| (\d+) \| (\d+) \| ([\d.]+) \| ([\d.]+) \| (\d+) / (\d+) \|', au[au.index('## 2.'):au.index('## 3.')], re.M)  # PR15: part 2 only
    print(' part2 rows:', p2)
    okB = all(abs(float(m) - round(B[float(fe)]['summ'], 1)) < 1e-9 and abs(float(t) - round(B[float(fe)]['true'], 1)) < 1e-9
              and int(mi) == B[float(fe)]['miss'] and int(rc) == B[float(fe)]['rc'] for fe, rc, m, t, mi, n in p2)
    print(' part2 matches FC B (summary pooled, true mean, misses, rc):', okB)
    print(' FC B: is summary pooled == mean of subject means?', all(abs(B[k]['summ'] - B[k]['mean_subj']) < 1e-9 for k in B))
    # ---- E
    print('== E. README / test comment vs author output')
    readme = open(f'{HEAD}/README.md').read(); para = readme[readme.index('Sample rates are parameters'):readme.index('## Output')]
    claims = {
      'at most 0.17 ms': f'{R["A"]["max_shift"]:.2f}' == '0.17',
      'every 95% interval contains 0': R['A']['cis0'],
      'no misses': R['A']['miss'] == [0, 0],
      '-1.0% to +6.6%': f'{R["A"]["sd_lo"]:+.1f}% to {R["A"]["sd_hi"]:+.1f}%' == '-1.0% to +6.6%',
      'mean true lead 91.6 ms': f'{B[2000.]["true"]:.1f}' == '91.6',
      '88.3 ms at 2000 Hz': f'{B[2000.]["summ"]:.1f}' == '88.3',
      '111.7 ms at 100 Hz': f'{B[100.]["summ"]:.1f}' == '111.7',
      '213.1 ms at 50 Hz (1 of 6 missed)': f'{B[50.]["summ"]:.1f}' == '213.1' and B[50.]['miss'] == 1 and B[50.]['n'] == 6,
      '328.2 ms at 45 Hz': f'{B[45.]["summ"]:.1f}' == '328.2',
      '45 Hz misses (README silent)': B[45.]['miss'],
      'all low-rate exits 0': all(B[k]['rc'] == 0 for k in B),
    }
    for k, v in claims.items(): print(f' {k}: {v}  (string present in README: {k.split(" (")[0].split(" at ")[0] in para or k})')
    for s in ('0.17 ms', '-1.0% to +6.6%', '91.6 ms', '88.3 ms', '111.7 ms', '213.1 ms', '328.2 ms', '44.4 Hz', '(20 Hz or less)', 'exit 2'):
        print(f'  README contains {s!r}: {s in para}')
    true_all = [B[k]['true'] for k in B]
    print(' true mean identical across fs_emg runs:', np.ptp(true_all) < 1e-9, true_all)
    sds = {k: float(re.findall(r'\| ([\d.]+) \| \d+ / \d+ \|$', v)[0]) for k, v in C.items()}
    base_sds = [sds[(c, 2000., 150.)] for c in SRCS]; oth = [sds[k] for k in sds if k[1:] != (2000., 150.)]
    print(f' test comment "3.08-3.79 ms measured; 2000/150 gives 3.27-3.38": pooled-over-2-seeds C gives other {min(oth):.2f}-{max(oth):.2f}, base {min(base_sds):.2f}-{max(base_sds):.2f}')
    # ---- F
    print('== F. Boundaries (pint + Fraction) and CLI behaviour at head')
    u = pint.UnitRegistry(); lo = 20 * u.Hz; smooth = 10 * u.Hz
    fe_min = (lo / 0.45).to(u.Hz); fi_min = (smooth / 0.5).to(u.Hz)
    print(f' EMG: needs 20 Hz < 0.45*fs -> fs > {fe_min:.6f} (exact {Fraction(20)/Fraction(9,20)} = {float(Fraction(400,9)):.10f} Hz)')
    print(f' IMU: needs 10 Hz < 0.5*fs -> fs > {fi_min:.6f} (strict; 20 Hz itself rejected)')
    cases = [('--fs-imu', v) for v in ('19.999', '20', '20.0', '20.001', '20.5', '21', '25', '0', '-1', '-20', 'abc', '', 'nan', 'inf', '1e-300')] + \
            [('--fs-imu', None)] + \
            [('--fs-emg', v) for v in ('44', '44.4', '44.444', '44.4444444444', '44.4445', '44.45', '45', '0', '-1', 'abc', 'nan', 'inf')] + [('--fs-emg', None)]
    for flag, v in cases:
        args = ['--subjects', '2', '--sessions', '1', '--trials', '3'] + ([] if v is None else [flag, v])
        o = f'{OUT}/F_edge'; r = cli(HEAD, args, o)
        tail = (r.stderr.strip().splitlines() or [''])[-1][:170]
        tb = 'Traceback' in r.stderr
        extra = ''
        if r.returncode == 0:
            rows = list(csv.DictReader(open(f'{o}/trials.csv'))); s = json.load(open(f'{o}/summary.json'))
            lead = np.array([float(x['lead_ms']) for x in rows])
            extra = f"| demo fs {s['demo'].get('fs_emg_hz')}/{s['demo'].get('fs_imu_hz')} pooled {s['pooled'].get('mean_lead_ms')} missed {int(np.isnan(lead).sum())}/{len(rows)}"
        print(f' {flag} {v!s:>14}: rc {r.returncode} traceback={tb} out_written={os.path.exists(o)} {tail} {extra}'[:420])
    # help text
    r = subprocess.run([PY, '-m', 'emg_onset_lead', 'run', '--help'], env={**os.environ, 'PYTHONPATH': f'{HEAD}/src'}, capture_output=True, text=True)
    print(' --help fs lines:', ' '.join(l.strip() for l in r.stdout.splitlines() if 'fs' in l.lower() or 'Hz' in l or 'Lucchetti' in l or 'markers' in l))
    # ---- G

    # ---- I (PR #15)
    print('== I. FC low IMU-rate CLI recompute at head (2x1x3, seed 0, EMG 2000 Hz), own parsing')
    I = {}
    for fi in (150., 125., 100., 50., 25., 21., 20.5, 20.001):
        o = f'{OUT}/I_{fi:g}'; r = cli(HEAD, ['--subjects', '2', '--sessions', '1', '--trials', '3', '--fs-imu', f'{fi:g}'], o)
        rows = list(csv.DictReader(open(f'{o}/trials.csv')))
        lead = np.array([float(x['lead_ms']) if x['lead_ms'] not in ('', 'nan', 'None') else np.nan for x in rows]); true = np.array([float(x['true_lead_ms']) for x in rows])
        subj = {}
        for x, l in zip(rows, lead):
            if np.isfinite(l): subj.setdefault(x['subject_id'], []).append(l)
        mos = np.mean([np.mean(v) for v in subj.values()])
        pooled = json.load(open(f'{o}/summary.json'))['pooled']
        I[fi] = (mos, true.mean())
        print(f' fs_imu {fi:g}: rc {r.returncode}; mean of subject means {mos:.3f}; mean of trials {np.nanmean(lead):.3f}; summary pooled {pooled.get("mean_lead_ms"):.3f}; '
              f'true mean {true.mean():.3f}; error {mos - true.mean():+.3f}; missed {int(np.isnan(lead).sum())}/{len(rows)}')
    readme = open(f'{HEAD}/README.md').read()
    for s_ in ('88.3 ms at 150 Hz', '86.9 ms', 'at 50 Hz', '81.1 ms at 25 Hz', '82.6 ms at 20.5 Hz', '-3.3 ms at 150 Hz', '-10.5 ms', '-9.0 ms at 20.5 Hz', 'only 125 and 150 Hz are tested', 'IMU rates below 125 Hz are untested', 'below about 44.4 Hz'):
        print(f'  README contains {s_!r}: {s_ in readme}')
    a4 = open(f'{OUT}/author_p1.md').read(); print(' author part 4 table:'); print(a4[a4.index('## 4.'):] if '## 4.' in a4 else 'MISSING')
    print('== G. Defaults: main 0700330 vs head 8210348')
    for name, args in {'default': [], 'triggered': ['--triggered'], 'seeds3': ['--seeds', '3'], 'lead62': ['--true-lead-ms', '62']}.items():
        hs = {}
        for t, tree in (('main', MAIN), ('head', HEAD)):
            o = f'{OUT}/G_{t}_{name}'; r = cli(tree, args, o); assert r.returncode == 0, r.stderr[-400:]
            d = json.load(open(f'{o}/summary.json')); extra = {k: d.get('demo', {}).pop(k, None) for k in ('fs_emg_hz', 'fs_imu_hz')}
            hs[t] = (sha(f'{o}/trials.csv'), d, extra)
        print(f' [{name}] trials.csv identical {hs["main"][0] == hs["head"][0]} ({hs["head"][0]}); summary minus fs keys identical {hs["main"][1] == hs["head"][1]}; head fs keys {hs["head"][2]}')
    o = f'{OUT}/G_head_explicit'; cli(HEAD, ['--fs-emg', '2000', '--fs-imu', '150'], o)
    print(' explicit 2000/150 == default trials.csv:', sha(f'{o}/trials.csv') == sha(f'{OUT}/G_head_default/trials.csv'))
    # ---- H
    print('== H. Python API at too-low rates (README: raises ValueError)')
    code = r'''
from emg_onset_lead import Harness, SyntheticSource
for kw in ({"fs_imu": 20.0}, {"fs_emg": 44.0}, {"fs_imu": 20.001}, {"fs_emg": 44.45}):
    try:
        src = SyntheticSource(1, 1, 2, seed=0, **kw); stage = "constructed"
        rows = list(Harness.run(src)); print(kw, "constructed; Harness.run ok, leads", [round(r.lead_ms, 1) if r.lead_ms == r.lead_ms else None for r in rows])
    except ValueError as e: print(kw, stage if "stage" in dir() else "ctor", "-> ValueError:", str(e)[:120])
    except Exception as e: print(kw, "-> OTHER", type(e).__name__, str(e)[:120])
    stage = "ctor"
'''
    r = subprocess.run([PY, '-c', code], env={**os.environ, 'PYTHONPATH': f'{HEAD}/src'}, capture_output=True, text=True)
    print(r.stdout, r.stderr[-600:])
    json.dump(R, open(f'{OUT}/check_PR10_r2.json', 'w'), indent=1, default=str)
