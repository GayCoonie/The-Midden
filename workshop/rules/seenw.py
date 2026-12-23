"""seenw.py SOURCE ... - how wide each glyph's cell looks in a text of the source, and where its ink lies in it. own.py uses it to tell strokes that join from free ones, and for parts that hang over."""
from place import *; from collections import Counter; import uharfbuzz as hb
from variants import LT
def go(name):
    r=defaultdict(Counter); S,t=src(name); gl=t['glyf']; k=1000/t['head'].unitsPerEm; scs=sorted({sc for q,d in INV.items() if q.split('|')[0]==name for sc in d})
    for sc in scs:
        s=load(name,sc); T=[chr(c) for c in s.cs]+(s.texts(6000,8000) if len(s.K['C'])>0 and sc not in('Zyyy','Zinh') else []); T=T[:60000]
        for x in T:
            for g,_,a,b,w in s.S.raw(x):
                if g in s.ink: r[g][w]+=1
    from langs import ask
    for sc in scs:      # the other forms of the letters
        p=f'/home/claude/own/var/{name}_{sc}.pkl'
        if not os.path.exists(p): continue
        V=pickle.load(open(p,'rb')); s=load(name,sc); T=[chr(c) for c in s.cs]+s.texts(3000,4000)[:20000]; new={y for m in [*V['langs'].values(),*V['opt'].values()] for y in m.values()}-set(r)
        for ch in [('und',{f:1}) for f in V['opt']]+[(l,None) for l,t_ in LT.items() if t_ in V['langs']]:
            if not new: break
            for x in T:
                b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.add_str(x); b.guess_segment_properties(); b.language=ch[0]; hb.shape(s.S.sh.f,b,ch[1] or {})
                for i,p_ in zip(b.glyph_infos,b.glyph_positions):
                    if s.o[i.codepoint] in new: r[s.o[i.codepoint]][round(p_.x_advance*k)]+=1
    out={}
    for g,c in r.items():
        q=gl[g]; out[g]=(c.most_common(1)[0][0],round(q.xMin*k),round(q.xMax*k))
    pickle.dump(out,open(f'/home/claude/w/out/own_seen_{name}.pkl','wb')); print(name,len(out))
if __name__=='__main__': [go(n) for n in sys.argv[1:]]
