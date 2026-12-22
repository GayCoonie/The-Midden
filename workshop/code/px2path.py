"""px2path.py - turns a 16-pixel Unifont drawing into smooth pen paths: thin chains become strokes, blobs become dots or solids."""
import numpy as np, math
from skb import S,STROKE,DOT,FILL,CLOSED
from unif import bm
def paths(a,u=70.0,base=14,iters=3,sharp=62):
    """a = 0/1 array; returns list of S in font units, plus advance"""
    H,W=a.shape; P={(r,c) for r in range(H) for c in range(W) if a[r,c]}
    X=lambda r,c:((c+.5)*u,(base-r-.5)*u); out=[]
    # solids: any 3x3 filled core
    core={(r,c) for (r,c) in P if all((r+i,c+j) in P for i in(-1,0,1) for j in(-1,0,1))}
    solid=set()
    for r,c in core: solid|={(r+i,c+j) for i in(-1,0,1) for j in(-1,0,1)}
    seen=set()
    def comp(Q):
        Q=set(Q); L=[]
        while Q:
            s=[Q.pop()]; C=set(s)
            while s:
                r,c=s.pop()
                for i in(-1,0,1):
                    for j in(-1,0,1):
                        n=(r+i,c+j)
                        if n in Q: Q.remove(n); C.add(n); s.append(n)
            L.append(C)
        return L
    for C in comp(solid):
        import cv2
        m=np.zeros(((H+2)*8,(W+2)*8),np.uint8)
        for r,c in C: m[(r+1)*8:(r+2)*8,(c+1)*8:(c+2)*8]=255
        m=(cv2.GaussianBlur(m,(0,0),4)>127).astype(np.uint8); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for q in cs:
            q=q[:,0,:][::3]; out.append(S([((x/8-1)*u,(base-(y/8-1))*u,1.0) for x,y in q],FILL,0,0,CLOSED))
    R=P-solid
    for C in comp(R):
        rs=[p[0] for p in C]; cs=[p[1] for p in C]; h=max(rs)-min(rs)+1; w=max(cs)-min(cs)+1
        if len(C)<=4 and h<=2 and w<=2 and (len(C)!=2 or True) and not any((r+i,c+j) in solid for r,c in C for i in(-1,0,1) for j in(-1,0,1)):
            if len(C)<=1 or (h==w):
                x,y=X(sum(rs)/len(rs),sum(cs)/len(cs)); out.append(S([(x,y,(0.62+.2*(w-1))*u)],DOT)); continue
        C=thin(set(C))
        E={p:[] for p in C}
        for r,c in C:
            for i,j in((0,1),(1,0)):
                if (r+i,c+j) in C: E[(r,c)].append((r+i,c+j)); E[(r+i,c+j)].append((r,c))
            for i,j in((1,1),(1,-1)):
                n=(r+i,c+j)
                if n in C and (r+i,c) not in C and (r,c+j) not in C: E[(r,c)].append(n); E[n].append((r,c))
        used=set(); chains=[]
        def ek(a,b): return (a,b) if a<b else (b,a)
        nodes=[p for p in C if len(E[p])!=2]
        for p in nodes:
            for n in E[p]:
                if ek(p,n) in used: continue
                ch=[p,n]; used.add(ek(p,n))
                while len(E[ch[-1]])==2:
                    nx=[q for q in E[ch[-1]] if ek(ch[-1],q) not in used]
                    if not nx: break
                    used.add(ek(ch[-1],nx[0])); ch.append(nx[0])
                chains.append(ch)
        for p in C:
            for n in E[p]:
                if ek(p,n) in used: continue
                ch=[p,n]; used.add(ek(p,n))
                while True:
                    nx=[q for q in E[ch[-1]] if ek(ch[-1],q) not in used]
                    if not nx: break
                    used.add(ek(ch[-1],nx[0])); ch.append(nx[0])
                chains.append(ch)
        if not chains and len(C)==1:
            r,c=next(iter(C)); x,y=X(r,c); out.append(S([(x,y,.62*u)],DOT)); continue
        # join chains that run straight through a junction
        def dirv(ch,end):
            q=ch[::-1] if end else ch; k=min(3,len(q)-1); return (q[k][0]-q[0][0],q[k][1]-q[0][1])
        ch=[list(c) for c in chains]; go=True
        while go:
            go=False; best=None
            ends={}
            for i,c in enumerate(ch):
                if c[0]==c[-1] and len(c)>2: continue
                ends.setdefault(c[0],[]).append((i,0)); ends.setdefault(c[-1],[]).append((i,1))
            for p,L in ends.items():
                for a1 in range(len(L)):
                    for b1 in range(a1+1,len(L)):
                        (i,e),(j,f)=L[a1],L[b1]
                        if i==j: continue
                        v=dirv(ch[i],e); w=dirv(ch[j],f); co=(v[0]*w[0]+v[1]*w[1])/(math.hypot(*v)*math.hypot(*w)+1e-9)
                        if co<-.80 and (best is None or co<best[0]): best=(co,i,e,j,f)
            if best:
                _,i,e,j,f=best; A=ch[i] if e else ch[i][::-1]; B=ch[j][::-1] if f else ch[j]
                m=A+B[1:]; ch=[c for k,c in enumerate(ch) if k not in(i,j)]+[m]; go=True
        for c in ch:
            closed=c[0]==c[-1] and len(c)>3
            out.append(S(smooth([X(*p) for p in c],closed,u,iters,sharp),STROKE,0,0,CLOSED if closed else 0))
    return out
