"""bars.py - puts back what the shared pen paths lost (found by lost.py), while fhink.py reads them.
Bars: a short bar that only just sticks out of a stem had been taken for a spur. It gets a stroke from the stem to its end.
Corners: a sharp corner had been cut short. The two legs are made longer until they meet.
mend(store, number, record, corners) -> record or None.   The list is lost_kinds.json, `skip` holds what is no fault"""
import sys,json,math,os; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np, zig; from skb import S,pack
F='/home/claude/w/pua/repair/lost_kinds.json'; KIND=json.load(open(F)) if os.path.exists(F) else {}
import struct
OUT=float(os.environ.get("OUT","56"))
def head(b): return struct.unpack_from('<IIffHH',b,0)
def lens(p): return np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p[:,:2],axis=0).T))])
def at(p,L,s): return np.array([np.interp(s,L,p[:,0]),np.interp(s,L,p[:,1])])
def sharpen(p,q,tip,near=34,leg=(46,112),most=95):
    """the corner of path p near q, made sharp: the legs' straight lines are carried on to where they meet"""
    L=lens(p); d=np.hypot(p[:,0]-q[0],p[:,1]-q[1]); s0=None
    # the place of the sharpest turn near q
    best=(38,None)
    for s in np.arange(max(L[int(d.argmin())]-near,18),min(L[int(d.argmin())]+near,L[-1]-18),4.):
        a,b,c=at(p,L,max(0,s-40)),at(p,L,s),at(p,L,min(L[-1],s+40)); u,v=b-a,c-b; t=abs(math.degrees((math.atan2(v[1],v[0])-math.atan2(u[1],u[0])+math.pi)%(2*math.pi)-math.pi))
        if t>best[0]: best=(t,s)
    if best[1] is None: return None
    s0=best[1]; r=[]
    for sg in(-1,1):
        a,b=s0+sg*leg[0],s0+sg*leg[1]; end=0 if sg<0 else L[-1]
        if sg*(end-a)<14: a=s0+sg*max(20,sg*(end-s0)*.45)
        b=max(0,b) if sg<0 else min(L[-1],b)
        if abs(b-a)<8: return None
        A,B=at(p,L,a),at(p,L,b); m=at(p,L,(a+b)/2); w=np.hypot(*(B-A)); dev=abs((B-A)[0]*(m-A)[1]-(B-A)[1]*(m-A)[0])/w
        if dev>w*.09+2: return None
        r.append((A,(A-B)/w,a))
    (A,u,a),(B,v,b)=r; det=u[0]*-v[1]+v[0]*u[1]
    if abs(det)<.12: return None
    w=B-A; x=(w[0]*-v[1]+v[0]*w[1])/det; X=A+u*x; now=at(p,L,s0)
    if x<0 or np.hypot(*(X-now))>most or np.hypot(*(X-now))<4: return None
    if tip is not None and np.hypot(*(X-np.array(tip)))>np.hypot(*(now-np.array(tip)))+4: return None      # must go towards the tip
    k=lambda s:float(np.interp(s,L,p[:,2])); P=[tuple(v) for v,s in zip(p,L) if s<a-1]+[(*at(p,L,a),k(a)),(X[0],X[1],k(s0)),(*at(p,L,b),k(b))]+[tuple(v) for v,s in zip(p,L) if s>b+1]
    return np.array(P,float)
def sharp(s,q,tip,**kw):
    """sharpen() for a stroke of the record, open or closed (a closed one is cut open opposite the corner first)"""
    p=np.array([(v[0],v[1],v[2] if len(v)>2 else 1.) for v in s.p],float)
    if s.fl&1:
        if np.hypot(*(p[0,:2]-p[-1,:2]))<1: p=p[:-1]
        if len(p)<4: return None
        i=int(np.hypot(p[:,0]-q[0],p[:,1]-q[1]).argmax()); p=np.roll(p,-i,axis=0); p=np.vstack([p,p[:1]]); n=sharpen(p,np.array(q),tip,**kw)
        return None if n is None else S([tuple(v) for v in n[:-1]],s.kind,s.st,s.en,s.fl,s.ang)
    n=sharpen(p,np.array(q),tip,**kw); return None if n is None else S([tuple(v) for v in n],s.kind,s.st,s.en,s.fl,s.ang)
