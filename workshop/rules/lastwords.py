"""lastwords.py SOURCE:SCRIPT ... - the last step. Some words of the dictionaries still come out wrong after auto.py, polish.py and prune.py. This adds one more layer with a small rule for each wrong spot. A rule names the neighbours it needs, up to two or three on each side, and it is used only when it touches no other word and none of 40,000 other texts"""
import sys,os,pickle; from place import *; import learn
from collections import defaultdict
at=lambda b,i: b[i] if 0<=i<len(b) else '|'
WAYS=[(0,0),(0,1),(1,0),(1,1),(0,2),(2,0),(1,2),(2,1),(2,2),(0,3),(3,0),(1,3),(3,1),(2,3),(3,2),(3,3)]
def lastwords(n,sc,say=print):
    s=load(n,sc); p=SOLD+f'{n}_{sc}.pkl'; d=pickle.load(open(p,'rb')); way=str(d['hist'][0][0]) if d['hist'] else ''; learn.SPLIT='cut apart' in way or sc in KINS; learn.KIN.clear(); sc in KINS and kin(s)
    hand=s.layers[-1:] if d.get('hand') else []
    if hand: import hands; s.layers=s.layers[:-1]; s.S=hands.Undone(s.S,hands.Hand(s.S,n,sc))
    R=random.Random(31); cutp=s.late=='pres' and sc in INDIC; bits=lambda t: s.cut(t) if cutp else [t]; T=list(dict.fromkeys(s.words()+[s.ordered(R) for _ in range(20000)]+[t for t in (s.everyday(R) for _ in range(20000)) if t]*bool(s.K['H']))); real=len(s.words())
    N=s.build(); aim={}; good=set(); bad={}; first=set()
    for t in T:
        aim[t]=s.S.v(t)
        if N.v(t)==aim[t]: good.add(t)
        elif len(first)<100000: first.add(t)
    words=set(s.words()); G=set(); B={}
    for t in good:
        for b in bits(t): G.add(N.g(b))
    for t in first&words:
        for b in bits(t):
            if N.v(b)!=s.S.v(b): B[N.g(b)]=s.S.k(b)
    [B.pop(x) for x in list(B) if x in G]; E={x:learn.edits(x,y) for x,y in B.items()}; need={x[a:b] for x,q in E.items() for a,b,_,_ in q}; ls={len(k) for k in need}; here=defaultdict(list)
    for x in [*G,*B]:
        for m in ls:
            for i in range(len(x)-m+1):
                if x[i:i+m] in need: here[x[i:i+m]].append((x,i))
    done={(x,a):(b-a,B[x][c:e]) for x,q in E.items() for a,b,c,e in q}; rules={}; lost=0
    for x,q in E.items():
        mine=[]
        for a,b,c,e in q:
            key,out=x[a:b],B[x][c:e]
            for l,r in WAYS:
                co={**{-k:at(x,a-k) for k in range(1,l+1)},**{b-a+k-1:at(x,b+k-1) for k in range(1,r+1)}}
                if '|' in co.values() or not out: continue
                if all(done.get((y,i))==(len(key),out) for y,i in here[key] if all(at(y,i+k)==g for k,g in co.items())): mine.append((key,out,tuple(sorted(co.items())))); break
            else: mine=None; break
        if mine is None: lost+=1; continue
        for m in mine: rules[m]=1
    if not rules: say(n,sc,'nothing to mend, or no way to',len(B),flush=True); return
    old=s.layers; s.layers=old+[learn.Rules([learn.Rule({k[0]:o},k[1:],{p:frozenset([g]) for p,g in co}) for k,o,co in sorted(rules,key=lambda m:(-len(m[2]),m))])]; M=s.build(); w0,w1=[sum(X.v(t)!=aim[t] for t in T if t in words) for X in(N,M)]; o0,o1=[sum(X.v(t)!=aim[t] for t in T if t not in words) for X in(N,M)]
    if w1<w0 and o1<=o0+2: d['layers']=s.layers+hand; pickle.dump(d,open(p,'wb'))
    say(n,sc,'words',len(words),'wrong before',w0,'after',w1,'; other texts',len(T)-len(words),'wrong before',o0,'after',o1,'; new rules',len(rules),'spots without a safe rule',lost,flush=True)
if __name__=='__main__':
    with __import__('multiprocessing').Pool(int(os.environ.get('JOBS',4))) as P: P.starmap(lastwords,[tuple(a.split(':')) for a in sys.argv[1:]],1)
