"""prune.py SOURCE:SCRIPT ... - takes out learned rules that do more harm than good. Such a rule can come from a handful of odd texts, and then it swallows the vowel sign of an ordinary word.
quick.py says which rules act in the words that come out wrong. Each of those is left out once, and it goes for good when the texts it acts in come out better without it. WRONG=DIRECTORY has words that everyword.py found wrong"""
import sys,os,book; from place import *; from quick import Quick
from collections import defaultdict
def lessons(s,sc,seed=77,most=15000):
    """texts to judge rules by, with weights: words of the dictionaries, the words that were wrong lately, everyday words, and made-up texts"""
    R=random.Random(seed); W=s.words(); q=os.environ.get('WRONG','')+f'/{sc}.json'; more=json.load(open(q)) if os.path.exists(q) else []; W=R.sample(W,min(len(W),most))+more; real=[w for w in json.load(open('/home/claude/w/rules/words.json')).get(sc,[]) if all(ord(c) in s.cm for c in w)]
    T=list(dict.fromkeys(real+W+[t for t in (s.everyday(R) for _ in range(12000)) if t]*bool(s.K['H'])+[s.ordered(R) for _ in range(12000)]+[t for t in (s.plain(R) for _ in range(4000)) if t])); wt={t:1 for t in T}; wt.update((w,30) for w in W); wt.update((w,60) for w in real); return T,wt
def opened(n,sc):
    """the script without its last layer when that one is written by hand"""
    s=load(n,sc); p=SOLD+f'{n}_{sc}.json'; d=book.load(p); hand=s.layers[-1:] if d.get('hand') else []
    if hand: import hands; s.layers=s.layers[:-1]; s.S=hands.Undone(s.S,hands.Hand(s.S,n,sc))
    s.layers=list(s.layers); return s,p,d,hand
class Trial:
    """all the texts, what every layer gets from them and which rules act where. Texts are cut into the pieces that the shaper keeps apart"""
    def __init__(t,s,T,aim=None):
        t.s=s; t.q=q=Quick(s); t.T=T; t.aim=aim or {x:s.S.v(x) for x in T}; t.cut={x:tuple(q.cut(x)) for x in T}; t.of=defaultdict(list); t.path={}; t.fired={}; t.end={}; t.by=[defaultdict(set) for _ in q.L]
        for x,us in t.cut.items():
            for u in set(us): t.of[u].append(x)
        for u in t.of: t.walk(u,0,q.E.g(u))
        M=s.build(); t.odd={x for x in T if t.view(x)!=M.v(x)}; T[:]=[x for x in T if x not in t.odd]; t.right={x for x in T if t.view(x)==t.aim[x]}      # the shaper sees a few texts in another way: they don't take part
    def walk(t,u,i,x):
        """follow a piece from the layer i on, and write down what happens"""
        for k in range(i,len(t.q.L)):
            for r in t.fired.get(u,())[k:k+1]: [t.by[k][w].discard(u) for w in r]
        p=[]; f=[]; y=t.q.run(x,i,path=p,fired=f); t.path[u]=(t.path[u][:i] if u in t.path else [])+p; t.fired[u]=(t.fired[u][:i] if u in t.fired else [])+f; t.end[u]=y
        for k,r in enumerate(f,i): [t.by[k][w].add(u) for w in r]
    def view(t,x,new={}): return t.q.seen([g for u in t.cut[x] for g in new.get(u,t.end[u])])
    def ask(t,i,d,U):
        """the pieces that end in another way when the layer i follows the index d"""
        new={}
        for u in U:
            y=t.q.step(i,t.path[u][i],d)
            if y!=(t.path[u][i+1] if i+1<len(t.q.L) else t.end[u]):
                y=t.q.run(y,i+1)
                if y!=t.end[u]: new[u]=y
        return new
    def gain(t,new,wt):
        """what that is worth: the weight of the texts that turn right, less that of the ones that turn wrong"""
        up=[]; down=[]
        for x in {x for u in new for x in t.of[u]}:
            ok=t.view(x,new)==t.aim[x]
            if ok!=(x in t.right): (up if ok else down).append(x)
        return sum(wt[x] for x in up)-sum(wt[x] for x in down),up,down
    def take(t,i,l,U,up,down): 
        """the layer i becomes l"""
        t.q.L[i]=l; t.q.at[i]=t.q.index(t.q.rules(l))
        for u in U: t.walk(u,i,t.path[u][i])
        t.right.update(up); t.right.difference_update(down)
def without(d,r):
    """the index of a layer without one rule"""
    e=dict(d)
    for g in r.first: e[g]=[q for q in d[g] if q[4] is not r]
    return e
def prune(n,sc,say=print):
    t0=time.time(); s,p,d,hand=opened(n,sc)
    if not all(map(Quick.able,s.layers)): say(n,sc,'has rules of another kind, left as it is',flush=True); return
    T,wt=lessons(s,sc,most=int(os.environ.get('MOST','15000'))); t=Trial(s,T); gone=0; wrong=lambda: [x for x in T if wt[x]>1 and x not in t.right]; w0=len(wrong()); say(n,sc,len(T),'texts, wrong words',w0,', seen in another way',len(t.odd),flush=True)
    for turn in range(3):
        g0=gone
        for i in range(len(t.q.L)):
            if type(t.q.rules(t.q.L[i])).__name__!='Rules': continue
            told={u for x in wrong() for u in t.cut[x]}; c=[r for r in t.q.rules(t.q.L[i]) if t.by[i].get(id(r),set())&told]
            for r in c:
                e=without(t.q.at[i],r); U=list(t.by[i].get(id(r),()))
                if not t.gain(t.ask(i,e,[u for u in U if u in told]),wt)[1]: continue
                b,up,down=t.gain(t.ask(i,e,U),wt)
                if b>0: say(n,sc,'layer',i,'one rule out',dict(list(r.first.items())[:2]),r.rest,'acts in',len(U),'gain',b,flush=True); t.take(i,t.q.like(t.q.L[i],[q for q in t.q.rules(t.q.L[i]) if q is not r]),U,up,down); gone+=1
        if gone==g0: break
    if gone:
        s.layers=t.q.L; M=s.build(); off=sum(M.v(x)!=t.view(x) for x in T); say('   a font agrees but for',off,'texts',flush=True)
        if off<20: d['layers']=t.q.L+hand; book.dump(d,p)
    say(n,sc,'rules taken out:',gone,', wrong words',w0,'->',len(wrong()),round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(prune,[tuple(a.split(':')) for a in sys.argv[1:]],1)
