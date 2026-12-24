"""alltrace.py - finds the lines and solid shapes of all printed signs once, for every family"""
import mstore; from mstore import *; import time
import parts; from parts import *
import split
def look(cs):
    o=[]
    for c in cs: a=parts._split(c); b=split.split_thin(c); o.append((c,a[0].shape!=b[0].shape or bool((a[0]!=b[0]).any())))
    return o
def sj2(cs,i):
    P={c:split.split_thin(c) for c in cs}; T={c:v[0] for c,v in P.items() if v[0].any()}; r=trace(list(T),sym=True,tag=f'tg{i}',pics=T) if T else {}
    return {c:(r.get(c,([],20.)),P[c]) for c in cs}
if __name__=='__main__' and len(sys.argv)>1:
    from multiprocessing import Pool; t=time.time(); parts._tr.update(pickle.load(open('/tmp/mus/tr.pkl','rb'))); C=sorted(D)
    with Pool(4) as p:
        ch=[c for r in p.imap_unordered(look,[C[i::64] for i in range(64)]) for c,x in r if x]; print('changed',len(ch),' '.join('%X'%c for c in sorted(ch)),round(time.time()-t),flush=True)
        for r in p.starmap(sj2,[(x,i) for i,x in enumerate([ch[i::16] for i in range(16)]) if x]):
            for c,(g,s) in r.items(): parts._tr[c,'sg']=g; parts._tr[c,'sp']=(None,s[1])
    pickle.dump({k:v for k,v in parts._tr.items() if k[1] in('sg','sp','sk')},open('/tmp/mus/tr2.pkl','wb')); print(round(time.time()-t)); sys.exit()
if __name__=='__main__':
    t=time.time(); C=sorted(D); presign(C,4); from multiprocessing import Pool
    pickle.dump({k:v for k,v in parts._tr.items() if k[1] in('sg','sp','sk')},open('/tmp/mus/tr.pkl','wb')); print(len(parts._tr),round(time.time()-t))
