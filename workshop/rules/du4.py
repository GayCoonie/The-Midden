"""Duployan with rules of our own: every letter picks its form by its neighbours, and the pen runs on from one letter into the next"""
import time,pickle,numpy as np; from du3 import *; from learn import *
hm=t['hmtx'].metrics; A=pickle.load(open('/tmp/du.pkl','rb')); ONE={a:tuple(g for g,_,_ in A[a,][0][0]) for a in L}
SEC={g for v in ONE.values() for g in v[1:]}|{g for (x,_) in A.values() for q in x for g,_,_ in q[1:]}        # the little marks over a letter
CMAP={a:ONE[a][0] for a in L}
def ours(rules):
    n=bare(t); La=Layout(n)
    for q in n['cmap'].tables:
        if q.format==12: q.cmap.update(CMAP)
    sc=('DFLT','dupl')
    for r in rules: put(La,r,'calt',sc)
    La.finish({g:3 if g in SEC else 1 for g in o[1:]}); return Shaper(data(n))
base=lambda q: tuple(v[0][0] for v in q if v)
if __name__=='__main__':
    t0=time.time(); R=random.Random(2); T3=[tuple(R.choice(L) for _ in range(R.choice((3,3,4)))) for _ in range(24000)]; TE=[tuple(R.choice(L) for _ in range(R.randint(3,8))) for _ in range(6000)]
    if __import__('os').path.exists('/tmp/du3.pkl'): B=pickle.load(open('/tmp/du3.pkl','rb'))
    else:
      with Pool(4) as p: B={}; [B.update(x) for x in p.imap_unordered(go2,[(T3+TE)[i::64] for i in range(64)])]
    pickle.dump(B,open('/tmp/du3.pkl','wb')); print('asked',len(B),round(time.time()-t0,1),flush=True)
    TR=[(k,base(x)) for k,(x,_) in A.items()]+[(k,base(B[k][0])) for k in T3]; te=[(k,base(B[k][0])) for k in TE]; LR=[]
    for it in range(5):
        N=ours(LR); out=lambda k: tuple(o[g] for g,*_ in N(''.join(map(chr,k)))); ok=[out(k)==v for k,v in te]; lt=[(x,y) for k,v in te for x,y in zip(out(k),v)]
        print('round',it,'words of 3 to 8 letters never seen: %.4f'%np.mean(ok),'letters %.5f'%np.mean([x==y for x,y in lt]),'rules',sum(map(len,LR)),round(time.time()-t0,1),flush=True)
        r=learn(None,[(out(k),v) for k,v in TR]); 
        if not r or it==4: break
        LR.append(r)
    bad=[(out(k),v) for k,v in te if out(k)!=v][:8]; [print(b) for b in bad]; pickle.dump(LR,open('/tmp/du_rules.pkl','wb'))
