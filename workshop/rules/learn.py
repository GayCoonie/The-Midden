"""learn.py - learns what a font does with a glyph as a small tree of questions: "is the glyph two places on one of these?".
Input: pairs (what our rules give so far, what the source shows). First a tree is grown for every glyph that changes. A question is kept only when it saves more bits than it costs to write down.
Then glyphs that answer the same questions in the same way are put into one family, and the family gets one tree, grown from the texts of all its members. Each path through a tree becomes one contextual rule.
So a rule speaks of whole kinds of letters and neighbours, and it also covers texts that were never seen."""
import difflib,numpy as np
from collections import Counter,defaultdict
from itertools import product
from math import lgamma
from fontTools.ttLib.tables import otTables as ot
from fontTools.otlLib import builder as OB
E_='|'      # the edge of a text
def at(b,i): return b[i] if 0<=i<len(b) else E_
SPLIT=True      # cut neighbouring changes apart
OUT=True      # what stands before is seen as it will be after the change, because that is what a shaper sees when it works from left to right
POS=(-3,-2,-1,0,1,2,3,4); P0=POS.index(0); LG=np.log(2); LGF=np.array([lgamma(i+1)/LG for i in range(70000)])
def xlx(a): return np.where(a>0,a*np.log2(np.maximum(a,1)),0.)
KIN={}; BACK=set(); MUTE=set()      # KIN: the letter that a glyph is a form of, for scripts where every letter in a tall stack has its own form. BACK: strokes that belong to the letter before them. MUTE: signs that only join letters
def kindred(b,a):
    """like edits, but a letter is always lined up with a form of the same letter, so that no rule can turn it into another one"""
    U=[]; r=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[KIN.get(g,g) for g in b],[KIN.get(g,g) for g in a],False).get_opcodes():
        if i2-i1==j2-j1: U+=[[i1+k,i1+k+1,j1+k,j1+k+1] for k in range(i2-i1)]
        else: U.append([i1,i2,j1,j2])
    for k,(i1,i2,j1,j2) in enumerate(U):
        if i1==i2 and r:      # new strokes: the first ones may belong to the letter before, the rest go to the letter after
            while j1<j2 and (KIN.get(a[j1],a[j1]) in BACK or k+1==len(U)): j1+=1
            r[-1][3]=j1
        if i1==i2:
            if j1<j2 and k+1<len(U): U[k+1][2]=j1
        elif j1==j2 and r: r[-1][1]=i2
        elif j1==j2 and k+1<len(U): U[k+1][0]=i1
        else: r.append([i1,i2,j1,j2])
    return [q for q in r if b[q[0]:q[1]]!=a[q[2]:q[3]]]
def hold(b,a):
    """a without the changes that make a letter vanish (a sign for AI drawn as E and a stroke behind the stack, an R that moves up): the rest is easier to learn while the letter can still be told"""
    st=lambda g: KIN.get(g,g); y=[]; j=0; i=0
    for i1,i2,j1,j2 in kindred(b,a):
        y+=b[i:i1]; y+=b[i1:i2] if {st(g) for g in b[i1:i2]}-MUTE-{st(g) for g in a[j1:j2]} else a[j1:j2]; i=i2
    return tuple(y)+tuple(b[i:])
def edits(b,a):
    """the smallest stretches that differ"""
    if KIN: return kindred(b,a)
    out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,b,a,False).get_opcodes():
        if op=='equal': continue
        if i1==i2:
            if i1>0: i1-=1; j1-=1
            else: i2+=1; j2+=1
        if j1==j2:
            if i1>0 and j1>0: i1-=1; j1-=1
            else: i2+=1; j2+=1
        if out and i1<out[-1][1]+(not SPLIT): out[-1][1]=max(i2,out[-1][1]); out[-1][3]=max(j2,out[-1][3])
        else: out.append([i1,i2,j1,j2])
    r=[]
    for i1,i2,j1,j2 in out:
        if i2>len(b) or j2>len(a): continue
        if SPLIT and i2-i1==j2-j1 and i2-i1>1: r+=[[i1+k,i1+k+1,j1+k,j1+k+1] for k in range(i2-i1) if b[i1+k]!=a[j1+k]]
        else: r.append([i1,i2,j1,j2])
    return r
class Rule:
    """first: {glyph: what the whole stretch becomes}; rest: the glyphs after it that change too; co: {place: set of glyphs}"""
    __slots__=('first','rest','co')
    def __init__(s,first,rest,co): s.first=first; s.rest=rest; s.co=co
    def glyphs(s): return {g for y in s.first.values() for g in y}
    def rename(s,f):
        first={f(g):tuple(map(f,y)) for g,y in s.first.items() if f(g) and all(map(f,y))}; rest=tuple(map(f,s.rest)); co={k:frozenset(x for x in map(f,v) if x) for k,v in s.co.items()}
        return Rule(first,rest,co) if first and all(rest) and all(co.values()) else None
