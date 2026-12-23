"""Arabic with rules of our own: each letter's shape in each place, lam before alef, and marks"""
import random,time; from bb import *; from ucd import *; from collections import Counter,defaultdict
from shapecheck import words
t0=time.time(); S,t=source('liv'); o=t.getGlyphOrder(); cm=t.getBestCmap(); Z='\u200d'; zid=t.getGlyphID(cm[0x200d]); hm=t['hmtx'].metrics; n=bare(t)
A=[c for c in cm if block(c).startswith('Arabic') and 'Presentation' not in block(c) and 'Mathematical' not in block(c)]; LE=[c for c in A if CAT[c]=='Lo']
def out(s): return [(o[g],k) for g,k,*_ in reversed(S(s)) if g!=zid]
F={}
for c in LE:
    for nm,s in (('isol',chr(c)),('init',chr(c)+Z),('medi',Z+chr(c)+Z),('fina',Z+chr(c))): F[c,nm]=tuple(g for g,_ in out(s))
dual=[c for c in LE if F[c,'init']!=F[c,'isol']]; right=[c for c in LE if c not in dual and F[c,'fina']!=F[c,'isol']]; none=[c for c in LE if c not in dual and c not in right]
prev={}; nxt={}
for a in dual:
    for b in dual+right:
        for l in(0,1):
            for r in((0,1) if b in dual else (0,)):
                q=out((Z if l else '')+chr(a)+chr(b)+(Z if r else '')); ga=tuple(g for g,k in q if k<=l); gb=tuple(g for g,k in q if k>l); fa=F[a,'medi' if l else 'init']; fb=F[b,'medi' if r else 'fina']
                if ga!=fa or gb!=fb:
                    nxt[fa[0],fb[0]]=ga[0]; prev[ga[0],fb[0]]=gb[0]; assert ga[1:]==fa[1:] and gb[1:]==fb[1:],(fa,fb,ga,gb)
print('letters',len(LE),'lam-alef pairs of glyphs',len(nxt))
L=Layout(n); sc=('DFLT','arab')
rest={cm[c]:tuple(g for g,_ in out(chr(c)) if g!='uni25CC') for c in A if CAT[c]!='Lo'}; rest={k:v for k,v in rest.items() if v and v!=(k,)}; rest|={cm[c]:F[c,'isol'] for c in none if F[c,'isol']!=(cm[c],)}; print('others that change',len(rest),list(rest.items())[:4])
if rest: L.multiple({k:list(v) for k,v in rest.items()},feats=('ccmp',),scripts=sc)
for nm in('isol','fina','medi','init'):
    m={cm[c]:list(F[c,nm]) for c in (dual if nm in('medi','init') else dual+right) if F[c,nm]!=(cm[c],)}; L.multiple(m,feats=(nm,),scripts=sc)
to=defaultdict(dict)
for (x,y),z in nxt.items(): to['a',y][x]=z
SX=[]; rules=[]
for (k,y),m in to.items(): i=L.single(m); rules.append(([],[set(m)],[{y}],{0:i}))
L.chain(rules,flag=8,feats=('rlig',),scripts=sc); rules=[]
to=defaultdict(dict)
for (x,y),z in prev.items(): to[x][y]=z
for x,m in to.items(): i=L.single(m); rules.append(([{x}],[set(m)],[],{0:i}))
L.chain(rules,flag=8,feats=('rlig',),scripts=sc)
used={g for v in F.values() for g in v}|{g for v in rest.values() for g in v}|{cm[c] for c in A}|{'uni25CC'}|set(nxt.values())|set(prev.values())
marks={g for g in used if hm[g][0]==0 and g not in {v[0] for v in F.values()}}|{cm[c] for c in A if CAT[c]=='Mn'}|{g for c in A if CAT[c]=='Mn' for g,_ in out(chr(c)) if g!='uni25CC'}
print('marks',len(marks))
# anchors: ask where every mark sits on every base; b[class][base]-m[mark]
