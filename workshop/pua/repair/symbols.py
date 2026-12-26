"""symbols.py - signs whose stored path had lost its shape: the arrowheads of the tab keys had become blots and the solid recycling arrows one ring. They are written anew into the base stores and the three workspaces.
It also takes back the music signs that musicsigns.py must leave alone (its list KEEP). Run it after musicsigns.py, before reink.py"""
import sys,math; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import paths; from outl import read_skb; from skb import S,pack,write_skb,STROKE,FILL; from store import unpack
import shapely.geometry as G, shapely.ops as SO, shapely.affinity as AF
W=paths.W; O=paths.O; WS=['/home/claude/goth/out/','/home/claude/ins/out/','/home/claude/ringw/out/']
def poly(p): return S([(float(x),float(y),1.) for x,y in p],FILL,0,0,0,999.)
def bar(x0,y0,x1,y1,w=2.1):
    n=max(3,round(math.hypot(x1-x0,y1-y0)/30)); return S([(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,w) for i in range(n+1)],STROKE,0,0,0,999.)
def dens(p,d=24):
    q=[]
    for (a,b),(c,e) in zip(p,p[1:]+p[:1]):
        n=max(1,round(math.hypot(c-a,e-b)/d)); q+=[(a+(c-a)*i/n,b+(e-b)*i/n) for i in range(n)]
    return q
def recycle(R=330):
    """three solid arrows that chase each other around a triangle with blunt corners"""
    cx,cy=470,300; C=[(cx+R*math.cos(math.radians(a)),cy+R*math.sin(math.radians(a))) for a in(90,-30,210)]; out=[]
    for i in range(3):
        A,B,D=C[i-1],C[i],C[(i+1)%3]; mid=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        line=G.LineString([mid(A,B,.62),mid(A,B,.80),mid(B,D,.20),mid(B,D,.36)]); band=line.buffer(62,cap_style=2,join_style=2)
        a,b=mid(B,D,.34),mid(B,D,.545); ux,uy=(b[0]-a[0]),(b[1]-a[1]); L=math.hypot(ux,uy); ux/=L; uy/=L; head=G.Polygon([(a[0]-uy*132,a[1]+ux*132),b,(a[0]+uy*132,a[1]-ux*132)])
        u=SO.unary_union([band,head]).buffer(0); u=max(u.geoms,key=lambda g:g.area) if hasattr(u,'geoms') else u; out.append(poly(dens(list(u.exterior.coords)[:-1])))
    return out
NEW={0x267B:recycle(),
0x2B7E:[bar(100,628,100,392),poly(dens([(142,510),(342,642),(342,558),(700,558),(700,462),(342,462),(342,378)])),bar(653,328,653,92),poly(dens([(611,210),(411,342),(411,258),(53,258),(53,162),(411,162),(411,78)]))],
0x2B7F:[bar(56,82,292,82),poly(dens([(174,124),(306,324),(222,324),(222,682),(126,682),(126,324),(42,324)])),bar(351,639,587,639),poly(dens([(469,597),(601,397),(517,397),(517,39),(421,39),(421,397),(337,397)]))]}
def arrow(tip,end,half=122,shaft=46,head=205):
    """a solid arrow along x or y"""
    (x0,y0),(x1,y1)=tip,end; L=math.hypot(x1-x0,y1-y0); u,v=(x1-x0)/L,(y1-y0)/L; q=lambda a,b:(x0+u*a-v*b,y0+v*a+u*b); return poly(dens([q(0,0),q(head,half),q(head,shaft),q(L,shaft),q(L,-shaft),q(head,-shaft),q(head,-half)]))
ROUND={0x2B7E:[bar(80,625,80,395,1.),arrow((205,510),(735,510)),bar(690,325,690,95,1.),arrow((565,210),(35,210))],      # Ringmend's strokes swell, so the bar needs more room before the arrow
0x2B7F:[bar(59,40,289,40,1.),arrow((174,165),(174,695)),bar(354,680,584,680,1.),arrow((469,555),(469,25))]}
BACK=eval(open('/home/claude/w/pua/written/musicsigns.py').read().split('KEEP=')[1].split('}')[0]+'}')
if __name__=='__main__':
    by={}
    for c,L in NEW.items(): by.setdefault(W[c][0],{})[W[c][1]]=L
    for s,d in by.items():
        for o in [O]+WS:
            sk=read_skb(o+f'sk_{s}.skb')
            for k,L in d.items():
                c=next(c for c in NEW if W[c]==(s,k)); L=ROUND.get(c,L) if o==WS[2] else L; sk[k]=pack(k,recycle(400) if k==W[0x267B][1] and s==W[0x267B][0] and o in WS[:2] else L,unpack(sk[k])[0])      # the broad nib of Wodewose and Wuduwasa rounds the points off
            write_skb(o+f'sk_{s}.skb',list(sk.values()))
        print(s,len(d),'written anew')
    base=read_skb(O+'sk_NotoMusic.skb')
    for o in WS:
        sk=read_skb(o+'sk_NotoMusic.skb'); n=0
        for c in BACK:
            if W.get(c,('',0))[0]=='NotoMusic' and sk[W[c][1]]!=base[W[c][1]]: sk[W[c][1]]=base[W[c][1]]; n+=1
        write_skb(o+'sk_NotoMusic.skb',list(sk.values())); print(o,n,'music signs back')
