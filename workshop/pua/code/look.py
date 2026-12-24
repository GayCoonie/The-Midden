"""look.py STYLE OUT NAMES... - finished ink of some icons at large size and as they look in a terminal"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'/home/claude/w/pua/pics']
from font import *
import ic,cairocffi as cairo
def ink(st,D,k,y0,lw=1.0,small=250):
    """{name: items}"""
    L={}
    for n,it in D.items():
        r=resolve(it); L[n]=strokes(r,st,k=k,y0=y0,small=small)
    ks=list(L); G=inkall(st,{i:L[n] for i,n in enumerate(ks)},'cd'); return {n:G[i] for i,n in enumerate(ks)}
def sheet(st,D,out,k=10,cols=16,s=.085,label=True):
    G=ink(st,D,k,350); w=int(1140*s); h=int(1140*s)+(11 if label else 0); ks=list(D); R=-(-len(ks)//cols); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w*cols,h*R); c=cairo.Context(sf); c.set_source_rgb(1,1,1); c.paint()
    for i,n in enumerate(ks):
        x,y=i%cols*w,i//cols*h; c.set_source_rgb(.8,.1,.1); c.set_font_size(9)
        if label: c.move_to(x+1,y+8); c.show_text(n)
        g=G[n]; c.set_source_rgb(0,0,0)
        if g is not None and len(g.x): cpath(c,g,x+w/2,y+(11 if label else 0)+(350+570)*s,s); c.fill()
    sf.write_to_png(out)
if sys.argv[1]=='R':      # the Greek of Ringmend sits in the family's own additions
    import mono,font; font.F['R']=mono.F
ic.setup(sys.argv[1])
if __name__=='__main__':
    ic.add(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'t1.txt')).read())
    st,out=sys.argv[1:3]; D={}
    for n in ic.B: D[n]=ic.get(n,True); D[n+'_outline']=ic.get(n,False)
    sheet(st,D,out)
