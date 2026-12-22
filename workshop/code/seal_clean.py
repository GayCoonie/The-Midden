"""seal_clean.py - second cleaning of the traced seals, before seal_fix.py puts them on the em.
 1. The scanned pages had ruled lines, and some of them cross the characters. Thin, straight, long lines are taken out of the source outline and the character is traced again.
 2. Small strokes and tips that the tracer dropped are put back (mend.py).
 3. Characters whose inside had filled up with ink in the scan have lost their detail for good. They are listed in out/seal_blob.json, and seal_fix.py assembles them from clean seal parts instead.
Starts from out/raw_seal.skb and out/premend/sk_seal.skb (first tracing) and writes out/sk_seal.skb, so it can be run again."""
import sys,json,os,shutil,subprocess,random
import numpy as np,cv2
from multiprocessing import Pool
from collections import Counter
from outl import read_skb,packpoly
from store import unpack,O
from skb import *
import mend as MD
PM=O+'premend/'
if not os.path.exists(PM+'sk_seal.skb'): shutil.copy2(O+'sk_seal.skb',PM+'sk_seal.skb')
RAW=read_skb(O+'raw_seal.skb')
def rp(d): return [[tuple(p) for p in q.p] for q in unpack(d)[1] if q.kind==FILL]
def mask(ps,k=1.0,pad=24):
    a=np.concatenate([np.array([(p[0],p[1]) for p in q]) for q in ps]); lo=a.min(0)-pad; hi=a.max(0)+pad; w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2; return MD.raster(ps,lo[0],hi[1],w,h,k),lo[0],hi[1]
def width(A):
    D=cv2.distanceTransform(A,cv2.DIST_L2,5); r=D[(cv2.dilate(D,np.ones((3,3),np.uint8))==D)&(D>3)]; return 2*float(np.median(r)) if len(r) else 40.0
def runs(row):
    d=np.flatnonzero(np.diff(np.concatenate([[0],row,[0]]))); return list(zip(d[::2],d[1::2]))
def knit(A):
    """a stroke that seams have chopped across: gaps of up to .62 of the stroke width between two ends that face each other are filled"""
    B=A.copy(); T=width(A); g=int(min(.62*T,28)); n_=0
    if g<5: return B,0
    for ax in (0,1):
        M=(B if ax==0 else B.T).copy(); add=(cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((g|1,1),np.uint8))&(1-M)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(add,connectivity=8)
        for j in range(1,n):
            x,y,w,h,a=[int(v) for v in st[j]]
            if not(.42*T<=w<=1.75*T) or h>g+1 or a<.4*w*2 or y<2 or y+h+2>M.shape[0]: continue
            up=[r for r in runs(M[y-2]) if r[1]>x and r[0]<x+w]; dn=[r for r in runs(M[y+h+1]) if r[1]>x and r[0]<x+w]
            if len(up)!=1 or len(dn)!=1: continue
            u,d=up[0],dn[0]; ov=min(u[1],d[1])-max(u[0],d[0])
            if max(u[1]-u[0],d[1]-d[0])>2.1*T or ov<.7*min(u[1]-u[0],d[1]-d[0]) or ov<.4*T: continue
            mid=y+h//2; lft=M[mid,max(0,x-int(.35*T)):x]; rgt=M[mid,x+w:x+w+int(.35*T)]
            if lft.mean()>.3 or rgt.mean()>.3: continue          # the corner of a counter, not a cut
            M|=(l==j).astype(np.uint8); n_+=1
        B=M if ax==0 else M.T.copy()
    return B,n_
