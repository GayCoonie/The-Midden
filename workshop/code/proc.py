"""proc.py - glyphs that are better constructed than traced: box drawing, blocks, mosaics, braille, selectors, archaic numerals."""
import math,re
from skb import *
from ucd import *
from derive import Gl,T,densify as _d
CW=600; TOP=950; BOT=-300; MID=(TOP+BOT)/2; H=TOP-BOT     # one terminal cell
def line(p,w=1.0,fl=0,en=0,st=0): return S([(x,y,w) for x,y in p],STROKE,st,en,fl|NOLIM)
def poly(p,new=True): return S([(x,y,1.0) for x,y in p],FILL,0,0,(NEWGRP if new else 0)|PLAIN)
def rect(x0,y0,x1,y1,new=True): return poly([(x0,y0),(x0,y1),(x1,y1),(x1,y0)],new)
# ---------------------------------------------------------------- box drawing
WT={'LIGHT':1,'SINGLE':1,'HEAVY':2,'DOUBLE':3}; DR={'UP':'U','DOWN':'D','LEFT':'L','RIGHT':'R','VERTICAL':'UD','HORIZONTAL':'LR'}
def box(cp):
    n=NAME[cp].replace('BOX DRAWINGS ',''); cx=CW/2; e=8; out=[]
    LW={1:.42,2:1.0}
    if 'DASH' in n:
        k={'DOUBLE':2,'TRIPLE':3,'QUADRUPLE':4}[n.split()[1]]; w=LW[WT[n.split()[0]]]
        for i in range(k):
            a=(i+.16)/k; b=(i+.84)/k
            out.append(line([(a*CW,MID),(b*CW,MID)] if 'HORIZONTAL' in n else [(cx,TOP-a*H),(cx,TOP-b*H)],w,PLAIN,1,1))
        return Gl(CW,out)
    if 'DIAGONAL' in n:
        if 'CROSS' in n or 'UPPER RIGHT TO LOWER LEFT' in n: out.append(line([(CW+e,TOP+e),(-e,BOT-e)],.42,PLAIN,1,1))
        if 'CROSS' in n or 'UPPER LEFT TO LOWER RIGHT' in n: out.append(line([(-e,TOP+e),(CW+e,BOT-e)],.42,PLAIN,1,1))
        return Gl(CW,out)
    end={'U':(cx,TOP+e),'D':(cx,BOT-e),'L':(-e,MID),'R':(CW+e,MID)}
    if 'ARC' in n:
        t=n.split(); a=DR[t[2]]; b=DR[t[4]]; A=end[a];Bp=end[b]; q=[]
        r=CW*.44; ax=0; ay=(1 if a=='U' else -1); bx=(1 if b=='R' else -1)
        q=[A,(cx,MID+ay*r)]+[(cx+bx*r-bx*r*math.cos(math.radians(t_)),MID+ay*r-ay*r*math.sin(math.radians(t_))) for t_ in range(10,90,10)]+[(cx+bx*r,MID),Bp]
        return Gl(CW,[line(q,.42,RAW|PLAIN,1,1)])
    arm={}
    parts=n.split(' AND '); ws=[[WT[w] for w in p.split() if w in WT] for p in parts]; first=ws[0][0] if ws[0] else (ws[1][0] if len(ws)>1 and ws[1] else 1); single=sum(map(len,ws))==1
    for p,w in zip(parts,ws):
        ww=first if single or not w else w[0]
        for d in p.split():
            for a in DR.get(d,''): arm[a]=ww
    def seg(p,w,**k): out.append(line(p,LW[w],RAW|PLAIN,1,1))
    o=46
    light=[a for a in arm if arm[a]<3]; dbl=[a for a in arm if arm[a]==3]
    def pair(a,b,w):
        if arm.get(a)==w and arm.get(b)==w: seg([end[a],end[b]],w); return True
    for w in (1,2):
        done=set()
        if pair('L','R',w): done|=set('LR')
        if pair('U','D',w): done|=set('UD')
        rem=[a for a in arm if arm[a]==w and a not in done]
        if len(rem)==2 and not done and len(arm)==2 and not dbl: seg([end[rem[0]],(cx,MID),end[rem[1]]],w); rem=[]
        for a in rem:
            tgt=(cx,MID)
            if dbl and w==1: # stop at the near rail
                tgt=(cx+(o if a=='R' else -o if a=='L' else 0)*(1 if ('U' in dbl or 'D' in dbl) else -1),MID+(o if a=='U' else -o if a=='D' else 0)*(1 if ('L' in dbl or 'R' in dbl) else -1))
            seg([end[a],tgt],w)
    if dbl:
        h=[a for a in dbl if a in 'LR']; v=[a for a in dbl if a in 'UD']
        for s in (1,-1):
            if h:
                y=MID+s*o; xs=[-e if 'L' in h else None,CW+e if 'R' in h else None]
                side='U' if s>0 else 'D'
                if side in v: # the rail breaks for the crossing pair
                    if 'L' in h: seg([(-e,y),(cx-o,y),(cx-o,end[side][1])],1)
                    if 'R' in h: seg([(CW+e,y),(cx+o,y),(cx+o,end[side][1])],1)
                else:
                    a=-e if 'L' in h else (cx-o if v else cx); b=CW+e if 'R' in h else (cx+o if v else cx)
                    seg([(a,y),(b,y)],1)
            if v:
                x=cx+s*o; side='R' if s>0 else 'L'
                if side in h: pass
                else:
                    a=TOP+e if 'U' in v else (MID+o if h else MID); b=BOT-e if 'D' in v else (MID-o if h else MID); seg([(x,a),(x,b)],1)
    return Gl(CW,out)