def thin(C):
    """peel double-width lines down to one pixel; single-width drawing is left exactly as it was"""
    N8=[(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]
    def sq(p):
        r,c=p
        for i in(0,-1):
            for j in(0,-1):
                if all((r+i+a,c+j+b) in C for a in(0,1) for b in(0,1)): return True
        return False
    def simple(p):
        v=[((p[0]+a,p[1]+b) in C) for a,b in N8]; n=sum(v)
        if n<=1: return False
        # number of 8-connected runs of neighbours (with corner joins)
        t=0
        for k in range(0,8,2):
            t+=(not v[k]) and (v[(k+1)%8] or v[(k+2)%8])
        return t==1
    for _ in range(12):
        done=True
        for side in((-1,0),(1,0),(0,-1),(0,1)):
            L=[p for p in C if (p[0]+side[0],p[1]+side[1]) not in C and sq(p)]
            for p in sorted(L):
                if p in C and sq(p) and simple(p): C.discard(p); done=False
        if done: break
    return C
def smooth(q,closed,u,iters,sharp):
    if closed: q=q[:-1]
    n=len(q); q=[tuple(map(float,p)) for p in q]
    # corners: compare directions over 3-pixel arms, need straight arms
    fix=set() if closed else {0,n-1}
    def arm(i,s,k):
        j=i+s*k
        if closed: j%=n
        elif j<0 or j>=n: return None
        return q[j]
    for i in range(n):
        A=arm(i,-1,3) or arm(i,-1,2); B=arm(i,1,3) or arm(i,1,2)
        if not A or not B: continue
        v=(q[i][0]-A[0],q[i][1]-A[1]); w=(B[0]-q[i][0],B[1]-q[i][1]); t=abs(math.degrees(math.atan2(v[0]*w[1]-v[1]*w[0],v[0]*w[0]+v[1]*w[1])))
        def straight(s,E):
            L=math.hypot(E[0]-q[i][0],E[1]-q[i][1])
            for k in(1,2):
                m=arm(i,s,k)
                if m is None: continue
                if abs((m[0]-q[i][0])*(E[1]-q[i][1])-(m[1]-q[i][1])*(E[0]-q[i][0]))/L>.42*u: return False
            return True
        if t>sharp and straight(-1,A) and straight(1,B): fix.add(i)
    # keep only the sharpest of neighbouring corners
    dense=[]; F=set(); m=n if closed else n-1
    for i in range(m):
        a=q[i]; b=q[(i+1)%n]
        if i in fix: F.add(len(dense))
        dense.append(a); dense.append(((a[0]+b[0])/2,(a[1]+b[1])/2))
    if not closed: F.add(len(dense)); dense.append(q[-1])
    N=len(dense)
    for _ in range(iters*3):
        new=[]
        for i,p in enumerate(dense):
            if i in F: new.append(p); continue
            a=dense[i-1]; b=dense[(i+1)%N]; new.append(((a[0]+2*p[0]+b[0])/4,(a[1]+2*p[1]+b[1])/4))
        dense=new
    pts=[(*p,1.0,i in F and i not in(0,N-1)) for i,p in enumerate(dense)]
    if closed: pts=[(*p,1.0) for p in dense]+[(*dense[0],1.0)] if False else [(*p,1.0) for p in dense]
    return [(p[0],p[1],p[2]) for p in pts]
def glyph(c,u=70.0,**k):
    a=bm(c)
    if a is None: return None
    ss=paths(a,u,**k); return a.shape[1]*u,ss
