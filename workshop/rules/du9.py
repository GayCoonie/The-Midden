"""Duployan forms, taught with the longer list"""
import du7; from du7 import *
def table(ks,B,few=.8):
    T=defaultdict(Counter)
    for k in ks:
        x=B[k][0]
        for i,c in enumerate(k): T[c,(f(x[i-1])[:1] or ('?',))[0] if i else E,k[i+1] if i<len(k)-1 else E,k[i+2] if i<len(k)-2 else E][f(x[i])]+=1
    return T
top=lambda q:max(q,key=q.get)
def merge2(rows,slack=.02):
    """like merge, but a few disagreements don't keep two forms apart; each goes to the kind it agrees with best"""
    out=[]
    for n,r in sorted(rows.items(),key=lambda q:-len(q[1])):
        best=None
        for g in out:
            com=[c for c in r if c in g[1]]
            if len(com)>=min(6,len(r)):
                ag=sum(top(g[1][c])==r[c] for c in com)/len(com)
                if ag>=1-slack and (best is None or (ag,len(com))>best[0]): best=((ag,len(com)),g)
        if best: g=best[1]; g[0].append(n)
        else: g=([n],defaultdict(Counter)); out.append(g)
        for c,v in r.items(): g[1][c][v]+=1
    return out
if __name__=='__main__':
    t0=time.time(); D=pickle.load(open('/tmp/du8.pkl','rb')); tr,te=split(); ALL={**A,**B,**D}; T=table(list(A)+tr+list(D),ALL)
    ki={}; [ki.setdefault(tuple(f(A[a,b][0][0]) for a in L),[]).append(b) for b in L]; nk={b:i for i,v in enumerate(ki.values()) for b in v}; nk[E]=E
    U=defaultdict(Counter)
    for (c,p,n,m),v in T.items(): U[c,p,nk[n]].update(v)
    rows=defaultdict(dict)
    for (c,p,n),v in U.items():
        w=top(v)
        if v[w]>=.8*sum(v.values()): rows[p][c,n]=w
    cl=merge2(rows); pk={p:i for i,c in enumerate(cl) for p in c[0]}; print('forms',len(rows),'kinds',len(cl),sorted((len(c[0]) for c in cl),reverse=True)[:60],round(time.time()-t0,1))
    V=defaultdict(Counter); W=defaultdict(Counter); X=defaultdict(Counter); Y=defaultdict(Counter)
    for (c,p,n,m),v in T.items(): q=pk.get(p); V[c,q,nk[n]].update(v); W[c,q,nk[n],nk[m]].update(v); X[c,nk[n]].update(v); Y[c,q].update(v)
    def guess(c,p,n,m):
        q=pk.get(p); w=W.get((c,q,n,m))
        if w: return top(w),'full'
        for nm,z in (('no second',V.get((c,q,n))),('no next',Y.get((c,q))),('no previous',X.get((c,n)))):
            if z: return top(z),nm
        return ('?',),'none'
    ok=l=lk=0; miss=Counter(); why=Counter(); ex=[]
    for k in te:
        x=B[k][0]; p=E; good=True
        for i,c in enumerate(k):
            real=(f(x[i-1])[:1] or ('?',))[0] if i else E
            g,w=guess(c,p,nk[k[i+1]] if i<len(k)-1 else E,nk[k[i+2]] if i<len(k)-2 else E); l+=1; lk+=g==f(x[i])
            if g!=f(x[i]):
                if good: why[w,pk.get(real) is None]+=1; miss['%X'%c]+=1; ex.append((w,'%X'%c,real,g,f(x[i]),nk[k[i+1]] if i<len(k)-1 else E))
                good=False
            p=(g or ('?',))[0]
        ok+=good
    print('never seen: words %.4f'%(ok/len(te)),'letters %.4f'%(lk/l),why,miss.most_common(20)); [print(e) for e in ex[:14]]
    pickle.dump((cl,nk,pk,dict(V),dict(W),dict(X),dict(Y)),open('/tmp/du9.pkl','wb')); print(round(time.time()-t0,1))
