#!/bin/bash
# usage: merge6_methods.sh <repo> <main-ref> <ref10> <ref11> <ref12>
# Simulates GitHub squash-merge and rebase-merge (cherry-pick of each PR commit) in all 6 orders.
cd "$1"; MAIN=$2; declare -A R=([10]=$3 [11]=$4 [12]=$5)
for method in squash rebase; do
for o in "10 11 12" "10 12 11" "11 10 12" "11 12 10" "12 10 11" "12 11 10"; do
  set -- $o; name="mt-$method-$1-$2-$3"
  git checkout -q -B "$name" "$MAIN"; res=OK
  for p in $o; do
    if [ $method = squash ]; then
      if ! git merge -q --squash "${R[$p]}" >/dev/null 2>&1; then
        res="CONFLICT at #$p: $(git diff --name-only --diff-filter=U | tr '\n' ' ')"; git reset -q --hard; break; fi
      git commit -q -m "squash #$p"
    else
      for c in $(git rev-list --reverse --no-merges "$MAIN".."${R[$p]}"); do
        if ! git cherry-pick --allow-empty "$c" >/dev/null 2>&1; then
          res="CONFLICT at #$p commit ${c:0:7}: $(git diff --name-only --diff-filter=U | tr '\n' ' ')"; git cherry-pick --abort; break 2; fi
      done
    fi
  done
  echo "$method order #$1,#$2,#$3: $res tree=$(git rev-parse --short HEAD^{tree})"
done; done
git checkout -q --detach "$MAIN"
