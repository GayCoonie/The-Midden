"""seedtry.py GRID.json SOURCE:SCRIPT - in which early feature does a form belong? The shaper looks for the first letter of a stack by asking the features blwf, pstf and pref what they would do, so the same rule has another effect in another feature. Each group of forms is tried in each; only what comes out is compared"""
import sys,json; from place import *
def rate(s,T):
    s.layers=[]; Z=s.build(); return sum(Z.v(t)==s.S.v(t) for t in T)/len(T)
def go(name,T,say=print):
    s=load(name.split(':')[0],name.split(':')[1]); keep=s.layers; R=random.Random(3); T=R.sample(T,min(3000,len(T))); best=rate(s,T); say(name,'seeds alone %.4f'%best,[(f,k,len(m)) for f,k,m in s.seeds])
    sd=list(s.seeds)
    for f0 in('blwf','pstf','pref','half','rkrf','akhn'):
        for i,(f,k,m) in enumerate(sd):
            if f!=f0 or k!='l' or len(m)>40: continue
            items=list(m.items())
            for x,y in items:
                for g in('blwf','pstf','pref'):
                    if g==f: continue
                    q=[(F,K,{a:b for a,b in M.items() if a!=x} if j==i else M) for j,(F,K,M) in enumerate(sd)]; q=[z for z in q if z[2]]
                    at=next((j for j,z in enumerate(q) if z[0]==g and z[1]=='l'),None); q=[(F,K,{**M,x:y} if j==at else M) for j,(F,K,M) in enumerate(q)] if at is not None else q+[(g,'l',{x:y})]
                    s.seeds=q; r=rate(s,T)
                    if r>best+.0005: say('  ',x,'->',y,f,'to',g,'%.4f'%r)
    s.seeds=sd
if __name__=='__main__':
    G=json.load(open(sys.argv[1]))
    for a in sys.argv[2:]: go(a,G[a.split(':')[1]],lambda *z: print(*z,flush=True))
