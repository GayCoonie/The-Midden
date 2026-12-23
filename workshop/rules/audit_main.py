"""audit_main.py STYLE VOLUME - do the finished Regular, Old and Signs files still hold numbers of a source font? Looks at widths, at the points of signs that were painted whole, at table names, glyph names and the name table"""
import sys,os,json,pickle
from collections import Counter
sys.path.insert(0,'/home/claude/w/code'); os.chdir('/home/claude/w/code')
import numpy as np
from fontTools.ttLib import TTFont
O='/home/claude/w/out/'; F='/home/claude/w/fonts/'; FAM={'W':'Wodewose','R':'Ringmend'}; VN={1:'',2:'Old',6:'Signs'}
def points(gl,n,u=1.0):
    c,e,f=gl[n].getCoordinates(gl); return np.array([(x*u,y*u) for (x,y),o in zip(c,f) if o&1],float).reshape(-1,2)
def go(st,v):
    PK=json.load(open(O+'whole_pick.json')); f=TTFont(F+f'{FAM[st]}{VN[v]}-Regular.ttf'); old=TTFont(f'/home/claude/w/src/v1100/{FAM[st]}{VN[v]}-Regular.ttf'); hm=f['hmtx'].metrics; gl=f['glyf']; names=pickle.load(open(O+f'own_names_{st}{v}.pkl','rb')); real=pickle.load(open(O+f'asm_{st}{v}.pkl','rb')); order=real['order']; go_=f.getGlyphOrder(); at={n:go_[i] for i,n in enumerate(order)}
    tot=same=0; mine=Counter(); theirs=Counter(); P=[]; B=[]; ex=Counter(); srcs=0
    for s,(nm,dx,scs) in names.items():
        if not os.path.exists(O+f'sub/{s}.ttf'): continue
        srcs+=1; q=TTFont(O+f'sub/{s}.ttf',lazy=True); od=q.getGlyphOrder(); u=1000/q['head'].unitsPerEm; W=q['hmtx'].metrics; pk=set(PK.get(s,()))
        for g,n in nm.items():
            if g not in W or n not in at: continue
            a=W[g][0]*u; b=hm[at[n]][0]
            if a==0 or b==0: continue
            tot+=1; mine[b]+=1; theirs[round(a)]+=1
            if abs(a-b)<=.5: same+=1; ex[s]+=1
            if pk and q.getGlyphID(g) in pk and gl[at[n]].numberOfContours>0:
                X=points(gl,at[n]); S=points(q['glyf'],g,u)
                if len(X) and len(S):
                    X=X+[((S[:,0].min()+S[:,0].max())-(X[:,0].min()+X[:,0].max()))/2,0]; r=lambda dx,dy: (np.sqrt(((S[:,None]+[dx,dy]-X[None])**2).sum(-1)).min(1)<=1).mean()
                    P.append(max(r(d,0) for d in(-2,-1,0,1,2))); B.append(max(r(d+9,6) for d in(-2,-1,0,1,2)))
    chance=sum(mine[w]*theirs[w] for w in mine)/max(1,tot)
    # the same widths as in the 1.100 file, where they were the sources' own
    cm,co=f.getBestCmap(),old.getBestCmap(); ho=old['hmtx'].metrics; keep=sum(hm[cm[c]][0]==ho[co[c]][0] for c in cm if c in co)
    print(f"{FAM[st]}{VN[v]}: {srcs} sources, {tot} glyphs with a width, {same} as in the source (by chance about {chance:.0f}); most in {ex.most_common(6)}; painted whole {len(P)}, source points hit {np.mean(P) if P else 0:.3f}, control {np.mean(B) if B else 0:.3f}; characters {len(cm)} (1.100: {len(co)}, missing {len(set(co)-set(cm))}), {keep} keep their 1.100 width")
    print('  tables',f.keys(),'post',f['post'].formatType,[(r.nameID,str(r)[:150]) for r in f['name'].names if r.nameID in(0,5,7,8,9,11,13,14)])
    for t in('GSUB','GPOS'):
        if t in f: T=f[t].table; print('  ',t,'scripts',len(T.ScriptList.ScriptRecord),'features',len(T.FeatureList.FeatureRecord),'lookups',len(T.LookupList.Lookup),Counter(l.LookupType for l in T.LookupList.Lookup))
if __name__=='__main__': go(sys.argv[1],int(sys.argv[2]))
