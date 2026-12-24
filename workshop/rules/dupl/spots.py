"""spots.py - Duployan, step 9: where things go. For every form: where the pen leaves towards a joined letter, towards a high, a low or a dotted sign, where a line across it sits; the same for the coming in; the thick letters; the double mark"""
from machine import *; import heapq
FREE=set(range(0x1bc80,0x1bca0)); SECI=set(range(0x1bc70,0x1bc78))
def ty(c): return 'h' if c==0x1bc00 else ('H' if c<0x1bc90 else 'L') if c in FREE else 's' if c in SECI else 'l'
def anchors2(O,ex=None,en=None,turns=40):
    """exits and entries for every glyph; those that are given stay"""
    ex=dict(ex or {}); en=dict(en or {}); fx,fn=set(ex),set(en); out=defaultdict(list); inn=defaultdict(list)
    for (p,g),c in O.items():
        for (x,y),n in c.items(): out[p].append((g,x,y,min(n,4))); inn[g].append((p,x,y,min(n,4)))
    def mid(v):
        c=Counter()
        for x,y,n in v: c[x,y]+=n
        return c.most_common(1)[0][0]
    # start with the glyph that has the most neighbours. Then always place the one that most of the placed ones agree about
    votes=defaultdict(Counter); heap=[]; at={'x':ex,'n':en}; near={'x':out,'n':inn}; top=lambda q: votes[q].most_common(1)[0]
    def tell(k,a):
        for b,x,y,n in near[k][a]:
            q=('n' if k=='x' else 'x',b)
            if b not in at[q[0]]: s=1 if k=='n' else -1; votes[q][at[k][a][0]+s*x,at[k][a][1]+s*y]+=n; heapq.heappush(heap,(-top(q)[1],q))
    [tell('x',p) for p in list(ex)]; [tell('n',g) for g in list(en)]
    for s in [*sorted(out,key=lambda p:-len(out[p])),None]:
        while heap:
            _,(k,a)=heapq.heappop(heap)
            if a not in at[k]: at[k][a]=top((k,a))[0]; tell(k,a)
        if s and s not in ex: ex[s]=(0,0); tell('x',s)
    for t in range(turns):
        ch=0
        for g,v in inn.items():
            if g in fn: continue
            q=mid([(ex[p][0]-x,ex[p][1]-y,n) for p,x,y,n in v]); ch+=q!=en[g]; en[g]=q
        for p,v in out.items():
            if p in fx: continue
            q=mid([(en[g][0]+x,en[g][1]+y,n) for g,x,y,n in v]); ch+=q!=ex[p]; ex[p]=q
        if not ch: break
    # some glyphs come behind one letter only, and together they can hold its exit at a wrong place. So try to move a glyph along with those that hang on it
    def moves(this,that,near,back,fixed,free,sign):
        done=0; off=lambda a,b,x,y: (sign*x+that[b][0]-this[a][0],sign*y+that[b][1]-this[a][1])
        for a,v in near.items():
            if a in fixed: continue
            c=Counter(); by=defaultdict(Counter)
            for b,x,y,n in v: d=off(a,b,x,y); c[d]+=n; by[b][d]+=n
            for d,k in c.most_common(4):
                if d==(0,0) or k<8: continue
                gain=0; go=[]
                for b,q in by.items():
                    stay=q[d]-q[0,0]; along=-1e9
                    if b not in free and q[0,0]:      # it comes along; what do the others in its row lose or win by that?
                        r=Counter()
                        for z,x,y,n in back[b]:
                            if z!=a: r[off(z,b,x,y)]+=n
                        along=r[-d[0],-d[1]]-r[0,0]
                    if along>stay: go.append(b)
                    gain+=max(stay,along)
                if gain>0:
                    this[a]=(this[a][0]+d[0],this[a][1]+d[1]); done+=1
                    for b in go: that[b]=(that[b][0]+d[0],that[b][1]+d[1])
                    break
        return done
    for t in range(turns):
        if not moves(ex,en,out,inn,fx,fn,1)+moves(en,ex,inn,out,fn,fx,-1): break
    return ex,en
def good(O,ex,en):
    n=ok=0
    for (p,g),c in O.items():
        for (x,y),m in c.items(): n+=m; ok+=m*(p in ex and g in en and abs(ex[p][0]-en[g][0]-x)<=6 and abs(ex[p][1]-en[g][1]-y)<=6)
    return round(ok/max(n,1),4),n
