# asm3.sh goth|ins|ringw : latin, features, main and old file
case $1 in ringw) S=R;; *) S=W;; esac
cd /home/claude/$1/code
python3 procink.py > ../out/proc.log 2>&1; python3 egbase.py > ../out/egb.log 2>&1
python3 lgcfont.py $S > ../out/lgc.log 2>&1 && python3 feat.py $S >> ../out/lgc.log 2>&1
(python3 assemble.py $S 1 > ../out/asm_${S}1.log 2>&1; tail -1 ../out/asm_${S}1.log | cut -c1-200) & (python3 assemble.py $S 2 > ../out/asm_${S}2.log 2>&1;  tail -1 ../out/asm_${S}2.log| cut -c1-200) & wait
echo ASMDONE $1
