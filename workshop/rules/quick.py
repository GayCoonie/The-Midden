"""quick.py - works out what the learned rules do with a text without building a font first. A shaper takes the rules of a layer one glyph after the other: the first rule that fits acts, and the shaper goes on behind it. That is a few lines of Python, while packing thousands of rules into a font takes half a minute.
It also remembers which rule acted in which text, so trying a font without one rule, or with one more, only means looking at a few texts again. Texts for which this and a real font don't agree are left to the font.
quick.py SOURCE:SCRIPT ... counts how often the two agree"""
import sys,os; from place import *
from collections import defaultdict
class Solid(str):
    """a joiner that a rule has written. A shaper doesn't pass over it any more"""
class Quick:
    def __init__(s,sh,layers=None):
        """sh: a script as place.load gives it"""
        s.sh=sh; s.L=list(sh.layers if layers is None else layers); s.cut=sh.cut if sh.late=='pres' and sh.sc in INDIC else lambda t:[t]; old=sh.layers; sh.layers=[]; s.E=sh.build(); sh.layers=old; s.at=[s.index(s.rules(l)) for l in s.L]; s.ink=sh.S.ink; s.skip=[s.passed(l) for l in s.L]; z,j=[{sh.cm[c]} if c in sh.cm else set() for c in(0x200c,0x200d)]; ind=sh.late=='pres' and (sh.sc in INDIC or sh.sc=='Khmr'); s.near=frozenset(j if ind else z|j); s.inner=frozenset(() if sh.late=='pres' else z if sh.sc in JOIN else z|j)
    @staticmethod
    def rules(l): return l[0] if isinstance(l,tuple) else l
    @staticmethod
    def able(l): return type(Quick.rules(l)).__name__ in('Rules','Table')
    @staticmethod
    def like(l,rules):
        """a layer of the same kind with other rules"""
        return (type(l[0])(rules),)+l[1:] if isinstance(l,tuple) else type(l)(rules)
    def passed(s,l):
        """glyphs that the shaper passes over in this layer: marks outside the set that the layer names, or consonants"""
        sh=s.sh
        if not isinstance(l,tuple): return frozenset()
        low=set(sh.marks)|set(sh.subs); r=set()
        if l[1] is not None: r|=low-set(l[1])
        if len(l)>2 and l[2]&2: r|=set(sh.cons)-low
        return frozenset(r)
    @staticmethod
    def index(l):
        """{first glyph: rules that begin with it, in their order}"""
        d=defaultdict(list)
        for r in l:
            for g,y in r.first.items(): d[g].append(Quick.entry(r,y))
        return d
    @staticmethod
    def entry(r,y):
        n=len(r.rest)+1; return r.rest,sorted((-p,c) for p,c in r.co.items() if p<0),sorted((p-n,c) for p,c in r.co.items() if p>=n),y,r
    def step(s,k,x,d=None,fired=None,spans=None):
        """the layer k over a row of glyphs, or the index d in its place. fired gets the rules that act, spans the stretches that they take"""
        d=s.at[k] if d is None else d; sk=s.skip[k]
        if s.near and any(g in s.near for g in x): return s.joined(d,sk,x,fired,spans)
        if sk: return s.over(d,sk,x,fired,spans)
        out=[]; i=0; n=len(x)
        while i<n:
            for rest,b,a,y,r in d.get(x[i],()):
                m=len(rest); e=i+1+m
                if m and x[i+1:e]!=rest: continue
                if b and (b[-1][0]>len(out) or any(out[-p] not in c for p,c in b)): continue
                if a and (a[-1][0]>=n-e or any(x[e+p] not in c for p,c in a)): continue
                if spans is not None: spans.append((i,e))
                out+=y; i=e
                if fired is not None: fired.add(id(r))
                break
            else: out.append(x[i]); i+=1
        return tuple(out)
    def over(s,d,sk,x,fired,spans):
        """the same for a layer that passes over some glyphs. Those stay where they are, also inside a stretch that changes"""
        out=[]; i=0; n=len(x); J=[j for j in range(n) if x[j] not in sk]; at={j:q for q,j in enumerate(J)}
        while i<n:
            hit=None
            if i in at:
                q=at[i]; o=None
                for rest,b,a,y,r in d.get(x[i],()):
                    m=len(rest); e=q+1+m
                    if m and tuple(x[j] for j in J[q+1:e])!=rest: continue
                    if b:
                        if o is None: o=[g for g in out if g not in sk]
                        if b[-1][0]>len(o) or any(o[-p] not in c for p,c in b): continue
                    if a and (a[-1][0]>=len(J)-e or any(x[J[e+p]] not in c for p,c in a)): continue
                    hit=J[q:e],y,r; spans is not None and spans.append((q,e)); break
            if not hit: out.append(x[i]); i+=1; continue
            js,y,r=hit; m,k=len(js),len(y); put={}
            if m>k: put={js[0]:y[:1],**{j:() for j in js[1:m-k+1]},**{j:(g,) for j,g in zip(js[m-k+1:],y[1:])}}
            else: put={**{j:(g,) for j,g in zip(js[:-1],y)},js[-1]:y[m-1:]}
            for j in range(i,js[-1]+1): out+=put.get(j,(x[j],))
            i=js[-1]+1
            if fired is not None: fired.add(id(r))
        return tuple(out)
    def joined(s,d,sk,x,fired,spans):
        """the same for a text with invisible joiners. A shaper passes over such a joiner where a rule doesn't name it: always beside the glyphs that change, and in some features between them too"""
        out=[]; i=0; n=len(x)
        def after(j,ok,soft):
            """the next place from j on where the test holds, or None"""
            while j<n:
                g=x[j]
                if g not in sk:
                    if ok(g): return j
                    if g not in soft or type(g) is Solid: return None
                j+=1
        while i<n:
            hit=None
            if x[i] not in sk:
                for rest,b,a,y,r in d.get(x[i],()):
                    js=[i]
                    for h in rest:
                        j=after(js[-1]+1,h.__eq__,s.inner)
                        if j is None: break
                        js.append(j)
                    if len(js)<=len(rest): continue
                    j=js[-1]; q=0; good=True
                    for p,c in a:
                        while good and q<=p:
                            j=after(j+1,c.__contains__ if q==p else lambda g:True,s.near); q+=1; good=j is not None
                    j=len(out); q=1
                    for p,c in b:
                        while good and q<=p:
                            j-=1
                            while j>=0 and (out[j] in sk or q==p and out[j] not in c and out[j] in s.near and type(out[j]) is not Solid): j-=1
                            good=j>=0 and (q<p or out[j] in c); q+=1
                    if good: hit=js,y,r; break
            if not hit: out.append(x[i]); i+=1; continue
            js,y,r=hit; m,k=len(js),len(y); put={}
            if spans is not None: u=sum(g not in sk for g in x[:js[0]]); spans.append((u,u+sum(g not in sk for g in x[js[0]:js[-1]+1])))      # counted without the glyphs that the layer passes over
            if m>k: put={js[0]:y[:1],**{j:() for j in js[1:m-k+1]},**{j:(g,) for j,g in zip(js[m-k+1:],y[1:])}}
            else: put={**{j:(g,) for j,g in zip(js,y)},js[-1]:y[m-1:]}
            for j in range(i,js[-1]+1): out+=[Solid(g) if g in s.near and w!=(x[j],) else x[j] if w==(x[j],) else g for w in [put.get(j,(x[j],))] for g in w]
            i=js[-1]+1
            if fired is not None: fired.add(id(r))
        return tuple(out)
    def run(s,x,i=0,d=None,path=None,fired=None):
        """from the layer i to the end; d: another index for that layer. path gets what every layer is given, fired the rules that acted in it"""
        for k in range(i,len(s.at)):
            f=None
            if path is not None: path.append(x)
            if fired is not None: f=set(); fired.append(f)
            x=s.step(k,x,d if k==i else None,f)
        return x
    def seen(s,x): return tuple(g for g in x if g in s.ink)
def agree(a,N=4000):
    n,sc=a.split(':'); sh=load(n,sc); bad=[l for l in sh.layers if not Quick.able(l)]
    if bad: return f'{n} {sc}: has layers of another kind, {[type(Quick.rules(l)).__name__ for l in bad]}'
    R=random.Random(9); W=sh.words(); T=list(dict.fromkeys(R.sample(W,min(len(W),N))+[t for t in (sh.ordered(R) if k%2 else sh.plain(R) for k in range(N)) if t])); M=sh.build(); q=Quick(sh); d=[t for t in T if tuple(g for u in q.cut(t) for g in q.run(q.E.g(u)))!=M.g(t)]; return f'{n} {sc}: {len(T)} texts, {len(d)} differ {d[:5]}'
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(int(os.environ.get('JOBS',4))) as P:
        for r in P.imap_unordered(agree,sys.argv[1:]): print(r,flush=True)