if __name__=='__main__':
    t0=time.time(); O=defaultdict(lambda: defaultdict(Counter)); ctx=defaultdict(list)
    memo=answers(); have=Counter(); more={}      # forms that only the later questions brought up: ask again for the places
    for d in (A,B,D):
        for k,(x,w) in d.items(): have.update((q[0][0],i>0,i<len(k)-1) for i,q in enumerate(x) if q)
    for s,x in memo.items():
        if len(s)<2: continue
        new=[(q[0],i>0,i<len(s)-1) for i,q in enumerate(x) if q]
        if any((n,a,b) not in have or have[n,a,b]<4 for n,a,b in new if a or b): more[tuple(map(ord,s))]=None; have.update(new)
    for k in more: more[k]=raw(''.join(map(chr,k)))
    print('texts asked again',len(more),round(time.time()-t0,1),flush=True)
    for d in (A,B,D,more):
        for k,(x,w) in d.items():
            if d is more and any(not q or 'uni25CC' in q[0][0] for q in x): continue
            s=''.join(map(chr,k)); 
            for i,c in enumerate(k):
                if s[i] in var and len(ctx[s[i],label(s[i],form(x[i]))])<4 and len(k)>2 and 0<i<len(k)-1: ctx[s[i],label(s[i],form(x[i]))].append((s,i))
                if i==len(k)-1: break
                a,b=ty(c),ty(k[i+1]); p,g=x[i][0],x[i+1][0]; dist=(g[1]-p[1],g[2]-p[2])
                if 's' in (a,b) and a in 'HLh': continue      # a line across a sign that stands free means nothing
                if a=='s':
                    if i==0: O['s0',b if b in 'HLh' else 'l'][p[0],g[0]][dist]+=1
                    elif b=='s': O['s','s'][p[0],g[0]][dist]+=1
                    continue
                if b=='s':
                    if a=='l': O['l','s'][p[0],g[0]][dist]+=1; O['+l','s'][(p[0],s[i]),g[0]][dist]+=1
                    continue
                O[a if b=='l' else '*',b][p[0],g[0]][dist]+=1
                if a!=b: u,v=(p[0],s[i]),(g[0],s[i+1]); O['+*' if a=='l' else '+'+a,b][u if a=='l' else p[0],v if b=='l' else g[0]][dist]+=1
    R={}; E0=anchors2(O['l','l']); R['l','l']=E0; print('l l',good(O['l','l'],*E0))
    for k in sorted(O):
        if k==('l','l'): continue
        if k==('s0','l'): R[k]=anchors2(O[k])
        elif k[0]=='s0': R[k]=anchors2(O[k],en=R['*',k[1]][1])
        else: R[k]=anchors2(O[k])
        print(*k,good(O[k],*R[k]),round(time.time()-t0,1))
    odd=defaultdict(dict)      # single pairs that keep another distance, because their shapes would touch
    for k in (('*','H'),('*','L'),('*','h'),('H','l'),('L','l'),('h','l'),('l','l')):
        ex,en=R[k]
        for (p_,g_),c in O[k].items():
            (x,y),n=c.most_common(1)[0]; d=ex[p_][0]-en[g_][0]-x,ex[p_][1]-en[g_][1]-y
            if max(map(abs,d))>6 and n>1 and n>=.8*sum(c.values()) and 'uni25CC' not in p_+g_ and (k!=('l','l') or 'u1BC01.x' in (p_,g_)): odd[p_][g_]=(x,y)
    print('odd pairs',sum(map(len,odd.values())),'behind',len(odd))
    # thick letters and the double mark
    thick={}; dbl={}; no=[]; O2=defaultdict(Counter)
    L=[chr(c) for c in Z['L']]
    for c in L:
        a=raw(c+'\U0001BC9D')[0]; T=bool(a[0]) and '_u1BC9D' in a[0][0][0]; b=raw(c+'\U0001BC9E')[0]; M=not any('dotted' in z[0] for q in b for z in q)
        for l in ([l for d,l in ctx if d==c] if c in var else ['']):
            cs=ctx[c,l] if c in var else [(u+c+v,1) for u in ('\U0001BC02','\U0001BC19','\U0001BC1D','\U0001BC05') for v in ('\U0001BC02','\U0001BC1B','\U0001BC05')]
            if T:
                for s,i in cs+([] if c not in var else [(c,0)]):
                    x=raw(s[:i+1]+'\U0001BC9D'+s[i+1:])[0]; x=x[:i+1]+x[i+2:]
                    if not x[i] or '_u1BC9D' not in x[i][0][0]: continue
                    thick.setdefault((c,l),Counter())[form(x[i])]+=1
                    for a_,b_ in ((i-1,i),(i,i+1)):
                        if a_>=0 and b_<len(s) and x[a_] and x[b_] and ty(ord(s[a_]))==ty(ord(s[b_]))=='l': O2[x[a_][0][0],x[b_][0][0]][x[b_][0][1]-x[a_][0][1],x[b_][0][2]-x[a_][0][2]]+=1
            if M:
                for s,i in cs[:3]+[(c,0)]:
                    x=raw(s[:i+1]+'\U0001BC9E'+s[i+1:])[0]
                    if x[i] and x[i+1]: dbl.setdefault((c,l),Counter())[x[i+1][0][0],x[i+1][0][1]-x[i][0][1],x[i+1][0][2]-x[i][0][2]]+=1
                    else: no.append((c,l))
    ex,en=anchors2(O2,*({k:v for k,v in e.items() if '_u1BC9D' not in k} for e in E0)); print('thick',len(thick),good(O2,ex,en),'double',len(dbl),'not',len(no),round(time.time()-t0,1)); R['l','l']=ex,en
    print('thick forms',Counter(len(v) for v in thick.values()),'double places',Counter(len(v) for v in dbl.values()),[(k,v.most_common(3)) for k,v in dbl.items()][:3])
    pickle.dump(dict(R=R,odd=dict(odd),thick={k:v.most_common(1)[0][0] for k,v in thick.items()},dbl={k:v.most_common(1)[0][0] for k,v in dbl.items()}),open(WORK+'spots.pkl','wb')); print('end',round(time.time()-t0,1))
