"""place.py - finds where marks go by looking at where the source font puts them, and fits anchors of our own: one spot per kind of mark on every letter.
Usage: place.py SOURCE:SCRIPT ... ; adds the answer to sol/SOURCE_SCRIPT.json"""
import numpy as np; from auto import *
def load(n,sc):
    s=Solver(n,sc); p=SOLD+f'{n}_{sc}.json'
    if os.path.exists(p): d=book.load(p); s.CM,s.seeds,s.layers,s.marks,s.hist,s.late=d['CM'],d['seeds'],d['layers'],d['marks'],d['hist'],d['late']; s.place=d.get('place'); s.wide=d.get('wide'); s.subs=d.get('subs',set()); s.cons=d.get('cons',set())
    else: s.CM={}; s.seeds=[]; s.layers=[]; s.hist=[]; s.place=s.wide=None
    return s
HOME={'Tibt':'NotoSerifTibetan','Sinh':'NotoSansSinhala','Diak':'NotoSerifDivesAkuru',**dict.fromkeys(('Kawi','Tirh','Kthi','Gran','Bhks','Nand','Soyo'),'his')}      # the source font of a script, where it is not the merged one
near=lambda p,q,t=2: abs(p[0]-q[0])<=t and abs(p[1]-q[1])<=t
def mode(L):
    c=Counter(L); v,n=c.most_common(1)[0]; return v,sum(k for q,k in c.items() if near(q,v)),len(L)
def split(s,t):
    """[(base, its spot, [(mark, spot)...])] in reading order"""
    out=[]
    for g,k,x,y,a in s.S.raw(t):
        if g not in s.ink or g in s.subs and g not in s.marks: continue
        if g in s.marks and out: out[-1][2].append((g,(x,y)))
        else: out.append((g,(x,y),[]))
    return out