class Rules(list): pass
class Table(Rules):
    """a list of whole stacks, longest first, each with what it becomes: made by table.py and asked before the learned rules"""
class Span:
    """a rule written by hand for a stretch of any length: a set of glyphs for every place before, inside and after it, and what the glyphs at some places inside turn into. The shaper goes on behind the stretch, so signs can be changed in pairs"""
    __slots__=('before','inside','after','do')
    def __init__(s,before,inside,after,do): s.before,s.inside,s.after,s.do=[tuple(map(frozenset,q)) for q in (before,inside,after)]+[do]      # do: {place inside: {glyph: glyph}}
    def glyphs(s): return {g for m in s.do.values() for g in m.values()}
    def rename(s,f):
        z=[[{x for x in map(f,q) if x} for q in side] for side in (s.before,s.inside,s.after)]; do={i:{f(a):f(b) for a,b in m.items() if f(a) and f(b)} for i,m in s.do.items()}
        return Span(*z,do) if all(q for side in z for q in side) and all(do.values()) else None
class Spans(Rules):
    """such rules in one lookup, the first one that fits wins"""
class Barred(dict):
    """pairs and what they turn into, like any dictionary of seeds, but not when one of the rows in `after` stands before them (each a tuple of glyphs in reading order). The table for that comes first and does nothing.
    When a shaper asks what the feature would do with a pair, it still gets the right answer from the second table"""
    after=()
    def __init__(s,m=(),after=()): super().__init__(m); s.after=tuple(after)
    def __reduce__(s): return Barred,(dict(s),s.after)
    def rename(s,f):
        m={tuple(map(f,a)):f(b) for a,b in s.items()}; q=[tuple(map(f,r)) for r in s.after]
        return Barred({a:b for a,b in m.items() if b and None not in a},[r for r in q if None not in r])
    def write(s,L,**k):
        by=defaultdict(dict); do=L.liga(dict(s)); [by[a[1:]].__setitem__(a[0],b) for a,b in s.items()]; rows=[([{g} for g in r],[{a[0]}]+[{g} for g in a[1:]],[],{}) for r in s.after for a in s]
        return L.chain(rows+[([],[{g} for g in a],[],{0:do}) for a in s],**k)
def gather(pairs):
    P=[]; first=set(); ids={E_:0}; names=[E_]
    for b,a in pairs:
        ed=[] if b is a or b==a else edits(b,a); P.append((b,a,ed))
        for i1,i2,j1,j2 in ed:
            if i2-i1<=5 and j2-j1<=6 and i2>i1: first.add(b[i1])
    occ=defaultdict(dict)
    for b,a,ed in P:
        if not any(g in first for g in b): continue
        E={q[0]:q for q in ed if q[1]-q[0]<=5 and q[3]-q[2]<=6}; inner={k for i1,i2,_,_ in ed for k in range(i1+1,i2)}; mv={}; j=0
        if OUT:
            i0=0
            for i1,i2,j1,j2 in ed:
                for i in range(i0,i1): mv[i]=j; j+=1
                mv[i1]=j1; j=j2; i0=i2
            for i in range(i0,len(b)): mv[i]=j; j+=1
        for i,g in enumerate(b):
            if g not in first or i in inner: continue
            q=E.get(i); y=(b[i:q[1]],a[q[2]:q[3]]) if q else None
            c=tuple(at(a,mv[i]+p) if OUT and p<0 and i in mv else at(b,i+p) for p in POS); d=occ[g].get(c)
            if d is None: d=occ[g][c]=Counter()
            d[y]+=1
    for b,a,_ in P:
        for g in b+a if OUT else b:
            if g not in ids: ids[g]=len(names); names.append(g)
    return occ,ids,names
