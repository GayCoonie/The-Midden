#!/bin/bash
# rebuild.sh - after reink.py and egbase.py: find every glyph again, write the feature code, then build all volumes, the variable and colour fonts and the web slices. Progress in out/rebuild.log
cd /home/claude/w/code; L=../out/rebuild.log; say(){ echo "$(date +%H:%M:%S) $*" >> $L; }
say start; python3 where.py > ../out/where.log 2>&1; say "where: $(head -1 ../out/where.log | cut -c1-160)"
python3 feat.py > ../out/feat.log 2>&1; say "features: $(tr '\n' ' ' < ../out/feat.log | cut -c1-120)"
python3 pagedata.py > ../out/pagedata.log 2>&1; say "pagedata: $(tail -1 ../out/pagedata.log | cut -c1-200)"
python3 ../rules/words.py > ../out/words.log 2>&1; python3 ../rules/seenw.py > ../out/seenw.log 2>&1; say "cells: $(tail -1 ../out/seenw.log)"
bash asmall.sh "2 1 6 3 4 5"; say "volumes built"; tail -13 ../out/asm.log >> $L
(python3 vf.py W > ../out/vfW.log 2>&1 & python3 vf.py R > ../out/vfR.log 2>&1 & wait); say "variable: $(tail -1 ../out/vfW.log | cut -c1-120) | $(tail -1 ../out/vfR.log | cut -c1-120)"
for m in '' flat; do (python3 color.py W $m > ../out/colW$m.log 2>&1 & python3 color.py R $m > ../out/colR$m.log 2>&1 & wait); done; say "colour: $(tail -qn1 ../out/colW.log ../out/colR.log ../out/colWflat.log ../out/colRflat.log | cut -c1-120 | tr '\n' '|')"
if [ -n "$FF" ]; then bash ../duployan/run.sh > ../out/duployan.log 2>&1; say "Duployan: $(tail -qn2 ../out/duployan.log | cut -c1-120 | tr '\n' '|')"; else say "Duployan files kept as they are. duployan/README.md says what building them needs"; fi      # FF: where FontForge is
say FONTSDONE
(python3 webfonts.py Wodewose > ../out/wfW.log 2>&1 & python3 webfonts.py Ringmend > ../out/wfR.log 2>&1 & wait); say "slices: $(tail -1 ../out/wfW.log | cut -c1-120) | $(tail -1 ../out/wfR.log | cut -c1-120)"
say REBUILDDONE
