"""whole.py - the last word on every traced glyph: does the pen path, drawn as thick as it says it is, still look like the outline it was found in?
score() draws both at the same size and measures what is missing and what is extra beyond a small tolerance, in square stroke widths.
A sign that fails is painted whole: its outline becomes one solid (kind FILL), which the brush then roughens, slits or rings like any other solid.
Usage: whole.py score [STORE ...]  -> out/whole.json    |    whole.py apply -> rewrites sk_STORE.skb for the glyphs listed in out/whole_pick.json"""
import sys,json,time,random
import numpy as np,cv2
from multiprocessing import Pool
from collections import defaultdict,Counter
import mendall as MA, mend as MD
from store import unpack,O
from outl import read_skb
from skb import *
def paint(ss,x0,y1,w,h,k,rad):
    im=np.zeros((h,w),np.uint8); i=0; g=lambda P: MD.px(P,x0,y1,k)
    while i<len(ss):
        q=ss[i]
        if q.kind==FILL:
            G=[g(q.p)]
            while i+1<len(ss) and ss[i+1].kind==FILL and not ss[i+1].fl&NEWGRP: i+=1; G.append(g(ss[i].p))
            cv2.fillPoly(im,G,1,shift=4)
        elif q.kind==DOT: x,y,r=q.p[0]; cv2.circle(im,(int((x-x0)*k*16),int((y1-y)*k*16)),max(16,int(r*k*16)),1,-1,shift=4)
        elif q.kind==STROKE:
            P=densify(q.p,14) if len(q.p)>1 else q.p
            if q.fl&CLOSED: P=P+[P[0]]
            for a,b in zip(P,P[1:]) if len(P)>1 else [(P[0],P[0])]:
                t=max(1,int(round((a[2]+b[2])*rad*k))); A=g([a,b]); cv2.line(im,tuple(int(v) for v in A[0]),tuple(int(v) for v in A[1]),1,t,shift=4)
        i+=1
    return im
def score(ps,ss,rad):
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]+[np.asarray([(p[0],p[1]) for p in q.p],float) for q in ss]); lo=a.min(0)-70; hi=a.max(0)+70; k=min(.3,420/max(hi-lo)); w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2
    A=MD.raster(ps,lo[0],hi[1],w,h,k); DI=cv2.distanceTransform(A,cv2.DIST_L2,5); on=(cv2.dilate(DI,np.ones((3,3),np.uint8))==DI)&(DI>.8); T=max(1.0,float(np.median(DI[on])) if on.any() else rad*k); P=paint(ss,lo[0],hi[1],w,h,k,rad)
    tol=max(1.2,.42*T); far=lambda M: cv2.distanceTransform(1-M,cv2.DIST_L2,5) if M.any() else np.full(M.shape,99,np.float32)
    ms=((A>0)&(far(P)>tol)).astype(np.uint8); ex=((P>0)&(far(A)>tol)).astype(np.uint8)
    def big(M):
        n,l,st,_=cv2.connectedComponentsWithStats(M,connectivity=8); return (float(st[1:,4].max()),float(st[1:,4].sum())) if n>1 else (0.,0.)
    m,ma=big(ms); e,ea=big(ex); U=4*T*T; return round(m/U,2),round(ma/U,2),round(e/U,2),round(ea/U,2),round((ma+ea)/max(1,float(A.sum())),3),round(float(DI.max())/T,2)
S_=None
def init(s):
    global S_; sk,src=MA.load(s); sk=read_skb(O+f'sk_{s}.skb'); ids=random.Random(1).sample(sorted(sk),min(90,len(sk))); S_=(s,sk,src,MD.usual([(src(i),unpack(sk[i])[1]) for i in ids]))
def work(ids):
    s,sk,src,rad=S_; o=[]
    for i in ids:
        ps=src(i)
        if not ps or i not in sk: continue
        o.append((i,*score(ps,unpack(sk[i])[1],rad)))
    return o
if __name__=='__main__':
    t0=time.time(); J=json.load(open(O+'whole.json')) if __import__('os').path.exists(O+'whole.json') else {}
    if sys.argv[1]=='score':
        for s in sys.argv[2:] or [g for g in MA.GID if g!='NotoSansSignWriting']+['xegy','xkhi','xMusic']:
            sk=read_skb(O+f'sk_{s}.skb'); ids=sorted(sk)
            with Pool(2,init,(s,)) as p: R=[r for x in p.map(work,[ids[i:i+120] for i in range(0,len(ids),120)],chunksize=1) for r in x]
            J[s]={str(r[0]):r[1:] for r in R}; q=np.array([r[1]+r[3] for r in R] or [0]); print(s,len(R),'largest wrong patch, percentiles 50 80 90 95 99:',np.percentile(q,[50,80,90,95,99]).round(2),'over .5:',int((q>.5).sum()),'over 1:',int((q>1).sum()),round(time.time()-t0),flush=True); json.dump(J,open(O+'whole.json','w'))
    else:
        W=json.load(open(O+'whole_pick.json'))
        for s,ids in W.items():
            sk,src=MA.load(s); cur=read_skb(O+f'sk_{s}.skb'); n=0
            for i in ids:
                ps=src(i); adv,ss=unpack(cur[i])
                if not ps: continue
                cur[i]=pack(i,[S([(p[0],p[1],1.0) for p in c],FILL,0,0,NEWGRP if j==0 else 0) for j,c in enumerate(ps)],adv,seed=struct.unpack_from('<I',cur[i],4)[0]); n+=1
            write_skb(O+f'sk_{s}.skb',list(cur.values())); print(s,'painted whole',n)
