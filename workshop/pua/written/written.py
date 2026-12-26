"""written.py - solid signs the way a hand fills them. The painting program fills an area right up to its outline, so hearts, telephones and icons looked cut out.
rewrite(strokes, seed, style) changes a sign before it is inked: the whole sign gets the slight unevenness of a hand (Warp in drawn.py, from Fieldhand), every long side of an area becomes a stroke of the pen that starts and stops at the corners, sometimes a little past them, and what is left inside is filled as before.
record(r, style) does it to a packed record. Small signs and areas thinner than a stroke only get the unevenness."""
import sys,math,random,struct; sys.path[:0]=['/home/claude/w/pua/written','/home/claude/w/pua/newlines','/home/claude/w/code']
import numpy as np, shapely, handdrawn as drawn, zig      # not "drawn": the music programs have a file of that name
from shapely.geometry import Polygon
from shapely.ops import unary_union
from skb import S,pack,STROKE,DOT,FILL,CUT,HAIR,PLAIN,NEWGRP,NOLIM,CLOSED
BIG=9000.      # smallest area that counts as a solid, in square units
parts=drawn.parts
def poly(fs):
    """a group of FILL rings -> area. A ring inside another one is a hole"""
    P=None
    for f in fs:
        q=Polygon([v[:2] for v in f.p])
        if not q.is_valid: q=q.buffer(0)
        P=q if P is None else P.symmetric_difference(q)
    return P if P.is_valid else P.buffer(0)
def fills(P,fl):
    out=[]
    for g in parts(P):
        for h,r in enumerate([g.exterior,*g.interiors]):
            c=list(r.coords)[:-1]; a=sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(c,c[1:]+c[:1]))
            if (a>0)==bool(h): c=c[::-1]
            out.append(S([(x,y,1.) for x,y in c],FILL,fl=(fl|NEWGRP if h==0 else fl&~NEWGRP)))
    return out
def big(ss): return any(q.kind==FILL and abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q.p,q.p[1:]+q.p[:1])))/2>BIG for q in ss)
THIN=27.      # half as wide as an area has to be to get waves or strokes at its sides
SET={'W':dict(W=74.,inset=7.,wave=1.,reach=.93),'R':dict(W=96.,inset=5.,wave=2.6,reach=.9)}
def rewrite(ss,seed,st,amount=1.,**kw):
    if not big(ss): return ss
    k={**SET[st],**kw}; X=np.array([v[:2] for q in ss for v in q.p],float); x0,y0=X.min(0); x1,y1=X.max(0); z=max(x1-x0,y1-y0); w=drawn.Warp(seed,(x0+x1)/2,(y0+y1)/2,max(z,260.),amount); r=random.Random(seed); out=[]; i=0; drawn.TURN=False
    r7=lambda:[r.uniform(26,40),r.uniform(26,40),r.uniform(0,6),r.uniform(15,24),r.uniform(0,6),r.uniform(0,6),r.uniform(0,6)]
    while i<len(ss):
        q=ss[i]
        if q.kind!=FILL:
            a,b=w([v[0] for v in q.p],[v[1] for v in q.p]); out.append(S([(float(x),float(y),*v[2:]) for x,y,v in zip(a,b,q.p)],q.kind,q.st,q.en,q.fl,q.ang)); i+=1; continue
        j=i+1
        while j<len(ss) and ss[j].kind==FILL and not ss[j].fl&NEWGRP: j+=1
        P=poly(ss[i:j]); fl=q.fl; i=j
        for g in parts(P):
            g=w.shape(g)
            for h in parts(g):
                x0,y0,x1,y1=h.bounds; f=fl
                if h.area<2600 or min(x1-x0,y1-y0)<44: out+=fills(drawn.calm(h,r7(),.6),f); continue
                T=drawn.Thick(h); o=[]
                if k['wave']<2:
                    o,_=drawn.sides(h,T,k['W'],r,long=1.1)
                    for s in o: s.p=[(x,y,v*drawn.H0/pen(st)) for x,y,v in s.p]
                core=drawn.calm(Polygon(h.exterior).buffer(-k['inset'] if o else 0),r7(),k['wave']); q_=r7(); inn=[drawn.calm(Polygon(c),q_,min(1.2,k['wave'])) if Polygon(c).area>9000 else Polygon(c) for c in h.interiors]      # small windows keep their corners
                if inn: core=core.difference(unary_union(inn))
                # lines that belong to the area, like the stem of a flag or the frame of a letter: the wave would cut them through
                thin=h.difference(h.buffer(-THIN).buffer(THIN+6)).buffer(0); thin=[g_ for g_ in parts(thin) if g_.area>500 and max(g_.bounds[2]-g_.bounds[0],g_.bounds[3]-g_.bounds[1])>40]
                if thin:
                    even=drawn.calm(h,r7(),.5); even=even if even.is_valid else even.buffer(0); core=unary_union([core.buffer(0),even.intersection(unary_union(thin).buffer(22))]).buffer(0)
                out+=fills(core,f)+o
    return out
H={'W':47.,'R':60.}
def pen(st): return H[st]
def record(r,st,**kw):
    ss=zig.strokes(r)
    if not big(ss): return r
    key,seed,hs,adv,fine,_=struct.unpack_from('<IIffHH',r,0); return pack(key,rewrite(ss,key&0xffffff,st,**kw),adv,hs,seed,fine)
