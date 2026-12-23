from du3 import *
A=pickle.load(open('/tmp/du.pkl','rb')); B=pickle.load(open('/tmp/du3.pkl','rb')); f=lambda q:tuple(g for g,_,_ in q)
first={a:tuple(f(A[a,b][0][0]) for b in L) for a in L}; second={b:tuple(f(A[a,b][0][1]) for a in L) for b in L}
P={}; N={}   # letters that act the same before / after every other letter
for a in L: P.setdefault(tuple(second[b][L.index(a)] for b in L),[]).append(a); N.setdefault(tuple(first[x][L.index(a)] for x in L),[]).append(a)
print('kinds of letter before',len(P),sorted(map(len,P.values())),'kinds after',len(N),sorted(map(len,N.values())))
pc={a:i for i,v in enumerate(P.values()) for a in v}; nc={a:i for i,v in enumerate(N.values()) for a in v}; tab=defaultdict(Counter); tot=bad=0
for k,(x,_) in B.items():
    for i,c in enumerate(k):
        key=(c,pc[k[i-1]] if i else None,nc[k[i+1]] if i<len(k)-1 else None); tab[key][f(x[i])]+=1
amb=[(k,v) for k,v in tab.items() if len(v)>1]; print('settled by letter and kinds of neighbours: %d of %d'%(sum(v.most_common(1)[0][1] for v in tab.values()),sum(sum(v.values()) for v in tab.values())),'cases',len(tab),'unsettled',len(amb)); [print('%X'%k[0],k[1:],dict(v)) for k,v in amb[:14]]
for nm,key in (('previous form, next kind',lambda k,x,i:(k[i],f(x[i-1]) if i else None,nc[k[i+1]] if i<len(k)-1 else None)),('previous form, next two kinds',lambda k,x,i:(k[i],f(x[i-1]) if i else None,nc[k[i+1]] if i<len(k)-1 else None,nc[k[i+2]] if i<len(k)-2 else None)),('two previous forms, next kind',lambda k,x,i:(k[i],f(x[i-1]) if i else None,f(x[i-2]) if i>1 else None,nc[k[i+1]] if i<len(k)-1 else None))):
    tab=defaultdict(Counter)
    for k,(x,_) in list(B.items())+[(k,v) for k,v in A.items()]:
        for i in range(len(k)): tab[key(k,x,i)][f(x[i])]+=1
    multi={k:v for k,v in tab.items() if sum(v.values())>1}
    print(nm,'settled %d of %d where it can be judged'%(sum(v.most_common(1)[0][1] for v in multi.values()),sum(sum(v.values()) for v in multi.values())),'cases',len(tab)); ex=[(k,v) for k,v in multi.items() if len(v)>1][:6]; [print('   ','%X'%k[0],k[1:],dict(v)) for k,v in ex]
print('distinct first glyphs',len({f(x[i])[0] for k,(x,_) in B.items() for i in range(len(k))}))
