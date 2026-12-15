#!/bin/bash
cd /workspace/claude_sessions/16_r2-minors/fc_reruns
O=out/fix2
/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python check_PR13_r2.py > $O/check_PR13_r2_out.txt 2>&1; echo rc=$? >> $O/check_PR13_r2_out.txt
sed 's#/workspace/sv-r2minors/docs#/workspace/sv-r2minors/docs#' check_PR9_HE_pathpatched_r2.py > /dev/null
(cd $O && /workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python ../../check_PR9_HE_pathpatched_r2.py > check_PR9_HE_out.txt 2>&1; echo rc=$? >> check_PR9_HE_out.txt; /workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python ../../check_PR9_r2.py > check_PR9_r2_out.txt 2>&1; echo rc=$? >> check_PR9_r2_out.txt)
/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python check_PR13_r2_mut.py > $O/check_PR13_r2_mut_out.txt 2>&1; echo rc=$? >> $O/check_PR13_r2_mut_out.txt
/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python check_PR13_r2_sweep.py > $O/check_PR13_r2_sweep_out.txt 2>&1; echo rc=$? >> $O/check_PR13_r2_sweep_out.txt
/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python check_PR8_r2_mut.py > $O/check_PR8_r2_mut_out.txt 2>&1; echo rc=$? >> $O/check_PR8_r2_mut_out.txt
/workspace/fc_check/sessions_r1/src_PR8/venv312/bin/python check_PR10_r2.py > $O/check_PR10_r2_out.txt 2>&1; echo rc=$? >> $O/check_PR10_r2_out.txt
echo ALLDONE > $O/ALLDONE
