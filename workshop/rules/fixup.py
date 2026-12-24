"""fixup.py SOURCE:SCRIPT ... - small rules for the texts that still come out wrong. Often an early layer has thrown something away there, such as a vowel sign that should have changed the letter before it, and no rule at the end can bring it back.
So for each wrong text this tries, in every layer, a rule that sets the right form at once, or one that leaves alone what the layer would change. The rule names the neighbours it needs, none to three on each side, and quick.py says at once what it does to all other texts. The one that puts most texts right without spoiling a word goes to the front of its layer. MORE=FILE has words, WRONG=DIRECTORY the ones that were wrong lately"""
import sys,os,book; from place import *; from quick import Quick; from prune import Trial,lessons,opened; import learn
from collections import defaultdict
at=lambda b,i: b[i] if 0<=i<len(b) else '|'
WAYS=[(0,0),(0,1),(1,0),(1,1),(0,2),(2,0),(1,2),(2,1),(2,2),(0,3),(3,0),(1,3),(3,1),(2,3),(3,2),(3,3)]
def spots(x,y):
    """the places where x should become y: (from, to, the glyphs that belong there)"""
    r=[]; E=learn.edits(x,y); E+=[[E[i][0],E[j][1],E[i][2],E[j][3]] for i in range(len(E)) for j in range(i+1,min(len(E),i+3))]      # two or three places in one go as well
    for a,b,c,e in E:
        if a<b and c<e: r.append((a,b,y[c:e]))
        if b-a!=e-c or a==b:      # something is missing or too much: then a neighbour that stays the same takes part
            if a>0 and c>0 and x[a-1]==y[c-1]: r.append((a-1,b,y[c-1:e]))
            if b<len(x) and e<len(y) and x[b]==y[e]: r.append((a,b+1,y[c:e+1]))
    return [q for q in dict.fromkeys(r) if q[1]-q[0]<=5 and x[q[0]:q[1]]!=q[2]]
def plain(t,k,x):
    """a row of glyphs without the ones that the layer k passes over"""
    sk=t.q.skip[k]; return tuple(g for g in x if g not in sk) if sk else x
def before(t,k,x,a):
    """what stands to the left of place a while the layer k works on it"""
    return plain(t,k,t.q.step(k,x[:a]))
class Fix(Trial):
    def __init__(t,s,T): super().__init__(s,T); t.has=[None]*len(t.q.L)
    def walk(t,u,i,x):
        super().walk(u,i,x)
        for k in range(i,len(t.q.L)):
            h=getattr(t,'has',None)
            if h and h[k] is not None: [h[k][g].add(u) for g in set(t.path[u][k])]
    def where(t,k,key,co):
        """pieces that show this row of glyphs to the layer k, with the right glyphs behind it"""
        if t.has[k] is None:
            t.has[k]=h=defaultdict(set)
            for u,p in t.path.items(): [h[g].add(u) for g in set(p[k])]
        h=t.has[k]; U=set.intersection(*[h.get(g,set()) for g in {*key,*[g for p,g in co.items() if p>0]}]); m=len(key); a=[(p,g) for p,g in co.items() if p>0]
        return [u for u in U for x in [plain(t,k,t.path[u][k])] if any(x[i:i+m]==key and all(at(x,i+p)==g for p,g in a) for i in range(len(x)-m+1))]
def rule(t,k,x,lt,a,b,z,l,r):
    """the rule "x[a:b] becomes z" with l neighbours before and r behind, and the index of the layer k with this rule in front"""
    key=x[a:b]; co={**{-i:lt[-i] for i in range(1,l+1)},**{b-a+i-1:x[b+i-1] for i in range(1,r+1)}}; N=learn.Rule({key[0]:z},key[1:],{p:frozenset([g]) for p,g in co.items()}); d=dict(t.q.at[k]); d[key[0]]=[t.q.entry(N,z)]+list(d.get(key[0],())); return N,d,key,co
def tries(t,u,y):
    """rules that put the piece u right, by layers: (layer, the row it gets, what stands before, from, to, new glyphs)"""
    good=t.q.seen(y); out=[]
    for k in range(len(t.q.L)-1,-1,-1):
        if type(t.q.rules(t.q.L[k])).__name__!='Rules': continue
        whole=t.path[u][k]; x=plain(t,k,whole)
        acts=[]; t.q.step(k,whole,spans=acts)
        for a,b,z in spots(x,plain(t,k,y))[:14]+[(a,b,x[a:b]) for a,b in acts]:      # or a stretch that a rule changes should stay as it is
            lt=before(t,k,x,a); full=rule(t,k,x,lt,a,b,z,min(3,len(lt)),min(3,len(x)-b))[1]      # with all the neighbours there are: when that doesn't help, fewer won't either
            if t.q.seen(t.q.run(whole,k,d=full))==good: out.append((k,x,lt,a,b,z))
    return out
