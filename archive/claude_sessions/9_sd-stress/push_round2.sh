#!/bin/bash
# Fix round 2 finish: normal push, PR body update, CI poll. Needs GITHUB_TOKEN in the environment. Never prints it.
set -u
[ -n "${GITHUB_TOKEN:-}" ] || { echo "GITHUB_TOKEN not set"; exit 1; }
cd /workspace/sv-sdstress || exit 1
H="Authorization: Basic $(printf "x-access-token:%s" "$GITHUB_TOKEN" | base64 -w0)"
git -c credential.helper= -c "http.extraheader=$H" push origin sim/sd-stress:sim/sd-stress || exit 1   # normal push, no force
HEAD=$(git rev-parse HEAD)
curl -s -X PATCH -H "Authorization: Bearer $GITHUB_TOKEN" https://api.github.com/repos/bermuda-xrs/Sandevistan/pulls/16 \
  -d @/workspace/claude_sessions/9_sd-stress/draft/pr_patch.json | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('PR',d['number'],'draft',d['draft'],'state',d['state'],'merged',d['merged'],'head',d['head']['sha'][:7])"
for i in $(seq 1 26); do
  R=$(curl -s -H "Authorization: Bearer $GITHUB_TOKEN" "https://api.github.com/repos/bermuda-xrs/Sandevistan/commits/$HEAD/check-runs" | python3 -I -c "
import json,sys
d=json.load(sys.stdin).get('check_runs',[])
print(' | '.join(f\"{c['name']}: {c['status']}/{c['conclusion']}\" for c in d), '|| pending' if (not d or any(c['status']!='completed' for c in d)) else '')")
  echo "$R" | grep -q pending || break; sleep 10
done
echo "head $HEAD"; echo "$R"
