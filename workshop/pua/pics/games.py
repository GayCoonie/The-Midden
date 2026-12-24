"""games.py - dominoes, dice, hanafuda, kabufuda, playing cards, chessmen and other things for games"""
import math
from kit import *
import csv
ROWS={int(r['codepoint'],16):r['name'] for r in csv.DictReader(open('/home/claude/up/catrinity-characters.csv')) if 'moved out' not in r['name']}
def names(a,b): return {c:ROWS[c] for c in range(a,b+1) if c in ROWS}
D={}; COL={'White':'w','Black':'k','Red':'r','Orange':'o','Yellow':'y','Green':'G','Cyan':'c','Blue':'b','Purple':'v','Brown':'n','Pink':'p','Grey':'e','Dark Blue':'d'}
# ---- dominoes: 100 wide, 50 high
PIP={0:[],1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,1,2,6,7,8],7:[0,1,2,4,6,7,8],8:[0,1,2,3,5,6,7,8],9:list(range(9))}
def pips(n,cx,cy,d,r,turn=False):
    o=[]
    for i in PIP[n]:
        a,b=i%3-1,i//3-1
        if turn: a,b=b,-a
        o.append(f'k c {cx+a*d} {cy+b*d} {r}')
    return ';'.join(o)
def domino(a,b,up):
    if up: return f'wk5 R 27 3 46 94 4;k4 l 29 50 71 50;'+pips(a,50,27,13,4.0,True)+';'+pips(b,50,73,13,4.0,True)
    return f'wk5 R 3 27 94 46 4;k4 l 50 29 50 71;'+pips(a,27,50,13,4.0)+';'+pips(b,73,50,13,4.0)
for c,n in names(0xFC100,0xFC165).items():
    w=n.split()[-1].split('-'); D[c]=domino(int(w[1]),int(w[2]),w[0]=='Vertical')
# ---- dice with 4, 8, 10, 12 and 20 faces: the front face with its number and the edges round it
def ring(n,r,a0=90,cx=50,cy=50): return [(round(cx+r*math.cos(math.radians(a0+360*i/n)),2),round(cy-r*math.sin(math.radians(a0+360*i/n)),2)) for i in range(n)]
P_=lambda q:' '.join(f'{x} {y}' for x,y in q)
def die(kind,n=None):
    t=''
    if kind=='Tetrahedral':
        t='wk5 p 50 10 95 88 5 88'
        if n:
            o=[x for x in(1,2,3,4) if x!=n]; t+=f';k t 50 40 25 {n};k t 28 73 17 {o[0]} 120;k t 72 73 17 {o[1]} -120'
    elif kind=='Octahedral':
        h=ring(6,46); t=f'wk5 p {P_(h)};k3.5 p {P_([h[0],h[2],h[4]])}'
        if n: t+=f';k t 50 52 25 {n}'
    elif kind=='Pentagonal':
        t='wk5 p 50 5 96 42 96 58 50 95 4 58 4 42;k3.5 p 50 5 76 56 50 68 24 56;k3.5 l 24 56 4 42;k3.5 l 76 56 96 42;k3.5 l 50 68 50 95'
        if n is not None: t+=f';k t 50 45 25 {n}'
    elif kind=='Dodecahedral':
        a=ring(10,46); b=ring(5,27); t=f'wk5 p {P_(a)};k3.5 p {P_(b)};'+';'.join(f'k3.5 l {P_([b[i],a[2*i]])}' for i in range(5))
        if n: t+=f';k t 50 51 {24 if n<10 else 21} {n}'
    else:
        h=ring(6,47); b=ring(3,28); t=f'wk5 p {P_(h)};k3.5 p {P_(b)};'+';'.join(f'k3.2 l {P_([h[2*i],b[i]])};k3.2 l {P_([h[2*i+1],b[i]])};k3.2 l {P_([h[2*i-1],b[i]])}' for i in range(3))
        if n: t+=f';k t 50 53 {19 if n<10 else 16} {n}'
    return t
