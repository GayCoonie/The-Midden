"""gaps.py w STYLE FONTFOLDER N OUT.json (absolute paths, needs rules/final.py) : distance from letter to letter, finished font against the plain one; which glyphs stand more than LIM units further apart than in print"""
import sys,os,json,random; w,st,fd,N,out=sys.argv[1:6]; N=int(N); os.environ['FDIR']=fd; sys.argv=['x']; os.chdir(f'/home/claude/{w}/rules'); sys.path.insert(0,'.')
from final import *; import final as Y; from collections import defaultdict,Counter
WJ=json.load(open('words.json')); GR=json.load(open('/home/claude/w/out/grid.json')); PL=json.load(open('/home/claude/w/out/pl.json')) if os.path.exists('/home/claude/w/out/pl.json') else {}; LIM=170
def go(a):
    v,src_,sc,k,n=a
    if getattr(Y,'V_',None)!=v: Y.start(st,v); Y.V_=v
    nm=Y.NM[src_][0]; s=load(src_,sc); gl=s.t['glyf']; z=1000/s.t['head'].unitsPerEm; back={}
    for g,q in nm.items(): back.setdefault(q,[]).append(g)
    W=[t for t in dict.fromkeys(WJ.get(sc,[])+PL.get(sc,[])+GR.get(sc,[])) if all(ord(c) in s.cm for c in t)]; W=(random.Random(7).sample(W,N) if len(W)>N else W)[k::n]; ord_=Y.ORD; C=Counter(); X={}
    from fontTools.ttLib import TTFont
    if not hasattr(Y,'GF_') or Y.GF_[0]!=v: f=TTFont(f'{Y.FD}{Y.FAM[st]}{Y.VN[v]}-Regular.ttf',lazy=True); Y.GF_=(v,f['glyf'],f.getGlyphOrder())
    g1,go1=Y.GF_[1:]; c0,c1={},{}
    def ink0(g):
        if g not in c0: q=gl[g]; c0[g]=(q.xMin*z,q.xMax*z) if q.numberOfContours else None
        return c0[g]
    def ink1(i):
        if i not in c1: q=g1[go1[i]]; c1[i]=(q.xMin,q.xMax) if q.numberOfContours else None
        return c1[i]
    for t in W:
        a=[(q[0],q[2]+ink0(q[0])[0],q[2]+ink0(q[0])[1]) for q in s.S.raw(t) if q[0] in s.ink and ink0(q[0])]; b=[(g,x+ink1(g)[0],x+ink1(g)[1]) for g,c,x,y,w_ in Y.shape(Y.HF,t) if ink1(g)]
        if len(a)!=len(b) or len(a)<2: C['skip']+=1; continue
        C['n']+=1
        for i in range(len(a)-1):
            # room between the inks: how far the later one starts from the end of this one, and from its start
            d0=(a[i+1][1]+a[i+1][2])/2-(a[i][1]+a[i][2])/2; d1=(b[i+1][1]+b[i+1][2])/2-(b[i][1]+b[i][2])/2
            if abs(d1-d0)>LIM+.12*abs(d0): e=(a[i][0],a[i+1][0]); C[e]+=1; X.setdefault(e,(t,round(d0),round(d1)))
    return sc,C,X
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for v in (1,2):
        NMv=pickle.load(open(f'/home/claude/{w}/out/own_names_{st}{v}.pkl','rb'))
        for src_,(_,_,scs) in NMv.items():
            for sc in scs:
                n=min(len(WJ.get(sc,[]))+len(GR.get(sc,[]))+len(PL.get(sc,[])),N)
                if n: J+=[(v,src_,sc,k,n//5000+1) for k in range(n//5000+1)]
    T={}
    with Pool(4) as P:
        for sc,C,X in P.imap_unordered(go,J,1): q=T.setdefault(sc,[Counter(),{}]); q[0].update(C); q[1].update({k:x for k,x in X.items() if k not in q[1]})
    R=[]
    for sc,(C,X) in sorted(T.items()):
        A=Counter(); 
        for e,n in C.items():
            if isinstance(e,tuple): A[e[0]]+=n
        R.append((sc,C['n'],C['skip'],sum(A.values()),[(g,n,next(X[e] for e in X if e[0]==g)) for g,n in A.most_common(12)]))
    json.dump(R,open(out,'w'),ensure_ascii=False)
    for r in R:
        if r[3]: print(*r[:4],r[4][:6])
