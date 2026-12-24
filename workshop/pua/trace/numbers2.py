"""numbers2.py - half, third and middle pieces of rings and squares with digits and letters in them, keys, Roman numerals"""
import pickle; from render import *; import parts
from letters2 import MOVED
CY=350; CX=480; RR=420; E=8
def fline(p,w): return S([(float(x),float(y),w) for x,y in p],STROKE,1,1,RAW|PLAIN|NOLIM)
def ffill(p): return S([(float(x),float(y),1.0) for x,y in p],FILL,0,0,NEWGRP|PLAIN)
DG=dict(zip('Zero One Two Three Four Five Six Seven Eight Nine'.split(),'0123456789')); SG={'Plus Sign':'+','Comma':',','Minus Sign':'−','Period':'.','Solidus':'/','Multiplication Sign':'×','Division Sign':'÷'}
def body(st,s,cx,cy,wmax,hmax,kmax,bold=1.0):
    """own letters, fitted into a space and centred there"""
    f=F[st]; g=f.run([ord(c) for c in s]); 
    if g is None: raise KeyError(s)
    b=f.box(g); w,h=b[2]-b[0],max(b[3]-b[1],1); k=min(kmax,wmax/w,hmax/h); punct=len(s)==1 and s in ',.'; q=f.scaled(g,k); b=f.box(q); dx=cx-(b[0]+b[2])/2; dy=(cy-f.cap*k/2) if punct else cy-(b[1]+b[3])/2
    return [S([(x+dx,y+dy,w*bold) for x,y,w in z.p],z.kind,z.st,z.en,z.fl,z.ang) for z in q.s],q.hs*bold
def cut(ss,w):
    o=[]
    for s in ss:
        if s.kind==DOT: x,y,r=s.p[0]; o.append(S([(x,y,r),(x+1,y,r)],CUT))
        elif s.kind==FILL: o.append(S([(x,y,w*.4) for x,y,_ in s.p+[s.p[0]]],CUT))      # a small wedge: its edge is enough
        else: p=s.p+[s.p[0]] if s.fl&CLOSED else s.p; o.append(S([(x,y,w) for x,y,_ in p],CUT))
    return o
PART={'Left Half':(0,480),'Right Half':(480,960),'Left Third':(0,330),'Middle Third':(330,630),'Right Third':(630,960),'Middle Piece':(330,630)}
SPOT={'Left Half':(306,300,.66),'Right Half':(174,300,.66),'Left Third':(212,196,.5),'Middle Third':(150,250,.5),'Right Third':(118,196,.5),'Middle Piece':(150,268,.62)}
def frame(part,kind,neg,r=RR,w=.62):
    """the piece of the frame between two upright lines, moved to start at 0"""
    a,b=PART[part]; flat=part=='Middle Piece'; X0=a-E if a>0 or flat else -99; X1=b+E if b<960 or flat else 1999; o=[]
    def arc(s,e): return [(CX+r*math.cos(math.radians(t)),CY+r*math.sin(math.radians(t))) for t in np.linspace(s,e,37)]
    ang=lambda x:math.degrees(math.acos(max(-1,min(1,(x-CX)/r))))
    if kind=='sq':
        q=r-14; x0,x1=CX-q,CX+q; T,B=CY+q,CY-q; L=max(X0,x0); R=min(X1,x1)
        if neg: o=[ffill([(L,B),(R,B),(R,T),(L,T)])]
        elif X0<x0: o=[fline([(R,T),(x0,T),(x0,B),(R,B)],w)]
        elif X1>x1: o=[fline([(L,T),(x1,T),(x1,B),(L,B)],w)]
        else: o=[fline([(L,T),(R,T)],w),fline([(L,B),(R,B)],w)]
    elif flat:
        T,B=CY+r,CY-r; o=[ffill([(X0,B),(X1,B),(X1,T),(X0,T)])] if neg else [fline([(X0,T),(X1,T)],w),fline([(X0,B),(X1,B)],w)]
    elif X0<0: 
        p=arc(ang(X1),360-ang(X1)); o=[ffill(p)] if neg else [fline(p,w)]
    elif X1>960:
        p=arc(-ang(X0),ang(X0)); o=[ffill(p)] if neg else [fline(p,w)]
    else:
        t=arc(ang(X1),ang(X0)); u=arc(360-ang(X0),360-ang(X1)); o=[ffill(t[::-1]+u[::-1])] if neg else [fline(t,w),fline(u,w)]
    return sh(o,lambda x,y:(x-a,y)),b-a
