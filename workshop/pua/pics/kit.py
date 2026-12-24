"""kit.py - a small language for pictures, and the way from a picture to pen strokes.

A picture is a text of statements split by ';'. Its grid is 100 x 100, y downwards.
  STYLE OP NUMBERS
STYLE  k            fill with colour k
       wk5          fill with w, outline of colour k and width 5
       k5           line of width 5
colours: k black, w white, i ink, g ground (a sign with a dark ground swaps the two), and the ones that a brush shows as
         hatching, as heraldry does: r red, b blue, g- is taken so G green, y yellow, o orange, v purple, n brown, c light blue, p pink, e grey, d dark blue
OP     c x y r          circle            e x y rx ry [turn]  ellipse
       R x y w h [rad]  rectangle         p x y x y ...       closed shape with corners
       s x y x y ...    smooth closed     l x y x y ...       line with corners
       q x y x y ...    smooth line       a x y r from to     arc, degrees, anticlockwise from the right
       d PATH           an SVG path       t x y h TEXT        letters of the font itself, h = height of a capital, x y = middle ('_' is a space)
       B x y x y ...    solid bar with round ends, as wide as the style says; Q: the same, smooth (limbs of people)
       u x y h CHAR [turn] [f]            a picture that the font already has, h = height, f = mirrored
       U x y h CHAR [turn] [f]            the same in the ink of the sign: light with dark lines where the ground is dark
       h x y h CHAR [turn] [f]            the same picture's silhouette, filled
       m NAME x y size [turn] [f]         a part from PART, size 100 = as large as the grid
resolve() lays the statements over each other: whatever a later shape covers is cut away, so that only strokes, solid shapes, dots and letters are left. Nothing here reads a font file."""
import re,math,functools
import numpy as np
from shapely.geometry import LineString,Polygon,MultiPolygon,Point,MultiLineString,box
from shapely.ops import unary_union
from shapely import affinity,make_valid
PART={}
HATCH='rbGyovncped'
RGB=dict(k='#1a1a1a',w='#ffffff',r='#d7262b',b='#1f55b5',G='#1e8a3c',y='#f7d117',o='#f08a1c',v='#7d3cb5',n='#8a5a2b',c='#7cc6ee',p='#f2a0b9',e='#9a9a9a',d='#14306e')
NUM=re.compile(r'-?\d+(?:\.\d+)?')
def catmull(P,closed=False,n=8):
    P=[np.array(p,float) for p in P]; m=len(P)
    if m<3: return [tuple(p) for p in P]
    out=[]; R=range(m if closed else m-1)
    for i in R:
        if closed: a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        else: b,c=P[i],P[i+1]; a=P[i-1] if i else 2*b-c; d=P[i+2] if i+2<m else 2*c-b
        t0,t1=0,max(1e-3,np.hypot(*(b-a))**.5); t2=t1+max(1e-3,np.hypot(*(c-b))**.5); t3=t2+max(1e-3,np.hypot(*(d-c))**.5); k=max(3,min(24,int(np.hypot(*(c-b))/1.1)+1))
        for j in range(k):
            t=t1+(t2-t1)*j/k; A1=(t1-t)/(t1-t0)*a+(t-t0)/(t1-t0)*b; A2=(t2-t)/(t2-t1)*b+(t-t1)/(t2-t1)*c; A3=(t3-t)/(t3-t2)*c+(t-t2)/(t3-t2)*d; B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3; out.append(tuple((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2))
    if not closed: out.append(tuple(P[-1]))
    return out
def arc(x,y,rx,ry,a,b,turn=0):
    n=max(6,int(abs(b-a)/360*2*math.pi*max(rx,ry)/1.1)); c,s=math.cos(math.radians(turn)),math.sin(math.radians(turn)); o=[]
    for i in range(n+1):
        t=math.radians(a+(b-a)*i/n); X,Y=rx*math.cos(t),-ry*math.sin(t); o.append((x+X*c-Y*s,y+X*s+Y*c))
    return o
def svg(d):
    """SVG path -> [(points, closed)]"""
    T=re.findall(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.\d*|\.\d+|\d+)',d); i=0; c=None; P=[]; out=[]; x=y=sx=sy=0; last=None
    def f():
        nonlocal i; v=float(T[i]); i+=1; return v
    while i<len(T):
        if T[i].isalpha(): c=T[i]; i+=1
        r=c.islower(); C=c.upper(); ox,oy=(x,y) if r else (0,0)
        if C=='M':
            if len(P)>1: out.append((P,False))
            x,y=f()+ox,f()+oy; P=[(x,y)]; sx,sy=x,y; c='l' if r else 'L'
        elif C=='L': x,y=f()+ox,f()+oy; P.append((x,y))
        elif C=='H': x=f()+ox; P.append((x,y))
        elif C=='V': y=f()+oy; P.append((x,y))
        elif C in 'CS':
            if C=='C': a=(f()+ox,f()+oy)
            else: a=(2*x-last[0],2*y-last[1]) if last else (x,y)
            b=(f()+ox,f()+oy); e=(f()+ox,f()+oy); n=max(4,int((math.dist((x,y),a)+math.dist(a,b)+math.dist(b,e))/1.3))
            for j in range(1,n+1): t=j/n; u=1-t; P.append(tuple(u**3*p+3*u*u*t*q+3*u*t*t*s+t**3*w for p,q,s,w in zip((x,y),a,b,e)))
            last=b; x,y=e; continue
        elif C in 'QT':
            a=(f()+ox,f()+oy) if C=='Q' else ((2*x-last[0],2*y-last[1]) if last else (x,y)); e=(f()+ox,f()+oy); n=max(4,int((math.dist((x,y),a)+math.dist(a,e))/1.3))
            for j in range(1,n+1): t=j/n; u=1-t; P.append(tuple(u*u*p+2*u*t*q+t*t*w for p,q,w in zip((x,y),a,e)))
            last=a; x,y=e; continue
        elif C=='A':
            rx,ry,ph,la,sw=f(),f(),math.radians(f()),f(),f(); e=(f()+ox,f()+oy); dx,dy=(x-e[0])/2,(y-e[1])/2; X=math.cos(ph)*dx+math.sin(ph)*dy; Y=-math.sin(ph)*dx+math.cos(ph)*dy; l=X*X/rx/rx+Y*Y/ry/ry
            if l>1: rx*=l**.5; ry*=l**.5
            q=max(0,(rx*rx*ry*ry-rx*rx*Y*Y-ry*ry*X*X)/(rx*rx*Y*Y+ry*ry*X*X or 1))**.5*(-1 if la==sw else 1); cx_,cy_=q*rx*Y/ry,-q*ry*X/rx; cx=math.cos(ph)*cx_-math.sin(ph)*cy_+(x+e[0])/2; cy=math.sin(ph)*cx_+math.cos(ph)*cy_+(y+e[1])/2; t1=math.atan2((Y-cy_)/ry,(X-cx_)/rx); t2=math.atan2((-Y-cy_)/ry,(-X-cx_)/rx); dt=t2-t1
            if sw and dt<0: dt+=2*math.pi
            if not sw and dt>0: dt-=2*math.pi
            n=max(4,int(abs(dt)*max(rx,ry)/1.1))
            for j in range(1,n+1): t=t1+dt*j/n; P.append((cx+rx*math.cos(t)*math.cos(ph)-ry*math.sin(t)*math.sin(ph),cy+rx*math.cos(t)*math.sin(ph)+ry*math.sin(t)*math.cos(ph)))
            x,y=e
        elif C=='Z':
            if len(P)>2: out.append((P,True))
            P=[(sx,sy)]; x,y=sx,sy
        last=None
    if len(P)>1: out.append((P,False))
    return out
class Item:
    __slots__=('k','pts','closed','col','w','txt','box','turn','flip')
    def __init__(s,k,pts=None,closed=False,col='k',w=0,txt=None,box=None,turn=0,flip=False): s.k=k; s.pts=pts; s.closed=closed; s.col=col; s.w=w; s.txt=txt; s.box=box; s.turn=turn; s.flip=flip
def shape(g,col):
    """a shapely shape as an item"""
    G=[q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon']; return Item('F',[list(r.coords)[:-1] for q in G for r in [q.exterior,*q.interiors]],True,col)
def clip(items,ring):
    """only what lies inside the shape"""
    c=ring if hasattr(ring,'area') else Polygon(ring); o=[]
    for q in items:
        if q.k in 'FD':
            g=poly(q.pts).intersection(c)
            if g.area>.05: o.append(q if q.k=='D' and g.area>.97*poly(q.pts).area else shape(g,q.col))
        elif q.k=='L':
            l=LineString(q.pts[0]+[q.pts[0][0]] if q.closed else q.pts[0])
            if c.contains(l): o.append(q); continue
            g=l.intersection(c)
            for z in ([g] if g.geom_type=='LineString' else getattr(g,'geoms',[])):
                if z.geom_type=='LineString' and z.length>.8: o.append(Item('L',[list(z.coords)],False,q.col,q.w))
        else: o.append(q)
    return o
def place(items,x,y,size,turn=0,flip=False):
    k=size/100; c,s=math.cos(math.radians(turn)),math.sin(math.radians(turn)); o=[]
    def f(px,py):
        a=(px-50)*k*(-1 if flip else 1); b=(py-50)*k; return x+a*c-b*s,y+a*s+b*c
    for q in items:
        r=Item(q.k,None,q.closed,q.col,q.w*k,q.txt,None,q.turn+turn if not flip else turn-q.turn,q.flip!=flip)
        if q.pts is not None: r.pts=[[f(*p) for p in l] for l in q.pts]
        if q.box: bx,by=f(q.box[0],q.box[1]); r.box=(bx,by,q.box[2]*k)
        o.append(r)
    return o
STY=re.compile(r'^([a-zA-Z])(?:([a-zA-Z])(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?))?$')
def scene(text,ink='k',ground='w'):
    if not isinstance(text,str):      # a list of texts and finished items
        o=[]
        for t in text: o+=scene(t,ink,ground) if isinstance(t,(str,list,tuple)) else [t]
        return o
    out=[]; col=lambda c:{'i':ink,'g':ground}.get(c,c)
    for part in text.replace('\n',';').split(';'):
        part=part.strip()
        if not part or part[0]=='#': continue
        t=part.split()
        if t[0]=='m':
            v=[a for a in t[2:]]; fl='f' in v; v=[float(a) for a in v if a!='f']; n=t[1]; assert n in PART,n; sub=PART[n]; it=scene(sub() if callable(sub) else sub,ink,ground); out+=place(it,v[0],v[1],v[2],v[3] if len(v)>3 else 0,fl); continue
        if t[0]=='M':      # a part in the opposite colours
            v=[a for a in t[2:]]; fl='f' in v; v=[float(a) for a in v if a!='f']; sub=PART[t[1]]; it=scene(sub,ground,ink); out+=place(it,v[0],v[1],v[2],v[3] if len(v)>3 else 0,fl); continue
        if t[0]=='U':
            a=t[1:]; fl='f' in a[4:]; z=[float(b) for b in a[4:] if b!='f']; kw=dict(txt=a[3],box=(float(a[0]),float(a[1]),float(a[2])),turn=z[0] if z else 0,flip=fl); out+=[Item('V' if ink=='w' else 'U',col='k',**kw)]; continue
        s=STY.match(t[0]); assert s,part; fill=line=None; w=0
        if s[2]: fill,line,w=col(s[1]),col(s[2]),float(s[3])
        elif s[4]: line,w=col(s[1]),float(s[4])
        else: fill=col(s[1])
        op=t[1]; a=t[2:]
        if op=='t': out.append(Item('T',col=fill,txt=a[3].replace('_',' '),box=(float(a[0]),float(a[1]),float(a[2])),turn=float(a[4]) if len(a)>4 else 0)); continue
        if op in('u','h'): fl='f' in a[4:]; z=[float(b) for b in a[4:] if b!='f']; out.append(Item('U' if op=='u' else 'H',col=fill,txt=a[3],box=(float(a[0]),float(a[1]),float(a[2])),turn=z[0] if z else 0,flip=fl)); continue
        if op=='d': L=svg(' '.join(a))
        else:
            v=[float(b) for b in a]; P=list(zip(v[::2],v[1::2]))
            if op=='c': L=[(arc(v[0],v[1],v[2],v[2],0,360)[:-1],True)]
            elif op=='e': L=[(arc(v[0],v[1],v[2],v[3],0,360,v[4] if len(v)>4 else 0)[:-1],True)]
            elif op=='R':
                x,y,W,H=v[:4]; r=v[4] if len(v)>4 else 0
                L=[([(x,y),(x+W,y),(x+W,y+H),(x,y+H)] if not r else arc(x+W-r,y+r,r,r,0,90)+arc(x+r,y+r,r,r,90,180)+arc(x+r,y+H-r,r,r,180,270)+arc(x+W-r,y+H-r,r,r,270,360),True)]
            elif op=='p': L=[(P,True)]
            elif op=='s': L=[(catmull(P,True),True)]
            elif op=='l': L=[(P,False)]
            elif op=='q': L=[(catmull(P),False)]
            elif op=='a': L=[(arc(v[0],v[1],v[2],v[2],v[3],v[4]),False)]
            elif op in('B','Q'):      # a solid bar with round ends along a line (Q: smooth); several of them in one colour run together
                l=P if op=='B' else catmull(P); g=LineString(l).buffer(w/2,quad_segs=5) if len(l)>1 else Point(l[0]).buffer(w/2); out.append(shape(g,line)); continue
            else: raise ValueError(part)
        if fill and fill!='-':
            it=Item('F',[p for p,_ in L],True,fill)
            if op=='c' and v[2]<=6.5: it.k='D'; it.w=v[2]
            out.append(it)
        if line:
            for p,c in L: out.append(Item('L',[p],c,line,w))
    return out
# ---- laying over each other
def poly(rings):
    g=None
    for r in rings:
        if len(r)<3: continue
        p=make_valid(Polygon(r)); g=p if g is None else g.symmetric_difference(p)      # a ring inside a ring is a hole
    if g is None: return Polygon()
    if g.geom_type=='GeometryCollection': g=unary_union([q for q in g.geoms if q.geom_type in('Polygon','MultiPolygon')])
    return g
class Pen:
    """strokes with a width at every point"""
    __slots__=('p','w','closed')
    def __init__(s,p,w,closed=False): s.p=p; s.w=w; s.closed=closed      # w: half widths, one for each point
    def geom(s,grow=0):
        w=np.asarray(s.w)
        if len(s.p)==1: return Point(s.p[0]).buffer(w[0]+grow)
        q=s.p+[s.p[0]] if s.closed else s.p
        if w.max()-w.min()<.15*w.max(): return LineString(q).buffer(float(np.median(w))+grow,quad_segs=6)
        v=list(w)+[w[0]] if s.closed else w; return unary_union([LineString(q[i:i+2]).buffer(float((v[i]+v[i+1])/2)+grow,quad_segs=4) for i in range(len(q)-1)])
    def minus(s,g):
        q=s.p+[s.p[0]] if s.closed else s.p
        if len(q)==1: return [] if g.contains(Point(q[0])) else [s]
        l=LineString(q)
        if not l.intersects(g): return [s]
        d=l.difference(g); L=[d] if d.geom_type=='LineString' else [x for x in getattr(d,'geoms',[]) if x.geom_type=='LineString']; L=[x for x in L if x.length>1e-6]; v=np.asarray(list(s.w)+[s.w[0]] if s.closed else s.w,float); at=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(q,q[1:])])]
        if s.closed and len(L)>1:      # the two halves at the old seam belong together
            a=[x for x in L if math.dist(x.coords[0],q[0])<1e-6]; b=[x for x in L if math.dist(x.coords[-1],q[0])<1e-6]
            if a and b and a[0] is not b[0]: L=[x for x in L if x is not a[0] and x is not b[0]]+[LineString(list(b[0].coords)+list(a[0].coords)[1:])]
        return [Pen([tuple(c) for c in x.coords],[float(np.interp(l.project(Point(c)),at,v)) for c in x.coords]) for x in L if x.length>1.2]
