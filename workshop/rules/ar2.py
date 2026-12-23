from bb import *; from ucd import *; from collections import Counter,defaultdict
S,t=source('liv'); o=t.getGlyphOrder(); cm=t.getBestCmap(); Z='\u200d'; zid=t.getGlyphID(cm[0x200d]); hm=t['hmtx'].metrics
A=[c for c in cm if block(c).startswith('Arabic') and 'Presentation' not in block(c) and 'Mathematical' not in block(c)]; LE=[c for c in A if CAT[c]=='Lo']
def out(s): return [(o[g],k) for g,k,*_ in reversed(S(s)) if g!=zid]
F={}
for c in LE:
    for nm,s in (('isol',chr(c)),('init',chr(c)+Z),('medi',Z+chr(c)+Z),('fina',Z+chr(c))): F[c,nm]=tuple(g for g,_ in out(s))
dual=[c for c in LE if F[c,'init']!=F[c,'isol']]; right=[c for c in LE if c not in dual and F[c,'fina']!=F[c,'isol']]; print('dual',len(dual),'right',len(right),'none',len(LE)-len(dual)-len(right),['%X'%c for c in LE if c not in dual and c not in right])
D=Counter(); ch=Counter(); R=defaultdict(set); n=0
for a in dual:
    for b in dual+right:
        for l in(0,1):
            for r in((0,1) if b in dual else (0,)):
                s=(Z if l else '')+chr(a)+chr(b)+(Z if r else ''); q=out(s); ca,cb=l,l+1; ga=tuple(g for g,k in q if k<=ca); gb=tuple(g for g,k in q if k==cb); fa=F[a,'medi' if l else 'init']; fb=F[b,'medi' if r else 'fina']; n+=1
                if ga!=fa or gb!=fb:
                    D[(ga!=fa,gb!=fb)]+=1
                    for x,y,w in((fa,ga,'next'),(fb,gb,'prev')):
                        if x!=y: ch[(x[0],y[0]) if len(x)==len(y) else (x,y)]+=1
print(n,'pairs',D); print(len(ch),ch.most_common(60))
