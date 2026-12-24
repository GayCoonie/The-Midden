# code.sh i|g|r [ink] : the Code files. "ink" writes the icons again first
case $1 in i) FAM=Wuduwasa; D=ins; V=1.000;; g) FAM=Wodewose; D=goth; V=1.500;; r) FAM=Ringmend; D=ringw; V=1.500;; esac
[ "$2" = ink ] && bash /tmp/code/inkall.sh $1 4 > /tmp/code/ink_$1.log 2>&1
export FAM MAIN=/home/claude/$D/family/$FAM-Regular.ttf
for k in big mono; do n=${FAM}Code$([ $k = mono ] && echo Mono)-Regular.ttf; timeout 280 bash /tmp/code/r.sh $1 codefont.py $k /home/claude/$D/family/$n $V > /tmp/code/out/$n.log 2>&1 & done; wait
tail -n 2 /tmp/code/out/${FAM}Code*.log | cut -c1-200; echo CODEDONE $1
