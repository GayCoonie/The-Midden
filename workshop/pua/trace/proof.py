"""proof sheet: the chart's picture on top, below it the character as Wodewose and as Ringmend"""
import sys; sys.path[:0]=['/home/claude/w/pua/trace',__import__('os').environ.get('WS','/home/claude/w')+'/code']
import re,numpy as np,cv2,cairocffi as cairo
from skb import *
from cstore import *
PR=dict(re.findall(r'^(\w+)="([^"]*)"',open(__import__('os').environ.get('WS','/home/claude/w')+'/code/params.sh').read(),re.M))
for _s in 'WR': PR['LGX'+_s]+=' WEDGE=46'      # traced letters: forks keep their weight
def inkall(st,G,tag='pf'):
    """G: code -> (strokes, class, hs) -> code -> outline"""
    out={}; by={}
    for c,(ss,cls,hs) in G.items(): by.setdefault(cls,[]).append(pack(c,ss,1000,hs))
    for cls,r in by.items(): out.update(run(st,r,PR[cls+st]+' AXIS=0',f"/tmp/{tag}{st}{cls}{__import__('os').environ.get('HAND','')}"))
    return out
def sheet3(path,cs,W,R,cols=20,cw=96,s=.075,rows3=(92,92,92)):
    ch=sum(rows3)+12; rows=-(-len(cs)//cols); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,cw*cols,ch*rows); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for i,c in enumerate(cs):
        X=i%cols*cw; Y=i//cols*ch; cr.set_source_rgb(.6,.6,.6); cr.set_line_width(1); cr.rectangle(X,Y,cw,ch); cr.stroke(); cr.set_source_rgb(.7,0,0); cr.move_to(X+2,Y+10); cr.set_font_size(10); cr.show_text('%04X'%c)
        cr.save(); cr.rectangle(X+1,Y+1,cw-2,ch-2); cr.clip()
        if c in BY:
            m=pic(c)
            if m.any():
                xs=np.nonzero(m.any(0))[0]; g=cv2.resize((~m).astype(np.uint8)*255,None,fx=s/K,fy=s/K,interpolation=cv2.INTER_AREA); h,w=g.shape; buf=np.dstack([g,g,g,np.full_like(g,255)]).copy(); im=cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()),cairo.FORMAT_RGB24,w,h,w*4)
                oy=Y+12+rows3[0]*.72-BASE*s/K; cr.save(); cr.rectangle(X+1,Y+12,cw-2,rows3[0]); cr.clip(); cr.set_source_surface(im,X+cw/2-(xs[0]+xs[-1])/2*s/K,oy); cr.set_operator(cairo.OPERATOR_MULTIPLY); cr.paint(); cr.restore()
        for g,dy in ((W.get(c),rows3[0]+rows3[1]*.72),(R.get(c),rows3[0]+rows3[1]+rows3[2]*.72)):
            cr.set_source_rgb(.8,.8,1); cr.move_to(X,Y+12+dy); cr.line_to(X+cw,Y+12+dy); cr.stroke()
            if g is None or not len(g.x): continue
            cr.set_source_rgb(0,0,0); m=(int(g.x.min())+int(g.x.max()))/2; cpath(cr,g,X+cw/2-m*s,Y+12+dy,s); cr.fill()
        cr.restore()
    sf.write_to_png(path); print(path,len(cs),sf.get_width(),sf.get_height())