def piece(part,kind,neg,dbl,txt):
    def go(st):
        if dbl: w2=.45 if st=='W' else .30; a,adv=frame(part,kind,False,RR+(4 if st=='W' else 12),w2); b,_=frame(part,kind,False,RR-(78 if st=='W' else 84),w2); ss=a+b
        else: ss,adv=frame(part,kind,neg)
        cx,wm,k=SPOT[part]
        if dbl: wm*=.85; k*=.85
        hs=1.0
        if txt:
            t,hs=body(st,txt,cx,CY,wm,520,k); hs*=.95
            if neg: ss=ss+cut(t,(21 if st=='W' else 27)*(k/.72+.15)); hs=1.0
            else:
                for q in ss: q.p=[(x,y,w/hs) for x,y,w in q.p]
                ss=ss+t
        return ink(ss,'LGX',hs=hs,adv=adv)
    return go
def pieces():
    D={}
    for c in BY:
        if ROW[c]['block'] not in('Number Forms Appendix','Enclosed Alphanumerics Appendix','Partially Enclosed Alphanumerics'): continue
        n=ROW[c]['name'].replace('EmptyM','Empty M'); m=re.match(r'(Empty )?(Left Half|Right Half|Left Third|Middle Third|Right Third|Middle Piece) (Negative )?(Double )?(Circled?|Squared?|Enclosed|Enclosure) ?(.*)$',n)
        if not m: continue
        t=m[6]; txt='' if m[1] else DG.get(t[6:]) if t.startswith('Digit ') else t[-1] if 'Letter' in t else SG[t]; D[c]=piece(m[2],'sq' if 'Squar' in m[5] else 'ci',bool(m[3]),bool(m[4]),txt)
    return D
# ---- keys and other signs in frames
def rrect(x0,y0,x1,y1,r,n=7):
    p=[]
    for cx,cy,a in ((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)): p+=[(cx+r*math.cos(math.radians(a+90*i/(n-1))),cy+r*math.sin(math.radians(a+90*i/(n-1)))) for i in range(n)]
    return p
def closed(p,w): return S([(float(x),float(y),w) for x,y in p],STROKE,0,0,CLOSED|NOLIM|PLAIN)
def key(lines,w=880,y0=-70,y1=770,k=.62,neg=False,r=110):
    lines=lines.split('|')
    def go(st):
        x0,x1=40,40+w; o=rrect(x0,y0,x1,y1,r); ss=[]; hs=1.0; n=len(lines); H=(y1-y0-150)/max(n,1); f=F[st]
        ks=[]
        for t in lines:
            g=f.run([ord(c) for c in t]); b=f.box(g); ks.append(min(k,(w-150)/(b[2]-b[0]),H*.86/f.cap))
        kk=min(ks) if ks else 1
        for i,t in enumerate(lines):
            q,hs=body(st,t,(x0+x1)/2,(y0+y1)/2+((n-1)/2-i)*H*(.98 if kk*f.cap>H*.6 else .8),w,H,kk); ss+=q
        if neg: return ink([ffill(o)]+cut(ss,(21 if st=='W' else 27)*max(.55,kk/.72)),'LGX',adv=w+80)
        return ink([closed(o,.55/hs)]+ss,'LGX',hs=hs,adv=w+80)
    return go
