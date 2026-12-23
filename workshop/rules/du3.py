import time,pickle; from du2 import *
from fontTools.ttLib import TTFont
ink=[t['glyf'][g].numberOfContours!=0 for g in o]; vis={g for g,i in zip(o,ink) if i}
def seg2(s):
    r=defaultdict(list); x=0
    for g,k,a,dx,dy in S(s):
        if o[g] in vis: r[k].append((o[g],x+dx,dy))
        x+=a
    return tuple(tuple(r.get(i,())) for i in range(len(s))),x
def go2(ss): return {s:seg2(''.join(map(chr,s))) for s in ss}
if __name__=='__main__':
    t0=time.time(); T=[(a,) for a in L]+[(a,b) for a in L for b in L]
    with Pool(4) as p: A={}; [A.update(x) for x in p.imap_unordered(go2,[T[i::64] for i in range(64)])]
    pickle.dump(A,open('/tmp/du.pkl','wb')); print(len(A),round(time.time()-t0,1)); one={a:A[a,][0][0] for a in L}; print(Counter(len(v) for v in one.values()))
    R=defaultdict(Counter); LF=defaultdict(Counter)
    for a in L:
        for b in L: x,_=A[a,b]; LF[a][tuple(g[0] for g in x[0])]+=1; R[b][tuple(g[0] for g in x[1])]+=1
    print('forms as first letter',sorted(Counter(len(v) for v in LF.values()).items())); print('forms as second letter',sorted(Counter(len(v) for v in R.values()).items()))
    ln=Counter((len(x[0]),len(x[1])) for k,(x,_) in A.items() if len(k)==2); print(ln.most_common(8)); 
    for a in L[:3]+L[30:33]+L[60:63]: print('%X'%a,NAME[a][:30],one[a],'first',list(LF[a].items())[:4],'second',list(R[a].items())[:4])
