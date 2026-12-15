#!/bin/bash
cd /workspace/claude_sessions/23_n1n7-decisions-opinion
date > launch_time.txt
CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 /home/box/.local/bin/claude -p "$(cat PROMPT.md)" --model claude-opus-5-5 --effort medium --restricted --strict-mcp-config --tools "Read,Grep,Glob" --permission-mode plan --add-dir /workspace/claude_sessions/22_n1n7-outline-r3 --add-dir /workspace/fc_check/n1n7_outline_r3 --add-dir /workspace --output-format json > claude1.json 2> claude1.err < /dev/null
echo "exit $?" > claude1.exit
