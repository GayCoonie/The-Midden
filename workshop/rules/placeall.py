"""placeall.py [PART ...] - runs place.py for every script again and keeps whichever places are better, the old or the new"""
import sys,glob,os,book; from place import *
from multiprocessing import Pool
def one(p):
    n,sc=os.path.basename(p)[:-5].rsplit('_',1); d=book.load(p)
    if not d.get('place') or not d['place'].get('own'): return n,sc,'no places'
    try:
        s=load(n,sc); R=random.Random(123); TE=[t for t in (s.rnd(R) for _ in range(6000)) if t]+[t for t in (s.plain(R) for _ in range(3000)) if t]+[t for t in (s.ordered(R) for _ in range(3000 if s.K['C'] or s.K['X'] else 0)) if t]; W=s.words(); W=R.sample(W,20000) if len(W)>20000 else W
        def rate(q): N=q.build(pos=lambda L,x:put(q,L,x)); return sum(check(q,N,X)[0] for X in (W,TE) if X)
        a=rate(s); r=run(n,sc,out=lambda *z,**k:None); b=rate(r)
        if b>a: save2(r)
        return n,sc,len(W),round(a,4),round(b,4),'new' if b>a else 'old',round(time.time()-r.t0)
    except Exception as e: return n,sc,'error',repr(e)[:150]
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(SOLD+'*_????.json'),key=os.path.getsize,reverse=True) if not sys.argv[1:] or any(a in f for a in sys.argv[1:])]
    with Pool(int(os.environ.get('JOBS',4))) as P:
        for r in P.imap_unordered(one,F,chunksize=1): print(*r,flush=True)
    print('end')
