"""drawn.py - a solid shape the way a hand draws it: the outline in pen strokes that start and stop at the corners, the inside filled with strokes that lie side by side,
so that slivers of paper stay where two of them part. The shape itself gets the slight unevenness of a hand (Warp).

solid(P, seed, W) -> strokes, limit, sure, open
    P      shapely shape in font units, already warped
    limit  the ink may not go beyond this shape        sure   this much is black in any case       open   narrow whites that have to stay open
finish(ink, limit, sure, open) puts them together"""
import sys,math,random
sys.path.insert(0,'/home/claude/w/code')
import numpy as np, shapely
from shapely.geometry import Polygon,MultiPolygon,LineString,Point
from shapely.affinity import rotate
from shapely.ops import unary_union
from scipy import ndimage as ND
from skb import S,STROKE,DOT,FILL,CUT,PLAIN,NEWGRP,NOLIM,CLOSED
H0=44.                        # the painting program's H: a stroke's w is its half width / H
Q_=1.                         # H0/44
def pen(H):
    """a finer or broader pen than H=44"""
    global H0,Q_; H0=float(H); Q_=H0/44.
THICK=[(0,61),(15,52),(30,47),(45,39),(60,49),(75,74),(90,84),(105,95),(120,97),(135,94),(150,80),(165,69),(180,61)]      # of a stroke of w=1, by direction (penwidth.py)
parts=lambda g:[q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and not q.is_empty]
class Warp:
    """the unevenness of a hand, smooth, so that parts still fit together: lean, one side longer than the other, bowed lines and a slow waver.
    For a sign of the size z round (cx,cy)"""
    def __init__(s,seed,cx,cy,z,amount=1.):
        r=random.Random(seed*7919+13); s.c=(cx,cy); s.z=z; u=lambda a:r.uniform(-a,a)*amount
        s.rot=u(.020); s.lean=r.uniform(-.005,.045)*amount; s.kx=u(.032); s.ky=u(.032); s.bx=u(.026); s.by=u(.026); s.qx=u(.02); s.qy=u(.02)
        s.waves=[(r.uniform(.8,2.1)*math.pi/z,r.uniform(0,6.3),r.uniform(0,6.3),r.uniform(0,6.3),z*.006*amount) for _ in range(4)]
    def __call__(s,x,y):
        x=np.asarray(x,float); y=np.asarray(y,float); z=s.z/2; u=(x-s.c[0])/z; v=(y-s.c[1])/z
        dx=-s.rot*v+s.lean*v+s.kx*u*v+s.bx*(1-v*v)+s.qx*(u*u-.5); dy=s.rot*u+s.ky*u*v+s.by*(1-u*u)+s.qy*(v*v-.5)
        X=x+dx*z; Y=y+dy*z
        for w,a,b,d,A in s.waves: q=w*(math.cos(d)*(x-s.c[0])+math.sin(d)*(y-s.c[1])); X=X+A*np.sin(q+a); Y=Y+A*np.sin(q*1.13+b)
        return X,Y
    def shape(s,P,step=12.):
        P=shapely.segmentize(P,step); P=shapely.transform(P,lambda c:np.column_stack(s(c[:,0],c[:,1]))); return P if P.is_valid else P.buffer(0)
# ---- outline
def ring(co,step=5.):
    """a closed ring, evenly spaced"""
    q=np.asarray(co[:-1] if tuple(co[0])==tuple(co[-1]) else co,float); d=np.hypot(*(np.roll(q,-1,0)-q).T); L=d.sum(); n=max(8,int(L/step)); t=np.concatenate([[0],np.cumsum(d)]); s=np.linspace(0,L,n,endpoint=False); q=np.vstack([q,q[:1]])
    return np.column_stack([np.interp(s,t,q[:,0]),np.interp(s,t,q[:,1])]),L/n
def smooth(a,sig,closed): return ND.gaussian_filter1d(a,sig,axis=0,mode='wrap' if closed else 'nearest') if sig>.05 else a
def corners(p,st,win=26.,limit=.62):
    """[(index, turn)] where the outline turns sharply: more than `limit` (radians) within the window. turn>0: the ink's own corner sticks out"""
    k=max(1,int(win/st/2)); a=p-np.roll(p,k,0); b=np.roll(p,-k,0)-p; t=np.arctan2(a[:,0]*b[:,1]-a[:,1]*b[:,0],(a*b).sum(1)); u=np.abs(t); n=len(p); c=[]; m=ND.maximum_filter1d(u,2*k+1,mode='wrap')
    for i in np.nonzero((u>limit)&(u==m))[0]:
        if not c or i-c[-1]>k: c.append(int(i))
    if len(c)>1 and c[0]+n-c[-1]<=k: c.pop()
    return [(i,float(t[i])) for i in c]
