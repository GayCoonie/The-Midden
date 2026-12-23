"""joiner.py [PART ...] - does a mark still find its letter when an invisible joiner stands between them? Run it after placeall.py.
It asks the source font, tries two ways to file our own places (under 'mark', or under 'abvm' as well), and keeps the one that comes closer"""
import sys,glob,os,book; from place import *
from multiprocessing import Pool
def one(p):
    n,sc=os.path.basename(p)[:-5].rsplit('_',1); s=load(n,sc)
    if not s.place or not s.place.get('own'): return
    R=random.Random(5); TE=[t for t in (s.rnd(R) for _ in range(4000)) if t]; W=s.words(); W=R.sample(W,20000) if len(W)>20000 else W
    ms=sorted({c for k in 'MSDH' for c in s.K[k]}); ls=s.K['main'] or s.K['C'] or s.K['X']; ls=R.sample(ls,min(len(ls),24)); T=[]
    for t in (a+j+m for a in ls for m in ms for j in '\u200d\u200c'):
        q=split(s,t)
        if len(q)==1 and q[0][2]: T.append(t)
    r=[]
    for w in (False,True): s.place['abvm']=w; N=s.build(pos=lambda L,q:put(s,L,q)); r.append([check(s,N,X)[0] if X else 0 for X in (T,W,TE)])
    b=r[1][0]>r[0][0] and r[1][1]+r[1][2]>=r[0][1]+r[0][2]-.0005; d=book.load(p); d['place']['abvm']=b; book.dump(d,p); return n,sc,len(T),*r,'abvm' if b else 'as before'
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(SOLD+'*_????.json'),key=os.path.getsize,reverse=True) if not sys.argv[1:] or any(a in f for a in sys.argv[1:])]
    with Pool(int(os.environ.get('JOBS',4))) as P:
        for r in P.imap_unordered(one,F,chunksize=1): r and print(*r,flush=True)
    print('end')
