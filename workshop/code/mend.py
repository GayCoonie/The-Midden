"""mend.py - puts back what the tracer (skel) dropped. skel looks for lines, so it can lose a knob, an arrowhead, a note head, the flag on a letter, or a thin tail that is short for its width.
mend(polys, strokes) compares the source outline with the path that was found in it and returns a new list of strokes, or None if nothing is missing:
 1. a part of the source that is much thicker than the strokes and only partly accounted for becomes a painted solid (kind FILL) with the outline of the source;
 2. a thin part that no path reaches gets a stroke of its own, along its middle, from its far end to the nearest path."""
import numpy as np, cv2, math
from skimage.graph import MCP_Geometric
from skb import *
KP=.2
def px(P,x0,y1,k,sh=4): a=np.asarray([(p[0],p[1]) for p in P],float); return np.round(np.stack([(a[:,0]-x0)*k,(y1-a[:,1])*k],1)*(1<<sh)).astype(np.int32)
def raster(ps,x0,y1,w,h,k):
    acc=np.zeros((h,w),np.int16)
    for c in ps:
        a=np.asarray([(p[0],p[1]) for p in c],float); s=np.dot(a[:,0],np.roll(a[:,1],-1))-np.dot(np.roll(a[:,0],-1),a[:,1]); t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[px(c,x0,y1,k)],1,shift=4); acc+=t.astype(np.int16)*(1 if s>0 else -1)
    return (acc!=0).astype(np.uint8)
def lines(ss,x0,y1,w,h,k):
    im=np.zeros((h,w),np.uint8); dots=np.zeros((h,w),np.uint8); solid=np.zeros((h,w),np.uint8)
    for q in ss:
        if q.kind==CUT: continue
        if q.kind==DOT: x,y,r=q.p[0]; cv2.circle(dots,(int((x-x0)*k),int((y1-y)*k)),max(1,int(r*k)),1,-1); cv2.circle(im,(int((x-x0)*k),int((y1-y)*k)),max(1,int(r*k*.6)),1,-1); continue
        if q.kind==FILL: cv2.fillPoly(solid,[px(q.p,x0,y1,k)],1,shift=4); continue
        if len(q.p)==1: x,y=q.p[0][:2]; cv2.circle(im,(int((x-x0)*k),int((y1-y)*k)),1,1,-1); continue
        cv2.polylines(im,[px(q.p,x0,y1,k)],bool(q.fl&CLOSED),1,1,shift=4)
    return im,dots,solid
def cover(A,DI,cen,solid):
    """which pixels of the source are accounted for: nearer to their closest path point than the stroke is thick there"""
    cov=np.zeros_like(A); ys,xs=np.nonzero(cen)
    if len(xs):
        dd,lab=cv2.distanceTransformWithLabels(1-cen,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); r=np.zeros(lab.max()+1,np.float32); r[lab[ys,xs]]=DI[ys,xs]; cov=((dd<=r[lab]*1.12+1.6)&(A>0)).astype(np.uint8)
    if solid.any(): cov|=cv2.dilate(solid,np.ones((3,3),np.uint8))&A
    return cov
def comps(m,mn=3):
    n,l,st,ce=cv2.connectedComponentsWithStats(m,connectivity=8); return [(l==j,st[j,4]) for j in range(1,n) if st[j,4]>=mn]
def poly(m,x0,y1,k,soft=1):
    """outline of a mask in units: [(points, is it a hole)], holes wound the other way round"""
    M=cv2.resize(m.astype(np.uint8)*255,None,fx=4,fy=4,interpolation=cv2.INTER_LINEAR); M=cv2.GaussianBlur(M,(0,0),1.6*soft); cs,hi=cv2.findContours((M>=128).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    for c,h in zip(cs,hi[0] if hi is not None else []):
        hole=h[3]>=0
        if cv2.contourArea(c)<(40 if hole else 64): continue
        c=cv2.approxPolyDP(c,1.6,True)[:,0,:].astype(float); q=[(x0+(x+.5)/4/k,y1-(y+.5)/4/k,1.0) for x,y in c]
        if len(q)<3: continue
        s=sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(q,q[1:]+q[:1])); q=q if (s>0)!=hole else q[::-1]; o.append((q,hole))
    return sorted(o,key=lambda z:z[1])
