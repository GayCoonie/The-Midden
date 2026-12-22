cd /home/claude/w/code
for v in ${1:-2 6 3 5 4 1}; do for s in W R; do echo "$s $v"; done; done | xargs -P2 -L1 sh -c 'python3 assemble.py $0 $1 > ../out/asm_$0$1.log 2>&1; tail -n 1 ../out/asm_$0$1.log | cut -c1-200 >> ../out/asm.log'
echo ASMDONE >> ../out/asm.log