def bits(ss,most=9000):
    """small filled pieces that only fill the point of a corner: gone, and the corner is made sharp instead"""
    did=0
    for f in[s for s in ss if s.kind==2]:
        P=np.array([v[:2] for v in f.p],float); a=abs(np.dot(P[:,0],np.roll(P[:,1],-1))-np.dot(P[:,1],np.roll(P[:,0],-1)))/2
        if a>most or np.ptp(P[:,0])>150 or np.ptp(P[:,1])>150: continue
        best=None
        for i,s in enumerate(ss):
            if s.kind!=0 or len(s.p)<3: continue
            p=np.array([v[:2] for v in s.p],float); d=np.sqrt(((P[:,None]-p[None])**2).sum(2)); 
            if d.min()>26: continue
            tip=P[int(d.min(1).argmax())]; q=p[int(np.hypot(p[:,0]-P[:,0].mean(),p[:,1]-P[:,1].mean()).argmin())]; n=sharp(s,q,tip,near=60,most=130)
            if n is not None: best=(i,n); break
        if best: i,n=best; ss[i]=n; ss[:]=[s for s in ss if s is not f]; did+=1
    return did
SF='/home/claude/w/pua/repair/scriptof.json'; SCRIPT=json.load(open(SF)) if os.path.exists(SF) else {}      # scriptof.py
READ=set('Latn Grek Cyrl Arab Deva Beng Guru Gujr Orya Taml Telu Knda Mlym Sinh Thai Laoo Tibt Mymr Khmr Geor Armn Hebr Ethi Cher Mong Syrc Thaa Nkoo Adlm Tfng Cans Copt Java Mtei Olck Cakm Rohg Zyyy Zinh'.split())      # read without trouble before: only lost bars come back, corners stay
def ends(ss,X,least=56.):
    """strokes that stop short: the path goes on to where the letter ends in print. A hook that turns off goes a little further, because Fieldhand's stem is thicker"""
    did=0
    for e in X:
        if e[0]!='end' or e[7]<least: continue
        q,t,hw=np.array(e[1:3]),np.array(e[3:5]),e[5]; d=t-q; L=float(np.hypot(*d))
        if L<30 or L>190: continue
        d=d/L; best=(999,None,0)
        for i,s in enumerate(ss):
            if s.kind!=0 or s.fl&1 or len(s.p)<2: continue
            for w in(0,-1):
                r=float(np.hypot(s.p[w][0]-q[0],s.p[w][1]-q[1]))
                if r<best[0]: best=(r,i,w)
        w0=[v[2] for s in ss if s.kind==0 for v in s.p if len(v)>2]; w0=float(np.median(w0)) if w0 else 1.; r,i,w=best
        if r<14:
            p=[(v[0],v[1],v[2] if len(v)>2 else 1.) for v in ss[i].p]; p=p if w==-1 else p[::-1]; j=len(p)-1
            while j>0 and math.hypot(p[j][0]-p[-1][0],p[j][1]-p[-1][1])<40: j-=1
            u=np.array(p[-1][:2])-np.array(p[j][:2]); u=u/(np.hypot(*u) or 1); turn=math.degrees(math.acos(max(-1,min(1,float(u@d)))))
            back=hw*.8*max(0.,1-turn/60.)-(8 if turn>50 else 0); t=q+d*(L-back); p[-1]=(p[-1][0],p[-1][1],max(p[-1][2],w0*.9)); n=max(1,int((L-back)/34)); a=np.array(p[-1][:2])
            p+=[(*(a+(t-a)*(m/n)),w0*(1. if m<n else .9)) for m in range(1,n+1)]; p=p if w==-1 else p[::-1]; o=ss[i]; ss[i]=S(p,o.kind,o.st if w==-1 else 0,o.en if w==0 else 0,o.fl,o.ang)
        else:
            t=q+d*(L-hw*.2); ss.append(S([(*q,w0*.86),(*((q+t)/2),w0*.9),(*t,w0*.86)],0,0,0,0,999.))
        did+=1
    return did
