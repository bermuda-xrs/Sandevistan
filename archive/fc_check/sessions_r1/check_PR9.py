"""FC independent check of PR #9 (B-A15 test plan) at head 58cce8d. SYNTHETIC drop model.
Own ODE (solve_ivp DOP853, piecewise at torque breakpoints, brentq on dense output), own statistics
(scipy binom/beta/betabinom, exact enumeration), units via pint. Inputs: project files
(PR9_inputs.json dumped from /workspace/exo/calc_SN5.py by dump_PR9_inputs.py; benchC_rules_out.json).
Nothing is imported from the PR."""
import json, math, itertools
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import binom, beta, betabinom, norm, multivariate_normal
import pint
U = pint.UnitRegistry(); Q = U.Quantity
I = json.load(open("/workspace/fc_check/sessions_r1/PR9_inputs.json"))
O = json.load(open("/workspace/exo/benchC_rules_out.json"))
k = O["revD"]["k_hi"]; T0 = min(O["chain_nom"]["T_cl_lim"], O["chain_nom"]["cap"], 10.0/k); CAP = O["chain_nom"]["cap"]
g = Q(9.80665, "m/s^2")
# human parts (P0) and device remainder (R0 minus human) -> J, G and the human/device split
L, com, rg, ho, po = I["P0_L_fa"], I["P0_com_fa"], I["P0_rg_fa"], I["P0_hand_off"], I["P0_pay_off"]
parts = [(I["R0_m_fa"], com*L, rg*L), (I["R0_m_h"], L+ho, 0.0), (I["P0_m_pay"], L+po, 0.0)]
Jh = sum(m*(r*r+q*q) for m, r, q in parts); Mrh = sum(m*r for m, r, _ in parts)
Jtot, Mrtot = I["J"], I["Mr"]; Jd, Mrd = Jtot - Jh, Mrtot - Mrh
G = (Q(Mrtot, "kg*m")*g).to("N*m").magnitude; Gh = (Q(Mrh, "kg*m")*g).to("N*m").magnitude; Gd = G - Gh
HOLD = G - k*T0
print(f"k {k:.6f} T0 {T0:.6f} cap {CAP:.6f}  J {Jtot:.6f} (human {Jh:.6f}, device {Jd:.6f})  G {G:.4f} (human {Gh:.4f})  kT0 {k*T0:.4f}  nominal hold {HOLD:.4f} N*m")
TD = {"estop": 0.0, "comm": 3e-3, "emg": 50e-3}
STO = {"estop": (0.148, 0.150, 0.160), "comm": (0.142, 0.150, 0.160), "emg": (None,)}
RATES = {"b": {"estop": 20.0, "comm": 20.0, "emg": 50.0}, "iv": {"estop": 19.0, "comm": 19.0}}

def sim(path, r, sto, hold=0.0, J=Jtot, GG=G, kk=k, TT=T0, extra=0.0, lag=0.0, tend=0.40, free=False, drive=0.0):
    """phi = drop angle (rad, + down). phi'' = (GG cos phi + extra + drive - kk*T(t) - hold)/J. Returns dense piecewise."""
    td = TD[path] + lag if path else 0.0
    def T(t):
        if free: return 0.0
        if sto is not None and t >= sto: return 0.0
        return TT if t < td else max(TT - r*(t - td), 0.0)
    bps = sorted({0.0, tend} | {b for b in ((td, td + TT/r, sto) if path else ()) if b is not None and 0 < b < tend})
    y = [0.0, 0.0]; segs = []
    for a, b in zip(bps[:-1], bps[1:]):
        f = lambda t, x: [x[1], (GG*math.cos(x[0]) + extra + drive - kk*T(t) - hold)/J]
        s = solve_ivp(f, (a, b), y, method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True); segs.append(s); y = s.y[:, -1]
    def ev(t, i): 
        for s in segs:
            if s.t[0] <= t <= s.t[-1]: return s.sol(t)[i]
    return (lambda t: math.degrees(ev(t, 0))), (lambda t: math.degrees(ev(t, 1)))
def cross(d, ang=10.0, lo=0.05, hi=0.40):
    return brentq(lambda t: d(t) - ang, lo, hi, xtol=1e-14)

