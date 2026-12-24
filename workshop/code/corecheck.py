"""corecheck.py - the hand-drawn core (Latin, Greek, Cyrillic and what is built from them) in the finished fonts against Unifont's bitmaps. Prints the odd ones out and draws them side by side."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,json,freetype,numpy as np,cv2
from fontTools.ttLib import TTFont
from unicheck import *; from ucd import *; from where import table
WT,_=table(); L=[c for c in GRAPHIC if WT.get(c,('',))[0]=='core']; R=[]; F={}
for fam in ('Ringmend','Wodewose','Wuduwasa'):
    p=f'/home/claude/w/fonts/{fam}-Regular.ttf'; f=freetype.Face(p); f.set_pixel_sizes(0,130); t=TTFont(p,lazy=True); go={n:j for j,n in enumerate(t.getGlyphOrder())}; cm=t.getBestCmap(); F[fam]=(f,go,cm)
def pic(fam,c):
    f,go,cm=F[fam]; f.load_glyph(go[cm[c]],freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=f.glyph.bitmap
    return (np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]>100).astype(np.uint8) if b.width else None
for c in L:
    u=bits(c); a=pic('Ringmend',c); w=pic('Wodewose',c)
    if u is None or not u.any() or a is None: continue
    B=box(cv2.resize(u,None,fx=8,fy=8,interpolation=cv2.INTER_NEAREST),64); s=[]
    for m in (a,w):
        x,p=dist(box(m,64),B); s.append(x+.35*p)
    R.append((round(min(s),2),round(max(s),2),c))
R.sort(reverse=True); json.dump(R,open(O+'corecheck.json','w')); print(len(L),'core,',len(R),'compared',np.percentile([r[0] for r in R],[50,80,90,95,99]).round(1)); n=int(sys.argv[1]) if len(sys.argv)>1 else 240; cell=58; cols=16; S_=np.full((((n+cols-1)//cols)*(cell+22),cols*(3*cell-24)),255,np.uint8); W_=3*cell-24
for j,(a,b,c) in enumerate(R[:n]):
    x=(j%cols)*W_; y=(j//cols)*(cell+22)
    for m,g in enumerate((pic('Ringmend',c),pic('Wodewose',c),bits(c))):
        k=min((cell-6)/g.shape[0],(cell-12)/g.shape[1],3 if m==2 else .45); h=cv2.resize(255-g*255,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST if m==2 else cv2.INTER_AREA); S_[y+2:y+2+h.shape[0],x+m*(cell-8)+2:x+m*(cell-8)+2+h.shape[1]]=h
    cv2.putText(S_,'%X %.1f'%(c,a),(x+2,y+cell+7),cv2.FONT_HERSHEY_SIMPLEX,.33,0,1,cv2.LINE_AA); cv2.putText(S_,NAME[c].replace('LATIN ','').replace('CAPITAL LETTER','CAP').replace('SMALL LETTER','SM').replace('MODIFIER LETTER','MOD')[:27],(x+2,y+cell+17),cv2.FONT_HERSHEY_SIMPLEX,.27,0,1,cv2.LINE_AA)
cv2.imwrite('/tmp/tw/core.png',S_); print(S_.shape)
