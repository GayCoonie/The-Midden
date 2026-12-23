"""seenw.py SOURCE ... - how wide each glyph's cell looks in a text of the source, and where its ink lies in it. own.py uses it to tell strokes that join from free ones, and for parts that hang over."""
from place import *; from collections import Counter
def go(name):
    r=defaultdict(Counter); S,t=src(name); gl=t['glyf']; k=1000/t['head'].unitsPerEm; scs=sorted({sc for q,d in INV.items() if q.split('|')[0]==name for sc in d})
    for sc in scs:
        s=load(name,sc); T=[chr(c) for c in s.cs]+(s.texts(6000,8000) if len(s.K['C'])>0 and sc not in('Zyyy','Zinh') else []); T=T[:60000]
        for x in T:
            for g,_,a,b,w in s.S.raw(x):
                if g in s.ink: r[g][w]+=1
    out={}
    for g,c in r.items():
        q=gl[g]; out[g]=(c.most_common(1)[0][0],round(q.xMin*k),round(q.xMax*k))
    pickle.dump(out,open(f'/home/claude/w/out/own_seen_{name}.pkl','wb')); print(name,len(out))
if __name__=='__main__': [go(n) for n in sys.argv[1:]]
