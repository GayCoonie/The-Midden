exec(open('/home/claude/w/rules/ar5.py').read())
hv=n['hmtx'].metrics
CL={g:3 if g in marks else 1 for g in o[1:]}; L.finish(CL); N=Shaper(data(n)); W=[w for w in words() if all(ord(c) in A or c in Z+'\u200c' for c in w) and any(ord(c) in LE for c in w)]; C=Counter(); R=random.Random(1); ex=[]
def pos(X,s):
    x=0; r=[]
    for g,k,a,dx,dy in X(s):
        if g!=zid: r.append((o[g],x+dx,dy))
        x+=a
    return r
for w in W:
    a,b=pos(S,w),pos(N,w); C['words']+=1; g=[x[0] for x in a]==[x[0] for x in b]; C['same glyphs']+=g
    if g: far=max([abs(p[1]-q[1]-(a[-1][1]-b[-1][1]))+abs(p[2]-q[2]) for p,q in zip(a,b)]); C['within 3']+=far<=3; C['within 15']+=far<=15; C['within 60']+=far<=60; (far>60 and len(ex)<8) and ex.append((w,far,a,b))
print(dict(C)); [print(e) for e in ex]; print(round(time.time()-t0,1))