PITCH=6.4
def hatch(g,c,pitch=None):
    """pen lines (and dots) that stand for a colour"""
    P=pitch or PITCH; g=g.buffer(-1.1)
    if g.is_empty: return [],[]
    x0,y0,x1,y1=g.bounds; L=[]; D=[]; R=max(x1-x0,y1-y0)+20; cx,cy=50,50
    def lines(turn,p,dash=None,shift=0):
        n=int(130/p)+1
        for i in range(-n,n+1):
            if not dash: s=[LineString([(-130,i*p),(130,i*p)])]
            else: a,b=dash; o=(a+b)/2*(i%2); s=[LineString([(k*(a+b)+o,i*p),(k*(a+b)+o+a,i*p)]) for k in range(int(-130/(a+b)),int(130/(a+b))+1)]
            for l in s: yield affinity.translate(affinity.rotate(l,turn,origin=(0,0)),cx,cy)
    K={'r':(90,P,None),'b':(0,P,None),'d':(0,P*.72,None),'G':(45,P,None),'v':(-45,P*.82,None),'o':(90,P*.86,(6,3.6)),'n':(45,P*.95,(7,3.8)),'c':(0,P,(9,4.5)),'p':(-45,P*1.75,None)}
    if c=='y':
        p=P*1.05; k=0
        for i in range(int(y0/p)-1,int(y1/p)+2):
            for j in range(int(x0/p)-1,int(x1/p)+2):
                q=(j*p+(p/2 if i%2 else 0),i*p)
                if g.contains(Point(q)): D.append((*q,1.25))
        return L,D
    S=[K[c]] if c in K else [(0,P*1.15,None),(90,P*1.15,None)]
    hw={'d':1.35,'p':.85,'e':.75}.get(c,1.1)
    for turn,p,dash in S:
        for l in lines(turn,p,dash):
            if not l.intersects(g): continue
            d=l.intersection(g)
            for q in ([d] if d.geom_type=='LineString' else getattr(d,'geoms',[])):
                if q.geom_type=='LineString' and q.length>2.2: L.append(Pen([tuple(z) for z in q.coords],[hw]*len(q.coords)))
    return L,D
