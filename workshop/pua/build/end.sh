# end.sh g|i|r : after the lane: Duployan of 1.500, size of the recycling sign, version numbers, all checks
case $1 in i) N=Wuduwasa; W=ins;; g) N=Wodewose; W=goth;; r) N=Ringmend; W=ringw;; esac
while ! grep -q "LANEDONE $1" /tmp/pua/lane_$1.log; do sleep 4; done
D=/home/claude/$W; cp $D/family150/${N}Duployan-Regular.ttf $D/family/
python3 /home/claude/w/pua/build/collect.py $N | cut -c1-100
[ $1 = r ] || (cd /home/claude/w/pua/repair; python3 size267b.py $D/family/$N-{Regular,Color,ColorFlat,Variable}.ttf)
bash /home/claude/w/pua/build/final.sh $1
