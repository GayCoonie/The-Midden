"""learn.py - finds the context rules that are still missing: compares what our font makes of a text with what comes out of the other font, and writes the simplest rule that explains each difference"""
import difflib; from collections import Counter,defaultdict
def learn(L_add,pairs,maxrules=4000,minn=1,log=print):
    """pairs: [(ours, theirs)] as glyph-name tuples. returns a list of (inputs tuple, output tuple, left set|None, right set|None, right2)"""
    ch=defaultdict(Counter); stay=defaultdict(Counter); want=set()
    for b,a in pairs:
        if b==a: continue
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,b,a,False).get_opcodes():
            if op=='equal': continue
            if op=='insert':
                if i1>0: i1-=1; j1-=1
                else: i2+=1; j2+=1
            if op=='delete':
                if i1>0: i1-=1; j1-=1
                else: i2+=1; j2+=1
            if i2>len(b) or i1<0 or j1<0: continue
            x,y=b[i1:i2],a[j1:j2]
            while len(x)>1 and len(y)>1 and x[-1]==y[-1]: x,y=x[:-1],y[:-1]; i2-=1
            while len(x)>1 and len(y)>1 and x[0]==y[0]: x,y=x[1:],y[1:]; i1+=1
            if len(x)>1 and len(y)==len(x):
                for k in range(len(x)):
                    if x[k]!=y[k]: ch[x[k:k+1],y[k:k+1]][ctx(b,i1+k,i1+k+1)]+=1; want.add(x[k:k+1])
                continue
            if len(x)>1 and len(y)>1: continue      # not one step
            ch[x,y][ctx(b,i1,i2)]+=1; want.add(x)
    ln={len(x) for x in want}
    for b,a in pairs:
        if b!=a: 
            sm=difflib.SequenceMatcher(None,b,a,False); same=[m for m in sm.get_matching_blocks()]; ok=set(i for m in same for i in range(m.a,m.a+m.size))
        else: ok=None
        for n in ln:
            for i in range(len(b)-n+1):
                x=b[i:i+n]
                if x in want and (ok is None or all(k in ok for k in range(i,i+n))) : stay[x][ctx(b,i,i+n)]+=1
    rules=[]; views=[('always',lambda c:()),('right',lambda c:(c[2],)),('left',lambda c:(c[1],)),('right2',lambda c:(c[2],c[3])),('left+right',lambda c:(c[1],c[2])),('left2',lambda c:(c[0],c[1])),('left+right2',lambda c:(c[1],c[2],c[3])),('left2+right',lambda c:(c[0],c[1],c[2]))]
    byx=defaultdict(dict)
    for (x,y),cs in ch.items(): byx[x][y]=cs
    for x,ys in byx.items():
        left={y:Counter(cs) for y,cs in ys.items()}
        for nm,v in views:
            tab=defaultdict(Counter)
            for c,n in stay[x].items(): tab[v(c)][None]+=n
            for y,cs in ys.items():
                for c,n in cs.items(): tab[v(c)][y]+=n
            for k,t in tab.items():
                y,n=t.most_common(1)[0]
                if y is None or len(t)>1 and nm!=views[-1][0]: continue
                if y is not None and any(v(c)==k for c in left[y]) and n>=minn:
                    rules.append((x,y,nm,k)); 
                    for c in [c for c in left[y] if v(c)==k]: del left[y][c]
            if not any(left.values()): break
    return rules
def ctx(b,i,j):
    g=lambda k: b[k] if 0<=k<len(b) else '|'
    return g(i-2),g(i-1),g(j),g(j+1)
def put(L,rules,feat,scripts):
    """the rules as chain lookups: the longest contexts first, equal contexts gathered into sets"""
    pos={'always':([],[]),'right':([],[0]),'left':([0],[]),'right2':([],[0,1]),'left+right':([0],[1]),'left2':([0,1],[]),'left+right2':([0],[1,2]),'left2+right':([0,1],[2])}; order=['left+right2','left2+right','left+right','right2','left2','right','left','always']; sub={}; out=[]
    grp=defaultdict(set)
    for x,y,nm,k in rules:
        if '|' in k: k=tuple(k)      # the edge of a text: no glyph there
        B,A=pos[nm]; b=[k[i] for i in B]; a=[k[i] for i in A]
        if '|' in b: b=b[b.index('|')+1:] if b[-1]!='|' else []
        if '|' in a: a=a[:a.index('|')]
        grp[order.index(nm),x,y,tuple(b[:-1]) if b else (),tuple(a[1:]) if a else (),bool(b),bool(a)].add((b[-1] if b else None,a[0] if a else None))
    for (o_,x,y,b2,a2,hb_,ha),near in sorted(grp.items(),key=lambda q:(q[0][0],-len(q[0][1]),q[0][1:3])):
        if (x,y) not in sub: sub[x,y]=L.single({x[0]:y[0]}) if len(x)==len(y)==1 else L.multiple({x[0]:list(y)}) if len(x)==1 else L.liga({x:y[0]})
        by=defaultdict(set)
        for l,r in near: by[l].add(r)
        m=defaultdict(set)
        for l,rs in by.items(): m[tuple(sorted(rs,key=str))].add(l)
        for rs,ls in m.items(): out.append(([{g} for g in b2]+([ls] if hb_ else []),[{g} for g in x],([set(rs)] if ha else [])+[{g} for g in a2],{0:sub[x,y]}))
    if out: L.chain(out,feats=(feat,),scripts=scripts)
    return len(out)