print("\n== 1. window (hold 0) over all cells ==")
cells = []
for opt, rr in RATES.items():
    for path, r0 in rr.items():
        for f in (0.95, 1.0, 1.05):
            for s in STO[path]:
                cells.append((opt, path, round(r0*f, 4), s))
print("distinct cell types:", len(cells), " (b):", sum(c[0] == "b" for c in cells), " (iv):", sum(c[0] == "iv" for c in cells))
phys = {(p, r, s) for _, p, r, s in cells}; print("physically distinct (path, rate, STO):", len(phys), "-> duplicated between (b) and (iv):", len(cells) - len(phys))
HOLDS = (0.0, HOLD/2, HOLD)
X = {}; SPD = {}
for c in cells:
    for h in HOLDS:
        d, v = sim(c[1], c[2], c[3], hold=h); t = cross(d); X[c + (round(h, 4),)] = t*1e3; SPD[c + (round(h, 4),)] = v(t)
x0 = {c: X[c + (0.0,)] for c in cells}
bmin = min((v, c) for c, v in x0.items() if c[0] == "b"); ivmin = min((v, c) for c, v in x0.items() if c[0] == "iv")
print(f"(b) earliest hold-0 crossing {bmin[0]:.4f} ms at {bmin[1]};  (iv) earliest {ivmin[0]:.4f} ms at {ivmin[1]}")
for c in [("b","comm",21.0,0.142), ("b","emg",52.5,None), ("iv","comm",19.95,0.142), ("b","estop",21.0,0.148)]:
    print(f"  {c}: {x0[c]:.4f} ms")
gov = ("b", "estop", 21.0, 0.148)
d, v = sim("estop", 21.0, 0.148); tg = cross(d)
print(f"governing: margin {tg*1e3-200:.4f} ms; drop@200 {d(0.2):.4f} deg; speed at 10 deg {v(tg):.2f} deg/s")
print(f"all 117 cells: min crossing {min(X.values()):.4f}  slowest speed at 10 deg {min(SPD.values()):.2f}  fastest {max(SPD.values()):.2f} deg/s")
print(f"max drop at 200 ms over 117 cells: {max(sim(p, r, s, hold=h)[0](0.2) for (_, p, r, s, h) in [c + (h,) for c in cells for h in HOLDS]):.4f} deg")
print("table spot checks (hold 0/0.149/0.297):", [round(X[("iv","comm",19.95,0.142,round(h,4))], 2) for h in HOLDS], [round(X[("b","emg",47.5,None,round(h,4))], 2) for h in HOLDS])
# sensitivities at the governing cell
def tcross(**kw): dd, _ = sim("estop", kw.pop("r", 21.0), kw.pop("sto", 0.148), **kw); return cross(dd)*1e3
print(f"G +1%: {tcross(GG=G*1.01)-tg*1e3:+.3f} ms; J +1%: {tcross(J=Jtot*1.01)-tg*1e3:+.3f} ms; ramp +1%: {tcross(r=21.21)-tg*1e3:+.3f} ms; STO -1 ms: {tcross(sto=0.147)-tg*1e3:+.3f} ms")
print(f"+-5% of G = {0.05*G:.3f} N*m ({0.05*G/HOLD:.2f} x hold); of human G = {0.05*Gh:.3f} N*m ({0.05*Gh/HOLD:.2f} x hold)")
# S7-input window: relaxed hold and nominal hold, nominal STO/rate corners; where 203.72 sits
print(f"S7 hold-0 nominal corners: estop {x0[('b','estop',20.0,0.15)]:.2f}, comm {x0[('b','comm',20.0,0.15)]:.2f}, emg {x0[('b','emg',50.0,None)]:.2f}; +5% corners {x0[('b','estop',21.0,0.148)]:.2f} / {x0[('b','comm',21.0,0.142)]:.2f}")

