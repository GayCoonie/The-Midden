"""askkinds.py - Duployan, step 4: asks for every kind of letter that turns, behind every kind of letter, with every rest of a word"""
from known import *
if __name__=='__main__':
    t0=time.time(); kd={}; [kd.setdefault((TY[c],next(i for i,v in enumerate(Z['nk']) if ord(c) in v),PK[c]),[]).append(c) for c in sorted(var)]
    # do the letters of one kind really take the same forms? asked with the old texts
    T=defaultdict(dict)
    for s,x in old():
        r=rests(s); p='|'
        for i,c in enumerate(s):
            if not x[i]: p='?'; continue
            if c in var: T[p,r[i]].setdefault(c,label(c,x[i]))
            p=(c,label(c,x[i])) if c in var else 'f%d'%PK[c]
    out=[]
    for v in kd.values():
        left=list(v)
        while left:
            a=left[0]; same_=[a]
            for b in left[1:]:
                n=[q[a]==q[b] for q in T.values() if a in q and b in q]
                if n and sum(n)>=.97*len(n): same_.append(b)
            out.append(same_); left=[c for c in left if c not in same_]
    print('letters that take the same forms',len(out),[' '.join('%X'%ord(c) for c in v) for v in out]); lefts=['']+[chr(v[0]) for v in Z['pk']]
    J=[a+v[0]+states[i] for a in lefts for v in out for i in range(len(states))]; random.Random(1).shuffle(J); print('texts',len(J),flush=True)
    P=Pool(JOBS)
    for k in range(0,len(J),20000): many(J[k:k+20000],P); print(k,round(time.time()-t0,1),flush=True)
    keep(); pickle.dump(out,open(WORK+'askkinds.pkl','wb')); print('end',round(time.time()-t0,1))
