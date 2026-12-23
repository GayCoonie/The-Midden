"""Duployan forms as one lookup: a letter, the form of the letter before, the kinds of the next two letters. Each letter has a class table of its own"""
from du3 import *
import numpy as np
from bb import *
A=pickle.load(open('/tmp/du.pkl','rb')); B=pickle.load(open('/tmp/du3.pkl','rb')); f=lambda q:tuple(g for g,_,_ in q); cm=t.getBestCmap(); nom={a:cm[a] for a in L}
assert len(set(nom.values()))==len(L); E='|'
SEC={g for x,_ in list(A.values())+list(B.values()) for q in x for g,_,_ in q[1:]}
def split(seed=2):
    ks=list(B); R=random.Random(seed); R.shuffle(ks); return ks[6000:],ks[:6000]
def cells(ks):
    T=defaultdict(Counter)
    for k in ks:
        x,_=(A if len(k)<3 else B)[k] if (k in A or k in B) else None
        for i,c in enumerate(k): T[c,(f(x[i-1])[:1] or ('?',))[0] if i else E,k[i+1] if i<len(k)-1 else E,k[i+2] if i<len(k)-2 else E][f(x[i])]+=1
    return T
def merge(rows):
    """rows {name: {cell: value}}: put names together that never disagree, the fullest first"""
    out=[]; 
    for n,r in sorted(rows.items(),key=lambda q:-len(q[1])):
        best=None
        for g in out:
            com=[c for c in r if c in g[1]]
            if com:
                ag=sum(g[1][c]==r[c] for c in com)
                if ag==len(com) and (best is None or ag>best[0]): best=(ag,g)
        if best: best[1][0].append(n); [best[1][1].setdefault(c,v) for c,v in r.items()]
        else: out.append(([n],dict(r)))
    return out
if __name__=='__main__':
    t0=time.time(); tr,te=split(); T=cells(list(A)+tr); print('cells',len(T),round(time.time()-t0,1))
    # kinds of the next letter, from all pairs
    first={}; 
    for b in L: first.setdefault(tuple(f(A[a,b][0][0]) for a in L),[]).append(b)
    nk={b:i for i,v in enumerate(first.values()) for b in v}; nk[E]=E
    U=defaultdict(Counter)
    for (c,p,n,m),v in T.items(): U[c,p,nk[n]].update(v)
    rows=defaultdict(dict)
    for (c,p,n),v in U.items():
        w,z=v.most_common(1)[0]
        if z>=.8*sum(v.values()): rows[p][c,n]=w
    cl=merge(rows); print('forms',len(rows),'kinds of form before',len(cl),sorted((len(c[0]) for c in cl),reverse=True)[:40],round(time.time()-t0,1)); pk={p:i for i,c in enumerate(cl) for p in c[0]}
    V=defaultdict(Counter); W=defaultdict(Counter); X=defaultdict(Counter); Y=defaultdict(Counter)
    for (c,p,n,m),v in T.items(): V[c,pk.get(p),nk[n]].update(v); W[c,pk.get(p),nk[n],nk[m]].update(v); X[c,nk[n]].update(v); Y[c,pk.get(p)].update(v)
    top=lambda q:q.most_common(1)[0][0]
    def guess(c,p,n,m):
        p=pk.get(p); q=W.get((c,p,n,m))
        if q and sum(q.values())>=1 and len(V[c,p,n])>1: return top(q)
        for q in (V.get((c,p,n)),Y.get((c,p)),X.get((c,n))):
            if q: return top(q)
        return ('?',)
    for nm,ks in (('taught',tr[:6000]),('never seen',te)):
        ok=l=lk=0; miss=Counter(); 
        for k in ks:
            x=B[k][0]; p=E; good=True
            for i,c in enumerate(k):
                g=guess(c,p,nk[k[i+1]] if i<len(k)-1 else E,nk[k[i+2]] if i<len(k)-2 else E); l+=1; lk+=g==f(x[i]); 
                if g!=f(x[i]): good=False; miss['%X'%c]+=1
                p=(g or ('?',))[0]
            ok+=good
        print(nm,'words %.4f'%(ok/len(ks)),'letters %.4f'%(lk/l),miss.most_common(12),round(time.time()-t0,1))
    pickle.dump((cl,nk,{k:top(v) for k,v in V.items()}),open('/tmp/du7.pkl','wb'))