def learn(pairs):
    occ,ids,names=gather(pairs); V=len(names); D={}
    for g in sorted(occ,key=lambda g:ids[g]):
        o=occ[g]; lab={None:0}; X=np.fromiter((ids[u] for c in o for u in c),np.int32,len(o)*len(POS)).reshape(-1,len(POS)); Y=np.fromiter((lab.setdefault(y.most_common(1)[0][0],len(lab)) for y in o.values()),np.int32,len(o))
        if len(lab)>1: D[g]=(X,Y,list(lab))
    if not D: return Rules()
    # how each neighbour acts everywhere: the part of cases with a change when it stands there. Used to place neighbours that a tree has not met
    gs=sorted(D,key=lambda g:-len(D[g][1])); act=np.zeros((len(POS),V,len(gs)),np.float32)
    for j,g in enumerate(gs):
        X,Y,lab=D[g]; ch=(Y>0).astype(float); m=ch.mean()
        for p in range(len(POS)):
            n=np.bincount(X[:,p],minlength=V); s=np.bincount(X[:,p],weights=ch,minlength=V); act[p,:,j]=np.where(n>0,s/np.maximum(n,1)-m,0)
    store=[[],[]]; fam=[]
    for g in gs:
        X,Y,lab=D[g]; tr=[]; grow(X,Y,{},tr,act,V,0,store); own=sum(l[2] for l in tr); per=np.log2(len(Y)+1)+4; best=None
        for F in fam:
            r=match(F,X,Y,lab,ids[g])
            if r is None: continue
            c=r[0]*per+4*len(lab)
            if c<own and (best is None or c<best[0]): best=(c,F,r)
            if best and best[0]<=4*len(lab): break
        if best is None: fam.append(dict(tree=tr,lab=[(None if l is None else (l[0][1:],later(l))) for l in lab],out={g:lab},X=[X],Y=[Y]))
        else:
            _,F,(err,mp,yy)=best; out=[None]*len(F['lab'])
            for la,lb in mp.items(): out[la]=lab[lb]
            for lb in sorted({-1-v for v in np.unique(yy) if v<0}):      # what the family does not know yet
                l=lab[lb]; F['lab'].append(None if l is None else (l[0][1:],later(l))); out.append(l); yy[yy==-1-lb]=len(F['lab'])-1
            F['out'][g]=out; F['X'].append(X); F['Y'].append(yy)
    rules=Rules(); st=[[],[]]
    for F in sorted(fam,key=lambda F:-sum(map(len,F['Y']))):
        X=np.concatenate(F['X']); Y=np.concatenate(F['Y']); tr=[]
        if len(F['out'])==1: tr=[]; grow(X,Y,{},tr,act,V,0,st)
        else: grow(X,Y,{},tr,act,V,0,st)
        while tr and F['lab'][tr[-1][0]] is None: tr.pop()
        for k,co,_ in tr:
            l=F['lab'][k]; mem=co.get(0); first={}; co={p:v for p,v in co.items() if p}; rest=l[0] if l else (); ok=True
            for i,u in enumerate(rest,1):      # the glyphs that change are named one by one
                if i in co:
                    if not co[i][ids[u]]: ok=False
                    del co[i]
            for g,out in F['out'].items():
                if mem is not None and not mem[ids[g]]: continue
                if l is None: first[g]=(g,)
                elif k<len(out) and out[k] is not None: first[g]=out[k][1]
            if ok and first: rules.append(Rule(first,rest,{p:frozenset(names[i] for i in np.flatnonzero(v)) for p,v in co.items()}))
    return rules
def later(l):
    """what happens to the glyphs after the first: this has to be the same for a whole family"""
    x,y=l; return len(y),tuple((p,k,q) for p,k,u,q in steps(x,y) if p>0)
def match(F,X,Y,lab,me):
    """does this glyph follow the tree of that family? -> errors, {family outcome: own outcome}, outcomes in the family's terms (own new ones negative)"""
    n=len(Y); left=np.arange(n); L=np.full(n,-1); K=len(lab)
    for k,co,_ in F['tree']:
        m=np.ones(len(left),bool)
        for p,s in co.items():
            if p: m&=s[X[left,POS.index(p)]]
        L[left[m]]=k; left=left[~m]
        if not len(left): break
    nf=len(F['lab']); M=np.bincount(np.where(L>=0,L,nf)*K+Y,minlength=(nf+1)*K).reshape(nf+1,K); mp={}; good=0
    for la in np.flatnonzero(M[:nf].sum(1)):
        a=F['lab'][la]
        for lb in np.argsort(-M[la]):
            if not M[la,lb]: break
            b=lab[lb]
            if (a is None)!=(b is None) or b is not None and (b[0][1:],later(b))!=a: continue
            mp[int(la)]=int(lb); good+=M[la,lb]; break
    if good<.9*n: return None
    back=defaultdict(list); [back[b].append(a) for a,b in mp.items()]; yy=np.empty(n,np.int64)
    for i in range(n):
        lb=int(Y[i]); la=int(L[i]); yy[i]=la if mp.get(la,-1)==lb else back[lb][0] if lb in back else -1-lb
    return n-good,mp,yy
