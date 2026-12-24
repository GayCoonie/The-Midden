"""askruns.py - Duployan, step 6: runs of three turning vowels, asked for in full, at the start of a word and behind two firm strokes, with six kinds of rest. Then 150,000 random words with many turning letters"""
from known import *
if __name__=='__main__':
    t0=time.time(); firm_like=set(range(0x1bc02,0x1bc19))|{0x1bc4f}|set(range(0x1bc70,0x1bc7d)); V=[v[0] for v in GROUP if ord(v[0]) not in firm_like]; print(len(V),' '.join('%X'%ord(c) for c in V)); P=Pool(JOBS); ends=['','\U0001BC03','\U0001BC02','\U0001BC1A','\U0001BC06','\U0001BC49']; J=[l+a+b+c+e for l in ('','\U0001BC4A','\U0001BC1D') for a in V for b in V for c in V for e in ends]; random.Random(1).shuffle(J); print(len(J),flush=True)
    for k in range(0,len(J),20000): many(J[k:k+20000],P); print(k,round(time.time()-t0,1),flush=True)
    keep(); R=random.Random(77); L=[chr(c) for c in Z['L']]; v=sorted(var-{chr(c) for c in range(0x1bc70,0x1bc78)}); firm=[c for c in L if c not in var and not 0x1bc80<=ord(c)<0x1bca0]; hold={s for s,_ in split()[0]}; T=set()
    while len(T)<150000:
        s=''.join(R.choice(v) if R.random()<.62 else R.choice(firm) for _ in range(R.choice((3,4,4,5,5,6))))
        if s not in hold: T.add(s)
    T=sorted(T); [many(T[i:i+30000],P) for i in range(0,len(T),30000)]; keep(); print('end',round(time.time()-t0,1))
