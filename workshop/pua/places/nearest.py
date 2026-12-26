"""nearest.py [SCRIPT ...] - which letters of Fieldhand look more like the plain form of another letter of the same script than like their own? No reader needed.
Every letter is thinned to its middle line, in Fieldhand and in a plain open font, and compared by the mean distance between the lines (small shifts and sizes allowed) -> near.json, sorted by own distance / nearest other distance"""
import sys,os,json,re,collections,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from fontTools import unicodedata as UD
from skimage.morphology import skeletonize
from scipy import ndimage as ND
from multiprocessing import Pool
FD=os.environ.get('FHDIR','/home/claude/par/fonts/'); SUB='/home/claude/par/out/sub/'
FH=[FD+'FieldhandPen5-Regular.ttf',FD+'FieldhandPen5Old-Regular.ttf',FD+'FieldhandPen5Signs-Regular.ttf']
REF=[SUB+'liv.ttf',SUB+'his.ttf',SUB+'lgcx.ttf']+[SUB+f for f in sorted(os.listdir(SUB)) if f.endswith('.ttf') and f not in('liv.ttf','his.ttf','lgcx.ttf')]
_c={}
def cm(p):
    if p not in _c: _c[p]=set(TTFont(p,lazy=True).getBestCmap())
    return _c[p]
Z=72; PAD=40
def mask(p,ch,size):
    f=ImageFont.truetype(p,size,layout_engine=ImageFont.Layout.BASIC); b=f.getbbox(ch,anchor='ls')
    if b[2]-b[0]<1 or b[3]-b[1]<1: return None
    w,h=b[2]-b[0]+4,b[3]-b[1]+4; im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((2-b[0],2-b[1]),ch,font=f,fill=255,anchor='ls'); a=np.asarray(im)>110
    if not a.any(): return None
    ys,xs=np.where(a); return a[ys.min():ys.max()+1,xs.min():xs.max()+1],(b[1]-2+ys.min(),b[1]-2+ys.max()+1)
def line(a):
    s=skeletonize(np.pad(a,2)); y,x=np.where(s); return np.stack([x-2,y-2],1).astype(np.float32)
def prep(r):
    a,(t,b)=r; p=line(a); h,w=a.shape; q=p-np.array([w/2,0],np.float32); q[:,1]+=t; return q,w,h      # x from the middle, y from the base line
def field(q):
    g=np.ones((220,300),bool); x=np.clip(np.round(q[:,0]+150).astype(int),0,299); y=np.clip(np.round(q[:,1]+140).astype(int),0,219); g[y,x]=False
    return np.minimum(ND.distance_transform_edt(g),14).astype(np.float32)
def dist(q,F,pq,PF):
    best=99
    for s in(1,.93,1.07):
        for dy in(0,-3,3,-6,6):
            for dx in(0,-3,3):
                u=q*s+np.array([dx,dy],np.float32); x=np.clip(np.round(u[:,0]+150).astype(int),0,299); y=np.clip(np.round(u[:,1]+140).astype(int),0,219); d1=PF[y,x].mean()
                if d1>=best: continue
                v=(pq-np.array([dx,dy],np.float32))/s; x=np.clip(np.round(v[:,0]+150).astype(int),0,299); y=np.clip(np.round(v[:,1]+140).astype(int),0,219); d=max(d1,F[y,x].mean())*.6+.4*(d1+F[y,x].mean())/2+.05*(abs(dy)+abs(dx))/3
                best=min(best,d)
    return best
def small(q):
    g=np.zeros((22,30),np.float32); x=np.clip(((q[:,0]+150)/10).astype(int),0,29); y=np.clip(((q[:,1]+140)/10).astype(int),0,21); np.add.at(g,(y,x),1); g=ND.gaussian_filter(g,1.1); return (g/max(1e-6,np.linalg.norm(g))).ravel()
def script(sc):
    cs=[c for c in range(0x20,0x20000) if UD.script(chr(c))==sc and (UD.category(chr(c))[0] in 'LMN' or UD.category(chr(c))=='Cn')]
    f=max(FH,key=lambda p:len(cm(p)&set(cs))); r=max(REF,key=lambda p:len(cm(p)&set(cs))); cs=[c for c in cs if c in cm(f) and c in cm(r)]
    if len(cs)<3: return sc,None,[]
    A={}; B={}
    for c in cs:
        a,b=mask(f,chr(c),Z),mask(r,chr(c),Z)
        if a and b: A[c]=prep(a); B[c]=prep(b)
    # the same height for both: the middle ratio of heights
    big=[c for c in A if B[c][2]>12] or list(A); k=float(np.median([B[c][2]/max(1,A[c][2]) for c in big])); wide=[c for c in A if B[c][1]>12] or list(A); kx=float(np.median([B[c][1]/max(1,A[c][1]) for c in wide])); mid=lambda q:(q[:,1].min()+q[:,1].max())/2
    oy=float(np.median([mid(B[c][0])-k*mid(A[c][0]) for c in A])); A={c:(q*np.array([kx,k],np.float32)+np.array([0,oy],np.float32),w*kx,h*k) for c,(q,w,h) in A.items()}
    L=list(A); FA={c:field(A[c][0]) for c in L}; FB={c:field(B[c][0]) for c in L}; SB=np.stack([small(B[c][0]) for c in L]); out=[]
    for c in L:
        own=dist(A[c][0],FA[c],B[c][0],FB[c]); s=SB@small(A[c][0]); o=[]
        for i in np.argsort(-s)[:14]:
            e=L[i]
            if e==c or abs(A[c][1]-B[e][1])>max(9,.3*B[e][1]): continue
            o.append((dist(A[c][0],FA[c],B[e][0],FB[e]),e))
        o.sort(); out.append((c,round(float(own),2),[(e,round(float(d),2)) for d,e in o[:3]]))
    return sc,(os.path.basename(f),os.path.basename(r),round(k,3),round(kx,3),round(oy,1)),out
if __name__=='__main__':
    want=sys.argv[1:]; 
    with Pool(4) as p:
        R={}
        for sc,i,o in p.imap_unordered(script,want):
            R[sc]=[i,o]; bad=sorted([(o_[0][1]/max(.3,own),c,own,o_) for c,own,o_ in o if o_],key=lambda t:t[0]); print(sc,i,len(o),'letters;',sum(b[0]<1 for b in bad),'nearer to another,',sum(1<=b[0]<1.35 for b in bad),'close |',' '.join(f"{b[1]:X}>{b[3][0][0]:X}({b[0]:.2f})" for b in bad[:14] if b[0]<1.35),flush=True)
    old=json.load(open(os.environ.get('NEAR','near.json'))) if os.path.exists(os.environ.get('NEAR','near.json')) else {}; old.update(R); json.dump(old,open(os.environ.get('NEAR','near.json'),'w'))
