. ./params.sh
j(){ P=$1; shift; for n in "$@"; do for s in W R; do v="$P$s"; echo "$s $n ${!v} AXIS=0"; done; done; }
{ j SCR NotoSerifAhom NotoSerifDogra NotoSerifDivesAkuru NotoSerifYezidi NotoSerifToto NotoSerifOldUyghur NotoSerifMakasar NotoSerifNPHmong NotoSerifTodhri NotoSerifOttomanSiyaq NotoSansTamilSupplement NotoSerifKhojki NotoSansTifinagh NotoSansSinhala NotoSansSyriacWestern NotoNaskhArabic xKirat xGurung xOlOnal xBeria xScheh xpx NotoSerifTibetan
j SYM NotoMusic NotoZnamennyMusicalNotation NotoSansSymbols xMusic xfSym xfChess xcomp xgw NotoSansMono NotoEmoji NotoSansSymbols2 NotoSansDuployan
j LEG xfLeg; j HGL jamo xjur oldko; j KAN kana upright; j SCR liv; j HIS his; j EGY xegy; j HGL hangul; j HAN sini; j SEA sealx; j SYM NotoSansSignWriting; } > /tmp/inkjobs.txt
wc -l /tmp/inkjobs.txt
xargs -P2 -L1 bash inkall.sh < /tmp/inkjobs.txt; echo ALLDONE >> ../out/ink.log