def grow(X,Y,co,leaves,act,V,depth,store):
    N=len(Y); n=np.bincount(Y); k=int(n.argmax())
    if n[k]==N or depth>60: leaves.append((k,co,6)); return
    use=np.flatnonzero(n); mp=np.zeros(len(n),np.int32); mp[use]=np.arange(len(use)); y=mp[Y]; nk=n[use].astype(float); k2=len(use); base=xlx(np.array([N]))[0]-xlx(nk).sum(); best=None
    top=np.argsort(-nk)[:4]
    for p in range(X.shape[1]):
        x=X[:,p]
        if V*k2<150000 or N*4>V*k2: M=np.bincount(x*k2+y,minlength=V*k2).reshape(V,k2); u=np.flatnonzero(M.sum(1)); M=M[u]
        else: u,iv=np.unique(x,return_inverse=True); M=np.bincount(iv*k2+y,minlength=len(u)*k2).reshape(-1,k2)
        C=len(u)
        if C<2: continue
        w=M.sum(1).astype(float); r_=np.arange(1,C); L0=LGF[C]-LGF[r_]-LGF[C-r_]+3+abs(POS[p])*.5+(4 if p==P0 else 0)
        for t in top:
            r=M[:,t]/w; o=np.lexsort((-w,-r)); cm=np.cumsum(M[o],0)[:-1].astype(float); a=cm.sum(1); b=N-a; rest=nk-cm
            sc=base-(xlx(a)-xlx(cm).sum(1)+xlx(b)-xlx(rest).sum(1))-L0; i=int(sc.argmax())
            if best is None or sc[i]>best[0]: best=(sc[i],p,u[o[:i+1]],u[o[i+1:]],L0[i])
            if k2==2: break
    if best is None or best[0]<=0: leaves.append((k,co,6+(N-n[k])*(np.log2(N)+4))); return
    _,p,A,B,cost=best; ina=np.zeros(V,bool); ina[A]=True; ina=ina[X[:,p]]
    # the side that holds the edge of the text is left open: it comes second and takes whatever the first side has not caught
    if 0 in A or (0 not in B and ina.sum()>N/2): A,B=B,A; ina=~ina
    s=np.zeros(V,bool); s[A]=True; lim=co.get(POS[p])
    if p!=P0:
        new=np.ones(V,bool); new[A]=False; new[B]=False; new[0]=False; b0=B[B>0]
        if new.any() and len(b0):
            Z=act[p]; ca=Z[A].mean(0); cb=Z[b0].mean(0); q=np.flatnonzero(new); d=Z[q]@(ca-cb)-((ca@ca)-(cb@cb))/2; s[q[(d>0)&(np.abs(Z[q]).sum(1)>0)]]=True
        # a set that is in use already serves if it tells the same glyphs apart
        st=store[POS[p]>0]; fit=None
        if st:
            Q=np.array(st); ok=np.flatnonzero(Q[:,A].all(1)&~Q[:,b0].any(1))
            if len(ok): fit=st[ok[(Q[ok]!=s).sum(1).argmin()]]
        if fit is None: s[0]=False; st.append(s); fit=s
        s=fit
    if lim is not None: s=s&lim
    grow(X[ina],Y[ina],{**co,POS[p]:s},leaves,act,V,depth+1,store); i=len(leaves)-1; leaves[i]=(*leaves[i][:2],leaves[i][2]+cost); grow(X[~ina],Y[~ina],co,leaves,act,V,depth+1,store)
# ---- into a font
def steps(x,y):
    """the changes that turn one row of glyphs into another: s a glyph for a glyph, l a ligature, m one glyph into several"""
    if x==y: return ()
    if len(x)==len(y): return tuple((k,'s',(p,),(q,)) for k,(p,q) in enumerate(zip(x,y)) if p!=q)
    if len(x)>len(y): k=len(x)-len(y)+1; return ((0,'l',x[:k],(y[0],)),)+tuple((j,'s',(p,),(q,)) for j,(p,q) in enumerate(zip(x[k:],y[1:]),1) if p!=q)
    k=len(y)-len(x)+1; return tuple((j,'s',(p,),(q,)) for j,(p,q) in enumerate(zip(x[:-1],y[:-k])) if p!=q)+((len(x)-1,'m',x[-1:],y[-k:]),)
class Pool:
    """the changes themselves, packed into as few lookups as will hold them"""
    def __init__(s): s.b={'s':[],'l':[],'m':[]}; s.at={}
    def get(s,kind,p,q):
        if (kind,p,q) in s.at: return s.at[kind,p,q]
        for i,d in enumerate(s.b[kind]):
            if kind=='l':
                if p in d or any(o[:len(p)]==p or p[:len(o)]==o for o in d if o[0]==p[0]): continue
            elif p in d: continue
            d[p]=q; break
        else: s.b[kind].append({p:q}); i=len(s.b[kind])-1
        s.at[kind,p,q]=(kind,i); return kind,i
    def write(s,L,**k):
        n={}
        for i,d in enumerate(s.b['s']): n['s',i]=L.single({p[0]:q[0] for p,q in d.items()},**k)
        for i,d in enumerate(s.b['l']): n['l',i]=L.liga({p:q[0] for p,q in d.items()},**k)
        for i,d in enumerate(s.b['m']): n['m',i]=L.multiple({p[0]:list(q) for p,q in d.items()},**k)
        return n
