"""parts.py - ways to make a private-use character: out of the family's own pen paths (Face), out of its finished outlines (own), or from a picture in the chart (traced)."""
import sys,os,re,math; sys.path[:0]=['/home/claude/w/pua/trace',__import__('os').environ.get('WS','/home/claude/w')+'/code']; os.chdir(__import__('os').environ.get('WS','/home/claude/w')+'/code')
import numpy as np
from skb import *
import cov, fam
from derive import T, Gl
from tracer import trace, half
from cstore import *
F={'W':cov.FW,'R':cov.FR}
FIT={'W':(.86,1.07),'R':(1.05,1.10)}; REF=37.5      # the chart's letters brought to the size of the family's own; half the usual stroke of the chart
SIDE={'W':24,'R':22}
def sh(ss,f): return [S([(*f(x,y),w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def ink(ss,cls='LAT',hs=1.0,m=None,adv=None,mark=None,fine=0): return dict(k='ink',ss=ss,cls=cls,hs=hs,m=m,adv=adv,mark=mark)
class Outline:
    __slots__=('x','y','on','ends','adv','dx','dy','key','bbox')
def own(st,c,name=None,vol=''):
    """a finished character of the family: outline and width. c: codepoint, or name: glyph name"""
    v,g=(vol,name) if name else fam.CM[st][c]; f=fam.T[st,v]; o=Outline(); q=f['glyf'][g]; co,en,fl=q.getCoordinates(f['glyf']); a=np.array(co,int).reshape(-1,2); o.x=a[:,0].astype(np.int32); o.y=a[:,1].astype(np.int32); o.on=(np.array(fl,np.uint8)&1); o.ends=np.array(en,np.int64); o.adv=f['hmtx'][g][0]; o.dx=o.dy=None; return o
def copy(st,c=None,name=None): o=own(st,c,name); return dict(k='copy',g=o,adv=o.adv)
def contours(o):
    a=0; r=[]
    for e in o.ends: e=int(e); r.append(slice(a,e+1)); a=e+1
    return r
def pick(o,keep):
    """only the contours that keep(x0,y0,x1,y1) allows"""
    X=[];Y=[];N=[];E=[]; n=0
    for s in contours(o):
        x,y=o.x[s],o.y[s]
        if keep(x.min(),y.min(),x.max(),y.max()): X.append(x);Y.append(y);N.append(o.on[s]); n+=len(x); E.append(n-1)
    r=Outline(); r.x=np.concatenate(X) if X else np.zeros(0,np.int32); r.y=np.concatenate(Y) if Y else r.x; r.on=np.concatenate(N) if N else r.x; r.ends=np.array(E,np.int64); r.adv=o.adv; r.dx=r.dy=None; return r
def join(*os):
    r=Outline(); r.x=np.concatenate([o.x for o in os]); r.y=np.concatenate([o.y for o in os]); r.on=np.concatenate([o.on for o in os]); e=[];n=0
    for o in os: e+=[int(v)+n for v in o.ends]; n+=len(o.x)
    r.ends=np.array(e,np.int64); r.adv=os[0].adv; r.dx=r.dy=None; return r
def move(o,f,flip=False):
    """every point through f(x,y); flip turns the contours round, which a mirror needs"""
    r=Outline(); x,y=f(o.x.astype(float),o.y.astype(float)); x=np.rint(x).astype(np.int32); y=np.rint(y).astype(np.int32); r.on=o.on.copy(); r.ends=o.ends; r.adv=o.adv; r.dx=r.dy=None
    if flip:
        x=x.copy();y=y.copy()
        for s in contours(o): x[s]=x[s][::-1]; y[s]=y[s][::-1]; r.on[s]=r.on[s][::-1]
    r.x=x; r.y=y; return r
def mirrored(st,c): o=own(st,c); return dict(k='copy',g=move(o,lambda x,y:(o.adv-x,y),True),adv=o.adv)
# ---- from the family's own pen paths
def g(st,ch):
    q=F[st].glyph(ord(ch)); 
    if q is None: raise KeyError(ch)
    return q
def G(q,**k):
    if q is None: raise KeyError('a letter is missing')
    return ink(q.s,hs=q.hs,adv=q.adv,**k)
def sc(st,ch): f=F[st]; return G(f.scaled(g(st,ch),f.xh/f.cap*1.02,hs=.92,kx=.84))
def scaled(st,ch,k,dy=0,hs=None,kx=None): return G(F[st].scaled(g(st,ch),k,0,dy,hs,kx))
def sup(st,s): f=F[st]; return G(f.run([ord(c) for c in s],.60,f.asc-f.cap*.62))
def sub(st,s): return G(F[st].run([ord(c) for c in s],.60,-150))
def enl(st,s): return G(F[st].run([ord(c) for c in s],1.32,0,0,1.0))
def lig(st,s,gap=None): f=F[st]; return G(f.run([ord(c) for c in s],1,0,-(f.nx*.42 if gap is None else gap)))
def comb(st,s,below=False,k=.46):
    f=F[st]; q=f.run([ord(c) for c in s],1)
    if q is None: raise KeyError(s)
    b=f.box(q); xc=(b[0]+b[2])/2; yo=(f.xh+58) if not below else -58-k*b[3]; ss=T(q.s,lambda x,y:((x-xc)*k,y*k+yo),k); return ink(ss,hs=.56,adv=0,mark='bottom' if below else 'top')
# ---- from the chart
_tr={}
_dt={}
def specks(c):
    if (c,'sk') not in _tr: _tr[c,'sk']=_specks(c)
    return _tr[c,'sk']
def _specks(c):
    """small solid pieces of the picture that are dots: x, y, radius, and their boxes, all in units"""
    if c not in _dt:
        import cv2
        m=pic(c); n,L,q,ce=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); r=[]
        from scipy.ndimage import distance_transform_edt as edt
        dd=edt(np.pad(m,1))[1:-1,1:-1]
        for i in range(1,n):
            x,y,w,h,a=q[i]; rad=math.sqrt(a/math.pi)/K
            if a>12 and 2*dd[L==i].max()>.70*min(w,h) and max(w,h)<1.42*min(w,h) and a>.60*w*h and rad<95 and not hole(L==i): r.append((ce[i][0]/K,(BASE-ce[i][1])/K,rad,(x/K,(BASE-y-h)/K,(x+w)/K,(BASE-y)/K)))
        _dt[c]=r
    return _dt[c]
def hole(m):
    from scipy.ndimage import binary_fill_holes
    return binary_fill_holes(m).sum()>m.sum()+3
def traced(st,c,cls='LGX',fit=None,m=None,mark=None,wk=1.0,sym=False,hs=1.0,dots=True,blob=False):
    if (c,sym) not in _tr: _tr[c,sym]=trace([c],sym=sym,tag=f'one{os.getpid()}')[c]
    ss,r=_tr[c,sym]; kx,ky=fit or FIT[st]; W=r/REF; v=[p[2] for q in ss if q.kind==STROKE for p in q.p]; md=float(np.median(v)) if v else 1
    out=[]
    if dots:
        for x,y,rd,(x0,y0,x1,y1) in specks(c):
            ss=[q for q in ss if not (x0-9<min(p[0] for p in q.p) and max(p[0] for p in q.p)<x1+9 and y0-9<min(p[1] for p in q.p) and max(p[1] for p in q.p)<y1+9)]+[S([(x,y,rd)],DOT)]
    if blob: ss=list(ss)+[S([(x,y,w)],DOT) for x,y,w in blobs(c,r)]
    for q in ss:
        if q.kind==DOT: p=[(x*kx,y*ky,w*(kx+ky)/2*1.12*wk) for x,y,w in q.p]
        elif q.kind==STROKE: p=[(x*kx,y*ky,min(w,md*1.10)*W*wk) for x,y,w in q.p]
        else: p=[(x*kx,y*ky,w) for x,y,w in q.p]
        out.append(S(p,q.kind,q.st,q.en,q.fl,q.ang))
    if mark:
        X=[x for q in out for x,_,_ in q.p]; d=(min(X)+max(X))/2; out=sh(out,lambda x,y:(x-d,y))
    return ink(out,cls,hs,m=m,mark=mark,adv=0 if mark else None)
def blobs(c,r):
    """thick round ends and knots: centre and radius of the places much thicker than the strokes"""
    from scipy.ndimage import distance_transform_edt as edt
    import cv2
    d=edt(pic(c))/K; n,L=cv2.connectedComponents((d>1.45*r).astype(np.uint8)); o=[]
    for i in range(1,n):
        q=np.where(L==i,d,0); y,x=np.unravel_index(q.argmax(),q.shape); o.append((x/K,(BASE-y)/K,float(q.max())))
    return o
def pretrace(cs,sym=False,n=4):
    from multiprocessing import Pool
    cs=[c for c in cs if (c,sym) not in _tr]; ch=[cs[i::n] for i in range(n)]
    with Pool(n) as p:
        for d in p.starmap(_job,[(x,sym,i) for i,x in enumerate(ch) if x]): _tr.update({(c,sym):v for c,v in d.items()})
def _job(cs,sym,i): return trace(cs,sym=sym,tag=f'pt{i}{int(sym)}')
# ---- joined Arabic forms, set by our own font's rules
_hb={}
def shaped(st,u,form):
    import uharfbuzz as hb
    if st not in _hb: _hb[st]=hb.Font(hb.Face(hb.Blob.from_file_path(f'{fam.WS}/fonts/{fam.NAMES[st]}-Regular.ttf' if fam.WS and st=='W' else fam.FD+fam.NAMES[st]+'-Regular.ttf')))
    b=hb.Buffer(); z='\u200d'; b.add_str((z if form in('fina','medi') else '')+chr(u)+(z if form in('init','medi') else '')); b.direction='rtl'; b.script='Arab'; hb.shape(_hb[st],b)
    f=fam.T[st,'']; go=f.getGlyphOrder(); x=0; parts=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        n=go[i.codepoint]
        if f['glyf'][n].numberOfContours>0:
            o=own(st,None,n); dx,dy=x+p.x_offset,p.y_offset; parts.append(move(o,lambda X,Y:(X+dx,Y+dy)))
        x+=p.x_advance
    o=join(*parts); o.adv=x; return dict(k='copy',g=o,adv=x)

# ---- signs: solid shapes stay solid, lines become strokes
SFIT={'W':(.96,1.0),'R':(1.05,1.06)}
_so={}
LIM={}      # code -> how thick (half, in units) a place must be to count as solid; 999: never, 0: everything
def split(c,lim=None):
    if lim is not None: return _split(c,lim)
    if (c,'sp') not in _tr: v=_split(c); _tr[c,'sp']=(None,v[1]); return v
    return _tr[c,'sp']
def _split(c,lim=None):
    """(picture of the lines, polygons of the solid shapes): the thick parts of the picture are cut out of the lines they hang on"""
    import cv2; from scipy.ndimage import distance_transform_edt as edt; from tracer import poly
    if c in _so: return _so[c]
    m=pic(c); lim=LIM.get(c,lim)
    if not m.any(): _so[c]=(m,[]); return _so[c]
    d=edt(np.pad(m,1))[1:-1,1:-1]/K; h=half(m); t=lim if lim is not None else (62 if h>30 else min(62,max(2.0*h,34)))
    if t==0: _so[c]=(m&False,poly(m)); return _so[c]
    core=d>t; out=edt(~core)/K; S_=m&(out<=t*1.02); n,L=cv2.connectedComponents(S_.astype(np.uint8),connectivity=8); n0,L0=cv2.connectedComponents(m.astype(np.uint8),connectivity=8)
    for i in range(1,n):
        q=L==i; ys,xs=np.nonzero(q); w,hh=xs.max()-xs.min()+1,ys.max()-ys.min()+1
        if (d[q].max()<1.22*t and q.sum()/K/K<(3.2*t)**2) or (max(w,hh)/K<190 and max(w,hh)<1.42*min(w,hh) and (L0==L0[ys[0],xs[0]]).sum()<1.25*q.sum()): S_&=~q       # a bulge where strokes meet, or a dot
    if not S_.any(): _so[c]=(m,[]); return _so[c]
    # a whole piece that is mostly solid stays whole
    for i in range(1,n0):
        q=L0==i
        if (S_&q).sum()>.80*q.sum(): S_|=q
    ein=edt(S_)/K; T_=m&~(ein>min(.6*t,22)); n,L,st,_=cv2.connectedComponentsWithStats((m&~S_).astype(np.uint8),connectivity=8); keep=np.zeros_like(m)
    for i in range(1,n):
        q=L==i
        if d[q].max()>.45*h and (max(st[i][2],st[i][3])/K>1.6*h*1.6 or not (cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0)[S_].any()): keep|=q
    near=edt(~keep)/K if keep.any() else np.full(m.shape,1e9); T_=keep|(T_&S_&(near<min(.6*t,22)))
    P=[p for p in poly(S_)]
    _so[c]=(T_,P); return _so[c]
def _sj(cs,i):
    P={c:_split(c)[0] for c in cs}; P={c:m for c,m in P.items() if m.any()}
    return trace(list(P),sym=True,tag=f'sg{i}',pics=P) if P else {}
def presign(cs,n=4):
    from multiprocessing import Pool
    cs=[c for c in cs if (c,'sg') not in _tr]; ch=[cs[i::n] for i in range(n)]
    with Pool(n) as p:
        for x,d in zip(ch,p.starmap(_sj,[(x,i) for i,x in enumerate(ch)])): _tr.update({(c,'sg'):d.get(c,([],20.)) for c in x})
def sign(st,c,cls=None,fit=None,m=None,mark=None,wk=1.0,hs=1.0,dy=0,adv=None):
    if (c,'sg') not in _tr: _tr[c,'sg']=_sj([c],f'x{os.getpid()}').get(c,([],20.))
    ss,r=_tr[c,'sg']; kx,ky=fit or SFIT[st]; md=[p[2] for q in ss if q.kind==STROKE for p in q.p]; md=float(np.median(md)) if md else 1; cls=cls or ('LGX' if r>27 else 'SYM'); W=r/(REF if cls=='LGX' else 30); out=[S([(x*kx,y*ky,1) for x,y,_ in p],FILL) for p in split(c)[1]]
    for x,y,rd,(x0,y0,x1,y1) in specks(c): ss=[q for q in ss if not (x0-9<min(p[0] for p in q.p) and max(p[0] for p in q.p)<x1+9 and y0-9<min(p[1] for p in q.p) and max(p[1] for p in q.p)<y1+9)]+[S([(x,y,rd)],DOT)]
    for q in ss:
        if q.kind==DOT: out.append(S([(x*kx,y*ky+dy,w*(kx+ky)/2*1.08) for x,y,w in q.p],DOT))
        elif q.kind==STROKE: out.append(S([(x*kx,y*ky+dy,min(w,md*1.15)*W*wk) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang))
        else: out.append(S([(x*kx,y*ky+dy,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang))
    if mark: X=[x for q in out for x,_,_ in q.p]; d=(min(X)+max(X))/2; out=sh(out,lambda x,y:(x-d,y))
    return ink(out,cls,hs,m=m,mark=mark,adv=0 if mark else adv)
