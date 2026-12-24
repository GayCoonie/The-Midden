"""cells.py - signs that have to join from cell to cell: box drawing, blocks, separators, progress bars, branch drawing. Exact polygons, no brush.
make(C, wide, st) -> {codepoint: shapely shape}. A cell is C wide and reaches from BOT to TOP; OV or OL units of overlap hide the seams. wide: how many cells the flames and the like may cover."""
import math,re,unicodedata,random
from shapely.geometry import Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
TOP,BOT=950,-300; H=TOP-BOT; MY=(TOP+BOT)/2; OV,OL=18,36      # OL: for lines, which may run further into the next cell
def arms(name):
    """name of a box drawing character -> {side: weight} with 1 light, 2 heavy, 3 double"""
    n=name.replace('BOX DRAWINGS ',''); W={'LIGHT':1,'SINGLE':1,'HEAVY':2,'DOUBLE':3}; D={'UP':'u','DOWN':'d','LEFT':'l','RIGHT':'r','VERTICAL':'ud','HORIZONTAL':'lr'}; t=[x for x in n.split() if x!='AND']; o={}
    if t[0] in W:
        w=0
        for x in t:
            if x in W: w=W[x]
            else:
                for s in D[x]: o[s]=w
    else:
        q=[]
        for x in t:
            if x in W:
                for s in q: o[s]=W[x]
                q=[]
            else: q+=D[x]
    return o
def cross(a,C,t,h,d):
    """lines from the middle of the cell to its sides"""
    cx=C/2; L,R,B,T=-OL,C+OL,BOT-OL,TOP+OL; th={0:0,1:t,2:h,3:t}; u,dn,l,r=(a.get(k,0) for k in 'udlr'); out=[]; cut=[]
    dv=3 in(u,dn); dh=3 in(l,r)
    # upright single lines
    half=lambda ws: max([th[w] for w in ws if w in(1,2)]+[0])/2
    ext=max(half((l,r)),0)          # an upright line begins at the far edge of the level one
    for w,s in((u,1),(dn,-1)):
        if w in(1,2):
            e=MY-s*(half((l,r))) if not dh else (MY+s*(d-t/2) if l==3 and r==3 and not(u and dn) else MY-s*(d+t/2) if not(u and dn) else MY)
            y0,y1=sorted((e,T if s>0 else B)); out.append(box(cx-th[w]/2,y0,cx+th[w]/2,y1))
    for w,s in((r,1),(l,-1)):
        if w in(1,2):
            e=cx-s*(half((u,dn))) if not dv else (cx+s*(d-t/2) if u==3 and dn==3 and not(l and r) else cx-s*(d+t/2) if not(l and r) else cx)
            x0,x1=sorted((e,R if s>0 else L)); out.append(box(x0,MY-th[w]/2,x1,MY+th[w]/2))
    k=d+t/2; i=d-t/2
    for w,s in((u,1),(dn,-1)):
        if w==3: e=MY-s*k if dh else MY-s*half((l,r)); y0,y1=sorted((e,T if s>0 else B)); out.append(box(cx-k,y0,cx+k,y1)); e=MY-s*i if dh else MY+s*half((l,r)); y0,y1=sorted((e,(T if s>0 else B)+s)); cut.append(box(cx-i,y0,cx+i,y1))
    for w,s in((r,1),(l,-1)):
        if w==3: e=cx-s*k if dv else cx-s*half((u,dn)); x0,x1=sorted((e,R if s>0 else L)); out.append(box(x0,MY-k,x1,MY+k)); e=cx-s*i if dv else cx+s*half((u,dn)); x0,x1=sorted((e,(R if s>0 else L)+s)); cut.append(box(x0,MY-i,x1,MY+i))
    g=unary_union(out)
    if cut:
        g=g.difference(unary_union(cut))
        if u in(1,2) and dn in(1,2): g=g.union(box(cx-th[u]/2,B,cx+th[u]/2,T))
        if l in(1,2) and r in(1,2): g=g.union(box(L,MY-th[l]/2,R,MY+th[l]/2))
    return g
def dash(n,up,C,w):
    out=[]
    if up:
        s=H/n; g=s*.30
        for i in range(n): out.append(box(C/2-w/2,BOT+i*s+g/2,C/2+w/2,BOT+(i+1)*s-g/2))
    else:
        s=C/n; g=s*.34
        for i in range(n): out.append(box(i*s+g/2,MY-w/2,(i+1)*s-g/2,MY+w/2))
    return unary_union(out)
