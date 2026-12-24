"""corepng.py OUT NAME... - glyphs of the inked core by name"""
import sys,pickle; from skb import *; import cairocffi as cairo
D=pickle.load(open('../out/W_lgc.pkl','rb')); rows=[r.split(' ') for r in sys.argv[2:]]; s=.13; h=int(1100*s); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1900,h*len(rows)); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint(); cr.set_source_rgb(0,0,0)
class Q: pass
for i,r in enumerate(rows):
    x=16
    for n in r:
        if n not in D: print('no',n); continue
        q=Q(); q.adv,q.ends,q.on,q.x,q.y,q.dx,q.dy=D[n]; q.adv=D[n][0]
        if len(q.x): cpath(cr,q,x,i*h+int(800*s),s); cr.fill()
        x+=q.adv*s
sf.write_to_png(sys.argv[1])
