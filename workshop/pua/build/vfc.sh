# vfc.sh goth|ins|ringw : variable and colour files
case $1 in ringw) S=R;; *) S=W;; esac
cd /home/claude/$1/code; python3 vf.py $S > ../out/vf.log 2>&1; python3 color.py $S > ../out/col.log 2>&1; python3 color.py $S flat > ../out/colf.log 2>&1; tail -qn1 ../out/{vf,col,colf}.log | cut -c1-200; echo VFCDONE $1
