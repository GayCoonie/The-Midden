"""gamesigns.py - mahjong tiles and sticks, chips, gems, pieces, flags, balls and other game signs in every colour"""
from kit import *
from games import names,ring,star,P_,COL
D={}; COLS=['White','Black','Red','Orange','Yellow','Green','Cyan','Blue','Purple','Brown','Pink','Grey']
CARD4=lambda f:f'{f}k5 R 22 6 56 88 5'
TILE=lambda f='w':f'{f}k4 R 12.5 .5 75 99 5;k3.4 l 16 91 84 91'
RT='r R 14.5 2.5 71 86;'
RW='w R 27 5 46 81 4;'
BIRD='k u 50 46 40 '
FIVEB=';'.join(f'wk2.6 R {x-3} {y-12} 6 24 3;k2.6 l {x-3} {y} {x+3} {y}' for x,y in((38,28),(62,28),(50,46),(38,64),(62,64)))
FIVEC=';'.join(f'wk3.4 c {x} {y} 8;k c {x} {y} 2.6' for x,y in((38,20),(62,20),(50,46),(38,72),(62,72)))
DD={'Empty Mahjong Tile':TILE(),'Mahjong Tile Dora Five of Characters':TILE()+';'+RT+RW+'k u 50 27 38 五;k u 50 66 38 万','Mahjong Tile Dora Five of Bamboo':TILE()+';'+RT+RW+FIVEB,'Mahjong Tile Dora Five of Circles':TILE()+';'+RT+RW+FIVEC,
 'Mahjong Tile Cat':TILE()+';k u 50 46 58 🐈','Mahjong Tile Mouse':TILE()+';k u 50 46 52 🐁','Mahjong Tile Rooster':TILE()+';k u 50 46 58 🐓',
 'Mahjong Tile Centipede':TILE()+';k6 q 58 14 40 22 40 34 56 42 60 54 48 62 42 76;'+';'.join(f'k2 l {x-9} {y+a} {x+9} {y-a}' for x,y,a in((50,18,4),(41,28,0),(47,38,-4),(59,48,0),(54,58,4),(45,68,2)))+';k c 60 13 5;k2 q 62 11 66 8 66 5;k2 q 60 10 62 6 60 4',
 'Mahjong Suit Characters':'k u 50 50 96 萬','Mahjong Suit Bamboo':'wk6 d M38 6 H62 C64 20 58 26 58 34 H42 C42 26 36 20 38 6 Z;wk6 d M42 36 H58 V64 H42 Z;wk6 d M38 94 H62 C64 80 58 74 58 66 H42 C42 74 36 80 38 94 Z;k6 l 32 35 68 35;k6 l 32 65 68 65;k4 l 50 12 50 28;k4 l 50 72 50 88','Mahjong Suit Circles':'wk6 c 50 50 43;'+';'.join(f'k4.6 l 50 50 {x} {y}' for x,y in ring(6,42))+';wk5 c 50 50 13;k c 50 50 4.4'}
ST='wk4 R 42 1 16 98 7'; q5=((46,42),(54,42),(50,50),(46,58),(54,58))
DD|={'Mahjong Counting Stick 1 Dot':ST+';rk3 c 50 50 5.4','Mahjong Counting Stick 5 Dots':ST+';'+';'.join(f'k c {x} {y} 2.5' for x,y in((46,40),(54,40),(50,50),(46,60),(54,60))),'Mahjong Counting Stick 5 Dots Straight':ST+';'+';'.join(f'k c 50 {y} 3' for y in(30,40,50,60,70)),
 'Mahjong Counting Stick 8 Dots':ST+';'+';'.join(f'k c {x} {y} 2.4' for x in(46,54) for y in(35,45,55,65)),'Mahjong Counting Stick 9 Dots':ST+';'+';'.join(f'{"k" if i%2==0 else "wk2"} c 50 {10+i*10} {3.2 if i%2==0 else 3}' for i in range(9)),
 'Yellow And Red Card':['yk5 p 8 26 44 6 74 58 38 78','w9 p 48 14 88 28 66 90 26 76','rk5 p 48 14 88 28 66 90 26 76'],
 'Billards':'k7 l 4 96 62 6;k9 l 4 96 30 56;rk4 c 46 72 15;bk4 c 78 74 15;Gk4 c 62 46 15;w c 57 41 3;w c 41 67 3;w c 73 69 3'}
