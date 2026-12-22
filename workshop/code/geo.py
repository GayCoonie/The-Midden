"""geo.py - signs that are drawn by hand or painted whole instead of traced from thin or tiny outlines.
 1. The newest symbols (asteroids, alchemy, Leibniz's signs, geometry, arrows): drawn here stroke by stroke. Unicode's charts were looked at for what each sign shows; nothing was copied out of them.
 2. Terminal graphics: line pieces are drawn on the same cell as the box drawing characters; blocks, big-type pieces, sprites and chess quadrants are the outlines of Fairfax HD (SIL OFL), painted whole.
 3. Znamenny neumes whose dots the source font set on top of the strokes, put together again from their own parts.
 4. People whom Noto Emoji draws alike.
Writes out/sk_xgeo.skb (by code point) and mends the neumes in out/sk_NotoZnamennyMusicalNotation.skb. Run it after mendall.py."""
import math,re,sys,json
import numpy as np
from skb import *
from store import unpack,bbox,cmap,O
from outl import read_skb
from ucd import *
import proc
CW,TOP,BOT,MID=proc.CW,proc.TOP,proc.BOT,proc.MID
R=math.radians
def L(*p,w=.9,c=False,fl=0): return S([(float(x),float(y),w) for x,y in p],STROKE,0,0,(CLOSED if c else 0)|fl)
def A(cx,cy,r,a0=0,a1=360,w=.9,ry=None,step=9,fl=0):
    ry=r if ry is None else ry; full=abs(a1-a0)>=360; n=max(3,int(round(abs(a1-a0)/step))); P=[(cx+r*math.cos(R(a0+(a1-a0)*i/n)),cy+ry*math.sin(R(a0+(a1-a0)*i/n)),w) for i in range(n+(0 if full else 1))]
    return S(P,STROKE,0,0,(CLOSED if full else 0)|fl)
def V(*p,w=.9,c=False):
    """smooth curve through the points; a third value 1 marks a corner"""
    q=[(float(z[0]),float(z[1]),w,len(z)>2 and z[2]==1) for z in p]; return S(closed_crom(q) if c else crom(q),STROKE,0,0,CLOSED if c else 0)
