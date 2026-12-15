#!/bin/bash
# FC merge simulation for PRs #10/#11/#12 in a scratch clone. No pushes. Onto main afafe8b and onto merge-base 504c035.
set -u
H=/workspace/fc_check/sessions_r1; M=$H/merge_sim; R=$M/repo
rm -rf $R; git clone -q $H/src_PR10/repo $R; cd $R
git config user.email fc@scratch; git config user.name fc-scratch
for n in 10 11 12; do git fetch -q $H/src_PR$n/repo prhead$n:h$n; done
git fetch -q $H/src_PR10/repo refs/remotes/origin/main:mainref
for base in mainref 504c035; do
 for order in "10 11 12" "10 12 11" "11 10 12" "11 12 10" "12 10 11" "12 11 10"; do
  git checkout -q -f --detach $base; st=""
  for n in $order; do
    if git merge -q --no-ff --no-edit h$n >/dev/null 2>&1; then st="$st #$n:clean"; else
      st="$st #$n:CONFLICT[$(git diff --name-only --diff-filter=U | tr '\n' ' ')]"; git merge --abort; fi
  done
  echo "base=$base order=$order ->$st tree=$(git rev-parse --short HEAD^{tree})"
 done
done
# rebase simulation (what the 2nd/3rd PR author would do after the first merges into main)
for order in "10 11 12" "11 12 10" "12 10 11"; do
  git checkout -q -f --detach mainref; st=""
  for n in $order; do
    git branch -q -f tmp$n h$n
    if git rebase -q HEAD tmp$n >/dev/null 2>&1; then st="$st #$n:rebase-clean"; git checkout -q --detach tmp$n; else
      st="$st #$n:REBASE-CONFLICT"; git rebase --abort; fi
  done
  echo "rebase-chain on main order=$order ->$st tree=$(git rev-parse --short HEAD^{tree})"
done
# worktree of main + PR10 for the CLI check, and of main+all for the refine script
git checkout -q -f --detach mainref; git merge -q --no-ff --no-edit h10 >/dev/null; git branch -f m10 HEAD >/dev/null
git merge -q --no-ff --no-edit h11 >/dev/null; git merge -q --no-ff --no-edit h12 >/dev/null; git branch -f mall HEAD >/dev/null
rm -rf $M/main_plus_10 $M/main_plus_all; git worktree prune
git worktree add -q $M/main_plus_10 m10; git worktree add -q $M/main_plus_all mall
echo "main+all README refine paragraph count: $(grep -c 'cuts the spread, not the bias' $M/main_plus_all/README.md)"
echo "main+all '24 ms' occurrences: $(grep -n '24 ms' $M/main_plus_all/README.md | head)"