def classes(R,marks,bases,tol=1.5,no=()):
    """marks that keep the same distance on every letter form one kind. -> ({mark: (kind, own point)}, [ {base: spot} ])
    no: pairs that must not touch. A kind that would join them gets split"""
    K=[]; own={}; who=[]
    for m in sorted(marks,key=lambda m:-sum((b,m) in R for b in bases)):
        row={b:R[b,m] for b in bases if (b,m) in R}
        if not row: continue
        best=None
        for i,k in enumerate(K):
            if no and (any((b,m) in no for b in k if b not in row) or any((b,x) in no for b in row if b not in k for x in who[i])): continue
            com=[b for b in row if b in k]
            if not com: continue
            dx=sorted(row[b][0]-k[b][0] for b in com)[len(com)//2]; dy=sorted(row[b][1]-k[b][1] for b in com)[len(com)//2]
            if all(abs(row[b][0]-k[b][0]-dx)<=tol and abs(row[b][1]-k[b][1]-dy)<=tol for b in com) and len(com)>=min(len(row),3) and (best is None or len(com)>best[0]): best=(len(com),i,(dx,dy))
        if best: _,i,d=best
        else: i,d=len(K),(0,0); K.append({}); who.append([])
        who[i].append(m)
        own[m]=(i,(-d[0],-d[1]))
        for b,p in row.items(): K[i].setdefault(b,(p[0]-d[0],p[1]-d[1]))
    return own,K
def fit(s,n=20000,natural=False,settle=False):
    """natural: real words settle where a mark goes, then random texts, and only then the texts that try every mark on every form"""
    S=s.S; W=s.words(); T=s.texts(n)+(random.Random(4).sample(W,20000) if len(W)>20000 else W); R=random.Random(77)
    if s.sc in STACKS: import table; T+=[t for t in table.stacks(s,12000) if t]
    known={g for L in s.layers for q in (L[0] if isinstance(L,tuple) else L) for g in q.glyphs()}&s.ink; miss=known-{q[0] for t in T for q in S.raw(t)}
    for _ in range(4):      # forms that the rules know and no text has shown yet
        for t in ([s.plain(R) for _ in range(8000)]+[s.rnd(R) for _ in range(8000)] if miss else ()):
            q=miss&{q[0] for q in S.raw(t)} if t else ()
            if q: miss-=q; T.append(t)
    T=list(dict.fromkeys(T)); s.T=T; ms=sorted({c for k in 'MSDH' for c in s.K[k]}|{chr(c) for c in s.EX}); z=Counter(); big={}
    for t in T:
        for g,k,x,y,a in S.raw(t):
            if g in s.ink: z[g,a==0]+=1; big[g]=max(big.get(g,0),abs(a))
    old=s.marks; wide=set(s.wide or ()); way={}
    flat=lambda: {g for g,b in z if b and (not z[g,False] or (z[g,True]>1.5*z[g,False] or big[g]<=250) and g not in wide and g not in s.subs)}      # some signs get a little room in rare places, and still stand on their letter
    s.marks=flat()
    room=3
    for t in sorted(T,key=len):      # every letter form with every mark: the mark goes in right after the letter, wherever that stands in a text
        r=S.raw(t); ks=sorted({q[1] for q in r}); at={}
        for g,k,*_ in r: at.setdefault(k,[]).append(g)
        for k in ks:
            b=[g for g in at[k] if g in s.ink and g not in s.subs and g not in s.marks]
            if len(b)!=1: continue
            nx=min((q for q in ks if q>k),default=len(t))
            if nx<len(t) and s.o and at.get(nx) and all(g in s.marks for g in at[nx]): continue
            w=way.setdefault((b[0],*[g for g in at[k] if g in s.marks]),[])
            if len(w)<room: w.append((t[:nx],t[nx:]))
    Q=[]
    for i in range(room):
        q=[v[i][0]+m+v[i][1] for v in way.values() if len(v)>i for m in ms]
        if i==0 or len(Q)+len(q)<260000: Q+=q
    known={g for g,_ in z}
    for t in Q:      # forms that only these texts bring up
        for g,k,x,y,a in S.raw(t):
            if g in s.ink and g not in known: z[g,a==0]+=1; big[g]=max(big.get(g,0),abs(a))
    s.marks=flat(); new=s.marks-old-s.subs      # the rules went over these signs before, so they have to see them still
    s.layers=[(r[0],frozenset(r[1])|new,*r[2:]) if isinstance(r,tuple) and r[1] is not None else r for r in s.layers]
    s.T2=Q; first=defaultdict(list); tier=defaultdict(dict); real=s.words() if natural else []; nxt=defaultdict(list); moved=Counter(); far=defaultdict(list); gy=s.t['glyf']; ky=1000/s.t['head'].unitsPerEm; low={}
    def below(g,y):      # does the mark hang under the letter? its ink as it stands in this text
        q=gy[g]; return (q.yMin+q.yMax)/2*ky+y<200 if q.numberOfContours else False
    for tr,t in [(0,t) for t in real]+[(1,t) for t in T]+[(2,t) for t in Q]:
        for b,p,M in split(s,t):
            if p[1]: moved[b,p[1]]+=1
            side=[below(m,q[1]-p[1]) for m,q in M]
            for i,(m,q) in enumerate(M):
                rel=(q[0]-p[0],q[1]-p[1]); low.setdefault(m,Counter())[side[i]]+=1
                j=next((j for j in range(i-1,-1,-1) if side[j]==side[i]),None)
                if j is not None and j<i-1: far[M[j][0],m].append((b,rel,(q[0]-M[j][1][0],q[1]-M[j][1][1]),None,tr))
                if i==0:
                    first[b,m].append(rel)
                    if natural: tier[b,m].setdefault(tr,[]).append(rel)
                else: nxt[M[i-1][0],m].append((b,rel,(q[0]-M[i-1][1][0],q[1]-M[i-1][1][1]),M[0][0] if i>1 else None,tr))
    R={k:mode(tier[k][min(tier[k])] if natural else v)[0] for k,v in first.items()}; odd=sum(mode(v)[1]<len(v) for v in first.values())
    if settle: nxt,far=({k:[q for q in v if q[4]==w] for k,v in D.items() for w in (min(q[4] for q in v),)} for D in (nxt,far))
    nx1={k:[q for q in v if q[3] is None] or v for k,v in nxt.items()}      # best seen where only one mark stands between
    def stack():
        Z={}
        for (p,m),v in nx1.items():
            w=[q for q in v if (q[0],m) in R]; kb=sum(near(R[q[0],m],q[1],3) for q in w); r,k,l=mode([q[2] for q in w or v])
            if w and (kb>=.995*len(w) or kb>=k) or not w and k<.95*l: continue
            Z[p,m]=r      # neither the letter nor the mark before settles it otherwise
        return Z
    Z=stack(); late=defaultdict(list)      # letters that never show this mark first, because they always carry a dot of their own: only texts where the mark before does not carry this one
    for (p,m),v in nx1.items():
        if (p,m) in Z: continue
        for b,rel,*_ in v:
            if (b,m) not in R: late[b,m].append(rel)
    for k,v in late.items(): R[k]=mode(v)[0]
    Z=stack()
    low={m:c[True]>c[False] for m,c in low.items()}; far={k:v for k,v in far.items() if low[k[0]]==low[k[1]]}; sides=[]      # marks above and marks below: in a pile, each goes by the one before it on its own side
    for lo in (True,False):
        F={}
        for (p,m),v in far.items():
            if low[p]!=lo: continue
            w=[q for q in v if (q[0],m) in R]; kb=sum(near(R[q[0],m],q[1],3) for q in w); g,k,l=mode([q[2] for q in v])
            if k>=.6*l and not(w and kb>=.9*len(w)): F[p,m]=g
        if F: F.update({(p,m):o for (p,m),o in Z.items() if low.get(p)==lo==low.get(m)}); sides.append((*classes(F,{m for _,m in F},sorted({p for p,_ in F}),no={(p,m) for (p,m) in {**far,**nx1} if low.get(p)==lo==low.get(m)}-set(F)),sorted(m for m in low if low[m]==lo)))
    bases=sorted({b for b,_ in R}); own,K=classes(R,{m for _,m in R},bases); own2,K2=classes(Z,{m for _,m in Z},sorted({p for p,_ in Z}),no={k for k in nx1 if k not in Z})
    gl=s.t['glyf']; k_=1000/s.t['head'].unitsPerEm; mid=lambda g:(gl[g].xMin+gl[g].xMax)/2*k_; med=lambda v:float(np.median(v)); fresh=sorted(known-s.marks-s.subs-set(bases))
    for k in K:      # a letter that never met a mark carries it where most letters do
        if len(k)>9:
            x,y=med([p[0]-mid(b) for b,p in k.items()]),med([p[1] for p in k.values()])
            for b in fresh: k[b]=(round(x+mid(b)),round(y))
    s.place=dict(own=own,K=K,own2=own2,K2=K2,sides=sides); s.moved=moved
    s.info2=f'marks {len(s.marks)} letters {len(bases)} kinds {len(K)}, places that vary {odd} of {len(first)}; mark on mark {len(Z)} pairs, kinds {len(K2)}; letters off the line {len(moved)}; {len(fresh)} letters met no mark'
def put(s,L,sc,shift={}):
    P=s.place; sx=lambda b:shift.get(b,0); f=('mark',) if s.late!='pres' and s.sc not in INDIC else ('abvm','mark') if not P.get('abvm') else ('abvm',)      # under 'mark' a shaper lets an invisible joiner part a letter from its mark, under 'abvm' alone it does not; joiner.py finds out what the source does
    if P.get('wide'): L.room(P['wide'],feats=f,scripts=sc)
    if P['own']: 
        B=defaultdict(dict)
        for i,k in enumerate(P['K']):
            for b,p in k.items(): B[b][f'{i:03d}']=(p[0]+sx(b),p[1])
        for w in [f]+[('abvm',)]*bool(P.get('abvm') and f==('mark',)): L.markbase({m:(f'{i:03d}',p) for m,(i,p) in P['own'].items()},dict(B),feats=w,scripts=sc)      # elsewhere 'mark' has to stay, or the shaper starts to guess
    if P['own2']: heap(P['own2'],P['K2'],(set(P['own2'])|{b for k in P['K2'] for b in k}) if P.get('filter') else None,L,scripts=sc)
    piles(P,L,scripts=sc)
    for r in P.get('nudge',()): pushes(r,L,f,sc)
def pushes(R,L,f,sc):
    """what nudge.py found: marks that stand elsewhere beside some neighbours. A '|' among them is the edge of a text, and no rule can ask for that: such a rule is left out"""
    q=[]
    for b,own,m,a,d in R:
        z=[[g-{'|'} for g in side] for side in ([*b,*own],a)]
        if all(z[0]) and all(z[1]): q.append((z[0],m,z[1],d))
    if q: L.push(q,feats=f,scripts=sc)
def heap(own,K,only,L,**k):
    for a in range(0,len(K),8):      # eight kinds to a table, so that none grows too big
        B=defaultdict(dict)
        for i,q in enumerate(K[a:a+8],a):
            for b,p in q.items(): B[b][f'{i:03d}']=p
        L.markbase({m:(f'{i:03d}',p) for m,(i,p) in own.items() if a<=i<a+8},dict(B),mk=True,markset=only,feats=('mkmk',),**k)
def piles(P,L,**k):
    """the rules for marks that pass over marks of the other side"""
    for own,K,only in P.get('sides',()): heap(own,K,set(only),L,**k)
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
def guests(s):
    """marks that belong to no single script, and that the source does put on letters of this one"""
    if s.sc in('Zyyy','Zinh'): return ()
    B=(s.K['main'] or s.K['C'] or s.K['X'])[:8]; out=[]
    for c in s.cm:
        if c in s.cs or CAT.get(c) not in('Mn','Me') or UD.script(chr(c))!='Zinh' or 0x300<=c<0x370 or 0xfe00<=c<=0xfe2f or c>=0xe0100: continue
        n=0
        for b in B:
            q=S=s.S.raw(b+chr(c)); a=s.S.raw(b)
            if len(q)==len(a)+1 and a and not (q[-1][2]==sum(z[4] for z in a) and q[-1][3]==0) and q[-1][4]==0 and not any(s.o[1]==z[0] or 'uni25CC'==z[0] for z in q): n+=1
        if n>=max(1,.5*len(B)): out.append(c)
    return tuple(out)
def run(n,sc,out=print,extra=None):
    s=load(n,sc); s.EX=guests(s) if extra is None else extra; s.extra=tuple(sorted({*s.extra,*s.EX})); R=random.Random(123); TE=[t for t in (s.rnd(R) for _ in range(10000)) if t]; W=s.words(); W=R.sample(W,20000) if len(W)>20000 else W; res=[]
    for nat,settle in ((False,False),(True,False),(True,True)):
        if nat and max(r[0] for r in res)>=.995*(1+bool(W)): break
        fit(s,natural=nat,settle=settle)
        for flt in (False,True):
            s.place['filter']=flt; N=s.build(pos=lambda L,q:put(s,L,q)); a=check(s,N,W); b=check(s,N,TE); res.append((a[0]+b[0],a,b,flt,s.place,s.info2+(' natural' if nat else '')+(' settled' if settle else '')))
    best=max(res,key=lambda r:r[0]); s.place=best[4]; s.info2=best[5]; s.place['filter']=best[3]; s.N=s.build(pos=lambda L,q:put(s,L,q)); out(n,sc,'words placed %s'%(best[1][0] if W else '-'),'random placed %.4f'%best[2][0],'same shapes',best[2][1],'of',len(TE),s.info2,round(time.time()-s.t0,1),flush=True)
    s.badp=best[1][2]+best[2][2]; return s
def showp(s,k=6):
    for t in s.badp[:k]:
        a=split(s,t); S0=s.S; s.S=s.N; b=split(s,t); s.S=S0; rel=lambda q:[(g,)+tuple((m,w[0]-p[0],w[1]-p[1]) for m,w in M) for g,p,M in q if M]; print('   ',t.encode('unicode_escape').decode(),'want',rel(a),'got',rel(b))
def save2(s):
    p=SOLD+f'{s.name}_{s.sc}.json'; d=book.load(p) if os.path.exists(p) else dict(name=s.name,sc=s.sc,tag=s.tag,late=s.late,CM=s.CM,seeds=s.seeds,layers=s.layers,hist=s.hist,cs=s.cs,extra=s.extra,subs=s.subs,cons=s.cons); d['place']=s.place; d['marks']=s.marks; d['layers']=s.layers; d['extra']=s.extra; book.dump(d,p)
if __name__=='__main__':
    for a in sys.argv[1:]: s=run(*a.split(':')); showp(s); save2(s)
