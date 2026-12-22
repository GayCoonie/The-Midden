"""side by side: source outline, wode, ring"""
import subprocess,sys
from outl import *
import cairocffi as cairo
def compare(items,out,size=150,cols=6,pw='H=47 FRAC=16 ROUGH=1.0 SLIT=1',pr='H=64 HMIN=11 TOL=1.3 BLUR=2 TOOTH=0.17 GAPMIN=11 GAP=0.14 FLARE=0.22 PITCH=0.60 NMAX=3 MOAT=7 NICK=0.6 RHO=0.27',sk='',gf=0):
    """items: list of (key, polys, adv, rref)"""
    write_skb('/tmp/c.skb',[packpoly(k,p,a,r,gf) for k,p,a,r in items]); subprocess.run(['./skel','/tmp/c.skb','/tmp/d.skb']+sk.split(),check=True)
    res=[]
    for st,par in (('W',pw),('R',pr)):
        subprocess.run(['./brush',st,'/tmp/d.skb','/tmp/d.oub']+par.split(),check=True); res.append(dict(read_oub('/tmp/d.oub')))
    rows=(len(items)+cols-1)//cols; w=cols*size*3; h=rows*int(size*1.25); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h); cr=cairo.Context(sf); cr.set_source_rgb(1,1,1); cr.paint()
    for i,(k,p,a,r) in enumerate(items):
        x=(i%cols)*size*3; y=(i//cols)*int(size*1.25); sc=size*0.62/1000; bl=y+size*0.92
        cr.set_source_rgb(.55,.55,.6)
        for c in p:
            for j,q in enumerate(c): (cr.move_to if j==0 else cr.line_to)(x+size*.12+q[0]*sc,bl-q[1]*sc)
            cr.close_path()
        cr.fill(); cr.set_source_rgb(0,0,0)
        for z in (0,1):
            cpath(cr,res[z][k],x+size*(1.08+z*0.96),bl,sc); cr.fill()
        cr.set_source_rgb(.85,.85,.85); cr.rectangle(x+1,y+1,size*3-2,int(size*1.25)-2); cr.stroke()
    sf.write_to_png(out)
if __name__=='__main__':
    f=TTFont('/home/claude/w/src/noto/megamerge/NotoSansLiving-Regular.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap()
    cs=[int(x,16) for x in sys.argv[2].split(',')]
    compare([(c,polys(gs,cm[c]),gs[cm[c]].width,0) for c in cs],sys.argv[1])
