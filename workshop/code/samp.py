"""size experiments on a random sample of Han"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import random,sys,subprocess,struct,time
from outl import read_skb; from skb import *
import os
P='/tmp/han_s.skb'
if not os.path.exists(P):
    d=open('/home/claude/w/out/sk_han.skb','rb').read(); n=struct.unpack_from('<I',d,4)[0]; o=8; rec=[]
    for _ in range(n):
        s=o; ns=struct.unpack_from('<H',d,o+18)[0]; o+=20
        for i in range(ns): k=struct.unpack_from('<H',d,o+4)[0]; o+=10+12*k
        rec.append(d[s:o])
    random.seed(4); write_skb(P,random.sample(rec,600))
def tsize(g):
    # rough TrueType size
    dx=np.diff(np.r_[0,g.x.astype(int)]); dy=np.diff(np.r_[0,g.y.astype(int)])
    b=lambda d: np.where(d==0,0,np.where(np.abs(d)<256,1,2)).sum()
    return 10+2*len(g.ends)+2+len(g.x)+b(dx)+b(dy)
for name,st,par in [l.split('|') for l in sys.argv[1:]]:
    t=time.time(); subprocess.run(['./brush',st,P,'/tmp/han_s.oub']+par.split(),check=True); t=time.time()-t
    o=dict(read_oub('/tmp/han_s.oub')); print(name,st,'pts',round(np.mean([len(g.x) for g in o.values()])),'contours',round(np.mean([len(g.ends) for g in o.values()])),'bytes',round(np.mean([tsize(g) for g in o.values()])),'ms',round(t/600*1000,1))
