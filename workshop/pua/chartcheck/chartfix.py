"""chartfix.py - found by laying the chart beside the finished font: signs of the chart that no font of ours had yet, and pictures that showed something else than the chart.
Drawn from their names and from what the chart shows, like all the others."""
from kit import *; from games import ring,star; import lands,safety
from lands import f,P
D={}
# ---- the emblem for chemical weapons: three balls on rods round a ringed centre
_b=ring(3,37,90,50,55)
PART['chem']='i6 c 50 55 19;'+';'.join(f'g15 l 50 55 {x} {y}' for x,y in _b)+';'+';'.join(f'i8.6 l 50 55 {x} {y}' for x,y in _b)+';g c 50 55 14;i c 50 55 10;'+';'.join(f'i c {x} {y} 13' for x,y in _b)
_p=lambda r,a,b: arc(50,50,r,r,a,b)
PART['blades']='i c 50 50 8.4;'+';'.join('i p '+' '.join(f'{x:.1f} {y:.1f}' for x,y in _p(14.5,a,a+60)+_p(44,a,a+60)[::-1]) for a in(0,120,240))
PART['bioh']='U 50 50 100 ☣'
D[0xFF170]='m chem 50 50 100'
D[0xFCAFF]=['yk6 c 50 50 45','w c 50 52.6 24','m chem 50 50 68']
for a,n,s,dy in((0x101301,'blades',78,0),(0x101303,'bioh',66,-1),(0x101305,'chem',66,-2)): D[a]=['wk5 c 50 50 46',f'm {n} 50 {50+dy} {s}']; D[a+1]=['k c 50 50 47',f'M {n} 50 {50+dy} {s}']
# ---- the suits of other decks, and the jokers
for c,n in zip(range(0xF5B0,0xF5BC),('Acorns','Leaves','Red','Bells','Shields','Roses','Swords','Cups','Coins','Batons','Wands','Pentacles')): D[c]=f'm {n} 50 50 96'
D[0xF5BC]='k c 50 50 47;w p '+star(5,39,15.6,50,52)
for c,k in((0xF5BD,'w'),(0xF5BE,'r'),(0xF5BF,'b')): D[c]=f'{k}k5 c 50 50 45;{"k" if k=="w" else "wk4"} p '+star(5,34 if k=='w' else 33,13.4,50,52)
# ---- squares, a triangle, eyes, the ferry
D[0xFEE26]='wk5 R 8 8 84 84;k p 92 8 92 92 8 92'; D[0xFEE27]='k R 6 6 88 88 11'; D[0xFEE28]='wk5.6 p 8 22 92 22 50 88'
D[0x1002C1]=';'.join(f'k4.4 l {x-8.6} 38 {x+8.6} 56;k4.4 l {x+8.6} 38 {x-8.6} 56' for x in(36,64))
D[0xF0907]='k c 50 50 47;w t 51 39 44 F;w6 q 19 73 31 68 43 74 55 80 67 74 79 69'
D[0xF01A9]='k u 50 50 96 🔎 0 f'
# ---- flags: a dragon that walks and raises its wing, one that winds along the diagonal, an eagle in flight, a stone man with two legs
DR='M0 39 L5 31 L13 28 L19 27 L34 13 L31 29 C37 34 39 40 40 46 L46 45 L42 5 L53 19 L61 5 L67 21 L79 11 L77 28 L90 24 C86 36 82 42 78 45 C85 46 89 50 91 54 C98 50 98 41 93 35 L86 37 L92 17 L105 30 L99 32 C106 46 104 62 92 66 L91 72 L98 87 H82 L81 75 L75 70 L73 77 L77 87 H62 L63 69 C57 71 51 71 46 69 L46 77 L51 87 H35 L35 66 L26 66 L24 73 L12 77 L15 67 L5 64 L15 57 L31 55 C27 53 25 51 24 48 L14 52 L1 54 L12 43 Z'
PART['draig']=f'w10 d {DR};k d {DR};w3.4 l 50 42 48 22;w3.4 l 59 42 61 23;w3.4 l 68 43 73 27'
D[0xFDF03]=f('G R 0 50 100 50','k2.2 l 0 50 100 50','m draig 50 51 74')
_d='12 77 22 68 31 73 40 66 42 55 52 50 61 54 68 46 71 36'
_l=(((33,71),(41,79)),((42,57),(33,50)),((60,53),(67,62)),((70,40),(61,33)))
_h='70 38 71 28 66 21 76 23 83 18 82 25 93 26 86 30 93 35 83 36 78 41'
PART['druk']=f'w16 Q {_d};k12.4 Q {_d};'+';'.join(f'k7 B {a} {b} {c} {e};k3 l {c} {e} {c+(c-a)*.45+3:.1f} {e+(e-b)*.2:.1f};k3 l {c} {e} {c+(c-a)*.1-2:.1f} {e+(e-b)*.6:.1f}' for (a,b),(c,e) in _l)+f';w7.4 Q {_d};wk3 p {_h};k c 79 28 1.9'
D[0xFDE21]=f('y p 2 18 98 18 2 82','o p 98 18 98 82 2 82','k2.2 l 2 82 98 18','m druk 50 50 100')
D[0xFDF68]=f('Gk2.4 q 50 68 64 57 74 54 88 60 98 58 98 68','G p 52 68 64 58 74 55 88 61 98 59 98 68','y R 0 68 100 5','k2 R 0 68 100 5','k2 l 0 77 100 77',
 'k d M8 60 C15 55 21 53 26 52 C17 43 14 32 18 20 C29 26 36 36 38 48 C42 42 48 39 55 40 L62 45 L54 47 C50 54 43 59 35 60 C27 63 16 65 8 60 Z','k d M40 46 C41 36 47 28 57 23 C58 31 54 38 47 42 Z')
D[0xFDF6C]=f('Gk2.4 p 9 38 90 31 92 42 11 49','bk2.4 p 30 49 70 45.5 68 57 32 59','bk2.4 p 27 60 46 59 42 80 24 80','Gk2.4 p 54 58.6 72 57.6 77 80 58 80')
