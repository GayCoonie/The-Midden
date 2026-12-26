# schol.sh i|g|r : the Scholar file from the finished main file
case $1 in
 i) export WS=/home/claude/ins HAND=insular FAM=Wuduwasa; S=W; V=1.010; D=/home/claude/ins/family;;
 g) export WS=/home/claude/goth HAND=goth FAM=Wodewose; S=W; V=1.510; D=/home/claude/goth/family;;
 r) export WS=/home/claude/w HAND= FAM=Ringmend; S=R; V=1.510; D=/home/claude/ringw/family;;
esac
cd /home/claude/w/pua/scholar && python3 sch.py $S $D/$FAM-Regular.ttf /tmp/$FAM.sch.ttf $V && cd ../../code && python3 tame.py /tmp/$FAM.sch.ttf $D/${FAM}Scholar-Regular.ttf && cd ../pua/scholar && python3 schtest.py $D/${FAM}Scholar-Regular.ttf
echo SCHDONE $1
