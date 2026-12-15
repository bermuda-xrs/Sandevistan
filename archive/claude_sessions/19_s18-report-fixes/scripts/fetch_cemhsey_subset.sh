#!/bin/bash
# Fetch CEMHSEY GRASP subset via HTTP range reads of the Zenodo Part I zips (record 15077957), default Python-urllib UA.
# Subset = members listed in /workspace/datasets/cemhsey/meta/subset_members.tsv
#   (S1-S3; Days 1-11 Session1 Tasks1-3 Trial1; plus Day1 Session2 Tasks1-3 Trial1 as within-day reference).
# Two connections: S1 and S2 in parallel, S3 starts when the first of them finishes. Already-complete files are skipped; a failed file is
# logged as FAIL and skipped (no retry loop; a rerun of this script is the only resume).
# usage: bash fetch_cemhsey_subset.sh
set -u
D=/workspace/datasets/cemhsey; S=$(dirname "$(readlink -f "$0")")
get() { local s=$1; mapfile -t M < <(grep "^S$s/" $D/meta/subset_members.tsv | cut -f1)
  /usr/bin/python3 -I -u $S/httpzip.py get "https://zenodo.org/api/records/15077957/files/GRASP_S$s.zip/content" $D/raw-data/S$s "${M[@]}"
  echo "S$s exit $?"; }
( get 1 ) &
( get 2 ) &
wait -n; ( get 3 ) &
wait; echo FETCH_DONE