DF='/home/claude/w/pua/repair/drops.json'; DROP=json.load(open(DF)) if os.path.exists(DF) else {}      # drops.py
WEDGE=set('Xsux Xpeo Ugar Bhks Soyo Marc Diak Mani Ougr Phlp Lina Hung Cans Mong Tibt Deva Arab Zyyy Zinh'.split())
NOENDS=set('Xsux Xpeo Ugar Deva Tibt Arab Ougr Latn Grek Cyrl Zyyy Zinh Hani Nshu'.split())      # wedges, the drop of a Devanagari ga, serifs, the cut ends of joined letters
SKIP={'Egyp','Hluw','Zinh','Xpeo','Ugar'}      # pictures, and signs that get their wedges back (written/wedges.py)
SAMR={'838','839','83A','790','79D'}      # Samaritan punctuation: the end would run into the dot. Thaana seenu, sheenu: a barb
def LEAST(sc): return 70. if sc in READ else 56.
def tip_(ss,e):
    """does this only lengthen the end of a stroke, as at the point of an arrow, where three strokes meet?"""
    d=np.array(e[3:5])-np.array(e[1:3]); d=d/(np.hypot(*d) or 1)
    for q in ss:
        if q.kind!=0 or q.fl&1 or len(q.p)<2: continue
        for i,j in((0,min(len(q.p)-1,4)),(-1,-min(len(q.p),5))):
            a,b=np.array(q.p[i][:2]),np.array(q.p[j][:2]); u=a-b; n=np.hypot(*u)
            if n and np.hypot(*(a-np.array(e[1:3])))<60 and float(u@d)/n>.8: return True
    return False
def tips_ok(store,k):
    """may the strokes of this letter that stop short go on to their ends?"""
    sc=SCRIPT.get(store,{}).get(str(k)); return sc is not None and sc not in NOENDS and (store,str(k)) not in NOTIP
def tips(store,k): return tips_ok(store,k) and any(x[0]=='end' and x[7]>=LEAST(SCRIPT[store].get(str(k))) for x in KIND.get(store,{}).get(str(k),[]))
def _notip():
    import pickle; W=pickle.load(open('/home/claude/w/out/where.pkl','rb')); return {(W[int(c,16)][0],str(W[int(c,16)][1])) for c in SAMR if int(c,16) in W}
