"""knobfix.py - gives back the knobs, beads and solid ends that carry meaning. The tracer kept them as a widening of the stroke, and the brush evens out widenings,
so U+0879 looked like a plain alef, the Carrier syllables in -i lost the dot that tells them from the others, and the Ogham vowels lost the beads they are counted by.
knobs.py found the candidates; which of them matter was decided by eye. Runs after handfix.py. The stores as they were before stay in out/preknob, and every run starts from those."""
import os,shutil,struct,json,numpy as np,cv2
from ucd import *; from where import table; from store import O,unpack
from outl import read_skb
from skb import *
import mendall as MA, mend as MD, knobs as KN
W,_=table(); PK=O+'preknob/'; os.makedirs(PK,exist_ok=True); ST={}
def store(s):
    if s not in ST:
        if not os.path.exists(PK+f'sk_{s}.skb'): shutil.copy2(O+f'sk_{s}.skb',PK+f'sk_{s}.skb')
        ST[s]=(read_skb(PK+f'sk_{s}.skb'),MA.load(s)[1])
    return ST[s]
def put(s,k,adv,ss): d=ST[s][0]; d[k]=pack(k,ss,adv,seed=struct.unpack_from('<I',d[k],4)[0])
def peaks(ps,ss,one=False):
    """centres of the knobs in the source outline; one: only the thickest place, for a dot that sits where several strokes meet"""
    if not one: return [z[:3] for z in KN.find(ps,ss)]
    a=np.concatenate([np.asarray([(p[0],p[1]) for p in c],float) for c in ps]); lo=a.min(0)-40; hi=a.max(0)+40; k=.4; w=int((hi[0]-lo[0])*k)+2; h=int((hi[1]-lo[1])*k)+2; D=cv2.distanceTransform(MD.raster(ps,lo[0],hi[1],w,h,k),cv2.DIST_L2,5); y,x=np.unravel_index(np.argmax(D),D.shape); return [(x/k+lo[0],hi[1]-y/k,float(D.max())/k)]
def dots(c,one=False,size=1.72):
    s,k=W[c]; d,src=store(s); adv,ss=unpack(d[k]); w=float(np.median([p[2] for q in ss if q.kind==STROKE for p in q.p])); half=62*max(w,.35)**.5; L=peaks(src(k),ss,one); n=0
    for x,y,r in L:
        R=max(r*1.08,size*half); R=min(R,118)
        for q in ss:    # the path no longer swells where the dot is
            if q.kind==STROKE: q.p=[(a,b,min(v,w*1.1) if (a-x)**2+(b-y)**2<(R*1.5)**2 else v) for a,b,v in q.p]
        ss.append(S([(x,y,R)],DOT)); n+=1
    put(s,k,adv,ss); return n
def alef(c,x,y,r):
    """a straight alef with its attached dot"""
    s,k=W[c]; d,_=store(s); adv,_=unpack(d[k]); hi,lo=(730,14) if y<600 else (700,14); ax=lambda t: 113+(698-t)*.0265
    if y<0: lo=-30
    put(s,k,adv,[S(densify([(ax(hi),hi,1.13),(ax(lo),lo,1.13)],24),STROKE),S([(x,y,r)],DOT)])
def hamza():
    """U+0881: the hamza keeps its bend, so that it is not just two bars"""
    s,k=W[0x881]; d,_=store(s); adv,ss=unpack(d[k])
    put(s,k,adv,[ss[0],S(crom([(126,392,.9,False),(150,446,.74,False),(206,472,.7,False),(268,448,.5,False)]),STROKE,0,0,CONS),S(crom([(124,352,.9,False),(170,300,.8,False),(238,290,.74,False),(318,322,.45,False)]),STROKE,0,0,CONS)])
def whole(c):
    s,k=W[c]; d,src=store(s); adv,_=unpack(d[k]); put(s,k,adv,[S([(p[0],p[1],1.0) for p in q],FILL,0,0,NEWGRP if j==0 else 0) for j,q in enumerate(src(k))])
def blob(c,t):
    """add only the parts of the outline that are at least t units thick on each side, as solids"""
    s,k=W[c]; d,src=store(s); adv,ss=unpack(d[k]); ps=src(k); a=np.concatenate([np.asarray([(p[0],p[1]) for p in q],float) for q in ps]); lo=a.min(0)-40; hi=a.max(0)+40; f=.5; w=int((hi[0]-lo[0])*f)+2; h=int((hi[1]-lo[1])*f)+2
    A=MD.raster(ps,lo[0],hi[1],w,h,f); D=cv2.distanceTransform(A,cv2.DIST_L2,5); core=(D>t*f).astype(np.uint8); m=((cv2.distanceTransform(1-core,cv2.DIST_L2,5)<=t*f+1)&(A>0)).astype(np.uint8); n=0
    for j,(q,hole) in enumerate(MD.poly(m>0,lo[0],hi[1],f)): ss.append(S(q,FILL,0,0,NEWGRP if n==0 else 0)); n+=1
    put(s,k,adv,ss); return n
def ogham():
    """a thinner stem line for the whole script, and beads that can be counted"""
    for c in range(0x1680,0x169d):
        if c not in W: continue
        s,k=W[c]; d,src=store(s); adv,ss=unpack(d[k])
        for q in ss:
            if q.kind==STROKE and q.fl&CONS and q.fl&CONE: q.p=[(x,y,.24) for x,y,_ in q.p]
        if 0x1690<=c<=0x1694:
            for x,y,r in peaks(src(k),unpack(d[k])[1]): ss.append(S([(x,298,68)],DOT))
        put(s,k,adv,ss)
if __name__=='__main__':
    n={}
    for c in (0x15d4,0x15da,0x15f3,0x15f9,0x15ff,0x160c,0x1612,0x1619,0x1620,0x1652,0x1665): n[c]=dots(c,size=1.5)                      # Carrier syllables in -i
    for c in (0x1658,0x165f,0x166b): n[c]=dots(c,True,1.5)
    for c in (0xa5d3,0xa5d4,0xa5d5,0xa5d6,0xa618): n[c]=dots(c,size=1.12 if c in(0xa5d4,0xa5d6) else 1.38)                                                                 # Vai
    for c in (0x16847,0x1685a,0x16862,0x1687e,0x168ac,0x16903,0x1692a,0x1693d,0x16960,0x169eb): n[c]=dots(c)                    # Bamum
    for c in (0x2e4a,0x2c20,0x2c50,0x2c25,0x2c55,0x11034): n[c]=dots(c)
    for c in (0x2cf9,0x2cfa,0x2cfb,0x2cfc): n[c]=dots(c,size=1.3)
    n[0x1e020]=dots(0x1e020,size=1.05)
    alef(0x876,107,764,100); alef(0x877,204,374,80); alef(0x878,38,374,80); alef(0x879,132,-58,100)
    for c in (0x2b2a,0x29ff,0x11a86): whole(c)
    n[0x168a7]=blob(0x168a7,34); n[0x1342b]=blob(0x1342b,26); ogham(); hamza()
    for s,(d,_) in ST.items(): write_skb(O+f'sk_{s}.skb',list(d.values()))
    print('knobs',{hex(c):v for c,v in n.items()}); print('stores written',list(ST))
