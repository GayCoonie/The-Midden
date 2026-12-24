"""texts.py - Duployan, step 1: the first questions. Every letter and every pair of letters, 30,000 words of random letters, and words that show every form so far in front of a letter of each kind.
Then it notes which letters keep one shape, and which ones act alike as the next letter or as the one before"""
from look import *; from ucd import *
def ask(T): return {s:raw(''.join(map(chr,s))) for s in T}
def every(T,P): A={}; [A.update(x) for x in P.imap(ask,[T[i:i+400] for i in range(0,len(T),400)])]; return A
f=lambda q: tuple(same[g] for g,_,_ in q)
def main():
    t0=time.time(); P=Pool(JOBS); cm=t.getBestCmap(); L=[c for c in cm if 0x1bc00<=c<=0x1bc9f and CAT.get(c)=='Lo']; A=every([(a,) for a in L]+[(a,b) for a in L for b in L],P); print('letters',len(L),'pairs',len(A)-len(L),round(time.time()-t0,1),flush=True)
    R=random.Random(2); B=every(list(dict.fromkeys([tuple(R.choice(L) for _ in range(R.choice((3,3,4)))) for _ in range(24000)]+[tuple(R.choice(L) for _ in range(R.randint(3,8))) for _ in range(6000)])),P); print('random words',len(B),round(time.time()-t0,1),flush=True)
    R=random.Random(4); kinds={}; way=defaultdict(dict)      # form -> {kind of the next letter: how to get it}
    for b in L: kinds.setdefault(tuple(f(A[a,b][0][0]) for a in L),[]).append(b)
    kn=list(kinds.values()); nk={b:i for i,v in enumerate(kn) for b in v}; Q={}
    for k,(x,_) in sorted([*A.items(),*B.items()],key=lambda q:len(q[0])):
        for i in range(len(k)-1):
            if x[i]: way[x[i][0][0]].setdefault(nk[k[i+1]],k[:i+1])
    for p,d in way.items():
        opts=list(d.items()); R.shuffle(opts)
        for kd,pre in opts[:6]:
            for c in R.sample(kn[kd],min(2,len(kn[kd]))):
                for m in [None]+[R.choice(v) for v in kn]: Q[pre+(c,)+((m,) if m else ())]=1
    Q=[q for q in Q if q not in A and q not in B]; R.shuffle(Q); D=every(Q[:80000],P); print('forms',len(way),'words on purpose',len(Q),'asked',len(D),round(time.time()-t0,1),flush=True)
    F=defaultdict(set)
    for d in (A,B,D):
        for k,(x,_) in d.items():
            for c,q in zip(k,x): F[c].add(f(q[:1]))
    fixed=[c for c in L if len(F[c])==1]; var=[c for c in L if len(F[c])>1]; print('one shape',len(fixed),'several',len(var),'shapes',sum(map(len,F.values())))
    nk={}; pk={}
    for b in L: nk.setdefault(tuple(f(A[a,b][0][0]) for a in L),[]).append(b)
    for a in L: pk.setdefault(tuple(f(A[a,b][0][1]) for b in L),[]).append(a)
    print('kinds as the next letter',len(nk),'as the one before',len(pk)); pickle.dump(dict(A=A,B=B,D=D,L=L,fixed=fixed,var=var,nk=list(nk.values()),pk=list(pk.values())),open(WORK+'texts.pkl','wb'),protocol=4)
if __name__=='__main__': main()
