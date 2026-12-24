#!/bin/bash
# run.sh [OUT] - all steps, about three minutes on four cores. OUT is the folder for the two fonts (default: ../fonts). FF is the folder with fontforge.so, PY a Python 3.12 with fontTools, uharfbuzz, unicodedata2 and gfsubsets
set -e; cd "$(dirname "$0")"; O=/home/claude/w/out/duployan; F=${1:-/home/claude/w/fonts}; PY=${PY:-python3.12}; mkdir -p $O; go(){ PYTHONPATH=$FF $PY program.py "$@" > $1.txt 2>&1 || { tail -5 $1.txt; exit 1; }; tail -1 $1.txt; }
python3 port.py $O/program
go $O/plain.otf                                   # his letters, with his pen
python3 trace.py                                  # our drawings of them, with the pens of all three families
for f in Wodewose Wuduwasa Ringmend; do python3 ink.py $f & done; wait
for f in Wodewose Wuduwasa Ringmend; do (PYTHONPATH=$FF $PY program.py $O/$f.otf $O/$f.ink > $f.txt 2>&1; tail -1 $f.txt) & done; wait      # his rules, around our drawings
for f in Wodewose Wuduwasa Ringmend; do python3 finish.py $f $F/$f-Regular.ttf $F/${f}Duployan-Regular.ttf; done
