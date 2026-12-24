"""chess.py - chessmen: a white, a black, a red and a blue one from the same drawing. {F} body, {L} lines on it, {I} marks on it"""
import math
from kit import *
from games import names,ring,star,P_,COL
D={}
FOOT='{F}6 p 27 83 73 83 82 96 18 96'
def knobs(*a,r=41,s=5): return ';'.join(f'k c {50+r*math.cos(math.radians(t)):.1f} {45-r*math.sin(math.radians(t)):.1f} {s}' for t in a)
DISC='{F}6 c 50 45 30;'+FOOT
WHEEL=lambda x,y,r:f'wk{r*.36:.1f} c {x} {y} {r};k{r*.24:.1f} l {x-r} {y} {x+r} {y};k{r*.24:.1f} l {x} {y-r} {x} {y+r};k c {x} {y} {r*.3:.1f}'
PAWN='{F}6 d M36 83 C46 70 44 54 40 48 H60 C56 54 54 70 64 83 Z;{F}6 c 50 32 16;'+FOOT
TOWER='{F}6 p 30 83 34 40 26 34 26 12 38 12 38 20 44 20 44 12 56 12 56 20 62 20 62 12 74 12 74 34 66 40 70 83;'+FOOT
BISHOP='{F}6 d M36 83 C20 64 26 40 50 18 C74 40 80 64 64 83 Z;{F}5 c 50 12 6;'+FOOT
HEAD=lambda pts,*x:'{F}6 s '+pts+';'+';'.join(x)+';'+FOOT
PC={'Mandarin':'{F}6 p '+P_(ring(8,32,22.5,50,45))+';'+';'.join(f'{{L}}4 l 50 45 {x} {y}' for x,y in ring(8,28,22.5,50,45))+';'+FOOT,
 'Cannon':'{F}6 p 10 24 18 14 84 44 88 60 74 66 66 60 6 34;{F}6 c 88 62 6;{L}4 l 24 24 20 36;k6 l 56 74 96 88;'+WHEEL(46,68,22),
 'Chinese Pawn':'{F}6 p 40 54 60 54 68 83 32 83;{F}6 p 50 8 80 52 20 52;'+FOOT,
 'Vizier':DISC+';{L}5 l 50 28 50 62;{L}5 l 33 45 67 45;'+knobs(0,90,180)+';{I} c 50 90 3.6',
 'Giraffe':'k5 l 54 18 52 6;k c 52 5 4.4;k5 l 64 18 66 6;k c 66 5 4.4;'+HEAD('38 84 46 50 40 40 22 44 14 36 26 26 48 14 66 14 80 12 72 24 74 50 80 84','{I} e 60 40 6 4 30;{I} e 58 58 6 4.4 -20;{I} e 70 68 5 6;{I} e 53 74 6 4 10;{I} c 46 25 3'),
 'Picket':'k5 q 52 20 60 6 80 6 88 20;k4 q 56 20 66 14 76 14 82 24;{F}6 p 42 44 58 44 66 83 34 83;{F}6 s 50 18 76 26 74 38 62 46 38 46 26 38 24 26;'+FOOT,
 'Camel':HEAD('36 84 48 62 44 52 28 54 14 50 10 40 22 30 44 20 58 20 66 8 72 18 82 36 86 60 80 84','{I} c 42 31 3.4;{L}4 l 13 44 28 43;{L}3.4 q 70 34 74 48 72 64'),
 'War Engine':'{F}6 p 28 6 72 6 80 68 20 68;{L}4 l 26 20 74 20;'+WHEEL(26,80,15)+';'+WHEEL(74,80,15),
 'Prince':'k6 l 50 2 50 18;k5 l 42 8 58 8;{F}6 p '+star(8,34,25,50,48)+';{L}4 c 50 48 14;'+FOOT,
 'Adventitious King':'k6 l 50 2 50 26;k5.4 l 40 11 60 11;{F}6 d M50 34 C54 14 96 16 94 42 C92 58 80 68 78 88 H22 C20 68 8 58 6 42 C4 16 46 14 50 34 Z;{L}5 l 24 74 76 74;{L}5 l 50 40 50 66',
 'Gold General':DISC+';'+knobs(0,45,90,135,180)+';{I} c 50 90 3.6;yk4 c 50 45 15','Silver General':DISC+';'+knobs(45,90,135)+';{I} c 30 90 3.4;{I} c 70 90 3.4;{I} d M57 28 A18 18 0 1 0 57 62 A21 21 0 0 1 57 28 Z',
 'Lance':'{F}6 p 50 4 76 83 24 83;{L}4 l 50 30 50 70;'+FOOT,'Dragon King':TOWER+';{I} p '+star(4,17,6,50,58,45),'Dragon Horse':BISHOP+';{I} p '+star(4,20,7,50,56,90),
 'Promoted Silver General':DISC+';'+knobs(0,45,90,135,180)+';{I} c 50 90 3.6;{I} d M57 28 A18 18 0 1 0 57 62 A21 21 0 0 1 57 28 Z',
 'Berolina Pawn':'{F}6 d M36 83 C46 70 44 58 40 50 H60 C56 58 54 70 64 83 Z;{F}6 c 34 30 14;{F}6 c 66 30 14;'+FOOT,
 'Sergeant':'{F}6 d M26 70 C24 40 28 26 38 24 C44 22 46 28 50 28 C54 28 56 22 62 24 C72 26 76 40 74 70 Z;{F}6 e 50 74 46 12;{F}6 d M26 66 C38 74 62 74 74 66 L72 48 C60 54 40 54 28 48 Z;{I} p '+star(5,10,4.4,50,60),
 'Man':DISC+';'+';'.join(f'{{L}}4 l {50-18*c:.1f} {45-18*s:.1f} {50+18*c:.1f} {45+18*s:.1f}' for c,s in((1,0),(0,1),(.7,.7),(.7,-.7))),
 'Champion':'{F}6 d M32 20 C38 4 62 4 68 20 Z;{F}6 d M20 60 C16 34 30 18 50 18 C70 18 84 34 80 60 L76 92 L56 96 V66 H44 V96 L24 92 Z;{I} d M28 54 C34 48 46 50 48 58 L46 62 H34 Z;{I} d M72 54 C66 48 54 50 52 58 L54 62 H66 Z',
 'Vao':'{F}6 p 34 83 46 52 66 52 70 83;{F}6 p 12 22 28 6 78 46 82 60 68 68 56 62;{F}5.4 c 82 64 6;{L}4 l 20 30 36 14;'+FOOT,
 'Windmill':'{F}6 p 38 40 62 40 70 83 30 83;'+FOOT+';'+';'.join('{F}4.6 p '+' '.join(f'{50+x*c-y*s:.1f} {38+x*s+y*c:.1f}' for x,y in((-1,-6),(7,-9),(7,-38),(-8,-38),(-8,-9)))+f';{{L}}3 l {50+0*c+37*s:.1f} {38+0*s-37*c:.1f} {50+7*s:.1f} {38-7*c:.1f}' for c,s in((.7071,.7071),(-.7071,.7071),(-.7071,-.7071),(.7071,-.7071)))+';k c 50 38 5',
 'Crooked Bishop':BISHOP+';{L}5 l 50 32 42 42 58 52 42 62 58 72','Crooked Rook':TOWER+';{L}5 l 58 34 42 44 58 54 42 64 58 74',
 'Lion':'{F}6 p '+' '.join(f'{54+r*math.cos(t):.1f} {42+r*math.sin(t):.1f}' for i in range(22) for t in[2*math.pi*i/22] for r in[38 if i%2 else 31])+';{F}5 s 48 16 60 40 56 62 36 72 18 66 16 58 10 50 24 40 32 22;{I} c 34 40 3.4;{I} p 8 46 20 46 15 54;{L}4 q 18 60 28 62 38 56;'+FOOT,
 'Rhinoceros':'{F}5 d M8 58 C2 44 2 26 8 10 C14 26 22 36 34 44 Z;{F}5 d M34 44 C32 36 34 28 38 22 C42 30 48 34 56 38 Z;'+HEAD('46 84 44 74 26 78 10 72 6 60 16 50 34 44 54 36 62 30 70 16 78 30 88 46 92 66 88 84','{I} c 50 50 3.4;{I} c 16 62 2.6;{L}4 q 76 42 80 58 78 74;{L}3.4 q 12 71 24 70 34 66'),
 'Ox':HEAD('40 84 44 70 26 76 14 70 14 58 30 42 44 28 62 22 80 36 88 60 84 84','{I} c 44 44 3.4;{I} c 21 64 2.8;{L}4 q 72 46 76 58 74 74')+';{F}5 s 70 24 90 22 80 36 68 36;{F}5 s 62 28 42 28 26 16 24 2 36 12 60 16',
 'Bird Of Prey':HEAD('32 84 42 60 38 48 22 42 12 52 6 40 16 24 32 16 50 8 72 22 84 50 86 84','{L}4 l 32 18 28 42;{I} c 46 27 4;{L}4 q 58 42 62 58 58 74;{L}4 q 70 40 74 58 72 74'),
 'Bird':'{F}5.4 p 34 26 4 38 36 44;'+HEAD('34 84 42 60 32 46 32 26 48 12 66 18 74 34 66 54 76 84','{I} c 50 29 4'),
 'Bodyguard':'{F}6 c 50 15 11;{F}6 p 24 28 76 28 66 83 34 83;{L}5 l 32 42 68 42;'+FOOT,
 'Elephant':'{F}6 d M44 84 C48 74 46 66 40 62 C36 70 34 80 26 86 C18 92 4 90 4 80 C4 76 10 74 13 78 C20 78 18 66 20 54 C20 30 34 12 56 12 C80 12 94 34 90 60 L84 84 Z;{F}5 d M52 24 C66 14 88 22 86 42 C84 58 70 64 60 58 C52 52 48 36 52 24 Z;{I} c 37 38 3.6;{F}4 d M36 56 C28 60 18 58 12 50 C14 62 26 70 36 66 Z;'+FOOT,
 'Joker':'{F}6 d M28 83 C16 62 22 48 6 40 C14 18 36 22 40 40 C40 24 44 14 50 10 C56 14 60 24 60 40 C64 22 86 18 94 40 C78 48 84 62 72 83 Z;k c 6 44 6;k c 94 44 6;k c 50 8 6;{L}4 q 32 72 50 66 68 72;'+FOOT,
 'Wizard':'{F}6 d M56 6 A38 38 0 1 0 88 62 A32 32 0 1 1 56 6 Z;'+FOOT+';{I} p '+star(5,0.1,0.05,50,50),
 'Zero':'{F}6 d M50 6 C78 6 82 32 82 46 C82 66 74 83 50 83 C26 83 18 66 18 46 C18 32 22 6 50 6 Z M50 24 C40 24 37 34 37 45 C37 56 40 65 50 65 C60 65 63 56 63 45 C63 34 60 24 50 24 Z;'+FOOT,
 'Florette':';'.join(f'{{F}}5 c {x:.1f} {y:.1f} 16' for x,y in ring(6,29,90))+';wk5 c 50 50 13',
 'Boat':'k5 l 50 4 50 66;{F}6 p 46 10 46 58 12 58;{F}6 p 54 16 54 58 86 58;{F}6 d M8 68 H92 C88 86 74 94 50 94 C26 94 12 86 8 68 Z',
 'Pawn':PAWN,'Rook':TOWER,'Bishop':BISHOP+';{L}5 l 50 42 50 66;{L}5 l 40 53 60 53','General':DISC+';'+knobs(45,90,135,225,315)+';{L}4.6 l 38 33 62 57;{L}4.6 l 62 33 38 57'}
