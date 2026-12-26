# rules.sh g|i|r : rules and room for the two assembled files. raw/ keeps what the assembler wrote
case $1 in g) W=goth; N=Wodewose;; i) W=ins; N=Wuduwasa;; r) W=ringw; N=Ringmend;; esac
P=/home/claude/par_$1; H=/home/claude/$W; set -e
for o in "" Old; do
 if [ "$2" != again ]; then cp $H/fonts/$N$o-Regular.ttf $H/raw/$N$o-Regular.ttf; fi
 for d in fonts fonts25; do ln -sfn $H/raw/$N$o-Regular.ttf $P/$d/FieldhandPen5$o-Regular.ttf; done
done
cd $P/fam; if [ "$2" != again ]; then rm -f $P/tmp/pc/*.json; python3 placecheck.py > $P/tmp/pc_before.log 2>&1; fi
for o in "" Old; do (python3 rulefix.py $P/fonts/FieldhandPen5$o-Regular.ttf /tmp/rf_$1$o.ttf > $P/tmp/rf$o.log 2>&1
 python3 - /tmp/rf_$1$o.ttf $H/fonts/$N$o-Regular.ttf >> $P/tmp/rf$o.log 2>&1 <<'Q'
import sys,os; sys.path.insert(0,'.'); import room; from fontTools.ttLib import TTFont
f=TTFont(sys.argv[1],recalcTimestamp=False); room.widen(f); room.apart(f); f.save(sys.argv[2]+'.new'); os.replace(sys.argv[2]+'.new',sys.argv[2]); print('SAVED',sys.argv[2],f['maxp'].numGlyphs)
Q
) & done; wait
mkdir -p $P/fonts_new; for o in "" Old; do ln -sfn $H/fonts/$N$o-Regular.ttf $P/fonts_new/FieldhandPen5$o-Regular.ttf; done
FHDIR=$P/fonts_new/ PCOUT=$P/tmp/pc_after/ python3 placecheck.py > $P/tmp/pc_after.log 2>&1
echo RULESDONE $1
