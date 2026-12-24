"""putback.py SOURCE:SCRIPT ... - goes over all rules once more with fresh made-up texts. OLD has the directories of earlier rules, with ":" between them: a rule that is missing now, and that puts more of the texts right than it spoils, comes back at its old place. Then every rule that acts in a wrong text is left out once, and goes when the texts come out better without it.
A word weighs as much as thirty made-up texts, so no rule can come back that spoils a word for the sake of a few odd texts. WRONG=DIRECTORY has words that everyword.py found wrong: run the two in turns until its list is empty, with LEAST=1 after the first time, so that a change has to put a word right"""
import sys,os,book; from place import *; from quick import Quick; from prune import opened,without; from fixup import Fix
from collections import defaultdict
SEED=int(os.environ.get('SEED','5150')); MANY=int(os.environ.get('MANY','25000')); MOST=int(os.environ.get('MOST','40000')); LEAST=int(os.environ.get('LEAST','0'))
name=lambda r: (frozenset(r.first.items()),r.rest,frozenset((p,frozenset(c)) for p,c in r.co.items()))
def texts(s,sc):
    """the lessons, with weights"""
    R=random.Random(SEED); W=s.words(); q=os.environ.get('WRONG','')+f'/{sc}.json'; W=R.sample(W,min(len(W),MOST))+(json.load(open(q)) if os.path.exists(q) else []); real=[w for w in json.load(open('/home/claude/w/rules/words.json')).get(sc,[]) if all(ord(c) in s.cm for c in w)]
    odd=[t for f,k in ((s.ordered,1),(s.plain,1),(s.rnd,.6),(s.everyday,.6 if s.K['H'] else 0)) for t in (f(R) for _ in range(int(MANY*k))) if t]
    j=os.environ.get('JOINS',''); odd+=[t for t in (json.load(open(j)).get(sc,[]) if j else [])]
    T=list(dict.fromkeys(real+W+odd)); wt={t:1 for t in T}; wt.update((w,30) for w in W); wt.update((w,60) for w in real); return T,wt
def older(t,dirs,n,sc):
    """rules of earlier versions that are missing now: (layer, rule, the rule that stood before it)"""
    now=[[name(r) for r in t.q.rules(l)] if type(t.q.rules(l)).__name__=='Rules' else [] for l in t.q.L]; has=[set(k) for k in now]; seen=set(); out=[]
    for d in dirs:
        p=f'{d.rstrip("/")}/{n}_{sc}.json'
        if not os.path.exists(p): continue
        for l in book.load(p)['layers']:
            l=t.q.rules(l)
            if type(l).__name__!='Rules' or not len(l): continue
            K=[name(r) for r in l]; i=max(range(len(has)),key=lambda i:len(has[i]&set(K)),default=None)
            if i is None or len(has[i]&set(K))<.3*len(K): continue      # no such layer any more
            last=None
            for k,r in zip(K,l):
                if k in has[i]: last=k
                elif (i,k) not in seen: seen.add((i,k)); out.append((i,r,last))
    return out
def putback(n,sc,say=print):
    t0=time.time(); s,p,d,hand=opened(n,sc)
    if not s.layers or not all(map(Quick.able,s.layers)): say(n,sc,'has rules of another kind, left as it is',flush=True); return
    T,wt=texts(s,sc); t=Fix(s,T); T=t.T; wrong=lambda: [x for x in T if x not in t.right]; words=lambda q: sum(wt[x]>1 for x in q); w=wrong(); w0,o0=words(w),len(w)-words(w); inn=out=0; heavy=lambda q: sum(wt[x] for x in q); h0=heavy(w)
    def pieces(i,r):
        """pieces where the rule might act"""
        t.where(i,(next(iter(r.first)),),{}); h=t.has[i]; U=set().union(*[h.get(g,()) for g in r.first])
        for g in r.rest: U=U&h.get(g,set())
        for c in r.co.values():
            if len(U)>400 and len(c)<9: U=U&set().union(*[h.get(g,()) for g in c]) if not t.q.skip[i] else U
        return U
    for turn in range(3):
        g0=inn+out
        for i,r,last in older(t,os.environ.get('OLD','').split(':'),n,sc):
            if not any(u for u in pieces(i,r)): continue
            L=list(t.q.rules(t.q.L[i])); a=next((j+1 for j,q in enumerate(L) if name(q)==last),0) if last else 0; L.insert(a,r); at=dict(t.q.at[i])
            for g in r.first: at[g]=[t.q.entry(q,q.first[g]) for q in L if g in q.first]
            U=pieces(i,r); b,up,down=t.gain(t.ask(i,at,U),wt)
            if b>0 and words(up)-words(down)>=LEAST: t.take(i,t.q.like(t.q.L[i],L),U,up,down); inn+=1
        for i in range(len(t.q.L)):
            if type(t.q.rules(t.q.L[i])).__name__!='Rules': continue
            told={u for x in wrong() for u in t.cut[x]}
            for r in [r for r in t.q.rules(t.q.L[i]) if t.by[i].get(id(r),set())&told]:
                e=without(t.q.at[i],r); U=list(t.by[i].get(id(r),()))
                if not t.gain(t.ask(i,e,[u for u in U if u in told]),wt)[1]: continue
                b,up,down=t.gain(t.ask(i,e,U),wt)
                if b>1 and words(up)-words(down)>=LEAST: t.take(i,t.q.like(t.q.L[i],[q for q in t.q.rules(t.q.L[i]) if q is not r]),U,up,down); out+=1
        if inn+out==g0: break
    w=wrong(); off=0
    if inn+out:
        s.layers=t.q.L; M=s.build(); far=[x for x in T if M.v(x)!=t.view(x)]; off=len(far); w=wrong(); more=[x for x in far if x in t.right]
        if heavy(w+more)<h0 and words(w)+words(more)<=w0: d['layers']=t.q.L+hand; book.dump(d,p)      # judged by the font itself
    say(n,sc,len(T),'texts, wrong words',w0,'->',words(w),', other texts',o0,'->',len(w)-words(w),'; rules back',inn,', out',out,'; a font differs in',off,round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(putback,[tuple(a.split(':')) for a in sys.argv[1:]],1)
