"""wose.py - blackletter habits for scripts that were never blackletter. Works on pen paths, before the ink:
curves break into straight strokes (upright sides, pointed roofs and floors), stems get a slanted head and foot, crossbars get a falling diamond at each end, and long feet leave a hairline flick. Ends that touch another stroke or the next letter stay as they are."""
import math,numpy as np
from skb import S,STROKE,DOT,FILL,CUT,CLOSED,CONS,CONE,PLAIN,NOLIM,THIN,RAW
def res(P,step=8.0):
    P=np.asarray(P,float); d=np.hypot(*np.diff(P[:,:2],axis=0).T); keep=np.r_[True,d>1e-6]; P=P[keep]; d=np.hypot(*np.diff(P[:,:2],axis=0).T); s=np.r_[0,np.cumsum(d)]; L=s[-1]
    if len(P)<2 or L<1: return None,0
    t=np.linspace(0,L,max(3,int(L/step)+1)); return np.stack([np.interp(t,s,P[:,i]) for i in range(3)],1),L
def dev(P):
    """how far a run strays from the straight line between its ends"""
    a,b=P[0,:2],P[-1,:2]; v=b-a; l=np.hypot(*v); q=P[:,:2]-a
    return np.hypot(*q.T).max() if l<1 else np.abs(q[:,0]*v[1]-q[:,1]*v[0]).max()/l
def corners(P,step,lim=46,win=22):
    k=max(1,int(win/step)); n=len(P); o=[0]; best=None
    a=[0.0]*n
    for i in range(1,n-1):
        i0,i1=max(0,i-k),min(n-1,i+k); u=P[i,:2]-P[i0,:2]; v=P[i1,:2]-P[i,:2]; c=math.degrees(abs(math.atan2(u[0]*v[1]-u[1]*v[0],u@v))); a[i]=c
    i=1
    while i<n-1:
        if a[i]>lim:
            j=i
            while j<n-1 and a[j]>lim: j+=1
            m=max(range(i,j),key=lambda q:a[q]); o.append(m); i=j
        else: i+=1
    return o+[n-1]
def broken(P,step,size):
    """vertices of a smooth run, broken into upright and slanted strokes; ('V' tells which sides are upright)"""
    n=len(P); k=max(1,int(16/step)); th=np.array([math.degrees(math.atan2(P[min(n-1,i+k),1]-P[max(0,i-k),1],P[min(n-1,i+k),0]-P[max(0,i-k),0])) for i in range(n)]); th=(th+90)%180-90
    sec=np.where(np.abs(th)>57,0,np.where(th>0,1,2)); runs=[]; a=0
    for i in range(1,n+1):
        if i==n or sec[i]!=sec[a]: runs.append([a,i-1 if i==n else i,sec[a]]); a=i
    m=max(34,size*.13)
    while len(runs)>1:      # very short pieces join a neighbour
        j=min(range(len(runs)),key=lambda q:runs[q][1]-runs[q][0]); 
        if (runs[j][1]-runs[j][0])*step>=m: break
        q=j-1 if j==len(runs)-1 or (j>0 and runs[j-1][1]-runs[j-1][0]>=runs[j+1][1]-runs[j+1][0]) else j+1; runs[q][0]=min(runs[q][0],runs[j][0]); runs[q][1]=max(runs[q][1],runs[j][1]); del runs[j]
        i=0
        while i<len(runs)-1:
            if runs[i][2]==runs[i+1][2]: runs[i][1]=runs[i+1][1]; del runs[i+1]
            else: i+=1
    V=[P[runs[0][0]].copy()]+[P[r[1]].copy() for r in runs]
    for j,r in enumerate(runs):
        A,B=V[j],V[j+1]
        if r[2]==0 and abs(B[1]-A[1])>2.6*abs(B[0]-A[0]):
            q=P[r[0]:r[1]+1,0]; mid=(A[0]+B[0])/2; ext=q.max() if q.max()-mid>mid-q.min() else q.min(); x=mid+(ext-mid)*.62
            if j>0: A[0]=x
            if j<len(runs)-1: B[0]=x
            if j==0 and len(runs)>1: B[0]=(x+B[0])/2 if len(runs)==1 else x
    return V
