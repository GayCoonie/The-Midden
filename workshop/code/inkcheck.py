"""inkcheck.py - did anything get lost between the drawing I started from and the finished glyph?
 A: every glyph of every source font against the pen path that skel found in it. A piece of the outline that no part of the path reaches is a loss.
 B: every encoded character of the finished fonts against its pen path (GlyphWiki characters against a fresh reading of the KAGE data). A piece of path without ink is a loss, ink far from any path is a stray.
Usage: inkcheck.py A | inkcheck.py B Wodewose | inkcheck.py B Ringmend"""
import sys,json,time,struct,math,pickle
import numpy as np, cv2
from collections import defaultdict,Counter
from fontTools.ttLib import TTFont
from ucd import *; from store import *; from skb import *
from outl import polys
O='/home/claude/w/out/'; K=.128; M=260      # pixels per unit, margin in units
def canvas(b):
    x0=min(b[0],0)-M; y0=min(b[1],-200)-M; x1=max(b[2],600)+M; y1=max(b[3],800)+M
    return x0,y1,int((x1-x0)*K)+2,int((y1-y0)*K)+2
def tp(P,x0,y1,sh=4): a=np.asarray([(p[0],p[1]) for p in P],float); return np.round(np.stack([(a[:,0]-x0)*K,(y1-a[:,1])*K],1)*(1<<sh)).astype(np.int32)
def fill(ps,x0,y1,w,h):
    im=np.zeros((h,w),np.uint8)
    for sgn in (1,):      # nonzero winding, one contour at a time
        acc=np.zeros((h,w),np.int16)
        for c in ps:
            a=np.asarray([(p[0],p[1]) for p in c]); s=np.sum(a[:,0]*np.roll(a[:,1],-1)-np.roll(a[:,0],-1)*a[:,1]); t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[tp(c,x0,y1)],1,shift=4); acc+=t.astype(np.int16)*(1 if s>0 else -1)
        im=(acc!=0).astype(np.uint8)
    return im
def path(ss,x0,y1,w,h):
    """centre lines as one-pixel lines; dots and solid shapes filled"""
    im=np.zeros((h,w),np.uint8)
    for q in ss:
        if q.kind==CUT: continue
        if q.kind==DOT: x,y,r=q.p[0]; cv2.circle(im,(int((x-x0)*K),int((y1-y)*K)),max(1,int(r*K*.8)),1,-1); continue
        if q.kind==FILL: cv2.fillPoly(im,[tp(q.p,x0,y1)],1,shift=4); continue
        if len(q.p)==1: x,y=q.p[0][:2]; cv2.circle(im,(int((x-x0)*K),int((y1-y)*K)),1,1,-1); continue
        cv2.polylines(im,[tp(q.p,x0,y1)],bool(q.fl&CLOSED),1,1,shift=4)
    return im
def biggest(m):
    n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); return int(st[1:,4].max()) if n>1 else 0
def ext(ps): a=np.concatenate([np.asarray([(p[0],p[1]) for p in c]) for c in ps]); return a[:,0].min(),a[:,1].min(),a[:,0].max(),a[:,1].max()
def lost(src,cen):
    """the piece of the source that lies furthest from what the path accounts for: its reach and its area, both measured in stroke widths; and the share of the path outside the source"""
    di=cv2.distanceTransform(src,cv2.DIST_L2,5); cov=np.zeros_like(src); ys,xs=np.nonzero(cen); on=di[cen>0]; on=on[on>.5]; T=float(np.median(on)) if len(on) else 1.0; T=max(T,1.2)
    if len(xs):      # every pixel is judged by the path point nearest to it: is it closer than the stroke is thick there?
        dd,lab=cv2.distanceTransformWithLabels(1-cen,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); r=np.zeros(lab.max()+1,np.float32); r[lab[ys,xs]]=di[ys,xs]; cov=((dd<=r[lab]*1.12+1.6)&(src>0)).astype(np.uint8)
    un=(src&(1-cov)).astype(np.uint8); reach=area=0.0
    if un.any() and cov.any():
        far=cv2.distanceTransform(1-cov,cv2.DIST_L2,5); n,l,st,_=cv2.connectedComponentsWithStats(un,connectivity=8)
        for j in range(1,n):
            if st[j,4]<4: continue
            r=float(far[l==j].max())/T; s=st[j,4]/T/T
            if r*min(s,4)>reach*min(area,4): reach,area=r,s
    elif un.any(): reach=area=99.0
    do=cv2.distanceTransform(1-src,cv2.DIST_L2,3); return reach,area,float((do[cen>0]>3).mean()) if cen.any() else 1.0
def sources():
    from where import GID
    for s in ['liv','his']+[g for g in GID if g not in('liv','his')]+['NotoEmoji','NotoMusic','NotoSansSymbols','NotoSansSymbols2','NotoSansMono','NotoZnamennyMusicalNotation','NotoSansSignWriting','xGurung','xOlOnal','xBeria','xKirat']:
        try: f=TTFont(O+f'sub/{s}.ttf'); sk=skb(s)
        except FileNotFoundError: continue
        gs=f.getGlyphSet(); order=f.getGlyphOrder(); k=1000/f['head'].unitsPerEm; inv=defaultdict(list)
        for c,g in f.getBestCmap().items(): inv[g].append(c)
        for i,g in enumerate(order): yield s,i,g,inv.get(g,[]),(lambda g=g:polys(gs,g,k)),sk.get(i)
if __name__=='__main__':
    t0=time.time()
    if sys.argv[1]=='A':
        out=[]; n=Counter(); seen=set()
        for s,i,g,cs,src,d in sources():
            if (s,i) in seen: continue
            seen.add((s,i)); p=src()
            if not p: continue
            n[s]+=1
            if d is None: out.append((99,s,i,g,cs,99,1)); continue
            a,ss=unpack(d); e=ext(p); b=bbox(ss) or e; x0,y1,w,h=canvas((min(e[0],b[0]),min(e[1],b[1]),max(e[2],b[2]),max(e[3],b[3]))); A=fill(p,x0,y1,w,h); C=path(ss,x0,y1,w,h); r,q,o=lost(A,C); out.append((r,s,i,g,cs,round(q,2),round(o,3)))
        out.sort(key=lambda r:-r[0]); json.dump(out,open(O+'inkcheckA.json','w')); print('glyphs compared',sum(n.values()),dict(n)); bad=[r for r in out if r[0]>1.7 and r[5]>1.5 or r[6]>.2]; print('to look at',len(bad),'of them encoded',sum(bool(r[4]) for r in bad),Counter(r[1] for r in bad).most_common(),round(time.time()-t0))
