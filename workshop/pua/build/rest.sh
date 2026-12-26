# rest.sh i|g|r FILE : the other files of a family, fine lines out, with the new version number
case $1 in
 i) FAM=Wuduwasa; IN=/home/claude/ins/fonts; OLD=/home/claude/old/ins; V=1.010; OUT=/home/claude/ins/family;;
 g) FAM=Wodewose; IN=/home/claude/goth/fonts; OLD=/home/claude/old/goth; V=1.510; OUT=/home/claude/goth/family;;
 r) FAM=Ringmend; IN=/home/claude/ringw/fonts; OLD=/home/claude/old/ring; V=1.510; OUT=/home/claude/ringw/family;;
esac
cd /home/claude/w/code
case $2 in Old) S=$IN;; Scholar) S=$OUT;; *) S=$OLD;; esac
if [ $2 = HanA ]; then case $1 in i) O=/home/claude/ins/out; T=W;; g) O=/home/claude/goth/out; T=W;; r) O=/home/claude/ringw/out; T=R;; esac; mkdir -p /tmp/hana$1; python3 /home/claude/w/pua/repair/patchhan.py $T $O $S/$FAM$2-Regular.ttf /tmp/hana$1/$FAM$2-Regular.ttf; S=/tmp/hana$1; fi
if [ $1$2 = rHanA ]; then python3 /home/claude/w/pua/repair/patchglyphs.py /home/claude/ringw/out/R_kana.oub $S/$FAM$2-Regular.ttf $S/$FAM$2-Regular.ttf 31A1,31A2,31A3,31A5,31A7,31A9,31AA,31AB,31AE,31AF,31B3; fi      # no ink of 1.500 at hand there to compare with
python3 tame.py $S/$FAM$2-Regular.ttf /tmp/$FAM$2.new.ttf $V && mv /tmp/$FAM$2.new.ttf $OUT/$FAM$2-Regular.ttf