def best(t,s,wt,u,R):
    """the best rule for a piece: (layer, rule, index, pieces it acts in, texts that turn right, texts that turn wrong)"""
    y=s.S.k(u); b=None; heavy=lambda q: sum(wt[x]>1 for x in q)
    for k,x,lt,a,e,z in tries(t,u,y):
        for l,r in WAYS:      # the fewest neighbours first
            if l>len(lt) or e+r>len(x): continue
            N,d,key,co=rule(t,k,x,lt,a,e,z,l,r)
            if t.q.seen(t.q.run(t.path[u][k],k,d=d))!=t.q.seen(y): continue
            U=t.where(k,key,co); some=R.sample(U,400) if len(U)>1200 else U; g,up,down=t.gain(t.ask(k,d,some),wt)
            if some is not U:
                if g<=0 or heavy(down): continue
                g,up,down=t.gain(t.ask(k,d,U),wt)
            if g>=3 and not heavy(down) and len(down)<=.1*len(up):      # one odd text that nobody writes is no reason for a rule
                v=(g,-l-r,k)
                if b is None or v>b[0]: b=(v,k,N,d,U,up,down)
                break
    return b and b[1:]
def put(t,k,N,d,U,up,down):
    """puts a rule in, and says how to take it out again"""
    old=t.q.L[k]; t.take(k,t.q.like(old,[N]+list(t.q.rules(old))),U,up,down); return k,old,U,up,down
def chain(t,s,wt,u):
    """no single rule helps where later layers would spoil the right form again. Then one rule sets it, and a rule in each of those later layers leaves it alone. None of them may spoil any other text"""
    y=s.S.k(u); good=t.q.seen(y); heavy=lambda q: sum(wt[x]>1 for x in q); plain_=lambda k: type(t.q.L[k]).__name__=='Rules'
    def harmless(k,x,a,e,z):
        lt=before(t,k,x,a)
        for l,r in WAYS:
            if l>len(lt) or e+r>len(x): continue
            N,d,key,co=rule(t,k,x,lt,a,e,z,l,r); w=t.q.step(k,t.path[u][k],d)
            if t.q.seen(w)!=good: continue
            U=t.where(k,key,co); g,up,down=t.gain(t.ask(k,d,U),wt)
            if not down: return k,N,d,U,up,down
    for k in range(len(t.q.L)-1,-1,-1):
        if not plain_(k): continue
        x=t.path[u][k]
        for a,e,z in [q for q in spots(x,y) if t.q.seen(x[:q[0]]+q[2]+x[q[1]:])==good][:3]:
            back=[]; c=harmless(k,x,a,e,z)
            while c and len(back)<9:
                back.append(put(t,*c)); c=None
                if t.q.seen(t.end[u])==good: return len(back)
                j=next((j for j in range(k+1,len(t.q.L)) if t.q.seen(t.q.step(j,t.path[u][j]))!=good),None)      # the next layer that spoils it
                if j is None: break
                acts=[]; w=t.path[u][j]; t.q.step(j,w,spans=acts); w=plain(t,j,w)
                for b,f in acts:
                    c=harmless(j,w,b,f,w[b:f])
                    if c: break
            for q,old,U,up,down in reversed(back): t.take(q,old,U,down,up)
    return 0
def fixup(n,sc,say=print,limit=float(os.environ.get('LIMIT','900'))):
    t0=time.time(); s,p,d,hand=opened(n,sc)
    if not all(map(Quick.able,s.layers)): say(n,sc,'has rules of another kind, left as it is',flush=True); return
    if not s.layers or type(s.layers[0]).__name__!='Rules': s.layers.insert(0,learn.Rules())
    s.layers.append(learn.Rules()); T,wt=lessons(s,sc,seed=53,most=int(os.environ.get('MOST','60000'))); t=Fix(s,T); T=t.T; wrong=lambda: [x for x in T if x not in t.right]; words=lambda q: sum(wt[x]>1 for x in q); w=wrong(); w0,o0=words(w),len(w)-words(w); new=0; R=random.Random(3); say(n,sc,len(T),'texts, wrong words',w0,', other texts',o0,round(time.time()-t0),'s',flush=True)
    pieces=sorted({u for x in w for u in t.cut[x]},key=lambda u:(-sum(wt[x] for x in t.of[u] if x not in t.right),len(u),u)); hard=[]; ok=lambda u: t.q.seen(t.end[u])==s.S.v(u)
    for u in pieces:
        if time.time()-t0>limit: say('   out of time'); break
        if ok(u): continue
        b=best(t,s,wt,u,R)
        if b: put(t,*b); new+=1
        else: hard.append(u)
    for u in hard:
        if time.time()-t0<limit and not ok(u) and any(wt[x]>1 and x not in t.right for x in t.of[u]): new+=chain(t,s,wt,u)
    w=wrong(); w1,o1=words(w),len(w)-words(w); L=[l for l in t.q.L if len(t.q.rules(l))]
    if new:
        s.layers=L; M=s.build(); off=[x for x in T if M.v(x)!=t.view(x)]; real=w1+sum((M.v(x)!=t.aim[x])-(x not in t.right) for x in off if wt[x]>1)
        if real<w0 or real==w0 and len(off)<20: d['layers']=L+hand; book.dump(d,p)
        say('   a font agrees but for',len(off),'texts, wrong words in the font',real,off[:6],flush=True)
    say(n,sc,'words wrong before',w0,'after',w1,'; other texts',o0,'->',o1,'of',len(T),'; new rules',new,'; still wrong',[x for x in w if wt[x]>1][:10],round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(fixup,[tuple(a.split(':')) for a in sys.argv[1:]],1)
