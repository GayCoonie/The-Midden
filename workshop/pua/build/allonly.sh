case $1 in i) export WS=/home/claude/ins HAND=insular FAM=Wuduwasa VER=1.000; S=W;; g) export WS=/home/claude/goth HAND=goth FAM=Wodewose VER=1.500; S=W;; r) export WS=/home/claude/w HAND= FAM=Ringmend VER=1.420; S=R;; esac
cd /home/claude/w/pua/trace && python3 all.py $S > /tmp/pua/alllog_$1.txt 2>&1; tail -5 /tmp/pua/alllog_$1.txt | cut -c1-300
