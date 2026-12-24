"""rest.py - Duployan, step 3: the rest of a word as the letter before it sees it.
A round vowel turns so that it leaves the way the next letter comes in. When vowels follow each other, that goes on through all of them up to the next firm stroke. So what a letter needs to know about everything behind it is one of a small number of states.
Two rests of a word are the same state when a set of test letters in front of them takes the same forms before both. The program starts with single letters and puts every letter that can turn in front of every state. After that the list is closed"""
from look import *
if __name__=='__main__':
    t0=time.time(); Z=pickle.load(open(WORK+'texts.pkl','rb')); L=''.join(map(chr,Z['L'])); var=''.join(map(chr,Z['var'])); nk=[''.join(map(chr,v)) for v in Z['nk']]; pk=[''.join(map(chr,v)) for v in Z['pk']]
    # test letters: one of each kind that turns, alone and behind some firm strokes
    kinds={}; [kinds.setdefault((next(i for i,v in enumerate(nk) if c in v),next(i for i,v in enumerate(pk) if c in v)),[]).append(c) for c in var]; rep=[v[0] for v in kinds.values()]; print('kinds of letters that turn',len(rep),[len(v) for v in kinds.values()])
    firm=[v[0] for v in pk if v[0] not in var][:20:4]; tests=[a for a in rep]+[f+a for f in firm for a in rep[::3]]; print('tests',len(tests))
    ex,en=pickle.load(open(WORK+'pen.pkl','rb')); like=lambda q: tuple((same[z],ex.get(z),en.get(z)) if isinstance(z,str) else z for z in q)      # two glyphs with the same shape and pen are the same thing
    P=Pool(JOBS); states=[]; sig={}; g={}
    def state(ss,tests):
        """the numbers of the states of these rests"""
        n=many([a+s for s in ss for a in tests],P); out=[]
        for s in ss:
            k=tuple(like(answers()[a+s][len(a)-1]) for a in tests)
            if k not in sig: sig[k]=len(states); states.append(s)
            out.append(sig[k])
        return out,n
    def few(ss,tests):
        """the shortest list of tests, picked one after the other, that tells all these states apart"""
        left=list(tests); got=[]; part=[()]*len(ss)
        while len(set(part))<len(ss):
            b=max(left,key=lambda a:len({(p,like(answers()[a+s][len(a)-1])) for p,s in zip(part,ss)})); got.append(b); left.remove(b); part=[(p,like(answers()[b+s][len(b)-1])) for p,s in zip(part,ss)]
        return got
    q,n=state(['',*L],tests); one=dict(zip(['',*L],q)); print('states of single letters',len(states),'texts',n,round(time.time()-t0,1),flush=True); done=len(states)
    T=[(c,i) for c in var for i in range(1,done)]; q,n=state([c+states[i] for c,i in T],tests); g.update(zip(T,q)); print('states',len(states),'texts',n,round(time.time()-t0,1),flush=True); keep()
    types=defaultdict(list); [types[tuple(g[c,i] for i in range(1,done))].append(c) for c in var]; print('types',len(types),[' '.join('%X'%ord(c) for c in v) for v in types.values()])
    test=few(states,tests); print('tests that matter',len(test),[' '.join('%X'%ord(c) for c in a) for a in test],round(time.time()-t0,1)); test+=[a for a in tests if a not in test][::6]; sig={tuple(like(answers()[a+s][len(a)-1]) for a in test):i for i,s in enumerate(states)}
    # one more letter in front of the states of pairs. Going on like that brings ever new states that hardly any word needs, so from here on each gets the nearest one of the list
    now=range(done,len(states)); T=[(v[0],i) for v in types.values() for i in now]; n=many([a+c+states[i] for c,i in T for a in test],P); by=dict(sig); far=Counter()
    for c,i in T:
        k=tuple(like(answers()[a+c+states[i]][len(a)-1]) for a in test)
        if k not in by: q,d=min(((q,sum(x!=y for x,y in zip(k,q))) for q in sig),key=lambda z:(z[1],sig[z[0]])); by[k]=sig[q]; far[d]+=1
        g[c,i]=by[k]
    g.update({(c,i):g[v[0],i] for v in types.values() for c in v for i in now}); keep(); print('texts',n,'rests that got the nearest state, by the number of test letters that see a difference',sorted(far.items()),round(time.time()-t0,1),flush=True)
    pickle.dump(dict(states=states,one=one,g=g,tests=test,rep=rep,kinds=kinds,types=list(types.values())),open(WORK+'rest.pkl','wb')); print('end',round(time.time()-t0,1))