# ---------------------------------------------------------------- block elements and mosaics
def cells(cols,rows,on,gap=0):
    out=[]; w=CW/cols; h=H/rows; o=3 if not gap else -gap
    for k in on:
        c=(k-1)%cols; r=(k-1)//cols; out.append(rect(c*w-o,TOP-(r+1)*h-o,(c+1)*w+o,TOP-r*h+o,new=not out if not gap else True))
    return out
def shade(level):
    out=[]; nx,ny=6,12
    for i in range(nx):
        for j in range(ny):
            if level==1 and (i+j)%2: continue
            x=(i+.5)*CW/nx; y=BOT+(j+.5)*H/ny; r={1:20,2:27,3:43}[level]; out.append(S([(x,y,r)],DOT,0,0,PLAIN))
    return out
F8={'ONE EIGHTH':1,'ONE QUARTER':2,'THREE EIGHTHS':3,'HALF':4,'FIVE EIGHTHS':5,'THREE QUARTERS':6,'SEVEN EIGHTHS':7}
def blockel(cp):
    n=NAME[cp]; o=3
    if 'SHADE' in n: return Gl(CW,shade({'LIGHT':1,'MEDIUM':2,'DARK':3}[n.split()[0]]))
    if n=='FULL BLOCK': return Gl(CW,[rect(-o,BOT-o,CW+o,TOP+o)])
    if 'QUADRANT' in n and 'SEPARATED' not in n:
        q=[]; m={'UPPER LEFT':1,'UPPER RIGHT':2,'LOWER LEFT':3,'LOWER RIGHT':4}
        for k,v in m.items():
            if k in n: q.append(v)
        return Gl(CW,cells(2,2,q))
    m=re.match(r'(UPPER|LOWER|LEFT|RIGHT) (.*?) ?BLOCK',n)
    if m and m[2] in F8:
        f=F8[m[2]]/8; s=m[1]
        r={'UPPER':(-o,TOP-H*f,CW+o,TOP+o),'LOWER':(-o,BOT-o,CW+o,BOT+H*f),'LEFT':(-o,BOT-o,CW*f,TOP+o),'RIGHT':(CW*(1-f),BOT-o,CW+o,TOP+o)}[s]; return Gl(CW,[rect(*r)])
def mosaic(cp):
    n=NAME[cp]; m=re.match(r'(SEPARATED )?BLOCK (QUADRANT|SEXTANT|OCTANT)-(\d+)$',n)
    if not m: return None
    c,r={'QUADRANT':(2,2),'SEXTANT':(2,3),'OCTANT':(2,4)}[m[2]]; return Gl(CW,cells(c,r,[int(z) for z in m[3]],16 if m[1] else 0))
def braille(cp):
    b=cp-0x2800; P={0:(0,0),1:(0,1),2:(0,2),3:(1,0),4:(1,1),5:(1,2),6:(0,3),7:(1,3)}
    return Gl(CW,[S([(178+244*P[i][0],700-218*P[i][1],58)],DOT) for i in range(8) if b>>i&1])
