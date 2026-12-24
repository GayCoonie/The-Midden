"""signs.py - the chart's signs: copies, recipes and traced ones. table(st) -> {code: record}"""
import pickle; from render import *; import parts,boxes
from letters2 import MOVED
from boxes import fl,ring,disc,rect
SG=['Biblos Compatibility','Punctuation Appendix','Combining Strokes','Mathematical Symbols Appendix','Technical Symbols Appendix','Kodo Symbols','Glyph Variants','Various Symbols','Geometric Shapes and Technical Symbols Appendix','Apple Compatibility','Kreative Compatibility']
CARDS=set(range(0xF5B0,0xF5C0))      # suits of cards: with the picture blocks
OWN={}; WAIT=set(CARDS)
for c in range(0x101300,0x101360):
    if c not in BY: continue
    m=re.search(r'U\+([0-9A-F]{4,6})',ROW[c]['note']); b=int(m[1],16) if m else None; b={0x101338:0x1F502,0x101320:None}.get(c,b)
    if b and b in fam.CM['W'] and b in fam.CM['R']: OWN[c]=(lambda b:lambda st:copy(st,b))(b)
    else: WAIT.add(c)
OWN[0x101358]=OWN[0x101359]=lambda st:copy(st,0x6DD); OWN[0x10135A]=OWN[0x10135B]=lambda st:copy(st,0x6DE)
sq=lambda x0,y0,x1,y1,w=1.0:[S([(x0,y0,w),(x1,y0,w),(x1,y1,w),(x0,y1,w)],STROKE,0,0,CLOSED)]
def ln(*p,w=1.0): return [S([(float(x),float(y),w) for x,y in p],STROKE)]
def pips(n):
    o={7:[(-1,1),(1,1),(-1,0),(0,0),(1,0),(-1,-1),(1,-1)],8:[(-1,1),(0,1),(1,1),(-1,0),(1,0),(-1,-1),(0,-1),(1,-1)],9:[(a,b) for a in(-1,0,1) for b in(-1,0,1)],10:[(a,b) for a in(-1,1) for b in(1.2,.4,-.4,-1.2)]+[(0,.8),(0,-.8)],11:[(a,b) for a in(-1,1) for b in(1.2,.4,-.4,-1.2)]+[(0,.8),(0,0),(0,-.8)],12:[(a,b) for a in(-1,0,1) for b in(1.2,.4,-.4,-1.2)],0:[]}[n]
    r=52 if n<10 else 43; return lambda st:ink(sq(40,-20,760,700)+[S([(400+a*200,340+b*(200 if n<10 else 190),r)],DOT) for a,b in o],'SYM',adv=800)
for c,n in zip(range(0xF5A0,0xF5A7),(0,7,8,9,10,11,12)): OWN[c]=pips(n)
def hatch(kind,round_):
    def go(st):
        X0,Y0,X1,Y1=30,-30,850,790; cx,cy,r=440,380,410; ss=[ring(cx,cy,r,w=.8)] if round_ else sq(X0,Y0,X1,Y1,.9)
        for i in range(1,6):
            t=i/6; h=math.sqrt(max(0,1-(2*t-1)**2))*r if round_ else r
            if kind=='h': y=cy-r+2*r*t; ss+=ln((cx-h,y),(cx+h,y),w=.7)
            if kind=='v': x=cx-r+2*r*t; ss+=ln((x,cy-h),(x,cy+h),w=.7)
        if kind=='g': ss+=[S([(cx-r+2*r*i/6,cy-r+2*r*j/6,24)],DOT) for i in range(1,6) for j in range(1,6) if not round_ or math.hypot(i/3-1,j/3-1)<.85]
        return ink(ss,'SYM',adv=880)
    return go
for c,k,r in ((0xF608,'h',0),(0xF609,'v',0),(0xF60A,'g',0),(0xF60B,'h',1),(0xF60C,'v',1),(0xF60D,'g',1)): OWN[c]=hatch(k,r)
def qr(st):
    import random; rnd=random.Random(7); n=15; u=54; x0,y0=40,-50; g=[[0]*n for _ in range(n)]
    for a,b in ((0,0),(n-5,0),(0,n-5)):
        for i in range(5):
            for j in range(5): g[b+j][a+i]=1 if i in(0,4) or j in(0,4) or i==j==2 else 0
    for j in range(n):
        for i in range(n):
            if not any(a-1<=i<=a+5 and b-1<=j<=b+5 for a,b in ((0,0),(n-5,0),(0,n-5))): g[j][i]=rnd.random()<.48
    ss=[]
    for j in range(n):
        i=0
        while i<n:
            if g[j][i]:
                a=i
                while i<n and g[j][i]: i+=1
                ss+=rect(x0+u*a-1.5,y0+u*(n-1-j)-1.5,x0+u*i+1.5,y0+u*(n-j)+1.5)
            else: i+=1
    return ink(ss,'LEG',adv=890)
