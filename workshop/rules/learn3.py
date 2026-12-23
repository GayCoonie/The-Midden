"""learn3.py - the learner of learn2.py, with small tables: one class table for each first glyph, and few shared lookups for the changes themselves"""
from learn2 import *; from learn2 import E_
import learn2
from fontTools.ttLib.tables import otTables as ot
from itertools import product
from fontTools.otlLib import builder as OB
SH=[(0,0),(0,1),(1,0),(1,1),(0,2),(2,0),(1,2),(2,1),(2,2)]
def learn(pairs,shapes=SH):
    want=defaultdict(Counter)
    P=[]
    for b,a in pairs:
        ed=[] if b==a else edits(b,a); P.append((b,a,ed))
        for i1,i2,j1,j2 in ed:
            if i2-i1<=5 and j2-j1<=5: want[b[i1:i2]][a[j1:j2]]+=1
    lens=sorted({len(x) for x in want}); seen=defaultdict(dict); firsts={x[0] for x in want}
    for b,a,ed in P:
        E={(q[0],q[1]):a[q[2]:q[3]] for q in ed}; inner={k for i1,i2,_,_ in ed for k in range(i1+1,i2)}
        for i,g in enumerate(b):
            if g not in firsts: continue
            for n in lens:
                x=b[i:i+n]
                if len(x)<n or x not in want: continue
                if (i,i+n) in E: y=E[i,i+n]
                elif i in inner: continue      # the change that starts before this place has already dealt with it
                else: y=x      # nothing happens here, or another change does: this one has to keep still
                c=(at(b,i-2),at(b,i-1),at(b,i+n),at(b,i+n+1)); seen[x].setdefault(c,Counter())[y]+=1
    rules=[]; seen,clean=bykind(seen,rules)
    for x,occ in seen.items():
        left=[(c,y) for c,v in occ.items() for y in v]
        for si,(l,r) in enumerate(shapes):
            if not any(y!=x for _,y in left): break
            tab=defaultdict(Counter); K=lambda c:(c[2-l:2],c[2:2+r])
            for c,v in occ.items(): tab[K(c)].update(v)
            last=si==len(shapes)-1; sure={k:(next(iter(t)) if len(t)==1 else t.most_common(1)[0][0]) for k,t in tab.items() if len(t)==1 or last}; new=[]; used=set(); rest=[]
            for c,y in left:
                k=K(c)
                if k in sure:
                    if k not in used: used.add(k); new.append((x,sure[k],l,r,k))
                else: rest.append((c,y))
            if any(y!=x for _,y,*_ in new):
                edge=any(E_ in k[0]+k[1] for _,y,_,_,k in new if y!=x)
                rules+=[q for q in new if q[1]!=x or edge]
            left=rest
    return list(dict.fromkeys(rules))
def cluster(rows,least=3):
    """rows {neighbour: {case: outcome}} -> [set of neighbours that never disagree, what is known about them]. The fullest row starts; each next one goes where it agrees most."""
    out=[]; where=defaultdict(set)
    for u,r in sorted(rows.items(),key=lambda q:(-len(q[1]),q[0])):
        n=Counter(); bad=set()
        for i in {i for k in r for i in where[k]}:
            g=out[i][1]
            for k,y in r.items():
                if k in g:
                    if g[k]!=y: bad.add(i); break
                    n[i]+=1
        best=max((i for i in n if i not in bad and n[i]>=min(least,len(r))),key=lambda i:(n[i],-i),default=None)
        if u==E_: best=None
        if best is None: best=len(out); out.append((set(),{}))
        out[best][0].add(u)
        for k,y in r.items():
            out[best][1].setdefault(k,y)
            if u!=E_: where[k].add(best)
    return out
KINDS=True
def bykind(seen,rules):
    """changes that hang on one neighbour, or on one on each side: neighbours that act alike are put together, so that a rule also covers pairs that were never seen. The rest is left to the exact search."""
    if not KINDS: return seen,()
    way={}; rest={}
    for x,occ in seen.items():
        if all(y==x for v in occ.values() for y in v): continue
        for nm,K in (('0',lambda c:()),('L',lambda c:c[1]),('R',lambda c:c[2]),('B',lambda c:(c[1],c[2]))):
            t={}; ok=True; n=bad=0
            for c,v in occ.items():
                d=t.setdefault(K(c),Counter()); d.update(v)
            n=sum(sum(d.values()) for d in t.values()); bad=n-sum(max(d.values()) for d in t.values())
            if bad==0: way[x]=(nm,{k:next(iter(d)) for k,d in t.items()}); break
        else: rest[x]=occ
        if x in way and way[x][0]=='0': rest[x]=occ
    L=defaultdict(dict); R=defaultdict(dict)
    for x,(nm,t) in way.items():
        for k,y in t.items():
            if nm=='L': L[k][x]=y
            elif nm=='R': R[k][x]=y
            elif nm=='B': L[k[0]][x,k[1]]=y; R[k[1]][x,k[0]]=y
    cl,cr=cluster(L),cluster(R); kl={u:i for i,(m,_) in enumerate(cl) for u in m}; kr={u:i for i,(m,_) in enumerate(cr) for u in m}; ml=[tuple(sorted(m)) for m,_ in cl]; mr=[tuple(sorted(m)) for m,_ in cr]
    for x,(nm,t) in way.items():
        if nm=='0': continue
        z=defaultdict(Counter)
        if nm=='L':
            for i,(m,g) in enumerate(cl):
                if x in g: z[(ml[i],),()][g[x]]+=1
        elif nm=='R':
            for i,(m,g) in enumerate(cr):
                if x in g: z[(),(mr[i],)][g[x]]+=1
        else:
            for (u,v),y in t.items(): z[(ml[kl[u]],),(mr[kr[v]],)][y]+=1
        new=[(x,d.most_common(1)[0][0],len(k[0]),len(k[1]),k) for k,d in z.items()]; edge=any((E_,) in k[0]+k[1] for _,y,_,_,k in new if y!=x)
        rules+=[q for q in new if q[1]!=x or edge]
    return rest,way
