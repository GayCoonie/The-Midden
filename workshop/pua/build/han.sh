# han.sh i|g|r : everyday signs into the Han files, from the finished main file
case $1 in i) FAM=Wuduwasa; D=/home/claude/ins/family;; g) FAM=Wodewose; D=/home/claude/goth/family;; r) FAM=Ringmend; D=/home/claude/ringw/family;; esac
cd /home/claude/w/pua
for v in HanA HanB HanC; do python3 hanadd.py $D/$FAM-Regular.ttf $D/$FAM$v-Regular.ttf /tmp/$FAM$v.add.ttf && mv /tmp/$FAM$v.add.ttf $D/$FAM$v-Regular.ttf; done
echo HANDONE $1