def cut(ss,F,x0,y1,k,T):
    """takes the parts of strokes that run inside the new solids away, and keeps a short root in them so that nothing comes apart"""
    di=cv2.distanceTransform(F,cv2.DIST_L2,5); out=[]
    def deep(x,y):
        i=int((x-x0)*k); j=int((y1-y)*k); return 0<=j<F.shape[0] and 0<=i<F.shape[1] and di[j,i]>max(2.2,.95*T)
    for q in ss:
        if q.kind==DOT:
            if deep(*q.p[0][:2]): continue
            out.append(q); continue
        if q.kind!=STROKE: out.append(q); continue
        P=densify(q.p,8) if len(q.p)>1 else q.p; f=[deep(p[0],p[1]) for p in P]
        if not any(f): out.append(q); continue
        if q.fl&CLOSED:
            if all(f): continue
            i=f.index(True); P=P[i:]+P[:i]; f=f[i:]+f[:i]
        run_=[]; runs=[]
        for p,b in zip(P,f):
            if b:
                if run_: runs.append(run_); run_=[]
            else: run_.append(p)
        if run_: runs.append(run_)
        for r in runs:
            L=sum(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(r,r[1:]))
            if L>=14: out.append(S(r,STROKE,q.st if r[0] is P[0] else 0,q.en if r[-1] is P[-1] else 0,q.fl&~CLOSED,q.ang))
    return out
