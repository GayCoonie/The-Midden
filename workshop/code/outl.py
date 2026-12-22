"""outl.py - read outlines out of open fonts and hand them to skel as polygons (1000 upem)."""
import struct, numpy as np, math
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from skb import *
class Flat(BasePen):
    def __init__(s,gs,sc): BasePen.__init__(s,gs); s.c=[]; s.k=sc
    def _moveTo(s,p): s.c.append([p])
    def _lineTo(s,p): s.c[-1].append(p)
    def _qCurveToOne(s,a,b):
        o=s.c[-1][-1]; d=math.hypot(o[0]-a[0],o[1]-a[1])+math.hypot(a[0]-b[0],a[1]-b[1]); n=max(2,min(14,int(d*s.k/14)+2))
        for i in range(1,n+1): t=i/n; u=1-t; s.c[-1].append((u*u*o[0]+2*u*t*a[0]+t*t*b[0],u*u*o[1]+2*u*t*a[1]+t*t*b[1]))
    def _curveToOne(s,a,b,c):
        o=s.c[-1][-1]; d=math.hypot(o[0]-a[0],o[1]-a[1])+math.hypot(a[0]-b[0],a[1]-b[1])+math.hypot(b[0]-c[0],b[1]-c[1]); n=max(3,min(18,int(d*s.k/14)+3))
        for i in range(1,n+1):
            t=i/n; u=1-t; s.c[-1].append((u**3*o[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t**3*c[0],u**3*o[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t**3*c[1]))
def polys(gs,name,k=1.0):
    p=Flat(gs,k); gs[name].draw(p); return [[(x*k,y*k,1.0) for x,y in c] for c in p.c if len(c)>2]
def packpoly(key,ps,adv,rref=0,gf=0):
    b=[struct.pack('<IIffHH',key,key*2654435761&0xffffffff,float(rref),float(adv),gf,len(ps))]
    for c in ps:
        a=np.asarray(c,dtype='<f4'); b.append(struct.pack('<BBBBHf',2,0,0,0,len(a),999.0)); b.append(a.tobytes())
    return b''.join(b)
def read_skb(path):
    d=open(path,'rb').read(); n=struct.unpack_from('<I',d,4)[0]; o=8; out={}
    for _ in range(n):
        key,seed,hs,adv,gf,ns=struct.unpack_from('<IIffHH',d,o); s=o; o+=20
        for i in range(ns):
            k=struct.unpack_from('<BBBBHf',d,o); o+=10+12*k[4]
        out[key]=d[s:o]
    return out
