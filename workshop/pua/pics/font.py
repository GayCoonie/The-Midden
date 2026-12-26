"""font.py - gives the pictures the letters and the pictures that a family already has, inks them, and shows them.
WS and HAND choose the family as everywhere else; style R is Ringmend."""
import sys,os,re,math,pickle; WS=os.environ.get('WS','/home/claude/w'); HAND=os.environ.get('HAND',''); HERE=os.path.dirname(os.path.abspath(__file__)); WAS=os.getcwd()
sys.path[:0]=[HERE,'/home/claude/w/pua/trace','/home/claude/w/pua',WS+'/code']; os.chdir(WS+'/code')
import numpy as np
from skb import S,STROKE,DOT,FILL,CUT,CLOSED,PLAIN,NOLIM,NEWGRP,pack,run,cpath,parse
import struct,kit,cov,store
from kit import Pen,Polygon,Point,unary_union,place,scene,resolve,poly
PR=dict(re.findall(r'^(\w+)="([^"]*)"',open(WS+'/code/params.sh').read(),re.M))
HT={'W':47,'R':68}; HS={'W':42,'R':52}      # half a stroke of weight 1: letters, signs
F={'W':cov.FW,'R':cov.FR}; WHERE=pickle.load(open('/home/claude/w/out/where.pkl','rb')); U=10.6
_PRIV={}
def lines(c):
    """the pen path of a picture or sign; private-use letters come from letters.py"""
    if c in WHERE and not 0xE000<=c<=0xF8FF:
        n,key=WHERE[c]; d=store.skb(n)[key]; hs=struct.unpack_from('<f',d,8)[0]; return store.unpack(d)[1],(hs if 0<hs<1.5 else 1)
    if not _PRIV:
        import json; _PRIV.update(json.load(open(os.environ.get('LETTERS','/mnt/project-files/private-use-characters/shared/letters.json'))))
    return parse(_PRIV['%04X'%c]['path']),1