class Thick:
    """how thick the shape is around a place: a map of the distance to its edge"""
    def __init__(s,P,cell=4.):
        from PIL import Image,ImageDraw
        a,b,c,d=P.bounds; s.o=(a-3*cell,b-3*cell); s.c=cell; w,h=int((c-a)/cell)+8,int((d-b)/cell)+8; im=Image.new('1',(w,h)); dr=ImageDraw.Draw(im); f=lambda r:[((x-s.o[0])/cell,(y-s.o[1])/cell) for x,y in r.coords]
        for g in parts(P):
            dr.polygon(f(g.exterior),fill=1)
            for z in g.interiors: dr.polygon(f(z),fill=0)
        s.d=ND.distance_transform_edt(np.array(im))*cell
    def __call__(s,p):
        i=np.clip(((p[:,0]-s.o[0])/s.c).round().astype(int),0,s.d.shape[1]-1); j=np.clip(((p[:,1]-s.o[1])/s.c).round().astype(int),0,s.d.shape[0]-1); return s.d[j,i]
def segments(rg,no):
    """a ring cut at its corners -> points (ink on the left), spacing, normals, [(start, count, full, turn at start, turn at end)]"""
    p,st=ring(rg.coords); a2=(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum()
    if (a2>0)==bool(no): p=p[::-1]
    m=len(p); c=corners(p,st); ps=smooth(p,6/st,True); t=np.roll(ps,-1,0)-np.roll(ps,1,0); t/=np.maximum(1e-6,np.hypot(*t.T))[:,None]; n=np.column_stack([-t[:,1],t[:,0]])
    return p,st,n,([(c[j][0],((c[(j+1)%len(c)][0]-c[j][0])%m) or m,False,c[j][1],c[(j+1)%len(c)][1]) for j in range(len(c))] if c else None)
TURN=True
def turn(th):
    """a stroke that climbs along the nib comes out thin and full of notches: the hand turns the pen for it -> nib angle"""
    return 85. if TURN and 24<th<66 else 999.
def sides(g,T,W,r,long=2.4,over=1.):
    """the long sides of a piece as pen strokes -> strokes, the band of the shape that they cover"""
    out=[]; band=[]
    for no,rg in enumerate([g.exterior]):                    # white shapes inside keep a calm edge
        p,st,n,segs=segments(rg,no); m=len(p); hw=np.max([T(p+n*s) for s in np.arange(2,W*.5+4,4)],0); hw=np.clip(hw,7,W/2)
        if segs is None: segs=[(r.randrange(m),m+int(m*r.uniform(.03,.14)),True,0,0)]          # a round line: one stroke that passes its own beginning
        for i,l,full,t0,t1 in segs:
            L=l*st; ix=(i+np.arange(l+1))%m; h=hw[ix].copy()
            if L<long*W or (h>W*.44).mean()<.8: continue      # short sides, and those of a part that runs to a point, keep a calm edge
            q=p[ix].copy(); nn=n[ix].copy(); k=0 if full else int(.35*W/st); band.append(LineString(q[k:len(q)-k]).buffer(W*.30,cap_style=2))
            if not full: k=min(l//3,max(1,int(16/st))); nn[:k]=nn[k]; nn[-k:]=nn[-k-1]      # near a corner the direction of the side counts, not the mean of both
            h=smooth(h,18/st,False); q=smooth(q,3.,False); c0=q+nn*(h*r.uniform(.84,.94))[:,None]
            if full: c0=c0+nn*(np.linspace(0,1,len(c0))[:,None]*r.uniform(-.35,.45)*h.mean())      # doesn't meet itself exactly
            else:
                for end,tn in((0,t0),(-1,t1)):               # past the corner, or not quite there
                    k=min(len(c0)-1,max(1,int(14/st))); d=c0[end]-c0[k if end==0 else -1-k]; d/=max(1e-6,np.hypot(*d)); x=r.uniform(-.1,.42 if tn>0 else .1)*h[end]*over
                    if x>0: new=(c0[end]+d*x)[None]; c0=np.vstack([new,c0]) if end==0 else np.vstack([c0,new]); h=np.concatenate([h[:1],h]) if end==0 else np.concatenate([h,h[-1:]])
            pt=list(zip(c0[::2],h[::2]))
            if len(c0)%2==0: pt.append((c0[-1],h[-1]))
            e=c0[-1]-c0[0]; an=turn(math.degrees(math.atan2(e[1],e[0]))%180) if not full and np.hypot(*e)>.95*L else 999.
            out.append(S([(float(x),float(y),float(w)/H0) for (x,y),w in pt],STROKE,fl=NOLIM,ang=an))
    return out,band
def bar(g,W,r,lo=16.,hi=1.7,long=2.1):
    """a straight limb becomes one stroke of the pen -> stroke or None"""
    if len(g.interiors) or g.area<lo*lo*2: return None
    q=g.minimum_rotated_rectangle
    if q.geom_type!='Polygon' or g.area<.84*q.area: return None
    c=np.array(q.exterior.coords)[:4]; e=[np.hypot(*(c[(i+1)%4]-c[i])) for i in range(4)]; i=int(np.argmax(e)); L,w=e[i],e[(i+1)%4]
    if L<long*w or not lo<w<hi*W: return None
    a=(c[i]+c[(i+3)%4])/2; b=(c[(i+1)%4]+c[(i+2)%4])/2; d=(b-a)/L; th=math.degrees(math.atan2(d[1],d[0]))%180; an=turn(th); t=np.interp((th-an+45)%180 if an<900 else th,*zip(*THICK)); z=w*.97/t/Q_; e0,e1=r.uniform(-.10,.10)*w,r.uniform(-.10,.10)*w; a=a+d*(.30*w-e0); b=b-d*(.30*w-e1); k=max(2,int(L/12)); bow=r.uniform(-.012,.012)*L
    if r.random()<.5 and abs(d[1])>.5: a,b=b,a
    nn=np.array([-d[1],d[0]]); return S([(*(a+(b-a)*f/k+nn*bow*math.sin(math.pi*f/k)).tolist(),z) for f in range(k+1)],STROKE,fl=NOLIM,ang=an)
def calm(P,w,amount=1.):
    """edges of small parts: corners that a brush leaves a little round, and no line exactly straight"""
    P0=P
    for a in(-6.*amount,12.*amount,-6.*amount): P=P.buffer(a,quad_segs=4)
    thin=P0.difference(P0.buffer(-8.5).buffer(11.))         # fine lines stay, and get a little stronger
    if not thin.is_empty: P=P.union(unary_union([q.buffer(3.5,quad_segs=3) for q in parts(thin) if q.area>30]))
    P=shapely.segmentize(P,14.); a=2.4*amount
    def f(c):
        x,y=c[:,0],c[:,1]; return np.column_stack([x+a*np.sin(x/w[0]+y/w[1]+w[2])+.6*a*np.sin(y/w[3]+w[4]),y+a*np.sin(y/w[0]-x/w[1]+w[5])+.6*a*np.sin(x/w[3]+w[6])])
    P=shapely.transform(P,f); return P if P.is_valid else P.buffer(0)
def sweeps(g,W,r,pitch=1.,w=.95):
    """the inside, filled with strokes that lie side by side"""
    out=[]
    for g in parts(g.buffer(-W*.40)):
        if g.area<600: continue
        x0,y0,x1,y1=g.bounds; wide=(x1-x0)/(y1-y0+1e-6); th=r.uniform(2,20) if wide>1.25 or (wide>.8 and r.random()<.6) else r.uniform(98,122); t=np.interp(th,*zip(*THICK))*w*pitch*Q_
        R=rotate(g,-th,origin=(0,0)); a,b,c,d=R.bounds; n=max(1,round((d-b)/t)); step=(d-b)/n; dr=1 if r.random()<.5 else -1; co,si=math.cos(math.radians(th)),math.sin(math.radians(th))
        for i in range(n):
            y=b+(i+.5)*step+r.uniform(-.15,.15)*step; tilt=math.tan(math.radians(r.uniform(-2.2,2.2))); m=(a+c)/2; I_=LineString([(a-20,y+(a-20-m)*tilt),(c+20,y+(c+20-m)*tilt)]).intersection(R)
            for q in getattr(I_,'geoms',[I_]):
                if q.geom_type!='LineString' or q.length<6: continue
                (xa,ya),(xb,yb)=q.coords[0],q.coords[-1]; e0,e1=(r.uniform(-34,-8) if r.random()<.3 else r.uniform(-8,14) for _ in(0,1)); L=q.length; k=max(2,int(L/12)); bow=r.uniform(-.018,.018)*L; pts=[]
                for j in range(k+1): f=j/k; x=xa-e0+(xb-xa+e0+e1)*f; yy=ya+(yb-ya)*f+bow*math.sin(math.pi*f); pts.append((x*co-yy*si,x*si+yy*co,w*r.uniform(.98,1.02)))
                out.append(S(pts if dr>0 else pts[::-1],STROKE,fl=NOLIM)); dr=-dr if r.random()<.7 else dr
    return out
def limits(P,spill=13.,close=4.5,wide=58.):
    """how far the ink may go past the shape: `spill` on the open paper, `close` in narrow whites and in inner corners"""
    N=P.buffer(wide,quad_segs=4).buffer(-wide*.99,quad_segs=4).difference(P); return P.buffer(close,join_style=1,quad_segs=4).union(P.buffer(spill,join_style=1,quad_segs=4).difference(N))
DOTS=True      # False: round spots are filled like other solids and not dabbed like the dot of the i
def solid(P,seed,W=66.,pitch=1.,spill=13.,sure=14.):
    """-> strokes, limit, sure, calm parts (they are ink already)"""
    r=random.Random(seed); w=[r.uniform(26,40),r.uniform(26,40),r.uniform(0,6),r.uniform(15,24),r.uniform(0,6),r.uniform(0,6),r.uniform(0,6)]; out=[]; base=[]; G=[g for g in parts(P) if g.area>60]
    if not G: return [],None,None,Polygon()
    T=Thick(unary_union(G))
    for g in G:
        x0,y0,x1,y1=g.bounds; A=g.area; bw,bh=x1-x0,y1-y0
        if DOTS and max(bw,bh)<2.1*W and not g.interiors and A>.70*bw*bh and .7<bw/bh<1.43 and A/g.convex_hull.area>.93 and A<.83*bw*bh: c=g.centroid; out.append(S([(c.x,c.y,math.sqrt(A/math.pi)*1.04)],DOT)); continue      # a dot
        b=bar(g,W,r)
        if b: out.append(b); continue
        st,band=sides(g,T,W,r); deep=g.buffer(-W*.86); rest=g.difference(unary_union(band+[deep])) if band or not deep.is_empty else g
        if not deep.is_empty: out+=sweeps(g,W,r,pitch*r.uniform(.97,1.09))
        out+=st; base.append(calm(rest,w) if band else calm(g,w).difference(deep))
    return out,limits(P,spill),P.buffer(-sure,join_style=1),unary_union([b for b in base if not b.is_empty])
def finish(ink,limit,sure,base,P=None):
    """the ink of the strokes, held in its limits, and the calm parts. `sure` only closes holes that are too large for a sliver. P: the shape, to know a wanted small piece from a speck"""
    A=ink.intersection(limit) if limit is not None else ink; A=A.union(base) if base is not None and not base.is_empty else A
    small=[q for q in parts(P) if q.area<900] if P is not None else []
    keep=lambda g: g.area>420 or (g.area>90 and (P is None or any(g.intersects(q) for q in small)))
    A=unary_union([Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>170 and not Polygon(h).buffer(-1.6).is_empty]) for g in parts(A) if keep(g)])      # no specks
    if sure is None or sure.is_empty: return A
    miss=sure.difference(A); big=[q for q in parts(miss) if not q.buffer(-6.5).is_empty]
    return A.union(unary_union([q.buffer(3) for q in big]).intersection(sure)) if big else A