for c,n in names(0xFC170,0xFC1AA).items(): D[c]=die(n.split()[0],int(n.split('-')[-1]) if '-' in n else None)
# ---- cards: 75 wide, 100 high
CARD='wk4 R 13 2 74 96 6'; IN=box(15,4,85,96)
def card(*t,back='w'): return [f'{back}k4 R 13 2 74 96 6',*clip(scene(list(t)),IN),'k4 l 19 2 81 2']
def flower(x,y,r,n=5,f='w',lw=2.2,core='k',kr=.2,a0=90,pr=.42): 
    """round petals about a middle"""
    q=ring(n,r*.56,a0,x,y); return ';'.join(f'{f}k{lw} c {a} {b} {round(r*pr,2)}' for a,b in q)+f';{f} c {x} {y} {round(r*.45,2)};{core} c {x} {y} {round(r*kr,2)}'
def star(n,r1,r2,x=50,y=50,a0=90): return P_([p for a,b in zip(ring(n,r1,a0,x,y),ring(n,r2,a0+180/n,x,y)) for p in(a,b)])
def daisy(x,y,r,n=14,lw=1.8,f='w'): return f'{f}k{lw} p {star(n,r,r*.82,x,y)};'+';'.join(f'k{lw} l {x+r*.35*math.cos(a):.2f} {y+r*.35*math.sin(a):.2f} {x+r*.85*math.cos(a):.2f} {y+r*.85*math.sin(a):.2f}' for a in(2*math.pi*i/n for i in range(n)))+f';k c {x} {y} {r*.22:.2f}'
def ribbon(col,words=False): return f'{col}k3 p 54 14 68 17 50 86 36 83'+(';w1.6 l 55 32 57 42;'*0+';wk1.5 R 0 0 0 0'*0)+(';k2.6 l 57 26 54 38;k2.6 l 52 44 49 56;k2.6 l 48 62 45 74' if words else '')
def leafy(x,y,L,a,f='k'):
    """a pointed leaf from x,y"""
    c,s=math.cos(math.radians(a)),-math.sin(math.radians(a)); w=L*.2; return f'{f} s {x} {y} {x+c*L*.5-s*w:.1f} {y+s*L*.5+c*w:.1f} {x+c*L:.1f} {y+s*L:.1f} {x+c*L*.5+s*w:.1f} {y+s*L*.5-c*w:.1f}'
def pine(xs): 
    o=[]
    for x,h,w in xs:
        o.append(f'k s {x-w} 104 {x-w*.8} {96-h*.45} {x} {96-h} {x+w*.8} {96-h*.45} {x+w} 104'); o+=[f'w1.6 l {x} {y+6} {x-w*.62*min(1,(y-90+h)/h*2+.25):.1f} {y:.1f};w1.6 l {x} {y+6} {x+w*.62*min(1,(y-90+h)/h*2+.25):.1f} {y:.1f}' for y in range(int(96-h)+12,92,9)]; o.append(f'w1.6 l {x} {96-h+8} {x} 100')
    return ';'.join(o)
def branch(p,w=5): return f'k{w} Q {p}'
def spray(x,y,dx,dy,n,r=3.2): 
    """an arching twig with small round leaves"""
    o=[f'k2 q {x} {y} {x+dx*.5} {y+dy*.75} {x+dx} {y+dy}']
    for i in range(1,n+1):
        t=i/n; px=x+dx*t; py=y+dy*(1-(1-t)**2) if False else y+dy*(1.5*t-.5*t*t); o.append(f'k e {px-r*1.1:.1f} {py:.1f} {r} {r*.6} 30;k e {px+r*1.1:.1f} {py+1:.1f} {r} {r*.6} -30')
    return ';'.join(o)
def wist(x,y,n,s=1.0):
    """wisteria: a hanging tail of small leaves that narrows downwards"""
    o=[f'k1.8 l {x} {y} {x} {y+n*6.4}']
    for i in range(n): w=(1-i/n)*8*s+1.6; o.append(f'k e {x-w*.6:.1f} {y+i*6.4+3:.1f} {w*.5:.1f} 2.2 -24;k e {x+w*.6:.1f} {y+i*6.4+3:.1f} {w*.5:.1f} 2.2 24')
    return ';'.join(o)