class Hook:
    def __init__(s,st): s.st=st; s.seen=set()
    def text(s,q):
        """letters of the family: pens in the grid"""
        st=s.st; f=F[st]; t=q.txt; x,y,h=q.box; g=f.run([ord(c) for c in t],1.0)
        if g is None:
            if t=='Я': return s.text(kit.Item('T',col=q.col,txt='R',box=q.box,turn=q.turn,flip=True))
            if len(t)==1 and ord(t) in WHERE: return s.pic(q)
            raise KeyError(t)
        k=h/f.cap; X=[p[0] for z in g.s for p in z.p]; Y=[p[1] for z in g.s for p in z.p]; mx=(min(X)+max(X))/2; my=(min(Y)+max(Y))/2 if any(c.isalnum() is False for c in t) and len(t)==1 else f.cap/2; c,n=math.cos(math.radians(q.turn)),math.sin(math.radians(q.turn)); out=[]; sol=[]
        lift=1.12+max(0,(.30-k*7))*.9      # small letters get a little more ink
        for z in g.s:
            P=[((a-mx)*k*(-1 if q.flip else 1),-(b-my)*k) for a,b,_ in z.p]; P=[(x+a*c-b*n,y+a*n+b*c) for a,b in P]
            if z.kind==STROKE: out.append(Pen(P,[max(.55,HT[st]*.80*g.hs*w*k*lift) for _,_,w in z.p],bool(z.fl&CLOSED)))
            elif z.kind==DOT: out.append(Pen(P,[w*k*1.05 for _,_,w in z.p]))
            elif z.kind==FILL: sol.append(P)
        return out,(poly(sol) if sol else None)
    def pic(s,q):
        """a picture that the family has: its pens and its solid shape"""
        c=ord(q.txt) if len(q.txt)==1 else int(q.txt,16); ss,hs=lines(c); s.seen.add(c)
        X=[];Y=[]
        for z in ss:
            r=z.p[0][2] if z.kind==DOT else 0
            for a,b,_ in z.p: X+=[a-r,a+r]; Y+=[b-r,b+r]
        x,y,h=q.box; k=h/(max(Y)-min(Y)+2*22); mx,my=(min(X)+max(X))/2,(min(Y)+max(Y))/2; co,si=math.cos(math.radians(q.turn)),math.sin(math.radians(q.turn)); out=[]; sol=[]
        for z in ss:
            P=[((a-mx)*k*(-1 if q.flip else 1),-(b-my)*k) for a,b,_ in z.p]; P=[(x+a*co-b*si,y+a*si+b*co) for a,b in P]
            if z.kind==STROKE: out.append(Pen(P,[max(.6,40*w*hs*k) for _,_,w in z.p],bool(z.fl&CLOSED)))
            elif z.kind==DOT: out.append(Pen([P[0]],[z.p[0][2]*k]))
            elif z.kind==FILL: sol.append(P)
        A=[(sum(p[0]*b[1]-b[0]*p[1] for p,b in zip(r,r[1:]+r[:1])),r) for r in sol]; A=sorted([z for z in A if abs(z[0])>.02],key=lambda z:-abs(z[0])); g=Polygon()
        for a,r in A:      # from the largest to the smallest: the way of the largest is solid, the other way round is a hole
            p=poly([r]); g=g.union(p) if (a>0)==(A[0][0]>0) else g.difference(p)
        sol=g if A else None
        cuts=[Pen([(x+((a-mx)*k*(-1 if q.flip else 1))*co-(-(b-my)*k)*si,y+((a-mx)*k*(-1 if q.flip else 1))*si+(-(b-my)*k)*co) for a,b,_ in z.p],[(w if w>6 else 40*w)*k for _,_,w in z.p]) for z in ss if z.kind in(CUT,4)]
        if cuts:
            c=unary_union([p.geom() if len(p.p)>1 else Point(p.p[0]).buffer(p.w[0]) for p in cuts])
            if sol is not None: sol=sol.difference(c)
            out=[r for p in out for r in p.minus(c)]
        return out,sol
def dense(p,w,step=1.1):
    P=[p[0]]; W=[w[0]]
    for a,b,u,v in zip(p,p[1:],w,w[1:]):
        n=max(1,int(math.dist(a,b)/step))
        for j in range(1,n+1): t=j/n; P.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)); W.append(u+(v-u)*t)
    return P,W
def strokes(res,st,k=U,y0=342,x0=0,small=250):
    """pens, shape and dots of the grid -> strokes in units"""
    pens,black,dots=res; f=lambda p:((p[0]-50)*k+x0,(50-p[1])*k+y0); out=[]; H=HS[st]
    if not black.is_empty:
        G=[g for g in (black.geoms if hasattr(black,'geoms') else [black]) if g.geom_type=='Polygon' and g.area>.6]; R=[]
        for g in G:
            g=g.simplify(.12); 
            if g.is_empty or g.geom_type!='Polygon': continue
            R.append((list(g.exterior.coords)[:-1],0)); R+=[(list(h.coords)[:-1],1) for h in g.interiors if Polygon(h).area>.5]
        if st!='R': R.sort(key=lambda z:z[1])
        for r,hole in R:
            q=[f(p) for p in r]; a=sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(q,q[1:]+q[:1])); out.append(S([(x,y,1.) for x,y in (q if (a>0)!=bool(hole) else q[::-1])],FILL))
            if st=='R':      # every solid piece has bands of its own, and small pieces have none
                if not hole: X,Y=zip(*q); flag=NEWGRP|(PLAIN if min(max(X)-min(X),max(Y)-min(Y))<small else 0); out[-1].fl|=flag
                else: out[-1].fl|=flag&PLAIN
    for p in pens:
        if len(p.p)==1: x,y=f(p.p[0]); out.append(S([(x,y,p.w[0]*k)],DOT)); continue
        a,w=list(p.p),list(p.w); fl=NOLIM
        if p.closed: fl|=CLOSED; a=a+[a[0]]; w=w+[w[0]]
        a,w=dense(a,w,12/k)
        if p.closed: a=a[:-1]; w=w[:-1]
        out.append(S([(*f(q),u*k/H) for q,u in zip(a,w)],STROKE,fl=fl))
    for x,y,r in dots: X,Y=f((x,y)); out.append(S([(X,Y,r*k*1.06)],DOT))
    return out