def atoms(sets):
    """glyphs that no set tells apart become one class -> {glyph: class}, {set: its classes}, how many"""
    sig=defaultdict(list)
    for i,q in enumerate(sets):
        for g in q: sig[g].append(i)
    m={}; c={g:m.setdefault(tuple(v),len(m)+1) for g,v in sorted(sig.items())}; has=defaultdict(set)
    for v,k in m.items():
        for i in v: has[sets[i]].add(k)
    return c,{q:sorted(has[q]) for q in sets},len(m)
FIRST={}      # for every set of ligatures: which of them begin with a glyph
def pooled(pool,kind,d):
    """one lookup that holds all of these changes"""
    key=(kind,tuple(sorted(d.items())))
    if key in pool.at: return pool.at[key]
    def add(e):
        e.update(d)
        if kind=='l': [FIRST.setdefault(id(e),(e,defaultdict(set)))[1][p[0]].add(p) for p in d]
    for i,e in enumerate(pool.b[kind]):
        ok=all(e.get(p,q)==q for p,q in d.items())
        if ok and kind=='l': F=FIRST[id(e)][1]; ok=all(p in e or not any(o[:len(p)]==p or p[:len(o)]==o for o in F.get(p[0],())) for p in d)
        if ok: add(e); break
    else: e={}; add(e); pool.b[kind].append(e); i=len(pool.b[kind])-1
    pool.at[key]=(kind,i); return kind,i
def listed(L,rules,feat,scripts,flag=0,keep=None):
    """a Table as class rules: every glyph is a class of its own, and glyphs that begin a stack never disturb each other"""
    pool=Shared(L,flag,keep) if SHARE else Pool(); by=defaultdict(list)
    for r in rules:
        b=tuple(r.co[-i] for i in range(1,9) if -i in r.co); a=tuple(r.co[i] for i in range(1,9) if i in r.co)
        for g,y in r.first.items(): by[g].append((r.rest,b,a,[(p,pooled(pool,k,{u:v})) for p,k,u,v in steps((g,)+r.rest,y)] if y!=(g,)+r.rest else []))
    n=pool.write(L,flag=flag,markset=keep); subs=[]; cur=[]; size=0
    def flush():
        G=list(dict.fromkeys(g for g,_ in cur)); at=[atoms(list(dict.fromkeys(x for _,q in cur for x in q[z]))) for z in(1,2)]; ic={}
        for u in G+[u for _,q in cur for u in q[0]]: ic.setdefault(u,len(ic)+1)
        x=ot.ChainContextSubst(); x.Format=2; x.Coverage=OB.buildCoverage(G,L.gm); sets=[None]*(len(ic)+1)
        for nm,c in(('BacktrackClassDef',at[0][0]),('InputClassDef',ic),('LookAheadClassDef',at[1][0])): d=ot.ClassDef(); d.classDefs=dict(c); setattr(x,nm,d)
        for g,(rest,b,a,st) in cur:
            if sets[ic[g]] is None: sets[ic[g]]=ot.ChainSubClassSet(); sets[ic[g]].ChainSubClassRule=[]
            for kb in product(*[at[0][1][x] for x in b]):
                for ka in product(*[at[1][1][x] for x in a]):
                    r=ot.ChainSubClassRule(); r.Backtrack=list(kb); r.Input=[ic[u] for u in rest]; r.LookAhead=list(ka); r.BacktrackGlyphCount=len(r.Backtrack); r.InputGlyphCount=len(rest)+1; r.LookAheadGlyphCount=len(r.LookAhead); r.SubstLookupRecord=rec_(st,n); r.SubstCount=len(st); sets[ic[g]].ChainSubClassRule.append(r)
        for s in sets:
            if s: s.ChainSubClassRuleCount=len(s.ChainSubClassRule)
        x.ChainSubClassSet=sets; x.ChainSubClassSetCount=len(sets); subs.append(x)
    many=[atoms(list({x for v in by.values() for q in v for x in q[z]}))[1] for z in(1,2)]      # how many classes a set of glyphs can fall into
    for g in sorted(by):
        for q in by[g]:
            k=16+2*(len(q[0])+len(q[2]))+4*len(q[3])
            for z in(0,1):
                for x in q[z+1]: k*=len(many[z][x])
            if size+k>ROOM: flush(); cur=[]; size=0
            cur.append((g,q)); size+=k
    if cur: flush()
    if subs: L.add('GSUB',subs,feats=(feat,),scripts=scripts,flag=flag,markset=keep)
    put.log.append((len(rules),len(rules),len(subs))); return len(subs)
