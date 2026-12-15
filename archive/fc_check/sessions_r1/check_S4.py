"""FC independent check of S4 (published variance). All numbers recomputed here; no author code imported
except the repo's SampleSize.power (system under test) for comparison."""
import re, sys, json
import numpy as np
from scipy import stats
import pint
U = pint.UnitRegistry(); ms = U.ms
SRC = '/workspace/fc_check/sessions_r1/src_S4'
out = {}
def P(*a): print(*a)

P("== 1. Arithmetic on published values (independent) ==")
iqr_sd = stats.norm.ppf(0.75) - stats.norm.ppf(0.25)
for lab, q1, q3 in [("Dieterich computed", 42, 163), ("Dieterich visual", 7, 79)]:
    P(f"{lab}: IQR {(q3-q1)} ms -> SD-eq {(q3-q1)/iqr_sd:.1f} ms")
for lab, iqr in [("Eilfort MAS", 41.9), ("Eilfort LAS", 37.1)]:
    P(f"{lab}: SD-eq {iqr/iqr_sd:.1f} ms")
zsd = (1.18*ms*np.sqrt(21)).to(ms); P(f"Zhou SD = {zsd:.2f}, CV {zsd.magnitude/38.7:.3f}")
# Hopkins: ICC(2,1) single-measure: icc = sb2/(sb2+sw2)
for case, k in (("4-trial means", 4), ("single trials", 1)):
    # total var of reported unit = sb2 + sw2/k = 8.2^2 ; sw2 = sb2(1-icc)/icc
    icc = .972; sb2 = 8.2**2 / (1 + (1-icc)/(icc*k)); sw = np.sqrt(sb2*(1-icc)/icc)
    P(f"Hopkins ({case}): subj SD {np.sqrt(sb2):.2f}, trial SD {sw:.2f}")
rows = [("Vint 0-25", 83.5, 12.9, 24), ("Vint 0-50", 70.3, 10.0, 24), ("Vint 0-75", 68.9, 8.7, 24),
        ("NK conc", 41, 13, 10), ("NK ecc slow", 38, 13, 10), ("NK ecc fast", 28, 10, 10),
        ("Hopkins", 22.8, 8.2, 15), ("Zhou", 38.7, zsd.magnitude, 21), ("Chandra 50", 25, 12, 8), ("Chandra 30", 45, 9, 8)]
sds = []
for lab, m, s, n in rows:
    lo = s*np.sqrt((n-1)/stats.chi2.isf(0.025, n-1)); hi = s*np.sqrt((n-1)/stats.chi2.isf(0.975, n-1))
    P(f"{lab:12s} SD {s:5.2f} CI {lo:4.1f}-{hi:4.1f} CVx74.67 {s/m*74.67:5.1f}"); sds.append(s)
P(f"voluntary SD range {min(sds):.1f}-{max(sds):.1f}, median {np.median(sds):.2f}")
elbow = [12.9, 10.0, 8.7, 13, 13, 10]
P(f"elbow-flexion (Vint from rest + N&K biceps) SDs: median {np.median(elbow):.2f}, midrange {(min(elbow)+max(elbow))/2:.2f}")
P(f"  + Vint from-baseline 11.5,16.6: median {np.median(elbow+[11.5,16.6]):.2f}")
P(f"Howatson CV 3.1/6.5% x 74.67 = {0.031*74.67:.2f}/{0.065*74.67:.2f} ms")

P("\n== 2. Almosnino Table 1, parsed from FC's own PMC fetch ==")
t = open(f'{SRC}/PMC2764695.txt').read()
i = t.find('Electromechanical delay reliablity indices'); j = t.find('Ext = Extension', i); tab = t[i:j]
# split direction blocks
blocks = re.split(r'\b(Ext|Flex|Prot|LLB|RLB)\b(?= [RL] )', tab)
recs = []
for k in range(1, len(blocks), 2):
    d = blocks[k]; body = blocks[k+1]
    for m in re.finditer(r'([RL]) (SpL|TRP|SCM) (-?[\d.]+) ?\(([\d.]+)\)? (-?[\d.]+) ?\(([\d.]+)\) (-?[\d.]+) ?\(.*?\) ([\d.]+) \(', body):
        recs.append((d, m.group(1)+m.group(2), float(m.group(4)), float(m.group(6)), float(m.group(8))))
P(f"parsed rows: {len(recs)}")
use = [r for r in recs if r[0] != 'Prot']
P(f"non-protraction rows: {len(use)}")
author_T = [(4.3,6.8,3.4),(3.8,2.7,2.5),(3.7,3.3,2.8),(5.8,6.1,4.0),(4.5,4.5,3.0),(5.5,5.0,3.3),
     (4.8,4.2,4.2),(6.4,5.9,4.2),(4.9,4.4,4.0),(4.6,4.8,3.4),(4.4,5.3,3.6),(5.4,5.0,4.2),
     (4.1,5.5,4.1),(4.9,5.3,3.9),(5.6,4.3,4.0),(6.0,5.8,4.4),(5.8,4.3,3.7),(6.0,6.0,4.2),
     (5.2,3.3,3.8),(4.6,5.3,3.5),(6.5,6.3,4.8),(6.7,5.6,4.1),(6.9,6.1,4.4),(5.2,5.0,3.8)]