def ringed(s,how): return lambda st:G(F[st].enclosed([ord(c) for c in s],how))
def pad(s=None,shape=None):
    """a round button: a disc with the sign cut out, and a ring round it"""
    def go(st):
        r=330; d=[ffill([(CX+r*math.cos(2*math.pi*i/40),CY+r*math.sin(2*math.pi*i/40)) for i in range(40)])]; w=25 if st=='W' else 30
        if s: t,_=body(st,s,CX,CY,330,400,.62); d+=cut(t,w)
        c=lambda *p:S([(float(x),float(y),w) for x,y in p],CUT)
        d+={'x':[c((CX-130,CY-130),(CX+130,CY+130)),c((CX-130,CY+130),(CX+130,CY-130))],'o':[c(*[(CX+165*math.cos(i*math.pi/16),CY+165*math.sin(i*math.pi/16)) for i in range(33)])],'s':[c((CX-140,CY-140),(CX+140,CY-140),(CX+140,CY+140),(CX-140,CY+140),(CX-140,CY-140))],'t':[c((CX-165,CY-105),(CX+165,CY-105),(CX,CY+175),(CX-165,CY-105))],
            'w':[c((CX-150,CY-20),(CX+40,CY-20),(CX+40,CY+150),(CX-150,CY+150),(CX-150,CY-20)),c((CX-50,CY-20),(CX-50,CY-140),(CX+150,CY-140),(CX+150,CY+40),(CX+40,CY+40))],'m':[c((CX-150,CY+y),(CX+150,CY+y)) for y in(-100,0,100)],None:[]}[shape]
        return ink(d+[closed([(CX+420*math.cos(2*math.pi*i/40),CY+420*math.sin(2*math.pi*i/40)) for i in range(40)],.45)],'LGX',adv=960)
    return go
def trig(s,right):
    def go(st):
        p=[(200,800),(620,800),(640,560),(760,240),(860,60),(820,-80),(180,-80),(160,300)]
        ss=[ffill(p if right else [(1000-x,y) for x,y in p][::-1])]; t,_=body(st,s,480 if right else 520,250,420,330,.6); return ink(ss+cut(t,24 if st=='W' else 29),'LGX',adv=1000)
    return go
def bump(s,right):
    def go(st):
        p=[(60,620),(700,620),(900,520),(980,380),(980,140),(60,140)]; ss=[ffill((p if right else [(1040-x,y) for x,y in p][::-1])[::-1])]; t,_=body(st,s,480 if right else 560,380,560,330,.6); return ink(ss+cut(t,24 if st=='W' else 29),'LGX',adv=1040)
    return go
def screen(s=None):
    def go(st):
        o=[]; 
        for a in range(0,360,9): t=math.radians(a); c,s_=math.cos(t),math.sin(t); k=1/max((abs(c)**3.6+abs(s_)**3.6)**(1/3.6),1e-6); o.append((520+455*c*k,350+395*s_*k))
        if s: t,hs=body(st,s,520,350,560,480,.72)
        else:
            t=[fl_(p) for p in ([(520,690),(690,480),(350,480)],[(520,10),(350,220),(690,220)])]+[S([(520,480,1),(520,220,1)],STROKE)]; hs=1.0
        return ink([closed(o,.7/hs)]+t,'LGX',hs=hs,adv=1040)
    return go
def fl_(p): return S([(float(x),float(y),1.0) for x,y in p],FILL,0,0,NEWGRP)
def mode(s):
    def go(st): t,hs=body(st,s,330,450,330,300,.5); return ink([S([(x,y,.95/hs) for x,y in [(60,780),(60,250)]+[(330+270*math.cos(math.radians(a)),220+270*math.sin(math.radians(a))) for a in range(185,356,17)]+[(600,250),(600,780)]],STROKE)]+t,'LGX',hs=hs,adv=660)
    return go
