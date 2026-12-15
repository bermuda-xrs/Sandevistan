#!/bin/bash
cd /workspace/claude_sessions/24_full-audit
date +"%Y-%m-%d %H:%M:%S %Z" > launch_time.txt
date +%s > launch_epoch.txt
CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 /home/box/.local/bin/claude -p "$(cat PROMPT.md)" --model claude-opus-5-5 --effort medium --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan --add-dir /workspace/claude_sessions/24_full-audit --add-dir /workspace --output-format json > claude1.json 2> claude1.err < /dev/null
echo "exit $?" > claude1.exit
date +%s > end_epoch.txt
date +"%Y-%m-%d %H:%M:%S %Z" > end_time.txt
