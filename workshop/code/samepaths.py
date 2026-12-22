"""samepaths.py OTHER_WORKSPACE - do two workspaces hold the same pen paths? For every graphic character it finds the path in each and compares the strokes, point by point.
Glyph numbers and the brush's dice may differ, because they depend on the order in which the source fonts were cut. Glyphs without a character of their own (conjuncts and other forms) are compared by name."""
import sys,json,subprocess,pickle,os,numpy as np
from collections import Counter,defaultdict
from ucd import *; from outl import read_skb; from where import table,GID; from store import unpack
O='/home/claude/w/out/'
def far(a,b):
    """largest distance between two paths that have the same points, or None when they are built differently"""
    x,y=unpack(a),unpack(b)
    if len(x[1])!=len(y[1]) or any((p.kind,p.fl,len(p.p))!=(q.kind,q.fl,len(q.p)) for p,q in zip(x[1],y[1])): return None
    return max((float(np.abs(np.asarray(p.p,float)-np.asarray(q.p,float)).max()) for p,q in zip(x[1],y[1])),default=0.0)
if __name__=='__main__':
    other=sys.argv[1].rstrip('/')
    A=pickle.load(open(other+'/where.pkl','rb')); B,_=table(); C={}
    def rec(root,s,k):
        if (root,s) not in C: C[root,s]=read_skb(f'{root}/out/sk_{s}.skb')
        return C[root,s].get(k)
    n=Counter(); diff=defaultdict(list)
    for c in GRAPHIC:
        a,b=A.get(c),B.get(c)
        if a is None or b is None: n['none in both' if a==b else 'only in one']+=1; (a==b) or diff['only in one'].append(c); continue
        if a[0]!=b[0]: n['other source']+=1; diff['other source '+a[0]+'/'+b[0]].append(c); continue
        if a[0] in('core','proc'): n[a[0]]+=1; continue
        x,y=rec(other,*a),rec('/home/claude/w',*b)
        if x[18:]==y[18:]: n['same']+=1; continue
        d=far(x,y); k='same strokes, moved by less than 0.5' if d is not None and d<.5 else 'different'; n[k]+=1; diff[k+' '+b[0]].append(c)
    print('characters',dict(n)); print({k:(len(v),['%X'%c for c in v[:6]]) for k,v in diff.items()})
    from fontTools.ttLib import TTFont
    m=Counter(); odd=defaultdict(list)
    for s in GID:
        p,q=f'{other}/out/sub/{s}.ttf',f'{O}sub/{s}.ttf'
        if not(os.path.exists(p) and os.path.exists(q)) or s in('lgcx',): continue
        ga={g:i for i,g in enumerate(TTFont(p,lazy=True).getGlyphOrder())}; gb={g:i for i,g in enumerate(TTFont(q,lazy=True).getGlyphOrder())}
        for g in ga.keys()&gb.keys():
            x,y=rec(other,s,ga[g]),rec('/home/claude/w',s,gb[g])
            if x is None and y is None: continue
            k='same' if x is not None and y is not None and x[18:]==y[18:] else 'different'; m[k]+=1; (k=='same') or odd[s].append(g)
        for g in ga.keys()^gb.keys(): m['glyph only in one']+=1; odd[s+' only '+('there' if g in ga else 'here')].append(g)
    print('glyphs by name',dict(m)); print({k:(len(v),v[:5]) for k,v in odd.items()})
    import hashlib
    for f in ('W_lgc.pkl','R_lgc.pkl'):
        a,b=(pickle.load(open(r+'/out/'+f,'rb')) for r in (other,'/home/claude/w')); print(f,'hand-drawn glyphs',len(b),'different',sum(k not in a or any(not np.array_equal(np.asarray(u),np.asarray(v)) for u,v in zip(a[k],b[k])) for k in b))