def pr(st): f=F[st]; g=f.scaled(f.run([ord(c) for c in 'P+R']),.86,0,45); return ink(g.s+[S([(0,-60,1),(g.adv,-60,1)],STROKE),S([(0,760,1),(g.adv,760,1)],STROKE)],hs=g.hs,adv=g.adv)
def word(s): return lambda st:lig(st,s,0)
def dots(kind):
    def go(st):
        P=[(480+390*math.cos(i*math.pi/6),350+390*math.sin(i*math.pi/6)) for i in range(12)] if kind=='o' else [(95+110*i,y) for i in range(8) for y in (-35,735)]+[(x,-35+110*i) for i in range(1,7) for x in(95,865)]
        return ink([S([(x,y,40 if kind=='o' else 34)],DOT) for x,y in P],'LGX',adv=960)
    return go
def twocirc(st): f=F[st]; return ink([f.ring(420,420,480,350),f.ring(310,310,480,350)],adv=960)
def oneone(st): a,h=body(st,'1',230,640,300,420,.6); b,h=body(st,'1',230,60,300,420,.6); return ink(a+b+[S([(20,350,1),(440,350,1)],STROKE)],hs=h,adv=460)
OWN={0xF0900:ringed('RB','tile'),0xF0901:ringed('RE','tile'),0xF0902:ringed('S','disc'),0xF0903:ringed('U','tile'),0xF0904:key('Tram',neg=True,r=30,k=.7),0xF0905:ringed('BUS','disc'),0xF0906:key('TAXI',neg=True,r=30,k=.7),0xF0907:ringed('F','disc'),0xF0908:pr,0xF0957:mode('09'),0xF0958:mode('0F'),0xF0959:screen(),0xF095A:screen('10'),0xF095B:screen('11'),0xF095C:screen('12'),
 0xF095E:key('*',k=1.7),0xF095F:ringed('?','ring'),0xF0960:ringed('!','disc'),0xF0961:ringed('?','disc'),0xF096C:key('!#1'),0xF096D:key('.COM'),0xF096E:key('NUM|LOCK'),0xF096F:key('ENTER',y0=-300,y1=960),0xF0970:key('00'),0xF0971:key('000'),0xF0972:key('ESC'),0xF0973:key('Ctrl',w=1150),0xF0974:key('Alt',w=1000),0xF0975:key('AltGr',w=1300),0xF0976:key('INS'),0xF0977:key('DEL'),0xF0978:key('POS1'),0xF0979:key('END'),0xF097A:key('PAGE|UP'),0xF097B:key('PAGE|DOWN'),0xF097C:key('PRINT|SCREEN'),0xF097D:key('SCROLL|LOCK'),0xF097E:key('PAUSE'),0xF097F:key('Fn'),
 0xF0980:pad('A'),0xF0981:pad('B'),0xF0982:pad('X'),0xF0983:pad('Y'),0xF0984:pad(shape='x'),0xF0985:pad(shape='o'),0xF0986:pad(shape='s'),0xF0987:pad(shape='t'),0xF0988:trig('LT',False),0xF0989:trig('RT',True),0xF098A:bump('LB',False),0xF098B:bump('RB',True),0xF098C:pad(shape='w'),0xF098D:pad(shape='m'),0xF098E:key('START',w=1000,y0=130,y1=570,neg=True,r=150),0xF098F:key('SELECT',w=1000,y0=130,y1=570,neg=True,r=150),
 0xF09DF:word('NB'),0xF09EF:oneone,0xF09FD:twocirc,0xF09FE:dots('o'),0xF09FF:dots('s')}
