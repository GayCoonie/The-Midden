"""seenw.py [SOURCE ...] - how wide each glyph's cell looks in a text of the source, and where its ink lies in it. own.py uses it to tell strokes that join from free ones, and for parts that hang over."""
import numpy as np; from place import *; from collections import Counter; import uharfbuzz as hb
from variants import LT
def go(name):
    r=defaultdict(Counter); pull={}; S,t=src(name); gl=t['glyf']; k=1000/t['head'].unitsPerEm; scs=sorted({sc for q,d in INV.items() if q.split('|')[0]==name for sc in d})
    for sc in scs:
        if sc=='Sgnw': s=Solver(name,sc); T=[chr(c)+f+r_ for c in s.cs if not 0x1da9b<=c<=0x1daaf for f in ['']+[chr(x) for x in range(0x1da9b,0x1daa0)] for r_ in ['']+[chr(x) for x in range(0x1daa1,0x1dab0)]]
        else: s=load(name,sc); T=[chr(c) for c in s.cs]+(s.texts(6000,8000) if len(s.K['C'])>0 and sc not in('Zyyy','Zinh') else []); T=T[:70000]
        look=lambda T:[r[g].update((w,)) for x in T for g,_,a,b,w in s.S.raw(x) if g in s.ink]; look(T); look([chr(c)+'\ufe00' for c in s.cs if 0xfe00 in s.cm])
        if UD.script_horizontal_direction(sc,'LTR')=='LTR' and sc not in JOIN and s.marks:      # letters that are drawn to the left of where the one before them ends
            usual={g:c.most_common(1)[0][0] for g,c in r.items()}; off=defaultdict(list)
            for x in T:
                pen=0; p=None
                for g,_,a,b,w in s.S.raw(x):
                    if g in s.ink and g not in s.marks:
                        if p: off[g].append((a-pen,p[1]-usual[p[0]]))
                        p=(g,w)
                    pen+=w
            for g,l in off.items():
                e=float(np.median([q[0] for q in l]))
                if abs(e)>15: u=float(np.median([q[1] for q in l])); pull[g]=(round(e+u),round(u))
        known=lambda:{g for L in s.layers for q in (L[0] if isinstance(L,tuple) else L) for g in q.glyphs() if g in s.ink}-set(r)      # what the rules can put out and no text has shown yet
        if known():
            if sc in STACKS and len(s.K['C'])>4: import table; look(table.stacks(s,30000))
            for _ in range(6):
                if known(): look([s.plain(s.R) for _ in range(8000)]+[s.rnd(s.R) for _ in range(8000)])
            if known(): print('  ',name,sc,'never seen in a text:',len(known()),sorted(known())[:8],flush=True)
    from langs import ask
    for sc in scs:      # the other forms of the letters
        p=f'/home/claude/w/rules/var/{name}_{sc}.json'
        if not os.path.exists(p): continue
        V=book.load(p); s=load(name,sc); T=[chr(c) for c in s.cs]+s.texts(3000,4000)[:20000]; new={y for m in [*V['langs'].values(),*V['opt'].values()] for y in m.values()}-set(r)
        for ch in [('und',{f:1}) for f in V['opt']]+[(l,None) for l,t_ in LT.items() if t_ in V['langs']]:
            if not new: break
            for x in T:
                b=hb.Buffer(); b.cluster_level=hb.BufferClusterLevel.MONOTONE_CHARACTERS; b.add_str(x); b.guess_segment_properties(); b.language=ch[0]; hb.shape(s.S.sh.f,b,ch[1] or {})
                for i,p_ in zip(b.glyph_infos,b.glyph_positions):
                    if s.o[i.codepoint] in new: r[s.o[i.codepoint]][round(p_.x_advance*k)]+=1
    out={}
    for g,c in r.items():
        q=gl[g]; e,u=pull.get(g,(0,0)); out[g]=(c.most_common(1)[0][0]+u,round(q.xMin*k)+e,round(q.xMax*k)+e,e)
    pickle.dump(out,open(f'/home/claude/w/out/own_seen_{name}.pkl','wb')); print(name,len(out),'drawn back',len(pull),sorted(pull.items(),key=lambda q:-abs(q[1][0]))[:6])
if __name__=='__main__':
    N=sys.argv[1:] or sorted({q.split('|')[0] for q in INV}-{'NotoSansDuployan'})
    with __import__('multiprocessing').Pool(4) as P: P.map(go,sorted(N,key=lambda n:n not in('liv','his')),1)