def compact(rules,nb,na):
    """rules of one first glyph -> glyph classes that do the same work, and rules on classes"""
    return
def steps(x,y):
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
def put(L,rules,feat,scripts,flag=0,keep=None):
    """keep: marks that these rules see; all other marks are passed over"""
    pool=Pool(); by=defaultdict(list)
    for x,y,l,r,(kb,ka) in rules:
        w=lambda g: g if isinstance(g,tuple) else (g,)
        b=tuple(w(g) for g in kb if g!=E_ and g!=(E_,)); a=tuple(w(g) for g in ka if g!=E_ and g!=(E_,)); by[x[0]].append((x,y,b[::-1],a,(len(b)<l)+(len(a)<r),-(l+r)))
    plan=[]
    for g0,R in by.items():
        R.sort(key=lambda q:(-len(q[0]),q[4],q[5]) if 0 else (q[4]>0,q[5],q[4],-len(q[0]))); sig=[defaultdict(set) for _ in range(3)]; ids={}
        for x,y,b,a,e,_ in R:
            for z,seq in enumerate((b,x[1:],a)):
                for i,gs in enumerate(seq):
                    q=(i,x if z!=1 else (x[:1+i],x[2+i:]),y,b[:i]+b[i+1:] if z==0 else b,a[:i]+a[i+1:] if z==2 else a,e)
                    if z==1: sig[z][gs].add(q)
                    else:
                        q=ids.setdefault(q,len(ids))
                        for g in gs: sig[z][g].add(q)
        cl=[]
        for z in range(3):
            m={}; c={}
            for g,q in sig[z].items(): c[g]=m.setdefault(frozenset(q) if z!=1 else g,len(m)+1)
            cl.append(c)
        seen=set(); out=[]
        for x,y,b,a,e,_ in R:
            st=[(p,pool.get(t,u,v)) for p,t,u,v in steps(x,y)]
            for kb in product(*[sorted({cl[0][g] for g in gs}) for gs in b]):
                for ka in product(*[sorted({cl[2][g] for g in gs}) for gs in a]):
                    k=(kb,tuple(cl[1][g] for g in x[1:]),ka)
                    if k in seen: continue
                    seen.add(k); out.append((k,st))
        plan.append((g0,cl,out))
    n=pool.write(L,flag=flag,markset=keep); subs=[]
    for g0,cl,out in sorted(plan,key=lambda q:L.gm[q[0]]):
        size=0; part=[]; parts=[part]
        for k,st in out:
            z=12+2*sum(map(len,k))+4*len(st); 
            if size+z>50000: part=[]; parts.append(part); size=0
            part.append((k,st)); size+=z
        for part in parts:
            x=ot.ChainContextSubst(); x.Format=2; x.Coverage=OB.buildCoverage([g0],L.gm); ic={**cl[1]}
            if g0 not in ic: ic[g0]=len(ic)+1
            for nm,c in (('BacktrackClassDef',cl[0]),('InputClassDef',ic),('LookAheadClassDef',cl[2])): d=getattr(ot,nm)() if hasattr(ot,nm) else ot.ClassDef(); d.classDefs=dict(c); setattr(x,nm,d)
            sets=[None]*(max(ic.values())+1); s=ot.ChainSubClassSet(); s.ChainSubClassRule=[]
            for (b,i,a),st in part:
                r=ot.ChainSubClassRule(); r.Backtrack=list(b); r.Input=list(i); r.LookAhead=list(a); r.BacktrackGlyphCount=len(b); r.InputGlyphCount=len(i)+1; r.LookAheadGlyphCount=len(a); r.SubstLookupRecord=[]
                for p,q in st: w=ot.SubstLookupRecord(); w.SequenceIndex=p; w.LookupListIndex=n[q]; r.SubstLookupRecord.append(w)
                r.SubstCount=len(st); s.ChainSubClassRule.append(r)
            s.ChainSubClassRuleCount=len(s.ChainSubClassRule); sets[ic[g0]]=s; x.ChainSubClassSet=sets; x.ChainSubClassSetCount=len(sets); subs.append(x)
    if subs: L.add('GSUB',subs,feats=(feat,),scripts=scripts,flag=flag,markset=keep)
    return len(subs)