print("\n== 2. flip values at the governing cell (crossing -> 200.000 ms) ==")
def flip(fun, lo, hi): return brentq(lambda z: fun(z) - 200.0, lo, hi, xtol=1e-12)
fm = flip(lambda s: tcross(J=Jd + s*Jh, GG=Gd + s*Gh), 1.0, 1.1); print(f"human-side mass x{fm:.5f} ({(fm-1)*100:+.3f} %)")
fT = flip(lambda s: tcross(TT=T0*s), 0.9, 1.0); print(f"clamp T0 x{fT:.5f} ({(fT-1)*100:+.3f} %)")
fk = flip(lambda s: tcross(kk=k*s), 0.9, 1.0); print(f"k x{fk:.5f} ({(fk-1)*100:+.3f} %)")
fJ = flip(lambda s: tcross(J=Jtot*s), 0.9, 1.0); print(f"J x{fJ:.5f} ({(fJ-1)*100:+.3f} %)")
fo = flip(lambda e: tcross(extra=e), 0.0, 0.5); print(f"downward offset {fo:.4f} N*m")
print(f"lag flip = margin {tg*1e3-200:.4f} ms")
h = 1e-4
dG = (tcross(GG=G*(1+h)) - tcross(GG=G*(1-h)))/(2*h*100); dJ = (tcross(J=Jtot*(1+h)) - tcross(J=Jtot*(1-h)))/(2*h*100)
dk = (tcross(kk=k*(1+h)) - tcross(kk=k*(1-h)))/(2*h*100); dE = (tcross(extra=1e-4) - tcross(extra=-1e-4))/2e-4
print(f"local slopes: G {dG:.4f} ms/%, J {dJ:.4f} ms/%, k {dk:.4f} ms/%, offset {dE:.3f} ms/(N*m)")
print(f"implied calibration at 0.125 ms each: G +-{0.125/abs(dG):.4f} % (= {0.125/abs(dG)/100*G:.5f} N*m), J +-{0.125/abs(dJ):.3f} %, k +-{0.125/abs(dk):.4f} %, net torque +-{0.125/abs(dE):.5f} N*m")

print("\n== 3. timing budget ==")
margin = Q(tg*1e3 - 200, "ms"); budget = 0.10*margin
Ts = 0.40*budget; fs_min = (1/Ts).to("kHz"); fs = math.ceil(fs_min.magnitude/5)*5
per = (1/Q(fs, "kHz")).to("ms"); trig, rel, enc, ang = 0.10*budget, 0.20*budget, 0.10*budget, 0.10*budget
vslow = Q(min(SPD.values()), "deg/s"); ang_res_req = (vslow*ang).to("deg")
lsb = Q(360/2**17, "deg"); t_ang = (lsb/vslow).to("ms")
Ut = per + trig + rel + enc + t_ang
print(f"margin {margin:.4f}; budget {budget:.4f}; sampling >= {fs_min:.2f} -> {fs} kHz (period {per:.4f}); trigger {trig:.4f}, release {rel:.4f}, enc {enc:.4f}")
print(f"angle res req {ang_res_req:.5f} (slowest {vslow:.2f}); 17-bit LSB {lsb:.5f} -> {t_ang:.4f}; 16-bit LSB {360/2**16:.5f} deg")
print(f"U_t {Ut:.4f} vs budget {budget:.4f}; headroom {budget-Ut:.4f};  RSS alternative {math.sqrt(sum(x.magnitude**2 for x in (per,trig,rel,enc,t_ang))):.4f} ms")
vg = Q(v(tg), "deg/s"); au = (lsb + vg*(Ut - t_ang)).to("deg"); print(f"angle uncertainty {au:.4f} (gov speed {vg:.2f}); 10 - au = {10-au.magnitude:.4f}; 200 + U_t = {200+Ut.magnitude:.4f}")
print(f"window width {203.7165-201.9048:.4f} ms; 1/10 = {(203.7165-201.9048)/10:.4f}")
print(f"counts per sample at gov speed: {(vg*per/lsb).to('dimensionless'):.2f}")
n_d = (norm.ppf(0.975)*0.15/0.1)**2; print(f"dummy n per cell (1.96*0.15/0.1)^2 = {n_d:.3f}; matrix {len(cells)*3} cells x 10 = {len(cells)*30} drops = {len(cells)*30/60:.2f} h at 1 min")

print("\n== 4. rig: absorber, stops, guard (pint) ==")
Jq = Q(Jtot, "kg*m^2"); r_c = Q(0.20, "m"); stroke = Q(10, "deg").to("rad")
def run(drive=0.0, free=True, hold=0.0, up=False):
    sgn = -1 if up else 1
    f = lambda t, x: [x[1], sgn*(sgn*G*math.cos(x[0]) + drive - hold)/Jtot] if not up else [x[1], (drive + hold - G*math.cos(x[0]))/Jtot]
    s = solve_ivp(f, (0, 1.0), [0, 0], method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True)
    dd = lambda t: math.degrees(s.sol(t)[0]); t15 = brentq(lambda t: dd(t) - 15, 1e-4, 1.0); t10 = brentq(lambda t: dd(t) - 10, 1e-4, 1.0)
    return t10, t15, math.degrees(s.sol(t15)[1])