def iris(x,y,s): return f'vk2 s {x} {y-9*s} {x+5*s} {y-3*s} {x+11*s} {y+1*s} {x+6*s} {y+5*s} {x} {y+2*s} {x-6*s} {y+5*s} {x-11*s} {y+1*s} {x-5*s} {y-3*s}'
def blades(xs): return ';'.join(f'k p {x-2.6} 98 {x+dx} {y} {x+2.6} 98' for x,dx,y in xs)
def leaf3(x,y,s): return ';'.join(f'k p {x} {y} {P_([(round(x+s*a,1),round(y+s*b,1)) for a,b in q])}' for q in([(-10,-7),(-17,0),(-10,4)],[(10,-7),(17,0),(10,4)],[(-5,9),(0,16),(5,9)]))
def peony(x,y,r): return f'rk2.4 p {star(9,r,r*.86,x,y)};wk2 p {star(7,r*.66,r*.55,x,y)};rk2 c {x} {y} {r*.34:.1f}'
def grass(): return 'k s 8 108 12 74 30 62 50 59 70 62 88 74 92 108;'+';'.join(f'w1.5 q {x} 96 {x+(x-50)*.05:.1f} 80 {x+(x-50)*.22+4:.1f} 69' for x in range(22,80,8))
def boo(x,w=7): return f'wk2.6 R {x-w/2} -4 {w} 110;'+';'.join(f'k2.6 l {x-w/2-1} {y} {x+w/2+1} {y}' for y in(18,42,66,88))
def bam(x,y,s,a=0): return ';'.join(leafy(x,y,s,a+t) for t in(-60,-90,-120))
def cloudtop(): return 'r p 13 2 87 2 87 20 74 26 58 20 42 27 28 20 13 26'
PLUM=[branch('30 98 38 70 34 46 44 14',4.5)+';'+branch('38 66 58 52 66 30',3.2),flower(35,38,10,f='r'),flower(62,36,10,f='r'),flower(46,64,11,f='r')]
CHERRY=[branch('80 98 66 70 50 52 30 40',5),flower(34,36,12,f='p',pr=.46),flower(62,28,12,f='p',pr=.46),flower(40,66,12,f='p',pr=.46),flower(70,60,11,f='p',pr=.46)]
H={'Pine-1':[pine([(32,52,16),(66,62,18)])],'Pine-2':[pine([(35,66,18),(68,46,15)])],
 'January Poetry':[pine([(30,58,16),(70,58,17)]),ribbon('r',1)],'Crane And Sun':['r c 72 20 20',pine([(24,26,14),(72,22,16)]),'wk2.6 s 26 60 38 48 56 50 72 60 60 68 44 70;k p 60 54 82 62 64 70;k3 q 32 58 26 44 34 34 40 28;k c 41 26 4.4;k2.6 l 44 27 56 30;r c 41 23 2;k2.4 l 46 70 46 92;k2.4 l 54 70 55 92'],
 'Plum Blossom-1':PLUM,'Plum Blossom-2':[branch('74 98 62 70 66 46 56 12',4.5)+';'+branch('62 68 42 56 34 34',3.2),flower(34,40,10,f='r'),flower(64,40,10,f='r'),flower(52,72,11,f='r')],
 'February Poetry':PLUM+[ribbon('r',1)],'Bush-Warbler':[cloudtop(),branch('20 96 40 78 60 74 86 60',4.5),flower(30,76,9,f='r'),flower(74,82,9,f='r'),'k u 54 52 36 🐦'],
 'Cherry Blossom-1':CHERRY,'Cherry Blossom-2':[branch('20 98 34 70 50 52 74 38',5),flower(66,34,12,f='p',pr=.46),flower(36,30,12,f='p',pr=.46),flower(60,68,12,f='p',pr=.46),flower(30,64,11,f='p',pr=.46)],
 'March Poetry':CHERRY+[ribbon('r',1)],'Camp Curtain':[flower(28,18,10,f='p',pr=.46),flower(52,24,11,f='p',pr=.46),flower(74,16,10,f='p',pr=.46),flower(38,38,10,f='p',pr=.46),flower(66,42,10,f='p',pr=.46),'wk3 p 13 58 50 66 87 56 87 100 13 100;r p 13 66 50 74 87 64 87 74 50 84 13 76;k p 13 82 50 90 87 80 87 88 50 98 13 90'],
 'Wisteria-1':[wist(26,4,10),wist(43,4,13),wist(60,4,9),wist(76,4,12)],'Wisteria-2':[wist(24,4,12),wist(41,4,8),wist(58,4,13),wist(75,4,10)],'April Red':[wist(26,4,10),wist(43,4,13),wist(60,4,9),wist(76,4,12),ribbon('r')],
 'Cuckoo':[wist(24,4,6),wist(42,4,7),wist(60,4,5),wist(77,4,8),'r a 0 0 0 0 1'*0+'rk2 c 34 78 14','k u 58 62 40 🕊'],
 'Iris-1':[blades([(24,-4,40),(34,-2,30),(46,0,44),(56,2,34),(66,5,46),(76,6,38)]),iris(36,28,1.3),iris(64,38,1.2)],'Iris-2':[blades([(26,-6,46),(38,-4,36),(48,0,30),(58,3,46),(70,6,34)]),iris(52,26,1.4),iris(32,44,1.1)],
 'May Red':[blades([(24,-4,40),(34,-2,30),(66,5,46),(76,6,38)]),iris(32,30,1.2),iris(70,40,1.2),ribbon('r')],'Water Iris':[cloudtop(),blades([(28,-4,48),(40,-2,36),(62,2,40),(74,5,50)]),iris(40,36,1.3),iris(68,44,1.1),'yk2.6 p 13 70 48 78 48 86 13 78;yk2.6 p 40 86 87 76 87 84 40 95'],
 'Peony-1':[leaf3(34,52,1.3),leaf3(66,84,1.2),peony(60,62,19),peony(40,24,14),leaf3(66,30,1)],'Peony-2':[leaf3(64,50,1.3),leaf3(32,84,1.2),peony(40,66,19),peony(62,26,14),leaf3(34,28,1)],'June Blue':[leaf3(34,40,1.2),peony(34,24,14),peony(66,72,16),leaf3(36,80,1.2),ribbon('b')],
 'Butterfly':[cloudtop(),peony(48,74,20),leaf3(76,80,1.1),leaf3(22,68,1.1),'k u 42 36 26 🦋','k u 70 46 16 🦋'],
 'Bush Clover-1':[spray(26,4,18,88,9),spray(48,4,14,70,7),spray(68,4,8,88,9),'r c 30 58 3;r c 58 40 3'*0],'Bush Clover-2':[spray(30,4,-8,80,8),spray(46,4,6,90,9),spray(64,4,12,66,7),spray(80,4,-4,40,4)],
 'July Red':[spray(26,4,18,88,9),spray(68,4,8,88,9),ribbon('r')],'Boar':[cloudtop(),spray(24,24,4,40,4),spray(76,24,-2,34,4),'k u 50 72 40 🐖;w p 25 74 30 69 32 76'],
 'Susuki Grass-1':[grass()],'Susuki Grass-2':[grass(),'k2 q 26 70 24 50 16 40;k2 q 72 68 74 48 82 38'],'Geese':[grass()]+[f'k3 q {x-10} {y-4} {x-4} {y-7} {x} {y} {x+4} {y-7} {x+10} {y-4}' for x,y in((36,28),(58,20),(68,42))],'Full Moon':['r R 13 2 74 96;w c 50 32 21;k2 c 50 32 21',grass()],
 'Chrysanthemum-1':[leaf3(30,58,1.2),leaf3(66,72,1.4),daisy(60,30,17),daisy(38,72,15)],'Chrysanthemum-2':[leaf3(70,56,1.2),leaf3(32,74,1.4),daisy(38,30,17),daisy(62,74,15)],'September Blue':[leaf3(34,54,1.2),daisy(32,28,13),daisy(68,76,13),leaf3(38,84,1.1),ribbon('b')],
 'Sake Cup':[cloudtop(),daisy(34,44,14),leaf3(66,46,1.1),leaf3(24,74,1),'rk3 d M34 66 H78 C76 82 66 86 60 87 V92 H66 H46 H52 V87 C46 86 36 82 34 66 Z;k t 56 74 9 K'.replace(';k t 56 74 9 K','')],
 'Maple Leaves-1':['r u 32 26 34 🍁','k u 66 48 34 🍁','k u 34 74 34 🍁 20'],'Maple Leaves-2':['k u 66 24 34 🍁 -10','k u 34 48 34 🍁','k u 64 76 34 🍁 20'],'October Blue':['k u 32 30 30 🍁','k u 68 66 30 🍁 -20','k u 34 82 26 🍁',ribbon('b')],'Deer':['k u 30 18 24 🍁','k u 70 22 26 🍁 20','k u 50 65 58 🦌'],
 'November Lightning':['r R 13 2 74 96','k s 13 104 13 40 26 30 32 50 48 44 58 60 60 84 74 90 80 104','wk2.4 p 70 6 46 36 58 38 40 66 74 32 62 30 80 6'],'November Blue Lightning':['b R 13 2 74 96','k s 13 104 13 40 26 30 32 50 48 44 58 60 60 84 74 90 80 104','wk2.4 p 70 6 46 36 58 38 40 66 74 32 62 30 80 6'],
 'November Red':['k4 q 13 10 24 40 22 98;k4 q 30 2 36 40 32 98;k4 q 70 2 66 40 74 98;k4 q 86 8 78 40 86 98',ribbon('r')],'Swallow':['k4 q 13 10 24 40 22 98;k3.4 q 32 2 36 30 32 56;k4 q 70 2 74 30 68 60;k4 q 86 8 78 40 86 98','k s 30 70 46 62 56 66 72 50 66 68 78 82 60 76 46 76;k p 30 70 22 69 30 66'],
 'Michikaze':['k4 q 13 10 20 30 18 60;k4 q 86 8 80 40 86 98','m brolly 50 28 52;rk2.4 s 36 46 50 40 62 46 68 80 32 80;k c 49 40 7;k3 l 50 20 50 62;k3 l 40 80 38 92;k3 l 58 80 60 92','k u 26 88 14 🐸'],
 'Paulownia-1':['m kiri 50 56 84'],'Paulownia-2':['m kiri 50 56 84 0 f','k c 24 14 2'*0],'Paulownia-3':['y R 13 80 74 18;k2.6 l 13 80 87 80','m kiri 50 44 76'],'Phoenix':['m kiri 34 78 54','k u 54 40 60 🦚'],
 'Bamboo-1':[boo(30,9),boo(62,7),bam(46,30,24,20),bam(78,48,22,0),bam(48,68,22,10)],'Bamboo-2':[boo(66,9),boo(28,6),bam(46,24,24,-10),bam(44,60,24,0),bam(80,70,20,0)],'Thirteenth Month Red':[boo(26,9),bam(40,36,22,0),bam(72,70,22,0),ribbon('r')],'Tiger':[cloudtop(),boo(76,8),bam(64,32,20,-10),'k u 46 68 44 🐅'],
 'Lotus-1':['m lotus 48 40 56','c R 13 70 74 28;k2.6 q 13 72 32 68 50 72 68 68 87 72'],'Lotus-2':['m lotus 34 44 42;m lotus 66 32 42','c R 13 70 74 28;k2.6 q 13 72 32 68 50 72 68 68 87 72'],'Fourteenth Month Red':['m lotus 32 34 40','c R 13 74 74 24;k2.6 q 13 76 32 72 50 76 68 72 87 76',ribbon('r')],'Fourteenth Month Blue':['m lotus 32 34 40','c R 13 74 74 24;k2.6 q 13 76 32 72 50 76 68 72 87 76',ribbon('b')],
 'Dragon':['m lotus 26 76 34;k2.6 q 13 90 32 86 50 90 68 86 87 90','k u 54 42 66 🐉'],'Thirteenth Month Poetry':[boo(26,9),bam(40,36,22,0),bam(72,70,22,0),ribbon('r',1)],'Sparrows':[boo(74,8),bam(60,26,20,-10),'k u 36 40 28 🐦','k u 48 74 28 🐦 0 f'],
 'Joker-1':'o','Joker-2':'b','Joker-3':'G','Joker-4':'r'}
