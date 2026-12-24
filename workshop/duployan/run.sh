#!/bin/bash
# run.sh [OUT] - all steps, about three minutes on four cores. OUT is the folder for the two fonts (default: ../fonts). FF is the folder with fontforge.so, PY a Python 3.12 with fontTools, uharfbuzz, unicodedata2 and gfsubsets
set -e; cd "$(dirname "$0")"; O=/home/claude/w/out/duployan; F=${1:-/home/claude/w/fonts}; PY=${PY:-python3.12}; mkdir -p $O; go(){ PYTHONPATH=$FF $PY program.py "$@" > $1.txt 2>&1 || { tail -5 $1.txt; exit 1; }; tail -1 $1.txt; }
python3 port.py $O/program
go $O/plain.otf                                   # his letters, with his pen
python3 trace.py                                  # our drawings of them
for s in W R; do python3 ink.py $s & done; wait
go $O/W.otf $O/W.ink & a=$!; go $O/R.otf $O/R.ink & b=$!; wait $a; wait $b      # his rules, around our drawings
python3 finish.py W $F/WodewoseDuployan-Regular.ttf; python3 finish.py R $F/RingmendDuployan-Regular.ttf