for lab, drv in (("free fall (device lost)", 0.0), ("device driving down at cap", k*CAP)):
    t10, t15, w = run(drive=drv)
    KE = (0.5*Jq*Q(math.radians(w), "rad/s")**2).to("J")
    Wg = Q(G*(math.sin(math.radians(25)) - math.sin(math.radians(15))), "J"); Wd = Q(drv, "N*m")*stroke/U.rad
    Etot = KE + Wg + Wd; Tid = (Etot/(stroke/U.rad)).to("N*m")
    print(f"{lab}: 10deg {t10*1e3:.1f} ms, 15deg {t15*1e3:.1f} ms, {w:.1f} deg/s; KE {KE:.3f}; +gravity {Wg:.3f} +device {Wd.to('J'):.3f} = {Etot:.3f}; ideal {Tid:.2f}; x1.5 {1.5*Tid:.2f}; at 0.2 m {(1.5*Tid/r_c).to('N'):.1f}; static end load {drv + G*math.cos(math.radians(25)):.2f} N*m")
# upper stop: device drives UP at cap, user hold nominal (also: hold 0)
for hh in (HOLD, 0.0):
    f = lambda t, x: [x[1], (k*CAP + hh - G*math.cos(x[0]))/Jtot]
    s = solve_ivp(f, (0, 1.0), [0, 0], method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True)
    t15 = brentq(lambda t: math.degrees(s.sol(t)[0]) - 15, 1e-3, 1.0); w = math.degrees(s.sol(t15)[1])
    KE = 0.5*Jtot*math.radians(w)**2
    Wnet = (k*CAP + hh)*math.radians(10) - G*(math.sin(math.radians(25)) - math.sin(math.radians(15)))
    print(f"upper stop (+15 deg), up at cap, hold {hh:.3f}: t {t15*1e3:.1f} ms, {w:.1f} deg/s, KE {KE:.3f} J; KE+net work over 10 deg stroke {KE+Wnet:.3f} J -> ideal {(KE+Wnet)/math.radians(10):.2f} N*m; KE/stroke {KE/math.radians(10):.2f} N*m")
print(f"torque trip 1.1*kT0 = {1.1*k*T0:.3f} N*m; device cap at arm k*cap = {k*CAP:.3f} N*m")
tip = L + po + 0.05; print(f"tip radius {tip:.3f} m; guard {tip+0.025:.3f} m; arc 65..115 deg at tip {tip*math.radians(50)*1e3:.1f} mm; 65..125 (upper stop + 10 deg stroke) {tip*math.radians(60)*1e3:.1f} mm; 55..115 (lower stop + stroke) {tip*math.radians(60)*1e3:.1f} mm")
d15 = [(cross(sim(p, r, s, hold=h)[0], 15.0, 0.05, 0.40)*1e3, (p, r, s, h)) for (_, p, r, s) in cells for h in HOLDS]
print(f"earliest 15 deg crossing over cells {min(d15)[0]:.2f} ms; gov cell 15deg - 10deg = {cross(d,15.0)*1e3 - tg*1e3:.2f} ms; speed at 15 deg gov {v(cross(d,15.0)):.1f} deg/s")

