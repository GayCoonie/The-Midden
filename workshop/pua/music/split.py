"""split.py - parts._split for notation: a thin line beside a thick one stays (made from trace/parts.py)"""
import numpy as np
from cstore import K
from tracer import half
_so2={}; LIM={}
from tracer import poly as _poly
def pic(c): import parts; return parts.pic(c)
def poly(m): return _poly(m,K,1200)
def split_thin(c,lim=None):
    """(picture of the lines, polygons of the solid shapes): the thick parts of the picture are cut out of the lines they hang on"""
    import cv2; from scipy.ndimage import distance_transform_edt as edt; from tracer import poly
    if c in _so2: return _so2[c]
    m=pic(c); lim=LIM.get(c,lim)
    if not m.any(): _so2[c]=(m,[]); return _so2[c]
    d=edt(np.pad(m,1))[1:-1,1:-1]/K; h=half(m); t=lim if lim is not None else (62 if h>30 else min(62,max(2.0*h,34)))
    if t==0: _so2[c]=(m&False,poly(m)); return _so2[c]
    core=d>t; out=edt(~core)/K; S_=m&(out<=t*1.02); n,L=cv2.connectedComponents(S_.astype(np.uint8),connectivity=8); n0,L0=cv2.connectedComponents(m.astype(np.uint8),connectivity=8)
    for i in range(1,n):
        q=L==i; ys,xs=np.nonzero(q); w,hh=xs.max()-xs.min()+1,ys.max()-ys.min()+1
        if (d[q].max()<1.22*t and q.sum()/K/K<(3.2*t)**2) or (max(w,hh)/K<190 and max(w,hh)<1.42*min(w,hh) and (L0==L0[ys[0],xs[0]]).sum()<1.25*q.sum()): S_&=~q       # a bulge where strokes meet, or a dot
    if not S_.any(): _so2[c]=(m,[]); return _so2[c]
    # a whole piece that is mostly solid stays whole
    for i in range(1,n0):
        q=L0==i
        if (S_&q).sum()>.80*q.sum(): S_|=q
    ein=edt(S_)/K; T_=m&~(ein>min(.6*t,22)); n,L,st,_=cv2.connectedComponentsWithStats((m&~S_).astype(np.uint8),connectivity=8); keep=np.zeros_like(m)
    for i in range(1,n):
        q=L==i
        hq=min(h,30.)
        if d[q].max()>.45*hq and (max(st[i][2],st[i][3])/K>1.6*hq*1.6 or not (cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0)[S_].any()): keep|=q
    near=edt(~keep)/K if keep.any() else np.full(m.shape,1e9); T_=keep|(T_&S_&(near<min(.6*t,22)))
    P=[p for p in poly(S_)]
    _so2[c]=(T_,P); return _so2[c]
