"""table.py - for scripts that build tall stacks: a list of the stacks that people write, each with the shapes the source font answers with, comes first; the learned rules see what is left"""
from auto import *
import learn
STACK=re.compile('[^\u0f71-\u0f84\u0f8d-\u0fbc][\u0f71-\u0f84\u0f8d-\u0fbc]*')
def parts(s,t):
    """a text cut into stacks"""
    if s.sc=='Tibt': return STACK.findall(t)
    return s.cut(t)
def stacks(s,n,loose=()):
    """the stacks to list, and longer ones that only show what can follow what"""
    R=random.Random(31); K=s.K; q=Counter()
    if s.sc=='Tibt':
        for _ in range(100000): q.update(STACK.findall(tib(R)))
        for w in s.words(): q.update(STACK.findall(w))
        C=[chr(c) for c in range(0xf40,0xf6d) if c in s.cm]; S=[chr(c) for c in range(0xf90,0xfbd) if c in s.cm]
        for a in C:
            for b in S: q[a+b]+=1; q[a+b+'\u0f74']+=1
    else:
        C=K['main'] if len(K['main'])>9 else K['C']; H=K['H']; M=['']+K['M']; V=K['V']
        E=['']+[e for e in K['S']+K['D'] if e not in loose]; two=[a+h+b for h in H for a in C for b in C]
        for m in M:
            for e in E:
                for a in C+V: q[a+m+e]+=1
        two+=[a+h+b for h in H for a in V for b in C] if len(V)<4 else []
        for e in E: q.update(a+e for a in two)
        for p in K['P'][:0 if getattr(s,'pre',0) else 12]: q.update(p+a+m for a in C for m in M); q.update(p+a for a in (two if len(two)<3000 else R.sample(two,3000)))      # signs written before a letter
        for a in (R.sample(two,int(n/len(M))) if len(two)*len(M)>n else two): q.update(a+m for m in M)
    return list(q)
def front(s,n=30000):
    s.layers=list(getattr(s,'pre',())); N=s.build(); R=random.Random(7); q=[t for t in stacks(s,2000) if t]; one=[t for t in q if len(t)==1]; X=[one,R.sample(q,min(300,len(q)))]; loose={}
    for e in s.K['S']+s.K['D']:      # signs that simply follow, whatever the stack is, need no list of their own
        z=Counter(); fine=True
        for Y in X:
            ok=k=0
            for x in Y:
                g,w=N.g(x),N.g(x+e)
                if w[:-1]!=g: continue
                k+=1; ok+=s.S.v(x+e)[:-1]==s.S.v(x); z[w[-1]]+=1
            fine=fine and k>10 and ok>=.97*k
        if fine: loose[e]=z.most_common(1)[0][0]
    L=[t for t in stacks(s,n,loose) if t]; far=[p for _ in range(20000) for p in parts(s,(s.plain if R.random()<.5 else s.rnd)(R))]; inn=set(); cross=set(); raw={t:N.g(t) for t in dict.fromkeys(L+far)}
    for t,g in raw.items(): inn|=set(zip(g,g[1:]))
    A=list(raw)
    for _ in range(40000):
        a,b=R.choice(A),R.choice(A)
        if raw[a] and raw[b] and N.g(a+b)==raw[a]+raw[b] and parts(s,a+b)==[a,b]: cross.add((raw[a][-1],raw[b][0]))
    inn={(a,b) for a,b in inn if b not in loose.values()}; both=inn&cross; inn-=cross; after=defaultdict(set); before=defaultdict(set)
    begin={raw[t][0] for t in L if raw[t] and 'uni25CC' not in raw[t]}      # what a stack can begin with; after a sign that joins nothing, such a glyph begins the next one
    for a,b in inn: after[a].add(b)
    joins={g for g in after if sum(x in begin for x in after[g])*2>len(after[g])}      # a sign that joins letters, or stands before one
    for a in list(after):
        if a not in joins: after[a]-=begin
        for b in after[a]: before[b].add(a)
    out=learn.Table(); by=defaultdict(list); seen={}
    for t in L:
        g,v=raw[t],s.S.v(t)
        if 0<len(g)<=6 and g!=v and v and len(v)<=6 and seen.setdefault(g,v)==v: by[g]=v
    first={g[0] for g in by}; sets=defaultdict(list)
    for g in first:
        if before[g]: sets[frozenset(before[g])].append(g)
    for q,G in sets.items(): out.append(learn.Rule({g:(g,) for g in G},(),{-1:q}))      # inside a stack nothing begins
    nxt={k:set().union(*[after[g] for g in after if (g in joins)==k]) for k in(True,False)}; N=max(map(len,by),default=0)
    def ways(k,n):
        """what n more glyphs of the same stack can look like, after a glyph that joins or one that does not"""
        if n==0: return [()]
        r=[]
        for q in(True,False):
            S=frozenset(g for g in nxt[k] if (g in joins)==q)
            if S: r+=[(S,)+w for w in ways(q,n-1)]
        return r
    for n in range(N,0,-1):      # longest first. What is longer than n and was not found is left to the learned rules
        for k in(True,False):
            G=[g for g in sorted(first) if (g in joins)==k]
            if G: out+=[learn.Rule({g:(g,) for g in G},(),dict(enumerate(w,1))) for w in ways(k,n)]
        out+=[learn.Rule({g[0]:by[g]},g[1:],{}) for g in sorted(by) if len(g)==n]
    s.log('  a list of',len(by),'stacks from',len(L),'goes first;',len(both),'pairs could be one stack or two; signs that just follow:',len(loose),'of',len(s.K['S']+s.K['D']),round(time.time()-s.t0,1),flush=True)
    return out
if __name__=='__main__':
    a=sys.argv[1]; s=again(*a.split(':')) if len(sys.argv)>2 else Solver(*a.split(':'))
    if not s.seeds: s.seed()
    s.pre=forward(s) if s.sc=='Soyo' else []; s.front=front(s); s.layers=s.pre+[s.front]; learn.TIGHT=True; t=time.time(); s.N=s.build(); print('built',round(time.time()-t,1),learn.put.log[-3:])
    R=random.Random(99); T=list(dict.fromkeys(x for x in ((s.cluster(R) if s.sc!='Tibt' else tib(R)) for _ in range(6000)) if x)); T=[t for t in T if 'uni25CC' not in s.S.v(t)]; bad=[t for t in T if s.N.v(t)!=s.S.v(t)]; print('syllables',len(T),round(1-len(bad)/len(T),4)); W=s.words(); print('words',s.score(s.N,W)[0] if W else '-')
    for t in sorted(bad,key=len)[:12]: print('   ',t.encode('unicode_escape').decode(),'want',s.S.v(t),'got',s.N.v(t))