def mend(ps,ss,rad=0,trace=None):
    """rad: half the usual stroke width of the source font, in units (see usual)"""
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]+[np.asarray([(p[0],p[1]) for p in q.p],float) for q in ss]); lo=a.min(0)-60; hi=a.max(0)+60; k=min(KP,600/max(hi-lo)) if max(hi-lo)>2600 else KP
    if max(hi-lo)<420: k=.4
    x0=lo[0]; y1=hi[1]; w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2
    A=raster(ps,x0,y1,w,h,k); DI=cv2.distanceTransform(A,cv2.DIST_L2,5); cen,dots,solid=lines(ss,x0,y1,w,h,k)
    on=DI[(cen>0)&(DI>.5)]; T=max(1.2,float(np.median(on))) if len(on) else max(1.2,float(DI.max())*.6)
    wid=[(p[2],DI[min(h-1,max(0,int((y1-p[1])*k))),min(w-1,max(0,int((p[0]-x0)*k)))]) for q in ss if q.kind==STROKE for p in q.p]; wid=[d/v for v,d in wid if d>1 and v>.2]; ref=float(np.median(wid)) if len(wid)>3 else (rad*k or T)      # pixels per unit of relative width
    T=max(1.2,min(T,1.4*max(ref,rad*k) if rad else 1e9))        # a big solid must not make small losses look negligible
    cov=cover(A,DI,cen,solid); lost=A&(1-cov)
    if not lost.any(): return None
    far=cv2.distanceTransform(1-cov,cv2.DIST_L2,5) if cov.any() else np.full(A.shape,99,np.float32); big=[(m,n) for m,n in comps(lost) if (far[m].max()/T>=1.55 and n/T/T>=1.4) or n/T/T>=4.5]
    if not big: return None
    new=list(ss); F=np.zeros_like(A); did=[]
    # 1. solids: what is left of the source after a disc wider than the strokes has been rolled around inside it
    rb=max(1.27*T,2.0); core=(DI>=rb).astype(np.uint8)
    if core.any():
        back=(cv2.distanceTransform(1-core,cv2.DIST_L2,5)<rb+.6).astype(np.uint8)&A
        for m,n in comps(back,6):
            near=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0; mine=[(q,z) for q,z in big if (q&near).any()]
            if not mine: continue
            z=sum(v for _,v in mine); thick=DI[m].max()/T; seen=float(cov[m].mean())
            if not(thick>=1.62 or z/T/T>=3.2): continue
            if thick<1.8 and seen>.6: continue      # a sharp corner that the path already runs into
            G=m.copy()
            for q,_ in mine:      # corners that the disc could not get into belong to the solid, long thin tails do not
                d=cv2.distanceTransform(1-m.astype(np.uint8),cv2.DIST_L2,5); G|=q&(d<=max(1.9*T,DI[m].max()*1.25))
            G=G.astype(np.uint8)&A; F|=G; did.append(('solid',round(thick,2),int(z),round(seen,2)))
    if F.any():
        new=cut(new,F,x0,y1,k,T)
        for m,n in comps(F,6): new+= [S(q,FILL,0,0,0 if j else NEWGRP) for j,(q,_) in enumerate(poly(m,x0,y1,k))]
    # 2. strokes along thin parts
    for it in range(14):
        cen,dots,solid=lines(new,x0,y1,w,h,k); cov=cover(A,DI,cen,solid); lost=A&(1-cov)
        if not lost.any(): break
        far=cv2.distanceTransform(1-cov,cv2.DIST_L2,5) if cov.any() else DI*0+99; c=[(far[m].max()*min(n,5*T*T),m,n) for m,n in comps(lost) if far[m].max()/T>=1.45 and n/T/T>=1.2 and max(np.ptp(np.nonzero(m)[0]),np.ptp(np.nonzero(m)[1]))>=1.6*T]
        if not c: break
        _,m,n=max(c,key=lambda z:z[0]); cost=np.where(A>0,1/(DI+.35)**1.6,np.inf); seed=np.argwhere((cen|solid)>0)
        if len(seed):
            g=MCP_Geometric(cost); cum,_=g.find_costs(seed); cc=np.where(m,cum,-1); cc[~np.isfinite(cc)]=-1
            if cc.max()<=0:       # an island with no path at all: draw its own middle, end to end
                ys,xs=np.nonzero(m); s=max(range(len(ys)),key=lambda i:(xs[i]-xs.mean())**2+(ys[i]-ys.mean())**2); g=MCP_Geometric(cost); cum,_=g.find_costs([(ys[s],xs[s])]); cc=np.where(m&np.isfinite(cum),cum,-1)
        else:
            ys,xs=np.nonzero(m); s=max(range(len(ys)),key=lambda i:(xs[i]-xs.mean())**2+(ys[i]-ys.mean())**2); g=MCP_Geometric(cost); cum,_=g.find_costs([(ys[s],xs[s])]); cc=np.where(m&np.isfinite(cum),cum,-1)
        t=np.unravel_index(np.argmax(cc),cc.shape); R=np.array(g.traceback(t),float)            # from the path out to the tip
        w_=DI[R[:,0].astype(int),R[:,1].astype(int)]; j=len(R)-1; mx=np.median(w_[len(w_)//3:]) if len(w_)>3 else w_.max()
        while j>2 and w_[j]<.8*mx: j-=1                                                          # the brush has a width of its own, so stop short of the corner
        R0=R; R=R[:j+1]; w_=w_[:j+1]
        if len(R)<2: R=np.array([R[0],R[0]+[0,1]]); w_=np.array([T,T])
        # a tip that tapers off is painted as the wedge it is; a tail of even width gets a stroke
        inside=[DI[int(r[0]),int(r[1])] for r in R0 if m[int(r[0]),int(r[1])]]; root=max(DI[int(R0[0][0]),int(R0[0][1])],inside[0] if inside else 0,.5); q3=inside[int(len(inside)*.66)] if len(inside)>2 else 0
        if len(inside)>2 and len(seed) and q3<.64*root and n>=.7*T*T:
            G=(cv2.distanceTransform(1-m.astype(np.uint8),cv2.DIST_L2,5)<=1.0*T).astype(np.uint8)&A; l_=[z for z,_ in comps(G,4) if (z&m).any()]
            if l_:
                new+=[S(q,FILL,0,0,0 if j_ else NEWGRP) for j_,(q,_) in enumerate(poly(l_[0],x0,y1,k,.7))]; did.append(('wedge',round(q3/root,2),int(n)))
                before=int(lost.sum()); cen,dots,solid=lines(new,x0,y1,w,h,k)
                if int((A&(1-cover(A,DI,cen,solid))).sum())<before: continue
                break
        n_=len(R); s=max(1,int(T*.9)); pad=np.pad(R,((s,s),(0,0)),mode='edge'); ker=np.ones(2*s+1)/(2*s+1); Q=np.stack([np.convolve(pad[:,0],ker,'valid'),np.convolve(pad[:,1],ker,'valid')],1); Q[0]=R[0]; Q[-1]=R[-1]
        step=max(1,int(n_/max(2,min(24,n_/(1.4*T))))); idx=sorted(set(list(range(0,n_,step))+[n_-1])); pts=[(x0+(Q[i,1]+.5)/k,y1-(Q[i,0]+.5)/k,float(np.clip(w_[i]/ref,.45,1.25))) for i in idx]
        new.append(S(pts,STROKE,0,0,0)); did.append(('stroke',len(pts),int(n)))
    if trace is not None: trace.append(did)
    return new if did else None
def usual(items):
    """half the usual stroke width of a font: the median of thickness over relative width along the paths of some of its glyphs. items: [(polys, strokes)]"""
    o=[]
    for ps,ss in items:
        if not ps: continue
        a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]); lo=a.min(0)-60; hi=a.max(0)+60; w=int((hi[0]-lo[0])*KP)+2; h=int((hi[1]-lo[1])*KP)+2; DI=cv2.distanceTransform(raster(ps,lo[0],hi[1],w,h,KP),cv2.DIST_L2,5)
        for q in ss:
            if q.kind!=STROKE: continue
            for p in q.p:
                j=int((hi[1]-p[1])*KP); i=int((p[0]-lo[0])*KP)
                if 0<=j<h and 0<=i<w and DI[j,i]>1 and p[2]>.2: o.append(DI[j,i]/p[2]/KP)
    return float(np.median(o)) if o else 0
