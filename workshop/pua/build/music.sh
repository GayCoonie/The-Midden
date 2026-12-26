cd /home/claude/w/pua/music
case $1 in i) export WS=/home/claude/ins HAND=insular FAM=Wuduwasa; M=$WS/family; V=1.010; S=W;; g) export WS=/home/claude/goth HAND=goth FAM=Wodewose; M=$WS/family; V=1.510; S=W;; r) export WS=/home/claude/w HAND= FAM=Ringmend; M=/home/claude/ringw/family; V=1.510; S=R;; esac
python3 mfont.py $FAM $M/$FAM-Regular.ttf $V /tmp/mus/out | cut -c1-160; python3 poster.py $FAM $M/$FAM-Regular.ttf /tmp/mus/out /tmp/mus/p_$1.png; python3 compare.py $FAM | cut -c1-700
