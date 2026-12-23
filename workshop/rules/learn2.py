"""learn2.py - like learn.py, but it looks for rules one kind of change at a time, tries every candidate against all texts before it keeps it, and can change several neighbouring glyphs in one step.
A rule: (before, inputs, after) -> outputs. before and after hold sets of glyphs, or None for the edge of a text."""
import difflib; from collections import Counter,defaultdict
E_='|'
def edits(b,a):
    """the smallest stretches that differ, with neighbouring ones joined"""
    ops=[list(q) for q in difflib.SequenceMatcher(None,b,a,False).get_opcodes() if q[0]!='equal']; out=[]
    for op,i1,i2,j1,j2 in ops:
        if i1==i2:      # something is missing: take the glyph before it along, or the one after
            if i1>0: i1-=1; j1-=1
            else: i2+=1; j2+=1
        if j1==j2:
            if i1>0 and j1>0: i1-=1; j1-=1
            else: i2+=1; j2+=1
        if out and i1<=out[-1][1]: out[-1][1]=max(i2,out[-1][1]); out[-1][3]=max(j2,out[-1][3])
        else: out.append([i1,i2,j1,j2])
    return [q for q in out if q[1]<=len(b) and q[3]<=len(a)]
def at(b,i): return b[i] if 0<=i<len(b) else E_
SHAPES=[(0,0),(0,1),(1,0),(1,1),(0,2),(2,0),(1,2),(2,1),(2,2)]
def learn(pairs,log=None):
    want=defaultdict(Counter); good=defaultdict(list)
    for b,a in pairs:
        if b==a: continue
        for i1,i2,j1,j2 in edits(b,a):
            if i2-i1<=4 and j2-j1<=4: want[b[i1:i2]][a[j1:j2]]+=1
    lens={len(x) for x in want}; seen=defaultdict(list)      # input -> [(text, place, what it should become or None when it is right already)]
    for b,a in pairs:
        ed={} if b==a else {(q[0],q[1]):a[q[2]:q[3]] for q in edits(b,a)}
        hit=[k for i1,i2 in ed for k in range(i1,i2)]
        for n in lens:
            for i in range(len(b)-n+1):
                x=b[i:i+n]
                if x in want:
                    if (i,i+n) in ed: seen[x].append((b,i,ed[i,i+n]))
                    elif not any(k in hit for k in range(i,i+n)): seen[x].append((b,i,x))
    rules=[]
    for x,occ in seen.items():
        n=len(x); left=occ
        for l,r in SHAPES:
            if not any(y!=x for *_,y in left): break
            tab=defaultdict(Counter)
            for b,i,y in occ: tab[tuple(at(b,i-l+k) for k in range(l)),tuple(at(b,i+n+k) for k in range(r))][y]+=1
            sure={k:next(iter(t)) for k,t in tab.items() if len(t)==1}
            if (l,r)==SHAPES[-1]: sure={k:t.most_common(1)[0][0] for k,t in tab.items()}
            rest=[]
            for b,i,y in left:
                k=(tuple(at(b,i-l+q) for q in range(l)),tuple(at(b,i+n+q) for q in range(r)))
                if k in sure: rules.append((x,sure[k],l,r,k)) if sure[k]!=x else None
                else: rest.append((b,i,y))
            left=rest
    return list(dict.fromkeys(rules))
def put(L,rules,feat,scripts,flag=0):
    sub={}
    def steps(x,y):
        """how to turn x into y, as lookups at places"""
        if len(x)==len(y): return tuple((k,'s',p,(q,)) for k,(p,q) in enumerate(zip(x,y)) if p!=q)
        if len(x)>len(y): k=len(x)-len(y)+1; return ((0,'l',x[:k],(y[0],)),)+tuple((j,'s',p,(q,)) for j,(p,q) in enumerate(zip(x[k:],y[1:]),1) if p!=q)
        k=len(y)-len(x)+1; return tuple((j,'s',p,(q,)) for j,(p,q) in enumerate(zip(x[:-1],y[:-k])) if p!=q)+((len(x)-1,'m',x[-1],y[-k:]),)
    # single changes with the same shape of context share a lookup
    def lk(kind,p,q):
        if (kind,p,q) not in sub: sub[kind,p,q]=L.single({p:q[0]}) if kind=='s' else L.liga({p:q[0]}) if kind=='l' else L.multiple({p:list(q)})
        return sub[kind,p,q]
    grp=defaultdict(lambda:defaultdict(set))
    for x,y,l,r,(kb,ka) in rules:
        b=[g for g in kb if g!=E_]; a=[g for g in ka if g!=E_]; edge=(len(b)<l,len(a)<r)
        near=(b[-1] if b else None,a[0] if a else None); far=(tuple(b[:-1]),tuple(a[1:]))
        grp[(-(l+r),-l,-len(x)),x,y,edge,far,(l>0 and bool(b),r>0 and bool(a))][near[0]].add(near[1])
    out=[]
    for (rank,x,y,edge,(fb,fa),(hb_,ha)),near in sorted(grp.items(),key=lambda q:(q[0][0],not any(q[0][3]),q[0][1:3])):
        inv=defaultdict(set)
        for l,rs in near.items(): inv[frozenset(rs)].add(l)
        for rs,ls in inv.items(): out.append(([{g} for g in fb]+([ls] if hb_ else []),[{g} for g in x],([set(rs)] if ha else [])+[{g} for g in fa],[(p,lk(k,u,v)) for p,k,u,v in steps(x,y)],any(edge)))
    out.sort(key=lambda q:q[4])      # rules for the edge of a text come last, because a font can't see an edge
    byfirst=[(b,i,a,dict(d)) for b,i,a,d,_ in out]
    for k in range(0,len(byfirst),6000): L.chain(byfirst[k:k+6000],feats=(feat,),scripts=scripts,flag=flag)
    return len(out)
