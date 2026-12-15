#!/bin/bash
# FC merge simulation for open PRs #8-#13 (+ #14 FYI) onto current origin/main, in a scratch clone. No pushes.
# Pairwise merges, all 720 sequential orders of the six, rebase chains in 3 orders, and the test suite on the
# all-merged tree (numeric order + reverse). Uses git merge --no-ff --no-commit in throwaway worktrees.
set -u
H=/workspace/fc_check/sessions_r1; M=$H/merge_sim_r2; R=$M/repo
rm -rf $M; mkdir -p $M; git clone -q $H/src_PR10_r2/repo $R; cd $R
git config user.email fc@scratch; git config user.name fc-scratch
git fetch -q $H/src_PR10_r2/repo 'refs/remotes/pr/*:refs/heads/pr*' 'refs/remotes/origin/main:refs/heads/mainref'
declare -A EXP=([8]=e8c52e22 [9]=335d4e58 [10]=90493dc6 [13]=88e46e36 [14]=1df8a947)
echo "main: $(git rev-parse --short=10 mainref)"
for n in 8 9 10 11 12 13 14; do h=$(git rev-parse --short=10 pr$n); e=${EXP[$n]:-}
  echo "PR #$n head $h $( [ -n "$e" ] && { [[ $h == $e* ]] && echo '(matches brief)' || echo "(MISMATCH, brief $e)"; } ) merge-base-with-main $(git merge-base mainref pr$n | cut -c1-7) files: $(git diff --name-only mainref...pr$n | tr '\n' ' ')"; done
git worktree add -q --detach $M/wt mainref; cd $M/wt
domerge() { # $1 = PR number; returns 0 clean, 1 conflict (and records files)
  if git merge -q --no-ff --no-commit pr$1 >/dev/null 2>&1; then git commit -q --no-edit -m "m$1" >/dev/null 2>&1; return 0
  else CF="$(git diff --name-only --diff-filter=U | tr '\n' ' ')"; git merge --abort; return 1; fi; }
echo "== Pairwise (onto main)"
for a in 8 9 10 11 12 13 14; do for b in 8 9 10 11 12 13 14; do [ $a -lt $b ] || continue
  git checkout -q -f --detach mainref; st=""
  for n in $a $b; do if domerge $n; then st="$st #$n:clean"; else st="$st #$n:CONFLICT[$CF]"; fi; done
  echo "pair $a+$b ->$st tree=$(git rev-parse --short HEAD^{tree})"; done; done
echo "== All 720 orders of #8-#13 (onto main)"
python3 -c "import itertools;[print(*p) for p in itertools.permutations([8,9,10,11,12,13])]" > $M/orders.txt
: > $M/orders_result.txt
while read -r order; do git checkout -q -f --detach mainref; st=""
  for n in $order; do if domerge $n; then st="$st #$n:clean"; else st="$st #$n:CONFLICT[$CF]"; fi; done
  echo "order=$order ->$st tree=$(git rev-parse --short HEAD^{tree})" >> $M/orders_result.txt
done < $M/orders.txt
echo "orders run: $(wc -l < $M/orders_result.txt); with any CONFLICT: $(grep -c CONFLICT $M/orders_result.txt); distinct final trees: $(awk '{print $NF}' $M/orders_result.txt | sort -u | tr '\n' ' ')"
grep -E "order=(8 9 10 11 12 13|13 12 11 10 9 8) " $M/orders_result.txt
echo "== #14 on top of all six (numeric order)"
git checkout -q -f --detach mainref; for n in 8 9 10 11 12 13; do domerge $n; done; git branch -q -f all6 HEAD
if domerge 14; then echo "#14 onto all six: clean tree=$(git rev-parse --short HEAD^{tree})"; git branch -q -f all7 HEAD; else echo "#14 onto all six: CONFLICT[$CF]"; fi
git checkout -q -f --detach mainref; for n in 13 12 11 10 9 8; do domerge $n; done; git branch -q -f all6rev HEAD
echo "numeric vs reverse all-six trees: $(git rev-parse --short all6^{tree}) $(git rev-parse --short all6rev^{tree})"
echo "== Rebase chains onto main"
for order in "8 9 10 11 12 13" "13 12 11 10 9 8" "10 8 13 9 12 11"; do git checkout -q -f --detach mainref; st=""
  for n in $order; do git branch -q -f tmp$n pr$n
    if git rebase -q HEAD tmp$n >/dev/null 2>&1; then st="$st #$n:ok"; git checkout -q --detach tmp$n; else st="$st #$n:REBASE-CONFLICT"; git rebase --abort; fi; done
  echo "rebase-chain order=$order ->$st tree=$(git rev-parse --short HEAD^{tree})"; done
echo "== Trees for tests"
cd $R; git worktree add -q --detach $M/all6 all6; git worktree add -q --detach $M/all6rev all6rev
[ -n "$(git rev-parse -q --verify all7)" ] && git worktree add -q --detach $M/all7 all7
echo done
