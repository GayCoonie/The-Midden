#!/bin/bash
# make.sh HAND FOLDER : a workspace for one font. HAND is blackletter (Wodewose), insular (Wuduwasa) or ringmend.
# Copies the common programs, rules and data into FOLDER, lays the files of the hand over them, and turns the path that is written in them into FOLDER.
set -e; H=$1; F=$2; W=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$F"/{out/sub,fonts,family}; cp -r "$W"/{code,rules,data} "$F"/
[ -d "$W/hands/$H" ] && cp "$W/hands/$H"/*.{py,sh} "$F/code/" 2>/dev/null
grep -rlZ /home/claude/w "$F"/{code,rules} --include=*.py --include=*.sh | xargs -0 sed -i "s#/home/claude/w\b#$F#g"
cd "$F/code"; gcc -O3 -march=native -ffast-math -o brush brush.c -lm; echo "$H is in $F"