# ---------------------------------------------------------------- invisible things, drawn so that a chart can show them
def framed(face,label,adv=0,rows=1):
    """dashed ticket with a name on it; every shaping engine hides these characters in running text"""
    x0,x1,y0,y1=(-880,-60,-80,740) if adv==0 else (60,adv-60,-80,740); out=[]
    P=[(x0,y1),(x1,y1),(x1,y0),(x0,y0),(x0,y1)]
    for a,b in zip(P,P[1:]):
        for i in range(5): out.append(line([(a[0]+(b[0]-a[0])*(i+.14)/5,a[1]+(b[1]-a[1])*(i+.14)/5),(a[0]+(b[0]-a[0])*(i+.80)/5,a[1]+(b[1]-a[1])*(i+.80)/5)],.30,PLAIN,1,1))
    L=label.split('|'); hh=(y1-y0-120)/len(L)
    for j,t in enumerate(L):
        g=face.run([ord(c) for c in t]); b=face.box(g); k=min((x1-x0-150)/(b[2]-b[0]),(hh-44)/(b[3]-b[1])); k=min(k,.9); cx=(x0+x1)/2-(b[0]+b[2])/2*k; cy=y1-60-hh*(j+.5)-(b[1]+b[3])/2*k
        for s in T(g.s,lambda x,y:(x*k+cx,y*k+cy),k): s.p=[(x,y,w*(.52 if s.kind!=DOT else 1)) for x,y,w in s.p]; out.append(s)
    return Gl(adv,out)
def selector(cp,face):
    if 0xfe00<=cp<=0xfe0f: return framed(face,'VS|%d'%(cp-0xfe00+1))
    if 0xe0100<=cp<=0xe01ef: return framed(face,'VS|%d'%(cp-0xe0100+17))
    return framed(face,{0x34f:'CG|J',0x180b:'FVS|1',0x180c:'FVS|2',0x180d:'FVS|3',0x180f:'FVS|4',0x115f:'H|CF',0x1160:'H|JF',0x3164:'H|F',0xffa0:'HW|HF',0x17b4:'KH|AQ',0x17b5:'KH|AA'}[cp])
SELECT=set(range(0xfe00,0xfe10))|set(range(0xe0100,0xe01f0))|{0x34f,0x180b,0x180c,0x180d,0x180f,0x115f,0x1160,0x3164,0xffa0,0x17b4,0x17b5}
# ---------------------------------------------------------------- archaic cuneiform numerals
def rot(p,a,c=(0,0)): s,k=math.sin(a),math.cos(a); return [(c[0]+x*k-y*s,c[1]+x*s+y*k) for x,y in p]
def cone(L,w,c=(0,0),a=0.0,fill=True):
    """the edge of a round stylus pushed in at a slant: flat dark mouth at the left, rounded toe to the right. centred on c"""
    q=[]; n=16
    for i in range(n+1):
        t=math.pi/2-math.pi*i/n; x=L*(1-abs(math.sin(t))**2.3); q.append((x-L/2,w/2*math.copysign(abs(math.sin(t))**.92,math.sin(t))))
    out=[line(rot(q,a,c),.40,PLAIN,1,1)]
    if fill:
        b=min(L*.20,w*.30); lens=[(-L/2,w/2)]+[(-L/2+b*math.sin(math.pi*i/8),w/2-w*i/8) for i in range(1,8)]+[(-L/2,-w/2)]; lens+= [(-L/2-7,-w/2),(-L/2-7,w/2)]
        out.append(poly(rot(lens,a,c)))
    return out
def disc(r,c=(0,0)): return [S([(c[0]+r*math.cos(-t*math.pi/14),c[1]+r*math.sin(-t*math.pi/14),1) for t in range(28)],FILL,0,0,NEWGRP|PLAIN)]
def hole(p,w): return [S([(x,y,w) for x,y in p],CUT)]
def ringcut(r,c,w): return hole([(c[0]+r*math.cos(t*math.pi/14),c[1]+r*math.sin(t*math.pi/14)) for t in range(29)],w)
def wedge(p,q,h=26):
    """a cuneiform wedge from p to q"""
    dx,dy=q[0]-p[0],q[1]-p[1]; l=math.hypot(dx,dy); u=(dx/l,dy/l); n=(-u[1],u[0]); k=min(h*1.3,l*.5)
    return [poly([(p[0]+n[0]*h,p[1]+n[1]*h),(p[0]+u[0]*k,p[1]+u[1]*k),(p[0]-n[0]*h,p[1]-n[1]*h)]),line([p,q],.34,PLAIN,2,1)]
def rays(n,L,w,r,centre=None,a0=math.pi/2):
    out=[]
    for i in range(n): a=a0+2*math.pi*i/n; out+=cone(L,w,(r*math.cos(a),r*math.sin(a)),a+math.pi)
    if centre: out+=disc(centre)
    return out