mine = [(a, b, c) for _, _, a, b, c in use]
P("author table == FC-parsed table:", mine == author_T)
if mine != author_T:
    for x, y in zip(mine, author_T):
        if x != y: P("  diff", x, y)
A = np.array(mine); sdb = np.sqrt((A[:,0]**2 + A[:,1]**2)/2); sem = A[:,2]
P(f"subj SD of 3-trial means median {np.median(sdb):.2f} range {sdb.min():.2f}-{sdb.max():.2f}; SEM median {np.median(sem):.2f} range {sem.min()}-{sem.max()}")
P(f"SEM/SD ratio median {np.median(sem/sdb):.3f}")
def ratio(sj, ss, st, k=3): return np.sqrt(ss**2 + st**2/k)/np.sqrt(sj**2 + ss**2 + st**2/k)
P(f"design ratio (3-trial means) 8/6/10: {ratio(8,6,10):.3f}; recommended 12/4/10: {ratio(12,4,10):.3f}")
for st in (3, 5):
    P(f"implied session SD if trial SD {st}: {np.sqrt(np.median(sem)**2 - st**2/3):.2f}")
P(f"max trial SD (sess 0): median SEM {np.median(sem)*np.sqrt(3):.2f}; max SEM {sem.max()*np.sqrt(3):.2f}")

P("\n== 3. Analytic power: FC nct + FC Monte Carlo + repo SampleSize.power ==")
sys.path.insert(0, '/workspace/fc_check/powersim_r1/tree/src')
from emg_onset_lead.stats import SampleSize
DET = 2.9; EFF = 6.0; NS, NT = 3, 10
def sdm(sj, ss, st): return np.sqrt(sj**2 + ss**2/NS + (st**2 + DET**2)/(NS*NT))
def pw(sj, ss, st, n):
    s = sdm(sj, ss, st); df = n-1
    return stats.nct.sf(stats.t.isf(0.05, df), df, EFF*np.sqrt(n)/s)
def nreq(sj, ss, st):
    n = 2
    while pw(sj, ss, st, n) < 0.8: n += 1
    return n
rng = np.random.default_rng(20261122)
def mc(sj, ss, st, n, R=40000, true=74.67, gate=68.67):
    # full 3-level generation, trial-level detector noise, gate = t lower bound on subject means (as LeadStats)
    subj = rng.normal(0, sj, (R, n, 1, 1)); sess = rng.normal(0, ss, (R, n, NS, 1))
    tr = rng.normal(0, np.sqrt(st**2 + DET**2), (R, n, NS, NT))
    smeans = (true + subj + sess + tr).mean(axis=(2, 3))
    m = smeans.mean(1); se = smeans.std(1, ddof=1)/np.sqrt(n)
    lb = m - stats.t.ppf(0.95, n-1)*se
    return (lb > gate).mean()
grid = [("current 8/6/10", 8, 6, 10, 0.821, 16), ("recommended 12/4/10", 12, 4, 10, 0.582, 28),
        ("low 8/2.5/5", 8, 2.5, 5, 0.874, 14), ("high 20/6/20", 20, 6, 20, 0.297, 75),
        ("sess 4.9", 8, 4.9, 10, 0.838, 15), ("trial 1.4", 8, 6, 1.4, 0.835, 15), ("trial 20", 8, 6, 20, 0.780, 17), ("trial 30", 8, 6, 30, 0.718, 20)]
res = []
for lab, a, b, c, rep_p, rep_n in grid:
    s = sdm(a, b, c); p = pw(a, b, c, 16); n = nreq(a, b, c)
    within = b**2 + (c**2 + DET**2)/NT  # variance of one session mean
    prepo = SampleSize.power(a**2, within, EFF, 0.05, 16, NS)
    nrepo = SampleSize.required_subjects(a**2, within, EFF, 0.05, 0.8, NS)
    pmc = mc(a, b, c, 16)
    se_mc = np.sqrt(pmc*(1-pmc)/40000)
    P(f"{lab:22s} SDm {s:6.2f} FC-nct {p:.3f} repo {prepo:.3f} MC {pmc:.3f}±{se_mc:.3f} | n80 FC {n} repo {nrepo} | report {rep_p} / {rep_n} "
      f"{'OK' if abs(round(p,3)-rep_p)<1e-9 and n==rep_n else 'MISMATCH'}")
    res.append((lab, p, prepo, pmc, n, nrepo))
s0 = sdm(8, 6, 10)
P(f"variance shares 8/6/10: subj {64/s0**2:.3f} sess {12/s0**2:.3f} trial+det {(100+DET**2)/30/s0**2:.3f}")
# detector bias sensitivity (FC r1 bias -0.26 / -1.39 ms at 10/20 ms rise)
for b in (0.26, 1.39):
    s = sdm(12, 4, 10); df = 15
    P(f"recommended 12/4/10 with detector bias -{b}: power {stats.nct.sf(stats.t.isf(0.05, df), df, (EFF-b)*4/s):.3f}")
# false pass at true = gate
P(f"MC false pass at true=gate, 12/4/10, n16: {mc(12,4,10,16,true=68.67):.4f}")
# double-counting check: if published one-session between-subject SD (12) already contains session var
P(f"pure subject SD if one-session SD 12 includes session 4 / 6: {np.sqrt(144-16):.2f} / {np.sqrt(144-36):.2f}")
