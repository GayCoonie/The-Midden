"""unicheck.py - every character outside Han, Hangul and Tangut against Unifont's bitmap of it, an independent drawing. Shapes are brought to the same box and compared by distance;
Unifont is only 16 pixels high, so this finds a wrong or missing part, not a matter of style. Uses the pen paths, so it can run before anything is inked. Writes out/unicheck.json, worst first."""
import sys,json,numpy as np,cv2
from collections import Counter
from ucd import *; from store import *; from skb import *; from where import table; import pickle
U=json.load(open('/home/claude/w/data/unifont.json')); W,_=table()
def bits(c):
    h=U.get(str(c))
    if not h: return None
    w=len(h)*4//16; return np.array([[int(b) for b in bin(int(h[i*w//4:(i+1)*w//4],16))[2:].zfill(w)] for i in range(16)],np.uint8)
def box(m,s,pad=6):
    ys,xs=np.nonzero(m)
    if not len(ys): return None
    m=m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8)*255; h,w=m.shape; W_=s; H_=s
    if h<.3*w: H_=max(int(s*h/w*1.6),14)
    if w<.3*h: W_=max(int(s*w/h*1.6),14)
    z=np.zeros((s+2*pad,s+2*pad),np.uint8); q=cv2.resize(m,(W_,H_),interpolation=cv2.INTER_AREA if h>H_ else cv2.INTER_LINEAR)>110; y=(s-H_)//2+pad; x=(s-W_)//2+pad; z[y:y+H_,x:x+W_]=q; return z
def path(ss):
    b=bbox(ss)
    if not b: return None
    k=min(.3,240/max(b[2]-b[0]+40,b[3]-b[1]+40)); w=int((b[2]-b[0]+40)*k)+2; h=int((b[3]-b[1]+40)*k)+2; im=np.zeros((h,w),np.uint8); t=max(2,int(46*k))
    f=lambda P: np.round(np.array([((p[0]-b[0]+20)*k,(b[3]+20-p[1])*k) for p in P])*16).astype(np.int32)
    for q in ss:
        if q.kind==CUT: continue
        if q.kind==DOT: x,y=f(q.p[:1])[0]; cv2.circle(im,(int(x),int(y)),max(16,int(q.p[0][2]*k*16)),1,-1,shift=4)
        elif q.kind==FILL: cv2.fillPoly(im,[f(q.p)],1,shift=4)
        else: cv2.polylines(im,[f(q.p)],bool(q.fl&CLOSED),1,t,shift=4)
    return im
def dist(a,b):
    da=cv2.distanceTransform(1-a,cv2.DIST_L2,5); db=cv2.distanceTransform(1-b,cv2.DIST_L2,5); u=db[a>0]; v=da[b>0]; return float(u.mean()+v.mean()),float(max(np.percentile(u,97),np.percentile(v,97)))
SKIP={'Hangul Syllables','Tangut','Tangut Supplement','Private Use Area'}
if __name__=='__main__':
    R=[]; none=0; core=pickle.load(open(O+'lgc_W.pkl','rb'))
    for c in GRAPHIC:
        b=block(c)
        if b in SKIP or (b.startswith('CJK Unified') or b.startswith('CJK Compatibility Ideo')) or c not in W: continue
        s,k=W[c]
        if s in('core','proc'): continue
        u=bits(c)
        if u is None or not u.any(): none+=1; continue
        d=skb(s)[k]; m=path(unpack(d)[1])
        if m is None: R.append((99,99,c,s)); continue
        A=box(m,64); B=box(cv2.resize(u,None,fx=8,fy=8,interpolation=cv2.INTER_NEAREST),64)
        if A is None or B is None: continue
        x,p=dist(A,B); R.append((round(x,2),round(p,1),c,s))
    R.sort(key=lambda r:-(r[0]+.35*r[1])); json.dump(R,open(O+'unicheck.json','w')); q=np.array([r[0]+.35*r[1] for r in R]); print('compared',len(R),'without a bitmap',none,'percentiles 50 80 90 95 98 99',np.percentile(q,[50,80,90,95,98,99]).round(1))
    print(Counter(block(r[2]) for r in R[:700]).most_common(50))
