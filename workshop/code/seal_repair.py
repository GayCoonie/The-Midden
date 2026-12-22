"""seal_repair.py - seals mended by hand after seal_clean.py: parts that the scan had flooded or lost are drawn again or taken from another seal with the same part.
Unicode's chart shows every seal in up to four old editions; it was looked at for what belongs where. ASM lists the seals that seal_fix.py builds entirely from clean parts."""
import sys,json
from outl import read_skb
from store import unpack,bbox,O
from skb import *
from geo import L as _L,V as _V,A as _A
from collections import defaultdict
ASM=[0x3E63E,0x3F218,0x3DAFE,0x3EC44,0x3D10F,0x3D06A,0x3FA35,0x3E947,0x3F7D3,0x3E8F1,0x3EBFF,0x3EA5B]
L=lambda *p,c=False: _L(*p,w=1.0,c=c); V=lambda *p,c=False: _V(*p,w=1.0,c=c)
def ring(cx,cy,rx,ry): return _A(cx,cy,rx,w=1.0,ry=ry,step=20)
INV=defaultdict(list)
for l in open('/home/claude/w/data/SealSources.txt',encoding='utf8'):
    if l.startswith('U+') and 'kSEAL_MCJK' in l: a=l.rstrip('\n').split('\t'); INV[int(a[2].split()[0],16)].append(int(a[0][2:],16))
def cen(q): b=bbox([q]); return (b[0]+b[2])/2,(b[1]+b[3])/2
def without(ss,*boxes): return [q for q in ss if not any(x0<=cen(q)[0]<=x1 and y0<=cen(q)[1]<=y1 for x0,y0,x1,y1 in boxes)]
def fit(ss,box):
    b=bbox(ss); sx=(box[2]-box[0])/max(1,b[2]-b[0]); sy=(box[3]-box[1])/max(1,b[3]-b[1]); return [S([(box[0]+(x-b[0])*sx,box[1]+(y-b[1])*sy,w*(min(sx,sy) if q.kind==DOT else 1)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
if __name__=='__main__':
    sk=read_skb(O+'sk_seal.skb'); g=lambda c: unpack(sk[c])[1]; seal=lambda u: g([c for c in INV[u] if c in sk and c not in ASM][0]); N={}
    N[0x3D966]=[L((380,750),(380,10)),V((380,610),(480,645),(575,600),(608,450),(600,250),(645,30))]
    N[0x3DCD2]=without(g(0x3DCD2),(480,590,780,700))+[L((540,690),(720,690),(728,598),(532,598),c=True),L((548,458),(712,458))]
    N[0x3EF8D]=g(0x3EF8D)+[L((545,545),(655,545)),L((550,482),(650,482))]
    N[0x3F91F]=[q for q in without(g(0x3F91F),(300,480,700,760)) if q.kind!=DOT]+[ring(380,690,50,40),ring(380,592,50,40),L((380,755),(380,732)),L((380,550),(455,430)),ring(590,690,50,40),ring(590,592,50,40),L((590,755),(590,732)),L((590,550),(510,430)),L((290,275),(480,275),(480,95),(290,95),c=True),L((385,275),(385,95)),L((290,185),(480,185))]
    N[0x3FAEF]=g(0x3FAEF)+[L((483,395),(483,150)),L((372,268),(592,268))]
    N[0x3EBEB]=g(0x3EBEB)+[L((435,365),(525,365)),L((430,305),(505,305))]
    N[0x3E849]=[q for q in g(0x3E849) if cen(q)[0]<452]+fit(g(0x3DAC0),(445,8,740,735))
    N[0x3F117]=[q for q in g(0x3F117) if cen(q)[0]<470]+fit(g(0x3E396),(480,12,755,757))
    N[0x3EBE9]=[q for q in g(0x3EBE9) if cen(q)[0]>455]+fit(seal(0x99AC),(245,5,470,690))
    N[0x3F02C]=[q for q in g(0x3F02C) if cen(q)[0]<430]+fit(g(0x3E7AD),(445,60,735,745))
    N[0x3D747]=without(g(0x3D747),(600,-20,720,70))
    N[0x3F852]=without(g(0x3F852),(300,350,450,480))+[L((300,478),(432,478),(424,375),(366,335),(308,375),c=True)]
    N[0x3F73D]=g(0x3F73D)+[L((415,520),(305,455)),L((415,410),(305,345)),L((588,520),(698,455)),L((588,410),(698,345))]
    adv=unpack(next(iter(sk.values())))[0]
    for c,ss in N.items(): sk[c]=pack(c,ss,unpack(sk[c])[0] if c in sk else adv)
    write_skb(O+'sk_seal.skb',[sk[c] for c in sorted(sk)]); json.dump([*N],open(O+'seal_hand.json','w')); print('repaired by hand',len(N),['%X'%c for c in N])