OWN={'King':'♔♚','Queen':'♕♛','Knight':'♘♞'}
def piece(n,kind):
    """kind W white, B black, N white on a black ground, r red, b blue"""
    if n in OWN:
        a,b=OWN[n]
        return {'W':f'w h 50 50 98 {a};k u 50 50 98 {a}','B':f'k u 50 50 98 {b}','N':f'w h 50 50 98 {b};k c 0 0 0'}.get(kind) or f'{kind} h 50 50 98 {a};k u 50 50 98 {a}'
    F,L,I={'W':('wk','k','k'),'B':('kk','w','w'),'N':('ww','k','k')}.get(kind) or (kind+'k','k','k'); t=PC[n].replace('{F}',F).replace('{L}',L).replace('{I}',I)
    if kind=='B': t=t.replace('kk','k-').replace('k-','kk'); t=t.replace(FOOT.replace('{F}',F),'w9 l 24 83 76 83;'+FOOT.replace('{F}',F)) if n not in('Lance',) or 1 else t
    if kind=='N': t=t.replace('wk','ww').replace('yk4 c','k c')
    return t
for n in list(PC)+list(OWN):
    for k in 'WBNrb': PART[k+n.replace(' ','')]=piece(n,k)
SPEED='k6 l 80 20 99 20;k6 l 82 34 97 34;k6 l 82 48 99 48;k6 l 82 62 95 62'
SH='d M24 34 H76 V64 C76 82 62 92 50 98 C38 92 24 82 24 64 Z'
for c,n in names(0xFC2E2,0xFC3AF).items():
    w=n.split(); k={'White':'W','Black':'B','Red':'r','Blue':'b','Neutral':'x'}[w[0]]; p=' '.join(w[2:]); q=lambda s:s.replace(' ','')
    if k=='x': D[c]=[*clip(scene('m WFlorette 50 50 100'),box(50,-9,120,120)),*clip(scene('m BFlorette 50 50 100'),box(-9,-9,50,120)),'k3 l 50 4 50 96']; continue
    if p.startswith('Pawn Of'):
        s=q(p[8:].replace('Knights','Knight').rstrip('s')); s={'Knight':'Knight'}.get(s,s)
        D[c]=('{F}6 c 50 20 15;{F}6 d M36 38 H64 C72 38 76 60 82 96 H18 C24 60 28 38 36 38 Z;'.replace('{F}','wk' if k=='W' else 'kk'))+(f'wk5 {SH};m B{s} 50 62 40' if k=='W' else f'w3.4 {SH};m N{s} 50 62 40')
    elif p.startswith('Promoted') and p!='Promoted Silver General':
        s={'Horse':'Knight','Lance':'Lance','Pawn':'Pawn'}[w[-1]]; D[c]=PC['Man'].split(';{L}4 l')[0].replace('{F}','wk' if k=='W' else 'kk')+(';w3 l 24 80 76 80' if k=='B' else '')+';'+knobs(0,45,90,135,180)+(';k c 50 90 3.6' if k=='W' else ';w c 50 90 3.6')+f';m {"B" if k=="W" else "N"}{s} 50 45 42'
    elif ' and ' in p.lower():
        a,b=re.split(' [aA]nd ',p); a={'Man':'Man'}.get(a,a); D[c]=f'm {k}{q(a)} 50 43 84;'+(f'w h 58 73 48 ♞;' if 0 else '')+f'm H{q(b)} 60 72 52;m {"B" if k=="W" else "W"}{q(b)} 60 72 50'
    elif p in('Knightrider','Camelrider','War Engine Rider'): D[c]=f'm {k}{ {"K":"Knight","C":"Camel","W":"WarEngine"}[p[0]]} 41 50 90;'+SPEED
    elif p.startswith('Zebra'):
        z=('m WKnight 50 50 100;' if k=='W' else 'm BKnight 50 50 100;')+';'.join(f'{"k" if k=="W" else "w"}4 q {a}' for a in('60 22 50 30 47 40','70 32 57 40 52 52','75 46 62 52 54 62','77 60 66 64 55 72')); PART['Z']=0; PART[k+'Zebra']=z; D[c]=z if p=='Zebra' else f'm {k}Zebra 41 50 90;'+SPEED
    else: D[c]=f'm {k}{q(p)} 50 50 100'
# a halo behind a small man that stands in front
def halo(n):
    def f():
        it=scene(PART['B'+n]); kit=__import__('kit'); g=[]
        for q in it:
            if q.col=='w': continue
            if q.k in 'FD': g.append(poly(q.pts))
            elif q.k=='L': g.append(Pen(q.pts[0],[q.w/2]*len(q.pts[0]),q.closed).geom())
            else: ps,sol=kit.HOOK['U'](q); g+=[p.geom() for p in ps]+([sol] if sol is not None else [])
        g=unary_union(g).buffer(9 if n!='x' else 0); return [shape(unary_union([Polygon(z.exterior) for z in (g.geoms if hasattr(g,'geoms') else [g])]),'w')]
    return f
for n in('Knight','Camel','Elephant','Bishop'): PART['H'+n]=halo(n)
