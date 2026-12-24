"""faces.py - custom emoji: 54 bases and 361 parts that are laid on a base without a width of their own, and whole faces put together from the same parts.
All parts share one frame: the middle of the face is (50, 54), its radius 40, the eyes sit at (36, 47) and (64, 47), the mouth at (50, 70). A base shows its colour at the rim only, so eyes and mouth stay readable."""
import math
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
from shapely import affinity
from kit import *
from games import names,ring,star,P_
CX,CY,FR=50,54,40
def mt(x): 
    "both sides: a drawing and its mirror image"
    s=scene(x) if isinstance(x,str) else x; return [*s,*place(s,50,50,100,0,True)]
def P(d): return unary_union([Polygon(l).buffer(0) for l,_ in svg(d)])
def flipg(g): return affinity.scale(g,-1,1,origin=(50,50))
def outl(g,w): return [Item('L',[list(r.coords)[:-1]],True,'k',w) for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' for r in[q.exterior,*q.interiors]]
def grid(g,p,r,col,m=.9):
    x0,y0,x1,y1=g.bounds; h=g.buffer(-r-m); o=[]
    for i in range(int(y0/p)-1,int(y1/p)+2):
        for j in range(int(x0/p)-1,int(x1/p)+2):
            x,y=j*p+(p/2 if i%2 else 0),i*p*.87
            if h.contains(Point(x,y)): o+=scene(f'{col} c {x:.2f} {y:.2f} {r}')
    return o
def inv(g,c,p=5.2,w=1.7):
    "black with white lines: the dark kind of a colour"
    a={'n':45,'r':90,'e':0}[c]; h=g.buffer(-1.6); o=[shape(g,'k')]
    for i in range(-30,31):
        l=affinity.translate(affinity.rotate(LineString([(-130,i*p),(130,i*p)]),a,origin=(0,0)),50,50).intersection(h)
        for q in([l] if l.geom_type=='LineString' else getattr(l,'geoms',[])):
            if q.geom_type=='LineString' and q.length>2.5: o.append(Item('L',[list(q.coords)],False,'w',w))
    return o
TONES=['t1','t2','t3','t4','t5','w','k','r','o','y','G','c','b','v','n','p','e']      # the order of the 17 colours of bases and hands
DARK={'t4','t5','k','N','R'}
def fill(g,c,w=2.6,line=True,p=1.0):
    """an area in one of the colours, with its outline"""
    if c=='k': return [shape(g,'k')]
    if c=='t4': return [shape(g,'k'),*grid(g,5.2*p,1.15,'w')]
    if c=='t5': return [shape(g,'k'),*grid(g,9*p,1.0,'w')]
    if c=='N': return inv(g,'n')
    if c=='R': return inv(g,'r')
    a=[shape(g,'w')]+(grid(g,{'t1':12,'t2':7.6,'t3':5.2}[c]*p,1.05,'k',.6) if c in('t1','t2','t3') else []) if c[0]=='t' or c=='w' else [shape(g,c)]
    return a+(outl(g,w) if line else [])
disc=Point(CX,CY).buffer(FR,quad_segs=16); RIM=disc.difference(Point(CX,CY).buffer(27.5,quad_segs=16))
def base(c,extra=None):
    o=[]
    if extra=='ears':
        for f in(0,1):
            g=P('M20 38 C10 34 2 26 -2 14 C-3 34 0 54 16 62 Z'); g=flipg(g) if f else g; o+=fill(g,c,3.6)
    if extra=='antennae': o+=mt('k4 q 40 22 38 8 28 -4;k c 27 -5 5.4')
    if c=='dot': return o+[Item('L',[[(CX+(FR-1.5)*math.cos(a+t),CY+(FR-1.5)*math.sin(a+t)) for t in(-.085,0,.085)]],False,'k',4.4) for a in(i*math.pi/9 for i in range(18))]
    o+=[shape(disc,'w')]
    if c!='w': o+=fill(RIM.intersection(Point(CX,CY).buffer(FR-2,quad_segs=16)) if c[0]=='t' and c<'t4' else RIM,c,line=False,p=.92)
    return o+scene(f'k4 c {CX} {CY} {FR-1}')
D={}
for i,e in enumerate((None,'ears','antennae')):
    for j,c in enumerate(TONES+['dot']): D[0x100200+18*i+j]=base(c,e)
HC=['k','N','n','r','o','y','w','e']
hair=dict(long='M5 97 C-1 58 4 7 50 7 C96 7 101 58 95 97 L81 97 C86 80 86 60 81 46 C70 45 56 40 48 27 C43 39 32 45 19 47 C14 60 14 80 19 97 Z',
 medium='M8 74 C2 40 12 7 50 7 C88 7 98 40 92 74 L82 74 C85 62 84 52 80 44 C66 43 50 38 40 27 C35 38 28 44 20 47 C16 56 15 65 18 74 Z',
 short='M11 50 C7 22 26 7 50 7 C74 7 93 22 89 50 L82 45 C79 36 74 31 66 30 C52 33 38 33 30 29 C25 36 22 43 18 47 Z',
 bald='M13 66 C5 52 7 34 19 24 L25 32 C20 41 18 52 20 63 Z')
def curls():
    g=[Point(CX+37*math.cos(a),CY-39*math.sin(a)).buffer(9.4,quad_segs=5) for a in(math.radians(-6+i*24) for i in range(9))]+[Point(CX+25*math.cos(a),CY-31*math.sin(a)).buffer(8,quad_segs=5) for a in(math.radians(30+i*30) for i in range(5))]
    return unary_union(g).buffer(2).buffer(-2)
G=lambda n: unary_union([P(hair[n]),flipg(P(hair[n]))]) if n=='bald' else P(hair[n])
HG=dict(long=G('long'),medium=G('medium'),short=G('short'),bald=G('bald'),bun=unary_union([G('short'),Point(50,0).buffer(10,quad_segs=8)]),curly=curls())
for i,s in enumerate(('long','medium','short','bald','bun','curly')):
    for j,c in enumerate(HC):
        o=fill(HG[s],c,3.2)
        if s=='bald': o+=scene('k2.2 q 44 18 46 10 40 4;k2.2 q 50 17 52 8 50 1;k2.2 q 56 18 60 10 60 4')
        if s=='bun': o+=scene(('w' if c in DARK else 'k')+'2.2 q 41 8 50 11 59 8')
        D[0x100240+8*i+j]=o
bfull=P('M12 50 C15 62 22 66 30 61 C38 56 62 56 70 61 C78 66 85 62 88 50 C94 78 76 98 50 98 C24 98 6 78 12 50 Z').difference(affinity.scale(Point(50,71).buffer(1,quad_segs=10),13,5.6))
blong=P('M12 50 C15 62 22 66 30 61 C38 56 62 56 70 61 C78 66 85 62 88 50 C94 80 72 104 50 118 C28 104 6 80 12 50 Z').difference(affinity.scale(Point(50,71).buffer(1,quad_segs=10),13,5.6))
must=P('M50 61 C43 54 32 57 24 70 C34 74 46 71 50 66 C54 71 66 74 76 70 C68 57 57 54 50 61 Z'); stub=P('M15 58 C22 66 28 64 34 61 C42 57 58 57 66 61 C72 64 78 66 85 58 C84 78 70 90 50 90 C30 90 16 78 15 58 Z').difference(affinity.scale(Point(50,71).buffer(1,quad_segs=10),15,7.6))
def stubble(c):
    if c in('k','N','w'):
        L=grid(stub,{'k':6,'N':5,'w':10}[c],.9,'k',.3); o=[]
        for q in L: x,y=[sum(z)/len(z) for z in zip(*q.pts[0])]; d=2.6 if c!='w' else 1.6; o+=scene(f'k1.8 l {x-(x-50)*.03:.2f} {y-d/2:.2f} {x+(x-50)*.03:.2f} {y+d/2:.2f}')
        return o
    return [shape(stub,c)]
for j,c in enumerate(HC):
    D[0x100290+j]=fill(bfull,c,3); D[0x100298+j]=fill(must,c,2.6); D[0x1002A0+j]=stubble(c); D[0x1002A8+j]=fill(blong,c,3)
D[0x10023E]=scene(';'.join(f'k2 l {x} {y0} {x} {y0+n}' for x,y0,n in((32,28,9),(38,24,14),(44,22,17),(50,21,18),(56,22,17),(62,24,14),(68,28,9)))); D[0x10023F]=mt(';'.join(f'k2.2 l {x+3} 57 {x} 64' for x in(20,26,32)))
e2=lambda t: mt(t)
HEART='M0 26 C-34 2 -26 -26 -8 -20 C-3 -18 0 -14 0 -11 C0 -14 3 -18 8 -20 C26 -26 34 2 0 26 Z'
def at(d,x,y,s,col='k',w=0): L=[([(x+a*s,y+b*s) for a,b in l],c) for l,c in svg(d)]; return [Item('F',[l for l,_ in L],True,col)]+([Item('L',[l],True,'k',w) for l,_ in L] if w else [])
def swirl(x,y,r,t=2.3,w=2.2,f=1,n=44): return Item('L',[[(x+f*r*i/n*math.cos(t*2*math.pi*i/n),y+r*i/n*math.sin(t*2*math.pi*i/n)) for i in range(3,n+1)]],False,'k',w)
brow=lambda a,b,c,d,w=3.2: f'k{w} l {a} {b} {c} {d}'
dot='k e 36 47 4.6 6.6'; big='wk2.6 c 36 47 9'
EY=[mt(dot),mt(dot+';k2.2 l 31 42 26 38;k2.2 l 33.6 40 30.4 34.6;k2.2 l 37 39.4 37 33.6'),mt('k3.6 q 28 50 32 43 40 43 44 50'),mt('k3.6 q 28 45 32 51 40 51 44 45'),[*scene(dot),*scene('k3.6 q 56 49 60 43 68 43 72 49')],
 mt('k3.4 l 28 41 43 47 28 53'),[*scene('k3 l 28 43 44 43;k3 l 56 43 72 43;k c 41 47.6 4.4;k c 69 47.6 4.4;k3 q 28 36 35 33 43 36;k3 q 57 33 65 29 72 33')],mt(dot+';'+brow(26,34,44,42,3.6)),mt(dot+';'+brow(26,38,42,31,3.2)),mt('k3.4 l 43 41 29 47 43 53;'+brow(26,35,44,38,3)),mt('k3.6 q 28 47 32 53 40 53 44 47;'+brow(27,40,42,33)),
 [*scene('k c 38 45 4.6;k c 66 45 4.6;k3 q 28 35 35 30 43 33;k3 l 57 37 72 36')],mt('k3.8 l 27 47 45 47'),mt('k3.4 q 29 51 37 50 44 45;k3 q 27 42 35 41 43 35'),mt('wk2.8 c 36 46 9.4;k c 36 46 3.4'),mt('wk2.6 c 36 48 9;k c 36 48 2.6;'+brow(26,36,42,31,2.8)),
 mt('wk2.6 c 36 47 9.4')+scene('k c 38 40.6 4;k c 66 40.6 4'),mt('wk2.6 c 36 47 9.4;k c 41 47 3.8'),[swirl(35,47,11),swirl(65,47,11,f=-1)],[*at(HEART,35,46,.44,'r',2.4),*at(HEART,65,46,.44,'r',2.4)],[*scene(f'yk2.2 p {star(5,12.4,5.4,35,47)};yk2.2 p {star(5,12.4,5.4,65,47)}')],[z for x in(35,65) for z in scene(f'k2.8 q {x+6.4} 40 {x+1} 37 {x-6} 40.6 {x-3} 45.4 {x+3} 48 {x+6} 53 {x} 57 {x-6.4} 54;k2.4 l {x} 32.6 {x} 61.4')],
 mt('k c 36 47 10.4')+scene('w c 39.4 43 3.6;w c 33 50 1.9;w c 67.4 43 3.6;w c 61 50 1.9'),mt('wk2.6 c 36 47 10.4;k c 36 46 7;k2 q 28 53 36 56 44 53')+scene('w c 38 43.4 2.4;w c 66 43.4 2.4'),mt('k3.2 l 27 45 45 45;k c 36 47.6 4;k2 q 28 54 36 58 44 54;k1.8 q 30 59 36 61.6 42 59'),
 [*scene('wk2.6 c 35 45 11;k c 35 45 4;wk2.6 c 65 48 6.4;k c 65 48 2.8')],mt('yk2.4 s 25 47 36 39 47 47 36 55;k s 34 47 36 40 38 47 36 54'),mt('wk2.6 c 36 47 9.6;k c 36 47 3.6;r1 l 0 0 0 0'.split(';r1')[0]+';'+';'.join(f'k1.3 l {36+9*math.cos(a):.1f} {47+9*math.sin(a):.1f} {36+5.4*math.cos(a+.3):.1f} {47+5.4*math.sin(a+.3):.1f}' for a in(i*math.pi/4 for i in range(8)))),
 [*scene('wk2.6 c 35 45 11;k c 31 41 3.4;wk2.6 c 65 47 8;k c 69 51 3;k3 q 24 34 32 29 42 31;k3 l 57 36 72 39')]]
for i,x in enumerate(EY): D[0x1002B0+i]=x
grin='wk3 d M28 63 H72 C71 78 62 85 50 85 C38 85 29 78 28 63 Z'
def lips(o=0): return 'rk2 d M34 70 C40 62 46 62 50 65 C54 62 60 62 66 70 C60 80 40 80 34 70 Z;k2 l 36 70 64 70'
tongue=lambda x,y,s=1: f'pk2.4 d M{x-7*s} {y} V{y+9*s} C{x-7*s} {y+18*s} {x+7*s} {y+18*s} {x+7*s} {y+9*s} V{y} Z;k1.8 l {x} {y+2} {x} {y+9*s}'
flame='M0 0 C10 -8 22 -8 30 -2 C36 -10 44 -10 50 -4 C46 0 48 6 54 8 C46 14 38 14 32 10 C24 18 12 14 0 0 Z'
MO=[scene(grin+';k2 l 29 71 71 71'),scene('k d M28 63 H72 C71 78 62 85 50 85 C38 85 29 78 28 63 Z;w R 33 63 34 6;w s 42 82 50 76 58 82 50 84'),scene('k3.8 q 27 63 36 75 50 79 64 75 73 63'),scene('k3.6 q 34 68 42 74 50 75.6 58 74 66 68'),scene('k3.8 l 34 71 66 71'),scene('k3.6 q 35 75 42 70 50 68.6 58 70 65 75'),scene('k3.8 q 29 80 37 69 50 65 63 69 71 80'),scene('k d M33 82 C35 68 42 63 50 63 C58 63 65 68 67 82 C58 77 42 77 33 82 Z'),scene('k3.8 q 34 72 48 74 60 71 68 64'),scene('k3.8 l 35 74 66 67'),scene('k3.8 q 34 70 48 68 58 71 66 77'),scene(lips()),
 scene('k3.4 q 46 61 56 63 55 67 48 69 56 71 56 76 46 79'),[*scene('k3.4 q 42 61 52 63 51 67 44 69 52 71 52 76 42 79'),*at(HEART,70,72,.36,'r',2.4)],scene('k e 50 72 8.6 10.6'),scene('wk3 R 30 63 40 15 5;k2 l 30 70.5 70 70.5;'+';'.join(f'k1.8 l {x} 63 {x} 78' for x in(38,46,54,62))),scene('k3.6 q 28 63 38 75 50 78 60 76 70 66;'+tongue(62,71,.62).replace('pk2.4','pk2.2')),scene('k3.6 q 31 66 40 70 50 71 60 70 69 66;'+tongue(52,71,1)),
 [*scene('k3.6 q 31 66 40 70 50 71 60 70 69 66;Gk2.4 d M43 71 V88 C43 94 59 94 59 88 V71 Z;wk1.6 c 51 81.6 6;k t 51 81.6 8.4 $')],scene('k3.6 q 28 71 34 65 41 71 48 77 55 71 62 65 70 71'),scene('k3 l 28 70 72 70;'+';'.join(f'k2.2 l {x} 66 {x} 74' for x in range(31,71,6))+';wk2 R 66 67 8 6;k2.4 l 72 72 74 81'),scene('k3.6 q 29 65 39 75 50 78 61 75 71 65;wk2 R 44 77 6 7;wk2 R 50 77 6 7'),scene('k e 46 72 5 6;wk2.6 d M60 74 C62 68 70 66 74 70 C80 64 92 66 92 74 C100 76 98 88 88 87 C82 93 72 90 71 84 C62 86 57 80 60 74 Z'),scene('k3.6 q 34 69 48 73 66 67;ck2.2 d M61 71 C68 78 68 88 61 89 C54 88 54 79 61 71 Z'),
 scene('k3.2 q 28 72 33 67 38 72 43 77 48 72 53 67 58 72 63 77 70 71;Gk2 s 46 74 52 72 56 78 50 82'),scene('Gk2.6 d M38 66 C38 60 62 60 62 66 C63 76 70 84 72 100 C62 106 38 106 28 100 C30 84 37 76 38 66 Z;k2.2 q 45 70 43 84 40 98;k2.2 q 55 70 57 84 60 98'),scene('k3.6 q 34 73 44 69 56 70;wk2.4 p 50 66 54 61 88 86 84 91;k2.6 l 60 71 84 88;k c 85 88 5'),
 [*scene('k c 44 70 4;yk2.4 p 48 67 78 61 78 73 48 72;k1.6 l 56 66 56 72;k1.6 l 64 64 64 73;k1.6 l 71 62 71 73'),Item('L',[swirl(85,66,8,1.7).pts[0]],False,'k',2.6)],scene('k R 24 62 52 17 3;w1.6 l 0 0 0 0'.split(';w1.6')[0]+';w t 34 70.5 10 #;w t 44.6 70.5 10 @;w t 55.4 70.5 10 !;w t 66 70.5 10 %'),scene('k d M28 63 H72 C70 78 62 84 50 84 C38 84 30 78 28 63 Z;w p 33 63 42 63 37.5 76;w p 58 63 67 63 62.5 76'),
 scene('k d M24 61 C40 67 60 67 76 61 C76 80 64 89 50 89 C36 89 24 80 24 61 Z;'+';'.join(f'w p {x} {63.6+(1.4 if 1<i<5 else .6)} {x+7} {63.6+(1.4 if 1<i<5 else .6)} {x+3.5} 74;w p {x+3.4} 86 {x+10} 86 {x+6.6} 77' for i,x in enumerate((27.5,34.6,41.6,48.4,55.4,62.4)) if i<6)),scene('k d M24 86 C28 66 38 60 50 60 C62 60 72 66 76 86 C62 80 38 80 24 86 Z;'+';'.join(f'w p {x} {y} {x+7} {y-1.4*(1 if x<45 else -1 if x>54 else 0)} {x+3.6} {y+9}' for x,y in((34,69),(41,65),(48,64),(55,65),(62,68)))+';'+';'.join(f'w p {x} {y} {x+7} {y} {x+3.5} {y-8}' for x,y in((34,81.4),(43,79.6),(52,79.8),(61,81.6)))),
 scene('k3.6 q 32 70 42 74 54 74 68 66;wk2 R 40 71.4 6 5.4;wk2 R 46 72 6 5.4;k2.4 q 38 78 46 81 54 78'),[*scene('k e 40 71 6 8'),*[Item(q.k,[[(44+1.02*x,71+1.25*y) for x,y in l] for l in q.pts],q.closed,q.col,q.w) for q in[Item('F',[svg(flame)[0][0]],True,'o'),Item('L',[svg(flame)[0][0]],True,'k',2.4)]],*scene('k2 q 56 70 68 66 76 70')]]
for i,x in enumerate(MO): D[0x1002D0+i]=x
AC=['k','n','o','w','e']
rearO=unary_union([Point(16,18).buffer(15),Point(84,18).buffer(15)]); rearI=[(16,18),(84,18)]; pear=P('M10 40 C8 24 9 8 13 -4 C24 2 33 10 38 19 Z')
for j,c in enumerate(AC): D[0x100300+j]=fill(rearO,c,3)+(scene(';'.join(f'w c {x} {y} 6.6' for x,y in rearI)) if c=='k' else []); D[0x100305+j]=fill(unary_union([pear,flipg(pear)]),c,3)+(mt('w p 14.6 29 16 9 28 17') if c=='k' else [])
horn=P('M20 30 C10 22 6 8 10 -6 C16 6 24 12 34 19 Z')
for j,c in enumerate(['k','R','r','y','w','e']): D[0x10030A+j]=fill(unary_union([horn,flipg(horn)]),c,3)
X={0x100310:'wk2.8 c 50 58 7',0x100311:'wk2.8 d M50 48 C52 54 62 56 62 61 C62 66 56 65 50 65 C44 65 38 66 38 61 C38 56 48 54 50 48 Z;k c 45 61.6 1.5;k c 55 61.6 1.5',0x100312:'wk2.8 d M46 52 C40 62 10 66 -4 70 C-10 74 -4 80 4 78 C24 76 50 74 58 62 C60 56 56 50 54 50',0x100313:'rk2.8 c 50 58 8.4;w c 47 55 1.8',0x100314:'pk2.8 e 50 58 13 9.4;k e 45 58 2.2 3.8;k e 55 58 2.2 3.8',0x100315:'k d M40 54 C44 51 56 51 60 54 C61 60 54 65 50 65 C46 65 39 60 40 54 Z;w1.6 q 45 55.6 48 54.6 51 54.8;k2.4 l 50 65 50 70',
 0x100316:'k2 q 34 27 50 23 66 27;k2 q 32 33 50 29 68 33;k1.8 l 20 45 25 47;k1.8 l 19 50 25 50;k1.8 l 80 45 75 47;k1.8 l 81 50 75 50;k2 q 34 60 29 66 30 72;k2 q 66 60 71 66 70 72',0x100317:';'.join(f'rk1.8 c {x} {y} 2.8' for x,y in((26,60),(33,66),(30,34),(44,28),(68,33),(72,62),(66,68),(57,84))).replace('rk1.8','wk2'),0x100318:'k2.6 q 40 40 34 30 40 22;k2.6 q 60 40 66 30 60 22;k2.6 l 50 20 50 40;k2.2 q 43 26 50 23 57 26;k2.2 q 42 32 50 29 58 32;k2.2 q 44 38 50 35.6 56 38',
 0x100319:'k2.4 l 64 26 72 62;k1.8 l 62 34 70 31;k1.8 l 64 41 72 38.6;k1.8 l 66 49 74 46.6;k1.8 l 68 57 75.6 54.6;k2.4 l 24 62 38 70;k1.8 l 26 68 30 61;k1.8 l 32 71 36 64',0x10031A:'ck2 d M34 54 C40 64 41 72 34 73 C27 72 28 64 34 54 Z;ck2 d M66 54 C72 64 73 72 66 73 C59 72 60 64 66 54 Z',0x10031B:'ck2.4 d M82 20 C91 32 92 42 82 43 C72 42 73 32 82 20 Z',0x10031C:'wk2.4 d M38 62 C30 58 24 62 25 66 C16 64 12 72 18 76 C16 82 26 84 29 79 C34 82 39 76 36 72 Z;wk2.4 d M62 62 C70 58 76 62 75 66 C84 64 88 72 82 76 C84 82 74 84 71 79 C66 82 61 76 64 72 Z',
 0x10031D:'yk3 e 50 4 24 7;wk2.2 e 50 4 16 3',0x100320:'wk2.2 c 14 16 6;wk2.2 c 28 4 4;wk2.2 c 84 12 8;wk2.2 c 70 0 4;wk2.2 c 95 30 4;wk2.2 c 4 34 4;w c 0 0 0'.rsplit(';',1)[0],0x100321:'k t 78 18 13 Z;k t 90 5 10 Z;k t 98 -6 7 Z',0x100322:'k3 q 68 14 70 24 60 25;k3 q 76 13 75 23 85 23;k3 q 85 31 75 31 76 41;k3 q 60 32 70 32 69 41',0x100323:f'rk2.6 p {star(9,22,11,50,4)};yk2 p {star(7,11,5.6,50,4)}',
 0x100324:'k2.8 q 8 86 14 97 26 103;k2.8 q 92 86 86 97 74 103;k2.4 q 0 92 8 104 20 111;k2.4 q 100 92 92 104 80 111',0x100325:'k2.8 q 34 8 50 3 66 8;k2.8 q 34 100 50 105 66 100;k p 66 2 73 9 63 11;k p 34 106 27 99 37 97',0x100326:'k2.8 q 6 38 1 54 6 70;k2.8 q 94 38 99 54 94 70;k2.4 q 0 42 -5 54 0 66;k2.4 q 100 42 105 54 100 66',
 0x100333:'k3 q 47 63 38 63 30 72 28 92;k3 q 53 63 62 63 70 72 72 92',0x100334:'k2.8 q 43 22 44 38 50 41 56 38 57 22;k l 0 0 0 0'.rsplit(';',1)[0]+';k2.6 l 50 24 50 36',
 0x100340:'wk2.8 c 64 47 13;k2.2 q 77 50 84 66 80 86',0x100341:'wk3 c 34 47 12.4;wk3 c 66 47 12.4;k3 q 46 45 50 43 54 45;k3 l 22 44 13 40;k3 l 78 44 87 40',0x100342:'k d M16 38 H48 C49 52 44 59 34 59 C22 59 16 52 16 38 Z;k d M52 38 H84 C84 52 78 59 66 59 C56 59 51 52 52 38 Z;k4 l 12 39 88 39;w2 l 25 43 21.6 50;w2 l 61 43 57.6 50',0x100343:'wk3 R 13 36 74 21;rk2 R 19 40.6 26 12;bk2 R 55 40.6 26 12',
 0x100344:'ck3 d M14 36 H86 V52 C86 60 60 62 54 55 C52 53 48 53 46 55 C40 62 14 60 14 52 Z;k4 l 14 41 9 40;k4 l 86 41 91 40;k3 l 14 36 86 36',0x100345:'wk3 c 34 45 11;wk3 c 66 45 11;k3 l 45 44 55 44;wk2.6 d M46 46 C42 58 40 64 46 64 H54 C60 64 58 58 54 46;k d M50 65 C40 62 32 66 27 75 C38 78 62 78 73 75 C68 66 60 62 50 65 Z;k4 q 24 33 32 28 42 32;k4 q 76 33 68 28 58 32',0x100346:'k d M14 40 C26 34 40 36 50 41 C60 36 74 34 86 40 C88 52 80 60 68 59 C60 58 54 54 50 51 C46 54 40 58 32 59 C20 60 12 52 14 40 Z;w e 35 47 7 4.6;w e 65 47 7 4.6',
 0x100347:'k d M15 40 C20 20 80 20 85 40 L86 41 H14 Z;k d M13 56 C40 62 60 62 87 56 C86 80 70 91 50 91 C30 91 14 80 13 56 Z;k p 86 38 100 28 98 40 104 46 88 46',0x100348:'wk3 d M22 34 C40 28 60 28 78 34 C80 66 68 88 50 88 C32 88 20 66 22 34 Z;k3.4 q 31 50 36 44 42 50;k3.4 q 58 50 64 44 69 50;k d M34 64 H66 C64 78 56 80 50 80 C44 80 36 78 34 64 Z;k2.2 l 22 42 12 40;k2.2 l 78 42 88 40',0x100349:'wk3 d M27 60 C40 56 60 56 73 60 V78 C64 88 36 88 27 78 Z;k2 l 33 67 67 67;k2 l 33 74 67 74;k2.4 l 27 62 14 54;k2.4 l 73 62 86 54;k2.4 l 27 77 18 74;k2.4 l 73 77 82 74',
 0x10034A:'wk2.6 p 40 62 60 60 70 78 62 86 52 80 42 90 32 78;k2 l 48 64 46 76;k2 l 54 63 57 74',0x10034B:'wk3 d M14 44 C18 30 40 24 86 40 L82 29 C66 14 30 14 18 32 Z;k2 l 34 24 31 31;k2 l 50 21 49 30;k2 l 66 24 68 33;wk2.6 d M80 30 L92 22 L96 28 L86 35 Z',0x10034C:'k d M20 31 C22 8 78 8 80 31 C62 24 38 24 20 31 Z',0x10034D:'k d M18 30 C18 4 82 4 82 30 Z;rk2.6 R 14 27 72 8;rk2.4 c 50 4 5;k2.4 q 70 34 80 60 76 92'.replace(';k2.4 q 70 34 80 60 76 92',''),
 0x100354:'nk3 d M-2 24 C20 32 80 32 102 24 C98 34 78 38 50 38 C22 38 2 34 -2 24 Z;nk3 d M24 27 C24 8 32 -8 40 -6 C46 -4 54 -4 60 -6 C68 -8 76 8 76 27 C60 31 40 31 24 27 Z;k3 q 25 21 50 25 75 21',0x100355:'yk3 p 58 -18 30 26 76 26;k2.4 l 47 -1 69 9;k2.4 l 38 14 74 20;rk2.2 c 58 -18 5',0x100356:'rk3 d M18 30 C18 4 82 4 82 30 Z;rk3 d M78 24 C92 24 102 28 106 34 L80 34 Z;k2.2 q 50 10 50 20 50 30;wk1.8 c 50 20 6;k c 50 9 3',
 0x10036E:'ek3 p 16 34 30 14 38 18 50 -14 62 16 72 12 84 34 66 30 50 35 34 30;k2 l 50 -14 45 10 50 30;k2 l 38 18 36 28;k2 l 62 16 66 28',0x10036F:'rk3 d M18 28 C24 4 48 -12 74 -6 C88 -2 96 10 98 22 L88 24 C84 16 80 12 72 12 L82 28 Z;wk3 R 13 24 74 11 5;wk2.8 c 95 27 7',
 0x100371:'rk2.6 p -4 84 16 84 16 104 -4 104 4 94;rk2.6 p 104 84 84 84 84 104 104 104 96 94;wk3 R 10 80 80 20;k t 50 90 13 1337',0x100372:'k3.4 l 88 104 96 70;wk2.8 p 96 70 70 50 78 38 92 32 106 34 116 42;k2 l 96 70 78 38;k2 l 96 70 92 32;k2 l 96 70 106 34'.replace('116 42','112 42'),0x100373:'k3 l 12 104 -2 50;k3 l 88 104 102 50;rk2.6 p -2 50 -20 58 -16 74 3 68;rk2.6 p 102 50 120 58 116 74 97 68'.replace('-20 58','-14 57').replace('-16 74','-10 73').replace('120 58','114 57').replace('116 74','110 73'),
 0x100374:';'.join(f'k4.6 l {x} 10 {x} 98' for x in(20,35,50,65,80))+';k4.6 l 8 12 92 12;k4.6 l 8 96 92 96',0x100375:'k2.4 q 10 26 26 38 42 22 58 38 74 22 92 34;'+';'.join(f'{c}k2 e {x} {y} 4 6 {a}' for c,x,y,a in(('r',18,41,10),('y',32,38,-10),('G',46,33,0),('b',58,45,0),('r',71,32,12),('y',86,38,-14))),
 0x100396:'k d M12 100 C14 88 30 86 50 92 C70 86 86 88 88 100 L92 116 H8 Z;w2.4 l 34 92 58 114;w2.4 l 66 92 42 114',0x10039E:'k d M50 92 L30 82 L4 66 L8 92 L22 114 H78 L92 92 L96 66 L70 82 Z;w p 44 94 56 94 58 114 42 114;rk2 p 44 95 56 95 53 101 58 108 42 108 47 101',0x1003A0:'rk3 d M14 114 C14 94 34 90 50 92 C66 90 86 94 86 114 Z;wk2.4 R 44 92 12 22;k3.4 l 14 109 44 109;k3.4 l 56 109 86 109'}
for c,t in X.items(): D[c]=scene(t)
D[0x100346]=scene(X[0x100346])
D[0x10031E]=[*at(HEART,14,18,.36,'r',2.4),*at(HEART,88,14,.44,'r',2.4),*at(HEART,72,-2,.26,'r',2.2),*at(HEART,96,40,.24,'r',2.2)]
cl='M12 20 C4 20 0 12 6 6 C6 -4 20 -8 26 0 C34 -8 46 0 42 8 C50 12 46 20 38 20 Z'
D[0x10031F]=[*at(cl,-4,24,.72,'w',2.6),*at(cl,66,16,.8,'w',2.6),*at(cl,-8,88,.8,'w',2.6),*at(cl,64,92,.86,'w',2.6)]
ck_=P('M13 54 C20 51 30 54 37 58 L34 72 C28 69 22 69 18 72 Z'); paint=unary_union([ck_,flipg(ck_),P('M42 17 H58 L55 41 H45 Z'),P('M40 93 H60 L56 80 H44 Z')])
for j,c in enumerate(['k','w','r','o','y','G','c','b','v','n','p','e']): D[0x100327+j]=fill(paint,c,2,p=.8)
# hands
def cap(x0,y0,x1,y1,w): return LineString([(x0,y0),(x1,y1)]).buffer(w/2,quad_segs=5)
def hnd(palm,fingers,w):
    """palm: points of a polygon, fingers: (x0,y0,x1,y1)"""
    g=unary_union([Polygon(palm).buffer(2,quad_segs=4)]+[cap(*f,w) for f in fingers]); return g.buffer(.4).buffer(-.4)
def handset(kind):
    if kind=='hug':
        a=hnd([(8,92),(22,86),(28,98),(16,106)],[(12,92,4,80),(16,89,11,74),(21,88,19,73),(24,90,27,77),(24,99,36,94)],6.4); return [a,flipg(a)],''
    if kind=='hush':
        a=hnd([(44,84),(62,84),(62,104),(44,104)],[(50,86,50,62),(56,88,64,86),(56,94,66,93),(56,100,64,100),(48,90,42,84)],7.2); return [a],'l 53.4 83 61 82.6;l 54 90 64 89.6;l 54 97 64 96.6'
    if kind=='mouth':
        a=hnd([(44,66),(66,64),(70,84),(48,86)],[(46,67,28,64),(46,72.6,25,71),(47,78.6,26,78.6),(48,84,31,85.6),(62,68,58,57)],6.6); a=unary_union([a,P('M62 68 L78 80 L70 96 L56 88 Z')]); return [a],'l 30 67.6 47 69.6;l 29 75 47 75.6;l 31 82 48 81.4'
    if kind=='ears':
        a=hnd([(2,52),(14,50),(16,68),(4,70)],[(5,53,4,38),(10,52,11,36),(15,53,18,38),(5,60,-4,50)][:3]+[(13,64,20,56)],6.4); return [a,flipg(a)],'l 7.4 40 7.6 52;l 14.2 40 12.6 52;l 92.6 40 92.4 52;l 85.8 40 87.4 52'
    if kind=='eyes':
        a=hnd([(18,54),(36,52),(38,70),(22,74)],[(20,55,20,39),(26.6,54,27.6,36),(33.4,53,35.4,36),(38,58,43,42)],6.6); return [a,flipg(a)],'l 23.4 40 23.2 54;l 31 38 30 53;l 38.8 42 35.6 54;l 76.6 40 76.8 54;l 69 38 70 53;l 61.2 42 64.4 54'
    if kind=='peek':
        a=hnd([(16,58),(34,56),(36,74),(20,78)],[(18,59,13,41),(24,57,24,36),(31,57,40,37),(35,64,46,54)],6.4); return [a,flipg(a)],''
    if kind=='salute':
        a=P('M52 33 L78 24 C84 22 88 24 90 30 L98 50 L88 58 L80 42 L58 40 C52 40 49 35 52 33 Z'); return [a],'l 58 34.6 78 28.6;l 60 37.6 80 34.6'
    if kind=='palm':
        a=hnd([(34,50),(58,42),(66,66),(44,74)],[(37,49,28,32),(43,46.6,37,28),(49.6,44.4,46,27),(56,43,56,29),(62,56,70,46)],6.8); a=unary_union([a,P('M44 72 L66 64 L80 96 L58 104 Z')]); return [a],'l 32.6 32 41 48;l 41.6 30 47 46;l 51 30 53.4 44'
for k,(b,n) in dict(hug=(0x1003CE,17),hush=(0x1003F0,17),mouth=(0x100401,17),ears=(0x100412,17),eyes=(0x100423,17),peek=(0x100434,17),salute=(0x100445,17),palm=(0x1004DE,17)).items():
    g,ln=handset(k)
    for j,c in enumerate(TONES): D[b+j]=[z for h in g for z in fill(h,c,2.4,p=.8)]+(scene(';'.join(('w' if c in DARK else 'k')+'1.8 '+z for z in ln.split(';'))) if ln else [])
def E(i): return D[0x1002B0+i]
def M(i): return D[0x1002D0+i]
def X_(c): return D[0x100000+c]
def face(*p,b='w'): return [*base(b),*[z for q in p for z in(scene(q) if isinstance(q,str) else q)]]
def full(p,s=118,y=50): return place(p,50,y-(4*s/100),s)      # a whole face as large as the other emoji
want=names(0x100200,0x1004EE); miss=['%X %s'%(c,n) for c,n in want.items() if c not in D]; extra=['%X'%c for c in D if c not in want]
if miss or extra: print('missing',miss,'extra',extra)