def arc(k,C,t):
    """a bend between an upright and a level side: k = dr dl ur ul"""
    s=-1 if k[0]=='d' else 1; q=1 if k[1]=='r' else -1; r=C/2; cx=C/2; P=[(cx,BOT-OL if s<0 else TOP+OL)]
    ox,oy=cx+q*r,MY+s*r; P+=[(ox-q*r*math.cos(a),oy-s*r*math.sin(a)) for a in [math.pi/2*i/20 for i in range(21)]]; P.append((cx+q*(r+OL),MY)); return LineString(P).buffer(t/2,cap_style=2,join_style=1)
def circ(x,y,r,n=28): return Polygon([(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n)) for i in range(n)])
def make(C,wide=2,st='W'):
    t,h=(62,130) if st=='W' else (84,160); d=max(72,t*1.02+12); D={}; cx=C/2; cell=box(-OV,BOT-OV,C+OV,TOP+OV); full=box(0,BOT,C,TOP)
    LV=box(cx-t/2,BOT-OL,cx+t/2,TOP+OL); LHz=box(-OL,MY-t/2,C+OL,MY+t/2)
    for c in range(0x2500,0x2580):
        n=unicodedata.name(chr(c)); m=re.search(r'(LIGHT|HEAVY) (TRIPLE|QUADRUPLE|DOUBLE) DASH (HORIZONTAL|VERTICAL)',n)
        if m: D[c]=dash({'DOUBLE':2,'TRIPLE':3,'QUADRUPLE':4}[m[2]],m[3]=='VERTICAL',C,t if m[1]=='LIGHT' else h)
        elif ' ARC ' in n: D[c]=arc(('d' if 'DOWN' in n else 'u')+('r' if 'RIGHT' in n else 'l'),C,t)
        elif 'DIAGONAL' in n:
            q=[]
            if 'UPPER RIGHT TO' in n or 'CROSS' in n: q.append(LineString([(-60,BOT-60*H/C),(C+60,TOP+60*H/C)]).buffer(t/2))
            if 'UPPER LEFT TO' in n or 'CROSS' in n: q.append(LineString([(-60,TOP+60*H/C),(C+60,BOT-60*H/C)]).buffer(t/2))
            D[c]=unary_union(q).intersection(box(-t*.5,BOT-OL,C+t*.5,TOP+OL))
        else: D[c]=cross(arms(n),C,t,h,d)
    # blocks
    f=lambda x0,y0,x1,y1: box(C*x0-(OV if x0<=0 else 0),BOT+H*y0-(OV if y0<=0 else 0),C*x1+(OV if x1>=1 else 0),BOT+H*y1+(OV if y1>=1 else 0))
    D[0x2580]=f(0,.5,1,1)
    for i in range(1,9): D[0x2580+i]=f(0,0,1,i/8)
    for i in range(7,0,-1): D[0x2590-i]=f(0,0,i/8,1)
    D[0x2590]=f(.5,0,1,1); D[0x2594]=f(0,7/8,1,1); D[0x2595]=f(7/8,0,1,1)
    nx=4; ny=10; sx,sy=C/nx,H/ny
    sq=lambda k: unary_union([box(sx*i+sx*(1-k)/2,BOT+sy*j+sy*(1-k)/2,sx*i+sx*(1+k)/2,BOT+sy*j+sy*(1+k)/2) for i in range(nx) for j in range(ny) if (i+j)%2==0])
    D[0x2591]=sq(.62); D[0x2592]=unary_union([box(sx*i-1,BOT+sy*j-1,sx*(i+1)+1,BOT+sy*(j+1)+1) for i in range(nx) for j in range(ny) if (i+j)%2==0]); D[0x2593]=full.buffer(OV,join_style=2).difference(sq(.62))
    Q=dict(ul=f(0,.5,.5,1),ur=f(.5,.5,1,1),ll=f(0,0,.5,.5),lr=f(.5,0,1,.5))
    for c,k in {0x2596:'ll',0x2597:'lr',0x2598:'ul',0x2599:'ul ll lr',0x259A:'ul lr',0x259B:'ul ur ll',0x259C:'ul ur lr',0x259D:'ur',0x259E:'ur ll',0x259F:'ur ll lr'}.items(): D[c]=unary_union([Q[x] for x in k.split()])
    X6=[f(.5*(i%2),1-(i//2+1)/3,.5*(i%2)+.5,1-(i//2)/3) for i in range(6)]
    c=0x1FB00
    for m in range(1,63):
        if m in(0b010101,0b101010): continue
        D[c]=unary_union([X6[i] for i in range(6) if m>>i&1]); c+=1
    # braille
    r=min(C*.125,H/4*.24); BX=[(.27,0),(.27,1),(.27,2),(.73,0),(.73,1),(.73,2),(.27,3),(.73,3)]; pitch=min(H/4,C*.5)
    for m in range(256): D[0x2800+m]=unary_union([circ(C*BX[i][0],MY+pitch*(1.5-BX[i][1]),r,16) for i in range(8) if m>>i&1]) if m else Polygon()
    # separators
    L_,R_,B_,T_=-OV,C+OV,BOT-OV,TOP+OV; mir=lambda g: affinity.scale(g,-1,1,origin=(cx,0)); tri=Polygon([(L_,T_),(0,T_),(C,MY),(0,B_),(L_,B_)]); line=lambda *p: LineString(p).buffer(t/2,join_style=2,cap_style=2)
    a=(H/2)/C; s_=t/2*math.sqrt(1+1/a**2)      # the thin arrow stays inside the cell
    D[0xE0B0]=tri; D[0xE0B2]=mir(tri); D[0xE0B1]=LineString([(-s_*1.0,TOP+60),(C-s_*1.35,MY),(-s_*1.0,BOT-60)]).buffer(t/2,join_style=2,mitre_limit=9,cap_style=2).intersection(box(0,B_,C,T_)); D[0xE0B3]=mir(D[0xE0B1])
    D[0xE0D6]=box(L_,B_,R_,T_).difference(Polygon([(L_,T_),(0,T_),(C,MY),(0,B_),(L_,B_)])); D[0xE0D7]=mir(D[0xE0D6])
    el=lambda rx,ry,n=40:[(rx*math.sin(math.pi*i/n),MY+ry*math.cos(math.pi*i/n)) for i in range(n+1)]
    D[0xE0B4]=Polygon([(L_,TOP)]+el(C,H/2)+[(L_,BOT)]); D[0xE0B5]=LineString(el(C-t/2,H/2-t/2)).buffer(t/2,cap_style=2).intersection(box(0,B_,C,T_)); D[0xE0B6]=mir(D[0xE0B4]); D[0xE0B7]=mir(D[0xE0B5])
    D[0xE0B8]=Polygon([(L_,TOP),(0,TOP),(C,BOT),(C,B_),(L_,B_)]); D[0xE0BA]=mir(D[0xE0B8]); D[0xE0BC]=affinity.scale(D[0xE0B8],1,-1,origin=(0,MY)); D[0xE0BE]=mir(D[0xE0BC])
    bs=D[0x2572]; fs=D[0x2571]; D[0xE0B9]=D[0xE0BF]=bs; D[0xE0BB]=D[0xE0BD]=fs
    W=C*wide
    # flames: tongues to the right of a solid edge
    TG=[(.02,.30),(.15,.95),(.30,.42),(.42,.70),(.56,.30),(.70,1.0),(.84,.46),(.95,.74)]; P=[(L_,T_),(0,T_)]; E_=[]
    for i,(y,l) in enumerate(TG):
        y0=TOP-H*(y-.02); y1=TOP-H*min(1,y+.13); tip=(W*l,TOP-H*min(.985,y+.10)); E_+=[(W*.10,y0)]+[(W*(.10+(l-.10)*u**.8),y0+(tip[1]-y0)*u**2.2) for u in(.2,.4,.6,.8,.93)]+[tip]+[(W*(.12+(l-.12)*(1-u)**1.5),tip[1]+(y1-tip[1])*u*.9-H*.012*math.sin(math.pi*u)) for u in(.25,.5,.75)]
    fl=Polygon([(L_,T_),(W*.10,T_)]+E_+[(W*.10,B_),(L_,B_)]).buffer(0).buffer(6).buffer(-6); D[0xE0C0]=fl; D[0xE0C2]=mir(fl)
    e=LineString([(W*.10,T_)]+E_+[(W*.10,B_)]).buffer(t*.36,join_style=1).intersection(box(L_,B_,W*1.02,T_)); D[0xE0C1]=e; D[0xE0C3]=mir(e)
    for c,rows in((0xE0C4,16),(0xE0C6,8)):
        s=H/rows; n=max(2,round(W/s)); rnd=random.Random(rows*7); q=[box(L_,B_,s*.0+1,T_)]
        for j in range(rows):
            for i in range(n):
                if rnd.random()<1.05-(i+.3)/n: q.append(box(s*i-1,BOT+s*j-1,s*(i+1)+1,BOT+s*(j+1)+1))
        D[c]=unary_union(q); D[c+1]=mir(D[c])
    rnd=random.Random(5); n=9; q=[(L_,T_)]
    for j in range(n): y=TOP-H*(j+.5)/n; l=W*(.35+.65*abs(math.sin(j*1.9+.6))); q+=[(W*.14,TOP-H*j/n),(l,y)]
    ice=Polygon(q+[(W*.14,BOT),(L_,B_)]); D[0xE0C8]=ice; D[0xE0CA]=mir(ice)
    hx=lambda x,y,r: Polygon([(x+r*math.cos(math.pi/3*k),y+r*math.sin(math.pi/3*k)) for k in range(6)]); r=H/8/math.sqrt(3)*1.0; hs=[]; dy=r*math.sqrt(3)
    for i in range(int(W/(1.5*r))+1):
        for j in range(-1,9):
            x=r*.5+1.5*r*i; y=BOT+dy*(j+(.5 if i%2 else 0)); 
            if x+r<=W+2 and (i*37+j*61)%10>=(-1,1,4,6,8,9)[min(i,5)]: hs.append(hx(x,y,r))
    hon=unary_union([h_.buffer(-r*.09,join_style=2) for h_ in hs]+[box(L_,B_,4,T_)]).intersection(box(L_,B_,W+OV,T_)); D[0xE0CC]=hon
    D[0xE0CD]=unary_union([h_.exterior.buffer(t*.26,join_style=2) for h_ in hs]).intersection(box(L_,B_,W+OV,T_))
    stud=[box(C*.60,TOP-H*(j+.80)/3,C*.98,TOP-H*(j+.20)/3) for j in range(3)]; lego=unary_union([box(L_,B_,C*.62,T_)]+stud); D[0xE0CE]=lego
    D[0xE0CF]=lego.exterior.buffer(t*.42,join_style=2).intersection(box(C*.3,BOT,C,TOP))
    m=C*.06; b0,b1=MY-C*.44,MY+C*.44; D[0xE0D0]=box(m,b0,C-m,b1).difference(unary_union([circ(C*x,MY+C*y,C*.155).difference(circ(C*x,MY+C*y,C*.10)) for x in(.29,.71) for y in(-.21,.21)]))
    D[0xE0D1]=unary_union([box(m,MY-C*.42,C-m,MY+C*.24)]+[box(C*x-C*.14,MY+C*.22,C*x+C*.14,MY+C*.40) for x in(.29,.71)])
    tz=lambda s: Polygon([(L_,MY+s*(H/2+OV)),(C,MY+s*(H/2+OV)),(C,MY+s*H/2),(C*.5,MY+s*t*.6),(L_,MY+s*t*.6)]); D[0xE0D2]=unary_union([tz(1),tz(-1)]); D[0xE0D4]=mir(D[0xE0D2])
    # progress bar: a frame through three kinds of cells, and its filling
    y0,y1=MY-C*.52,MY+C*.52; m=C*.10; th=t*.9; g=th*2.0
    def bar(k,fill):
        x0=m if k=='l' else L_; x1=C-m if k=='r' else R_; r=C*.16; o=box(x0+r if k=='l' else x0,y0+(r if k=='l' else 0),x1,y1-(r if k=='l' else 0)).buffer(r) if 0 else box(x0,y0,x1,y1)
        far=C*3; a=box(x0 if k=='l' else -far,y0,x1 if k=='r' else far,y1); a=a.buffer(-r).buffer(r,quad_segs=8); i_=a.buffer(-th); q=a.difference(i_)
        if fill: q=q.union(a.buffer(-g))
        return q.intersection(box(L_,B_,R_,T_))
    for i,k in enumerate('lmr'): D[0xEE00+i]=bar(k,False); D[0xEE03+i]=bar(k,True)
    R=C*.42; ring=lambda a0,a1: LineString([(cx+(R-th/2)*math.cos(math.radians(a0+(a1-a0)*i/36)),MY+(R-th/2)*math.sin(math.radians(a0+(a1-a0)*i/36))) for i in range(37)]).buffer(th*.62,cap_style=2)
    for i,(a0,a1) in enumerate(((55,-235),(20,-160),(-60,-200),(-150,-270),(-190,-400),(-250,-520))): D[0xEE06+i]=ring(a0,a1)
    D[0xE621]=box(cx-t*.35,B_,cx+t*.35,T_)
    # branch drawing
    A={k:arc(v,C,t) for k,v in dict(br='dr',bl='dl',tr='ur',tl='ul').items()}; V,Hh=LV,LHz; U=lambda *p: unary_union(p)
    def fade(up,rev):
        q=[]; n=5; L=H if up else C
        for i in range(n):
            s=L/n; w=s*(1-.17*i)*(.92 if i else 1.0); a0=i*s-(OL if i==0 else 0); a1=i*s+(w if i else s*.92); k=t*(1-.12*i)
            if rev: a0,a1=L-a1,L-a0
            q.append(box(cx-k/2,TOP-a1,cx+k/2,TOP-a0) if up else box(a0,MY-k/2,a1,MY+k/2))
        return unary_union(q)
    seq=[Hh,V,fade(0,0),fade(0,1),fade(1,0),fade(1,1),A['br'],A['bl'],A['tr'],A['tl'],U(V,A['tr']),U(V,A['br']),U(A['tr'],A['br']),U(V,A['tl']),U(V,A['bl']),U(A['tl'],A['bl']),U(A['bl'],Hh),U(A['br'],Hh),U(A['br'],A['bl']),U(A['tl'],Hh),U(A['tr'],Hh),U(A['tr'],A['tl']),
        U(V,A['tl'],A['tr']),U(V,A['bl'],A['br']),U(Hh,A['bl'],A['tl']),U(Hh,A['tr'],A['br']),U(V,A['tl'],A['br']),U(V,A['tr'],A['bl']),U(Hh,A['tl'],A['br']),U(Hh,A['tr'],A['bl'])]
    r=C*.46; disk=circ(cx,MY,r,40); hole=circ(cx,MY,r-t*1.05,36); S=dict(u=box(cx-t/2,MY,cx+t/2,T_),d=box(cx-t/2,B_,cx+t/2,MY),l=box(L_,MY-t/2,cx,MY+t/2),r=box(cx,MY-t/2,R_,MY+t/2))
    for k in ('','r','l','lr','d','u','ud','rd','ld','ur','ul','udr','udl','dlr','ulr','udlr'):
        g=U(disk,*[S[x] for x in k]); seq+=[g,g.difference(hole)]
    for i,g in enumerate(seq): D[0xF5D0+i]=g
    assert len(seq)==62,len(seq)
    D.update({k:v for k,v in legacy(C,t,D[0x2592]).items() if not v.is_empty})
    return D
def legacy(C,t,shade):
    """slanted blocks, eighths, half shades, fills and diagonals of Symbols for Legacy Computing (1FB3C-1FBAF), read from their Unicode names. shade: the medium shade as a shape"""
    L_,R_,B_,T_=-OV,C+OV,BOT-OV,TOP+OV; cx=C/2; full=box(L_,B_,R_,T_); D={}
    PT={'UPPER LEFT':(0,TOP),'UPPER CENTRE':(cx,TOP),'UPPER RIGHT':(C,TOP),'UPPER MIDDLE LEFT':(0,BOT+H*2/3),'UPPER MIDDLE RIGHT':(C,BOT+H*2/3),'LOWER MIDDLE LEFT':(0,BOT+H/3),'LOWER MIDDLE RIGHT':(C,BOT+H/3),'LOWER LEFT':(0,BOT),'LOWER CENTRE':(cx,BOT),'LOWER RIGHT':(C,BOT),'MIDDLE LEFT':(0,MY),'MIDDLE RIGHT':(C,MY)}
    from shapely.ops import split
    grow=lambda g: g if g.is_empty else unary_union([affinity.translate(g,x,y) for x in(-OV,OV) for y in(-OV,OV)]).intersection(full) if False else g
    cell=box(0,BOT,C,TOP)
    def side(corner,a,b):
        (x0,y0),(x1,y1)=PT[a],PT[b]; dx,dy=x1-x0,y1-y0; k=20; ln=LineString([(x0-k*dx,y0-k*dy),(x1+k*dx,y1+k*dy)]); q=PT[corner]
        return max(split(full,ln).geoms,key=lambda g: -g.distance(Point(q[0]+(-6 if q[0]==0 else 6),q[1]+(6 if q[1]==TOP else -6))))
    tri=dict(LEFT=Polygon([(L_,T_),(cx,MY),(L_,B_)]),RIGHT=Polygon([(R_,T_),(cx,MY),(R_,B_)]),UPPER=Polygon([(L_,T_),(cx,MY),(R_,T_)]),LOWER=Polygon([(L_,B_),(cx,MY),(R_,B_)]))
    e=lambda i: BOT+H*i/8; v=lambda i: C*i/8; ed=lambda x,lo,hi: lo-OV if x==lo else hi+OV if x==hi else x
    bx=lambda a,b,c,d: box(ed(a,0,C),ed(b,BOT,TOP),ed(c,0,C),ed(d,BOT,TOP))
    inv=full.difference(shade); up=bx(0,MY,C,TOP); lo=bx(0,BOT,C,MY); le=bx(0,BOT,cx,TOP); ri=bx(cx,BOT,C,TOP)
    for c in range(0x1FB3C,0x1FBB0):
        n=unicodedata.name(chr(c),'')
        m=re.match(r'(\w+ \w+) BLOCK DIAGONAL (.*) TO (.*)$',n)
        if m: D[c]=side(*m.groups()); continue
        if 'TRIANGULAR THREE QUARTERS' in n or n.endswith('TRIANGULAR ONE QUARTER BLOCK') or n.endswith('TRIANGULAR HALF BLOCK'): D[c]=unary_union([tri[w].buffer(.5,join_style=2) for w in tri if w in n.split()]); continue
        m=re.match(r'VERTICAL ONE EIGHTH BLOCK-(\d)',n)
        if m: i=int(m[1]); D[c]=bx(v(i-1),BOT,v(i),TOP); continue
        m=re.match(r'HORIZONTAL ONE EIGHTH BLOCK-(\d+)$',n)
        if m: D[c]=unary_union([bx(0,e(8-int(i)),C,e(9-int(i))) for i in m[1]]); continue
        m=re.match(r'(UPPER|RIGHT) (ONE|THREE|FIVE|SEVEN) (QUARTER|EIGHTH)S? BLOCK$',n)
        if m: k={'ONE':1,'THREE':3,'FIVE':5,'SEVEN':7}[m[2]]*(2 if m[3]=='QUARTER' else 1); D[c]=bx(0,e(8-k),C,TOP) if m[1]=='UPPER' else bx(v(8-k),BOT,C,TOP); continue
        if n.endswith('ONE EIGHTH BLOCK'): S=dict(LEFT=bx(0,BOT,v(1),TOP),RIGHT=bx(v(7),BOT,C,TOP),UPPER=bx(0,e(7),C,TOP),LOWER=bx(0,BOT,C,e(1))); D[c]=unary_union([S[w] for w in S if w in n.split()]); continue
        if 'LIGHT DIAGONAL' in n:
            q=[]
            for part in ('UPPER CENTRE TO MIDDLE LEFT TO LOWER CENTRE TO MIDDLE RIGHT TO UPPER CENTRE' if 'DIAMOND' in n else n.split('DIAGONAL ')[1]).split(' AND '): q.append(LineString([PT[w] for w in part.split(' TO ')]).buffer(t/2,cap_style=3,join_style=2))
            D[c]=unary_union(q).intersection(full)
    half={0x1FB8C:shade.intersection(le),0x1FB8D:shade.intersection(ri),0x1FB8E:shade.intersection(up),0x1FB8F:shade.intersection(lo),0x1FB90:inv,0x1FB91:unary_union([up,inv.intersection(lo)]),0x1FB92:unary_union([lo,inv.intersection(up)]),0x1FB94:unary_union([ri,inv.intersection(le)]),
        0x1FB9C:shade.intersection(Polygon([(0,BOT),(0,TOP),(C,TOP)])),0x1FB9D:shade.intersection(Polygon([(C,BOT),(0,TOP),(C,TOP)])),0x1FB9E:shade.intersection(Polygon([(0,BOT),(C,BOT),(C,TOP)])),0x1FB9F:shade.intersection(Polygon([(0,BOT),(C,BOT),(0,TOP)]))}
    ch=unary_union([box(C*i/4,BOT+H*j/8,C*(i+1)/4,BOT+H*(j+1)/8).buffer(-.6) for i in range(4) for j in range(8) if (i+j)%2]); D[0x1FB95]=ch; D[0x1FB96]=unary_union([box(C*i/4,BOT+H*j/8,C*(i+1)/4,BOT+H*(j+1)/8).buffer(-.6) for i in range(4) for j in range(8) if not (i+j)%2])
    D[0x1FB97]=unary_union([bx(0,e(2*i+(0 if i%2 else 0)),C,e(2*i+1)) for i in range(4)])
    st_=[LineString([(-C,TOP+H*(k/4)),(2*C,TOP+H*(k/4)-3*H/2)]).buffer(H/8*.38) for k in range(-6,8)]; D[0x1FB98]=unary_union(st_).intersection(full); D[0x1FB99]=affinity.scale(D[0x1FB98],-1,1,origin=(cx,MY))
    D.update(half); D[0x1FBAF]=unary_union([box(L_,MY-t/2,R_,MY+t/2),box(cx-t/2,MY-t*2.4,cx+t/2,MY+t*2.4)]); return D
def rings(g):
    """shape -> closed rings, outer ones clockwise as TrueType wants them"""
    o=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<30: continue
        for i,r in enumerate([p.exterior,*p.interiors]):
            q=[(round(x),round(y)) for x,y in r.simplify(.4).coords[:-1]]; q=[a for a,b in zip(q,q[1:]+q[:1]) if a!=b]
            if len(q)<3: continue
            s=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])); o.append(q if (s<0)==(i==0) else q[::-1])
    return o