S1=(300,170); S2=(470,330); R1=76; R2=158     # small and large stylus: cone length x width, disc radius
def flatbox(w,h,dark,c=(0,0)):
    x0,x1,y0,y1=c[0]-w/2,c[0]+w/2,c[1]-h/2,c[1]+h/2
    return [line([(x0,y0),(x0,y1),(x1,y1),(x1,y0),(x0,y0)],.40,PLAIN,1,1)]+[poly([(x0+(x1-x0)*a,y0+(y1-y0)*b),(x0+(x1-x0)*a,y0+(y1-y0)*d_),(x0+(x1-x0)*c_,y0+(y1-y0)*d_),(x0+(x1-x0)*c_,y0+(y1-y0)*b)]) for a,b,c_,d_ in dark]
def ticks(xs,y,s=1): return [w for x in xs for w in wedge((x,y+30*s),(x+66,y+30*s),13)+wedge((x,y-30*s),(x+66,y-30*s),13)]
def sparks(pts): return [w for x,y in pts for w in wedge((x-16,y+10),(x+30,y-12),13)]
def one(k):
    P=math.pi
    hour=lambda L,w: cone(L,w,(0,L/2),-P/2)+cone(L,w,(0,-L/2),P/2)
    D={'N01':lambda:cone(*S1),'N08':lambda:cone(190,150,a=-P/2),'N14':lambda:disc(R1),'N34':lambda:cone(*S2),'N48':lambda:cone(*S2)+disc(R1,(-30,0)),'N45':lambda:disc(R2),'N50':lambda:disc(R2)+ringcut(88,(0,0),9),
    'N01 REVERSED':lambda:cone(*S1,a=P),'N22':lambda:cone(*S1)+disc(R1,(24,0)),'N51':lambda:hour(160,330),'N54':lambda:hour(170,330)+disc(R1),'N56':lambda:disc(R2)+ringcut(66,(0,66),8)+ringcut(66,(0,-66),8),
    'N24':lambda:hour(150,170),'N26':lambda:rays(3,170,170,96),'N28':lambda:rays(4,150,150,112),'N29A':lambda:rays(4,190,190,140),'N29B':lambda:rays(5,180,170,146),'N30A':lambda:rays(4,190,230,140),'N30C':lambda:rays(4,170,210,150,R1),'N30D':lambda:rays(7,130,140,166)+cone(120,80,a=.4),
    'N30E':lambda:rays(6,130,140,166,R1),'N31':lambda:rays(8,110,130,176,R1),'N32':lambda:rays(9,100,130,186,R1),'N33':lambda:rays(10,100,130,200,R1),'N39A':lambda:cone(130,270,a=-P/2),'N39B':lambda:cone(130,270,a=P/2),
    'N02':lambda:cone(*S1)+wedge((-110,0),(190,0),16),'N15':lambda:disc(R1)+hole([(-20,0),(60,0)],11),'N35':lambda:cone(*S2)+wedge((-90,0),(270,0),20),'N06':lambda:cone(*S1)+[line([(-104,y),(110,y)],.26,PLAIN,1,1) for y in(48,16,-16,-48)],
    'N21':lambda:disc(R1,(-50,0))+[line([(26,y),(150,y)],.30,PLAIN,1,1) for y in(48,16,-16,-48)],'N38':lambda:cone(*S2)+[line([(-160,y),(150-abs(y)*.5,y)],.30,PLAIN,1,1) for y in(108,54,0,-54,-108)],
    'N52':lambda:hour(160,330)+[line([(x,140),(x*.75,0),(x,-140)],.34,PLAIN,1,1) for x in(-96,-48,0,48,96)],'N60':lambda:hour(160,330)+disc(R1)+[line([(x,140),(x*.75,0),(x,-140)],.34,PLAIN,1,1) for x in(-100,-54,54,100)],
    'N24A':lambda:hour(150,170)+wedge((-30,30),(130,-56),15),'N40':lambda:cone(130,270,a=-P/2)+wedge((-20,-10),(170,-110),16),'N03':lambda:cone(*S1)+wedge((-20,20),(170,-86),15),'N18':lambda:disc(R1)+wedge((50,-44),(176,-112),20),'N45A':lambda:disc(R2)+wedge((110,-104),(240,-176),24),
    'N24B':lambda:hour(150,170)+[w for x in(-30,30) for w in wedge((x,170),(x,96),13)+wedge((x,-104),(x,-176),13)],'N26B':lambda:rays(3,170,170,96,a0=P)+[w for x in(30,86) for w in wedge((x,190),(x,120),13)+wedge((x,-120),(x,-190),13)],'N28B':lambda:rays(4,150,150,112)+[w for x in(-30,30) for w in wedge((x,216),(x,140),13)+wedge((x,-140),(x,-216),13)],
    'N29AB':lambda:rays(4,190,190,140)+[w for x in(-34,34) for w in wedge((x,260),(x,180),13)+wedge((x,-180),(x,-260),13)],'N41':lambda:cone(130,270,a=-P/2)+[w for x in(-32,32) for w in wedge((x,30),(x,-106),15)],'N04':lambda:cone(*S1)+ticks((-190,70),0),'N19':lambda:disc(R1)+ticks((-130,70),0),
    'N46':lambda:disc(R2)+ticks((-216,150),0),'N36':lambda:cone(*S2)+ticks((-300,150),0,1.4),'N49':lambda:cone(*S2)+disc(R1,(-30,0))+ticks((-300,110),0,1.4),
    'N25':lambda:hour(150,170)+sparks([(-120,20),(0,10),(110,70),(110,-70)]),'N27':lambda:rays(3,170,170,96)+sparks([(-150,90),(0,0),(150,90),(-190,-60)]),'N28C':lambda:rays(4,150,150,112)+sparks([(-150,130),(140,130),(-150,-130),(140,-130)]),'N29AC':lambda:rays(4,190,190,140)+sparks([(-10,150),(130,10),(-190,-130),(20,-120)]),
    'N30AC':lambda:rays(4,190,230,140)+sparks([(0,140),(140,0),(-150,-10),(0,-140)]),'N30CC':lambda:rays(4,170,210,150,R1)+sparks([(-10,160),(160,0),(-170,0),(0,-160)]),'N42A':lambda:cone(130,270,a=-P/2)+sparks([(-190,60),(0,-20),(170,90)]),'N42B':lambda:cone(130,270,a=P/2)+sparks([(-190,0),(0,20),(170,90)]),
    'N05':lambda:cone(*S1)+sparks([(-190,80),(10,0),(170,90),(180,-80)]),'N20':lambda:disc(R1)+hole([(-14,10),(20,-10)],10)+sparks([(-140,60),(140,70),(150,-70)]),'N47':lambda:disc(R2)+hole([(-20,60),(20,44)],13)+hole([(-60,-40),(-20,-56)],13)+sparks([(-220,0),(210,110),(210,-110)]),'N37':lambda:cone(*S2)+sparks([(-40,40),(80,20),(280,130),(280,-130)]),
    'N09':lambda:cone(300,130,a=-P/2)+[line([(-60+i*5,90-i*54),(60-i*5,90-i*54)],.34,PLAIN,1,1) for i in range(4)],'N11':lambda:cone(400,140,a=-P/2)+[line([(-66+i*4,146-i*42),(66-i*4,146-i*42)],.34,PLAIN,1,1) for i in range(7)],'N12':lambda:cone(420,140,a=-P/2)+[line([(-86,166-i*42),(86,166-i*42)],.34,PLAIN,1,1) for i in range(9)],
    'N07A':lambda:cone(330,150,(-20,0))+[line([(-70+i*36,54),(-40+i*36,0),(-70+i*36,-54)],.30,PLAIN,1,1) for i in range(5)]+[line([(130,-60),(150,80),(210,80),(210,20),(150,20)],.32,PLAIN,1,1)],'N07B':lambda:cone(330,150,(-20,0))+[line([(-70+i*36,54),(-40+i*36,0),(-70+i*36,-54)],.30,PLAIN,1,1) for i in range(5)]+[line([(130,60),(150,-80),(210,-80),(210,-20),(150,-20)],.32,PLAIN,1,1)],
    'N01 FLAT':lambda:flatbox(210,150,[(0,0,.32,1)]),'N08 FLAT':lambda:flatbox(150,190,[(0,.66,1,1)]),'N14 FLAT':lambda:[rect(-24,-76,24,76)],'N34 FLAT':lambda:flatbox(300,160,[(0,0,.24,1)]),'N45 FLAT':lambda:[rect(-80,-80,80,80)],'N22 FLAT':lambda:flatbox(300,150,[(0,0,.22,1),(.52,0,.72,1)]),'N51 FLAT':lambda:flatbox(160,330,[(0,.76,1,1),(0,0,1,.24)])+[line([(-80,0),(80,0)],.40,PLAIN,1,1)],
    'N34 FLAT TENU':lambda:flatbox(160,320,[(0,.76,1,1)]),'N04 FLAT':lambda:flatbox(210,150,[(0,0,.32,1)])+ticks((-160,70),0),'N19 FLAT':lambda:[rect(-24,-76,24,76)]+ticks((-84,24),0),'N46 FLAT':lambda:[rect(-80,-80,80,80)]+ticks((-140,76),0),'N36 FLAT':lambda:flatbox(300,160,[(0,0,.24,1)])+ticks((-210,120),0)}
    return D[k]() if k in D else None
