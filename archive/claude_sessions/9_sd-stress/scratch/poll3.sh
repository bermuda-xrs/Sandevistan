#!/bin/bash
D=/workspace/claude_sessions/9_sd-stress
P=$(pgrep -fo "sd_stress.py run"); [ -n "$P" ] && timeout 280 tail --pid=$P -f /dev/null
echo "$(date +%T) chunks=$(ls $D/raw-data | grep -v tmp | grep -c npz) load=$(cut -d' ' -f1 /proc/loadavg)"; tail -2 $D/logs/run.log