SHARE=False      # for the finished fonts: scripts put their changes into the same lookups, because glyphs of two scripts never get in each other's way
class Shared:
    """a pool for the whole font. Changes glyph for glyph need no flag, so all scripts share those; ligatures only share with rules that pass over the same marks"""
    def __init__(s,L,flag,keep):
        P=L.__dict__.setdefault('pools',{}); s.at={}; s.P={k:P.setdefault((k,)+((flag,keep) if k=='l' else ()),([],[])) for k in 'slm'}; s.b={k:q[0] for k,q in s.P.items()}
    def write(s,L,**k):
        n={}
        for kind,(ds,ix) in s.P.items():
            for i,d in enumerate(ds):
                if i<len(ix) and ix[i][1]==len(d): n[kind,i]=ix[i][0]; continue
                j=L.liga({p:q[0] for p,q in d.items()},**k) if kind=='l' else L.single({p[0]:q[0] for p,q in d.items()}) if kind=='s' else L.multiple({p[0]:list(q) for p,q in d.items()})
                if i<len(ix): new=L.L['GSUB'].pop(); old=L.L['GSUB'][ix[i][0]]; old.SubTable=new.SubTable; old.SubTableCount=new.SubTableCount; ix[i]=(ix[i][0],len(d))
                else: ix.append((j,len(d)))
                n[kind,i]=ix[i][0]
        return n
MAXK=24; ROOM=44000
def put(L,rules,feat,scripts,flag=0,keep=None):
    if isinstance(rules,Table): return listed(L,rules,feat,scripts,flag,keep)
    if isinstance(rules,Spans):
        at={}; key=lambda m: tuple(sorted(m.items()))
        for r in rules:
            for m in r.do.values():
                if key(m) not in at: at[key(m)]=L.single(m)
        return L.chain([(r.before,r.inside,r.after,{i:at[key(m)] for i,m in r.do.items()}) for r in rules],feats=(feat,),scripts=scripts,flag=flag,markset=keep)
    pool=Shared(L,flag,keep) if SHARE else Pool(); R=[]
    for r in rules:
        b=[r.co.get(-i) for i in range(1,1-min([0,*r.co]))]; n=len(r.rest)+1; a=[r.co.get(i) for i in range(n,max([n-1,*r.co])+1)]; by=defaultdict(lambda:defaultdict(dict))
        for g,y in r.first.items():
            for p,k,u,v in steps((g,)+r.rest,y): by[g][p,k]=(u,v)
        kinds=defaultdict(list)      # the same kind of step at the same places
        for g in r.first: kinds[tuple(sorted(by[g]))].append(g)
        for ks,G in kinds.items():
            st=[]
            for p,k in ks:
                d={}; more=[]
                for g in G:
                    u,v=by[g][p,k]; d[u]=v
                st.append((p,pooled(pool,k,d)))
            R.append((tuple(sorted(G)),r.rest,b,a,st))
    n=pool.write(L,flag=flag,markset=keep)
    # two rules may change places when no text fits both
    wx=[set(r[0]) for r in R]; con=[]
    for G,rest,b,a,st in R:
        c={0:wx[len(con)]}; [c.__setitem__(i,{u}) for i,u in enumerate(rest,1)]
        for i,s in enumerate(b,1):
            if s: c[-i]=s
        for i,s in enumerate(a,len(rest)+1):
            if s: c[i]=s
        con.append(c)
    apart=lambda i,j: any(k in con[j] and v.isdisjoint(con[j][k]) for k,v in con[i].items())
    pre=[[j for j in range(i) if not wx[j].isdisjoint(wx[i]) and not apart(i,j)] for i in range(len(R))]
    if TIGHT:
        subs=[]
        for I in bundles(R,pre): subs+=shared(L,[R[i] for i in I],lambda st:rec_(st,n)) if len(I)>1 else [alone(L,R[I[0]],n)]
        if subs: L.add('GSUB',subs,feats=(feat,),scripts=scripts,flag=flag,markset=keep)
        put.log.append((len(R),len(R),len(subs))); return len(subs)
    # rules with few classes share a table; the others get one each
    on=[True]*len(R); used=lambda I:[atoms(list(dict.fromkeys(s for i in I for s in R[i][z] if s))) for z in(2,3)]
    def k_(at,i):
        k=1
        for z,q in((0,R[i][2]),(1,R[i][3])):
            for s in q: k*=len(at[z][1][s]) if s else at[z][2]+1
        return k
    while 1:
        I=[i for i in range(len(R)) if on[i]]
        if not I: break
        at=used(I); c={i:k_(at,i) for i in I}; m=max(c.values())
        if m<=MAXK: break
        for i in I:
            if c[i]>max(MAXK,m*.35): on[i]=False
    size=lambda i,at: k_(at,i)*(14+2*(len(R[i][1])+len(R[i][2])+len(R[i][3]))+4*len(R[i][4])); done=[False]*len(R); subs=[]; memo={}; every=L.f.getGlyphOrder()[1:]; left=len(R)
    def cov(s):
        if s not in memo: memo[s]=OB.buildCoverage([g for g in (every if s is None else s) if g!=E_],L.gm)
        return memo[s]
    def rec(st):
        o=[]
        for p,q in st: w=ot.SubstLookupRecord(); w.SequenceIndex=p; w.LookupListIndex=n[q]; o.append(w)
        return o
    while left:
        # first every shared rule that nothing holds back, then the single ones
        go=[]; ready=set(); 
        for i in range(len(R)):
            if not done[i] and on[i] and all(done[j] or j in ready for j in pre[i]): go.append(i); ready.add(i)
        if go: subs+=shared(L,[R[i] for i in go],rec); 
        for i in go: done[i]=True; left-=1
        for i in range(len(R)):
            if not done[i] and not on[i] and all(done[j] for j in pre[i]):
                G,rest,b,a,st=R[i]; q=ot.ChainContextSubst(); q.Format=3; q.BacktrackCoverage=[cov(s) for s in b]; q.InputCoverage=[cov(frozenset(G))]+[cov(frozenset((u,))) for u in rest]; q.LookAheadCoverage=[cov(s) for s in a]; q.BacktrackGlyphCount=len(b); q.InputGlyphCount=1+len(rest); q.LookAheadGlyphCount=len(a); q.SubstLookupRecord=rec(st); q.SubstCount=len(st); subs.append(q); done[i]=True; left-=1
    if subs: L.add('GSUB',subs,feats=(feat,),scripts=scripts,flag=flag,markset=keep)
    put.log.append((len(R),sum(on),len(subs))); return len(subs)