PART['brolly']='kk3 d M4 56 C8 22 34 8 50 8 C66 8 92 22 96 56 C88 48 80 48 73 56 C66 48 58 48 50 56 C42 48 34 48 27 56 C20 48 12 48 4 56 Z;w2.6 q 50 10 34 28 27 52;w2.6 q 50 10 66 28 73 52'
PART['kiri']='k s 50 62 30 56 12 66 6 84 24 80 34 92 44 80;k s 50 62 70 56 88 66 94 84 76 80 66 92 56 80;k s 50 60 38 74 42 90 50 98 58 90 62 74;w2 l 50 66 50 92;w2 l 40 68 18 78;w2 l 60 68 82 78;k2.6 l 50 60 50 12;k2.6 l 38 62 28 26;k2.6 l 62 62 72 26;'+';'.join(f'vk2 c {x} {y} 5' for x,y in((50,10),(43,22),(57,22),(43,36),(57,36),(28,24),(22,36),(36,36),(72,24),(64,36),(78,36)))
PART['lotus']='k3 q 50 58 50 80 46 100;pk2.6 s 50 8 38 28 40 56 50 64 60 56 62 28;pk2.6 s 24 20 22 42 34 58 48 64 42 40;pk2.6 s 76 20 78 42 66 58 52 64 58 40;pk2.6 s 4 40 14 58 30 66 48 64 34 48;pk2.6 s 96 40 86 58 70 66 52 64 66 48'
PART['jester']='{F}k4 d M30 62 C10 60 14 34 6 28 C22 14 34 22 38 34 C40 16 44 8 50 6 C56 8 60 16 62 34 C66 22 78 14 94 28 C86 34 90 60 70 62 Z;{F}k4 R 26 62 48 12 3;kk1 c 6 32 5;k c 94 32 5;k c 50 6 5'.replace('{F}','w')
for c,n in names(0xFC1B0,0xFC1EF).items():
    ks=[k for k in H if all(w in n for w in k.split())]; assert ks,n; k=max(ks,key=len); v=H[k]
    if k.startswith('Joker'): D[c]=card(f'{v}k3 c 50 54 26','m jester 50 50 30','k t 50 14 13 JOKER'.replace('k t 50 14 13 JOKER',flower(30,16,7)+';'+flower(50,12,7)+';'+flower(70,16,7)))
    else: D[c]=card(*v)
