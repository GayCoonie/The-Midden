"""thin.py WORKSPACE [STORE...] - how broad the ink of each letter is (its area over the length of its lines), to find letters that run along the nib"""
import sys,os; sys.path.insert(0,'/home/claude/w/code'); sys.path.insert(0,'/home/claude/w/pua'); import numpy as np,pickle,collections
from skb import *; from outl import read_skb; from store import unpack
WS=sys.argv[1]; WH=pickle.load(open('/home/claude/w/out/where.pkl','rb')); from ucd import NAME,block
def area(q):
    A=0; s=0
    for e in q.ends:
        x=np.r_[q.x[s:e+1],q.x[s]].astype(float); y=np.r_[q.y[s:e+1],q.y[s]].astype(float); A+=(x[:-1]*y[1:]-x[1:]*y[:-1]).sum()/2; s=e+1
    return abs(A)
for st in sys.argv[2:]:
    sk=read_skb(f'{WS}/out/sk_{st}.skb'); inv=collections.defaultdict(list); [inv[g].append(c) for c,(q,g) in WH.items() if q==st]; R=[]
    for k,o in read_oub(f'{WS}/out/W_{st}.oub'):
        if k not in sk or not len(o.x): continue
        ss=unpack(sk[k])[1]; L=sum(np.hypot(*np.diff(np.array([p[:2] for p in q.p]),axis=0).T).sum() for q in ss if q.kind==STROKE and len(q.p)>1)
        if L>150: R.append((area(o)/L,k,L))
    m=np.median([r[0] for r in R]); bad=sorted(r for r in R if r[0]<.5*m); by=collections.Counter(block(inv[k][0]) if inv.get(k) else '?' for _,k,_ in bad); print(st,len(R),'median',round(m,1),'thin',len(bad),by.most_common(12)); print('   ',[(round(a),'%X'%inv[k][0]) for a,k,_ in bad if inv.get(k)][:30])
