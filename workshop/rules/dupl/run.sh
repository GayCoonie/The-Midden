#!/bin/bash
# run.sh OUT.json - all steps in their order. JOBS says how many questions to ask at a time
cd "$(dirname "$0")"; rm -f /home/claude/w/out/duployan/askkinds.pkl; for s in texts pen rest askkinds nearest askruns fill machine spots overlap; do echo "== $s"; python3 $s.py || exit 1; done; python3 write.py "$1"
