#!/bin/bash
cd /workspace/archive_work/start_here || exit 1
S=/workspace/claude_sessions/27_pause-start-here
date '+%F %T %Z' > $S/launch_time.txt
date +%s > $S/launch_epoch.txt
claude -p "$(cat $S/PROMPT.md)" --model claude-opus-5-5 --effort medium \
  --tools "Read,Grep,Glob,Write" \
  --allowedTools "Read" "Grep" "Glob" "Write(/workspace/archive_work/start_here/**)" \
  --add-dir /workspace/archive_work /workspace/claude_sessions \
  --permission-mode dontAsk \
  --output-format json > $S/claude1.json 2> $S/claude1.err
echo $? > $S/claude1.exit
date '+%F %T %Z' > $S/end_time.txt
date +%s > $S/end_epoch.txt
