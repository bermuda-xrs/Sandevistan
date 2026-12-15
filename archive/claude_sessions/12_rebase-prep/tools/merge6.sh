#!/bin/bash
# usage: merge6.sh <repo> <main-ref> <ref10> <ref11> <ref12>
cd "$1"; MAIN=$2; declare -A R=([10]=$3 [11]=$4 [12]=$5)
for o in "10 11 12" "10 12 11" "11 10 12" "11 12 10" "12 10 11" "12 11 10"; do
  set -- $o; name="mt-$1-$2-$3"
  git checkout -q -B "$name" "$MAIN"; res=OK
  for p in $o; do
    if ! git merge -q --no-ff --no-edit -m "test merge #$p" "${R[$p]}" >/dev/null 2>&1; then
      res="CONFLICT at #$p: $(git diff --name-only --diff-filter=U | tr '\n' ' ')"; git merge --abort; break; fi
  done
  echo "order #$1,#$2,#$3: $res tree=$(git rev-parse --short HEAD^{tree})"
done
git checkout -q --detach "$MAIN"
