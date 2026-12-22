"""eastcheck.py - the two groups that unicheck.py leaves out, each against an independent drawing: Hangul syllables against Unifont's bitmaps, Tangut and its components against Noto Serif Tangut
(my Tangut comes from GlyphWiki). Same measure as unicheck.py. Writes out/eastcheck.json, worst first."""
import sys,json,numpy as np,cv2,freetype
from multiprocessing import Pool
from fontTools.ttLib import TTFont
from ucd import *; from store import *; from skb import *; from where import table; from unicheck import bits,box,path,dist
N='/home/claude/w/src/noto/fonts/NotoSerifTangut/unhinted/ttf/NotoSerifTangut-Regular.ttf'
def init():
    global W,f,cm; W,_=table(); f=freetype.Face(N); f.set_pixel_sizes(0,150); t=TTFont(N,lazy=True); go={n:i for i,n in enumerate(t.getGlyphOrder())}; cm={c:go[n] for c,n in t.getBestCmap().items()}
def one(c):
    s,k=W[c]; m=path(unpack(skb(s)[k])[1])
    if c>=0x17000:
        if c not in cm: return (c,None)
        f.load_glyph(cm[c],freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=f.glyph.bitmap; u=(np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]>110).astype(np.uint8)
    else: u=cv2.resize(bits(c),None,fx=8,fy=8,interpolation=cv2.INTER_NEAREST)
    A,B=box(m,64),box(u,64)
    if A is None or B is None: return (c,None)
    x,p=dist(A,B); return (c,round(x,2),round(p,1),s)
if __name__=='__main__':
    L=[c for c in GRAPHIC if 0xac00<=c<=0xd7a3 or block(c).startswith('Tangut')]
    with Pool(1,init) as p: R=p.map(one,L,chunksize=200)
    no=[r[0] for r in R if r[1] is None]; R=[r for r in R if r[1] is not None]
    for n,F in (('Hangul',lambda c:c<0x17000),('Tangut',lambda c:c>=0x17000)):
        q=np.array([r[1]+.35*r[2] for r in R if F(r[0])]); print(n,'compared',len(q),'percentiles 50 90 99 100',np.percentile(q,[50,90,99,100]).round(2))
    R.sort(key=lambda r:-(r[1]+.35*r[2])); json.dump(R,open(O+'eastcheck.json','w')); print('no other drawing',len(no),[hex(c) for c in no[:12]])