def poly(q,size):
    P,L=res(q.p+[q.p[0]] if q.fl&CLOSED else q.p)
    if P is None: return None
    step=L/(len(P)-1); C=corners(P,step); out=[P[0].copy()]
    if q.fl&CLOSED and len(C)==2:      # a ring starts at the middle of its roof, so that the roof is pointed
        r=int(np.argmax(P[:-1,1])); P=np.concatenate([P[r:-1],P[:r+1]]); out=[P[0].copy()]; C=[0,len(P)//2 if False else int(np.argmin(P[:,1])),len(P)-1]
    for a,b in zip(C,C[1:]):
        R=P[a:b+1]; l=(b-a)*step
        if len(R)<4 or dev(R)<max(9,.05*l): out.append(P[b].copy()); continue
        out+=broken(R,step,min(size,l))[1:]
    return out,L
def touch(p,others,r):
    return any(np.min(np.hypot(o[:,0]-p[0],o[:,1]-p[1]))<r for o in others)
def wose(ss,unit=1.0,flick=True,feet=True):
    """unit: 1 for letters as tall as Latin ones, smaller for small ones"""
    R=[res(q.p)[0] if q.kind==STROKE and len(q.p)>1 else None for q in ss]; pts=[p for q in ss for p in q.p]
    if not pts: return ss
    Y=[p[1] for p in pts]; X=[p[0] for p in pts]; size=max(max(Y)-min(Y),max(X)-min(X)); out=[]
    for i,q in enumerate(ss):
        if q.kind!=STROKE or len(q.p)<2 or q.fl&THIN: out.append(q); continue
        r=poly(q,size)
        if r is None: out.append(q); continue
        V,L=r; w=[v[2] for v in V]; V=[(float(v[0]),float(v[1])) for v in V]
        if q.fl&CLOSED: out.append(S([(x,y,k) for (x,y),k in zip(V[:-1],w)],q.kind,0,0,q.fl,q.ang)); continue
        oth=[o for j,o in enumerate(R) if o is not None and j!=i]; u=30*unit; e=0
        def end(V,first):
            a,b=(V[0],V[1]) if first else (V[-1],V[-2]); dx,dy=a[0]-b[0],a[1]-b[1]; l=math.hypot(dx,dy); g=min(u,l*.3)
            if l<70*unit or touch(a,oth,34) : return V,0
            if abs(dy)>3.2*abs(dx):      # upright
                if dy>0: n=[(a[0]-g*1.05,a[1]),(a[0],a[1]-g*1.1)]      # head: falls into the stem from the left
                else: n=[(a[0]+g*1.15,a[1]-2),(a[0],a[1]+g*1.2)]       # foot: leaves to the right
                k=1 if dy>0 else 2
            elif abs(dx)>3.2*abs(dy):    # level
                if dx<0: n=[(a[0],a[1]+g*.72),(a[0]+g*.95,a[1]-g*.16)]
                else: n=[(a[0],a[1]-g*.72),(a[0]-g*.95,a[1]+g*.16)]
                k=3
            else: return V,0
            return (n+V[1:],k) if first else (V[:-1]+n[::-1],k)
        ks=ke=0
        if feet and not q.fl&CONS: V2,ks=end(V,True); w=w[:1]*(len(V2)-len(V))+w; V=V2
        if feet and not q.fl&CONE: V2,ke=end(V,False); w=w+w[-1:]*(len(V2)-len(V)); V=V2
        out.append(S([(x,y,k) for (x,y),k in zip(V,w)],q.kind,1 if ks else q.st,1 if ke else q.en,q.fl,q.ang))
        if flick and L>330*unit:
            for k,p in ((ks,V[0]),(ke,V[-1])):
                if k==2: out.append(S([(p[0]-4,p[1]+2,.5),(p[0]+u*1.0,p[1]+u*1.25,.32)],STROKE,1,2,NOLIM|THIN,q.ang))
    return out
def squeeze(ss,k,adv=None): return [S([(x*k,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) if q.kind!=DOT else S([(x*k,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def hand(ss,adv,c=0,k=.88): return wose(squeeze(ss,k)),adv*k
