# lane2.sh g|i|r : everything after the assembler
B=/home/claude/w/pua/build; x=$1; case $x in g) W=goth;; i) W=ins;; r) W=ringw;; esac
while ! grep -q "ASMDONE $W" /home/claude/w/pua/build/asm2.log; do sleep 3; done
rm -f /home/claude/par_$x/tmp/pc/*; bash /home/claude/w/pua/build/rules.sh $x > /home/claude/w/pua/build/rules_$x.log 2>&1; grep -q RULESDONE /home/claude/w/pua/build/rules_$x.log || { echo RULES FAILED; exit 1; }
bash $B/priv.sh $x > /home/claude/w/pua/build/priv_$x.log 2>&1; grep -q PRIVDONE /home/claude/w/pua/build/priv_$x.log || { echo PRIV FAILED; exit 1; }
bash /home/claude/w/pua/build/vfc.sh $W; for v in Old Signs HanA HanB HanC; do bash $B/rest.sh $x $v; done
bash $B/schol.sh $x; bash $B/han.sh $x; bash $B/music.sh $x; bash $B/code.sh $x | tail -1 | cut -c1-100; echo LANEDONE $x
