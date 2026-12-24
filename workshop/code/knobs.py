"""knobs.py - finds small solid knobs that sit on a stroke (the attached dots of U+0877 to U+0879, for example) and that the pen path only holds as a widening, which the brush evens out.
A knob is a compact place in the source outline, at least 1.36 times as thick as the strokes, where no more than two strokes meet. Writes out/knobs.json: {store: {glyph: [(x, y, radius, ratio, arcs), ...]}}"""
import sys,json,numpy as np,cv2
from multiprocessing import Pool
import mendall as MA, mend as MD
from store import unpack,O
from outl import read_skb
from skb import *
S_=None
def init(s):
    global S_; sk,src=MA.load(s); sk=read_skb(O+f'sk_{s}.skb'); S_=(s,sk,src)
def find(ps,ss):
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]); lo=a.min(0)-60; hi=a.max(0)+60; k=min(.4,800/max(hi-lo)); w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2; x0,y1=lo[0],hi[1]
    A=MD.raster(ps,x0,y1,w,h,k); DI=cv2.distanceTransform(A,cv2.DIST_L2,5); on=(cv2.dilate(DI,np.ones((3,3),np.uint8))==DI)&(DI>1.0)
    if not on.any(): return []
    cen,dots,solid=MD.lines(ss,x0,y1,w,h,k); v=DI[cen>0]; v=v[v>.8]; T=float(np.median(v)) if len(v)>6 else float(np.median(DI[on])); o=[]
    n,l,st,_=cv2.connectedComponentsWithStats((DI>1.36*T).astype(np.uint8),connectivity=8)
    for j in range(1,n):
        m=l==j; r=float(DI[m].max()); y,x=np.unravel_index(np.argmax(np.where(m,DI,0)),DI.shape); bw,bh=st[j,2],st[j,3]
        if r<1.4*T or r<3 or solid[y,x] or dots[y,x] or max(bw,bh)>3.2*r: continue
        t=np.linspace(0,2*np.pi,240,endpoint=False); X=np.clip(np.round(x+1.75*r*np.cos(t)).astype(int),0,w-1); Y=np.clip(np.round(y+1.75*r*np.sin(t)).astype(int),0,h-1); f=A[Y,X]>0; arcs=int(((f)&(~np.roll(f,1))).sum()); share=float(f.mean())
        if arcs>2 or share>.42: continue
        o.append((round(x/k+x0),round(y1-y/k),round(r/k),round(r/T,2),arcs,round(share,2)))
    return o
def work(ids):
    s,sk,src=S_; o=[]
    for i in ids:
        ps=src(i)
        if ps and i in sk:
            q=find(ps,unpack(sk[i])[1])
            if q: o.append((i,q))
    return o
if __name__=='__main__':
    J={}
    for s in sys.argv[1:] or ['liv','his','NotoSansDuployan','NotoSansTifinagh','NotoSansSinhala','NotoSansSyriacWestern','NotoSansTamilSupplement','xKirat','xGurung','xOlOnal','xBeria','NotoNaskhArabic','NotoSansMono','NotoSerifDivesAkuru','NotoSerifAhom','NotoSerifDogra','NotoSerifYezidi','NotoSerifToto','NotoSerifOldUyghur','NotoSerifMakasar','NotoSerifNPHmong','NotoSerifTodhri','NotoSerifKhojki']:
        ids=sorted(read_skb(O+f'sk_{s}.skb'))
        with Pool(2,init,(s,)) as p: R=[r for x in p.map(work,[ids[i:i+200] for i in range(0,len(ids),200)],chunksize=1) for r in x]
        J[s]={str(i):q for i,q in R}; print(s,len(ids),'glyphs with a knob',len(R),flush=True)
    json.dump(J,open(O+'knobs.json','w'))
