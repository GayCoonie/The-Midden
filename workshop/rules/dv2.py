import random,time; exec(open('dv1.py').read().split("print('C'")[0]); from shapecheck import words; from learn import *
t0=time.time()
CM={}      # our own character map: a letter goes straight to the shape it has when it stands alone
for c in cm:
    if 0x900<=c<=0x97f or 0xa8e0<=c<=0xa8ff:
        r=[g for g in out(chr(c)) if g not in('uni25CC','dottedCircle')]
        if len(r)==1 and r[0]!=cm[c]: CM[c]=r[0]
print('letters mapped straight',len(CM)); cm={**cm,**CM}; V=cm[0x94d]; NG=cm[0x93c]; R_=cm[0x930]; sc=('dev2',)
nuk={}; hal={}; lig={}; rak={}
one=lambda s: (lambda r:r[0] if len(r)==1 else None)(out(s))
for c in C:
    g=one(c+NU)
    if g and g!=cm[ord(c)]: nuk[cm[ord(c)],NG]=g
atoms=[(c,cm[ord(c)]) for c in C]+[(c+NU,nuk[cm[ord(c)],NG]) for c in C if (cm[ord(c)],NG) in nuk]
names={g for _,g in atoms}
for a,ga in atoms:
    r=one(a+H+'र')
    if r and a!='र': rak[ga,V,R_]=r
akh={(cm[0x915],V,cm[0x937]):one('क्ष'),(cm[0x91c],V,cm[0x91e]):one('ज्ञ')}; akh={k:v for k,v in akh.items() if v}
for a,ga in atoms:
    for b,gb in atoms:
        r=one(a+H+b)
        if r and (ga,V,gb) not in rak and (ga,V,gb) not in akh: lig[ga,V,gb]=r
full=atoms+[(a+H+b,r) for (a,ga) in atoms for (b,gb) in atoms for r in [lig.get((ga,V,gb)) or akh.get((ga,V,gb)) or rak.get((ga,V,gb))] if r]
for a,g in full:
    h=out(a+H+J)
    if len(h)==1 and h[0]!=g and a[-1:]!=H: hal[g,V]=h[0]
hal.pop((R_,V),None); reph=[g for g in out('र्क') if g!=cm[0x915]][0]
# three in a row that become one shape
tri={}
for a,g in full:
    if len(a)<3: continue
    for b,gb in atoms:
        r=one(a+H+b)
        if r: tri[g,V,gb]=r
print('nukta',len(nuk),'with ra',len(rak),'half',len(hal),'pairs',len(lig),'more',len(tri),round(time.time()-t0,1))
MT=[chr(c) for c in list(range(0x93e,0x94d))+[0x93a,0x93b,0x94e,0x94f,0x955,0x956,0x957,0x962,0x963] if c in cm]; SG=[chr(c) for c in(0x902,0x901,0x903)]; IV=[chr(c) for c in range(0x904,0x915)]
Q=random.Random(4); W=[w for w in words() if all(0x900<=ord(c)<=0x97f or c in J+'\u200c' for c in w)]
def cluster(r): 
    x=''.join(r.choice(C)+(NU if r.random()<.06 else '')+H for _ in range(r.choice((0,0,0,1,1,1,2)))); x+=r.choice(C)+(NU if r.random()<.06 else '')
    if r.random()<.7: x+=r.choice(MT[:13] if r.random()<.93 else MT)
    if r.random()<.25: x+=r.choice(SG)
    return x
T=[a+H+b+m for a in C for b in C for m in ['']+MT[:12]]+[a+m+s for a in C+IV for m in ['']+MT for s in ['']+SG]+[a+NU+m for a in C for m in ['']+MT]+['र'+H+a+m+s for a in C for m in ['']+MT for s in ['']+SG]+[a+H+'र'+m for a in C for m in ['']+MT]+[cluster(Q) for _ in range(30000)]
tr=[tuple(out(s)) for s in T]; QT=random.Random(99); TE=[cluster(QT) for _ in range(20000)]; marks={reph,NG,V}|{g for c in list(range(0x941,0x949))+[0x900,0x901,0x902,0x93a,0x945,0x946,0x947,0x948,0x94d,0x955,0x956,0x957,0x962,0x963,0x951,0x952] if c in cm for g in[cm[c]]}|{g for s in tr for g in s if t['hmtx'].metrics[g][0]==0}
LR=[]
def build():
    n=bare(t); L=Layout(n)
    for q in n['cmap'].tables:
        if q.isUnicode() and q.format!=14: q.cmap.update({c:g for c,g in CM.items()})
    L.liga(nuk,feats=('nukt',),scripts=sc); L.liga(akh,feats=('akhn',),scripts=sc); L.liga({(R_,V):reph},feats=('rphf',),scripts=sc); L.liga(rak,feats=('rkrf',),scripts=sc); L.liga({**hal},feats=('half',),scripts=sc); L.liga({**lig,**tri},feats=('cjct',),scripts=sc)
    for r in LR: put(L,r,'pres',sc)
    L.finish({g:3 if g in marks else 1 for g in o[1:]}); return Shaper(data(n))
def score(N,ss):
    ok=0; bad=[]
    for s in ss:
        a=tuple(out(s)); b=tuple(o[g] for g,*_ in N(s) if g not in blank); ok+=a==b
        if a!=b and len(bad)<400: bad.append((s,a,b))
    return ok/len(ss),bad
if __name__=='__main__':
    for it in range(6):
        N=build(); f,bad=score(N,W); f2,b2=score(N,TE); print('round',it,'words',len(W),'%.4f'%f,'random clusters never seen by the learner %.4f'%f2,'rules so far',sum(map(len,LR)),round(time.time()-t0,1),flush=True)
        if it==0: [print('   ',b) for b in bad[:6]]
        if it==5: break
        ours=[tuple(o[g] for g,*_ in N(s) if g not in blank) for s in T]; r=learn(None,list(zip(ours,tr)))
        if not r: break
        LR.append(r)
    [print('   ',b) for b in bad[:8]+b2[:12]]
