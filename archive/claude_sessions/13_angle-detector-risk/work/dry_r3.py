import sys, json, copy
sys.path.insert(0, '/workspace/sv-angle/scripts')
import numpy as np
import angle_detector_risk as a
R = json.load(open('/workspace/claude_sessions/13_angle-detector-risk/work/r2_results_backup.json'))
trajs = {}
for Th in a.T_ARREST:
    trajs[(Th, 0.0)] = a.simulate(a.t_on_for_peak(10.0, Th), Th)
a.exact_worst.__defaults__ = (a.FS_REQ, a.Q_REQ, a.Q_REQ, a.ENC_LAT_S, 101, 24, True, False)
d = list(a.budget_two_channel.__defaults__); d[0] = 4000; a.budget_two_channel.__defaults__ = tuple(d)
orig = a.clean_pool
a.clean_pool = lambda t, r, two, per, lim: orig(t, r, two, 100, lim)
ss = np.random.SeedSequence(5)
R['r3'] = a.round3(lambda: np.random.default_rng(ss.spawn(1)[0]), trajs)
R = a._jsonable(R); a.derive(R)
doc = a.render(R, a.TEMPLATE.read_text())
open('/workspace/claude_sessions/13_angle-detector-risk/work/dry_doc.md', 'w').write(doc)
print('rendered', len(doc), '{{' in doc)
