"""wide.py [SCRIPT ...] - signs that take no room of their own in the source, although they stand beside a letter: there the letter before them gets a wider cell. In our fonts such a sign has its own cell. Adds 'wide' to the rule file"""
import sys,os,glob,pickle; import numpy as np; from place import *; from multiprocessing import Pool
def look(n,sc):
    s=load(n,sc)
    if 'C' not in s.K: return n,sc,None
    gl=s.t['glyf']; k=1000/s.t['head'].unitsPerEm; R=random.Random(4); alone=defaultdict(Counter); rows=[]; T=[t for t in [s.plain(R) for _ in range(4000)]+[s.rnd(R) for _ in range(2500)]+[chr(c) for c in s.cs] if t]
    for t in T:
        r=[q for q in s.S.raw(t) if q[0] in s.ink]; i=0
        while i<len(r):
            j=i+1
            while j<len(r) and r[j][4]<=0: j+=1
            if r[i][4]>0:
                if j==i+1: alone[r[i][0]][r[i][4]]+=1
                else: rows.append((r[i],r[i+1:j]))
            i=j
    c=defaultdict(list)
    for q,ms in rows:
        if not alone[q[0]]: continue
        w=alone[q[0]].most_common(1)[0][0]
        for m in ms: a=m[2]-q[2]-w; c[m[0]].append((q[4]-w if len(ms)==1 else None,a+gl[m[0]].xMin*k,a+gl[m[0]].xMax*k))
    out={}
    for m,l in c.items():
        d=[x[0] for x in l if x[0] is not None]; e,r=(float(np.median([x[i] for x in l])) for i in(1,2))
        if len(d)>=3 and np.median(d)>60 and r>60 and r>-1.5*e: out[m]=(len(l),int(np.median(d)),int(e),int(r))
    return n,sc,out
def go(f): return look(*os.path.basename(f)[:-5].rsplit('_',1))
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(SOLD+'*_????.json')) if 'Sgnw' not in f and (len(sys.argv)<2 or f[-9:-5] in sys.argv[1:])]
    with Pool(int(os.environ.get('JOBS',4))) as P:
        for n,sc,o in P.imap(go,F):
            if o is None: continue
            p=SOLD+f'{n}_{sc}.json'; d=book.load(p); o_={g:v[2] for g,v in o.items()}      # how far it reaches back over the letter
            if o_!=d.get('wide',{}): d['wide']=o_; book.dump(d,p)
            if o: print(n,sc,{g:v+(g in d['marks'],) for g,v in o.items()},flush=True)
