"""place.py - finds where marks go by looking at where the source font puts them, and fits anchors of our own: one spot per kind of mark on every letter.
Usage: place.py SOURCE:SCRIPT ... ; adds the answer to sol/SOURCE_SCRIPT.pkl"""
from auto import *
def load(n,sc):
    s=Solver(n,sc); p=SOLD+f'{n}_{sc}.pkl'
    if os.path.exists(p): d=pickle.load(open(p,'rb')); s.CM,s.seeds,s.layers,s.marks,s.hist,s.late=d['CM'],d['seeds'],d['layers'],d['marks'],d['hist'],d['late']; s.place=d.get('place'); s.subs=d.get('subs',set())
    else: s.CM={}; s.seeds=[]; s.layers=[]; s.hist=[]; s.place=None
    return s
near=lambda p,q,t=2: abs(p[0]-q[0])<=t and abs(p[1]-q[1])<=t
def mode(L):
    c=Counter(L); v,n=c.most_common(1)[0]; return v,sum(k for q,k in c.items() if near(q,v)),len(L)
def split(s,t):
    """[(base, its spot, [(mark, spot)...])] in reading order"""
    out=[]
    for g,k,x,y,a in s.S.raw(t):
        if g not in s.ink or g in s.subs: continue
        if g in s.marks and out: out[-1][2].append((g,(x,y)))
        else: out.append((g,(x,y),[]))
    return out
