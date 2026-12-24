"""ambig.py WORDS.json [SCRIPT ...] - texts that look alike to the learned rules although the source sets them in different ways. The rules of a feature that the shaper runs early (the seeds) have made them alike, so no later rule can tell them apart: here the seeds need mending, not the rules"""
import sys,json; from place import *
def go(sc):
    s=load(HOME.get(sc,'liv'),sc); s.layers=[]; Z=s.build(); by=defaultdict(lambda:defaultdict(list))
    for t in A[sc]: by[Z.g(t)][s.S.v(t)].append(t)
    bad=[(k,v) for k,v in by.items() if len(v)>1]; n=sum(sum(map(len,v.values()))-max(map(len,v.values())) for _,v in bad); r=f'{sc}: {len(A[sc])} texts, {len(bad)} rows of glyphs with two meanings, {n} texts lose'
    for k,v in sorted(bad,key=lambda q:len(q[0]))[:10]: r+='\n   '+' '.join(k)+' <- '+'; '.join(f"{x[0]} = {' '.join(y)}" for y,x in v.items())
    return r
A=json.load(open(sys.argv[1]))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as P:
        for r in P.imap_unordered(go,sys.argv[2:] or sorted(A)): print(r[:3000],flush=True)