put.log=[]
TIGHT=False; LIM=2600      # for the finished fonts: as few tables as possible, because a font has room for some thousands only
def rec_(st,n):
    o=[]
    for p,q in st: w=ot.SubstLookupRecord(); w.SequenceIndex=p; w.LookupListIndex=n[q]; o.append(w)
    return o
def alone(L,r,n):
    """one rule in a table of its own, written with sets of glyphs"""
    G,rest,b,a,st=r; every=L.f.getGlyphOrder()[1:]; cov=lambda s: OB.buildCoverage([g for g in (every if s is None else s) if g!=E_],L.gm)
    q=ot.ChainContextSubst(); q.Format=3; q.BacktrackCoverage=[cov(s) for s in b]; q.InputCoverage=[cov(G)]+[cov((u,)) for u in rest]; q.LookAheadCoverage=[cov(s) for s in a]; q.BacktrackGlyphCount=len(b); q.InputGlyphCount=1+len(rest); q.LookAheadGlyphCount=len(a); q.SubstLookupRecord=rec_(st,n); q.SubstCount=len(st); return q
def bundles(R,pre):
    """sorts the rules into groups that can share a table without many classes. A rule never comes before one that has to be asked first"""
    ids={}; mask=lambda s: sum(1<<ids.setdefault(g,len(ids)) for g in s); memo={}
    def ms(s):
        if s is None: return None
        if s not in memo: memo[s]=mask(s)
        return memo[s]
    Q=[(tuple(map(ms,b)),tuple(map(ms,a))) for _,_,b,a,_ in R]; wt=[14+2*(len(r[1])+len(r[2])+len(r[3]))+4*len(r[4]) for r in R]; done=[False]*len(R); out=[]
    def split(at,sets):
        for s in sets:
            new=[]; rest=s
            for x in at:
                i=x&s; o=x&~s; rest&=~x
                if i: new.append(i)
                if o: new.append(o)
            if rest: new.append(rest)
            at=new
        return at
    def total(I,at,S):
        c=[{s:sum(1 for x in at[z] if x&s) for s in S[z]} for z in(0,1)]; t=0
        for z in(0,1): c[z][None]=len(at[z])+1
        for i in I:
            k=wt[i]
            for z in(0,1):
                for s in Q[i][z]: k*=c[z][s]
            t+=k
        return t
    left=[i for i in range(len(R))]
    while left:
        I=[]; inn=set(); at=[[],[]]; S=[set(),set()]; now=0; again=True; first=True
        while again:
            again=False; ready=[i for i in left if i not in inn and all(done[j] or j in inn for j in pre[i])]
            ready.sort(key=lambda i:(sum(s is not None and s not in S[z] for z in(0,1) for s in Q[i][z]),i))
            tries=0
            for i in ready:
                if any(not(done[j] or j in inn) for j in pre[i]): continue
                add=[[s for s in dict.fromkeys(Q[i][z]) if s is not None and s not in S[z]] for z in(0,1)]
                if add[0] or add[1]:
                    tries+=1
                    if tries>400: break
                    A=[split(at[z],add[z]) for z in(0,1)]; T=[S[z]|set(add[z]) for z in(0,1)]
                else: A,T=at,S
                t=total(I+[i],A,T)
                if I and (t-now>max(LIM,3*wt[i]) or t>ROOM*.8): continue
                I.append(i); inn.add(i); at,S,now=A,T,t; again=True
            if len(I)>=len(left): break
        out.append(I); [done.__setitem__(i,True) for i in I]; left=[i for i in left if i not in inn]
    return out
