"""flatcheck.py STYLE - every glyph of the two color fonts, drawn piece by piece: do the pieces together make the ink of the plain glyph, and is every color in use?"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,freetype,numpy as np
from collections import Counter
from fontTools.ttLib import TTFont
st=sys.argv[1]; N={'W':'Wodewose','R':'Ringmend'}[st]; D='/home/claude/w/fonts/'; PX=160
a=TTFont(D+N+'-Color.ttf',lazy=True); b=TTFont(D+N+'-ColorFlat.ttf',lazy=True); fa,fb=(freetype.Face(D+N+x) for x in('-Color.ttf','-ColorFlat.ttf'))
for f in (fa,fb): f.set_pixel_sizes(0,PX)
ga={n:i for i,n in enumerate(a.getGlyphOrder())}; gb={n:i for i,n in enumerate(b.getGlyphOrder())}
def pic(f,ids):
    """coverage of several glyphs on one sheet, the strongest winning"""
    S=np.zeros((PX*4,PX*8),np.uint8); X=PX*3; Y=PX*2
    for g in ids:
        f.load_glyph(g,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING|freetype.FT_LOAD_NO_BITMAP); m=f.glyph.bitmap
        if not m.rows or not m.width: continue
        q=np.array(m.buffer,np.uint8).reshape(m.rows,m.pitch)[:,:m.width]; y,x=Y-f.glyph.bitmap_top,X+f.glyph.bitmap_left; y0,x0=max(0,-y),max(0,-x); T=S[max(y,0):y+m.rows,max(x,0):x+m.width]; np.maximum(T,q[y0:y0+T.shape[0],x0:x0+T.shape[1]],out=T)
    return S
ct=a['COLR'].table; La=[(r.LayerGlyph,r.PaletteIndex) for r in ct.LayerRecordArray.LayerRecord]; Va={r.BaseGlyph:La[r.FirstLayerIndex:r.FirstLayerIndex+r.NumLayers] for r in ct.BaseGlyphRecordArray.BaseGlyphRecord}; Vb={k:[(l.name,l.colorID) for l in v] for k,v in b['COLR'].ColorLayers.items()}
print(N,'colored glyphs',len(Va),len(Vb),'same set',set(Va)==set(Vb),'| COLR version',b['COLR'].version,'| palettes',len(b['CPAL'].palettes),'x',b['CPAL'].numPaletteEntries,'| layers',sum(map(len,Vb.values())))
use=Counter(c for v in Vb.values() for _,c in v); print('colors in use',sorted(use.items())); bad={'gradient':[],'flat':[]}
for k in Va:
    if k.endswith('.mk'): continue
    z=pic(fa,[ga[k]]).astype(np.int16)
    for w,q in (('gradient',pic(fa,[ga[n] for n,_ in Va[k][1:]])),('flat',pic(fb,[gb[n] for n,_ in Vb[k][1:]]))):
        d=np.abs(z-q)>96; m=int(d.sum())
        if m>2: bad[w].append((m,k))
for w,l in bad.items(): l.sort(reverse=True); print(w,'- drawn',len(Va),'glyphs at',PX,'px, more than two pixels off by more than 96 of 255:',len(l),l[:30])
