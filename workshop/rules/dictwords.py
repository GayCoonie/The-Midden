"""dictwords.py w STYLE FONTFOLDER N OUT.json : dictionary words, finished font against the plain font"""
import sys,os,json,random; w,st,fd,N,out=sys.argv[1:6]; N=int(N); os.environ['FDIR']=fd; sys.argv=['x']; os.chdir(f'/home/claude/{w}/rules'); sys.path.insert(0,'.')
from final import *; import final as Y
WJ=json.load(open(os.environ.get('WORDS','words.json')))
def go(a):
    v,src_,sc,k,n=a
    if getattr(Y,'V_',None)!=v: Y.start(st,v); Y.V_=v
    nm=Y.NM[src_][0]; back=defaultdict(list); s=load(src_,sc)
    for g,q in nm.items(): back[q].append(g)
    W=[t for t in WJ.get(sc,[]) if all(ord(c) in s.cm for c in t)]; W=(random.Random(7).sample(W,N) if len(W)>N else W)[k::n]; bad=[]; ord_=Y.ORD; box=Y.A['box']
    for t in W:
        a=[q[0] for q in s.S.raw(t) if q[0] in s.ink]; b=[]
        for g,*_ in Y.shape(Y.HF,t):
            q=ord_[g]; z=back.get(q)
            if z and any(x in s.ink for x in z): b.append(z)
            elif not z and box.get(q): b.append([q])
        if len(a)!=len(b) or any(x not in y for x,y in zip(a,b)): bad.append(t)
    return sc,len(W),bad
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for v in (1,2):
        NMv=pickle.load(open(f'/home/claude/{w}/out/own_names_{st}{v}.pkl','rb'))
        for src_,(_,_,scs) in NMv.items():
            for sc in scs:
                n=min(len(WJ.get(sc,[])),N)
                if n: J+=[(v,src_,sc,k,n//6000+1) for k in range(n//6000+1)]
    T={}
    with Pool(4) as P:
        for sc,n,b in P.imap_unordered(go,J,1): q=T.setdefault(sc,[0,[]]); q[0]+=n; q[1]+=b
    json.dump(T,open(out,'w'),ensure_ascii=False)
    for sc,(n,b) in sorted(T.items()): print(sc,n,len(b),b[:4]) if b else None
    print('all',sum(q[0] for q in T.values()),'words,',sum(len(q[1]) for q in T.values()),'in another form')
