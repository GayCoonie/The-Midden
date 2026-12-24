"""touch.py FONT - every Tengwar sign on every Tengwar letter: which pairs touch, or stand closer than 12 units?  Set with HarfBuzz, measured on the outlines."""
import sys; sys.path[:0]=['/home/claude/w/pua']
import uharfbuzz as hb, letters as L
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon; from shapely.ops import unary_union; from shapely.affinity import translate
P=sys.argv[1]; f=TTFont(P); gs=f.getGlyphSet(); order=f.getGlyphOrder(); font=hb.Font(hb.Face(hb.Blob.from_file_path(P)))
shapes={}
def shape(n):
    if n not in shapes:
        pen=DecomposingRecordingPen(gs); gs[n].draw(pen); cs=[]; cur=[]
        for op,a in pen.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='qCurveTo':
                p0=cur[-1]; pts=[p for p in a]
                for i in range(len(pts)-1):
                    c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
                    cur+=[((1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*e[1]) for t in (.33,.67,1)]; p0=e
            elif op in('closePath','endPath') and len(cur)>2: cs.append(cur)
        shapes[n]=unary_union([Polygon(c).buffer(0) for c in cs])
    return shapes[n]
def lay(t):
    b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font,b); x=0; out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions): out.append((order[i.codepoint],x+p.x_offset,p.y_offset)); x+=p.x_advance
    return out
bases=[c for c in sorted(L.C) if 0xE000<=c<=0xE03D or 0xE078<=c<=0xE07D]; marks=[c for c in sorted(L.MARK) if 0xE000<=c<=0xE07D]; bad=[]; n=0; far=[]
for b in bases:
    if b in L.MARK: continue
    for m in marks:
        r=lay(chr(b)+chr(m)); n+=1
        if len(r)!=2: bad.append((hex(b),hex(m),'glyphs',len(r))); continue
        a,q=[translate(shape(g),x,y) for g,x,y in r]; d=a.distance(q)
        if d<12: bad.append((hex(b),hex(m),L.MARK[m],round(d)))
        elif d>90: far.append((hex(b),hex(m),L.MARK[m],round(d)))
print(n,'pairs,',len(bad),'closer than 12 units,',len(far),'further than 90'); 
import collections
print(collections.Counter((x[1],x[2]) for x in bad)); print(collections.Counter(x[0] for x in bad)); print(bad[:12]); print(collections.Counter((x[1],x[2]) for x in far)); print(collections.Counter(x[0] for x in far)); print(far[:8])
