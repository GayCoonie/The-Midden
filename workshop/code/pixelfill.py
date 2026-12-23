"""pixelfill.py - painted solids, read off a picture instead of handed over point by point.
whole.py, knobfix.py and geo.py give the brush some signs as solids (kind FILL), and those solids used to be the outlines of the source font as they were stored.
This pass draws every such solid as a black and white picture and keeps the edge of the picture, so that no stored outline point goes on into a pen path. Runs after geo.py and before reink.py.
Pictures are drawn at K pixels to the unit. Usage: pixelfill.py [STORE ...]"""
import sys,struct,cv2
import numpy as np
from multiprocessing import Pool
from outl import read_skb
from store import O,unpack
from skb import *
import mend as MD
K=1.0; HAND={'xgeo'}      # solids typed out by hand stay as they are; from this store only the copies of Fairfax HD go through a picture
STORES=['liv','his','NotoSerifTibetan','NotoSansSymbols2','NotoSansSymbols','NotoEmoji','NotoMusic','xMusic','xfLeg','xfSym','xfChess','xegy','xgeo']
def edge(G):
    """the outline of a picture of one solid: [(points, is it a hole)]"""
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in q.p],float) for q in G]); lo=np.floor(a.min(0))-6; hi=np.ceil(a.max(0))+6; w=int((hi[0]-lo[0])*K)+2; h=int((hi[1]-lo[1])*K)+2; S=4
    big=MD.raster([q.p for q in G],lo[0],hi[1],w*S,h*S,K*S); im=cv2.resize(big*255,(w,h),interpolation=cv2.INTER_AREA)      # a picture with grey edges, one pixel to the unit
    M=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_LINEAR); cs,hi_=cv2.findContours((M>=128).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    for c,t in zip(cs,hi_[0] if hi_ is not None else []):
        hole=t[3]>=0
        if cv2.contourArea(c)<S*S*20: continue
        c=cv2.approxPolyDP(c,S*.7,True)[:,0,:].astype(float); q=[(lo[0]+(x+.5)/S/K,hi[1]-(y+.5)/S/K,1.0) for x,y in c]
        if len(q)<3: continue
        s=sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(q,q[1:]+q[:1])); o.append((q if (s>0)!=hole else q[::-1],hole))
    return sorted(o,key=lambda z:z[1])
def redo(a):
    k,d=a; adv,ss=unpack(d); out=[]; i=0; n=0
    while i<len(ss):
        q=ss[i]
        if q.kind!=FILL: out.append(q); i+=1; continue
        G=[q]
        while i+1<len(ss) and ss[i+1].kind==FILL and not ss[i+1].fl&NEWGRP: i+=1; G.append(ss[i])
        i+=1; E=edge(G)
        if not E: out+=G; continue
        out+=[S(p,FILL,q.st,q.en,(q.fl&~NEWGRP)|(NEWGRP if j==0 else 0),q.ang) for j,(p,_) in enumerate(E)]; n+=1
    r=bytearray(pack(k,out,adv,seed=struct.unpack_from('<I',d,4)[0])); r[8:12]=d[8:12]; r[16:18]=d[16:18]; return k,bytes(r),n
if __name__=='__main__':
    import json,os
    kind=json.load(open(O+'geo_kind.json'))
    for s in sys.argv[1:] or STORES:
        if not os.path.exists(O+f'sk_{s}.skb'): continue
        sk=read_skb(O+f'sk_{s}.skb'); want=[(k,d) for k,d in sk.items() if any(q.kind==FILL for q in unpack(d)[1]) and not(s in HAND and kind.get(str(k)) not in('sprite','block'))]
        with Pool(4) as p: R=p.map(redo,want,chunksize=8)
        for k,d,n in R: sk[k]=d
        write_skb(O+f'sk_{s}.skb',list(sk.values())); print(s,'signs with a solid',len(want),'solids redrawn',sum(n for *_,n in R),flush=True)
