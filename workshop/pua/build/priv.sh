# priv2.sh i|g|r : pictures, private-use characters, fine lines out, only the main file
case $1 in
 i) export WS=/home/claude/ins HAND=insular FAM=Wuduwasa; S=W; IN=/home/claude/ins/fonts; V=1.010; OUT=/home/claude/ins/family;;
 g) export WS=/home/claude/goth HAND=goth FAM=Wodewose; S=W; IN=/home/claude/goth/fonts; V=1.510; OUT=/home/claude/goth/family;;
 r) export WS=/home/claude/w HAND= FAM=Ringmend; S=R; IN=/home/claude/ringw/fonts; V=1.510; OUT=/home/claude/ringw/family;;
esac
set -e; mkdir -p /tmp/priv$1
cd /tmp/pic && python3 b2.py $S > /tmp/pic/b_$1.log
cd /home/claude/w/pua/pics && python3 place.py $S $OUT/$FAM-Regular.ttf      # sizes are measured in a font without stray lines
cd /home/claude/w/pua && python3 private.py $S $IN/$FAM-Regular.ttf /tmp/priv$1/$FAM-Regular.ttf $V
python3 rules2.py $S /tmp/priv$1/$FAM-Regular.ttf /tmp/priv$1/$FAM-Regular.ttf
cd /home/claude/w/code && python3 tame.py /tmp/priv$1/$FAM-Regular.ttf $OUT/$FAM-Regular.ttf
echo PRIVDONE $1
