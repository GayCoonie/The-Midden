"""goth.py - the blackletter hand, for every script that never had one. hand(strokes, advance) -> (strokes, advance)
It works on pen paths, before the ink, and draws no letter by itself. Four habits of blackletter:
1. Curves break into straight strokes: upright sides, slanted roofs and floors. A vertex is added wherever the broken line would stray too far from the letter, so that no letter turns into another.
2. A free head falls into its stem from the left, a free foot leaves to the right, a level stroke gets a diamond at each end.
3. Long feet end in a hair-thin flick.
4. Big letters get the thin line beside a stem that blackletter capitals have, where the white inside them is wide enough.
Ends that touch another stroke, and ends that join the next letter, stay as they are."""
import math,numpy as np
from skb import S,STROKE,DOT,FILL,CUT,CLOSED,CONS,CONE,PLAIN,NOLIM,THIN,RAW
def res(P,step=8.0):
    P=np.asarray(P,float); d=np.hypot(*np.diff(P[:,:2],axis=0).T); keep=np.r_[True,d>1e-6]; P=P[keep]
    if len(P)<2: return None,0
    d=np.hypot(*np.diff(P[:,:2],axis=0).T); s=np.r_[0,np.cumsum(d)]; L=s[-1]
    if L<1: return None,0
    t=np.linspace(0,L,max(3,int(L/step)+1)); return np.stack([np.interp(t,s,P[:,i]) for i in range(3)],1),L
def dev(P):
    """how far a run strays from the straight line between its ends"""
    a,b=P[0,:2],P[-1,:2]; v=b-a; l=np.hypot(*v); q=P[:,:2]-a
    return np.hypot(*q.T).max() if l<1 else np.abs(q[:,0]*v[1]-q[:,1]*v[0]).max()/l
def corners(P,step,lim=46,win=22):
    k=max(1,int(win/step)); n=len(P); i0=np.maximum(0,np.arange(n)-k); i1=np.minimum(n-1,np.arange(n)+k); u=P[:,:2]-P[i0,:2]; v=P[i1,:2]-P[:,:2]
    a=np.degrees(np.abs(np.arctan2(u[:,0]*v[:,1]-u[:,1]*v[:,0],(u*v).sum(1)))); a[0]=a[-1]=0; o=[0]; i=1
    while i<n-1:
        if a[i]>lim:
            j=i
            while j<n-1 and a[j]>lim: j+=1
            o.append(i+int(np.argmax(a[i:j]))); i=j
        else: i+=1
    return o+[n-1]
def segdist(Q,V):
    """distance of every point of Q from the line V"""
    V=np.asarray(V,float); a,b=V[:-1],V[1:]; d=b-a; l=(d*d).sum(1); l[l<1e-9]=1e-9; t=np.clip(((Q[:,None]-a[None])*d[None]).sum(2)/l[None],0,1); p=a[None]+t[...,None]*d[None]; e=np.hypot(*(np.moveaxis(Q[:,None]-p,2,0))); return e
