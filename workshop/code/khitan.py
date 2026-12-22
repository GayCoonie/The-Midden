"""khitan.py - Khitan Small Script. GlyphWiki draws each stroke as a pair of overlapping tapers, which starved the brush of room, so the centre lines come from Noto Serif Khitan Small Script instead."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,subprocess
from fontTools.ttLib import TTFont
from outl import *; from skb import S; from ucd import *; from store import skb,unpack
O='/home/claude/w/out/'
f=TTFont('/home/claude/w/src/noto/fonts/NotoSerifKhitanSmallScript/unhinted/ttf/NotoSerifKhitanSmallScript-Regular.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=1000/f['head'].unitsPerEm; recs=[]; gone=[]
for c in range(0x18b00,0x18d00):
    if c not in GSET: continue
    p=polys(gs,cm[c],k) if c in cm else None
    if not p: gone.append('%X'%c); continue
    recs.append((c,p,gs[cm[c]].width*k))
def width(recs):      # the median pen width of the source, so that a normal stroke comes out at full weight
    import random,numpy as np
    write_skb('/tmp/k0.skb',[packpoly(i,p,a,0,4) for i,(_,p,a) in enumerate(random.Random(5).sample(recs,90))]); subprocess.run(['./skel','/tmp/k0.skb','/tmp/k1.skb','BLOB=9999'],check=True)
    return float(np.median([w for d in read_skb('/tmp/k1.skb').values() for q in unpack(d)[1] if q.kind==0 for _,_,w in q.p]))*45
rr=width(recs); print('reference width',round(rr,1))
write_skb(O+'raw_xkhi.skb',[packpoly(c,p,a,rr,0) for c,p,a in recs]); subprocess.run(['./skel',O+'raw_xkhi.skb',O+'sk_xkhi.skb'],check=True)
m=read_skb(O+'sk_xkhi.skb')
# the few Noto lacks: ink their GlyphWiki pairs as plain fat lines, melt each pair into one shape, and take the centre line of that
W=[skb('sini')[int(g,16)] for g in gone]; write_skb('/tmp/k2.skb',W)
subprocess.run(['./brush','W','/tmp/k2.skb','/tmp/k2.oub','H=34','FRAC=0','ROUGH=0','SLIT=0','RHO=9','NEAR=60','CELL=4','TOL=1','AXIS=0'],check=True)
from skb import read_oub
R=[]
for key,g in read_oub('/tmp/k2.oub'):
    a=0; P=[]
    for e in g.ends:
        e=int(e); n=e-a+1; pts=[(float(g.x[i]),float(g.y[i]),int(g.on[i])) for i in range(a,e+1)]; a=e+1; full=[]
        for i,(x,y,o) in enumerate(pts):
            x2,y2,o2=pts[(i+1)%n]; full.append((x,y,o))
            if not o and not o2: full.append(((x+x2)/2,(y+y2)/2,1))
        s0=next(i for i,q in enumerate(full) if q[2]); full=full[s0:]+full[:s0]+[full[s0]]; out=[full[0][:2]+(1.0,)]; i=1
        while i<len(full):
            if full[i][2]: out.append(full[i][:2]+(1.0,)); i+=1
            else:
                x0,y0,_=out[-1]; xc,yc,_=full[i]; x1,y1,_=full[i+1]
                for t in (.25,.5,.75,1): u=1-t; out.append((u*u*x0+2*u*t*xc+t*t*x1,u*u*y0+2*u*t*yc+t*t*y1,1.0))
                i+=2
        P.append(out)
    R.append(packpoly(key,P,g.adv,40.0,0))
write_skb('/tmp/k3.skb',R); subprocess.run(['./skel','/tmp/k3.skb','/tmp/k4.skb'],check=True); 
from skb import pack
for key,d in read_skb('/tmp/k4.skb').items():      # their frame is smaller than Noto's: bring them up to size
    adv,ss=unpack(d); ss=[S([(500+(x-490)*1.17,310+(y-326)*1.17,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]; m[key]=pack(key,ss,adv)
m[0x18cff]=skb('sini')[0x18cff]      # a plain square
write_skb(O+'sk_xkhi.skb',list(m.values())); print('khitan',len(m),'from Noto',len(recs),'from GlyphWiki',gone)