print("\n== 5. zero-failure sample size and drop rules ==")
n0 = next(n for n in range(1, 200) if 0.95**n <= 0.05); print(f"smallest n with 0.95^n<=0.05: {n0}; 0.95^59 {0.95**59:.5f}; 0.95^58 {0.95**58:.5f}")
for c in (1, 2): print(f"c={c}: smallest n {next(n for n in range(1,400) if binom.cdf(c, n, 0.05) <= 0.05)}; size {binom.cdf(c, next(n for n in range(1,400) if binom.cdf(c, n, 0.05) <= 0.05), 0.05):.5f}")
for x in (1, 2): print(f"CP upper (one-sided 95%) {x}/59 = {beta.ppf(0.95, x+1, 59-x):.5f}")
p = 0.05; fp2 = binom.pmf(0, 59, p) + binom.pmf(1, 59, p)*binom.pmf(0, 34, p)
fp3 = fp2 + binom.pmf(1, 59, p)*binom.pmf(1, 34, p)*binom.pmf(0, 31, p) + binom.pmf(2, 59, p)*binom.pmf(0, 65, p)
print(f"post-hoc extension false pass 59->93: {fp2:.4f}; 59->93->124: {fp3:.4f}; retest x2 {1-(1-0.95**59)**2:.4f} x3 {1-(1-0.95**59)**3:.4f}")
# registered 3-look 59/149/273 (c 0/1/2)
def seq(ns, cs, pp):
    dist = {0: 1.0}; prev = 0; Ppass = 0.0
    for n, c in zip(ns, cs):
        new = {}
        for x, w in dist.items():
            for y in range(0, n - prev + 1):
                if x + y > cs[-1]: break
                new[x+y] = new.get(x+y, 0) + w*binom.pmf(y, n-prev, pp)
        Ppass += sum(w for x, w in new.items() if x <= c); dist = {x: w for x, w in new.items() if x > c}; prev = n
    return Ppass
print(f"registered 59/149/273: size {seq((59,149,273),(0,1,2),0.05):.7f}; at 0.20 {seq((59,149,273),(0,1,2),0.20):.2e}")
print("\nP(pass) sweep, independent:")
for pp in (0.001, 0.0038, 0.01, 0.0117, 0.02, 0.05, 0.10, 0.20, 0.33, 0.4347, 0.4795):
    print(f"  p {pp:.4f}: c0/59 {binom.cdf(0,59,pp):.3e}  c1/93 {binom.cdf(1,93,pp):.3e}  c2/124 {binom.cdf(2,124,pp):.3e}")
print(f"p for 80% pass {1-0.8**(1/59):.5f}; for 50% {1-0.5**(1/59):.5f}")

print("\n== 6. clustering: design effect, beta-binomial, worst-case two-point ==")
def subj(m, icc, n=59): return math.ceil(n*(1 + (m-1)*icc)/m - 1e-12)
for icc in (0, .05, .1, .2, .3, .5, .8, 1): print(f"  ICC {icc}: subjects m=10 {subj(10, icc)}  m=2 {subj(2, icc)} m=5 {subj(5, icc)} m=20 {subj(20, icc)}")
print(f"ICC at which 330 trials (33x10) has n_eff < 59: {brentq(lambda r: 330/(1+9*r) - 59, 0, 1):.4f}")
def p0_bb(m, icc, pp):
    if icc == 0: return (1-pp)**m
    if icc >= 1: return 1-pp
    ab = (1-icc)/icc; return betabinom.pmf(0, m, pp*ab, (1-pp)*ab)
def p0_two(m, icc, pp):  # support {0, q}: mean pp, var icc*pp(1-pp)  -> most favourable to zero events (convexity)
    q = pp + icc*(1-pp); f = pp/q; return 1 - f + f*(1-q)**m
def bestcase_numeric(m, icc, pp):  # check two-point is max of E[(1-X)^m] by scanning 2-point supports {a,b}
    best = 0; var = icc*pp*(1-pp)
    for a in np.linspace(0, pp, 201):
        # b from mean/var: w*a+(1-w)*b=pp, w*a^2+(1-w)*b^2 = var+pp^2
        if abs(pp - a) < 1e-12: continue
        b = pp + var/(pp - a)
        if b > 1 + 1e-12: continue
        w = (b - pp)/(b - a); val = w*(1-a)**m + (1-w)*(1-b)**m; best = max(best, val)
    return best
print(" ICC  DE   subj(DE) subj(bb) subj(worst) FP(plan size,worst) FP(bb)")
for icc in (0, .05, .1, .2, .3, .5, .8, 1):
    s = subj(10, icc)
    sbb = next(S for S in range(1, 200) if p0_bb(10, icc, .05)**S <= .05); sw = next(S for S in range(1, 200) if p0_two(10, icc, .05)**S <= .05)
    print(f" {icc:4} {1+9*icc:4.2f} {s:4d} {sbb:6d} {sw:8d}   {p0_two(10, icc, .05)**s:.4f}  {p0_bb(10, icc, .05)**s:.4f}   (scan check {bestcase_numeric(10, icc, .05):.6f} vs {p0_two(10, icc, .05):.6f})")