def classes(R,marks,bases,tol=1.5):
    """marks that keep the same distance on every letter form one kind. -> ({mark: (kind, own point)}, [ {base: spot} ])"""
    K=[]; own={}
    for m in sorted(marks,key=lambda m:-sum((b,m) in R for b in bases)):
        row={b:R[b,m] for b in bases if (b,m) in R}
        if not row: continue
        best=None
        for i,k in enumerate(K):
            com=[b for b in row if b in k]
            if not com: continue
            dx=sorted(row[b][0]-k[b][0] for b in com)[len(com)//2]; dy=sorted(row[b][1]-k[b][1] for b in com)[len(com)//2]
            if all(abs(row[b][0]-k[b][0]-dx)<=tol and abs(row[b][1]-k[b][1]-dy)<=tol for b in com) and len(com)>=min(len(row),3) and (best is None or len(com)>best[0]): best=(len(com),i,(dx,dy))
        if best: _,i,d=best
        else: i,d=len(K),(0,0); K.append({})
        own[m]=(i,(-d[0],-d[1]))
        for b,p in row.items(): K[i].setdefault(b,(p[0]-d[0],p[1]-d[1]))
    return own,K
def fit(s,n=20000):
    S=s.S; T=s.texts(n); s.T=T; ms=sorted({c for k in 'MSDH' for c in s.K[k]}|{chr(c) for c in s.EX}); z=Counter()
    for t in T:
        for g,k,x,y,a in S.raw(t):
            if g in s.ink: z[g,a==0]+=1
    s.marks={g for g,b in z if b and not z[g,False]}; way={}
    for t in sorted(T,key=len):
        q=split(s,t)
        if q and not q[-1][2]: way.setdefault(q[-1][0],[]).append(t) if len(way.get(q[-1][0],()))<3 else 0
    Q=[t+m for v in way.values() for t in v for m in ms]; s.T2=Q; first=defaultdict(list); nxt=defaultdict(list); moved=Counter()
    for t in T+Q:
        for b,p,M in split(s,t):
            if p[1]: moved[b,p[1]]+=1
            for i,(m,q) in enumerate(M):
                rel=(q[0]-p[0],q[1]-p[1])
                if i==0: first[b,m].append(rel)
                else: nxt[M[i-1][0],m].append((b,rel,(q[0]-M[i-1][1][0],q[1]-M[i-1][1][1]),M[0][0] if i>1 else None))
    R={k:mode(v)[0] for k,v in first.items()}; odd=sum(mode(v)[1]<len(v) for v in first.values())
    Z={}; free=0
    for (p,m),v in nxt.items():
        w=[q for q in v if (q[0],m) in R]; kb=sum(near(R[q[0],m],q[1],3) for q in w); r,k,l=mode([q[2] for q in v])
        if w and kb>=.995*len(w) or kb>=k: free+=1; continue
        Z[p,m]=r
        # else: neither the letter nor the mark before settles it
    bases=sorted({b for b,_ in R}); own,K=classes(R,{m for _,m in R},bases); own2,K2=classes(Z,{m for _,m in Z},sorted({p for p,_ in Z}))
    s.place=dict(own=own,K=K,own2=own2,K2=K2); s.moved=moved
    s.info2=f'marks {len(s.marks)} letters {len(bases)} kinds {len(K)}, places that vary {odd} of {len(first)}; mark on mark {len(Z)} pairs, kinds {len(K2)}; letters off the line {len(moved)}'
def put(s,L,sc,shift={}):
    P=s.place; sx=lambda b:shift.get(b,0); f=('mark',) if s.late!='pres' else ('abvm','mark')
    if P['own']: 
        B=defaultdict(dict)
        for i,k in enumerate(P['K']):
            for b,p in k.items(): B[b][f'{i:03d}']=(p[0]+sx(b),p[1])
        L.markbase({m:(f'{i:03d}',p) for m,(i,p) in P['own'].items()},dict(B),feats=f,scripts=sc)
    if P['own2']:
        B=defaultdict(dict)
        for i,k in enumerate(P['K2']):
            for b,p in k.items(): B[b][f'{i:03d}']=p
        L.markbase({m:(f'{i:03d}',p) for m,(i,p) in P['own2'].items()},dict(B),mk=True,markset=(set(P['own2'])|set(B)) if P.get('filter') else None,feats=('mkmk',),scripts=sc)
def check(s,N,ss,tol=4):
    n=ok=same=0; bad=[]
    for t in ss:
        a,b=split(s,t),None; S0=s.S
        if s.S.v(t)!=N.v(t): continue
        same+=1; s.S=N; b=split(s,t); s.S=S0
        if not any(q[2] for q in a): n+=1; ok+=1; continue
        n+=1; good=all(abs((q[0]-p[0])-(w[0]-u[0]))<=tol and abs((q[1]-p[1])-(w[1]-u[1]))<=tol for (_,p,M),(_,u,V) in zip(a,b) for (_,q),(_,w) in zip(M,V))
        ok+=good
        if not good and len(bad)<200: bad.append(t)
    return round(ok/max(1,n),4),same,bad
def run(n,sc,out=print,extra=()):
    s=load(n,sc); s.EX=extra; fit(s); R=random.Random(123); TE=[t for t in (s.rnd(R) for _ in range(10000)) if t]; W=s.words(); res=[]
    for flt in (False,True):
        s.place['filter']=flt; N=s.build(pos=lambda L,q:put(s,L,q)); a=check(s,N,W); b=check(s,N,TE); res.append((a[0]+b[0],a,b,flt))
    best=max(res,key=lambda r:r[0]); s.place['filter']=best[3]; s.N=s.build(pos=lambda L,q:put(s,L,q)); out(n,sc,'words placed %s'%(best[1][0] if W else '-'),'random placed %.4f'%best[2][0],'same shapes',best[2][1],'of',len(TE),s.info2,round(time.time()-s.t0,1),flush=True)
    s.badp=best[1][2]+best[2][2]; return s
def showp(s,k=6):
    for t in s.badp[:k]:
        a=split(s,t); S0=s.S; s.S=s.N; b=split(s,t); s.S=S0; rel=lambda q:[(g,)+tuple((m,w[0]-p[0],w[1]-p[1]) for m,w in M) for g,p,M in q if M]; print('   ',t.encode('unicode_escape').decode(),'want',rel(a),'got',rel(b))
def save2(s):
    p=SOLD+f'{s.name}_{s.sc}.pkl'; d=pickle.load(open(p,'rb')) if os.path.exists(p) else dict(name=s.name,sc=s.sc,tag=s.tag,late=s.late,CM=s.CM,seeds=s.seeds,layers=s.layers,hist=s.hist,cs=s.cs,extra=s.extra,subs=s.subs); d['place']=s.place; d['marks']=s.marks; pickle.dump(d,open(p,'wb'))
if __name__=='__main__':
    for a in sys.argv[1:]: s=run(*a.split(':')); showp(s); save2(s)
