cd /home/claude/w/out
ls -S raw_*.skb | sed 's/raw_//' | xargs -P2 -I{} sh -c '/home/claude/w/code/skel raw_{} sk_{} && echo {} done >> reskel.log'
echo ALL >> reskel.log
