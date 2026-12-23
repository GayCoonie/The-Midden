"""SignWriting with rules of our own: a sign, its fill, its turn; the parts of a face on a head"""
import time,random; from bb import *; from collections import Counter,defaultdict; from ucd import CAT
t0=time.time(); S,t=source('NotoSansSignWriting'); o=t.getGlyphOrder(); cm=t.getBestCmap(); hm=t['hmtx'].metrics; n=bare(t); DC={t.getGlyphID(x) for x in('uni25CC','dottedCircle.low','dottedCircle.high')}
# under some parts the plain head or the dotted circle comes out a step lower or higher. We leave it where it is and move the parts by that step: the face looks the same
I_=t.getGlyphID; STEP={I_(a):(I_(b),u) for a,b,u in(('u1D9FF.low','u1D9FF',100),('u1D9FF.high','u1D9FF',-100),('u1D9FF_F2.high','u1D9FF_F2',-100),('u1D9FF_F2.low','u1D9FF_F2',100),('dottedCircle.low','uni25CC',100),('dottedCircle.high','uni25CC',-100)) if a in o}; S0=S
class Level:
    def __call__(s,x,*a,**k):
        out=[]; up=0
        for g,c,w,dx,dy in S0(x,*a,**k):
            if w: up=0
            if g in STEP: g,up=STEP[g]; out.append((g,c,w,dx,dy))
            else: out.append((g,c,w,dx,dy+up))
        return out
    def ids(s,x,*a,**k): return tuple(q[0] for q in s(x,*a,**k))
S=Level()
FI=[None]+list(range(0x1da9b,0x1daa0)); RO=[None]+list(range(0x1daa1,0x1dab0)); signs=[c for c in cm if 0x1d800<=c<=0x1da8b]; parts=[c for c in signs if CAT[c]=='Mn']; heads=[c for c in signs if CAT[c]!='Mn']
lig={}
for c in signs:
    for f in FI:
        for r in RO:
            q=[x for x in(c,f,r) if x]
            if len(q)>1:
                g=[i for i in S.ids(''.join(map(chr,q))) if i not in DC]
                if len(g)==1: lig[tuple(cm[x] for x in q)]=o[g[0]]
alone={cm[m]:o[S.ids(chr(m))[-1]] for m in FI+RO if m}; face={cm[p] for p in parts}; face|={v for k,v in lig.items() if k[0] in face}
stray={g for g in face if g.startswith('ux')}; face-=stray      # forms that no sign list has: they stand on their own
hd=[cm[0x1d9ff]]+[v for k,v in lig.items() if k[0]==cm[0x1d9ff]]; dy=lambda g:0
L=Layout(n); sc=('DFLT','sgnw'); L.liga(lig,feats=('ccmp',),scripts=sc); L.single(alone,feats=('ccmp',),scripts=sc)
plain=L.multiple({g:['uni25CC',g] for g in face|stray}); L.chain([([hd+sorted(face|stray)+list(alone.values())],[face|stray],[],{}),([],[face|stray],[],{0:plain})],feats=('ccmp',),scripts=sc)      # a part without a head gets a dotted circle
L.markbase({g:('face',(0,0)) for g in face},{h:{'face':(0,0)} for h in hd+['uni25CC']},feats=('mark',),scripts=sc); L.markbase({g:('face',(0,0)) for g in face},{g:{'face':(0,0)} for g in face},mk=True,feats=('mkmk',),scripts=sc)
L.finish({g:3 if g in face else 1 for g in o[1:]}); d=data(n); N=Shaper(d); print('rules',len(lig),'built in',round(time.time()-t0,1),'s')
C=Counter(); bad=[]
def t1(kind,q):
    s=''.join(chr(x) for x in q if x); a,b=[(t.getGlyphID('uni25CC') if x[0] in DC else x[0],)+x[1:] for x in S(s)],N(s); g,p=same(a,b); C[kind]+=1; C[kind+': same signs']+=g; C[kind+': same place']+=p
    if not p and sum(b[0]==kind for b in bad)<6: bad.append((kind,['%X'%x for x in q if x],[(o[x[0]],)+x[2:] for x in a],[(o[x[0]],)+x[2:] for x in b]))
for c in signs:
    for x in FI:
        for y in RO: t1('one sign',(c,x,y))
R=random.Random(3); ev=[c for c in cm if 0x1d800<=c<=0x1daaf]
for _ in range(20000): t1('text',sum(([R.choice(heads),R.choice(FI),R.choice(RO)] for _ in range(R.randint(2,5))),[]))
HV=[q for q in lig if q[0]==cm[0x1d9ff]]+[(cm[0x1d9ff],)]; FV=[q for q in lig if q[0] in {cm[p] for p in parts}]+[(cm[p],) for p in parts]; back={g:c for c,g in cm.items() if 0x1d800<=c<=0x1daaf}; off=Counter()
for _ in range(20000):
    q=[back[g] for g in sum((list(R.choice(FV)) for _ in range(R.randint(1,3))),list(R.choice(HV)))]; t1('faces',q); r=S(''.join(map(chr,q)))
    for x in r[1:]: off[o[x[0]],x[2:]]+=1
moved=defaultdict(Counter)
for (g,p),n_ in off.items(): moved[g][p[1:]]+=n_
print('face parts that move',sum(1 for g in moved if len(moved[g])>1 or list(moved[g])[0]!=(-1000,0)),list((g,dict(c)) for g,c in moved.items() if len(c)>1)[:12])
for _ in range(10000): t1('anything',[R.choice(ev) for _ in range(R.randint(2,6))])
print(dict(C)); [print(b) for b in bad]; print(round(time.time()-t0,1))