SPECIAL={0x12587:lambda:disc(R1,(0,-10))+wedge((-90,110),(-30,40),24)+wedge((40,-70),(90,-150),14),0x12588:lambda:cone(170,170,(0,110),-math.pi/2)+disc(R1,(0,-76)),0x1258a:lambda:cone(200,170,(20,0))+wedge((-190,0),(-90,0),44)+wedge((120,0),(200,0),14),0x1258b:lambda:cone(190,170,(0,-10),-math.pi/2)+wedge((0,200),(0,110),44)+wedge((0,-110),(0,-190),14)}
def buru(): return disc(R1)+wedge((-150,60),(-70,30),30)+wedge((-150,-50),(-70,-30),30)+[line([(60,60),(130,120)],.32,PLAIN,1,1),line([(76,0),(160,10)],.32,PLAIN,1,1),line([(60,-60),(130,-120)],.32,PLAIN,1,1),line([(0,76),(10,150)],.32,PLAIN,1,1),line([(0,-76),(10,-150)],.32,PLAIN,1,1)]
def ban2(): return cone(330,170,(0,-20),-math.pi/2)+wedge((-170,30),(160,30),22)
def ninda(k): 
    s=[line([(-140,130),(360,130)],.44,PLAIN,1,1),line([(-140,-130),(360,-130)],.44,PLAIN,1,1)]+wedge((-330,90),(-180,50),40)+wedge((-330,-90),(-180,-50),40)+wedge((-160,190),(-120,-190),34)
    for i in range(5): s.append(line([(-80+i*42,90),(-50+i*42,0),(-80+i*42,-90)],.34,PLAIN,1,1))
    for i in range(k): s+=cone(150,110,(220+i*170,0))
    return s
