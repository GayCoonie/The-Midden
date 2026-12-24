"""share.py STYLE OUT.json - the resolved lines of all 2,818 pictures at their final size, for fonts that write them with a pen of their own.
Every entry: strokes [kind, start, end, flags, angle, [[x, y, weight], ...]] as in pen-paths-*.json, with weight 1 = half a stroke of 42 units (Wodewose) or 52 (Ringmend); fill = a solid piece, its holes follow it the other way round.
width: a fixed cell; margin: white at both sides of the ink; zero: takes no room, and its ink stands to the left of 0."""
import sys,os,json,pickle,csv
from font import *
st,out=sys.argv[1:3]; out=os.path.join(WAS,out); L,P=pickle.load(open(f'/tmp/pua/picpaths_{st}{HAND}.pkl','rb')); N={int(r['codepoint'],16):r for r in csv.DictReader(open('/mnt/project-files/private-use-characters/catrinity-characters.csv',encoding='utf8'))}; KIND={STROKE:'stroke',DOT:'dot',FILL:'fill',CUT:'cut'}; O={}
r=lambda v,n: int(v) if v==int(v) else round(v,n)
for c in sorted(L):
    k,y,m,w,z=P[c]; e={'name':N[c]['name'],'block':N[c]['block'],'strokes':[[KIND[s.kind],s.st,s.en,s.fl,s.ang,[[r(a,1),r(b,1),r(t,2)] for a,b,t in s.p]] for s in L[c]]}
    if z: e['zero']=True
    elif w: e['width']=w
    else: e['margin']=round(m)
    O['%X'%c]=e
json.dump(O,open(out,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print(out,len(O),os.path.getsize(out))
