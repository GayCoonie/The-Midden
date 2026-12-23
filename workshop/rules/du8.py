"""Duployan: ask more, on purpose: every form a letter was seen in, followed by the same few letters, so forms can be sorted into kinds"""
from du7 import *
if __name__=='__main__':
    t0=time.time(); R=random.Random(4); kinds={}
    for b in L: kinds.setdefault(tuple(f(A[a,b][0][0]) for a in L),[]).append(b)
    kn=list(kinds.values()); nk={b:i for i,v in enumerate(kn) for b in v}; way=defaultdict(dict)      # form -> {kind of next letter: how to get it}
    for k,(x,_) in sorted(list(A.items())+list(B.items()),key=lambda q:len(q[0])):
        for i in range(len(k)-1):
            if x[i]: way[x[i][0][0]].setdefault(nk[k[i+1]],k[:i+1])
    Q=set()
    for p,d in way.items():
        opts=[(kd,pre) for kd,pre in d.items()]; R.shuffle(opts)
        for kd,pre in opts[:6]:
            for c in R.sample(kn[kd],min(2,len(kn[kd]))):
                for m in [None]+[R.choice(v) for v in kn]: Q.add(pre+(c,)+((m,) if m else ()))
    Q=[q for q in Q if q not in A and q not in B]; print('forms',len(way),'to ask',len(Q),flush=True); R.shuffle(Q); Q=Q[:150000]
    C={}
    with Pool(4) as p:
        for x in p.imap_unordered(go2,[Q[i::600] for i in range(600)]):
            C.update(x)
            if time.time()-t0>85: p.terminate(); break
    pickle.dump(C,open('/tmp/du8.pkl','wb')); print('asked',len(C),round(time.time()-t0,1))