def whiteline(p,width,seed=0,soft=.42):
    """a white line in a solid, written with the pen: points and the wanted width in units -> stroke. The pen's thick and thin are there, but a line that runs along the nib doesn't get lost"""
    p=np.asarray(p,float); d=np.hypot(*np.diff(p,axis=0).T); keep=np.r_[True,d>1e-6]; p=p[keep]
    if len(p)<2: return None
    if np.hypot(*(p[0]-p[-1]))>2:      # soft ends: a little longer
        a=p[0]-p[1]; b=p[-1]-p[-2]; p=np.vstack([p[0]+a/np.hypot(*a)*width*.30,p,p[-1]+b/np.hypot(*b)*width*.30])
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; n=max(3,int(t[-1]/12)); u=np.linspace(0,t[-1],n); q=np.column_stack([np.interp(u,t,p[:,0]),np.interp(u,t,p[:,1])]); v=np.gradient(q,axis=0); th=np.degrees(np.arctan2(v[:,1],v[:,0]))%180; T_=np.interp(th,*zip(*THICK)); T_=ND.gaussian_filter1d(T_,1.2,mode='nearest'); want=width*np.clip(.60+soft*T_/88,.78,1.04)
    return S([(float(x),float(y),float(a/b/Q_)) for (x,y),a,b in zip(q,want,T_)],STROKE,fl=NOLIM)
def plain(P,seed):
    """no strokes: only the shape with calm edges, for signs that are too small and full for the pen"""
    r=random.Random(seed); w=[r.uniform(26,40),r.uniform(26,40),r.uniform(0,6),r.uniform(15,24),r.uniform(0,6),r.uniform(0,6),r.uniform(0,6)]; return unary_union([calm(g,w) for g in parts(P) if g.area>60])
