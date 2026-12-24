"""trace.py - finds the pen path in a picture of a character. In: a black and white picture (store.pic). Out: strokes in units, base line at 0."""
import sys,os,subprocess,struct,math
sys.path[:0]=['/home/claude/w/pua/trace',__import__('os').environ.get('WS','/home/claude/w')+'/code']
import numpy as np,cv2
from skb import *
from outl import packpoly,read_skb
from cstore import *
import mend as MD
from scipy.ndimage import distance_transform_edt as edt
def unpack(d):
    ns=struct.unpack_from('<H',d,18)[0]; adv=struct.unpack_from('<f',d,12)[0]; o=20; out=[]
    for _ in range(ns):
        k,s,e,fl,n,a=struct.unpack_from('<BBBBHf',d,o); o+=10; q=np.frombuffer(d,'<f4',3*n,o).reshape(-1,3); o+=12*n; out.append(S([tuple(map(float,p)) for p in q],k,s,e,fl,a))
    return adv,out
def poly(m,k=K,base=BASE,S_=4):
    """outline of the picture in units: outer edges one way round, holes the other"""
    m=np.pad(m.astype(np.uint8),2)*255; M=cv2.resize(m,None,fx=S_,fy=S_,interpolation=cv2.INTER_LINEAR); M=cv2.GaussianBlur(M,(0,0),1.5*S_/2); cs,hi=cv2.findContours((M>=128).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    for c,t in zip(cs,hi[0] if hi is not None else []):
        hole=t[3]>=0
        if cv2.contourArea(c)<S_*S_*30: continue
        c=cv2.approxPolyDP(c,S_*.35,True)[:,0,:].astype(float); q=[((x+.5)/S_/k-2/k,(base+2-(y+.5)/S_)/k,1.0) for x,y in c]
        if len(q)<3: continue
        s=sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(q,q[1:]+q[:1])); o.append((q if (s>0)!=hole else q[::-1],hole))
    return [p for p,_ in sorted(o,key=lambda z:z[1])]
def half(m):
    """half the usual stroke width, in units"""
    d=edt(np.pad(m,1)); r=d[(cv2.dilate(d.astype(np.float32),np.ones((3,3)))==d.astype(np.float32))&(d>1.2)]; return float(np.median(r))/K if len(r) else 20.
def trace(cs,sym=False,sk='',mend=True,tag='t',pics=None):
    P={}; R={}
    for c in cs:
        m=(pics or {}).get(c); m=pic(c) if m is None else m; P[c]=[[(x+300,y,w) for x,y,w in q] for q in poly(m)]; R[c]=min(half(m),75)
    write_skb(f'/tmp/{tag}0.skb',[packpoly(c,P[c],9999,R[c],2 if sym else 4) for c in cs]); subprocess.run(['/home/claude/w/pua/trace/skelp',f'/tmp/{tag}0.skb',f'/tmp/{tag}1.skb','TIP=0.6']+sk.split(),check=True); g=read_skb(f'/tmp/{tag}1.skb'); out={}
    for c in cs:
        ss=unpack(g[c])[1]
        if mend and P[c]:
            try: n=MD.mend(P[c],ss,R[c])
            except Exception as e: n=None; print('mend',hex(c),e)
            if n: ss=n
        out[c]=([S([(x-300,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss],R[c])
    return out
