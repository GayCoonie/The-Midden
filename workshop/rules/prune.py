"""prune.py SOURCE:SCRIPT ... - takes out learned rules that do more harm than good. Such a rule can come from a handful of odd texts, and then it swallows the vowel sign of an ordinary word"""
import sys,os,pickle; from place import *
from collections import defaultdict
at=lambda b,i: b[i] if 0<=i<len(b) else "|"
def fits(r,g,b):
    """could this rule act somewhere in b? What stands before is left open, because it may have changed already"""
    k=(g,)+tuple(r.rest); return any(b[i:i+len(k)]==k and all(at(b,i+p) in c for p,c in r.co.items() if p>0) for i in range(len(b)))
def prune(n,sc,say=print):
    s=load(n,sc); p=SOLD+f'{n}_{sc}.pkl'; d=pickle.load(open(p,'rb')); hand=s.layers[-1:] if d.get('hand') else []
    if hand: import hands; s.layers=s.layers[:-1]; s.S=hands.Undone(s.S,hands.Hand(s.S,n,sc))
    L=s.layers=list(s.layers); R=random.Random(77); W=s.words(); q=os.environ.get('WRONG','')+f'/{sc}.json'; more=json.load(open(q)) if os.path.exists(q) else []; W=R.sample(W,min(len(W),15000))+more; real=[w for w in json.load(open('/home/claude/w/rules/words.json')).get(sc,[]) if all(ord(c) in s.cm for c in w)]
    T=list(dict.fromkeys(real+W+[t for t in (s.everyday(R) for _ in range(12000)) if t]*bool(s.K['H'])+[s.ordered(R) for _ in range(12000)]+[t for t in (s.plain(R) for _ in range(4000)) if t])); wt={t:1 for t in T}; wt.update((w,30) for w in W); wt.update((w,60) for w in real)
    aim={t:s.S.v(t) for t in T}; gone=0; bad=set(); score=lambda N,X: sum(wt[t] for t in X if N.v(t)==aim[t]); names=lambda t: t
    N=s.build(); wrong=[t for t in T if wt[t]>1 and N.v(t)!=aim[t]]; bad.update(wrong); say(n,sc,len(T),'texts, wrong words',len(wrong),flush=True)      # only rules that act in one of these are tried
    for i in range(len(L)):
        l=L[i]
        if type(l).__name__!='Rules': continue
        c=[r for r in l if r.co]
        if not c: continue
        s.layers=L[:i]; before=s.build(); at=defaultdict(list); atw=defaultdict(list); state={}; need={(g,)+tuple(r.rest) for r in c for g in r.first}; ls={len(k) for k in need}
        for t in T:
            g=before.g(t)
            for k in {g[a:a+m] for m in ls for a in range(len(g)-m+1)}&need: at[k].append(t); t in bad and atw[k].append(t)
            if t in bad: state[t]=g
        s.layers=L; full=s.build()
        hit=[(r,Y) for r in c for Y in [[t for g in r.first for t in atw[(g,)+tuple(r.rest)] if fits(r,g,state[t])]] if Y]; go=[]
        for k in range(0,len(hit),12):      # twelve rules at a time first: when nothing gets better without all twelve, they stay
            h=hit[k:k+12]; ids={id(r) for r,_ in h}; s.layers=L[:i]+[type(l)(q for q in L[i] if id(q) not in ids)]+L[i+1:]; M=s.build(); ok={t for _,Y in h for t in Y if M.v(t)==aim[t]}; go+=[(r,Y) for r,Y in h if ok.intersection(Y)]
        s.layers=L
        for r,Y in go:
            s.layers=L[:i]+[type(l)(q for q in L[i] if q is not r)]+L[i+1:]; M=s.build()
            if not any(M.v(t)==aim[t] for t in Y[:400]): s.layers=L; continue
            X=[]; [X.extend(at[(g,)+tuple(r.rest)][:2500]) for g in r.first]; X=list(dict.fromkeys(X))
            a,b=score(full,X),score(M,X)
            if b>a: say(n,sc,'layer',i,'one rule out',dict(list(r.first.items())[:2]),r.rest,'texts',len(X),'right before',a,'after',b,flush=True); L=s.layers; full=M; gone+=1
            else: s.layers=L
    if gone: s.layers=L; d['layers']=L+hand; pickle.dump(d,open(p,'wb'))
    say(n,sc,'rules taken out:',gone,flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(prune,[tuple(a.split(':')) for a in sys.argv[1:]],1)
