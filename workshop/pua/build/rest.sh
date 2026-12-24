# rest.sh i|g|r FILE : the other files of a family, fine lines out, with the new version number
case $1 in
 i) FAM=Wuduwasa; IN=/home/claude/ins/fonts; OLD=/home/claude/old/ins; V=1.000; OUT=/home/claude/ins/family;;
 g) FAM=Wodewose; IN=/home/claude/goth/fonts; OLD=/home/claude/old/goth; V=1.500; OUT=/home/claude/goth/family;;
 r) FAM=Ringmend; IN=/home/claude/ringw/fonts; OLD=/home/claude/old/ring; V=1.500; OUT=/home/claude/ringw/family;;
esac
cd /home/claude/w/code
case $2 in Old) S=$IN;; Scholar) S=$OUT;; *) S=$OLD;; esac
python3 tame.py $S/$FAM$2-Regular.ttf /tmp/$FAM$2.new.ttf $V && mv /tmp/$FAM$2.new.ttf $OUT/$FAM$2-Regular.ttf
