"""lostkinds.py - sorts what lost.py found into bars (beside a straight stretch of the path) and corners (beside a bend) -> lost_kinds.json {store:{number:[[kind, x0,y0,x1,y1,half,size,out], ...]}}, and counts them by script"""
import sys,json,math,collections; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np, paths as fhink, zig; from outl import read_skb; from multiprocessing import Pool
from ucd import block
def bend(P,q,r=46):
    """how much does the path turn near q? the largest turn between two directions r units before and after a point near q"""
    best=0.; end=True
    for p in P:
        if len(p)<2: continue
        d=np.hypot(p[:,0]-q[0],p[:,1]-q[1]); 
        if d.min()>26: continue
        L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); 
        for i in np.where(d<max(d.min()+1,34))[0]:
            a,b=L[i]-r,L[i]+r
            if a<-.45*r or b>L[-1]+.45*r: continue
            end=False; u=p[i]-np.array([np.interp(a,L,p[:,0]),np.interp(a,L,p[:,1])]); v=np.array([np.interp(b,L,p[:,0]),np.interp(b,L,p[:,1])])-p[i]
            t=abs(math.degrees((math.atan2(v[1],v[0])-math.atan2(u[1],u[0])+math.pi)%(2*math.pi)-math.pi)); best=max(best,t)
    return best,end
def one(a):
    k,b,L=a; P=[]
    from lost import dense
    for q in zig.strokes(b):
        if q.kind in(0,2) and len(q.p)>1: P.append(dense([v[:2] for v in q.p]+([q.p[0][:2]] if q.kind==2 or q.fl&1 else []),6))
    out=[]; E=[]      # free ends: ends of paths that touch no other path
    for i,p in enumerate(P):
        if len(p)<2 or np.hypot(*(p[0]-p[-1]))<8: continue
        for e in(p[0],p[-1]):
            if all(np.hypot(*(o-e).T).min()>16 for j,o in enumerate(P) if j!=i): E.append(e)
    for x0,y0,x1,y1,hw,size,far in L:
        t,end=bend(P,(x0,y0)); tip=min([math.hypot(x0-e[0],y0-e[1]) for e in E] or [999]); d=math.hypot(x1-x0,y1-y0); k_='end' if end or tip<42 and t<60 else 'corner' if t>38 else 'bar'; out.append([k_,x0,y0,x1,y1,hw,size,far,round(t)])
    ends=[o for o in out if o[0]=='end']      # a small bar across the end of a stroke is lost on both sides
    for o in ends:
        for q in ends:
            if q is not o and math.hypot(o[1]-q[1],o[2]-q[2])<30:
                u,v=(o[3]-o[1],o[4]-o[2]),(q[3]-q[1],q[4]-q[2]); m=math.hypot(*u)*math.hypot(*v)
                if m and (u[0]*v[0]+u[1]*v[1])/m<-.6: o[0]=q[0]='bar'
    return k,out
if __name__=='__main__':
    A=json.load(open('/home/claude/w/pua/repair/lost_all.json')); R={}; inv=collections.defaultdict(dict)
    for c,(n,k) in fhink.W.items(): inv[n].setdefault(k,c)
    with Pool(4) as p:
        for s,D in A.items():
            sk=read_skb(fhink.O+f'sk_{s}.skb'); R[s]={str(k):o for k,o in p.map(one,[(int(k),sk[int(k)],L) for k,L in D.items()],chunksize=100)}
    json.dump(R,open('/home/claude/w/pua/repair/lost_kinds.json','w')); C=collections.defaultdict(collections.Counter)
    for s,D in R.items():
        for k,L in D.items():
            c=inv[s].get(int(k)); b=block(c) if c else '(joined forms) '+s
            for x in L: C[b][x[0]+('+' if x[6]>1400 else '')]+=1; 
            C[b]['letters']+=1
    for b,c in sorted(C.items(),key=lambda t:-t[1]['letters'])[:70]: print(b,dict(c))
