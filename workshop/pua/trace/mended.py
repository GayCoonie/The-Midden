"""mended.py - characters made anew after the whole chart was laid beside the finished fonts (chartcheck/chartcmp.py). table(st) -> {code: record}, REPL(st) -> characters of the main font that are replaced."""
from render import *
K={'W':1.0,'R':1.12}      # as in ink.py
def box_(o): return o.x.min(),o.y.min(),o.x.max(),o.y.max()
def path(st,t,cls='LGX',adv=None,m=None,mark=None,dx=0,dy=0,k=1.0): z=K[st]*k; return ink(sh(parse(t),lambda x,y:((x+dx)*z,(y+dy)*z)),cls,m=m,adv=adv,mark=mark)
def cp(o,adv): o.adv=int(round(adv)); return dict(k='copy',g=o,adv=o.adv)
# ---- Arabic letters with a high hamza: the small hamza stands high at the right, and the joining line runs on under it
TOP={'W':655,'R':660}
def hz(st,x,s=1.22,top=None):
    o=own(st,0x654); a=box_(o); t=top or TOP[st]; return move(o,lambda X,Y:((X-a[0])*s+x,(Y-a[3])*s+t))
def hw(st,s=1.22): a=box_(own(st,0x654)); return (a[2]-a[0])*s
def line(st,x0,x1):
    """a piece of the joining line"""
    o=own(st,0x640); a=box_(o); return move(o,lambda X,Y:((X-a[0])/(a[2]-a[0])*(x1-x0)+x0,Y))
def high(st,u,final=False,extra=(),top=None):
    o=own(st,u); a=o.adv; b=box_(o); w=hw(st); p=[o,*extra]; right=b[2] if not final else a
    if final: adv=a+w*.92; p+=[line(st,a-45,adv+12),hz(st,adv-w-4,top=top)]
    else: near=o.x[(o.y>330)]; x=max((near.max() if len(near) else b[2])+14,b[2]-w*.35); p.append(hz(st,x,top=top)); adv=max(x+w+SIDE[st],a)
    return cp(join(*p),adv)
def onto(st,u,mark,gap=70,s=1.0):
    """a letter with a small sign over its middle"""
    o=own(st,u); b=box_(o); m=mark; a=box_(m); xc=(b[0]+min(b[2],o.adv))/2; return cp(join(o,move(m,lambda X,Y:((X-(a[0]+a[2])/2)*s+xc,(Y-a[1])*s+b[3]+gap))),o.adv)
def dots2(st):
    o=own(st,0x629); y=[(o.y[s].min(),o.y[s].max()) for s in contours(o)]; t=max(h for _,h in y); return pick(o,lambda x0,y0,x1,y1: y0>t-190)
HAMZA_THROUGH='[w.95]~-8,24 190,30 428,30;[w.9]~282,262 214,292 132,254 100,158 112,40 170,-40 236,-62;[w.9]~60,-132 186,-92 330,-58'
def table(st):
    D={}
    D[0x101020]=high(st,0x627); D[0x101021]=high(st,0xFE8E,True); D[0x101022]=high(st,0x648); D[0x101023]=high(st,0xFEEE,True)
    o=own(st,0xFEEE); d=own(st,0x64F); a,b=box_(d),box_(o); dm=move(d,lambda X,Y:(X-(a[0]+a[2])/2+(b[0]+b[2])/2-20,Y-a[1]+b[3]+60)); D[0x101025]=high(st,0xFEEE,True,(dm,))
    D[0x101026]=high(st,0x649); D[0x101027]=high(st,0xFEF0,True); D[0x101028]=high(st,0xFBE8); D[0x101029]=high(st,0xFBE9,True)
    h=own(st,0x654); t=dots2(st)
    for c,u,m in ((0x1010C7,0xFBA7,h),(0x1010C8,0xFBA8,h),(0x1010C9,0xFBA9,h),(0x1010CC,0xFBA8,t),(0x1010CD,0xFBA9,t)): D[c]=onto(st,u,m)
    adv=own(st,0x883).adv
    for c in range(0x101278,0x10127C): D[c]=path(st,HAMZA_THROUGH,'SCR',adv=420*K[st])
    # oblique angles as tall as the others
    D[0x101468]=path(st,'[w.92]24,46 384,40;[w.92]374,44 500,600','SYM'); D[0x101469]=path(st,'[w.92]26,592 396,598;[w.92]386,600 512,40','SYM')
    D[0x100EC8]=letters2_smallcap(st,'J')
    for c,u in {0xF0102:0x269C,0xF0174:0x23F3,0xF00E0:0x1F171,0x101320:0x1F18A}.items(): D[c]=copy(st,u)
    return D