CNT=dict(ONE=1,TWO=2,THREE=3,FOUR=4,FIVE=5,SIX=6,SEVEN=7,EIGHT=8,NINE=9)
ROWS={1:[1],2:[2],3:[3],4:[2,2],5:[3,2],6:[3,3],7:[4,3],8:[4,4],9:[5,4]}
def archaic(cp):
    n=NAME[cp].replace('CUNEIFORM NUMERIC SIGN ',''); a,k=n.split(' ',1)
    if cp in SPECIAL: base=SPECIAL[cp](); c=1; k='x'
    elif 'BURU' in k: base=buru(); c=CNT[a]
    elif 'BAN2' in k: base=ban2(); c=CNT[a]
    elif 'NINDA2' in n: base=ninda(2 if 'PLUS TWO' in n else 1); c=1
    else: c=CNT[a]; base=one(k)
    if base is None: return None
    X=[x for s in base for x,_,_ in s.p]; Y=[y for s in base for _,y,_ in s.p]; w=max(X)-min(X)+76; h=max(Y)-min(Y)+62; cx=(max(X)+min(X))/2; cy=(max(Y)+min(Y))/2
    rows=ROWS[c]
    if k in('N14','N08','N08 FLAT','N39A','N39B','N40','N41','N42A','N42B') and c in(2,3): rows=[1]*c if c==2 or k!='N14' else [2,1]
    mw=max(rows)*w; out=[]; y0=350+(len(rows)-1)*h/2
    for j,r in enumerate(rows):
        for i in range(r):
            dx=50+w*(i+.5)-cx; dy=y0-j*h-cy; out+=T(base,lambda x,y:(x+dx,y+dy))
    for s in out:
        if s.kind==FILL: s.fl|=NEWGRP
    return Gl(int(mw+100),out)
def build(cp,face):
    b=block(cp)
    if cp in SELECT: return selector(cp,face)
    if b=='Box Drawing': return box(cp)
    if b=='Block Elements': return blockel(cp)
    if b=='Braille Patterns': return braille(cp)
    if b=='Archaic Cuneiform Numerals': return archaic(cp)
    if 'BLOCK' in NAME.get(cp,''): return mosaic(cp)
    return None
