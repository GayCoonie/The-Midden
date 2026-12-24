"""fill.py - Duployan, step 7: the finished table. (letter, how the letter before leaves, state of the rest) -> form, for every combination, also for those that no text has shown.
Forms that leave alike are put into one kind when the letters behind them agree. A gap is filled from the kinds and states that agree wherever both are known"""
from known import *
SEC={chr(c) for c in range(0x1bc70,0x1bc78)}
OUTG=GROUP
TANG={GR[chr(0x1bc78)],GR[chr(0x1bc7c)]}
def after(c,q,p):
    """what the next letter sees. A line drawn across a letter does not count, except across the two tangents. A vowel drawn as a full loop still shows which way the pen turned before it"""
    return go(c,label(c,q) if c in var else '',p)
KIND={}      # way of leaving -> its kind, once the kinds of the letters that are no loops are known
def go(c,l,p):
    if c not in var: return 'f%d'%PK[c]
    if c in SEC and p!='|' and not (isinstance(p,tuple) and p[0] in TANG): return p
    return (GR[c],l,p[2] if isinstance(p,tuple) and len(p)>2 else 'm%d'%KIND.get(p,0)) if 'circle' in l else (GR[c],l)
clean=lambda q: tuple(z for z in q if isinstance(z,str) or 'dotted' not in z[0])
def cells(it,T,lab):
    for s,x in it:
        x=tuple(map(clean,x))
        r=rests(s); p='|'
        for i,c in enumerate(s):
            if not x[i] or p is None: p=None; continue      # a circle of dots stands in here: the text broke a rule
            if x[i][0].startswith('uni25CC'): p=None; continue
            if c in var: l=label(c,x[i]); T[GR[c],p,r[i]][l]+=1; lab[c,l][x[i]]+=1
            p=after(c,x[i],p)
top=lambda q: max(q,key=q.get)
loop=lambda p: isinstance(p,tuple) and len(p)>2
def kinds(T,few=6,slack=.03,out=()):
    rows=defaultdict(dict); out=list(out)
    for (c,p,r),v in T.items():
        if not out or loop(p): rows[p][c,r]=top(v)
    for p,row in sorted(rows.items(),key=lambda q:-len(q[1])):
        best=None
        for g_ in out:
            com=[k for k in row if k in g_[1]]
            if not com: continue
            ag=sum(top(g_[1][k])==row[k] for k in com)/len(com); hint=guess(p)==guess(g_[0][0])
            if ag>=1-slack and (len(com)>=few or hint) and (best is None or (hint,ag,len(com))>best[0]): best=((hint,ag,len(com)),g_)
        if best: g_=best[1]; g_[0].append(p)
        else: g_=([p],defaultdict(Counter)); out.append(g_)
        for k,l in row.items(): g_[1][k][l]+=1
    return out
def guess(p):
    if isinstance(p,str): return p
    m=ang.search('.'+p[1].split(':')[-1]); return (m[2],m[3]) if m else p
def fill(K,nr):
    """the full table; gaps from the states that behave alike, then from the kinds that do"""
    F={}; C=sorted({k[0] for _,t in K for k in t}); how=Counter()
    for i,(_,t) in enumerate(K):
        for k,v in t.items(): F[k[0],i,k[1]]=top(v)
    for c in C:
        col=defaultdict(dict); row=defaultdict(dict); [(col[r],row[i]) for r in range(nr) for i in range(len(K))]
        for i in range(len(K)):
            for r in range(nr):
                l=F.get((c,i,r))
                if l is not None: col[r][i]=l; row[i][r]=l
        def near_(D,a):      # the others in the order of how well they agree
            o=[]
            for b in D:
                if b==a: continue
                com=[k for k in D[a] if k in D[b]]
                if com: n=sum(D[a][k]==D[b][k] for k in com); o.append((n/len(com),min(n,30),b))
            return [b for q,n,b in sorted(o,key=lambda z:(-(z[0]*z[1]+.5)/(z[1]+1),-z[1],str(z[2])))]
        nc={r:near_(col,r) for r in range(nr)}; nk_={i:near_(row,i) for i in range(len(K))}
        for i in range(len(K)):
            for r in range(nr):
                if (c,i,r) in F: how['seen']+=1; continue
                l=next((col[b][i] for b in nc[r][:12] if i in col[b]),None); w='state'
                if l is None: l=next((row[b][r] for b in nk_[i] if r in row[b]),None); w='kind'
                if l is None: l=next((col[b][i] for b in nc[r] if i in col[b]),None); w='far'
                how[w if l is not None else 'none']+=1
                if l is not None: col[r].setdefault(i,l) if 0 else None; F[c,i,r]=l
    return F,how
def play(s,F,K_of,lab):
    """the forms of a word by our own table"""
    r=rests(s); p='|'; out=[]
    for i,c in enumerate(s):
        if c in var: l=F.get((GR[c],K_of.get(p,K_of['|']),r[i]),''); q=lab.get((c,l)) or lab.get((c,'')); out.append(q)
        else: q=None; out.append(None)
        p=go(c,l if c in var else '',p)
    return out
def grade(words,F,K_of,lab,same_=lambda a,b: agree(a[0],b[0]) and [(same[z[0]],*z[1:]) for z in a[1:]]==[(same[z[0]],*z[1:]) for z in b[1:]]):
    n=ok=l=lk=0; bad=Counter(); ex_=[]
    for s,x in words:
        if any(not q or q[0].startswith('uni25CC') for q in x): continue
        y=play(s,F,K_of,lab); n+=1; w=[i for i,c in enumerate(s) if c in var and not (y[i] and same_(y[i],x[i]))]; l+=len(s); lk+=len(s)-len(w); ok+=not w
        if w: bad['%X'%ord(s[w[0]])]+=1; ex_.append((s,w[0],y[w[0]],x[w[0]]))
    return ok/n,lk/l,n,bad,ex_
if __name__=='__main__':
    t0=time.time(); memo=answers(); test,O=split(); T=defaultdict(Counter); lab=defaultdict(Counter); cells(memo.items(),T,lab); cells(O,T,lab)
    first=[q for q in kinds({k:v for k,v in T.items() if not loop(k[1])})]; KIND.update({p:i for i,(v,_) in enumerate(first) for p in v}); T=defaultdict(Counter); lab=defaultdict(Counter); cells(memo.items(),T,lab); cells(O,T,lab)
    n=sum(sum(c.values()) for c in T.values()); print('cells',len(T),'texts agree %.4f'%(sum(max(c.values()) for c in T.values())/n),'left forms',len({k[1] for k in T}),round(time.time()-t0,1))
    K=kinds(T,out=first); K_of={p:i for i,(v,_) in enumerate(K) for p in v}; print('kinds of leaving',len(K),sorted((len(v) for v,_ in K),reverse=True)[:40],round(time.time()-t0,1)); F,how=fill(K,len(states)); print('table',len(F),dict(how),round(time.time()-t0,1))
    lab={k:top(v) for k,v in lab.items()}; pickle.dump(dict(F=F,K=[v for v,_ in K],lab=lab,groups=OUTG,KIND=KIND,T=dict(T)),open(WORK+'fill.pkl','wb'))
    a=grade(test,F,K_of,lab); print('never seen: words %.4f letters %.4f of %d'%a[:3],a[3].most_common(12),round(time.time()-t0,1))
    for s,i,y,x in a[4][:14]: print(' '.join('%X'%ord(c) for c in s),i,'ours',y and y[0],'source',x[0])
