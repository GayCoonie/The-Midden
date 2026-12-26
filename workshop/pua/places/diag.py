"""diag.py KEY ... - the clusters that are far off (clus.json), glyph by glyph: what the plain font does and what the finished font does. The glyphs of the finished font are known by their ink (F_STORE.oub), so both rows have the names of the plain font. Places times .87"""
import sys,os,json,pickle,collections; A=sys.argv[1:]; sys.argv=['x']; os.environ.setdefault('FHDIR','/home/claude/par/fonts25/'); sys.path[:0]=['/home/claude/par/blind/r4','/home/claude/par/blind','/home/claude/par/fam','/home/claude/w/code','/home/claude/par/draw']
import numpy as np, uharfbuzz as hb, notes4 as N4, setpar as S, pair4 as P4; from fontTools.ttLib import TTFont; from skb import read_oub
from tame import tame
O='/home/claude/par/out/'; _f={}; _s={}
def shaper(p):
    if p not in _f:
        T=TTFont(p,lazy=True); _f[p]=(hb.Font(hb.Face(hb.Blob.from_file_path(p))),T,T.getGlyphOrder(),T['head'].unitsPerEm)
    return _f[p]
def shape(p,t):
    f,T,G,u=shaper(p); b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f,b); x=y=0; r=[]
    for i,q in zip(b.glyph_infos,b.glyph_positions): r.append((G[i.codepoint],x+q.x_offset,y+q.y_offset,q.x_advance)); x+=q.x_advance; y+=q.y_advance
    return r,x
def big(x,y,ends):
    a=0; best=None
    for b in ends:
        b=int(b)
        if best is None or b+1-a>best[1]-best[0]: best=(a,b+1)
        a=b+1
    return best
def inks(st):
    """glyphs of a store by the number of points of their largest outline"""
    if st not in _s:
        q=O+f'F_{st}.v2400.oub'; q=q if os.path.exists(q) else O+f'F_{st}.oub'; names=TTFont(O+f'sub/{st}.ttf',lazy=True).getGlyphOrder(); D=collections.defaultdict(list)
        for k,g in read_oub(q):
            if not len(g.x): continue
            x,y=np.array(g.x,float),np.array(g.y,float); a,b=big(x,y,g.ends); D[b-a,len(g.ends)].append((names[k],x[a:b],y[a:b]))
        _s[st]=D
    return _s[st]
_o={}
def name(p,g,st):
    """which glyph of the plain font is this one? -> (name, how far it was moved)"""
    if (p,g) in _o: return _o[p,g]
    old='/home/claude/par/fonts/'+os.path.basename(p); T=shaper(old)[1]
    if g not in T.getReverseGlyphMap(): return (g,0,0)      # new since then
    q=T['glyf'][g]; r=(g,0,0)
    if q.isComposite(): r=('+'.join(c.glyphName for c in q.components),0,0)
    elif q.numberOfContours>0:
        c=np.array(q.coordinates,float); a,b=big(c[:,0],c[:,1],q.endPtsOfContours)
        for n,x,y in inks(st).get((b-a,q.numberOfContours),()):
            dx,dy=np.median(c[a:b,0]-x),np.median(c[a:b,1]-y)
            if np.mean((abs(c[a:b,0]-x-dx)<=1.6)&(abs(c[a:b,1]-y-dy)<=1.6))>=.85: r=(n,round(dx),round(dy)); break
    _o[p,g]=r; return r
def both(k,t):
    q=N4.put(k,0); ff=S.pick(q,'F')[0]; rf=P4.printed(N4.G[k]['text'][:4000],S.pick(q,'R')[0]); st=os.path.basename(rf)[:-4]; u=1000/shaper(rf)[3]*1.
    a,wa=shape(rf,t); b,wb=shape(ff,t); return [(n,round(x*u),round(y*u)) for n,x,y,_ in a],round(wa*u),[(name(ff,g,st)[0],x+name(ff,g,st)[1],y+name(ff,g,st)[2]) for g,x,y,_ in b],wb,b
if __name__=='__main__':
    J=json.load(open('/home/claude/par/blind/r4/clus.json')); m=int(os.environ.get('N','9'))
    for k in A:
        if ':' in k: k,h=k.split(':'); L=[''.join(chr(int(x,16)) for x in h.split('+'))]
        else: L=[v[0] for v in J[k] if v[1]>max(1.9,1.5*v[2])][:m]
        for t in L:
            a,wa,b,wb,_=both(k,t); print(k[-4:],'+'.join('%X'%ord(c) for c in t)); print('    plain',wa,' '.join('%s@%d,%d'%v for v in a)); print('    hand ',wb,' '.join('%s@%d,%d'%v for v in b))
