#!/bin/bash
# FC round 3: prove PR #9's threshold files and constants are untouched by PR #14 (main 0700330, 38b65ed, 6c7069e, 335d4e58).
cd /workspace/fc_check/sessions_r1/src_PR14_r3/repo
F=$(git diff --name-only a7b41e0^1 a7b41e0)   # the 5 files PR #9 added
echo "PR #9 files: $F" | tr '\n' ' '; echo
for c in origin/main 335d4e58 afafe8b 38b65ed 6c7069e; do echo "== $c"; for f in $F; do echo "  $f $(git rev-parse -q --verify $c:$f || echo ABSENT)"; done; done
echo "== files touched by PR #14 (afafe8b..6c7069e):"; git diff --name-only afafe8b 6c7069e
echo "== overlap with PR #9 files:"; comm -12 <(git diff --name-only afafe8b 6c7069e | sort) <(echo "$F" | sort) | sed 's/^/  /'; echo "  (end)"
echo "== merged tree main+PR14 (001ce42) vs main on PR #9 files:"; git -C ../merge14 diff --stat origin/main HEAD -- $F; echo "  rc $? (empty = identical)"
echo "== PR #9 budget constants vs PR #14 hard-coded constants"
for c in origin/main 335d4e58; do git show $c:docs/ba15_numbers.json | python3 -c "import json,sys;b=json.load(sys.stdin)['syn']['hw']['budget'];print('  $c', b['u_t_ms'], b['ang_unc_deg'], b['w10_min'], b['fs_khz'], b['bits'], b['enc_lat_ms'])"; done
for c in 38b65ed 6c7069e; do echo "  $c: $(git show $c:scripts/angle_detector_risk.py | grep -E '^(U_T_S|GUARD_DEG|FS_REQ|BITS_REQ|W10_MIN_PR9) =' | tr '\n' ' ')"; done
echo "== 38b65ed..6c7069e diff lines touching these constants:"; git diff 38b65ed 6c7069e -- scripts/angle_detector_risk.py | grep -E '^[-+](U_T_S|GUARD_DEG|FS_REQ|BITS_REQ|Q_REQ|ENC_LAT_S|TRIG_SKEW_S|REL_SKEW_S) ' ; echo "  (end)"