def broken(P,step,size):
    """vertices of a smooth run, broken into upright and slanted strokes"""
    n=len(P); k=max(1,int(16/step)); i1=np.minimum(n-1,np.arange(n)+k); i0=np.maximum(0,np.arange(n)-k); d=P[i1,:2]-P[i0,:2]; th=np.degrees(np.arctan2(d[:,1],d[:,0]))
    sec=((th+57)//57).astype(int); a=np.abs(((th+90)%180)-90); sec=np.where(a>57,np.where(th>0,0,1),np.where(np.abs(th)<90,np.where(th>0,2,3),np.where(th>0,4,5)))
    runs=[]; s=0
    for i in range(1,n+1):
        if i==n or sec[i]!=sec[s]: runs.append([s,min(i,n-1),int(sec[s])]); s=i
    m=max(34,size*.13)
    while len(runs)>1:      # a very short piece is shared between its neighbours
        j=min(range(len(runs)),key=lambda q:runs[q][1]-runs[q][0]); a,b,_=runs[j]
        if (b-a)*step>=m: break
        if j==0: runs[1][0]=a
        elif j==len(runs)-1: runs[-2][1]=b
        else: c=(a+b)//2; runs[j-1][1]=c; runs[j+1][0]=c
        del runs[j]; i=0
        while i<len(runs)-1:
            if runs[i][2]==runs[i+1][2]: runs[i][1]=runs[i+1][1]; del runs[i+1]
            else: i+=1
    V=[P[runs[0][0]].copy()]+[P[r[1]].copy() for r in runs]; I=[runs[0][0]]+[r[1] for r in runs]
    for j,r in enumerate(runs):
        A,B=V[j],V[j+1]; R=P[r[0]:r[1]+1]
        if r[2]<2 and len(R)>3 and abs(B[1]-A[1])>2.2*abs(B[0]-A[0]):
            bow=dev(R)
            if bow<.055*abs(B[1]-A[1]): continue      # straight already: a slanted leg stays slanted
            q=R[:,0]; mid=(A[0]+B[0])/2; ext=q.max() if q.max()-mid>mid-q.min() else q.min(); x=mid+(ext-mid)*.62
            if j>0: A[0]=x
            if j<len(runs)-1: B[0]=x
    return V,I
KEEP=(.62,.30)      # how much of its own bend an upright stroke and a slanted one keep between two breaks: sides swell, roofs and floors are pointed
def poly(q,size,fine=1.0,keep=None):
    """-> [(points between two breaks)...], length. A break is a corner; between two breaks the stroke keeps part of its bend, so that the letter is written and not cut from straight pieces"""
    keep=KEEP if keep is None else keep; P,L=res(q.p+[q.p[0]] if q.fl&CLOSED else q.p)
    if P is None: return None
    step=L/(len(P)-1); C=corners(P,step); tol=fine*min(38,max(13,.1*min(size,.6*L)))
    if q.fl&CLOSED and len(C)==2:      # a ring starts at the middle of its roof, so that the roof is pointed
        r=int(np.argmax(P[:-1,1])); P=np.concatenate([P[r:-1],P[:r+1]]); C=[0,int(np.argmin(P[:,1])),len(P)-1]
    VV=[P[0].copy()]; II=[0]
    for a,b in zip(C,C[1:]):
        R=P[a:b+1]; l=(b-a)*step
        if len(R)<4 or dev(R)<max(9,.05*l): VV.append(P[b].copy()); II.append(b); continue
        V,I=broken(R,step,min(size,l))
        for _ in range(6):      # nowhere far from the letter
            e=np.stack([segdist(R[I[j]:I[j+1]+1,:2],np.array([V[j][:2],V[j+1][:2]]))[:,0].max() if I[j+1]>I[j] else 0 for j in range(len(I)-1)]); j=int(np.argmax(e))
            if e[j]*(1-.6*keep[0])<=tol or I[j+1]-I[j]<4: break
            d=segdist(R[I[j]:I[j+1]+1,:2],np.array([V[j][:2],V[j+1][:2]]))[:,0]; i=I[j]+int(np.argmax(d))
            if i in I: break
            V.insert(j+1,R[i].copy()); I.insert(j+1,i)
        if a==0: VV[0]=V[0]
        VV+=V[1:]; II+=[a+i for i in I[1:]]
    out=[]
    for j in range(len(VV)-1):
        a,b=II[j],II[j+1]; A,B=VV[j],VV[j+1]
        if b-a<3: out.append(np.stack([A,B])); continue
        Q=P[a:b+1]; t=np.linspace(0,1,b-a+1)[:,None]; g=Q-(Q[:1]+(Q[-1:]-Q[:1])*t); N=A+(B-A)*t; v=B-A; N[:,:2]+=keep[0 if abs(v[1])>1.55*abs(v[0]) else 1]*g[:,:2]; N[:,2]=Q[:,2]; out.append(N[::2] if (b-a)%2==0 else np.concatenate([N[:-1:2],N[-1:]]))
    return out,L
def noise(seed):
    """a smooth field between -1 and 1; everything that touches moves together (from Fieldhand's sway)"""
    r=np.random.default_rng(seed); a=r.uniform(0,6.283,(2,5)); k=r.uniform(.7,1.35,(2,5))
    def f(x,y,i): return .5*np.sin(x/112*k[i,0]*.55+a[i,0]+.7*np.sin(y/150*k[i,1]+a[i,1]))+.5*np.sin(y/118*k[i,2]*.62+a[i,2]+.7*np.sin(x/160*k[i,3]+a[i,3]))
    return f
def sway(ss,seed,much=9.,fixed=()):
    """no stroke stays dead straight and no two letters bend alike. fixed: x of the ends that have to meet the next letter"""
    f=noise(seed); out=[]
    for q in ss:
        P=q.p
        if q.kind==STROKE and len(P)>1 and not q.fl&THIN:
            R=[P[0]]
            for a,b in zip(P,P[1:]):
                n=int(math.hypot(b[0]-a[0],b[1]-a[1])/45)+1; R+=[tuple(a[i]+(b[i]-a[i])*k/n for i in range(3)) for k in range(1,n+1)]
            P=R
        N=[]
        for x,y,w in P:
            g=1.
            for e in fixed: d=min(1,max(0,(abs(x-e)-20)/150)); g=min(g,d*d*(3-2*d))
            N.append((x+much*g*float(f(x,y,0)),y+.8*much*g*float(f(x,y,1)),w))
        out.append(S(N,q.kind,q.st,q.en,q.fl,q.ang))
    return out
def touch(p,others,r): return any(np.min(np.hypot(o[:,0]-p[0],o[:,1]-p[1]))<r for o in others)
def broke(ss,unit=1.0,flick=True,feet=True,fine=1.0):
    """unit: 1 for letters as tall as Latin ones, smaller for small ones"""
    pts=[p for q in ss for p in q.p]
    if not pts: return ss
    R=[res(q.p+[q.p[0]] if q.fl&CLOSED else q.p)[0] if q.kind==STROKE and len(q.p)>1 else None for q in ss]; Y=[p[1] for p in pts]; X=[p[0] for p in pts]; size=max(max(Y)-min(Y),max(X)-min(X)); out=[]
    for i,q in enumerate(ss):
        if q.kind!=STROKE or len(q.p)<2 or q.fl&THIN or R[i] is None: out.append(q); continue
        r=poly(q,size,fine)
        if r is None: out.append(q); continue
        runs,L=r; V=[tuple(map(float,p)) for p in runs[0]]
        for R_ in runs[1:]: V+=[tuple(map(float,p)) for p in R_[1:]]
        w=[v[2] for v in V]; V=[(v[0],v[1]) for v in V]
        if q.fl&CLOSED: out.append(S([(x,y,k) for (x,y),k in zip(V[:-1],w)],q.kind,0,0,q.fl,q.ang)); continue
        oth=[o for j,o in enumerate(R) if o is not None and j!=i]; u=30*unit
        def end(V,first):
            Z=V if first else V[::-1]; a=Z[0]; j=1; run_=runs[0] if first else runs[-1]; l=float(np.hypot(*np.diff(run_[:,:2],axis=0).T).sum()); g=min(u,l*.3)
            while j<len(Z)-1 and math.hypot(Z[j][0]-a[0],Z[j][1]-a[1])<max(1.6*g,min(60*unit,.4*l)): j+=1
            b=Z[j]; dx,dy=a[0]-b[0],a[1]-b[1]; near=Z[min(len(Z)-1,max(1,j//2))]; ex,ey=a[0]-near[0],a[1]-near[1]; thin=(w[0] if first else w[-1])<.72
            if l<70*unit or touch(a,oth,34): return V,0,0
            if abs(dy)>3.6*abs(dx) and abs(ey)>3*abs(ex) and not thin:      # upright; a stroke that swings out or thins away needs no foot
                if dy>0: n=[(a[0]-g*1.05,a[1]),(a[0],a[1]-g*1.1)]      # head: falls into the stem from the left
                else: n=[(a[0]+g*1.15,a[1]-2),(a[0],a[1]+g*1.2)]       # foot: leaves to the right
                k=1 if dy>0 else 2
            elif abs(dx)>3.2*abs(dy):    # level
                if dx<0: n=[(a[0],a[1]+g*.72),(a[0]+g*.95,a[1]-g*.16)]
                else: n=[(a[0],a[1]-g*.72),(a[0]-g*.95,a[1]+g*.16)]
                k=3
            else: return V,0,0
            rest=[p for p in Z[1:] if math.hypot(p[0]-a[0],p[1]-a[1])>1.5*g]; return (n+rest,k,len(Z)-1-len(rest)) if first else (rest[::-1]+n[::-1],k,len(Z)-1-len(rest))
        ks=ke=0
        if feet and not q.fl&CONS: V2,ks,cut=end(V,True); w=(w[:1]*2+w[1+cut:]) if ks else w; V=V2
        if feet and not q.fl&CONE: V2,ke,cut=end(V,False); w=(w[:len(w)-1-cut]+w[-1:]*2) if ke else w; V=V2
        out.append(S([(x,y,k) for (x,y),k in zip(V,w)],q.kind,1 if ks else q.st,1 if ke else q.en,q.fl,q.ang))
        if flick and L>330*unit:
            for k,p in ((ks,V[0]),(ke,V[-1])):
                if k==2: out.append(S([(p[0]-4,p[1]+2,.5),(p[0]+u*1.0,p[1]+u*1.25,.32)],STROKE,1,2,NOLIM|THIN,q.ang))
    return out
def upright(ss):
    """[(x, y0, y1)] of every nearly upright piece, bowed or not"""
    o=[]
    for q in ss:
        if q.kind!=STROKE or q.fl&THIN or len(q.p)<2: continue
        R=res(q.p+([q.p[0]] if q.fl&CLOSED else []),14.)[0]
        if R is None: continue
        d=np.diff(R[:,:2],axis=0); g=np.where(np.abs(d[:,0])<.34*np.abs(d[:,1]),np.sign(d[:,1]),0); i=0
        while i<len(g):
            j=i
            while j<len(g) and g[j]==g[i]: j+=1
            if g[i] and np.ptp(R[i:j+1,1])>330 and np.ptp(R[i:j+1,0])<.15*np.ptp(R[i:j+1,1]): o.append((float(np.median(R[i:j+1,0])),float(R[i:j+1,1].min()),float(R[i:j+1,1].max())))
            i=j
    return o
def cloud(ss):
    P=[]
    for q in ss:
        r=res(q.p+([q.p[0]] if q.fl&CLOSED else []),10.)[0] if q.kind==STROKE and len(q.p)>1 else np.array([p for p in q.p],float)
        if r is not None and len(r): P.append(r[:,:2])
    return np.concatenate(P) if P else np.zeros((0,2))
def hair(ss,gap=82,room=215,most=1):
    """a hairline beside a stem, where the white next to it is wide and shut in by something on the other side"""
    P=cloud(ss); o=[]
    for x,a,b in sorted(upright(ss),key=lambda u:-(u[2]-u[1])):
        if len(o)>=most: break
        best=None
        for sd in(1,-1):
            d=(P[:,0]-x)*sd; ys=np.arange(a+20,b-20,12); free=[]
            for y in ys: k=np.abs(P[:,1]-y)<14; e=d[k&(d>24)]; free.append(e.min() if len(e) else 1e9)
            ok=[room<f<900 for f in free]; i=0; r=(0,0)
            while i<len(ok):
                j=i
                while j<len(ok) and ok[j]: j+=1
                if j-i>r[1]-r[0]: r=(i,j)
                i=max(j,i+1)
            l=(r[1]-r[0])*12
            if l>250 and (best is None or l>best[0]+60): best=(l,sd,ys[r[0]],ys[r[1]-1])
        if best: l,sd,y0,y1=best; o.append(S([(x+sd*gap,y1-26,.42),(x+sd*gap,y0+30,.36)],STROKE,2,2,NOLIM|THIN,999))
    return o
from ucd import block,CAT
TALL={'Georgian','Georgian Extended','Georgian Supplement','Armenian','Cherokee','Deseret','Osage','Vithkuqi','Garay','Coptic','Glagolitic','Adlam','Old Hungarian','Warang Citi','Medefaidrin','Old Permic','Elbasan','Todhri','Beria Erfe','Lisu','Lisu Supplement','Shavian','Runic','Gothic','Old Italic','Carian','Lydian','Lycian','Tifinagh','Unified Canadian Aboriginal Syllabics','Unified Canadian Aboriginal Syllabics Extended','Unified Canadian Aboriginal Syllabics Extended-A','Vai','Bamum','Bassa Vah','Ol Chiki'}-{'Cherokee','Lisu','Lisu Supplement','Shavian','Tifinagh','Unified Canadian Aboriginal Syllabics','Unified Canadian Aboriginal Syllabics Extended','Unified Canadian Aboriginal Syllabics Extended-A','Vai','Bamum','Bassa Vah','Ol Chiki'}      # living scripts without small letters: a fine line in every letter made whole paragraphs muddy
CASED={'Georgian Supplement','Armenian','Deseret','Osage','Vithkuqi','Garay','Coptic','Glagolitic','Adlam','Warang Citi','Medefaidrin','Beria Erfe'}
def big(c):
    """is this one of the big letters that may have a hairline?"""
    if c is None: return False
    if 0xE000<=c<=0xF8FF or c>=0xF0000: return (0xE080<=c<=0xE0FF or 0xE630<=c<=0xE7FF or 0xEB00<=c<=0xEBFF or 0xF8D0<=c<=0xF8FF or 0xF1B00<=c<=0xF1C3F)
    b=block(c); return b in TALL and (CAT.get(c)=='Lu' if b in CASED else CAT.get(c) in('Lo','Lu')) and not 0x10D0<=c<=0x10FF
def hand(ss,adv,c=None): n=broke(ss); return sway(n+(hair(n) if big(c) else []),c or 0),adv
