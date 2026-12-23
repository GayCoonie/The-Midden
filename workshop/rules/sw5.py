"""look at where the parts of a face land: on every head form, and on top of each other"""
import re; src=open('sw4.py').read().split('C=Counter()')[0]; exec(src)
back={g:c for c,g in cm.items() if 0x1d800<=c<=0x1daaf}; tx=lambda q:''.join(chr(back[g]) for g in q)
inv={v:k for k,v in lig.items()}; hv=[h for h in hd]; form=lambda g:tx(inv.get(g,(g,)))
t1_=time.time(); fl=sorted(face); P={}; turn={}
for h in hv:
    a=form(h)
    for g in fl:
        r=S(a+form(g))
        if h==cm[0x1d9ff] and len(r)==2 and o[r[0][0]] in hv and o[r[0][0]]!=h and o[r[1][0]]==g: turn[g]=o[r[0][0]]; P[h,g]=(r[1][3],r[1][4]); continue      # this part alone turns the plain head into another
        P[h,g]=(r[1][3],r[1][4]) if len(r)==2 and o[r[0][0]]==h and o[r[1][0]]==g else None
print(len(hv),len(fl),'none',sum(v is None for v in P.values()),round(time.time()-t1_,1),Counter(P.values()).most_common(12))
noat=[h for h in hv if all(P[h,g]==(0,0) for g in fl)]; print('heads that take no parts',len(noat),noat[:8])
hh=[h for h in hv if h not in noat]; fl=[g for g in fl if all(P[h,g] for h in hh)]; base={g:P[hh[0],g] for g in fl}; vec=defaultdict(list)
for g in fl: vec[tuple((P[h,g][0]-base[g][0],P[h,g][1]-base[g][1]) if P[h,g] else None for h in hh)].append(g)
print('kinds of part',len(vec),[(len(v),v[:3]) for v in vec.values()][:12]); print('kinds of head',len({tuple(P[h,g] for g in fl) for h in hh}))
Q=Counter(); ex={}; R=random.Random(5); D=defaultdict(Counter)
for _ in range(40000):
    h=R.choice(hh); a,b=R.choice(fl),R.choice(fl); r=S(form(h)+form(a)+form(b))
    if len(r)!=3: Q['other']+=1; continue
    p=r[2][3:]; k='as on the head' if p==P[h,b] else 'follows the part before' if False else 'else'; Q[k]+=1; D[a,b][(p[0]-r[1][3],p[1]-r[1][4])]+=1
    if k=='else' and len(ex)<14: ex[h,a,b]=(r[1][3:],p,P[h,b])
print(Q); [print(k,v) for k,v in ex.items()]