OWN[0xF600]=qr
def nameplate(st):
    f=F[st]; a=f.scaled(f.run([ord(c) for c in fam.NAMES[st]+' '+__import__('os').environ.get('VER','')]),.8,0,60,.9); return ink(a.s,hs=.9,adv=a.adv)      # the name of the family and the number of its version
OWN[0xF800]=nameplate
def worth(st):
    a=own(st,0x261B); w=a.adv; h=move(a,lambda x,y:(x,y)); b=own(st,0x24); q=move(b,lambda x,y:(x+w-20,y)); r=join(h,q); r.adv=w+b.adv-20; return dict(k='copy',g=r,adv=r.adv)
OWN[0xF5FF]=worth
OWN[0xFA75F]=lambda st:ink(ln((-400,-90),(400,850),w=1.3)+ln((-400,850),(400,-90),w=1.3),'SYM',mark='mid',adv=0)
def dots4(n):
    P=[(150,640),(650,640),(650,140),(150,140)]
    e={0xF575:[(0,1)],0xF576:[(0,1),(1,2)],0xF577:[(0,1),(1,2),(2,3)],0xF578:[(0,1),(1,2),(2,3),(3,0)],0xF579:[(0,1),(1,2),(2,3),(3,0),(0,2)],0xF57A:[(0,1),(1,2),(2,3),(3,0),(0,2),(1,3)]}[n]
    return lambda st:ink([q for i,j in e for q in ln(P[i],P[j],w=.8)]+[S([(x,y,84)],DOT) for x,y in P],'SYM',adv=800)
for c in range(0xF575,0xF57B): OWN[c]=dots4(c)
def wheel(st):
    r=350; ss=[ring(410,350,r,w=.95)]
    for a in (0,45,90,135): dx,dy=r*math.cos(math.radians(a)),r*math.sin(math.radians(a)); ss+=ln((410-dx,350-dy),(410+dx,350+dy),w=.62)
    return ink(ss,'SYM',adv=820)
OWN[0xF5D0]=wheel
def cube(st):
    cx,cy,r=400,350,370; P=[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in range(30,390,60)]; g=22; ss=[]
    for i in (0,2,4):
        f=[P[i],P[(i+1)%6],P[(i+2)%6],(cx,cy)]; mx=sum(p[0] for p in f)/4; my=sum(p[1] for p in f)/4; ss+=fl([(x+(mx-x)*.09,y+(my-y)*.09) for x,y in f])
    for q in ss: q.fl=NEWGRP
    return ink(ss,'SYM',adv=800)
OWN[0xF605]=cube
parts.LIM.update({c:999 for c in [0xF558,0xF559,0xF5A7,0xF5A8,0xF5AB,0xF5AC,0xF5FA,0xF717,0xF5C2,0xEB70,0xF698,0xF699,0xF69A,0xF6E0,0xF6E6,0xF6E7,0xF5CE]})
parts.LIM.update({c:0 for c in [0xF5CD,0xF5CF,0xF606,0xF63E,0xF63F,*range(0xF660,0xF674),*range(0xF680,0xF684),0xF6B3,0xF6B4,0xF6B6,*range(0xF6B9,0xF6C3),0xF636,0xF841,0xF7E3,0xF7E4,0xF889,0xF887,0xF888]})
CS=[c for b in SG for c in sorted(BY) if ROW[c]['block']==b and c not in MOVED and c not in WAIT and c not in boxes.C]
def one(st,c):
    if c in OWN: return OWN[c](st)
    n=ROW[c]['name']
    if n.startswith('Combining') or ROW[c]['block']=='Combining Strokes':
        ys=np.nonzero(pic(c).any(1))[0]; cy=(BASE-(ys[0]+ys[-1])/2)/K; return sign(st,c,mark='bottom' if cy<-60 else 'top' if cy>560 else 'mid')
    r=sign(st,c)
    return r
def table(st,cs=None):
    cs=cs or CS; presign([c for c in cs if c not in OWN]); D={c:one(st,c) for c in cs}
    if cs is CS: D.update(boxes.table(st))
    return D
if __name__=='__main__':
    P='/tmp/pua/trs2.pkl'
    if os.path.exists(P) and '-n' not in sys.argv: parts._tr.update(pickle.load(open(P,'rb')))
    presign([c for c in CS if c not in OWN]); pickle.dump(parts._tr,open(P,'wb')); D={st:table(st) for st in 'WR'}; W=inked('W',D['W'],'sg'); R=inked('R',D['R'],'sg'); pickle.dump((sorted(D['W']),W,R),open('/tmp/pua/s1.pkl','wb')); print(len(W),len(R),'wait',len(WAIT),['%X'%c for c in sorted(WAIT)])
