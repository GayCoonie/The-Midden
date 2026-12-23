"""SignWriting with rules of our own: a sign, its fill, its turn; the parts of a face on a head"""
import time,random; from bb import *; from collections import Counter,defaultdict; from ucd import CAT
t0=time.time(); S,t=source('NotoSansSignWriting'); o=t.getGlyphOrder(); cm=t.getBestCmap(); hm=t['hmtx'].metrics; n=bare(t); DC=t.getGlyphID('uni25CC')
FI=[None]+list(range(0x1da9b,0x1daa0)); RO=[None]+list(range(0x1daa1,0x1dab0)); signs=[c for c in cm if 0x1d800<=c<=0x1da8b]; parts=[c for c in signs if CAT[c]=='Mn']; heads=[c for c in signs if CAT[c]!='Mn']
lig={}
for c in signs:
    for f in FI:
        for r in RO:
            q=[x for x in(c,f,r) if x]
            if len(q)>1:
                g=[i for i in S.ids(''.join(map(chr,q))) if i!=DC]
                if len(g)==1: lig[tuple(cm[x] for x in q)]=o[g[0]]
alone={cm[m]:o[S.ids(chr(m))[-1]] for m in FI+RO if m}; face={cm[p] for p in parts}; face|={v for k,v in lig.items() if k[0] in face}
hd=[cm[0x1d9ff]]+[v for k,v in lig.items() if k[0]==cm[0x1d9ff]]; dy=lambda g:0
L=Layout(n); sc=('DFLT','sgnw'); L.liga(lig,feats=('ccmp',),scripts=sc); L.single(alone,feats=('ccmp',),scripts=sc)
plain=L.multiple({g:['uni25CC',g] for g in face}); L.chain([([hd+sorted(face)],[face],[],{}),([],[face],[],{0:plain})],feats=('ccmp',),scripts=sc)      # a part without a head gets a dotted circle
L.markbase({g:('face',(0,0)) for g in face},{h:{'face':(0,0)} for h in hd+['uni25CC']},feats=('mark',),scripts=sc); L.markbase({g:('face',(0,0)) for g in face},{g:{'face':(0,0)} for g in face},mk=True,feats=('mkmk',),scripts=sc)
L.finish({g:3 if g in face else 1 for g in o[1:]}); d=data(n); N=Shaper(d); print('rules',len(lig),'built in',round(time.time()-t0,1),'s')
C=Counter(); bad=[]
def t1(kind,q):
    s=''.join(chr(x) for x in q if x); a,b=S(s),N(s); g,p=same(a,b); C[kind]+=1; C[kind+': same signs']+=g; C[kind+': same place']+=p
    if not p and sum(b[0]==kind for b in bad)<6: bad.append((kind,['%X'%x for x in q if x],[(o[x[0]],)+x[2:] for x in a],[(o[x[0]],)+x[2:] for x in b]))
for c in signs:
    for x in FI:
        for y in RO: t1('one sign',(c,x,y))
R=random.Random(3); ev=[c for c in cm if 0x1d800<=c<=0x1daaf]
for _ in range(20000): t1('text',sum(([R.choice(heads),R.choice(FI),R.choice(RO)] for _ in range(R.randint(2,5))),[]))
for _ in range(20000): t1('faces',sum(([R.choice(parts),R.choice(FI),R.choice(RO)] for _ in range(R.randint(1,3))),[0x1d9ff,R.choice(FI),R.choice(RO)]))
for _ in range(10000): t1('anything',[R.choice(ev) for _ in range(R.randint(2,6))])
print(dict(C)); [print(b) for b in bad]; print(round(time.time()-t0,1))
