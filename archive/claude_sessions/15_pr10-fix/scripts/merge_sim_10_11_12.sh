#!/bin/bash
# Merge simulation: new PR #10 head vs #11/#12 heads (from FC's read-only clones), all 6 orders onto
# origin/main. Scratch clone only; no pushes. Usage: merge_sim_10_11_12.sh <pr10-sha>
set -u
S=/workspace/claude_sessions/15_pr10-fix; R=$S/merge_scratch; FC=/workspace/fc_check/sessions_r1
rm -rf $R; git clone -q /workspace/sv-s2 $R; cd $R
git config user.email scratch@local; git config user.name scratch
git fetch -q /workspace/sv-s2 refs/heads/feat/dataset-rates:h10; [ "$(git rev-parse h10)" = "$(git -C /workspace/sv-s2 rev-parse "$1")" ] || { echo "h10 mismatch"; exit 1; }
for n in 11 12; do git fetch -q $FC/src_PR$n/repo prhead$n:h$n; done
git fetch -q /workspace/sv-s2 refs/remotes/origin/main:mainref
echo "main=$(git rev-parse --short mainref) h10=$(git rev-parse --short h10) h11=$(git rev-parse --short h11) h12=$(git rev-parse --short h12)"
for order in "10 11 12" "10 12 11" "11 10 12" "11 12 10" "12 10 11" "12 11 10"; do
  git checkout -q -f --detach mainref; st=""
  for n in $order; do
    if git merge -q --no-ff --no-edit h$n >/dev/null 2>&1; then st="$st #$n:clean"; else
      st="$st #$n:CONFLICT[$(git diff --name-only --diff-filter=U | tr '\n' ' ')]"; git merge --abort; fi
  done
  echo "order=$order ->$st tree=$(git rev-parse --short HEAD^{tree})"
done
echo "refine paragraph count: $(grep -c 'cuts the spread, not the bias' README.md); '0.14 ms' count: $(grep -c '0.14 ms' README.md); '0.17 ms' count: $(grep -c '0.17 ms' README.md)"
echo "refine_wait_sd.py identical across heads: $(for n in 10 11 12; do git show h$n:scripts/refine_wait_sd.py | sha256sum; done | sort -u | wc -l) distinct"