# largest m for which DE sizing is enough under worst case for every ICC on 0.01 grid
bad = None
for m in range(1, 80):
    if any(p0_two(m, r, .05)**subj(m, r) > 0.05 + 1e-12 for r in np.round(np.arange(0, 1.0001, 0.01), 2)): bad = m; break
print(f"first m where DE sizing fails (worst case, ICC grid 0.01): {bad}")
print(f"undersized: 6 subjects x10, true ICC 0.5: FP bb {p0_bb(10, .5, .05)**6:.4f}, worst {p0_two(10, .5, .05)**6:.4f}; at p=0.20: best case {p0_two(10, .5, .2)**6:.4f}")
print(f"drop within one subject's 10 trials at p .20/.33: ICC0 {1-(0.8)**10:.3f}/{1-0.67**10:.3f}; ICC0.5 bb {1-p0_bb(10,.5,.2):.3f}/{1-p0_bb(10,.5,.33):.3f}; two subjects ICC .5 bb {1-p0_bb(10,.5,.2)**2:.4f}/{1-p0_bb(10,.5,.33)**2:.4f}")
# catch-time ICC -> drop ICC at 5% (bivariate normal threshold)
z = norm.ppf(0.95)
for r in (0.25, 0.5, 0.75, 0.9):
    p11 = multivariate_normal(mean=[0, 0], cov=[[1, r], [r, 1]]).cdf([-z, -z]); print(f"  catch ICC {r}: drop ICC {(p11 - .05**2)/(.05*.95):.3f}")

print("\n== 7. feasibility: max P(pass) over every option in the plan, true p 0.20-0.33 ==")
rows = []
plans = [(0, 59), (1, 93), (2, 124)]
for pp in (0.20, 0.33):
    rows.append((binom.cdf(0, 59, pp), f"indep c0 n59 p{pp}")); rows.append((binom.cdf(1, 93, pp), f"indep c1 p{pp}")); rows.append((binom.cdf(2, 124, pp), f"indep c2 p{pp}"))
    rows.append((seq((59,149,273),(0,1,2),pp), f"registered ext p{pp}"))
    for m in (1, 2, 5, 10, 20):
        for icc in (0, .05, .1, .2, .3, .5, .8, 1):
            S = subj(m, icc); rows.append((p0_two(m, icc, pp)**S, f"c0 m{m} ICC{icc} S{S} best p{pp}")); rows.append((p0_bb(m, icc, pp)**S, f"c0 m{m} ICC{icc} bb p{pp}"))
rows.sort(reverse=True)
for r in rows[:5]: print(f"  {r[0]:.3e} {r[1]}  (1/x = {1/r[0]:,.0f})")
print("  sweep (1-p)^59:", ", ".join(f"p={pp}: {(1-pp)**59:.2e}" for pp in (0.05, 0.10, 0.15, 0.20, 0.25, 0.33, 0.40, 0.48)))

print("\n== 8. catch-time model probabilities (S7 inputs) ==")
slope = (170-193)/2; ext = 193 + slope*(HOLD - 1); ext0 = 193 + slope*(0 - 1)
print(f"PRU09 extrapolation: nominal hold {ext:.2f} ms, zero hold {ext0:.2f} ms")
for lab, mu in (("nominal-hold mean", ext), ("zero-hold mean", ext0)):
    print(f"  {lab}: P(> b edge 201.9048) {1-norm.cdf(201.9048, mu, 16):.4f}; P(> iv edge 203.7165) {1-norm.cdf(203.7165, mu, 16):.4f}")
print(f"  FC range at nominal-hold crossings: {[round(1-norm.cdf(x, ext, 16),4) for x in (208.31, 214.63)]}")
for nm, (mu, sd) in {"rev1": (193, 16), "rev3": (170, 22), "exc1.25": (178, 22), "exc2.5": (184, 15)}.items():
    pp = 1 - norm.cdf(201.9048, mu, sd); print(f"  {nm}: P(drop) {pp:.4f}, P(0/59) {(1-pp)**59:.2e}")
print(f"mean for 5% at b edge: {201.9048 - norm.ppf(.95)*16:.2f}; for p=0.38%: {201.9048 - norm.ppf(1-0.0038)*16:.2f}; crossing needed at FC mean for 5%: {ext + norm.ppf(.95)*16:.2f}, for 0.38%: {ext + norm.ppf(1-0.0038)*16:.2f}")