# ---- kabufuda: as many sticks as the number
def sticks(n):
    k=n//2; o=[]; t={1:[30],2:[16,46],3:[10,33,56],4:[8,26,44,62]}[k]; h={1:52,2:38,3:28,4:26}[k]; w={1:9,2:8,3:7,4:6.4}[k]
    if n%2: o.append(f'k{w} B 50 {t[0]-2} 50 92')
    for y in t: o.append(f'k{w} B 44 {y} 78 {y+h};k{w} B 56 {y} 22 {y+h}') if k<3 else o.append(f'k{w} B 50 {y} 78 {y+h};k{w} B 50 {y} 22 {y+h}')
    return o
for i,c in enumerate(range(0xFC1F2,0xFC1FA)): D[c]=card(*sticks(i+2))
D[0xFC1F0]=card('w s 28 50 32 30 50 20 68 30 72 50;k3 s 28 50 32 30 50 20 68 30 72 50;k p 30 52 70 52 66 84 34 84;w3 l 34 60 66 60;k3.4 l 50 20 50 10;k3.4 l 36 28 28 18;k3.4 l 64 28 72 18',back='r'); D[0xFC1F1]=card('k s 34 32 60 28 68 44 62 72 40 76 30 56;w3 q 40 40 50 38 58 42;rk2.4 p 60 74 74 10 80 14 68 78;k3 l 26 88 60 88')
D[0xFC1FA]=card('k c 50 30 10;k p 28 26 50 12 72 26;kk2 s 28 76 34 46 50 40 66 46 72 76;w3 l 50 46 50 74;w3 l 38 58 62 58;k R 15 78 70 5;k R 18 8 10 12;k R 72 86 10 10'); D[0xFC1FE]='k R 13 2 74 96 6'; D[0xFC1FF]=CARD
# ---- suits: size 100
PART.update({'Acorns':'k d M24 53 C36 57 64 57 76 53 C77 71 67 82 54 87 L50 97 L46 87 C33 82 23 71 24 53 Z;w4.6 q 35 63 37 71 43 78;wk5 d M17 47 C17 25 34 14 50 14 C66 14 83 25 83 47 C70 52 30 52 17 47 Z;k3.4 l 37 21 61 46;k3.4 l 63 21 39 46;k6.4 q 50 14 52 8 58 3','Leaves':'Gk5 d M50 4 C70 24 92 40 90 60 C88 74 66 76 54 66 L58 96 H42 L46 66 C34 76 12 74 10 60 C8 40 30 24 50 4 Z;k3.4 l 50 24 50 66',
 'Red':'rk5 d M50 94 C14 62 4 46 4 30 C4 4 40 2 50 26 C60 2 96 4 96 30 C96 46 86 62 50 94 Z','Bells':'yk5 c 50 48 40;kk1 R 8 42 84 12;k c 50 72 6;k4 l 50 72 50 88;k5 l 50 8 50 2','Shields':'wk5 d M10 6 H90 V46 C90 72 68 88 50 96 C32 88 10 72 10 46 Z;k d M50 6 H90 V46 C90 72 68 88 50 96 Z;k p 28 24 34 24 34 36 44 36 44 42 34 42 34 60 28 60 28 42 18 42 18 36 28 36'.replace('k p 28 24','k p 28 24'),
 'Roses':';'.join(f'yk4 c {x} {y} 21' for x,y in ring(6,29))+';yk4 c 50 50 17;k c 50 50 7','Swords':'wk4 p 50 98 42 80 42 34 58 34 58 80;k3 l 50 44 50 84;k R 22 26 56 9 3;k R 45 8 10 20;k c 50 7 6.4','Cups':'pk5 d M22 12 H78 C78 42 68 56 56 60 V78 H70 V90 H30 V78 H44 V60 C32 56 22 42 22 12 Z;k5 q 22 18 6 18 8 38 28 46;k5 q 78 18 94 18 92 38 72 46;k4 l 28 28 72 28',
 'Coins':'yk5 c 50 50 45;k3.6 c 50 50 33;k5 l 50 28 50 72;k5 l 28 50 72 50','Batons':'nk5 s 60 4 86 6 88 26 74 46 36 92 24 96 16 88 20 76 52 34 52 14;k c 72 18 4;k c 64 36 3.4;k c 48 56 3','Wands':'nk5 p 76 6 88 14 28 94 16 86;kk1 p 76 6 88 14 82 22 70 14;k p 34 86 28 94 16 86 22 78;k4 q 56 30 44 26 42 16','Pentacles':'yk5 c 50 50 45;k4 p '+P_([ring(5,40)[i*2%5] for i in range(5)]),
 'Spades':'{S} d M50 4 C64 26 94 42 92 62 C90 78 66 80 55 68 L62 96 H38 L45 68 C34 80 10 78 8 62 C6 42 36 26 50 4 Z','Diamonds':'{S} p 50 2 88 50 50 98 12 50','Clubs':'{S} d M42 58 C28 78 2 66 4 48 C6 32 22 28 34 34 C22 18 34 2 50 2 C66 2 78 18 66 34 C78 28 94 32 96 48 C98 66 72 78 58 58 L64 96 H36 Z','Hearts':'{S} d M50 94 C14 62 4 46 4 30 C4 4 40 2 50 26 C60 2 96 4 96 30 C96 46 86 62 50 94 Z'})
