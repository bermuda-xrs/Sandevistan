import sys, time, json
sys.path.insert(0, '/workspace/sv-angle/scripts')
import numpy as np
import angle_detector_risk as a
a.N_R2, a.N_SENS, a.N_BUDGET = 100, 100, 10000
a.exact_single_channel.__defaults__ = (101, 51)
t = time.time()
trajs = {}
for Th in a.T_ARREST:
    for dl in (0.0, 0.01, -0.05):
        trajs[(Th, dl)] = a.simulate(a.t_on_for_peak(10 + dl, Th), Th)
ss = np.random.SeedSequence(1)
R = a._jsonable(a.round2(lambda: np.random.default_rng(ss.spawn(1)[0]), trajs))
print('sec', time.time() - t)
json.dump(R, open('/workspace/claude_sessions/13_angle-detector-risk/work/smoke_r2.json', 'w'), indent=1)
print(json.dumps(R['budget'], indent=0)[:1500])
for k, v in R['faults'].items(): print(k, {kk: (vv['p'] if isinstance(vv, dict) else vv) for kk, vv in v.items()})
print(R['clean']); print(R['run_sep']); print(R['exact'])
for k, v in R['stuck_sens'].items(): print(k, v if not isinstance(v, dict) else {kk: (vv['p'] if isinstance(vv, dict) else vv) for kk, vv in v.items()})
print(R['jp_peak_err'])