def flask(c):
    liq={'':None}.get(c,c); g=[ 'wk5 c 62 60 32','wk5 p 26 20 40 6 56 24 40 38','n p 20 12 34 0 44 10 30 24;k5 p 20 12 34 0 44 10 30 24']
    o=['wk5 d M30 24 L44 12 L60 27 C82 24 96 42 94 62 C92 82 76 94 60 92 C40 90 28 74 32 54 C33 48 36 44 42 40 Z']
    if liq: o+=[*clip(scene(f'{liq} d M33 54 H94 C94 78 80 91 62 91 C44 91 32 76 33 54 Z;k4 l 32 54 94 54'),Polygon(svg('M30 24 L44 12 L60 27 C82 24 96 42 94 62 C92 82 76 94 60 92 C40 90 28 74 32 54 C33 48 36 44 42 40 Z')[0][0]))]
    if liq=='w': o+=['k3.4 l 44 64 58 64;k3.4 l 60 74 74 74;k3.4 l 70 63 80 63']
    if liq=='k': o+=['w3 q 80 60 84 70 78 80']
    else: o+=['w4.4 q 82 60 85 70 79 79'] if liq not in(None,'w') else []
    return o+['k p 16 14 32 -2 48 14 32 30'.replace('-2','0')]
WAVE='M18 12 C32 2 44 20 60 12 C74 5 84 10 92 14 V58 C82 52 74 50 62 58 C46 68 34 48 18 58 Z'; STAFF='k7 l 14 6 14 97'
def flag(*body,edge=True): 
    r=Polygon(svg(WAVE)[0][0]); return [*clip(scene(list(body)),r),f'k5 d {WAVE}',STAFF]
def gem(c):
    L='w' if c=='k' else 'k'; return f'{c}k5 p 26 14 74 14 96 40 50 94 4 40;{L}4 l 6 40 94 40;{L}3.4 l 26 16 34 40 50 90 66 40 74 16;{L}3.4 l 34 40 50 16 66 40'
def cube(c): 
    L='w4' if c=='k' else 'k4.4'; return f'{c}k5 p 50 4 90 26 90 74 50 96 10 74 10 26;{L} l 12 27 50 48 88 27;{L} l 50 48 50 93'
def house(c):
    L='w4' if c=='k' else 'k4.4'; return f'{c}k5 p 34 10 74 14 96 48 90 50 90 78 40 94 14 74 14 44 6 40;{L} l 34 12 60 54 94 48;{L} l 40 91 40 56 32 22;{L} l 58 54 41 58'.replace(f'{L} l 40 91 40 56 32 22;{L} l 58 54 41 58',f'{L} l 34 12 40 60;{L} l 14 44 34 14;{L} l 40 91 40 58')
def house(c):      # a gable in front, the roof running back to the right
    L='w4' if c=='k' else 'k4.6'; return f'{c}k5 p 30 12 72 8 97 42 90 44 90 74 50 95 12 78 12 46 5 42;{L} l 30 14 54 56 95 43;{L} l 50 92 50 54'