for i in range(1,16): OWN[0xF7F0+i]=key(f'F{i}')      # the Kreative keys
NUMW='Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen'.split(); VAL={w:i for i,w in enumerate(NUMW)}; VAL.update({'Twenty':20,'Thirty':30}); VAL.update({f'{t}-{w}':VAL[t]+i for t in('Twenty','Thirty') for i,w in enumerate(NUMW) if 0<i<10})
def roman(n):
    s=''
    for v,t in ((10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: s+=t; n-=v
    return s
def small(s):
    def go(st): f=F[st]; g=f.run([ord(c) for c in s]); return G(f.scaled(g,f.xh/f.cap*1.02,hs=.92,kx=.84))
    return go
for c in BY:
    if ROW[c]['block']!='Number Forms Appendix': continue
    n=ROW[c]['name']
    if 0xF08E5<=c<=0xF08E9: n='Small Capital Roman Numeral Twenty-'+NUMW[c-0xF08E0]
    m=re.match(r'(Small Capital |Small )?Roman Numeral (.*)$',n)
    if m:
        t={'Unary Four':'IIII','Fifty':'L','One Hundred':'C','Five Hundred':'D','One Thousand':'M'}.get(m[2]); v=VAL.get(m[2]); v=19 if c==0xF07E1 else v; t=t or (roman(v) if v else None)
        if t: OWN[c]=small(t) if m[1]=='Small Capital ' else word(t.lower() if m[1] else t)
    m=re.match(r'Combining (Subscript )?(?:Digit (\w+)|Latin Small Letter K)$',n)
    if m: t=DG[m[2]] if m[2] else 'k'; OWN[c]=(lambda t:lambda st:comb(st,t,k=.5))(t) if not m[1] else (lambda t:lambda st:lowmark(st,t))(t)
    m=re.match(r'(Negative )?Squared Digit (\w+)$',n)
    if m: OWN[c]=ringed(DG[m[2]],'tile' if m[1] else 'box')
for i in range(26): OWN[0xF0990+i]=ringed(chr(97+i),'disc')
OWN[0xF07DA]=lambda st:lig(st,'(0)',-40)
def lowmark(st,t): f=F[st]; q=f.run([ord(x) for x in t],.5,-150); b=f.box(q); d=(b[0]+b[2])/2; return ink(sh(q.s,lambda x,y:(x-d,y)),hs=q.hs,adv=0,mark='low')
OWN.update(pieces())
BLK=['Number Forms Appendix','Enclosed Alphanumerics Appendix','Partially Enclosed Alphanumerics']; CS=[c for b in BLK for c in sorted(BY) if ROW[c]['block']==b and c not in MOVED]
def one(st,c):
    if c in OWN: return OWN[c](st)
    f=F[st]; q=F[st].byname(0xE000,chr(0xE000),ROW[c]['name'].upper(),'')
    if q is not None: return G(q)
    return traced(st,c) if ROW[c]['block']=='Number Forms Appendix' else sign(st,c)
def table(st,cs=None): return {c:one(st,c) for c in (cs or CS+list(range(0xF7F1,0xF800)))}
def keycap(rows):
    """a filled key with the font's letters cut out of it, for labels that are too small for Ringmend's bands"""
    def go(st):
        r=70; x0,x1,B,T=52,908,-74,782; P=[]
        for cx,cy,a in((x1-r,B+r,-90),(x1-r,T-r,0),(x0+r,T-r,90),(x0+r,B+r,180)): P+=[(cx+r*math.cos(math.radians(a+t)),cy+r*math.sin(math.radians(a+t))) for t in range(0,91,15)]
        ss=[ffill(P)]; n=len(rows); H=640/n
        for i,s in enumerate(rows):
            k=.62 if n==1 else .5; t,_=body(st,s,480,CY+(n-1)*H/2-i*H,730,H-60,k); ss+=cut(t,(24 if len(s)<4 else 20)*(.8 if n>1 else 1))
        z=1.187      # as large as the font's other keys
        for q in ss: q.p=[((x-49)*z+136,(y+78)*z-171,w*z if q.kind in(CUT,DOT) else w) for x,y,w in q.p]
        return ink(ss,'LGX',adv=1300)
    return go
KEYS={0x101323:['COOL'],0x101324:['FREE'],0x10132B:['AB','CD'],0x10132C:['ab','cd'],0x10132D:['12','34'],0x10132E:['#!','&%'],0x10132F:['abc']}

if __name__=='__main__':
    D={st:table(st) for st in 'WR'}; W=inked('W',D['W'],'nm'); R=inked('R',D['R'],'nm'); pickle.dump((sorted(D['W']),W,R),open('/tmp/pua/n1.pkl','wb')); print(len(W)); print(['%X'%c for c in CS if c not in OWN][:200])