def heal(A,loose=False):
    """a stem that the scan split lengthwise: a straight white slit, at most 20 units wide and at least 90 long, with ink on both sides, is filled in"""
    B=A.copy(); n_=0; T=60.0 if loose else width(A)
    for ax in (0,1):
        M=(B if ax==0 else B.T).copy(); W=1-M; op=cv2.morphologyEx(W,cv2.MORPH_OPEN,np.ones((21,1),np.uint8)); slit=cv2.morphologyEx((W&(1-op)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((1,14),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(slit,connectivity=8)
        for j in range(1,n):
            if st[j,2]>=90 and st[j,3]<=24:
                x,y,w,h=[int(v) for v in st[j,:4]]; up=M[max(0,y-9):y,x:x+w].sum(0)>0; dn=M[y+h:y+h+9,x:x+w].sum(0)>0
                both=float((up&dn).mean()); thin=np.median(np.minimum(M[max(0,y-30):y,x:x+w].sum(0),M[y+h:y+h+30,x:x+w].sum(0)))
                if both>.8 and thin<min(24,.62*T) and h<=.6*T: M|=(l==j).astype(np.uint8); n_+=1
        B=M if ax==0 else M.T.copy()
    return B,n_
def unrule(A,mn=118,th=19,loose=False):
    """takes thin straight lines out of a mask (1 pixel = 1 unit); returns the cleaned mask and what was removed"""
    B,healed=heal(A,loose); info=[('heal',healed,0)] if healed else []
    for ax in (0,1):
        M=(B if ax==0 else B.T).copy(); op=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((th,1),np.uint8)); res=(M&(1-op)).astype(np.uint8); run=cv2.morphologyEx(res,cv2.MORPH_OPEN,np.ones((1,22),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(run,connectivity=8)
        C=[(j,*[int(v) for v in st[j]]) for j in range(1,n) if st[j,2]>=22 and st[j,3]<=th+4]; C.sort(key=lambda s:s[2]+s[4]/2); G=[]
        for s in C:
            m=s[2]+s[4]/2
            if G and abs(G[-1][0]-m)<8: G[-1][1].append(s); G[-1][0]=float(np.mean([q[2]+q[4]/2 for q in G[-1][1]]))
            else: G.append([m,[s]])
        cut=np.zeros_like(M)
        for m,g in G:
            L=sum(s[3] for s in g)
            if L<mn: continue
            y0=min(s[2] for s in g); y1=max(s[2]+s[4] for s in g); near=0.0      # half of a split stem? then the other half runs beside it all the way
            for a,b in ((max(0,y0-26),y0),(y1,y1+26)): near=max(near,sum(float((M[a:b,s[1]:s[1]+s[3]].sum(0)>=5).sum()) for s in g)/L)
            if near>.8: info.append(('half',L,round(m/M.shape[0],2))); continue
            if len(g)==1 and L<230:       # a thin line shut in between two strokes belongs to the character
                _,x,y,w,h=g[0][:5]; yy=slice(max(0,y-3),y+h+3)
                if op[yy,max(0,x-17):x+2].any() and op[yy,x+w-2:x+w+17].any(): info.append(('inner',L,round(m/M.shape[0],2))); continue
            info.append(('hv'[ax],L,round(m/M.shape[0],2)))
            for s in g: cut|=(l==s[0]).astype(np.uint8)
        if cut.any():
            cut=cv2.dilate(cut,np.ones((5,3),np.uint8))&(1-op); M=M&(1-cut); B=M if ax==0 else M.T.copy()
    if any(i[0] in 'hv' for i in info):      # crumbs that hung on the rule
        n,l,st,_=cv2.connectedComponentsWithStats(B,connectivity=8); tot=int(B.sum())
        for j in range(1,n):
            if st[j,4]<max(150,.004*tot) or min(st[j,2],st[j,3])<9 and st[j,4]<900: B[l==j]=0
    if not loose and any(i[0]=='half' for i in info): return unrule(A,mn,th,True)
    B,k=knit(B)
    if k: info.append(('knit',k,0))
    return B,info
def work(c):
    ps=rp(RAW[c]); A,x0,y1=mask(ps); B,info=unrule(A)
    if not any(i[0] in('h','v','heal','knit') for i in info): return c,None,None
    if B.sum()<.12*A.sum() or B.sum()<9000: return c,'gone',info
    return c,[(q,h) for q,h in MD.poly(B,x0,y1,1.0,.8)],info
S_=None
def init(p,rad):
    global S_; S_=(read_skb(p[0]),read_skb(p[1]),rad)
def blobs(ps,rad):
    """how much of the character is flooded: thickness of the fattest spot in stroke widths, and the area of all the fat spots in square stroke widths"""
    A,x0,y1=mask(ps,.5); D=cv2.distanceTransform(A,cv2.DIST_L2,5); T=float(np.median(D[D>0]))*2 if (D>0).any() else 1; on=cv2.dilate(D,np.ones((3,3),np.uint8))==D; r=D[on&(D>1.5)]; T=float(np.median(r)) if len(r) else T
    core=(D>1.75*T).astype(np.uint8); back=(cv2.distanceTransform(1-core,cv2.DIST_L2,5)<1.75*T).astype(np.uint8)&A if core.any() else core; return float(D.max()/T),float(back.sum()/(4*T*T)),T/.5
def hollow(ss,rad):
    """a patch thicker than two stroke widths is a small box or loop that filled up with ink: its outer edge is still right, so it is drawn as a loop just inside that edge"""
    out=[]; i=0; n_=0
    while i<len(ss):
        if ss[i].kind!=FILL: out.append(ss[i]); i+=1; continue
        j=i+1
        while j<len(ss) and ss[j].kind==FILL and not ss[j].fl&NEWGRP: j+=1
        g=ss[i:j]; i=j; a=np.concatenate([np.array([(p[0],p[1]) for p in q.p]) for q in g]); lo=a.min(0)-12; hi=a.max(0)+12; w=int(hi[0]-lo[0])+2; h=int(hi[1]-lo[1])+2; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(np.array([((p[0]-lo[0]),(hi[1]-p[1])) for p in q.p])*16).astype(np.int32) for q in g],1,shift=4); D=cv2.distanceTransform(m,cv2.DIST_L2,5)
        if D.max()<2.15*rad: out+=g; continue
        inner=(D>=.92*rad).astype(np.uint8); cs,_=cv2.findContours(cv2.resize(inner*255,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR).__ge__(128).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); ok=False
        for c in cs:
            if cv2.contourArea(c)<4*(1.7*rad)**2: continue
            q=c[:,0,:].astype(float); k=9; q=np.stack([np.convolve(np.concatenate([q[-k:,t],q[:,t],q[:k,t]]),np.ones(2*k+1)/(2*k+1),'valid') for t in (0,1)],1); q=q[::14]
            if len(q)<6: continue
            out.append(S([(lo[0]+x/2,hi[1]-y/2,1.0) for x,y in q],STROKE,0,0,CLOSED)); ok=True
        if ok: n_+=1
        else: out+=g
    return out,n_
def fix(c):
    raw,sk,rad=S_; ps=rp(raw[c]); adv,ss=unpack(sk[c]); tr=[]; n=MD.mend(ps,ss,rad,trace=tr); t=tr[0] if tr else []
    if n:
        n,k=hollow(n,max(rad,.5*width(mask(ps)[0])))
        if k: t=t+[('hollow',k,0)]
    return c,(pack(c,n,adv) if n else None),t,blobs(ps,rad)
if __name__=='__main__':
    ids=sorted(RAW)
    with Pool(2) as p: R=p.map(work,ids,chunksize=64)
    ruled={c:i for c,q,i in R if i}; gone=[c for c,q,i in R if q=='gone']; new={c:q for c,q,i in R if q and q!='gone'}; print('ruled',len(ruled),'nothing left of',['%X'%c for c in gone])
    raw2=dict(RAW)
    for c,q in new.items():
        _,_,rr,adv,gf,_=struct.unpack_from('<IIffHH',RAW[c]); raw2[c]=packpoly(c,[p for p,_ in q],adv,rr,gf)
    write_skb(O+'raw_seal2.skb',[raw2[c] for c in ids]); write_skb('/tmp/sr.skb',[raw2[c] for c in sorted(new)]); subprocess.run(['./skel','/tmp/sr.skb','/tmp/ss.skb','SM=0.9','PRUNE=1.7'],check=True)
    sk=read_skb(PM+'sk_seal.skb'); got=read_skb('/tmp/ss.skb'); sk.update(got); print('traced again',len(got)); write_skb('/tmp/sk1.skb',[sk[c] for c in ids])
    rad=MD.usual([(rp(raw2[i]),unpack(sk[i])[1]) for i in random.Random(1).sample(ids,120)]); print('usual half width',round(rad,1))
    with Pool(2,init,((O+'raw_seal2.skb','/tmp/sk1.skb'),rad)) as p: F=p.map(fix,ids,chunksize=64)
    blob={c:b for c,_,_,b in F}; how={c:h for c,d,h,_ in F if h}; m=0
    for c,d,h,b in F:
        if d: sk[c]=d; m+=1
    for c in gone: sk.pop(c)
    write_skb(O+'sk_seal.skb',[sk[c] for c in sorted(sk)]); print('mended',m)
    json.dump({'ruled':{str(c):i for c,i in ruled.items()},'gone':gone,'blob':{str(c):b for c,b in blob.items()},'mended':{str(c):h for c,h in how.items()}},open(O+'seal_clean.json','w'),default=float)
    q=np.array([b[1] for b in blob.values()]); print('flooded area percentiles',np.percentile(q,[50,90,95,98,99,99.5]).round(1))
