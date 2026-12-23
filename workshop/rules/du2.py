import random,time; from bb import *; from ucd import *; from collections import Counter,defaultdict; from multiprocessing import Pool
S,t=source('NotoSansDuployan'); o=t.getGlyphOrder(); cm=t.getBestCmap(); L=[c for c in cm if 0x1bc00<=c<=0x1bc9f and CAT.get(c)=='Lo']
def seg(s):
    r=defaultdict(list)
    for g,k,*_ in S(s): r[k].append(o[g])
    return tuple(tuple(r.get(i,())) for i in range(len(s)))
def go(ss):
    t0=time.time(); r={}
    for s in ss:
        if time.time()-t0>12: break
        r[s]=seg(''.join(map(chr,s)))
    return r
if __name__=='__main__':
    print(len(L)); t0=time.time(); print([[o[x[0]] for x in S(''.join(map(chr,s)))] for s in ((L[1],L[8]),(L[1],L[8],L[30]))],round(time.time()-t0,2))
    R=random.Random(1); pick=R.sample(L,16); T=[(a,b,c) for a in pick for b in pick for c in pick]; R.shuffle(T)
    with Pool(4) as p:
        A={}; [A.update(x) for x in p.map(go,[[(a,b) for a in pick for b in pick][i::4] for i in range(4)])]; B={}; [B.update(x) for x in p.map(go,[T[i::4] for i in range(4)])]
    print('pairs',len(A),'triples',len(B),round(time.time()-t0,1)); C=Counter(); mid=defaultdict(Counter)
    for (a,b,c),x in B.items():
        if (a,b) in A and (b,c) in A: C['n']+=1; C['first']+=x[0]==A[a,b][0]; C['last']+=x[2]==A[b,c][1]; mid[b,A[a,b][1],A[b,c][0]][x[1]]+=1
    tot=sum(sum(v.values()) for v in mid.values()); print(dict(C),'middle settled by its two pairs',sum(v.most_common(1)[0][1] for v in mid.values())/max(1,tot),len(mid))
