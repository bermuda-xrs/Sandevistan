"""FC independent check of S5 (causal live detectors). ALL SYNTHETIC.
FC's own generator + FC's own detector code (s5/fcdet.py). Repo code is imported only as the system
under test: EmgOnsetDetector (production commit / refine), SyntheticSource (seed audit), and the author's
stat_bocpd (no independent BOCPD: marked as such). Author raw data are re-tallied, not re-reported."""
import sys, os, re, json, glob, time
import numpy as np
from scipy import stats, signal
from multiprocessing import Pool
import pint
U = pint.UnitRegistry(); ms, s, minute, hour = U.ms, U.s, U.minute, U.hour
HERE = '/workspace/fc_check/sessions_r1'
sys.path[:0] = [f'{HERE}/s5', f'{HERE}/src_S5/repo/src', f'{HERE}/src_S5/repo/research/causal_detectors']
import fcdet as F
FS = F.FS; NB = F.NB
RAW = '/workspace/claude_sessions/5_causal-detectors/out'
QUICK = os.environ.get('QUICK') == '1'
NPROC = 6
def P(*a): print(*a, flush=True)
def cp(k, n):  # Clopper-Pearson 95%
    lo = stats.beta.ppf(0.025, k, n - k + 1) if k else 0.0
    hi = stats.beta.ppf(0.975, k + 1, n - k) if k < n else 1.0
    return lo, hi
def garwood(k, t):
    return (stats.chi2.ppf(0.025, 2 * k) / 2 / t if k else 0.0, stats.chi2.ppf(0.975, 2 * k + 2) / 2 / t)

# author thresholds at the `trigger` target (tables.md), parsed, not typed
tab = open(f'{HERE}/src_S5/repo/research/causal_detectors/results/tables.md').read()
blk = tab[tab.index('## False-alarm target `trigger`'):tab.index('## False-alarm target `mid`')]
H_AUTH = {m.group(1): float(m.group(2)) for m in re.finditer(r'^\| (\w+) \| ([\d.]+) \|', blk, re.M)}
blkc = tab[tab.index('## False-alarm target `commit`'):]
H_AUTH_COMMIT = {m.group(1): float(m.group(2)) for m in re.finditer(r'^\| (\w+) \| ([\d.]+) \|', blkc[:blkc.index('###')], re.M)}
NAMES = list(F.DET) + ['bocpd']
def stat(name, x):
    if name == 'bocpd':
        import detectors as AD   # author code (no independent BOCPD)
        return AD.stat_bocpd(x, FS)
    return F.DET[name](x)

# ------------------------------------------------------------------ generators (FC's own, Philox)
def G(*key):
    import hashlib
    h = int.from_bytes(hashlib.sha256(repr(key).encode()).digest()[:8], 'little')
    return np.random.Generator(np.random.Philox(key=np.array([h, 7], dtype=np.uint64)))
COLOUR = signal.butter(2, [30, 150], btype='band', fs=FS, output='sos')
def noise(g, shape, colour=False):
    w = g.standard_normal(shape)
    if colour:
        w = signal.sosfilt(COLOUR, g.standard_normal((shape[0], shape[1] + 2000)), axis=1)[:, 2000:]
        w /= w.std()
    return w
def rest(seed, n=100, dur=31.0, post=1.0, colour=False):
    x = noise(G('rest', seed, colour), (n, int(dur * FS)), colour)
    x[:, NB:] *= post
    return x
def trials(snr, n, seed, rise=0.04, shape='smooth', colour=False):
    g = G('trial', snr, seed, rise, shape, colour)
    t_on = g.uniform(1.5, 2.5, n); gain = g.uniform(0.7, 1.3, n) if shape == 'smooth' else np.ones(n)
    t = np.arange(int(4 * FS)) / FS
    u = np.clip((t[None] - t_on[:, None]) / rise, 0, 1)
    ramp = 3 * u**2 - 2 * u**3 if shape == 'smooth' else u
    a = 1 + (snr * gain[:, None] - 1) * ramp
    return a * noise(g, (n, t.size), colour), t_on

# ------------------------------------------------------------------ rest workers
def w_rest_max(args):
    seed, post, colour, names = args
    x = rest(seed, post=post, colour=colour)
    return {k: np.max(stat(k, x)[:, NB:], axis=1) for k in names}
def w_rest_first(args):
    seed, post, colour, hs = args   # hs: {name: [h...]}
    x = rest(seed, post=post, colour=colour)
    out = {}
    for k, hl in hs.items():
        st = stat(k, x)[:, NB:]
        out[k] = [F.first_cross(st, h) for h in hl]
    return out
