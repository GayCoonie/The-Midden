"""hbr.py - shape with HarfBuzz, draw with cairo: quick proofs from finished font files"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import uharfbuzz as hb, cairocffi as cairo, sys
from fontTools.pens.basePen import BasePen
_F={}
class CP(BasePen):
    def __init__(s,cr): BasePen.__init__(s,None); s.cr=cr
    def _moveTo(s,p): s.cr.move_to(*p)
    def _lineTo(s,p): s.cr.line_to(*p)
    def _curveToOne(s,a,b,c): s.cr.curve_to(*a,*b,*c)
    def _closePath(s): s.cr.close_path()
def font(path,var=None):
    k=(path,str(var))
    if k not in _F:
        f=hb.Font(hb.Face(hb.Blob.from_file_path(path)))
        if var: f.set_variations(var)
        _F[k]=f
    return _F[k]
def shape(path,text,feat={},script=None,lang=None,direction=None,var=None):
    f=font(path,var); b=hb.Buffer(); b.add_str(text); b.guess_segment_properties()
    if script: b.script=script
    if lang: b.language=lang
    if direction: b.direction=direction
    hb.shape(f,b,feat); return f,b.glyph_infos,b.glyph_positions
def sheet(lines,out,w=1500,bg=(1,1,1),fg=(0,0,0),lead=1.3,m=24):
    """lines: (fontpath,text,features,size[,lang])"""
    H=int(m*2+sum(l[3]*lead for l in lines)); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,H); cr=cairo.Context(sf); cr.set_source_rgb(*bg); cr.paint(); cr.set_source_rgb(*fg); y=m
    for l in lines:
        f,I,P=shape(l[0],l[1],l[2],lang=l[4] if len(l)>4 else None); s=l[3]/1000; x=m; y+=l[3]*lead; base=y-l[3]*.32
        for i,p in zip(I,P):
            cr.save(); cr.translate(x+p.x_offset*s,base-p.y_offset*s); cr.scale(s,-s); cr.new_path(); f.draw_glyph_with_pen(i.codepoint,CP(cr)); cr.fill(); cr.restore(); x+=p.x_advance*s
    sf.write_to_png(out)
