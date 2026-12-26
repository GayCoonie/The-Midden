# final.sh g|i|r : checks on the finished family
case $1 in i) N=Wuduwasa; W=ins;; g) N=Wodewose; W=goth;; r) N=Ringmend; W=ringw;; esac
F=/home/claude/$W/family; cd /home/claude/w/pua
echo "== family"; python3 familycheck.py $N $([ $N = Ringmend ] && echo Ringmend || echo Wodewose) $F/$N-Regular.ttf $F 2>&1 | cut -c1-330
cd /home/claude/$W/code
echo "== signs"; sed "s#for fam in('Wodewose','Ringmend')#for fam in('$N',)#; s#^D='[^']*'#D='$F/'#" signcheck.py > sc_tmp_$1.py; python3 sc_tmp_$1.py | tee /home/claude/w/pua/build/sc_$1.txt | grep -v "   ok"; grep -c "   ok" /home/claude/w/pua/build/sc_$1.txt; rm sc_tmp_$1.py
echo "== ots"; cd /tmp; python3 /home/claude/w/pua/build/runots.py $W 2>&1 | cut -c1-200
echo "== diff"; python3 /home/claude/w/pua/build/diffcp.py $1 | cut -c1-500

cd /home/claude/$W/code
echo "== raster"; python3 - "$F" "$N" <<'P' > ras_tmp.py
import sys; F,N=sys.argv[1:]; t=open('rastercheck.py').read()
import re
t=re.sub(r"^F='[^']*'",f"F='{F}/'",t,flags=re.M); i=t.index('    for fam,top in'); j=t.index("    if sys.argv[1:]: J=")
t=t[:i]+f"""    import os
    for q in sorted(os.listdir(F)):
        if q.endswith(('.ttf','.otf')) and 'Variable' not in q: J.append((q,None))
    J+=[('{N}-Variable.ttf',0),('{N}-Variable.ttf',100)]
"""+t[j:]
t=t.replace('Pool(4)','Pool(2)').replace("out/rastercheck%s.json'%'-'.join(sys.argv[1:2])",f"out/rastercheck-{N}.json'"); print(t)
P
python3 ras_tmp.py | cut -c1-200; rm ras_tmp.py
echo "== flat"; sed "s#^\(st=.*\)N={[^}]*}\[st\]; D='[^']*'#\1N='$N'; D='$F/'#" flatcheck.py > fl_tmp.py; python3 fl_tmp.py $([ $N = Ringmend ] && echo R || echo W) | cut -c1-300; rm fl_tmp.py
echo ALLDONE $1