def lay(st,text,**kw):
    h=Hook(st); kit.HOOK['T']=h.text; kit.HOOK['U']=h.pic; r=resolve(scene(text)); return strokes(r,st,**kw)
MORE={'W':' R='+os.environ.get('NIB','12.5'),'R':''}      # a somewhat thicker nib, so that lines that run along it stay visible
def byhand(L,st,amount=1.15):
    """large solid areas are written with strokes of the pen (written/written.py), not painted up to a clean edge"""
    import zlib
    if '/home/claude/w/pua/written' not in sys.path: sys.path.append('/home/claude/w/pua/written')
    import written
    if not written.big(L): return L
    return written.rewrite(L,zlib.crc32(repr([(round(q.p[0][0]),round(q.p[0][1]),len(q.p)) for q in L[:6]]).encode())&0xffffff,st,amount)
def inkall(st,D,tag='pc',cls='SYM'):
    """{key: strokes} -> {key: outline}"""
    if st=='R':      # Ringmend's bands would cut a small letter or a thin line to pieces: lines under 50 units stay whole
        for L in D.values():
            for q in L:
                if q.kind==STROKE and np.mean([p[2] for p in q.p])*HS[st]<25 or q.kind==DOT and q.p[0][2]<17: q.fl|=PLAIN
    if not os.environ.get('PAINTED'): D={c:byhand(L,st) for c,L in D.items()}
    ks=list(D); return dict(zip(ks,[None]*len(ks)))|run(st,[pack(c,D[c],1000) for c in ks],PR[cls+st]+MORE[st]+' AXIS=0',f'/tmp/{tag}{st}{HAND}{os.getpid()}')
def flat(text,ctx,x,y,s):
    """a quick view in colour, without ink"""
    import cairocffi as cairo
    for q in scene(text):
        if q.pts is None: continue
        ctx.new_path()
        for r in q.pts:
            for i,p in enumerate(r): (ctx.line_to if i else ctx.move_to)(x+p[0]*s,y+p[1]*s)
            if q.closed: ctx.close_path()
        c=kit.RGB[q.col]; ctx.set_source_rgb(*[int(c[i:i+2],16)/255 for i in(1,3,5)]); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.set_line_width(q.w*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.fill() if q.k in 'FD' else ctx.stroke()
def proof(D,out,st='W',cols=12,size=.1,k=U,label=True,y0=342):
    """a sheet of finished ink; D: {name: text}"""
    import cairocffi as cairo
    ks=list(D); G=inkall(st,{i:lay(st,D[n],k=k,y0=y0) for i,n in enumerate(ks)},'pf'); w=int(1200*size); h=int(1160*size)+(12 if label else 0); R=-(-len(ks)//cols); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w*cols,h*R); c=cairo.Context(sf); c.set_source_rgb(1,1,1); c.paint()
    for i,n in enumerate(ks):
        x,y=i%cols*w,i//cols*h; c.set_source_rgb(.8,.1,.1); c.set_font_size(10)
        if label: c.move_to(x+2,y+9); c.show_text(n if isinstance(n,str) else '%X'%n)
        g=G[i]; c.set_source_rgb(0,0,0); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        if g is not None and len(g.x): cpath(c,g,x+w/2,y+(12 if label else 0)+(y0+565)*size,size); c.fill()
    sf.write_to_png(out)
