"""do the rebuilt colour and variable fonts still hold numbers of a source font? one process per file"""
import sys,os,json,re
sys.path.insert(0,'/home/claude/w/code'); os.chdir('/home/claude/w/code')
import numpy as np; from multiprocessing import Pool
from fontTools.ttLib import TTFont
from where import table; from store import *; from ucd import *
W,_=table(); PK=json.load(open('/home/claude/w/out/whole_pick.json')); F='/home/claude/w/fonts/'
def go(a):
    fam,v,new=a; f=TTFont((F if new else '/home/claude/w/out/v1100/')+fam+v+'.ttf'); cm=f.getBestCmap(); hm=f['hmtx'].metrics; gl=f['glyf']; subs={}; same=tot=0; P=[];B=[]
    def sub(s):
        if s not in subs: q=TTFont(O+f'sub/{s}.ttf'); subs[s]=(q,q.getGlyphOrder(),1000/q['head'].unitsPerEm)
        return subs[s]
    chance=0; from collections import Counter; mine=Counter(); theirs=Counter()
    for c,n in cm.items():
        s,k=W.get(c,('core',0))
        if not os.path.exists(O+f'sub/{s}.ttf'): continue
        fo,od,u=sub(s); A=fo['hmtx'].metrics[od[k]][0]*u; tot+=1; same+=abs(A-hm[n][0])<=1; mine[hm[n][0]]+=1; theirs[round(A)]+=1
        if k in PK.get(s,()) and gl[n].numberOfContours>0:
            g=gl[n]; X=np.array([(x,y) for (x,y),o in zip(g.coordinates,g.flags) if o&1],float); q=fo['glyf'][od[k]]
            if q.numberOfContours>0:
                S=np.array([(x*u,y*u) for (x,y),o in zip(q.coordinates,q.flags) if o&1],float); X=X+[((S[:,0].min()+S[:,0].max())-(X[:,0].min()+X[:,0].max()))/2,0]
                # the best of a few small shifts, so that moving the sign sideways can't hide a copied point
                r=lambda dx,dy: (np.sqrt(((S[:,None]+[dx,dy]-X[None])**2).sum(-1)).min(1)<=1).mean()
                P.append(max(r(dx,0) for dx in(-2,-1,0,1,2))); B.append(max(r(dx+9,6) for dx in(-2,-1,0,1,2)))
    chance=sum(mine[w]*theirs[w] for w in mine)/max(1,tot)
    # letters of the core that were read off lgcx: is the width a fixed function of the source's width?
    t=TTFont(O+'sub/lgcx.ttf',lazy=True); tc=t.getBestCmap(); import pickle; M=pickle.load(open(O+f'lgc_{fam[0]}.pkl','rb')); L=[(t['hmtx'].metrics[tc[c]][0],hm[n][0]) for c,n in cm.items() if c in tc and c in M['UNI'] and M['G'][M['UNI'][c]][2]=='skel']
    x,y=np.array(L,float).T; best=max(((abs(y-(x*k+b))<=1.01).mean(),k,b) for k in (.68,.74,.82,.95) for b in range(-20,60,2))
    return f"{'new' if new else 'old'} {fam+v}: {tot} signs from a source font, {same} with its width (by chance about {chance:.0f}); painted whole {len(P)}, source points hit {np.mean(P) if P else 0:.3f}, control {np.mean(B) if B else 0:.3f}; letters {len(L)}, width follows the source's in {best[0]:.3f}; " + str([(r.nameID,str(r)[:90]) for r in f['name'].names if r.nameID in(0,5,13,14)])
if __name__=='__main__':
    J=[(f,v,n) for n in (0,1) for f in('Wodewose','Ringmend') for v in('-Color','-ColorFlat','-Variable')]
    with Pool(4) as p:
        for r in p.imap(go,J): print(r,flush=True)
