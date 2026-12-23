"""the parts of a face put where they belong: three kinds of head, three kinds of part, and the shifts parts give each other"""
exec(open('sw5.py').read().split("Q=Counter()")[0]); t2=time.time()
kind={g:i for i,v in enumerate(vec.values()) for g in v}; r0=hh[0]
sh=defaultdict(dict); odd=0
for a in fl:
    fa=form(a)
    for b in fl:
        r=S(form(r0)+fa+form(b))
        if len(r)!=3: odd+=1; continue
        d=(r[2][3]-P[r0,b][0],r[2][4]-P[r0,b][1])
        if max(map(abs,d))>4: sh[b][a]=(d,(r[2][3]-r[1][3],r[2][4]-r[1][4]))
print('odd',odd,'pairs with a shift',sum(map(len,sh.values())),'parts pushed',len(sh),'by',len({a for v in sh.values() for a in v}),'same kind',Counter((kind[a],kind[b]) for b,v in sh.items() for a in v),Counter(d for v in sh.values() for d,_ in v.values()).most_common(12),round(time.time()-t2,1))
patt=Counter(tuple(sorted(v.items())) for v in sh.values()); print('kinds of pushed part',len(patt)); rel=Counter(q for v in sh.values() for _,q in v.values()); print('places next to each other',rel.most_common(8))
# a plain head turns into another form under some brows with an eye
swap=defaultdict(set); plainh=cm[0x1d9ff]
for a in fl:
    if a in turn: continue
    for b in fl:
        r=S(chr(0x1d9ff)+form(a)+form(b))
        if o[r[0][0]]!=plainh: swap[o[r[0][0]],a].add(b)
print('the plain head turns into',{k for k,_ in swap},'under',len(swap),'parts, with',Counter(len(v) for v in swap.values()))
# our own placing. a part keeps its own spot (the usual spot on the first head); heads of the other kinds move it by kind of part
w={h:{k:next((P[h,g][0]-base[g][0],P[h,g][1]-base[g][1]) for g in fl if kind[g]==k) for k in set(kind.values())} for h in hh}
ring={}
for k in set(kind.values()):
    g=next(g for g in fl if kind[g]==k); r=S(form(g)); ring[k]=(r[1][3]-base[g][0],r[1][4]-base[g][1])      # a part without a head, on its dotted circle
allf=sorted(face); K=lambda g:kind.get(g,0); BP=lambda g: base.get(g,(-1000,0))
M=Layout(n); sc=('DFLT','sgnw'); M.L['GSUB']=L.L['GSUB']; M.F['GSUB']=L.F['GSUB']
for f2 in {k for k,_ in swap}|set(turn.values()):
    sg=M.single({plainh:f2}); by=defaultdict(set)
    for (k,a),v in swap.items():
        if k==f2: by[frozenset(v)].add(a)
    M.chain([([],[[plainh]],[sorted(g for g in turn if turn[g]==f2)],{0:sg})]*(f2 in turn.values())+[([],[[plainh]],[sorted(v),sorted(q)],{0:sg}) for q,v in by.items()],feats=('ccmp',),scripts=sc)
# the pen stands after the head (its full width), so an anchor on the head is measured from the head's own start
W=lambda h:hm[h][0]
M.markbase({g:(f'k{K(g)}',(-BP(g)[0]-1000,-BP(g)[1])) for g in allf},{**{h:{f'k{k}':(W(h)-1000+d[0],d[1]) for k,d in w[h].items()} for h in hh},'uni25CC':{f'k{k}':(hm['uni25CC'][0]-1000+d[0],d[1]) for k,d in ring.items()}},feats=('mark',),scripts=sc)
pn={p:i for i,p in enumerate(patt)}; pc={b:pn[tuple(sorted(v.items()))] for b,v in sh.items()}; push=defaultdict(dict)
for b,v in sh.items():
    for a,(_,q) in v.items(): push[a][f'p{pc[b]}']=q
M.markbase({b:(f'p{pc[b]}',(0,0)) for b in pc},dict(push),mk=True,markset=set(pc)|set(push),feats=('mkmk',),scripts=sc)
C=Counter(); bad=[]
M.finish({g:3 if g in face else 1 for g in o[1:]}); N=Shaper(data(n)); R=random.Random(11)
def t1(kind_,s):
    a,b=[(t.getGlyphID('uni25CC') if x[0] in DC else x[0],)+x[1:] for x in S(s)],N(s); g,p=same(a,b); C[kind_]+=1; C[kind_+': same signs']+=g; C[kind_+': same place']+=p
    if not p and sum(q[0]==kind_ for q in bad)<5: bad.append((kind_,[(o[x[0]],)+x[2:] for x in a],[(o[x[0]],)+x[2:] for x in b]))
for m in(1,2,3,4):
    for _ in range(10000): t1(f'{m} parts',form(R.choice(hv))+''.join(form(R.choice(fl)) for _ in range(m)))
kinds=[[g for g in fl if g in pc],[g for g in fl if g in push],[g for g in fl if g not in pc and g not in push]]
for _ in range(20000): t1('a brow, an eye and other parts',form(R.choice(hv))+''.join(form(g) for g in [R.choice(kinds[1]),R.choice(kinds[0])]+[R.choice(kinds[2]) for _ in range(R.randint(0,3))]))
for g in fl: t1('part alone',form(g))
ev=[c for c in cm if 0x1d800<=c<=0x1daaf]
for _ in range(10000): t1('anything',''.join(chr(R.choice(ev)) for _ in range(R.randint(2,6))))
print(dict(C)); [print(b) for b in bad]