if __name__=='__main__':
    import sys,cairocffi as cairo; C=int(sys.argv[2]); D=make(C,2,sys.argv[3]); s=.07
    txt=['┌─┬┐╔═╦╗╓─╥╖╒═╤╕╭─╮','│ ││║ ║║║ ║║│ │││ │','├─┼┤╠═╬╣╟─╫╢╞═╪╡╰┬╯','└─┴┘╚═╩╝╙─╨╜╘═╧╛─┼┄','┏━┳┓┍━┯┑┎─┰┒╱╲╳╴╵╶╷','┣━╋┫┝━┿┥┠─╂┨┄┅┆┇┈┉┊','┗━┻┛┕━┷┙┖─┸┚╸╹╺╻╼╽╾╿','▀▁▂▃▄▅▆▇█▉▊▋▌▍▎▏▐░▒▓','░░▒▒▓▓██▔▕▖▗▘▙▚▛▜▝▞▟','⠁⠃⡇⣿⣿⢕⠿⣀⣤⣶⣿🬀🬁🬂🬃🬄🬅🬆🬞🬟',' \ue0b0 \ue0b1 \ue0b2 \ue0b3 \ue0b4 \ue0b5 \ue0b6 \ue0b7',' \ue0b8 \ue0b9 \ue0ba \ue0bb \ue0bc \ue0be \ue0d6 \ue0d7 \ue0d2 \ue0d4',' \ue0c0  \ue0c1   \ue0c2  \ue0c3 \ue0c4  \ue0c6',' \ue0c8   \ue0ca \ue0cc  \ue0cd  \ue0ce \ue0cf \ue0d0 \ue0d1','\uee00\uee01\uee02 \uee03\uee04\uee05 \uee03\uee04\uee01\uee02 \uee06\uee07\uee08\uee09\uee0a\uee0b',
     ''.join(map(chr,range(0xF5D0,0xF5E4))),''.join(map(chr,range(0xF5E4,0xF5F8))),''.join(map(chr,range(0xF5F8,0xF60C)))+'\uf60d']+[' '.join(map(chr,range(0x1FB3C+i,0x1FB3C+i+11))) for i in range(0,116,11)]
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,int(22*C*s*1),int(len(txt)*H*s)+4); c=cairo.Context(sf); c.set_source_rgb(1,1,1); c.paint(); c.set_source_rgb(0,0,0)
    for j,l in enumerate(txt):
        for i,ch in enumerate(l):
            if ord(ch) not in D: continue
            for q in rings(D[ord(ch)]):
                for k,(x,y) in enumerate(q): (c.line_to if k else c.move_to)((i*C+x)*s+2,(j*H+TOP-y)*s+2)
                c.close_path()
            c.fill()
    sf.write_to_png(sys.argv[1]); print(len(D))
