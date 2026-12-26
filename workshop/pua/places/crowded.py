"""crowded.py - letters whose strokes stand so close together that the usual pen would fill them. They get a thinner one, which also leaves more white between strokes, as dense letters have in every script.
pens(store, sk, W, joined): {number: 'CR1' or 'CR2'}, by how much of its own hull a letter covers. Letters that join, signs, and shapes that are only narrow (Hebrew ו) keep the usual pen."""
import sys; sys.path[:0]=['/home/claude/par/pua','/home/claude/w/code','/home/claude/par/fam']
import numpy as np, cv2, unicodedata
from multiprocessing import Pool
from dense import crowd
import zig, classes
from skb import S
K=classes.K
def one(a):
    k,b=a; ss=[S([(p[0]*K,p[1]*K,p[2]) for p in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in zig.strokes(b) if q.p]
    if not ss: return k,0.,0.
    P=np.array([p[:2] for q in ss if q.kind==0 for p in q.p],np.float32)
    return k,crowd(ss)[1],(min(cv2.minAreaRect(P)[1]) if len(P)>2 else 0.)
def pens(store,sk,W,joined=(),only=None,lo=.50,hi=.56,side=230):
    if classes.STORE.get(store,'SCR') not in('SCR','HIS'): return {}
    sign={k for c,(n,k) in W.items() if n==store and unicodedata.category(chr(c))[0] in 'PSMZC' and unicodedata.name(chr(c),'')!=''}
    with Pool(4) as p: R=p.map(one,[(k,sk[k]) for k in sk if k not in joined and k not in sign and (only is None or k in only)],chunksize=200)
    return {k:'CR2' if c>hi else 'CR1' for k,c,h in R if c>lo and h>side}