SUIT={k:v for k,v in PART.items() if '{S}' in str(v)}
for k,v in SUIT.items():
    for cn,q in COL.items(): PART[cn+k]=v.replace('{S}',q+'k5')
    del PART[k]
RANK={'Ace':'A','Deuce':'2','One':'1','Two':'2','Three':'3','Four':'4','Five':'5','Six':'6','Seven':'7','Eight':'8','Nine':'9','Ten':'10','Under Knave':'U','Over Knave':'O','King':'K','Jack':'J','Knight':'C','Queen':'Q'}
def pcard(r,suit,court): return [CARD,f'k t 50 24 {28 if len(r)<2 else 25} {r}']+(['k3.4 l 20 9 32 9;k3.4 l 20 9 20 21;k3.4 l 80 9 68 9;k3.4 l 80 9 80 21;k3.4 l 20 91 20 79;k3.4 l 20 91 32 91;k3.4 l 80 91 80 79;k3.4 l 80 91 68 91'] if court else [])+[f'm {suit} 50 66 46']
for c,n in names(0xFC202,0xFC2D5).items():
    w=n.replace('Playing Card ',''); q=None
    for cn in('Green','Blue','Yellow','Red'):
        if w.startswith(cn+' '): q=cn; w=w[len(cn)+1:]
    r,s=w.split(' Of '); D[c]=pcard(RANK[r],(q or '')+s,r in('Under Knave','Over Knave','King','Jack','Knight','Queen','Deuce') )
D[0xFC200]=[CARD,'m jester 50 60 54','k p '+star(5,11,5,50,18)]; D[0xFC201]=[CARD,'k t 50 16 16 XXIII','k u 50 62 56 🐿']
