import json, sys, time
sys.path.insert(0, '/workspace/sv-angle/scripts')
import angle_detector_risk as a
t = time.time()
R = a._jsonable(a.compute())
json.dump(R, open('/workspace/claude_sessions/13_angle-detector-risk/scratch_R.json', 'w'), indent=1, sort_keys=True)
print('seconds', time.time() - t)