def shared(L,R,rec):
    """tables of format 2: first glyphs that meet in the same rules form one input class"""
    out=[]; sig=defaultdict(list)
    for i,r in enumerate(R):
        for g in r[0]: sig[g].append(i)
    byset=defaultdict(list)
    for g,v in sig.items(): byset[tuple(v)].append(g)
    groups=sorted(byset.items()); cur=[]
    def tab(I): return [atoms(list(dict.fromkeys(s for i in I for s in R[i][z] if s))) for z in(2,3)]
    def exp(i,at): return [[at[z][1][s] if s else range(at[z][2]+1) for s in R[i][2+z]] for z in(0,1)]
    def size(I,gr,at):
        n=0
        for v,G in gr:
            for i in v:
                k=1
                for q in exp(i,at): 
                    for s in q: k*=len(s)
                n+=k*(14+2*(len(R[i][1])+len(R[i][2])+len(R[i][3]))+4*len(R[i][4]))
        return n+4*len(at[0][0])+4*len(at[1][0])
    def flush(gr):
        if not gr: return
        I=sorted({i for v,_ in gr for i in v}); at=tab(I); x=ot.ChainContextSubst(); x.Format=2; x.Coverage=OB.buildCoverage([g for _,G in gr for g in G],L.gm); ic={}; own={}
        single={u for i in I for u in R[i][1]}      # glyphs named inside a change need a class of their own
        parts=[]
        for v,G in gr:
            alone=[g for g in G if g in single]; more=[g for g in G if g not in single]
            parts+=[(v,[g]) for g in alone]+([(v,more)] if more else [])
        for v,G in parts:
            k=len(set(ic.values()))+1
            for g in G: ic[g]=k
        for u in sorted(single):
            if u not in ic: ic[u]=len(set(ic.values()))+1
        for nm,c in(('BacktrackClassDef',at[0][0]),('InputClassDef',ic),('LookAheadClassDef',at[1][0])): d=getattr(ot,nm)() if hasattr(ot,nm) else ot.ClassDef(); d.classDefs=dict(c); setattr(x,nm,d)
        sets=[None]*(max(ic.values())+1)
        for v,G in parts:
            s=ot.ChainSubClassSet(); s.ChainSubClassRule=[]; seen=set()
            for i in v:
                _,rest,b,a,st=R[i]; q=exp(i,at); y=tuple(ic[u] for u in rest)
                for kb in product(*q[0]):
                    for ka in product(*q[1]):
                        k=(kb,y,ka)
                        if k in seen: continue
                        seen.add(k); r=ot.ChainSubClassRule(); r.Backtrack=list(kb); r.Input=list(y); r.LookAhead=list(ka); r.BacktrackGlyphCount=len(kb); r.InputGlyphCount=len(y)+1; r.LookAheadGlyphCount=len(ka); r.SubstLookupRecord=rec(st); r.SubstCount=len(st); s.ChainSubClassRule.append(r)
            s.ChainSubClassRuleCount=len(s.ChainSubClassRule); sets[ic[G[0]]]=s
        x.ChainSubClassSet=sets; x.ChainSubClassSetCount=len(sets); out.append(x)
    for g in groups:
        t=cur+[g]; I=sorted({i for v,_ in t for i in v})
        if cur and size(I,t,tab(I))>ROOM: flush(cur); cur=[g]
        else: cur=t
    flush(cur); return out