for c,n in names(0xFC400,0xFC4C1).items():
    w=n.split(); k=COL.get(w[0]); r=' '.join(w[1:]); K='w' if k=='k' else 'k'
    if n in DD: D[c]=DD[n]
    elif r=='Card': D[c]=CARD4(k)
    elif r=='Poker Chip' or w[0]=='Large':
        if w[0]=='Large': k={'Silver':'w','Golden':'y','Mustard':'o'}[w[1]]
        R=48 if w[0]=='Large' else 43; W='w' if k!='w' else 'k'; D[c]=[f'{k}k5 c 50 50 {R}',*clip(scene(';'.join(f'{W}9 l {x} {y} {a} {b}' for (x,y),(a,b) in zip(ring(8,R+5),ring(8,R-10)))),Point(50,50).buffer(R-1)),f'k4.4 c 50 50 {R}' if k!='k' else '',f'{"w" if k!="w" else "w"}{"k"}4 c 50 50 {R*.5:.1f}' if k!='k' else 'w3.4 c 50 50 22',(f'k p {star(5,15,6.4)}' if w[0]=='Large' else '')]
    elif r=='Gem': D[c]=gem(k)
    elif r=='Meeple': D[c]=f'{k}k5 d M38 38 H62 C60 58 66 78 76 94 H24 C34 78 40 58 38 38 Z;'+('w3 l 34 40 66 40;' if k=='k' else '')+f'{k}k5 c 50 23 19'
    elif r=='Disc': D[c]=f'{k}k5 d M6 42 C6 22 94 22 94 42 V60 C94 86 6 86 6 60 Z;{K}{4.4 if K=="k" else 3.6} q 8 44 22 58 50 62 78 58 92 44'
    elif r=='Cube': D[c]=cube(k)
    elif r=='House': D[c]=house(k)
    elif n=='Empty Potion Bottle': D[c]=flask('')
    elif r=='Potion': D[c]=flask(k)
    elif r=='Flag' and w[0]!='Dark' and k: D[c]=flag(f'{k} R 0 0 100 100')
    elif r=='Location Pin': D[c]=f'{k}k5 d M50 97 C44 76 18 56 18 33 C18 14 32 3 50 3 C68 3 82 14 82 33 C82 56 56 76 50 97 Z;wk4.4 c 50 34 12'
    elif r=='Orb': D[c]=f'{k}k5 c 50 52 38;'+(';'.join(f'{"w" if k!="w" else "k"} p {star(4,s,s*.32,x,y)}' for x,y,s in((36,38,13),(64,62,10),(62,34,7))))+';'+';'.join(f'k p {star(4,s,s*.3,x,y)}' for x,y,s in((90,14,10),(10,18,8),(93,86,7),(12,90,8)))
    elif r=='Sphere': D[c]=f'{k}k5 c 50 50 43;w e 35 33 11 7 -40;{K if k=="k" else "k"}3.6 a 50 50 32 -70 -10'
    elif n.startswith('White Card With'):
        t={'Zero':'0','One':'1','Two':'2','Three':'3','Five':'5','Eight':'8','Thirteen':'13','Twenty':'20','Fourty':'40','One Hundred':'100','Question Mark':'?'}.get(n.replace('White Card With ','').replace('Number ',''))
        D[c]=CARD4('w')+(';'+f'k t 50 50 {36 if len(t)<2 else 28 if len(t)<3 else 21} {t}' if t else {'f':';k t 40 34 24 1;k5 l 34 66 66 34;k t 60 68 24 2','n':';k7 d M50 50 C42 38 28 38 28 50 C28 62 42 62 50 50 C58 38 72 38 72 50 C72 62 58 62 50 50 Z','e':';k u 50 50 42 ☕'}[n[-1]])
    elif 'Billard Ball' in n:
        i=['One','Two','Three','Four','Five','Six','Seven','','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen'].index(w[-1])+1; q='ybrvoGnkybrvoGn'[i-1]; b=f'{q}k5 c 50 50 44' if i<8 else ['wk5 c 50 50 44',*clip(scene(f'{q} R 0 26 100 48;k3.4 l 0 26 100 26;k3.4 l 0 74 100 74'),Point(50,50).buffer(43))]; D[c]=[b,f'wk4 c 50 50 21;k t 50 50 {24 if i<10 else 19} {i}']
F={0xFC476:flag('y R 0 0 100 100',*[f'r R {x} 0 12 100;k2.6 l {x} 0 {x} 100;k2.6 l {x+12} 0 {x+12} 100' for x in(30,54,78)]),0xFC477:flag('p R 0 0 100 100','w R 32 22 46 24 4','k t 55 34 17 60'),0xFC478:flag('k R 0 0 100 100','w c 55 34 15;ok3 c 55 34 13'),0xFC479:flag('w R 0 0 100 100','k p 18 0 94 0 94 58'),0xFC47A:flag('k R 0 0 100 100','w9 l 18 6 92 62;w9 l 18 62 92 6'),0xFC47B:flag('d R 0 0 100 100'),
 0xFC47C:flag('d R 0 0 100 100','w14 l 18 62 92 6;y p 18 56 88 2 96 8 24 66;k2.6 l 14 58 88 2;k2.6 l 20 68 96 11'),0xFC47D:flag('w R 0 0 100 100',*[f'G R {18+i*15} {4+j*14} 15 14;k2.4 R {18+i*15} {4+j*14} 15 14' for i in range(5) for j in range(5) if (i+j)%2==0]),0xFC47E:flag('w R 0 0 100 100','rk3 p 49 16 61 16 61 28 73 28 73 40 61 40 61 52 49 52 49 40 37 40 37 28 49 28'),0xFC47F:flag('w R 0 0 100 100','rk3 p '+' '.join(f'{55+(x-55)*.72-(y-34)*.72:.1f} {34+(x-55)*.72+(y-34)*.72:.1f}' for x,y in((49,8),(61,8),(61,28),(81,28),(81,40),(61,40),(61,60),(49,60),(49,40),(29,40),(29,28),(49,28)))),
 0xFC480:flag('k R 0 0 100 100',*[f'wk4 d {WAVE}'*0,'w R 0 0 0 0'*0])+['w5.4 d M27 23 C38 16 46 28 60 22 C70 17 78 18 84 20 V48 C76 45 70 44 60 49 C46 56 36 44 27 49 Z'],0xFC481:flag('w R 0 0 100 100','k t 55 34 28 V'),0xFC482:flag('w R 0 0 100 100','k t 55 34 21 SUN')}
D|=F
