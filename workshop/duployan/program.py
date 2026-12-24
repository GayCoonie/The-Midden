"""program.py OUT.otf [INK|testing] - runs David Corbett's program for the characters of our Duployan files.
Without INK it draws with its own pen: that font is what trace.py draws after. With INK, a file that ink.py wrote, our brush or tail takes the place of its pen, so that the room around words is measured on our ink. OUT.shift then says how far every drawing has moved sideways. With the word testing instead of INK it leaves everything as Corbett has it and makes the font that his own tests want. Needs Python 3.12 and FontForge, see README.md"""
import sys,os,gc,time,pickle; O='/home/claude/w/out/duployan/'; sys.path.insert(0,O+'program'); gc.disable(); t=time.time()
import fontforge,anchors,charsets,duployan,phases.main,phases.marker
from fontTools.ttLib import TTFont; from fontTools.misc.transform import Offset; from schema import Schema; from shapes import Dummy; from utils import GlyphClass
KEEP={0x20,0xa0,0x200c,0x200d,0x25cc,*range(0x300,0x370),*range(0x1bc00,0x1bca4)}      # figures and punctuation come from the Regular files
NO={'create_diagonal_fractions','shrink_wrap_enclosing_circle','create_vertical_fractions'}      # what only figures need
OUT=sys.argv[1]; TEST=sys.argv[2:]==['testing']; INK=pickle.load(open(sys.argv[2],'rb')) if len(sys.argv)>2 and not TEST else {}; SHIFT={}; INKED={}; MISS=[]
def box(C): X=[p[0] for c in C for p in c]; Y=[p[1] for c in C for p in c]; return min(X),min(Y),max(X),max(Y)
class Builder(duployan.Builder):
    def _create_glyph(s,schema,cmapped,*,drawing):
        g=super()._create_glyph(schema,cmapped,drawing=drawing); n=g.glyphname
        if not INK or not drawing or n in SHIFT or g.foreground.isEmpty(): return g
        if n not in INK: MISS.append(n); return g
        L=fontforge.layer(); a=g.boundingBox(); x0,y0,x1,y1=box(INK[n]); dx=0
        for c in INK[n]:
            k=fontforge.contour(); k.moveTo(*c[0]); [k.lineTo(*p) for p in c[1:]]; k.closed=True; L+=k
        if schema.glyph_class!=GlyphClass.MARK: dx=round(schema.side_bearing-x0); g.transform(Offset(dx,0)); L.transform(Offset(dx,0)); g.width=round(x1+dx+schema.side_bearing)
        up,dn=max(0,y1-a[3]),max(0,a[1]-y0); g.anchorPoints=[(k,ty,x,y+(up if k==anchors.ABOVE and ty=='base' else -dn if k==anchors.BELOW and ty=='base' else 0),*r) for k,ty,x,y,*r in g.anchorPoints]      # accents keep their distance from thicker ink
        SHIFT[n]=dx; INKED[n]=L; return g
def measure(builder,*a):
    """the gaps between signs that don't join are made of steps, and his pen decides which step. The room that a word takes is measured on our ink"""
    while INKED: n,L=INKED.popitem(); w=f[n].width; f[n].foreground=L; f[n].width=w
    return phases.marker.add_width_markers(builder,*a)
measure.__name__='add_width_markers'
f=fontforge.font(); f.encoding='UnicodeFull'; b=Builder(f,False,charsets.Charset.TESTING if TEST else charsets.Charset.NOTO,False)
if not TEST:
    b._schemas=[s for s in b._schemas if s.cmap is None or s.cmap in KEEP]+[Schema(None,Dummy(),0)]      # the last one is a blank that some of the rules put in, and that the figures would have brought
    b._phases=[p for p in b._phases if p.__name__ not in NO]; b._marker_phases=[measure if p.__name__=='add_width_markers' else p for p in b._marker_phases if p.__name__ not in NO]
b.build(); print('built',len(list(f.glyphs())),'glyphs, with our ink',len(SHIFT),'without',len(MISS),MISS[:5],round(time.time()-t,1),flush=True)
f.selection.all(); f.correctReferences(); f.selection.none(); f.familyname=f.fontname=f.fullname='Shorthand'; f.version='1.0'; f.generate(OUT+'.tmp.otf',flags=('no-hints','omit-instructions','opentype'))
T=TTFont(OUT+'.tmp.otf',recalcBBoxes=False); b.complete_layout(T); T.save(OUT); os.remove(OUT+'.tmp.otf'); pickle.dump(SHIFT,open(OUT[:-3]+'shift','wb')); print('saved',round(time.time()-t,1),flush=True)
