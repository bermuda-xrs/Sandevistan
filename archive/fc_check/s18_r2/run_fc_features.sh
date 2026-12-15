#!/bin/bash
# FC r2: independent feature extraction, two force-rate modes (200 Hz fixed = FC primary; len = author's rule)
P=/workspace/fc_check/.venv_n2/bin/python; cd /workspace/fc_check/s18_r2
mode=$1; suf=$2
FC_FSF=$mode FC_OUT=scratch/feat$suf $P fc_s18_features.py > raw/features$suf.log 2>&1
FC_FSF=$mode FC_OUT=scratch/feat_trial2$suf $P fc_s18_features.py /workspace/datasets/cemhsey/raw-data-trial2 scratch/feat_trial2$suf > raw/features_trial2$suf.log 2>&1
echo done > raw/features$suf.done
