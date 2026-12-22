"""thin.py STYLE STORE... : finds glyphs inked much thinner than their neighbours in density (a sign of doubled source strokes)."""
import sys,numpy as np,math
from store import skb,unpack
from skb import read_oub
O='/home/claude/w/out/'
def area(g):
    a=0;t=0
    for e in g.ends:
        e=int(e); x=g.x[a:e+1].astype(float); y=g.y[a:e+1].astype(float); t+=float(np.dot(x,np.roll(y,-1))-np.dot(np.roll(x,-1),y))/2; a=e+1
    return abs(t)
def run(st,name):
    R=[]; sk=skb(name)
    for k,g in read_oub(O+f'{st}_{name}.oub'):
        if k not in sk: continue
        L=0; n=0
        for q in unpack(sk[k])[1]:
            if q.kind==0 and len(q.p)>1: L+=sum(math.dist(p[:2],r[:2]) for p,r in zip(q.p,q.p[1:])); n+=1
        if L>50: R.append((k,n,L,area(g)/L))
    return R
if __name__=='__main__':
    st=sys.argv[1]
    for name in sys.argv[2:]:
        R=run(st,name); A=np.array([(r[2],r[3]) for r in R]); Ls=np.sort(A[:,0]); order=np.argsort(A[:,0]); med=np.empty(len(R)); w=A[order,1]
        for i in range(len(R)): a=max(0,i-150); med[i]=np.median(w[a:i+150])
        rel=w/med; bad=[(R[order[i]][0],R[order[i]][1],round(float(rel[i]),2)) for i in range(len(R)) if rel[i]<.62]
        print(st,name,len(R),'thin',len(bad),['%X:%d:%.2f'%b for b in sorted(bad,key=lambda b:b[2])][:60])
