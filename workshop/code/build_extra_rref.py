import random,subprocess,numpy as np
from outl import *; from skb import *; from store import unpack
def rref(recs,n=90):
    smp=random.Random(5).sample(recs,min(n,len(recs))); write_skb('/tmp/r0.skb',[packpoly(i,p,a,0,4) for i,(_,p,a) in enumerate(smp)]); subprocess.run(['./skel','/tmp/r0.skb','/tmp/r1.skb','BLOB=9999'],check=True); W=[]
    for d in read_skb('/tmp/r1.skb').values():
        for q in unpack(d)[1]:
            if q.kind==0: W+=[w for _,_,w in q.p]
    return float(np.median(W))*45 if W else 45
