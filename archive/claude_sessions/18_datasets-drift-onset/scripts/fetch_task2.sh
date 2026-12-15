#!/bin/bash
# TASK2 fetch: the 23 missing S1-S3 subset files + S4-S6 (GRASP, Days 1-11, Session1, Tasks 1-3, Trial1).
# Honest Zenodo range reads (default Python-urllib UA) via httpzip.py, ONE PROCESS PER FILE under `timeout 600`
# (no single download may hang > 10 min). Complete files are skipped; failures are logged, never retried in a loop.
# 2 parallel workers. Per-file log line: <status> <member> <bytes> <seconds> <MB/s>
# usage: bash fetch_task2.sh   (log: /workspace/datasets/cemhsey/meta/fetch_task2.log)
set -u
D=/workspace/datasets/cemhsey; S=$(dirname "$(readlink -f "$0")")
one() {
  m=$1; s=${m%%/*}; b=$(basename "$m"); n=${s#S}
  [ -f "$D/raw-data/$s/$b" ] && { echo "skip $m"; return; }
  t0=$(date +%s.%N)
  timeout 600 /usr/bin/python3 -I -u $S/httpzip.py get "https://zenodo.org/api/records/15077957/files/GRASP_S$n.zip/content" "$D/raw-data/$s" "$m" > /dev/null 2>&1
  rc=$?; t1=$(date +%s.%N)
  if [ -f "$D/raw-data/$s/$b" ]; then sz=$(stat -c %s "$D/raw-data/$s/$b")
    awk -v m="$m" -v sz=$sz -v a=$t0 -v b=$t1 'BEGIN{printf "ok %s %d %.1f %.2f\n", m, sz, b-a, sz/1e6/(b-a)}'
  else rm -f "$D/raw-data/$s/$b.part"; awk -v m="$m" -v rc=$rc -v a=$t0 -v b=$t1 'BEGIN{printf "FAIL rc=%s %s %.1f\n", rc, m, b-a}'; fi
}
export -f one; export D S
{ sed 's/^MISSING //' $D/meta/missing_after_fetch.txt; cut -f1 $D/meta/subset_members_S456.tsv; } > $D/meta/task2_members.txt
xargs -P 2 -I{} bash -c 'one "$@"' _ {} < $D/meta/task2_members.txt
echo FETCH_TASK2_DONE
