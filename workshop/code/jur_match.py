"""jur_match.py - decides which GlyphWiki drawing is which Jurchen code point, by comparing shapes with the scholarly scans (used for identity only)."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,re,sys
import numpy as np,cv2
from fontTools.ttLib import TTCollection,TTFont
import freetype
import kage; from store import bbox; from ucd import *
O='/home/claude/w/out/'
xs=in_block('Jurchen'); print(len(xs),hex(xs[0]),hex(xs[-1])); D=kage.Dic()
names=[n for n in D.d if re.match(r'fitzgerald_jur\d+',n) or n.startswith('neue_jurchen')]; print('candidates',len(names))
G=64
def norm(a,bl=1.9):
    ys,xs_=np.nonzero(a>.25)
    if len(xs_)==0: return None
    a=a[ys.min():ys.max()+1,xs_.min():xs_.max()+1]; h,w=a.shape; s=(G-8)/max(h,w); r=cv2.resize(a.astype(np.float32),(max(2,int(w*s)),max(2,int(h*s))),interpolation=cv2.INTER_AREA); o=np.zeros((G,G),np.float32); y=(G-r.shape[0])//2; x=(G-r.shape[1])//2; o[y:y+r.shape[0],x:x+r.shape[1]]=r; return o
def vec(o,bl): 
    o=cv2.GaussianBlur(o,(0,0),bl); o=o-o.mean(); return o/(np.linalg.norm(o)+1e-9)
def drawgw(n):
    ss=kage.to_strokes(D.get(n)) 
    if not ss: return None
    im=np.zeros((256,256),np.uint8)
    for q in ss:
        P=np.array([[(x+40)/1080*256*16,(256-(y+170)/1080*256)*16] for x,y,_ in q.p],np.int32)
        if q.kind==1: cv2.circle(im,tuple(int(v) for v in P[0]),40,255,-1,cv2.LINE_AA,4)
        else: cv2.polylines(im,[P],False,255,9,cv2.LINE_AA,4)
    return im/255.
gw={}
for n in names:
    im=drawgw(n)
    if im is None: continue
    o=norm(im)
    if o is not None: gw[n]=o
path='/home/claude/w/src/jurchen/dist/Jurchen.ttc'; tc=TTCollection(path); print(len(tc.fonts),[str(f['name'].getDebugName(4)) for f in tc.fonts])
ref={}
for i,f in enumerate(tc.fonts):
    cm=f.getBestCmap(); F=freetype.Face(path,i); F.set_pixel_sizes(0,200); k=0
    for c in xs:
        if c not in cm: continue
        F.load_glyph(F.get_char_index(c),freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=F.glyph.bitmap
        if not b.rows: continue
        a=np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]/255.; o=norm(a)
        if o is not None: ref.setdefault(c,[]).append((i,o)); k+=1
    print(i,'covers',k)
N=list(gw); 
best={}
S=None
for bl in (1.6,3.0):
    A=np.stack([vec(gw[n],bl).ravel() for n in N]); 
    M=np.zeros((len(xs),len(N)),np.float32)
    for j,c in enumerate(xs):
        for i,o in ref.get(c,[]): M[j]=np.maximum(M[j],A@vec(o,bl).ravel())
    S=M if S is None else S+M
S/=2
np.save(O+'jur_S.npy',S); json.dump(N,open(O+'jur_names.json','w'))
top=np.sort(S,1)[:,::-1]; print('top1',np.percentile(top[:,0],[1,5,10,25,50,75,90]).round(2),'gap',np.percentile(top[:,0]-top[:,1],[5,10,25,50,75]).round(3))
