cd /home/claude/w/pua
S="liv his NotoSerifTibetan NotoSerifAhom NotoSerifDogra NotoSerifDivesAkuru NotoSerifYezidi NotoSerifToto NotoSerifOldUyghur NotoSerifMakasar NotoSerifNPHmong NotoSerifTodhri NotoSansTamilSupplement NotoSansTifinagh NotoSansSinhala xKirat xGurung xOlOnal xBeria xpx kana"
Q="NotoEmoji NotoMusic NotoSansSymbols NotoSansSymbols2 xMusic xgeo xcomp"
python3 habit.py goth /home/claude/goth $S; python3 habit.py insular /home/claude/ins $S
for w in goth ins; do for s in liv his; do python3 turnpen.py /home/claude/$w $s | cut -c1-60; done; done
for s in $S; do cp /home/claude/w/out/sk_$s.skb /home/claude/ringw/out/; done
for t in "goth W" "ins W" "ringw R"; do set -- $t; python3 reink.py /home/claude/$1 $2 $S $Q | grep -v '^ *[0-9]* s'; done
for w in goth ins ringw; do cp /home/claude/w/out/sk_lgcx.skb /home/claude/$w/out/; done
