"""icons.py - the other pictographs (FF000-FF181) and the old Gmail emoji (FE360-FEE33), drawn from their names"""
from faces import *
import faces, safety, lands, spirit, people
from people import PART
D={}
SN={n.lower():c for c,n in names(0xFC900,0xFCAFF).items()}
heart=lambda col='w',w=4.6: at(HEART,50,54,1.5,col,w)
f=lambda *p,b='y': full(face(*p,b=b))
bat=lambda *p: scene('k6 R 26 16 48 78;k R 40 4 20 12')+[z for q in p for z in scene(q)]
ant='k7 l 28 12 28 90;k6 l 6 10 50 10;k6 l 8 11 28 36;k6 l 48 11 28 36'
swl=lambda x,y,r,t,w,f=1: Item('L',[swirl(x,y,r,t,w,f).pts[0]],False,'k',w)
def lab(t,h=30,fr='k5 R 6 6 88 88 6'): return scene(fr+f';k t 50 50 {h} {t}')
def pin(): return 'wk5 d M50 96 C44 74 18 60 18 34 C18 12 34 3 50 3 C66 3 82 12 82 34 C82 60 56 74 50 96 Z;k5 c 50 34 13'
def bubble(): pass
cloudg='M22 62 C6 62 2 42 18 36 C18 18 40 10 52 24 C64 14 84 22 82 38 C98 42 96 62 80 62 Z'
bolt='54 46 34 72 48 72 40 96 66 64 52 64 62 46'
skullp='M50 6 C24 6 10 24 12 46 C13 58 20 62 22 68 C24 76 32 76 34 82 V94 H66 V82 C68 76 76 76 78 68 C80 62 87 58 88 46 C90 24 76 6 50 6 Z'
cran='M50 12 C24 12 12 30 14 50 C15 60 22 64 24 70 C26 78 32 80 36 82 H64 C68 80 74 78 76 70 C78 64 85 60 86 50 C88 30 76 12 50 12 Z'
globe='wk5 c 50 50 43'
def thermo(h,x): return scene('wk4.6 d M42 70 V16 C42 4 58 4 58 16 V70 C72 80 64 97 50 97 C36 97 28 80 42 70 Z;k c 50 82 9;k R 47 %d 6 %d'%(h,82-h)+';'+';'.join(f'k2.4 l 62 {y} 68 {y}' for y in(20,32,44,56))+';'+x)
horn3='wk4.6 d M8 40 H26 L66 12 V88 L26 60 H8 Z;k4.6 l 26 40 26 60;k5 l 18 62 26 90'
radio=lambda on: scene('k5 c 50 50 40')+(scene('k c 50 50 22') if on else [])
dis=lambda *x: [*[Item('L',[[(50+40*math.cos(a+t),50+40*math.sin(a+t)) for t in(-.09,0,.09)]],False,'k',4.4) for a in(i*math.pi/8 for i in range(16))],*[z for q in x for z in scene(q)]]
disbox=lambda *x: scene(';'.join(f'k4.4 l {a} 12 {a+9} 12;k4.4 l {a} 88 {a+9} 88;k4.4 l 12 {a} 12 {a+9};k4.4 l 88 {a} 88 {a+9}' for a in(12,29,45.5,62,79)))+[z for q in x for z in scene(q)]
stripes=lambda cs,ws=None: lands.f(lands.h(cs,ws))
wa=lambda y,s=1: ''
pad='wk5 p 36 6 64 6 64 36 94 36 94 64 64 64 64 94 36 94 36 64 6 64 6 36 36 36'
padp={'l':'9 39 34 39 47 50 34 61 9 61','r':'91 39 66 39 53 50 66 61 91 61','u':'39 9 39 34 50 47 61 34 61 9','d':'39 91 39 66 50 53 61 66 61 91'}
stick='wk5 c 50 50 44;wk4 c 50 50 25;ek3 c 50 50 16'
def sarrow(a): return place(scene('k p 50 6 60 17 40 17'),50,50,100,a)
def stk(a,dx,dy): return scene(f'wk5 c 50 50 44;wk4 c {50+dx} {50+dy} 23;ek3 c {50+dx} {50+dy} 14')+sarrow(a)
mouse='wk5 d M50 6 C78 6 82 20 82 42 V62 C82 84 70 95 50 95 C30 95 18 84 18 62 V42 C18 20 22 6 50 6 Z'
ML='k d M47 9 C26 10 21 22 21 40 H47 Z'; MR='k d M53 9 C74 10 79 22 79 40 H53 Z'
wreath_=lambda n: [*scene('Gk3 e 50 72 46 22;wk3 e 50 70 26 9;'+';'.join(f'k3 l {50+36*math.cos(a)-3:.1f} {71+15.6*math.sin(a)-3:.1f} {50+36*math.cos(a)+3:.1f} {71+15.6*math.sin(a)+3:.1f}' for a in(i*math.pi/6+.2 for i in range(12)))),*[z for i,(x,y) in enumerate(((36,58),(64,58),(20,70),(80,70)) ) for z in scene(f'rk3 R {x-6} {y-30} 12 34;k2 l {x} {y-30} {x} {y-34}'+(f';k d M{x} {y-50} C{x+7} {y-41} {x+6} {y-34} {x} {y-34} C{x-6} {y-34} {x-7} {y-41} {x} {y-50} Z' if i<n else ''))]]
phone='M20 14 C12 20 10 32 18 48 C28 68 44 82 60 88 C72 92 80 88 86 80 L68 64 L58 70 C48 64 38 54 32 42 L38 32 L28 12 Z'
S={}
S[0xFF000]=scene('k5 q 22 34 50 26 78 32 20 42 82 44 22 54 78 56 26 66 72 68 34 78 64 80 44 90 54 95;k4 q 50 26 46 14 58 6;wk3 c 34 24 11;wk3 c 62 22 11;k c 37 26 3.6;k c 59 24 3.6')
S[0xFF001]=scene('k6 q 20 30 60 12 86 40 60 80 24 70 18 36 50 20 80 60 40 90 12 50 40 34 74 22 88 66 54 60 30 48 44 10 70 36 66 88 30 84 24 54 62 46 90 78')
S[0xFF002]=scene('k p 30 8 48 6 46 46 36 47;k p 64 14 78 26 56 54 48 46;k p 88 50 90 68 58 66 57 57')
S[0xFF003]=[*at('M20 40 C2 38 4 16 22 18 C26 0 56 -2 62 14 C82 8 96 26 84 40 C92 54 74 64 62 56',50,34,.9,'w',4.6)[1:],*at('M-34 6 C-54 2 -50 -22 -30 -20 C-26 -40 6 -40 12 -24 C34 -32 48 -10 34 4 C42 20 22 28 10 20 C-4 30 -30 26 -34 6 Z',56,38,1,'w',4.6),*scene('k5 l 34 60 20 92;k5 l 48 64 34 97;k5 l 62 64 50 94')]
S[0xFF003]=S[0xFF003][1:] if False else [*at('M-34 6 C-54 2 -50 -22 -30 -20 C-26 -40 6 -40 12 -24 C34 -32 48 -10 34 4 C42 20 22 28 10 20 C-4 30 -30 26 -34 6 Z',54,38,1.05,'w',4.6),*scene('k5 l 34 66 20 95;k5 l 48 68 35 98;k5 l 62 68 50 95')]
S[0xFF004]=scene('wk4.8 d M4 38 L40 34 C44 14 78 8 90 28 C102 48 88 82 62 80 C46 80 40 68 40 62 L4 58 Z;k3 q 60 34 70 32 76 40')
S[0xFF005]=scene('k4.6 c 56 42 13;'+';'.join(f'k4.4 l {56+23*math.cos(a):.1f} {42+23*math.sin(a):.1f} {56+37*math.cos(a):.1f} {42+37*math.sin(a):.1f}' for a in(math.radians(t) for t in(0,-60,-120,180,55)))+';k4.4 q 46 66 34 74 24 72 12 78 6 92')
pl='yk4 R 2 36 96 28 13;wk2.6 R 35 36 30 28;'+';'.join(f'k c {x} {y} 1.7' for x in(43,50,57) for y in(44,50,56))+';'+';'.join(f'k c {x} {y} 1.4' for x in(14,24,76,86) for y in(46,54))
S[0xFF006]=[*place(scene(pl),50,50,98,60),*place(scene(pl),50,50,98,-28)]
S[0xFF007]=[*scene(';'.join(f'k5 a {50+30*math.cos(a):.1f} {50-30*math.sin(a):.1f} 14.5 {math.degrees(a)-112:.0f} {math.degrees(a)+112:.0f}' for a in(i*math.pi/4 for i in range(8)))),swl(50,50,24,2.6,5)]
S[0xFF008]=[*scene('k5 l 50 28 50 97;k5 p 50 28 90 60 10 60'),*at(HEART,50,15,.52,'k')]
S[0xFF009]=bat(); S[0xFF00A]=bat('k p 56 26 34 60 48 60 42 86 66 50 52 50'); S[0xFF00B]=bat('k R 34 50 32 12;k R 34 72 32 12'); S[0xFF00C]=bat('k R 34 26 32 13;k R 34 48.5 32 13;k R 34 71 32 13')
S[0xFF00D]=place(scene(ant),72,50,100); S[0xFF00E]=place(scene(ant+';k R 48 60 10 32'),62,50,100); S[0xFF00F]=scene(ant+';k R 48 60 10 32;k R 68 34 10 58')
S[0xFF013]=radio(0); S[0xFF02B]=dis(); S[0xFF02C]=dis('e c 50 50 22;k2.4 c 50 50 22')
S[0xFF014]=thermo(66,'k3 l 12 14 34 36;k3 l 34 14 12 36;k3 l 23 9 23 41;k3 l 7 25 39 25'); S[0xFF015]=thermo(16,f'yk3 p {star(9,17,10,20,26)}')
S[0xFF016]=scene('wk6 c 40 40 32;k10 l 65 65 92 92;k6 l 24 40 56 40;k6 l 40 24 40 56'); S[0xFF017]=scene('wk6 c 40 40 32;k10 l 65 65 92 92;k6 l 24 40 56 40'); S[0xFF018]=scene(pin())
S[0xFF019]=scene('k p 44 44 56 44 66 97 34 97;k c 50 32 8;'+';'.join(f'k5 a 50 32 {r} {a} {b}' for r in(20,32,44) for a,b in((-42,42),(138,222))))
S[0xFF01A]=scene(f'k p {star(16,30,14,40,50)};k6 l 40 50 97 50;w c 40 50 6;k c 40 50 3')
for c,w in((0xFF01B,'boom'),(0xFF01C,'oxid'),(0xFF01D,'corr'),(0xFF01E,'env'),(0xFF01F,'cyl')): S[c]=scene(f'm {w} 50 50 100')
S[0xFF022]=[*heart('c'),*scene('wk3 p 16 62 26 62 21 90;wk3 p 34 76 44 78 38 100;wk3 p 58 78 68 74 64 99;wk3 p 76 58 86 54 82 82;k3 l 60 28 74 42;k3 l 74 28 60 42;k3 l 67 25 67 45;k3 l 57 35 77 35')]
S[0xFF023]=[*heart('r'),*scene('ck3 d M88 2 C97 14 97 24 88 25 C79 24 79 14 88 2 Z;ck3 d M10 62 C18 73 18 82 10 83 C2 82 2 73 10 62 Z;ck3 d M88 66 C96 77 96 86 88 87 C80 86 80 77 88 66 Z')]
S[0xFF024]=[*heart('w',4),*scene(';'.join(f'k2.6 l {x:.1f} {y:.1f} {x+dx:.1f} {y+dy:.1f}' for x,y,dx,dy in((26,30,-3,9),(40,34,1,10),(58,34,-1,10),(74,30,3,9),(30,48,-2,10),(46,52,0,10),(62,50,2,10),(40,66,0,9),(56,66,0,9),(20,20,-10,-9),(33,16,-4,-11),(66,16,4,-11),(80,20,10,-9),(8,44,-9,2),(92,44,9,2),(20,66,-9,6),(80,66,9,6),(36,82,-6,9),(64,82,6,9)))) ]
S[0xFF025]=[*heart('r'),*scene('w s 24 24 34 22 28 38 22 46 17 40;w c 40 26 3.4')]
S[0xFF17E]=[*heart('y'),*scene(f'k2.6 p {star(4,12,3,82,14)};k3 q 22 40 22 28 32 24')]; S[0xFF17F]=[*heart('e'),*scene('k3 l 36 24 44 40 36 50 46 62;k3 l 70 28 62 42 68 54;k3 l 44 40 56 36')]
S[0xFF026]=scene('wk5 c 50 50 43;k3 q 24 44 30 28 44 22;k3 q 34 84 60 88 80 68'); S[0xFF027]=scene('k c 50 50 45;w s 24 38 34 24 46 20 38 30 28 44')
S[0xFF028]=scene('k5 R 11 11 78 78;k9 l 28 50 72 50'); S[0xFF029]=disbox(); S[0xFF02A]=disbox('k7 l 27 52 44 70 74 28')
S[0xFF02E]=scene(globe+';ek2.8 s 36 40 48 34 64 40 70 54 60 66 44 66 40 56 28 50;k2.4 c 50 50 31'); S[0xFF02F]=scene(globe+';k2.4 c 50 50 30;ek2.6 s 14 40 26 24 40 14 44 26 32 34 28 46;ek2.6 s 62 12 80 24 86 40 72 36 60 26;ek2.6 s 30 80 44 72 62 76 66 88 50 92;wk2.4 s 46 46 54 44 58 52 50 58 44 52')
S[0xFF032]=scene('k7 l 26 30 74 70 50 94 50 6 74 30 26 70'); S[0xFF033]=scene('wk5 c 50 50 44;k h 50 52 58 ✋;w l 0 0 0 0'.rsplit(';',1)[0]+';w11 l 18 18 82 82;k6 l 19 19 81 81;k5 c 50 50 44')
S[0xFF034]=scene('k3.4 c 50 50 30;'+f'wk2.8 p {star(4,34,7,50,50,45)};'+';'.join(f'k p {50+48*c:.1f} {50+48*s:.1f} {50+9*(c-s):.1f} {50+9*(s+c):.1f} 50 50;wk2.6 p {50+48*c:.1f} {50+48*s:.1f} {50+9*(c+s):.1f} {50+9*(s-c):.1f} 50 50' for c,s in((0,-1),(1,0),(0,1),(-1,0))))
S[0xFF035]=scene('k6 l 24 50 76 20;k6 l 24 50 76 80;k c 24 50 14;k c 76 20 14;k c 76 80 14')
S[0xFF036]=scene(horn3+';k5 q 76 38 82 50 76 62;k5 q 87 30 95 50 87 70'); S[0xFF037]=scene(horn3+';w12 l 8 8 92 92;k6 l 8 8 92 92')
S[0xFF03F]=scene(f'k d {skullp};w e 33 44 10 11;w e 67 44 10 11;w p 50 56 56 68 44 68;w3 l 42 80 42 95;w3 l 50 80 50 95;w3 l 58 80 58 95')
S[0xFF041]=[swl(50,50,44,2.6,6.4)]; S[0xFF042]=[swl(50,50,44,2.6,6.4,-1)]
S[0xFF043]=scene(f'wk5 d {cran};k e 34 50 9 10;k e 66 50 9 10;k p 50 60 56 72 44 72'); S[0xFF044]=scene(f'k d {cran};w e 34 50 10 11;w e 66 50 10 11;w p 50 60 56 72 44 72')
S[0xFF048]=scene(f'wk5 d {cloudg};wk2.6 p {bolt}'.replace('wk2.6 p','k p')); S[0xFF049]=scene(f'k d {cloudg};w9 l 0 0 0 0'.split(';w9')[0]+f';wk3 p {bolt}'); S[0xFF04A]=scene('k p 62 2 16 56 44 56 32 98 84 38 54 38 72 2')
# faces
yb='y'
S[0xFF070]=full([*face(E(0),M(2),b=yb),*X_(0x371)]); S[0xFF071]=full([*face(E(2),M(1),b=yb),*X_(0x356),*X_(0x373)]); S[0xFF072]=full([*face(E(28),M(0),b=yb),*X_(0x375)])
S[0xFF073]=scene('Gk5 s 50 16 70 22 82 46 86 70 70 90 50 95 30 90 14 70 18 46 30 22;k4 q 46 18 38 8 42 -2;k4 q 52 17 52 6 60 -2;k4 q 57 19 64 12 74 10;wk2.4 p 24 44 46 54 30 58;wk2.4 p 76 44 54 54 70 58;k c 36 53 3;k c 64 53 3;k4 l 22 36 46 47;k4 l 78 36 54 47;w s 28 70 50 78 72 70 60 84 40 84;k4 q 24 68 36 76 50 78 64 76 76 68;k2.6 q 40 84 50 88 60 84')
S[0xFF074]=full([*face(M(6),b=yb),*D_palm]) if 'D_palm' in globals() else full([*face(M(6),b=yb),*faces.D[0x1004E3]])
S[0xFF075]=full([*face(E(7),M(33),b=yb)]); S[0xFF076]=f(E(7),'k d M32 80 C32 66 40 60 50 60 C60 60 68 66 68 80 C62 88 38 88 32 80 Z',scene('w s 40 82 50 76 60 82 50 85')); S[0xFF077]=full([*face(E(8),M(6),b=yb),*[z for z in X_(0x31A)],*place(X_(0x348),26,66,84,-12)])
S[0xFF078]=full([*face(E(7),M(3),b=yb),*place(X_(0x322),52,54,100)]); S[0xFF079]=full([*face(E(3),M(2),b=yb),*scene('wk2.6 c 82 16 5;wk2.6 c 91 4 7.6')]); S[0xFF07A]=f(E(24)[:0]+mt('k3.6 q 28 45 32 51 40 51 44 45;k2.8 q 27 36 35 31 43 36'),M(1),X_(0x23F)); S[0xFF07B]=f(E(5),M(6))
poo=lambda y0=0: 'nk4.6 d M50 4 C56 12 70 16 66 28 C80 30 82 44 74 50 C92 52 94 72 82 76 C94 82 90 96 76 96 H24 C10 96 6 82 18 76 C6 72 8 52 26 50 C18 44 20 32 34 30 C40 28 50 20 50 4 Z'
S[0xFF07D]=scene(poo()+';k3 q 34 50 50 54 66 49;k3 q 26 76 50 80 74 75'); S[0xFF07C]=scene(poo()+';wk2.8 c 36 56 8;wk2.8 c 64 56 8;k c 38 58 3.4;k c 62 58 3.4;k4.4 l 26 42 46 50;k4.4 l 74 42 54 50;k4.4 q 36 82 50 73 64 82')
S[0xFF07E]=f(scene('wk2.8 c 66 45 11;k c 66 46 4.6;wk2.6 c 35 47 6;k c 35 47.6 2.6'),M(0)); S[0xFF07F]=full([*face(E(18),M(4),b=yb),*X_(0x36E)])
S[0xFF107]=full([*face(E(3),M(2),b=yb),*X_(0x31F)]); S[0xFF108]=f(E(3),M(22)); S[0xFF109]=f(E(18),M(14)); S[0xFF10C]=full([*face(E(1)[:0]+mt('k3 q 31 47 36 42 41 47'),M(3),b=yb),*X_(0x326)]); S[0xFF10D]=full([*face(mt('k3 q 31 47 36 42 41 47'),M(3),b=yb),*X_(0x325)],96)
S[0xFF10A]=[*scene('ok4 d M20 44 C10 26 26 18 22 2 C38 6 40 18 42 22 C46 14 48 6 46 -4 C62 2 64 16 62 24 C68 20 70 14 70 8 C84 18 90 34 82 46 Z'),*at(HEART,50,62,1.24,'r',4.6)]; S[0xFF10B]=[*heart('r'),*place(scene(pl),50,52,62,-32)]
# faith, fun, flags
S[0xFF0FE]=scene('k4.4 q 30 26 26 12 34 6;k4.4 q 70 26 74 12 66 6;wk3 c 34 8 8;wk3 c 66 8 8;k c 35 9 3;k c 65 9 3;yk4 s 14 44 26 30 40 34 50 28 62 34 76 30 88 46 76 62 60 58 48 64 34 60 22 60;nk3 c 32 48 9.6;nk3 c 68 47 9.6;k3 q 40 42 50 48 60 42;k3.6 q 16 50 4 58 10 70 0 78;k3.6 q 86 50 97 58 90 70 99 78;k3.6 q 28 62 20 76 28 84 18 96;k3.6 q 44 64 40 78 48 86 40 97;k3.6 q 58 62 62 76 54 86 62 97;k3.6 q 74 62 82 74 74 84 84 95')
S[0xFF101]=stripes('royGbv'); S[0xFF102]=lands.f('k R 0 0 100 100',*[z for z in place(scene(f'w10 l 6 70 94 104;w10 l 94 70 6 104;w d {skullp};k e 33 44 10 11;k e 67 44 10 11;k p 50 56 56 68 44 68;k3 l 42 80 42 95;k3 l 58 80 58 95'),50,47,50)])
S[0xFF103]=stripes('cpwpc'); S[0xFF104]=stripes('pyc'); S[0xFF110]=stripes('rowpv'); S[0xFF111]=stripes('GcwbvG'[:5]); S[0xFF112]=stripes('pvb',[2,1,2]); S[0xFF113]=stripes('ywvk'); S[0xFF114]=lands.f('y R 0 0 100 100','w c 50 50 20;k5 c 50 50 15'); S[0xFF115]=stripes('kewv'); S[0xFF116]=stripes('Gywek')
S[0xFF150]=scene(pad)
for c,q_ in((1,'l'),(2,'u'),(3,'r'),(4,'d')): S[0xFF150+c]=scene(pad+';k p '+padp[q_])
S[0xFF155]=scene(stick); S[0xFF156]=stk(-90,-9,0); S[0xFF157]=stk(0,0,-9); S[0xFF158]=stk(90,9,0); S[0xFF159]=stk(180,0,9)
S[0xFF15A]=scene(mouse+';k d M50 9 C75 9 79 21 79 40 H21 C21 21 25 9 50 9 Z;w4.4 l 18 42 82 42'); S[0xFF15B]=scene(mouse+f';{ML};k4 l 18 42 82 42;k4 l 50 6 50 42'); S[0xFF15C]=scene(mouse+f';{MR};k4 l 18 42 82 42;k4 l 50 6 50 42')
b3=';k4 l 18 42 82 42;k4 l 39 7 39 42;k4 l 61 7 61 42'; S[0xFF15D]=scene(mouse+';k d M38 9 C24 12 21 24 21 40 H38 Z'+b3); S[0xFF15E]=scene(mouse+';k d M62 9 C76 12 79 24 79 40 H62 Z'+b3); S[0xFF15F]=scene(mouse+';k R 40 8 20 33'+b3)
for c,t in zip(range(0xFF160,0xFF16C),('DD','DS','FDD','HD','HDD','LR','UHF','VHF','XL','XS','XXL','XXS')): S[c]=lab(t,{2:38,3:28}[len(t)],'k5 R 4 6 92 88 6')
chem='k p 44 4 56 4 56 40 44 40'
S[0xFF170]=scene('yk5 p 50 6 97 90 3 90;'+'wk3 d M42 38 H58 V50 L70 74 C72 80 68 83 62 83 H38 C32 83 28 80 30 74 L42 50 Z;k3.4 l 38 38 62 38;k p 38 64 62 64 68 77 64 80 36 80 32 77')
S[0xFF171]=place(bat(),50,50,100,90); S[0xFF172]=place(bat('k R 34 50 32 12;k R 34 72 32 12'),50,50,100,90); S[0xFF173]=place(bat('k R 34 26 32 13;k R 34 48.5 32 13;k R 34 71 32 13'),50,50,100,90)
S[0xFF174]=scene('wk5 c 50 50 44;nk3 p '+star(16,30,22,50,54)+';k3 q 50 30 50 38 50 80;'+';'.join(f'k2.2 l {x} {y} {x+3} {y+5} {x+6} {y}' for x,y in((33,46),(56,46),(30,58),(60,58),(37,68),(54,68)))+';k5 l 50 32 50 18;w12 l 19 19 81 81;k6 l 19 19 81 81;k5 c 50 50 44')
S[0xFF175]=scene('k7 d M30 46 V28 C30 2 70 2 70 24;wk5 R 18 46 64 48 4;k4 l 52 44 44 58 56 68 46 80 54 95;w3 l 0 0 0 0'.rsplit(';',1)[0]); S[0xFF176]=scene('wk5 R 34 28 32 68;k4 q 50 28 52 20 48 14;k3 q 34 38 42 44 42 56')
for i in range(4): S[0xFF177+i]=wreath_(i+1)
S[0xFF17B]=scene('k p 50 8 73 50 27 50;k p 26 52 49 94 3 94;k p 74 52 97 94 51 94'); S[0xFF17C]=scene('wk5 R 32 14 36 72 5;k3 l 32 26 68 26;k3 l 32 72 68 72;k c 50 79 2.6;k4.6 l 22 30 16 40 22 50 16 60 22 70;k4.6 l 78 30 84 40 78 50 84 60 78 70;k4 l 9 38 5 46 9 54 5 62;k4 l 91 38 95 46 91 54 95 62')
S[0xFF17D]=scene('wk4.6 R 4 6 58 58 5;wk4.6 R 40 38 56 56 5;k t 26 34 32 A;k t 68 66 32 文'.replace('k t 26 34 32 A','k t 27 30 30 A'))
S[0xFF180]=[*scene('Gk5 c 50 50 45;w c 50 50 31'),*place(scene(f'k d {phone}'),50,50,52)]; S[0xFF181]=[*scene('rk5 c 50 50 45;w c 50 50 31'),*place(scene(f'k d {phone}'),50,56,52,135)]
# the old Gmail set
g_=lands.D; F=lambda n: lands.L[n]
S[0xFE360]=[*full([*face(E(2),M(2),b=yb)],100,44),*scene('k4 q 26 96 50 102 74 96;k3.4 q 6 78 12 90 22 96;k3.4 q 94 78 88 90 78 96')]
S[0xFE363]=f(E(25),M(4)); S[0xFE366]=full([*face(E(8),M(19),b=yb),*X_(0x31B)]); S[0xFE367]=f(E(10),M(3)); S[0xFE368]=scene('yk5 e 50 50 27 46;wk0 c 0 0 0'.split(';wk0')[0]+';w e 50 52 17 34;k e 42 44 4 6;k e 58 44 4 6;k3 l 26 62 36 58;k3 l 74 62 64 58;k4 q 41 70 50 66 59 70')
for c,n in((0xFE4E5,'Japan'),(0xFE4E6,'US'),(0xFE4E7,'Clipperton Island'),(0xFE4E8,'Germany'),(0xFE4E9,'Italy'),(0xFE4EA,'UK'),(0xFE4EB,'Ceuta And Melilla'),(0xFE4EC,'Russia'),(0xFE4ED,'China'),(0xFE4EE,'South Korea')): S[c]=n
trig=lambda pat: ';'.join(f'k2.2 l {-7} {y} {7} {y}'+('' if b=='1' else f';w3 l 0 {y-1.6} 0 {y+1.6}') for y,b in zip((-4,0,4),pat))
tri_=lambda pat,x,y,a: place([*scene(';'.join(f'k3 l {50-9} {50+d} {50+9} {50+d}' if b=='1' else f'k3 l {50-9} {50+d} {50-2} {50+d};k3 l {50+2} {50+d} {50+9} {50+d}' for d,b in zip((-5,0,5),pat)))],x,y,100,a)
S[0xFE4E5]=lands.f('w R 0 0 100 100',lands.disc(50,50,18,'r')); S[0xFE4E6]=lands.L['US Minor Outlying Islands']; S[0xFE4E7]=lands.f(lands.fr()); S[0xFE4E8]=lands.f(lands.h('kry')); S[0xFE4E9]=lands.f(lands.v('Gwr')); S[0xFE4EB]=lands.L['Ceuta And Melilla']; S[0xFE4EC]=lands.f(lands.h('wbr')); S[0xFE4ED]=lands.f('r R 0 0 100 100',lands.st(22,36,12,'y'),lands.sts([(42,25),(50,34),(50,45),(42,54)],4,'y'))
S[0xFE4EA]=g_[0xFDECC]
S[0xFE4EE]=lands.f('w R 0 0 100 100',*place(spirit.tae(2,'wk',20),50,50,36),*tri_('111',24,31,-56),*tri_('010',76,31,56),*tri_('101',24,69,56),*tri_('000',76,69,-56))
for c,t in zip([0xFE82C,*range(0xFE82E,0xFE838)],'#1234567890'): S[c]=scene(f'wk4 R 4 4 92 92 12;k2.6 R 15 11 70 70 8;k t 50 46 46 {t}')
shadow='k p 88 14 97 23 97 97 23 97 14 88 88 88;wk5 R 5 5 80 80'
S[0xFEE20]=lab('C!',46); 
for c,t in((0xFEE21,'F'),(0xFEE22,'D'),(0xFEE23,'S'),(0xFEE24,'C'),(0xFEE25,'R'),(0xFEE2D,'I'),(0xFEE2E,'M'),(0xFEE2F,'E'),(0xFEE30,'VE')): S[c]=scene(shadow+f';k t 45 45 {50 if len(t)<2 else 40} {t}')
S[0xFEE26]=scene('k5 R 8 8 84 84;k p 8 8 92 8 8 92'); S[0xFEE27]=scene('k R 6 6 88 88;w3.4 R 15 15 70 70;w s 50 24 76 50 50 76 24 50;k s 50 36 64 50 50 64 36 50'); S[0xFEE28]=scene('k p 8 22 92 22 50 88'); S[0xFEE31]=scene('k c 50 50 46')+[shape(Point(48,50).buffer(30,quad_segs=16).difference(Point(62,42).buffer(26,quad_segs=16)),'w')]; S[0xFEE33]=scene('k R 6 6 88 88;w11 l 26 26 74 74;w11 l 74 26 26 74')
D.update(S); D[0xFF100]=0; del D[0xFF100]
want={**names(0xFE360,0xFEE33),**{c:n for c,n in names(0xFF000,0xFF181).items() if c not in spirit.D}}; miss=['%X %s'%(c,n) for c,n in want.items() if c not in D]; extra=['%X'%c for c in D if c not in want]
if miss or extra: print('missing',miss,'extra',extra)
