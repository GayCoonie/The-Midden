"""nearest.py - Duployan, step 5: closes the list of states: a run of three or more turning vowels gets the state that comes nearest among those of shorter runs. Such runs hardly ever come up in words"""
from look import *
if __name__=='__main__':
    memo=answers(); Z=pickle.load(open(WORK+'texts.pkl','rb')); ex,en=pickle.load(open(WORK+'pen.pkl','rb')); L=''.join(map(chr,Z['L'])); var=''.join(map(chr,Z['var']))
    like=lambda q: tuple((same[z],ex.get(z),en.get(z)) if isinstance(z,str) else z for z in q)
    nk=[''.join(map(chr,v)) for v in Z['nk']]; pk=[''.join(map(chr,v)) for v in Z['pk']]; ks={}; [ks.setdefault((next(i for i,v in enumerate(nk) if c in v),next(i for i,v in enumerate(pk) if c in v)),[]).append(c) for c in var]; rep=[v[0] for v in ks.values()]; firm=[v[0] for v in pk if v[0] not in var][:20:4]; tests=[a for a in rep]+[f+a for f in firm for a in rep[::3]]
    sg=lambda s,ts: tuple(like(memo[a+s][len(a)-1]) for a in ts); states=[]; sig={}; one={}; g={}
    def st(s):
        k=sg(s,tests)
        if k not in sig: sig[k]=len(states); states.append(s)
        return sig[k]
    for s in ['',*L]: one[s]=st(s)
    n1=len(states)
    for c in var:
        for i in range(1,n1): g[c,i]=st(c+states[i])
    out=pickle.load(open(WORK+'askkinds.pkl','rb')); lefts=[chr(v[0]) for v in Z['pk'] if chr(v[0]) in var]; P=Pool(JOBS)      # letters that take the same forms, and the test letters that askkinds.py put before everything
    need=[a+s for a in lefts for s in [*states,*[v[0]+states[i] for v in out for i in range(1,len(states))]]]; print('texts to ask',many(need,P)); keep()
    table=[sg(s,lefts) for s in states]; print('states',n1,len(states),'told apart by these letters',len(set(table))); how=Counter()
    for v in out:
        for i in range(n1,len(states)):
            k=sg(v[0]+states[i],lefts); ag=[sum(a==b for a,b in zip(k,q))+.01*(states[j][:1] in v)-.00001*j for j,q in enumerate(table)]; j=max(range(len(ag)),key=ag.__getitem__); how[len(lefts)-round(ag[j])]+=1
            for c in v: g[c,i]=j
    types=defaultdict(list); [types[tuple(g[c,i] for i in range(1,len(states)))].append(c) for c in var]; types=list(types.values())
    print('tests that disagree with the nearest state',sorted(how.items()),'types',len(types)); pickle.dump(dict(states=states,one=one,g=g,types=types,rep=rep,tests=tests),open(WORK+'rest.pkl','wb'))
