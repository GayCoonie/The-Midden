"""Duployan: how a letter picks its form (previous form + kinds of the next two letters), and whether joins are exit minus entry"""
from du3 import *
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
A=pickle.load(open('/tmp/du.pkl','rb')); B=pickle.load(open('/tmp/du3.pkl','rb')); f=lambda q:tuple(g for g,_,_ in q)
rows=[]; 
for k,(x,adv) in list(A.items())+list(B.items()):
    for i in range(len(k)-1):
        if x[i] and x[i+1]: rows.append((x[i][0][0],x[i+1][0][0],x[i+1][0][1]-x[i][0][1],x[i+1][0][2]-x[i][0][2]))
print('joins',len(rows)); ex=sorted({r[0] for r in rows}); en=sorted({r[1] for r in rows}); ie={g:i for i,g in enumerate(ex)}; ig={g:i for i,g in enumerate(en)}
pd=defaultdict(Counter)
for a,b,x,y in rows: pd[a,b][x,y]+=1
print('pairs of forms',len(pd),'with one place only',sum(len(v)==1 for v in pd.values())); amb=[(k,dict(v)) for k,v in pd.items() if len(v)>1]; [print('  ',a) for a in amb[:8]]
M=sp.lil_matrix((len(rows),len(ex)+len(en)))
for j,(a,b,_,_) in enumerate(rows): M[j,ie[a]]=1; M[j,len(ex)+ig[b]]=-1
M=M.tocsr()
for c in (2,3):
    y=np.array([r[c] for r in rows],float); w=np.ones(len(y))
    for _ in range(6): s=sl.lsqr(sp.diags(w)@M,w*y,atol=1e-10,btol=1e-10,iter_lim=3000)[0]; e=np.abs(M@s-y); w=1/np.maximum(e,.5)**.5
    print('xy'[c-2],'off by over 3 units: %.4f'%np.mean(e>3),'over 20: %.4f'%np.mean(e>20)); bad=[rows[j]+(round(float((M@s)[j])),) for j in np.nonzero(e>20)[0][:8]]; print(bad)
# the height of a word: where the first letter lands
h=Counter(x[0][0][2] for k,(x,_) in B.items() if x[0]); print('height of the first letter',h.most_common(8)); fx=Counter(min(q[0][1] for q in x if q) for x,_ in B.values()); print('leftmost',fx.most_common(4))