HOOK={}      # 'T': text -> pens in the grid, 'U': picture of the font -> (pens, solid shape); set by the font
def resolve(items,flat=False):
    """-> pens, solid shape, dots, {colour: shape}"""
    black=Polygon(); hat={}; pens=[]; dots=[]
    def cut(g,only=None):
        nonlocal black,pens,dots
        if g.is_empty: return
        if only is None:
            if not black.is_empty and black.intersects(g): black=black.difference(g)
            pens=[r for p in pens for r in p.minus(g)]
            nd=[]
            for d in dots:
                q=Point(d[0],d[1]).buffer(d[2])
                if not q.intersects(g): nd.append(d)
                else:
                    q=q.difference(g)
                    if q.area>.5: black=black.union(q)
            dots=nd
        for c in list(hat):
            if hat[c].intersects(g): hat[c]=hat[c].difference(g)
    for q in items:
        if q.k in 'HV':      # silhouette
            ps,sol=HOOK['U'](q); g0=unary_union([p.geom(.2) for p in ps]+([sol] if sol is not None else [])); g=unary_union([p.geom(.6) for p in ps]+([sol] if sol is not None else [])).buffer(1.6).buffer(-1.6); g=unary_union([Polygon(z.exterior) for z in (g.geoms if hasattr(g,'geoms') else [g]) if z.geom_type=='Polygon'])
            if q.k=='V':      # light on a dark ground: a solid picture turns white, an outlined one keeps its lines
                if sol is not None and sol.area>.45*g.area: cut(g0); continue
                cut(g); pens+=ps
                if sol is not None and not sol.is_empty: black=black.union(sol)
                continue
            q=shape(g,q.col)
        if q.k in 'FD':
            g=poly(q.pts); cut(g)
            if q.col=='k':
                if hat: cut(g.buffer(1.5),1)
                if q.k=='D': dots.append((float(np.mean([p[0] for p in q.pts[0]])),float(np.mean([p[1] for p in q.pts[0]])),math.sqrt(g.area/math.pi)))
                else: black=black.union(g)
            elif q.col in HATCH: hat[q.col]=hat.get(q.col,Polygon()).union(g)
        elif q.k=='L':
            p=Pen([tuple(z) for z in q.pts[0]],[q.w/2]*len(q.pts[0]),q.closed)
            if q.col=='w': cut(p.geom())
            else:
                if hat: cut(p.geom(1.0),1)
                pens.append(p)
        else:
            ps,sol=HOOK[q.k](q)
            if q.col=='w': cut(unary_union([p.geom(.25) for p in ps]+([sol] if sol is not None else [])))
            else:
                g=unary_union([p.geom(1.5) for p in ps]+([sol.buffer(1.2)] if sol is not None else []))
                cut(g,1); pens+=ps
                if sol is not None and not sol.is_empty: black=black.union(sol)
    for c,g in hat.items(): 
        if g.is_empty: continue
        l,d=hatch(g,c); pens+=l; dots+=d
    # a line inside a solid shape is not seen: drop it
    if not black.is_empty:
        b=black.buffer(-.3); pens=[p for p in pens if not (len(p.p)>1 and b.contains(LineString(p.p)))]
    return pens,black,dots
