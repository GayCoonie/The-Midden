"""hands.py - one door to the hands: take(hand, strokes, seed) gives strokes the habits of blackletter ('goth') or of an English scribe of about 1000 ('insular') and holds the new letter against the old one.
Where the number of pieces or of closed white spaces changes, a milder form is taken, and the old path as the last way out."""
import numpy as np,cv2
from skb import S,STROKE,DOT,FILL,CUT,CLOSED,CONS,CONE
import goth,insular
cv2.setNumThreads(1)
def topo(ss,w=74,P=.16):
    """pieces and closed white spaces when the letter is written with an even pen"""
    pts=np.array([p[:2] for q in ss for p in q.p],float)
    if not len(pts): return 0,0
    x0,y0=pts.min(0)-90; x1,y1=pts.max(0)+90; W,H=int((x1-x0)*P)+3,int((y1-y0)*P)+3; I=np.zeros((H,W),np.uint8); f=lambda a:np.round((np.asarray(a,float)[:,:2]-[x0,y0])*P*16).astype(np.int32)
    for q in ss:
        if q.kind==DOT:
            for x,y,r in q.p: cv2.circle(I,tuple(int(v) for v in f([(x,y)])[0]),int(max(r,24)*P*16),255,-1,shift=4)
        elif q.kind==FILL: cv2.fillPoly(I,[f(q.p)],255,shift=4)
        elif q.kind==STROKE:
            a=f(q.p); m=float(np.median([p[2] for p in q.p])); t=max(1,int(round(w*min(1.1,max(.25,m))*P)))
            if q.fl&64: continue
            if len(a)==1: cv2.circle(I,tuple(int(v) for v in a[0]),t*8,255,-1,shift=4)
            else: cv2.polylines(I,[a],bool(q.fl&CLOSED),255,t,shift=4)
    n=cv2.connectedComponents(I)[0]-1; J=255-I; k,_,st,_=cv2.connectedComponentsWithStats(J,connectivity=4); return n,sum(1 for i in range(1,k) if st[i][4]>9)-1
def joints(ss,j):
    """in scripts whose letters join, a level stroke that ends at the edge of the letter goes on in the next one"""
    if not j: return ss
    X=[p[0] for q in ss for p in q.p]; a,b=min(X),max(X); out=[]
    for q in ss:
        fl=q.fl
        if q.kind==STROKE and len(q.p)>1 and not fl&CLOSED:
            for e,o,F in((q.p[0],q.p[min(3,len(q.p)-1)],CONS),(q.p[-1],q.p[-min(4,len(q.p))],CONE)):
                if (e[0]<a+34 or e[0]>b-34) and abs(e[1]-o[1])<.8*abs(e[0]-o[0]): fl|=F
        out.append(S(q.p,q.kind,q.st,q.en,fl,q.ang))
    return out
def back(new,old):
    """the marks that joints() made are only for the habits; the ink wants to know nothing of them"""
    own_={(round(p[0]),round(p[1])) for q in old if q.kind==STROKE for p,F in((q.p[0],CONS),(q.p[-1],CONE)) if q.fl&F}
    for q in new:
        if q.kind==STROKE:
            for p,F in((q.p[0],CONS),(q.p[-1],CONE)):
                if q.fl&F and (round(p[0]),round(p[1])) not in own_: q.fl&=~F
    return new
PLAINHEAD={0xb3e,0xb57}      # Odia ā: with a wedge at its head it read as ī
REACH=22      # how far a level stroke goes on past the edge of a Mongolian letter: two slanted ends that only touch leave a white crack
def reach(new,old):
    X=[p[0] for q in old for p in q.p]; a,b=min(X),max(X)
    for q in new:
        if q.kind!=STROKE or len(q.p)<2 or q.fl&CLOSED: continue
        for i,j in((0,min(3,len(q.p)-1)),(-1,-min(4,len(q.p)))):
            (x,y,w),o=q.p[i],q.p[j]
            if abs(y-o[1])<.8*abs(x-o[0]) and (x<a+34 and x<o[0] or x>b-34 and x>o[0]): e=(x+(REACH if x>o[0] else -REACH),y,w); q.p=[e]+list(q.p) if i==0 else list(q.p)+[e]
    return new
def take(hand,ss,seed,joined=False,c=None,small=None,sc=None):
    """-> (strokes, how: full, small, no feet, mild, old or keep). c: the character, for the thin line in big letters; joined: its level ends meet the next letter"""
    if not ss or not any(q.kind==STROKE for q in ss): return ss,'keep'
    if c in PLAINHEAD: small=small or 1; head=0
    else: head=1
    P=np.array([p[:2] for q in ss for p in q.p]); size=float(max(np.ptp(P[:,0]),np.ptp(P[:,1]))); u=small or min(1,max(.45,size/470)); j=joints(ss,joined); t=topo(ss); X=P[:,0]; fix=(X.min(),X.max()) if joined else (); amp=(6. if joined else 9.)*u
    if hand=='goth': tries=[lambda:goth.broke(j,u),lambda:goth.broke(j,u*.55),lambda:goth.broke(j,u,False,False),lambda:goth.broke(j,u,False,False,.45)]
    else: f=.9 if joined else 1.15; amp*=.55; tries=[lambda:insular.habits(j,u,wedge=f*1.1*head),lambda:insular.habits(j,u,wedge=.6*f*head),lambda:insular.habits(j,u,wedge=0)]
    for i,g in enumerate(tries):
        n=goth.sway(g(),seed,amp,fix)
        if topo(n)==t:
            n=back(n,ss)
            if sc=='Mong': n=reach(n,ss)
            if hand=='goth' and i==0 and goth.big(c): n+=goth.hair(n)      # after the sway: the thin line follows its stem
            return n,('full','small','no feet','mild')[i]
    return ss,'old'
