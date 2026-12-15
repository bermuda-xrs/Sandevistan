"""FC PR #10 CLI check (SYNTHETIC). Runs the CLI at base 504c035 and head 46f8b52 (and main afafe8b vs
main+PR10 merge) in subprocesses and compares trials.csv bytes and summary.json (minus the new fs keys)."""
import subprocess, hashlib, json, sys, os, shutil
H = '/workspace/fc_check/sessions_r1'
TREES = {'base': f'{H}/src_PR10/base_504c035', 'head': f'{H}/src_PR10/repo',
         'main': f'{H}/src_PR10/main_afafe8b', 'main+10': f'{H}/merge_sim/main_plus_10'}
OUT = f'{H}/pr10_cli'
CASES = {'default': [], 'triggered': ['--triggered'], 'seeds3': ['--seeds', '3'],
         'lead62': ['--true-lead-ms', '62']}
def run(tree, args, tag):
    o = f'{OUT}/{tag}'; shutil.rmtree(o, ignore_errors=True)
    r = subprocess.run([sys.executable, '-m', 'emg_onset_lead', 'run', '--synthetic', *args, '--out', o],
                       env={**os.environ, 'PYTHONPATH': f'{tree}/src'}, capture_output=True, text=True)
    return r, o
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def summ(o):
    d = json.load(open(f'{o}/summary.json')); demo = d.get('demo', {})
    extra = {k: demo.pop(k) for k in ('fs_emg_hz', 'fs_imu_hz') if k in demo}
    return d, extra
for pair in (('base', 'head'), ('main', 'main+10')):
    if not os.path.isdir(TREES[pair[1]]): print('skip', pair); continue
    for c, args in CASES.items():
        res = {}
        for t in pair:
            r, o = run(TREES[t], args, f'{t}_{c}'.replace('+', 'p'))
            assert r.returncode == 0, (t, c, r.stderr[-500:])
            res[t] = (sha(f'{o}/trials.csv'), *summ(o))
        a, b = res[pair[0]], res[pair[1]]
        print(f'{pair[0]} vs {pair[1]} [{c}]: trials.csv {a[0]} vs {b[0]} identical={a[0]==b[0]}; '
              f'summary (minus fs keys) identical={a[1]==b[1]}; new keys {pair[0]}={a[2]} {pair[1]}={b[2]}')
# explicit defaults == implicit defaults on head
r1, o1 = run(TREES['head'], ['--fs-emg', '2000', '--fs-imu', '150'], 'head_explicit')
print('head explicit 2000/150 trials.csv identical to head default:', sha(f'{o1}/trials.csv') == sha(f'{OUT}/head_default/trials.csv'))
# rate edge cases on head
for args in (['--fs-emg', '1000', '--fs-imu', '125'], ['--fs-emg', '2048', '--fs-imu', '125'],
             ['--fs-emg', '100'], ['--fs-emg', '50'], ['--fs-emg', '45'], ['--fs-emg', '44'], ['--fs-emg', '0'],
             ['--fs-emg', '-5'], ['--fs-emg', 'nan'], ['--fs-emg', 'inf'], ['--fs-imu', '20'], ['--fs-imu', '10'],
             ['--fs-imu', '5'], ['--fs-imu', '0']):
    r, o = run(TREES['head'], args + ['--subjects', '2', '--sessions', '1', '--trials', '3'], 'edge')
    tail = (r.stderr.strip().splitlines() or [''])[-1][:160]
    extra = ''
    if r.returncode == 0:
        d = json.load(open(f'{o}/summary.json'))
        import csv
        rows = list(csv.DictReader(open(f'{o}/trials.csv')))
        miss = sum(1 for x in rows if x['emg_onset_s'] in ('', 'nan') or x['imu_onset_s'] in ('', 'nan'))
        extra = f"rows {len(rows)} missing-onset rows {miss} pooled {d.get('pooled', {}).get('mean_ms', d.get('pooled'))}"
    print(f'{" ".join(args):28s} rc={r.returncode} {tail} {extra}'[:400])
