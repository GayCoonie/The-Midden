"""pen.py - Duployan, step 2: where the pen comes in and where it leaves. The distance from one glyph to the next in the texts of the source is the exit of the first less the entry of the second; this finds one entry and one exit for every glyph that explain the distances. Glyphs with the same shape, entry and exit are one form"""
from look import *
def pairs(*ds):
    O=defaultdict(Counter)
    for d in ds:
        for k,(x,w) in d.items():
            for p,g in zip(x,x[1:]):
                if p and g: O[p[0][0],g[0][0]][g[0][1]-p[0][1],g[0][2]-p[0][2]]+=1
    return O
def anchors(O,turns=60):
    """exits and entries: medians in turn, from the best known glyphs outwards"""
    E=[(p,g,*c.most_common(1)[0][0],c.most_common(1)[0][1]) for (p,g),c in O.items()]; out=defaultdict(list); inn=defaultdict(list)
    for p,g,x,y,n in E: out[p].append((g,x,y,min(n,4))); inn[g].append((p,x,y,min(n,4)))
    def mid(v):      # the place most of them agree on
        c=Counter()
        for x,y,n in v: c[x,y]+=n
        return c.most_common(1)[0][0]
    ex={}; en={}
    for seed in sorted(out,key=lambda p:-len(out[p])):
        if seed in ex: continue
        ex[seed]=(0,0); todo=[('x',seed)]; seen=set()
        while todo:
            k,a=todo.pop(0)
            for b,x,y,n in (out if k=='x' else inn)[a]:
                if k=='x' and b not in en: en[b]=(ex[a][0]-x,ex[a][1]-y); todo.append(('n',b))
                if k=='n' and b not in ex: ex[b]=(en[a][0]+x,en[a][1]+y); todo.append(('x',b))
    for t in range(turns):
        ch=0
        for g,v in inn.items():
            q=mid([(ex[p][0]-x,ex[p][1]-y,n) for p,x,y,n in v]); ch+=q!=en[g]; en[g]=q
        for p,v in out.items():
            q=mid([(en[g][0]+x,en[g][1]+y,n) for g,x,y,n in v]); ch+=q!=ex[p]; ex[p]=q
        if not ch: break
    return ex,en,t
if __name__=='__main__':
    t0=time.time(); Z=pickle.load(open(WORK+'texts.pkl','rb')); O=pairs(Z['A'],Z['B'],Z['D']); ex,en,t=anchors(O); n=ok=0; bad=defaultdict(Counter)
    for (p,g),c in O.items():
        for (x,y),m in c.items():
            d=(ex[p][0]-en[g][0]-x,ex[p][1]-en[g][1]-y); f=abs(d[0])<=6 and abs(d[1])<=6; n+=m; ok+=m*f
            if not f: bad[p.split('.')[0],g.split('.')[0]][d]+=m
    print('pairs',len(O),'turns',t,'distances explained %.4f'%(ok/n),round(time.time()-t0,1)); w=Counter({k:sum(c.values()) for k,c in bad.items()}); a=Counter(); b=Counter(); [(a.update({k[0]:v}),b.update({k[1]:v})) for k,v in w.items()]; print(a.most_common(14)); print(b.most_common(14))
    pickle.dump((ex,en),open(WORK+'pen.pkl','wb'))
