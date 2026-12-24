"""thinlist.py WS STYLE STORE ... - letters that are clearly thinner (or thicker) than the rest of their script, by the mean width of their ink"""
import sys,collections; sys.path.insert(0,'/home/claude/w/code'); import numpy as np,pickle
from skb import read_oub; from ucd import block,CAT
W=pickle.load(open('/home/claude/w/out/where.pkl','rb'))
def width(g):
    a=per=0.; s=0; P=np.stack([g.x,g.y],1).astype(float)
    for e in g.ends: q=P[s:int(e)+1]; s=int(e)+1; r=np.roll(q,-1,0); a+=float((q[:,0]*r[:,1]-r[:,0]*q[:,1]).sum())/2; per+=float(np.hypot(*(r-q).T).sum())
    return 2*abs(a)/max(per,1)
if __name__=='__main__':
    ws,st=sys.argv[1:3]
    for s in sys.argv[3:]:
        inv={}
        for c,(n,k) in W.items():
            if n==s: inv.setdefault(k,c)
        by=collections.defaultdict(list)
        for k,g in read_oub(f'{ws}/out/{st}_{s}.oub'):
            c=inv.get(k)
            if c and len(g.x) and CAT[c] in('Lo','Lu','Ll','Nd') and max(np.ptp(g.x),np.ptp(g.y))>260: by[block(c)].append((width(g),c))
        for b,L in sorted(by.items()):
            if len(L)<8: continue
            m=float(np.median([w for w,_ in L])); t=sorted((w/m,c) for w,c in L if w<.8*m)
            if t: print(f'{b} {len(t)}/{len(L)} median {m:.0f}:',' '.join(f'{chr(c)}{r:.2f}' for r,c in t[:16]))