def rate_from_first(fl, n_post):
    al = int((fl >= 0).sum()); mins = np.where(fl >= 0, fl + 1, n_post).sum() / FS / 60
    return al, mins, al / mins
N_POST = int(30.0 * FS)

def latency(st, t_on, h):
    fc = F.first_cross(st, h)
    a = fc / FS; ok = fc >= 0
    lat = (a - t_on) * 1e3
    return lat, ok, (ok & (lat < 0)).sum()

if __name__ == '__main__':
    T0 = time.time()
    P('# check_S5.py output. ALL SYNTHETIC. QUICK=%s' % QUICK)
    P('author h (trigger target):', H_AUTH)

    # ---------------------------------------------------------------- 0. arithmetic in pint
    P('\n== 0. Arithmetic (pint) ==')
    rest_total = (720 * 100 * 30 * s).to(hour); P('600 h claim:', rest_total)
    P('trigger rate 222 / 36000 min =', (222 / (36000 * minute)).to(1 / minute))
    k = 4; t = 35999
    lo, hi = garwood(k, t); P(f'commit 4 in 35999 min: {k/t:.3g}/min [{lo:.2g}, {hi:.2g}] = {(k/t/minute).to(1/hour):.4f}')
    P('FC PR4 4/499 h =', (4 / (499 * hour)).to(1 / hour))
    P('target commit 0.008/h =', (0.008 / hour).to(1 / minute))
    rep = {'prod': (69.4, 60.6, 50.9), 'env8_h10': (52.2, 42.3, 31.9), 'env20_h10': (42.0, 33.8, 25.7),
           'env40_h5': (37.7, 27.1, 18.6), 'tkeo20_h10': (41.3, 33.1, 24.9), 'tkeo40_h5': (37.5, 27.3, 18.5),
           'rms25': (30.4, 22.2, 13.6), 'rms50': (32.6, 23.7, 14.4), 'cusum_r2': (29.7, 21.4, 12.9),
           'cusum_r3': (30.1, 21.2, 12.6), 'glr_w50': (29.9, 21.5, 12.8), 'glr_w100': (30.2, 21.7, 12.9),
           'bocpd': (30.6, 22.1, 13.6)}   # REPORT 4a means as printed
    for k_, v in rep.items():
        if k_ != 'prod':
            sv = [(a - b) * ms for a, b in zip(rep['prod'], v)]
            P(f'  saving vs trigger (report means) {k_:10s}', ' / '.join(f'{q.magnitude:.1f}' for q in sv))
    P('  refine share of commit latency:', ' / '.join(f'{100/(x+100):.3f}' for x in rep['prod']))
    for lab, kk in (('prod hold', 120), ('env8_h10', 141), ('env20_h10', 309), ('rms50', 372), ('cusum_r3', 435), ('prod commit', 31)):
        P(f'  artefact {lab}: {kk}/480 = {kk/480:.3f} CP95 [{cp(kk,480)[0]:.3f}, {cp(kk,480)[1]:.3f}]')
    P('  Fisher 120 vs 141:', stats.fisher_exact([[120, 360], [141, 339]])[1])
    P('  Fisher 120 vs 372:', stats.fisher_exact([[120, 360], [372, 108]])[1])

    # ---------------------------------------------------------------- 1. re-tally author raw data
    P('\n== 1. Re-tally of author raw npz (independent of run_sim report code) ==')
    files = sorted(glob.glob(f'{RAW}/noise/b[0-9][0-9][0-9][0-9].npz'))
    P('noise batches:', len(files))
    trig = {0: 0, 1: 0}; comm = {0: 0, 1: 0}; commit_batches = []
    trig_tot_seg = 0
    for f in files:
        b = int(os.path.basename(f)[1:5])
        with np.load(f) as z:
            v = z['env8_h30|white|val']; r = z['env8_h30|white|row']
            segs = np.unique(r[v > 6.0]); trig[b % 2] += segs.size
            pr = z['prod|white|res']
            nc = int(np.isfinite(pr[:, 2]).sum()) if pr.size else 0
            comm[b % 2] += nc
            if nc: commit_batches.append(b)
    P('trigger segments even/odd:', trig, 'commits even/odd:', comm, 'commit batches:', commit_batches)
    for amp in (5, 10, 30):
        with np.load(f'{RAW}/artefact/amp{amp}.npz') as z:
            pc = int(np.isfinite(z['prod'][:, 2]).sum())
            cnt = {k: int(np.unique(z[f'{k}|row'][z[f'{k}|val'] > H_AUTH[k]]).size) for k in NAMES}
        P(f'author artefact x{amp}: prod commit {pc}/480;', cnt)
    for c in ('repo40_snr3', 'repo40_snr5', 'repo40_snr15'):
        with np.load(f'{RAW}/trials/{c}.npz') as z:
            p = z['prod']; d = (p[:, 1] - p[:, 0]) * 1e3
            P(f'{c}: commit - trigger: min {np.nanmin(d):.4f} max {np.nanmax(d):.4f} ms; n {np.isfinite(d).sum()}/{len(d)}')

    # ---------------------------------------------------------------- 2. seed audit
    P('\n== 2. Seed audit (zero-padding bug) ==')
    from emg_onset_lead import SyntheticSource
    def key(lst): return tuple(np.random.SeedSequence(lst).generate_state(4))
    uses = {}
    for sd in (0, 1):
        for s_ in range(16):
            uses.setdefault(key([sd, s_]), []).append(f'subj[{sd},{s_}]')
            for ss in range(3):
                uses.setdefault(key([sd, s_, ss]), []).append(f'sess[{sd},{s_},{ss}]')
                for t_ in range(10): uses.setdefault(key([sd, s_, ss, t_ + 1]), []).append('trial')
    for b in range(720):
        uses.setdefault(key([10000 + b, 0]), []).append('rest-subj'); uses.setdefault(key([10000 + b, 0, 0]), []).append('rest-sess')
        for t_ in range(100): uses.setdefault(key([10000 + b, 0, 0, t_ + 1]), []).append('rest-trial')
    for s_ in range(16):
        uses.setdefault(key([777, s_]), []).append('art-subj')
        for ss in range(3):
            uses.setdefault(key([777, s_, ss]), []).append('art-sess')
            for t_ in range(10): uses.setdefault(key([777, s_, ss, t_ + 1]), []).append('art-trial')
    for rise in (10, 150):
        for snr in (3, 5, 15):
            for i in range(300): uses.setdefault(key([555, rise, snr, i]), []).append('fc_trial')
    uses.setdefault(key(778), []).append('art-transient')
    dup = {k: v for k, v in uses.items() if len(v) > 1}
    kinds = {}
    for v in dup.values(): kinds[tuple(sorted(set(x.split('[')[0] for x in v)))] = kinds.get(tuple(sorted(set(x.split('[')[0] for x in v))), 0) + 1
    P('seed streams:', len(uses), 'collisions:', len(dup), 'by kind:', kinds)
    # does fixing the subject seed change any EMG sample?  (fix A: subject stream re-keyed)
    class FixA(SyntheticSource):
        def __iter__(self):
            for s_ in range(self.n_subjects):
                so = np.random.default_rng([self.seed, s_, 2**31 + 1]).normal(0, self.subject_sd_ms)
                for ss in range(self.n_sessions):
                    rs = np.random.default_rng([self.seed, s_, ss]); so2 = rs.normal(0, self.session_sd_ms); gn = rs.uniform(0.7, 1.3)
                    for t_ in range(self.n_trials):
                        yield self._trial(np.random.default_rng([self.seed, s_, ss, t_ + 1]), s_, ss, t_, so + so2, gn)
    class FixB(SyntheticSource):   # session streams re-keyed too (gains change)
        def __iter__(self):
            for s_ in range(self.n_subjects):
                so = np.random.default_rng([self.seed, s_, 2**31 + 1]).normal(0, self.subject_sd_ms)
                for ss in range(self.n_sessions):
                    rs = np.random.default_rng([self.seed, s_, ss, 2**31 + 2]); so2 = rs.normal(0, self.session_sd_ms); gn = rs.uniform(0.7, 1.3)
                    for t_ in range(self.n_trials):
                        yield self._trial(np.random.default_rng([self.seed, s_, ss, t_ + 1]), s_, ss, t_, so + so2, gn)
    bug = [t for sd in (0, 1) for t in SyntheticSource(emg_snr=3.0, seed=sd)]
    fa_ = [t for sd in (0, 1) for t in FixA(emg_snr=3.0, seed=sd)]
    same = all(np.array_equal(a.emg, b.emg) for a, b in zip(bug, fa_))
    t_emg_b = np.array([t.meta['t_move_s'] - t.meta['true_lead_ms'] / 1e3 for t in bug])
    t_emg_a = np.array([t.meta['t_move_s'] - t.meta['true_lead_ms'] / 1e3 for t in fa_])
    P('fix A (subject seed only): EMG arrays identical:', same, '; EMG onset times max diff (s):', float(np.max(np.abs(t_emg_b - t_emg_a))))
    lb = np.array([t.meta['true_lead_ms'] for t in bug]); la = np.array([t.meta['true_lead_ms'] for t in fa_])
    P(f'true lead SD across 960 trials: buggy {lb.std(ddof=1):.2f} ms, fixed {la.std(ddof=1):.2f} ms, design {np.sqrt(8**2+6**2+10**2):.2f}')
    # session-0 corr(subject offset, session offset) under the bug
    P('fix B changes session gains -> latency check below (sec. 3c)')

    # ---------------------------------------------------------------- 3. independent detectors on FC data
    P('\n== 3. FC generator + FC detectors ==')
    n_rest_b = 24 if QUICK else 144          # x 50 rest-min each
    with Pool(NPROC) as pool:
        mx = pool.map(w_rest_max, [(b, 1.0, False, NAMES) for b in range(n_rest_b)])
    MX = {k: np.concatenate([m[k] for m in mx]) for k in NAMES}
    nseg = MX['env8_h30'].size; rest_min = nseg * 0.5
    P(f'FC white rest: {nseg} segments = {rest_min/60:.0f} h')
    k_prod = int((MX['env8_h30'] > 6.0).sum())
    lo, hi = garwood(k_prod, rest_min)
    P(f'production trigger (env8_h30>6) on FC rest: {k_prod} alarms, {k_prod/rest_min:.4f}/min [{lo:.4f}, {hi:.4f}] (author 0.00618)')
    for k_ in NAMES:
        kk = int((MX[k_] > H_AUTH[k_]).sum()); lo, hi = garwood(kk, rest_min)
        P(f'  FA white at author h {k_:10s} h={H_AUTH[k_]:.4g}: {kk} -> {kk/rest_min:.4f}/min [{lo:.4f}, {hi:.4f}]')
    # FC's own calibration: same alarm count as production on FC rest
    def calib(k_, count):
        v = np.sort(MX[k_])[::-1]; return float(0.5 * (v[count - 1] + v[count]))
    H_FC = {k_: (6.0 if k_ == 'env8_h30' else calib(k_, k_prod)) for k_ in NAMES}
    P('FC-calibrated h:', {k_: round(v, 3) for k_, v in H_FC.items()})
    # bootstrap of the calibrated threshold (rest resampling)
    rng_b = np.random.default_rng(99)
    H_BOOT = {k_: [] for k_ in NAMES}
    for _ in range(200):
        ii = rng_b.integers(0, nseg, nseg)
        kp = int((MX['env8_h30'][ii] > 6).sum())
        for k_ in NAMES:
            v = np.sort(MX[k_][ii])[::-1]; H_BOOT[k_].append(6.0 if k_ == 'env8_h30' else 0.5 * (v[kp - 1] + v[kp]))

    # trials
    ntr = 320 if QUICK else 960
    LAT = {}
    P('\nlatency (ms) mean (SD) [detected/n, early], at author h | at FC h; saving vs production trigger at FC h (boot 95% CI over threshold)')
    TR = {snr: trials(snr, ntr, 1) for snr in (3.0, 5.0, 15.0)}
    STS = {}
    for snr, (x, ton) in TR.items():
        STS[snr] = {k_: stat(k_, x) for k_ in NAMES}
    for k_ in NAMES:
        row = []
        for snr in (3.0, 5.0, 15.0):
            ton = TR[snr][1]; st = STS[snr][k_]
            la, oka, ea = latency(st, ton, H_AUTH[k_]); lf, okf, ef = latency(st, ton, H_FC[k_])
            lp_, okp, _ = latency(STS[snr]['env8_h30'], ton, 6.0)
            sav = np.mean(lp_[okp & okf] - lf[okp & okf])
            bs = []
            for hb in H_BOOT[k_][:60]:
                lb_, okb, _ = latency(st, ton, hb); bs.append(np.mean(lp_[okp & okb] - lb_[okp & okb]))
            LAT[(k_, snr)] = (la[oka].mean(), lf[okf].mean(), sav, np.percentile(bs, [2.5, 97.5]))
            row.append(f'SNR{snr:g}: {la[oka].mean():.1f} ({la[oka].std(ddof=1):.1f}) [{oka.sum()}/{ntr},{ea}] | {lf[okf].mean():.1f}; save {sav:.1f} [{np.percentile(bs,2.5):.1f},{np.percentile(bs,97.5):.1f}]')
        P(f'  {k_:10s} ' + ' ; '.join(row))
    # production commit = trigger + refine on FC trials (repo detector, subset)
    from emg_onset_lead import EmgOnsetDetector, EmgParams
    x3, t3 = TR[3.0]
    dd = []; same_trig = 0
    lp3, _, _ = latency(STS[3.0]['env8_h30'], t3, 6.0)
    for i in range(100):
        r = EmgOnsetDetector.run(x3[i], FS, chunk=100)
        dd.append((r.detected_s - r.trigger_s) * 1e3)
        same_trig += abs((r.trigger_s - t3[i]) * 1e3 - lp3[i]) < 1e-6
    P(f'repo EmgOnsetDetector on 100 FC SNR3 trials: commit - trigger min/max {min(dd):.4f}/{max(dd):.4f} ms; FC env8_h30 trigger == repo trigger: {same_trig}/100')

    # 3b. artefacts
    P('\n-- artefact (FC: 480 rest trials, transient at 2.0 s) --')
    xa0 = rest(777, n=480, dur=3.0)
    gtr = G('transient')
    def art_counts(amp, dur_ms, kind='white', names=NAMES, hs=H_AUTH, base=xa0):
        x = base.copy(); i0 = int(2.0 * FS); w = max(1, int(round(dur_ms * FS / 1000)))
        if kind == 'white': x[:, i0:i0 + w] += amp * gtr.standard_normal((x.shape[0], w))
        elif kind == 'spike': x[:, i0:i0 + w] += amp * np.sign(gtr.standard_normal((x.shape[0], 1)))
        out = {k_: int((F.first_cross(stat(k_, x)[:, NB:], hs[k_]) >= 0).sum()) for k_ in names}
        return out, x
    for amp in (5, 10, 30):
        c, x = art_counts(amp, 5)
        pc = sum(np.isfinite(EmgOnsetDetector.run(r, FS, chunk=100).onset_s or np.nan) for r in x)
        P(f'amp {amp} SD, 5 ms, author h: prod commit {pc}/480; ' + ', '.join(f'{k_} {v}' + (f' [{cp(v,480)[0]:.2f},{cp(v,480)[1]:.2f}]' if amp == 5 else '') for k_, v in c.items()))
    c, _ = art_counts(5, 5, hs=H_FC); P('amp 5, 5 ms, FC h:', c)
    c, _ = art_counts(5, 5, hs=H_AUTH_COMMIT if 'bocpd' in H_AUTH_COMMIT else {**H_AUTH_COMMIT, 'bocpd': H_AUTH['bocpd']}); P('amp 5, 5 ms, author h at commit target (bocpd at trigger h):', c)
    P('sensitivity sweep (author h): amplitude at 5 ms; duration at 5 SD; shape')
    sub = ['env8_h30', 'env8_h10', 'env20_h10', 'rms25', 'cusum_r3', 'glr_w50', 'bocpd']
    for amp in (2, 3, 4, 6, 8):
        P(f'  amp {amp} SD, 5 ms:', art_counts(amp, 5, names=sub)[0])
    for dur in (1, 2, 10, 20, 40):
        P(f'  amp 5 SD, {dur} ms:', art_counts(5, dur, names=sub)[0])
    for dur in (1, 5):
        P(f'  rectangular spike amp 5, {dur} ms:', art_counts(5, dur, 'spike', names=sub)[0])

    # 3c. seed-bug fix B latency effect (repo generator, buggy vs re-keyed session streams), author h
    P('\n-- seed fix B (session streams re-keyed): latency on repo generator, author h, SNR 3 --')
    for lab, Src in (('buggy', SyntheticSource), ('fixB', FixB)):
        tr = [t for sd in (0, 1) for t in Src(emg_snr=3.0, seed=sd)]
        x = np.stack([t.emg for t in tr]); ton = np.array([t.meta['t_move_s'] - t.meta['true_lead_ms'] / 1e3 for t in tr])
        row = []
        for k_ in ('env8_h30', 'cusum_r3', 'glr_w50', 'rms25'):
            l_, ok, _ = latency(stat(k_, x), ton, H_AUTH[k_]); row.append(f'{k_} {l_[ok].mean():.2f} ({l_[ok].std(ddof=1):.2f})')
        P(f'  {lab}: ' + '; '.join(row))

    # 3d. raised floor at author h and FC h (time-to-first-alarm rates)
    P('\n-- raised floor (FC rest, first-alarm rate per min) --')
    nfl = 8 if QUICK else 24
    sub2 = ['env8_h30', 'env8_h10', 'rms25', 'rms50', 'cusum_r2', 'cusum_r3', 'glr_w50', 'glr_w100', 'bocpd']
    for post in (1.1, 1.2):
        hs = {k_: [H_AUTH[k_], H_FC[k_]] for k_ in sub2}
        with Pool(NPROC) as pool:
            res = pool.map(w_rest_first, [(5000 + b, post, False, hs) for b in range(nfl)])
        row = []
        for k_ in sub2:
            a = [rate_from_first(np.concatenate([r[k_][j] for r in res]), N_POST) for j in (0, 1)]
            row.append(f'{k_} {a[0][2]:.3g} | {a[1][2]:.3g}')
        P(f'  x{post}: (author h | FC h) ' + '; '.join(row))

    # 3e. coloured-noise sensitivity (EMG-like 30-150 Hz spectrum for rest and bursts)
    P('\n-- coloured noise (30-150 Hz shaped, rest and burst) --')
    ncb = 12 if QUICK else 72
    with Pool(NPROC) as pool:
        mxc = pool.map(w_rest_max, [(20000 + b, 1.0, True, NAMES) for b in range(ncb)])
    MXC = {k_: np.concatenate([m[k_] for m in mxc]) for k_ in NAMES}
    nsc = MXC['env8_h30'].size; rmin = nsc * 0.5
    kpc = int((MXC['env8_h30'] > 6).sum())
    P(f'coloured rest {rmin/60:.0f} h: production trigger {kpc} alarms = {kpc/rmin:.4f}/min')
    for k_ in NAMES:
        P(f'  FA at author (white-calibrated) h {k_:10s}: {(MXC[k_] > H_AUTH[k_]).sum()/rmin:.4g}/min')
    kc = max(kpc, 3)
    HC = {k_: (6.0 if k_ == 'env8_h30' else float(np.sort(MXC[k_])[::-1][kc - 1])) for k_ in NAMES}
    for snr in (3.0, 5.0, 15.0):
        x, ton = trials(snr, 300, 2, colour=True)
        lp_, okp, _ = latency(stat('env8_h30', x), ton, 6.0)
        row = [f'prod trig {lp_[okp].mean():.1f}']
        for k_ in NAMES[1:]:
            l_, ok, e_ = latency(stat(k_, x), ton, HC[k_]); m = ok & okp
            row.append(f'{k_} save {np.mean(lp_[m]-l_[m]):.1f} (early {e_})')
        P(f'  SNR {snr:g}: ' + '; '.join(row))

    # 3f. linear-ramp rise time (FC generator, no session gain) at author h
    P('\n-- linear ramps 10 / 150 ms (FC generator), author h, latency mean --')
    for rise in (0.01, 0.15):
        for snr in (3.0, 5.0, 15.0):
            x, ton = trials(snr, 300, 3, rise=rise, shape='linear')
            row = []
            for k_ in ('env8_h30', 'env8_h10', 'cusum_r3', 'cusum_r2', 'bocpd'):
                l_, ok, _ = latency(stat(k_, x), ton, H_AUTH[k_]); row.append(f'{k_} {l_[ok].mean():.1f}')
            P(f'  rise {rise*1e3:.0f} ms SNR {snr:g}: ' + '; '.join(row))

    # ---------------------------------------------------------------- 4. refine wait
    P('\n== 4. refine_s sweep (repo EmgOnsetDetector, FC linear-ramp trials, onset error SD) ==')
    for rise, snr in ((0.15, 3.0), (0.04, 3.0)):
        x, ton = trials(snr, 200, 4, rise=rise, shape='linear')
        for rf in (0.0, 0.05, 0.1, 0.15, 0.2):
            e = []
            for i in range(200):
                r = EmgOnsetDetector.run(x[i], FS, EmgParams(refine_s=rf), chunk=100)
                if r.onset_s is not None: e.append((r.onset_s - ton[i]) * 1e3)
            e = np.array(e)
            P(f'  rise {rise*1e3:.0f} ms SNR {snr:g} refine {rf:.2f} s: n {e.size}/200 bias {e.mean():+.2f} SD {e.std(ddof=1):.2f} ms')
    P('\nelapsed %.0f s' % (time.time() - T0))
