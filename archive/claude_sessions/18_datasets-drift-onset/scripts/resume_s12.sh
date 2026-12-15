#!/bin/bash
# Single resume pass for S1/S2 members that timed out in fetch pass 2 (complete files are skipped).
D=/workspace/datasets/cemhsey; S=/workspace/claude_sessions/18_datasets-drift-onset/scripts
for s in 1 2; do mapfile -t M < <(grep "^S$s/" $D/meta/subset_members.tsv | cut -f1)
  /usr/bin/python3 -I -u $S/httpzip.py get "https://zenodo.org/api/records/15077957/files/GRASP_S$s.zip/content" $D/raw-data/S$s "${M[@]}" | grep -v "^skip"
  echo "S$s exit $?"; done; echo RESUME_DONE