def letters2_smallcap(st,ch):
    r=sc(st,ch); d=(1000-r['adv'])/2; return dict(r,ss=sh(r['ss'],lambda x,y:(x+d,y)),adv=1000,m=None)
def repl(st):
    """characters of the main font with the same faults: high hamza, the hamza through the line, two oblique angles"""
    w=hw(st); D={0x674:cp(hz(st,SIDE[st]),w+2*SIDE[st]),0x883:path(st,HAMZA_THROUGH,'SCR',adv=420*K[st]),0x29A6:path(st,'[w.92]116,600 242,44;[w.92]232,40 592,46','SYM'),0x29A7:path(st,'[w.92]592,598 222,592;[w.92]232,600 106,40','SYM')}
    return D
def apply(st,D,src):
    """called by all.py when every other table is in"""
    for c,r in table(st).items(): D[c]=r; src[c]='signs'
    r=D[0xF7E3]; n=len(r['ss']); r['ss']=[s for s in r['ss'] if max(p[1] for p in s.p)<900]; print('F7E3 lines',n,len(r['ss']))      # a scrap of the page's heading had come along
    sys.path.append('/home/claude/w/pua/pics'); import chartfix
    for c in chartfix.D: D.pop(c,None); src.pop(c,None)      # pictures now
SECOND={0x10134A:0xFC415,0x10134B:0xFC416,0x10134C:0xFC417,0x10134D:0xFC418,0x10134E:0xFC431,0x10134F:0xFC432,0x101350:0xFC43D,0x101351:0xFC43E,0x101352:0xFC453,0x101353:0xFC454,0x101355:0xFF175,0x101357:0xF612}
def cpath(c,g,x,y,s):
    a=0
    for e in g.ends:
        e=int(e); P=[(x+float(g.x[i])*s,y-float(g.y[i])*s,g.on[i]&1) for i in range(a,e+1)]; a=e+1; n=len(P)
        if n<3: continue
        Q=[]
        for i in range(n):
            p,q=P[i],P[(i+1)%n]; Q.append(p)
            if not p[2] and not q[2]: Q.append(((p[0]+q[0])/2,(p[1]+q[1])/2,1))
        k=next(i for i,p in enumerate(Q) if p[2]); Q=Q[k:]+Q[:k]+[Q[k]]; c.move_to(*Q[0][:2]); i=1; cur=Q[0]
        while i<len(Q):
            if Q[i][2]: c.line_to(*Q[i][:2]); cur=Q[i]; i+=1
            else:
                b,d=Q[i],Q[i+1]; c.curve_to(cur[0]+2/3*(b[0]-cur[0]),cur[1]+2/3*(b[1]-cur[1]),d[0]+2/3*(b[0]-d[0]),d[1]+2/3*(b[1]-d[1]),d[0],d[1]); cur=d; i+=2
        c.close_path()
if __name__=='__main__':
    import cairocffi as cairo
    st=sys.argv[1]; D=table(st); R={0x200000+c:v for c,v in repl(st).items()}; G=inked(st,{**D,**R},'md'); n=len(G); s=.11; cols=15; w=130; sf=cairo.ImageSurface(cairo.FORMAT_RGB24,cols*w,-(-n//cols)*135); c=cairo.Context(sf); c.set_source_rgb(1,1,1); c.paint()
    for i,(k,g) in enumerate(G.items()):
        x,y=i%cols*w,i//cols*135; c.set_source_rgb(.8,.1,.1); c.set_font_size(11); c.move_to(x+3,y+11); c.show_text('%X'%(k&0x1FFFFF if k<0x200000 else k-0x200000)); r=(D[k] if k in D else R[k]); a=r['adv'] or 0
        c.set_source_rgb(.85,.9,1); c.rectangle(x+15,y+15,a*s,110); c.fill(); c.set_source_rgb(0,0,0); cpath(c,g,x+15,y+95,s); c.fill()
    sf.write_to_png(sys.argv[2])