NOTIP=_notip()
def mend(store,k,rec,corners=None,bars=True,tips=None):
    sc=SCRIPT.get(store,{}).get(str(k)); corners=sc not in READ if corners is None else corners
    if sc=='Arab' or sc in SKIP: return None      # the small overhang where two lines of a letter cross: not needed, and read well without it
    X=KIND.get(store,{}).get(str(k),[])
    key,seed,hs,adv,fine,_=head(rec); ss=zig.strokes(rec); did=0
    if sc not in WEDGE:      # a stroke that ends in a drop: what is missing beside it is no bar. The pen goes a little further instead
        for dx,dy,r in DROP.get(store,{}).get(str(k),[]):
            n=[e for e in X if math.hypot(e[3]-dx,e[4]-dy)>r*1.3+8]
            if len(n)==len(X): continue
            X=n
            for i,s in enumerate(ss):
                if s.kind!=0 or s.fl&1 or len(s.p)<3: continue
                for w in(0,-1):
                    if math.hypot(s.p[w][0]-dx,s.p[w][1]-dy)<3:
                        p=[(v[0],v[1],v[2] if len(v)>2 else 1.) for v in s.p]; j=(2 if w==0 else -3); u=(p[w][0]-p[j][0],p[w][1]-p[j][1]); L=math.hypot(*u) or 1; q=(p[w][0]+u[0]/L*26,p[w][1]+u[1]/L*26,p[w][2]*1.1); ss[i]=S([q]+p if w==0 else p+[q],s.kind,s.st,s.en,s.fl,s.ang); did+=1
    if not X and not any(s.kind==2 for s in ss): return None
    if (tips_ok(store,k) if tips is None else tips): did+=ends(ss,X,LEAST(sc))
    if corners: did+=bits(ss)
    if corners:
        for e in X:
            if e[0]!='corner': continue
            q=np.array(e[1:3]); c=[(float(np.hypot(*(np.array([v[:2] for v in s.p])-q).T).min()),i) for i,s in enumerate(ss) if s.kind==0 and len(s.p)>2]
            if not c: continue
            d,i=min(c); s=ss[i]
            if d>30: continue
            n=sharp(s,q,e[3:5])
            if n is not None: ss[i]=n; did+=1
    if bars:
        w=[v[2] for s in ss if s.kind==0 for v in s.p if len(v)>2]; w=float(np.median(w)) if w else 1.
        for e in X:
            if e[0]!='bar' or math.hypot(e[3]-e[1],e[4]-e[2])>125: continue
            if sc=='Zyyy' and tip_(ss,e): continue
            x0,y0,x1,y1,hw=e[1:6]; d=math.hypot(x1-x0,y1-y0) or 1; f=1+max(0,min(OUT-hw*.62,34))/d; x1=x0+(x1-x0)*f; y1=y0+(y1-y0)*f      # as far beyond the thicker stem as in print
            ss.append(S([(x0,y0,w*.86),((x0+x1)/2,(y0+y1)/2,w*.86),(x1,y1,w*.86)],0,0,0,0,999.)); did+=1
    return pack(key,ss,adv,hs,seed,fine) if did else None
# ---- thinner pens for letters that need it (clear.py finds them, settle.py chooses)
CF='/home/claude/w/pua/repair/clear.json'; CLEAR=json.load(open(CF)) if os.path.exists(CF) else {}
HF='/home/claude/w/pua/repair/byhand.json'      # pens that I chose by eye, after a reader had doubted the letter
for _s,_m in (json.load(open(HF)) if os.path.exists(HF) else {}).items(): CLEAR.setdefault(_s,{}).update(_m)
def reach(ss,e):
    """free ends of strokes, e units further along"""
    out=[]
    for q in ss:
        if q.kind!=0 or q.fl&1 or len(q.p)<2 or not e: out.append(q); continue
        p=[tuple(v) for v in q.p]
        def far(i,d):
            j=i
            while 0<=j+d<len(p) and math.hypot(p[j][0]-p[i][0],p[j][1]-p[i][1])<30: j+=d
            return p[j]
        a,b=p[0],far(0,1); u=math.hypot(a[0]-b[0],a[1]-b[1]) or 1; c,d=p[-1],far(len(p)-1,-1); w=math.hypot(c[0]-d[0],c[1]-d[1]) or 1
        s=(a[0]+(a[0]-b[0])/u*e,a[1]+(a[1]-b[1])/u*e,a[2]); t=(c[0]+(c[0]-d[0])/w*e,c[1]+(c[1]-d[1])/w*e,c[2]); out.append(S([s]+p[1:-1]+[t] if len(p)>2 else [s,t],q.kind,q.st,q.en,q.fl,q.ang))
    return out
def change(b,legs=0,e=0):
    key,seed,hs,adv,fine,_=head(b); ss=zig.strokes(b)
    if legs: ss=zig.split(ss,turn=legs,reach=40)
    return pack(key,reach(ss,e),adv,hs,seed,fine)
def pen(par,H):
    r=[x for x in par.split() if not x.startswith('H=')]; return f'H={H} '+' '.join(r)
def filled(store):
    """numbers of the letters in which bits() finds something to do"""
    from outl import read_skb
    out=set(); sk=read_skb(f'/home/claude/w/out/sk_{store}.skb')
    for k,r in sk.items():
        ss=zig.strokes(r)
        if any(s.kind==2 for s in ss) and bits(ss): out.add(str(k))
    return out