def D(x,y,r): return S([(float(x),float(y),float(r))],DOT)
def F(*polys,fl=0): return [S([(float(x),float(y),1.0) for x,y in p],FILL,0,0,(NEWGRP if i==0 else 0)|fl) for i,p in enumerate(polys)]
def star(cx,cy,r,rot=0,n=3,w=.55): return [L((cx-r*math.cos(R(rot+180*k/n)),cy-r*math.sin(R(rot+180*k/n))),(cx+r*math.cos(R(rot+180*k/n)),cy+r*math.sin(R(rot+180*k/n))),w=w) for k in range(n)]
def mir(ss,cx): return [S([(2*cx-x,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def flip(ss,cy): return [S([(x,2*cy-y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def turn(ss,cx,cy): return flip(mir(ss,cx),cy)
def rot(ss,a,cx,cy): c,s=math.cos(R(a)),math.sin(R(a)); return [S([(cx+(x-cx)*c-(y-cy)*s,cy+(x-cx)*s+(y-cy)*c,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def mv(ss,dx=0,dy=0,k=1.0): return [S([(x*k+dx,y*k+dy,w*(k if q.kind==DOT else 1)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def flat(*a):
    o=[]
    for x in a: o+=x if isinstance(x,list) else [x]
    return o
G={}
def put(c,*parts,adv=None,side=64):
    ss=flat(*parts); b=bbox(ss)
    if adv is None: dx=side-b[0]; adv=b[2]-b[0]+2*side; ss=mv(ss,dx)
    G[c]=(adv,ss)
# =============================================================== 1. symbols
# ---- symbols for delete: checkers painted square by square
def checker(nx,ny,x0,y0,dx,dy,first):
    return [q for j in range(ny) for i in range(nx) if (i+j)%2==first for q in F([(x0+i*dx-2,y0-j*dy+2),(x0+(i+1)*dx+2,y0-j*dy+2),(x0+(i+1)*dx+2,y0-(j+1)*dy-2),(x0+i*dx-2,y0-(j+1)*dy-2)],fl=PLAIN)]
put(0x2427,checker(5,5,0,560,96,96,0)); put(0x2428,checker(5,7,0,680,96,96,1)); put(0x2429,checker(4,8,0,760,150,102,0))
put(0x2B96,L((0,60),(620,60)),L((0,230),(620,230)),V((310,500),(170,640),(20,560),(20,440),(170,360),(310,500),(450,640),(600,560),(600,440),(450,360),(310,500),w=.8))
wig=[V((20,640),(120,690),(270,680),(320,610),(250,545),(90,520),(30,465),(90,410),(240,385),(275,330),(215,285),(130,265),(130,205),w=1.0),D(150,85,62)]
put(0x2E60,wig); put(0x2E61,turn(wig,160,250))
par=[V((300,840),(170,700),(120,560),(108,430)),A(105,350,78,w=.8),V((108,270),(120,140),(170,0),(300,-140))]
put(0x2E62,par); put(0x2E63,mir(par,200))
# ---- asteroids
a=.72; sm=.5
put(0x1CEC0,V((160,700,1),(205,620),(130,500),(160,350),(350,262),(540,350),(570,500),(495,620),(540,700,1),w=a),L((150,700),(550,700),w=a),L((350,262),(350,-20),w=a),L((190,120),(510,120),w=a))
put(0x1CEC1,V((30,110,1),(34,300),(130,480),(350,560),(570,480),(666,300),(670,110,1),w=a),L((26,110),(674,110),w=a),star(350,315,128,0,w=.55))
put(0x1CEC2,L((250,-20),(250,440),w=a),V((250,440),(262,570),(340,680),(470,700),(560,630),(580,540),w=a),A(505,540,76,w=.62),V((40,560),(150,545),(225,470),(250,360),w=a),V((250,170),(275,290),(350,350),(440,362),w=a),L((60,130),(440,130),w=a))
put(0x1CEC3,V((20,210,1),(190,345),(350,380),(510,345),(680,210,1),(510,75),(350,40),(190,75),(20,210,1),w=a),A(350,210,112,w=.62),D(350,210,44),star(350,585,124,0))
put(0x1CEC4,V((350,440,1),(245,330),(232,215),(320,85),(450,-20),w=a),V((350,440,1),(455,330),(468,215),(380,85),(250,-20),w=a),star(350,600,116,0))
leaf=V((330,455,1),(250,560),(70,545,1),(160,440),(330,440,1),w=.62)
put(0x1CEC5,L((350,-20),(350,470),w=a),star(350,150,190,0,4,w=.58)[:1],star(350,150,150,45,2,w=.55),V((350,455,1),(278,590),(350,740,1),(422,590),(350,455,1),w=.62),leaf,mir([leaf],350))
put(0x1CEC6,V((222,455,1),(222,230),(270,90),(350,50),(430,90),(478,230),(478,455,1),w=a),V((90,580),(130,480),(222,440),(310,470),(350,540,1),w=a),V((610,580),(570,480),(478,440),(390,470),(350,540,1),w=a),L((350,50),(350,-40),w=a),star(350,665,108,0))
put(0x1CEC7,star(180,600,112,0,w=.5),V((215,300),(140,345),(165,425),(250,415),(290,300),(350,170),(480,110),(620,170),(675,330),w=a),V((420,215),(440,420),(530,560),(680,610),w=a),L((130,345),(20,350),(75,300),(35,215),(108,222),(100,120),(165,138),(175,55),(225,10),w=.5))
put(0x1CEC8,V((350,395,1),(275,490),(160,485),(95,385),(150,235),(350,-10,1),(550,235),(605,385),(540,485),(425,490),(350,395,1),w=a),star(350,600,122,90))
put(0x1CEC9,V((48,10,1),(20,160),(70,290),(180,330),(280,322),(400,410),(530,425),(640,350),(676,190),(645,10,1),w=a),L((40,10),(652,10),w=a),star(350,590,118,0))
put(0x1CECA,V((20,400),(60,500),(170,540),(280,480),(400,395),(500,420),(560,530),w=a),V((410,665),(505,630),(560,530),w=a),V((560,530),(600,640),(690,672),w=a),star(190,165,128,90))
put(0x1CECB,L((350,-20),(350,720),w=a),L((220,590),(480,590),w=a),L((165,175),(535,175),w=.6),star(350,175,140,45,2,w=.55))
put(0x1CECC,A(350,185,200,w=a),star(350,185,196,0,4,w=.42),star(350,585,112,0))
put(0x1CECD,V((350,540,1),(250,600),(120,570),(35,430),(40,260),(130,80),(250,-5),(350,45,1),(450,-5),(570,80),(660,260),(665,430),(580,570),(450,600),(350,540,1),w=a),V((350,540),(370,640),(440,720),w=.6),star(350,295,138,90))
put(0x1CECE,L((250,-10),(250,680),w=a),L((120,550),(250,690),(380,550),w=a),L((20,0),(550,545),(550,30),w=a),star(550,110,128,0,4,w=.45))
put(0x1CECF,V((110,560,1),(30,400),(40,190),(170,20),(350,-40),(530,20),(660,190),(670,400),(590,560,1),(585,400),(510,240),(350,170),(190,240),(115,400),(110,560,1),w=a),star(350,470,168,0,w=.6))
put(0x1CED0,L((40,-20),(40,690),(290,690),w=a),V((290,690,1),(205,520),(195,425),(290,365),(385,425),(375,520),(290,690,1),w=a),L((190,480),(390,480),w=.5),L((455,480),(700,480),w=.6),L((450,560),(665,655),w=.6),L((450,400),(665,305),w=.6))
put(0x1CED2,A(120,560,108,w=a),A(560,560,108,w=a),A(340,160,108,w=a))
put(0x1CED3,V((60,690,1),(230,650),(330,450),(250,250),(70,180,1),(170,290),(205,450),(165,590),(60,690,1),w=a),L((60,180),(620,180),w=a),L((470,340),(470,20),w=a))
put(0x1CED4,L((90,250),(610,250),(610,520),(90,520),w=a,c=True),A(350,525,150,w=a),L((350,250),(350,-40),w=a),L((200,100),(500,100),w=a))
# ---- nested roots: one tick, then one V for every root sign
def root(n):
    P=[(20,400),(100,490)]; x=100
    for i in range(n): P+=[(x+125,10),(x+285,490 if i<n-1 else 0)]; x+=285
    P[-1]=(x+30,690); return L(*P,w=.8)
put(0x1CEDD,root(2)); put(0x1CEDE,root(3)); put(0x1CEDF,root(4))
# ---- geomantic figures: four rows of one or two points
for i in range(16):
    put(0x1CEE0+i,[D(x,640-195*r,57) for r in range(4) for x in ((240,) if i>>(3-r)&1 else (115,365))],adv=480)
put(0x1CEF0,A(330,340,150,w=.8),L((40,340),(620,340),w=.8))
put(0x1CEF1,A(210,240,150,180,360,w=.8)); put(0x1CEF2,A(210,430,150,180,0,w=.8)); put(0x1CEF3,A(210,430,150,180,0,w=.8),A(210,240,150,180,360,w=.8))
put(0x1CEF4,L((70,600),(70,-90),w=.8),A(215,600,145,180,360,w=.8)); put(0x1CEF5,A(230,660,136,90,270,w=.8),L((230,524),(230,-90),w=.8))
arc=lambda k=1.0:[(350+ (x-350)*k,100+(y-100)*k) for x,y in ((40,420),(130,490),(235,528),(350,542),(465,528),(570,490),(660,420))]
put(0x1CEF6,L((350,90),(36,418),w=.8),L((350,90),(664,418),w=.8),V(*arc(),w=.8),L((40,418),(660,418),w=.8))
put(0x1CEF7,L((350,90),(36,418),w=.8),L((350,90),(664,418),w=.8),V(*arc(),w=.7),V(*arc(.76),w=.7))
put(0x1CEF8,L((350,90),(36,418),(664,418),w=.8,c=True),[D(x,y,30) for x,y in ((95,512),(195,566),(298,592),(402,592),(505,566),(605,512))])
ang=[L((507,520),(40,110),(630,110),w=.8)]
put(0x1CEF9,ang,A(40,110,365,0,41,w=.6),A(40,110,480,0,41,w=.6))
put(0x1CEFA,ang,V((352,384),(338,290),(375,190),(480,110),w=.65)); put(0x1CEFB,ang,V((315,352),(300,260),(335,175),(430,110),w=.6),V((425,448),(405,310),(445,200),(570,110),w=.6))
put(0x1CEFC,L((50,600),(245,80),(440,600),w=.85)); put(0x1CEFD,V((40,90),(140,270),(235,390),(330,435),(425,390),(520,270),(620,90),w=.85))
# ---- Leibniz
g=.8
def small_s(cx,cy,k=1.0): return V((cx+88*k,cy+118*k),(cx+15*k,cy+150*k),(cx-72*k,cy+112*k),(cx-58*k,cy+38*k),(cx+30*k,cy-8*k),(cx+82*k,cy-72*k),(cx+20*k,cy-148*k),(cx-92*k,cy-122*k),w=.72)
def small_p(cx,cy): return [L((cx-78,cy+140),(cx-78,cy-230),w=.72),V((cx-78,cy+80),(cx+10,cy+142),(cx+92,cy+80),(cx+92,cy-50),(cx+10,cy-128),(cx-78,cy-70),w=.72)]
put(0x1DB00,L((60,0),(60,460),(480,460),(480,0),w=g))
put(0x1DB01,L((40,0),(40,460),(600,460),(600,0),w=g),L((170,460),(170,0),w=g),L((470,460),(470,0),w=g))
put(0x1DB02,L((40,0),(40,500),(480,500),(480,0),w=g),small_s(260,210))
gt=L((60,-90),(60,460),(480,460),(480,190),w=g); put(0x1DB03,gt); put(0x1DB04,mir([gt],270))
gp=L((30,-130),(30,520),(520,520),(520,240),w=g); put(0x1DB05,gp,small_p(275,245)); put(0x1DB06,mir([gp],275),small_p(275,245))
put(0x1DB07,L((40,60),(40,660),(360,660),(360,430),w=g),L((205,60),(205,330),(520,330),(520,-150),w=g))
ob=L((440,500),(60,500),(60,190),(860,190),w=g); put(0x1DB08,ob); put(0x1DB09,mir([ob],460))
put(0x1DB0A,L((40,470),(840,470),w=g),L((40,190),(440,190),w=g)); put(0x1DB0B,L((40,470),(440,470),w=g),L((40,190),(840,190),w=g))
box=[L((270,500),(270,200),(990,200),w=g),L((750,500),(750,200),w=g)]; topl=L((40,500),(750,500),w=g); topc=V((35,670),(45,560),(130,505),(270,500),(750,500),w=g)
topc=S(crom([(35,670,g,0),(45,565,g,0),(130,507,g,0),(270,500,g,1),(750,500,g,1)]),STROKE); hook=V((750,200,1),(745,20),(660,-70),(560,-45),w=g)
put(0x1DB0C,topl,box); put(0x1DB0D,topc,box); put(0x1DB0E,topl,box,hook); put(0x1DB0F,topc,box,hook)
put(0x1DB10,V((50,560),(130,610),(250,570),(400,430),(550,300),(690,310),(760,440),(690,580),(550,590),(400,460),(250,320),(130,280),(50,330),w=.85))
cong=V((300,265),(180,250),(60,330),(50,500),(170,640),(330,620),(470,480),(610,320),(760,330),(820,470),(730,620),(590,610),(480,480),(440,280),(500,90),(620,60),w=.85)
put(0x1DB11,cong); put(0x1DB12,cong,L((475,880),(475,-20),w=.7))
c2=V((130,680),(55,560),(75,410),(190,290),(330,170),(330,40),(230,-20),(130,40),(130,170),(270,290),(385,410),(405,560),(330,690),w=.85)
put(0x1DB13,c2); put(0x1DB14,flip([c2],335)); put(0x1DB15,c2,L((-90,232),(550,232),w=.8)); put(0x1DB16,c2,L((-90,232),(550,232),w=.8),L((230,760),(230,-60),w=.7))
isz=V((165,110),(55,190),(60,370),(180,470),(320,420),(440,270),(580,150),(710,200),(735,360),(630,470),w=.85)       # inverted lazy S
put(0x1DB17,L((-70,560),(-70,-20),w=g),L((860,560),(860,-20),w=g),mv([isz],0,60),L((20,20),(770,20),w=g))
put(0x1DB18,mv([isz],0,330),flip(mv([isz],0,-30),250))
half=V((130,200),(45,130),(70,20),(200,-30),(320,40),(350,170),(260,340),(190,500),(250,650),(380,680),(470,590),(482,430),w=.85); put(0x1DB19,half,mir([half],482))
put(0x1DB1A,V((20,250),(90,390),(190,430),(290,330),(390,190),(490,170),(580,290),(680,420),(780,430),(870,310),(960,180),(1040,190),(1110,310),w=.85))
put(0x1DB1B,isz,L((400,740),(400,-110),w=.8))
put(0x1DB1C,V((490,640),(430,720),(320,700),(280,570),(300,350),(310,130),(270,-60),(160,-120),(70,-60),w=.9),L((130,330),(470,330),w=.9))
# ---- enclosed, astronomy, alchemy
put(0x1F1AE,A(380,350,330,w=.72),L((50,350),(710,350),w=.72),L((380,350),(380,20),w=.72))
b=.95
arcp=V((350,330),(345,470),(290,570),(200,600),(110,560),(75,460),w=b)
put(0x1F777,L((140,330),(560,330),(560,30),(140,30),w=b,c=True),arcp,mir([arcp],350))
put(0x1F778,A(380,370,345,180,0,w=b),L((380,715),(380,180),w=b),L((250,280),(510,280),w=b),A(380,85,96,w=.8),L((120,450),(35,370),(30,500),w=.8),mir([L((120,450),(35,370),(30,500),w=.8)],380))
put(0x1F779,V((45,560),(75,680),(190,700),(290,610),(230,480),(110,420),(80,310),(150,230),(240,260),(320,340),(420,290),(430,180),(330,110),(230,80),(210,-10),w=b),star(560,640,120,0,w=.7))
lyre=V((30,560),(40,670),(130,690),(180,600),(110,460),(75,300),(140,90),(350,20),w=.85)
put(0x1F77A,lyre,mir([lyre],350),L((165,580),(535,580),w=.7),*[L((x,580),(x,190),w=.5) for x in (265,350,435)],L((90,190),(610,190),w=.7))
# ---- geometry
dl=[(350+360*math.cos(R(t)),350+360*math.sin(R(t))) for t in range(96,265,6)]; dl=[(min(x,312),y) for x,y in dl]
put(0x1F7DA,F(dl),mir(F([p for p in dl][::-1]),350))
put(0x1F7DB,A(400,350,400,w=.45),A(400,350,318,w=.45),D(400,350,112))
q=.66
put(0x1F7F1,A(360,350,330,w=q),L((285,668),(285,32),w=q),L((435,668),(435,32),w=q),L((32,350),(688,350),w=q))
put(0x1F7F2,A(360,350,330,w=q),A(360,350,170,w=q),L((40,430),(680,430),w=q),L((40,270),(680,270),w=q))
hd=[(360+212*math.cos(R(t)),350+212*math.sin(R(t))) for t in range(-135,46,9)]; put(0x1F7F3,A(360,350,330,w=q),F(hd[::-1]))
put(0x1F7F4,A(350,350,320,90,270,w=q),L((350,680),(350,20),w=q)); put(0x1F7F5,A(70,350,320,-90,90,w=q),L((70,680),(70,20),w=q))
put(0x1F7F6,L((40,700),(530,700),(530,210),(40,210),w=q,c=True),L((215,525),(705,525),(705,35),(215,35),w=q,c=True),L((40,700),(215,525),w=q),L((530,700),(705,525),w=q),L((530,210),(705,35),w=q),L((40,210),(215,35),w=q))
put(0x1F7F7,L((40,525),(530,525),(530,35),(40,35),w=q,c=True),L((40,525),(215,700),(705,700),(705,210),(530,35),w=q),L((530,525),(705,700),w=q))
put(0x1F7F8,L((40,240),(560,240),(560,500),(40,500),w=q,c=True),L((300,240),(300,500),w=q)); put(0x1F7F9,L((40,90),(300,90),(300,610),(40,610),w=q,c=True),L((40,350),(300,350),w=q))
sq=L((40,50),(640,50),(640,650),(40,650),w=q,c=True); mh=L((40,350),(640,350),w=q)
put(0x1F7FA,sq,mh,L((340,350),(340,50),w=q)); put(0x1F7FB,sq,mh,L((340,650),(340,350),w=q)); put(0x1F7FC,sq,mh,L((340,650),(340,50),w=q))
tri=L((40,160),(720,160),(40,500),w=q,c=True); put(0x1F7FD,tri); put(0x1F7FE,mir([tri],380)); put(0x1F7FF,L((40,170),(500,170),(720,530),(260,530),w=q,c=True))
# ---- arrows
h=1.5; put(0x1F8B2,V((230,40),(110,90),(80,220),(150,340),(290,385),(560,385),w=h),L((430,590),(640,385),(430,180),w=h))
put(0x1F8B3,F([(210,720),(210,450),(60,450),(340,165),(620,450),(470,450),(470,720)][::-1]),F([(80,80),(600,80),(600,-20),(80,-20)]))
def neg(a):
    P=[(100,350),(330,590),(420,500),(335,412),(620,412),(620,288),(335,288),(420,200),(330,110)]      # a white arrow pointing left
    c,s=round(math.cos(R(a))),round(math.sin(R(a))); Q=[(350+(x-350)*c-(y-350)*s,350+(x-350)*s+(y-350)*c) for x,y in P]
    if sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(Q,Q[1:]+Q[:1]))>0: Q=Q[::-1]
    return F([(10,10),(690,10),(690,690),(10,690)],Q)
for i,a_ in enumerate((0,-90,180,90)): put(0x1F8B4+i,neg(a_))
bar=[L((50,350),(690,350),w=.7),L((250,540),(50,350),(250,160),w=.7),L((690,500),(690,200),w=.7)]                       # left arrow from bar, turned for the four corners
for i,a_ in enumerate((-45,-135,135,45)): put(0x1F8B8+i,rot(bar,a_,370,350))
down=[L((330,740),(330,-40),w=.6),L((210,110),(330,-50),(450,110),w=.6)]; sidea=[L((330,420),(50,420),w=.6),L((180,540),(40,420),(180,300),w=.6)]
put(0x1F8C0,down,sidea); put(0x1F8C1,mir(down+sidea,330))
W_=1040; e=.5
def ar(x0,x1,y,up=1,dn=1,s=120): # arrow or harpoon ending at x1
    d=1 if x1>x0 else -1; o=[L((x0,y),(x1,y),w=e)]
    if up and dn: o.append(L((x1-d*s*1.15,y+s),(x1,y),(x1-d*s*1.15,y-s),w=e))
    elif up: o.append(L((x1,y),(x1-d*s*1.35,y+s),w=e))
    else: o.append(L((x1,y),(x1-d*s*1.35,y-s),w=e))
    return o
put(0x1F8D0,ar(0,W_,470,s=105),ar(W_,0,230,s=105)); put(0x1F8D1,ar(0,W_,420,1,0),ar(W_,0,280,0,1))
put(0x1F8D2,ar(0,W_,420,1,0),ar(770,270,280,0,1)); put(0x1F8D3,ar(270,770,420,1,0),ar(W_,0,280,0,1))
put(0x1F8D4,ar(W_,0,420,1,0),ar(270,770,280,0,1)); put(0x1F8D5,ar(770,270,420,1,0),ar(0,W_,280,0,1))
put(0x1F8D6,ar(0,W_,350),L((370,510),(690,190),w=e),L((370,190),(690,510),w=e)); put(0x1F8D7,ar(0,W_,350),L((420,170),(530,530),w=e),L((530,170),(640,530),w=e))
put(0x1F8D8,L((0,470),(W_,470),w=e),L((138,590),(0,470),(138,350),w=e),L((W_-138,590),(W_,470),(W_-138,350),w=e),V((520,470,1),(395,330),(360,180),(420,40),(520,0),(620,40),(680,180),(645,330),(520,470,1),w=e))
SYMS=set(G)
# =============================================================== 2. terminal graphics
T={}
def raw(name):
    r=read_skb(O+f'raw_{name}.skb'); return {c:[[(p[0],p[1]) for p in q.p] for q in unpack(d)[1] if q.kind==FILL] for c,d in r.items()}
FX=raw('xfLeg')
def edge(P,o=3):
    """a piece that touches the side of its cell reaches a hair over it, so that neighbours join"""
    return [(-o if x<=1 else CW+o if x>=CW-1 else x, BOT-o if y<=BOT+1 else TOP+o if y>=TOP-1 else y) for x,y in P]
BLOCKS_=set(range(0x1CE1A,0x1CE51))|set(range(0x1CE90,0x1CEB0))|{0x1CEB3,0x1CE03,0x1CE04,0x1CE05,0x1CE07,0x1FBCE,0x1FBCF}|set(range(0x1FBE4,0x1FBF0))|{0x1CC8D,0x1CC8E,0x1CC8F,0x1CC8B,0x1CC80,0x1CC81,0x1CC82,0x1CC83}|set(range(0x1CDF1,0x1CDF5))
def tl(*p,w=.42): return S([(float(x),float(y),w) for x,y in p],STROKE,1,1,RAW|PLAIN|NOLIM)      # the line of the light box drawing characters
LINES={}
ov=8; cx=CW/2
LINES[0x1CC1B]=[tl((-ov,MID),(CW,MID),(CW,TOP+ov))]; LINES[0x1CC1C]=[tl((-ov,MID),(CW,MID),(CW,BOT-ov))]
LINES[0x1CC1D]=[tl((CW+ov,TOP),(0,TOP),(0,MID))]; LINES[0x1CC1E]=[tl((0,MID),(0,BOT),(CW+ov,BOT))]
dd=70
LINES[0x1CC1F]=[tl((-ov,BOT+dd*2),(CW-dd,TOP+ov)),tl((dd,BOT-ov),(CW+ov,TOP-dd*2))]; LINES[0x1CC20]=[tl((-ov,TOP-dd*2),(CW-dd,BOT-ov)),tl((dd,TOP+ov),(CW+ov,BOT+dd*2))]
LINES[0x1CE09]=[tl((-ov,MID-40),(cx,TOP),(CW+ov,MID-40)),tl((-ov,BOT-ov),(cx,MID+40-20),(CW+ov,BOT-ov))]; LINES[0x1CE0A]=[tl((-ov,TOP+ov),(cx,MID-20),(CW+ov,TOP+ov)),tl((-ov,MID+40),(cx,BOT),(CW+ov,MID+40))]
LINES[0x1CE0D]=[tl((12,MID),(185,MID)),tl((412,MID),(585,MID))]; LINES[0x1CE0E]=[tl((212,MID),(385,MID))]
tk=(TOP-BOT)*.28; T1,T2,T3=.275*CW,.61*CW,.94*CW      # over two cells the three ticks stand two thirds of a cell apart, so they fall on .61, 1.275 and 1.94
hz=tl((-ov,MID),(CW+ov,MID)); tick=lambda x: tl((x,MID),(x,MID-tk))
LINES[0x1CE0F]=[tl((-ov,MID),(T3,MID),(T3,MID-tk))]; LINES[0x1CE10]=[hz,tick(T2)]; LINES[0x1CE11]=[hz,tick(T1),tick(T3)]; LINES[0x1CE12]=[hz,tick(T1),tick(T2),tick(T3)]
vt=tl((cx,TOP+ov),(cx,BOT-ov)); side_=lambda t: tl((cx-200,TOP-t*(TOP-BOT)),(cx,TOP-t*(TOP-BOT)))
LINES[0x1CE13]=[vt,side_(.39)]; LINES[0x1CE14]=[vt,side_(.06),side_(.725)]; LINES[0x1CE15]=[vt,side_(.06),side_(.39),side_(.725)]
LINES[0x1CE16]=[tl((CW+ov,TOP),(cx,TOP),(cx,BOT-ov))]; LINES[0x1CE17]=[tl((cx,TOP+ov),(cx,BOT),(CW+ov,BOT))]; LINES[0x1CE18]=[tl((-ov,TOP),(cx,TOP),(cx,BOT-ov))]; LINES[0x1CE19]=[tl((cx,TOP+ov),(cx,BOT),(-ov,BOT))]
P4={'UPPER LEFT':(0,TOP),'UPPER CENTRE':(cx,TOP),'UPPER RIGHT':(CW,TOP),'MIDDLE LEFT':(0,MID),'MIDDLE CENTRE':(cx,MID),'MIDDLE RIGHT':(CW,MID),'LOWER LEFT':(0,BOT),'LOWER CENTRE':(cx,BOT),'LOWER RIGHT':(CW,BOT)}
def far(p,q,o=8):
    d=math.hypot(q[0]-p[0],q[1]-p[1]); return (q[0]+(q[0]-p[0])*o/d,q[1]+(q[1]-p[1])*o/d)
for c in range(0x1FBD0,0x1FBE0):       # box drawings light diagonal A TO B [TO C]
    n=NAME[c].replace('BOX DRAWINGS LIGHT DIAGONAL ',''); pt=[P4[z] for z in re.split(r' TO ',n)]; pt[0]=far(pt[1],pt[0]); pt[-1]=far(pt[-2],pt[-1]); LINES[c]=[tl(*pt)]
for c,ps in FX.items():
    if c in LINES: T[c]=(CW,LINES[c],'line'); continue
    pl=c in BLOCKS_; T[c]=(CW,F(*[edge(P) if pl else P for P in ps],fl=PLAIN if pl else 0),'block' if pl else 'sprite')
CH=raw('xfChess')
for c,ps in CH.items(): T[c]=(600,F(*ps),'sprite')
# =============================================================== 3. Arabic letters whose dots had run together, musical signs
SC=read_skb(O+'premend/sk_xScheh.skb') if __import__('os').path.exists(O+'premend/sk_xScheh.skb') else read_skb(O+'sk_xScheh.skb'); RS=raw('xScheh'); AX={}
def dots_from(c):
    """the letter as traced, with every dot of the source outline drawn as a dot"""
    adv,ss=unpack(SC[c]); d=[]
    for P in RS[c]:
        X=[x for x,_ in P]; Y=[y for _,y in P]; w,h_=max(X)-min(X),max(Y)-min(Y)
        if w<175 and h_<175 and .6<w/h_<1.7: d.append(((max(X)+min(X))/2,(max(Y)+min(Y))/2,min(w,h_)*.48))
    keep=[q for q in ss if not any(all(abs(p[0]-x)<r*1.7 and abs(p[1]-y)<r*1.7 or any(abs(p[0]-u)<s*1.7 and abs(p[1]-v)<s*1.7 for u,v,s in d) for p in q.p) for x,y,r in d)]
    return adv,keep+[D(*z) for z in d]
for c in (0x10EC2,0x10EC3,0x10EC4,0x10EC5,0x10EC7): AX[c]=dots_from(c)
# =============================================================== 5. people
def people():
    """Noto's monochrome emoji uses one drawing for each of these groups (two men, two women, a man and a woman; prince, princess, person with crown; ...). Hair, beards and skirts drawn here tell them apart."""
    sk=read_skb(O+'sk_NotoEmoji.skb'); cm=cmap('NotoEmoji'); g=lambda c: unpack(sk[cm[c]]); PE={}
    P_=lambda *p: F([(x,y) for x,y in p]); sm=lambda *p: F([(x,y) for x,y,_ in crom([(x,y,1.0,0) for x,y in p]+[(*p[0],1.0,0)])])
    short=sm((92,425),(112,500),(165,562),(240,604),(322,618),(402,604),(470,565),(520,508),(552,430),(470,470),(330,482),(180,468))
    long_=sm((-6,96),(8,220),(18,350),(56,478),(140,580),(235,636),(330,650),(430,632),(515,575),(585,472),(618,350),(612,236),(556,238),(540,350),(505,430),(430,505),(300,440),(130,405),(106,330),(104,210),(76,104))
    a,b=g(0x1F46B); R_=lambda q: mir(q,642)
    PE[0x1F46B]=(a,b+short+R_(long_)); PE[0x1F46C]=(a,b+short+R_(short)); PE[0x1F46D]=(a,b+long_+R_(long_))
    a,b=g(0x1F478); lock=sm((322,400),(268,380),(232,290),(226,170),(240,40),(262,-30),(330,10),(352,120),(352,260),(372,350),(420,392))
    PE[0x1FAC5]=(a,b); PE[0x1F478]=(a,b+lock+mir(lock,643)); PE[0x1F934]=(a,b+P_((316,405),(312,235),(350,228),(372,318),(440,352),(560,362),(640,364),(720,362),(840,352),(908,318),(932,228),(972,235),(968,405)))
    a,b=g(0x1F385); face=[q for q in b if not(q.kind==STROKE and 440<bbox([q])[0] and bbox([q])[2]<780 and 120<bbox([q])[1] and bbox([q])[3]<250)]
    beard=F([(275,280),(330,222),(420,196),(480,246),(560,268),(640,238),(720,268),(800,246),(860,196),(900,214),(925,262),(930,130),(880,10),(780,-70),(640,-100),(500,-70),(390,10),(300,130)][::-1],[(525,160),(640,136),(755,160),(705,98),(640,82),(575,98)])
    curl=sm((300,470),(238,440),(205,330),(212,200),(190,90),(232,20),(330,40),(338,180),(332,320),(352,440)); PE[0x1F385]=(a,face+beard); PE[0x1F936]=(a,b+curl+sm((905,170),(960,120),(1000,40),(950,-10),(890,30),(880,120)))
    a,b=g(0x1F483); PE[0x1F57A]=(a,b+sm((352,548),(384,640),(468,716),(597,760),(705,726),(792,640),(770,560),(650,612),(520,604),(425,556)))
    PE[0x1F483]=(a,b+[V((375,95),(450,30),(530,92),(612,18),(700,82),(785,8),(868,62),(935,-8),w=.8),V((400,215),(478,150),(560,208),(640,140),(724,200),(806,128),(900,176),w=.8)])
    a,b=g(0x1F930); PE[0x1FAC4]=(a,b); PE[0x1F930]=(a,b+sm((600,850),(730,868),(850,790),(908,660),(922,510),(985,400),(900,392),(790,420),(742,470),(790,600),(760,740)))
    PE[0x1FAC3]=(a,b+sm((398,610),(352,500),(356,392),(410,322),(492,352),(560,420),(560,500),(470,560)))
    return PE
# =============================================================== 4. Znamenny neumes
ZN='NotoZnamennyMusicalNotation'
def split(ss):
    """groups of strokes: a painted patch and its holes stay together"""
    o=[]; i=0
    while i<len(ss):
        j=i+1
        if ss[i].kind==FILL:
            while j<len(ss) and ss[j].kind==FILL and not ss[j].fl&NEWGRP: j+=1
        o.append(ss[i:j]); i=j
    return o
def neumes(sk):
    """dots under a stroke run parallel to it, below and to the right; dots after a sign climb to the right, as in the neumes that the source font draws correctly"""
    cm=cmap(ZN); g=lambda c: unpack(sk[cm[c]]); ss=lambda c: g(c)[1]; Z={}; pt=lambda c: split(ss(c))
    near=lambda q,x0,x1: x0<=(bbox(q)[0]+bbox(q)[2])/2<=x1
    d0=ss(0x1CF30); b=bbox(d0); dot=lambda x,y: mv(d0,x-(b[0]+b[2])/2,y-(b[1]+b[3])/2)
    one=lambda dx=0,dy=0: dot(300+dx,165+dy); two=lambda dx=0,dy=0: dot(254+dx,105+dy)+dot(383+dx,195+dy); three=lambda dx=0,dy=0: dot(216+dx,65+dy)+dot(340+dx,145+dy)+dot(464+dx,225+dy)
    star_=[q for p in pt(0x1CF75) for q in p if not bbox(p)[2]-bbox(p)[0]>400]
    def new(c,adv,*parts): Z[c]=(adv,flat(*parts))
    A_=lambda c: g(c)[0]
    new(0x1CF76,600,ss(0x1CF75),two()); new(0x1CF77,600,ss(0x1CF75),three()); new(0x1CF78,600,ss(0x1CF54),two())
    new(0x1CF7A,600,ss(0x1CF79),two()); new(0x1CF7B,600,ss(0x1CF79),three())
    long_=[q for p in pt(0x1CF9E) for q in p if not(bbox(p)[2]<215)]; new(0x1CF7C,845,mv(long_,-164,33),two(6,-30))
    S9=ss(0x1CF92); new(0x1CF95,816,S9,one(200)); new(0x1CF97,816,S9,three(200)); new(0x1CF98,816,S9,mv(star_,200),two(200)); new(0x1CF99,816,S9,mv(star_,200),three(200))
    new(0x1CF9D,816,ss(0x1CF9B),two(190)); new(0x1CF9F,A_(0x1CF9E),ss(0x1CF9E),two(164,-33))
    new(0x1CFA6,956,ss(0x1CFA5),two(340)); new(0x1CFA8,739,ss(0x1CFA7),two(123)); new(0x1CFAA,739,ss(0x1CFA9),two(123)); new(0x1CFAB,739,ss(0x1CFA9),three(123))
    new(0x1CFB6,856,ss(0x1CFB5),two(239)); new(0x1CFBA,956,ss(0x1CFB9),two(339)); new(0x1CFBD,956,ss(0x1CFBC),two(339))
    kr=[q for p in pt(0x1CFB8) for q in p if bbox(p)[0]>295]; new(0x1CFBB,966,[q for p in pt(0x1CFA4) for q in p if bbox(p)[2]<460],mv(kr,165))
    # dots that follow a sign
    P=pt(0x1CF58); new(0x1CF59,632,ss(0x1CF58),dot(548,430))
    N=ss(0x1CF5D); rise=[q for p in pt(0x1CF63) for q in p if bbox(p)[0]>210]; rstar=[q for p in pt(0x1CF67) for q in p if bbox(p)[0]>210]; sx,sy=145,92
    ds=lambda n: [q for i in range(n) for q in dot(288+i*sx,190+i*sy)]
    for n in (1,2,3):
        new(0x1CF5F+n,235+n*sx+20,N,ds(n)); new(0x1CF63+n,722+n*sx,N,ds(n),mv(rise,n*sx+12,n*sy)); new(0x1CF67+n,736+n*sx,N,ds(n),mv(rstar,n*sx+12,n*sy))
    L3=pt(0x1CFB3); left=[q for p in L3 for q in p if bbox(p)[2]<500]; right=[q for p in L3 for q in p if bbox(p)[0]>=500]; plain=mv([q for p in pt(0x1CFAF) for q in p if bbox(p)[0]>240],268,163)
    new(0x1CFB0,1000,left,plain); new(0x1CFB1,1150,left,dot(548,430),mv(plain,151,117)); new(0x1CFB4,1180,left,dot(548,430),mv(right,151,117))
    # marks that carried a drawn dotted circle: only the mark stays
    for c in range(0x1CF42,0x1CF47):
        keep=[p for p in pt(c) if not(p[0].kind==FILL and abs(math.hypot((bbox(p)[0]+bbox(p)[2])/2-305,(bbox(p)[1]+bbox(p)[3])/2-252)-219)<30 and max(bbox(p)[2]-bbox(p)[0],bbox(p)[3]-bbox(p)[1])<84)]; Z[c]=(0,flat(*keep))
    return {cm[c]:pack(cm[c],q,adv) for c,(adv,q) in Z.items()},Z
if __name__=='__main__':
    recs=[]
    for c,(adv,ss) in G.items(): recs.append(pack(c,ss,adv))
    for c,(adv,ss,k) in T.items(): recs.append(pack(c,ss,adv))
    for c,(adv,ss) in AX.items(): recs.append(pack(c,ss,adv))
    PE=people(); recs+=[pack(c,ss,adv) for c,(adv,ss) in PE.items()]
    write_skb(O+'sk_xgeo.skb',recs); json.dump({'%d'%c:k for c,(_,_,k) in T.items()}|{'%d'%c:'people' for c in PE}|{'%d'%c:'sign' for c in G}|{'%d'%c:'letter' for c in AX},open(O+'geo_kind.json','w')); print('signs',len(G),'terminal',len(T),'letters',len(AX))
    sk=read_skb(O+f'sk_{ZN}.skb'); new,Z=neumes(sk) if '--neumes' not in sys.argv else ({},{})
    sk.update(new); write_skb(O+f'sk_{ZN}.skb',list(sk.values())); print('neumes',len(new),['%X'%c for c in sorted(Z)])
