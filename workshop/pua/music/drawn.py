"""own.py - notation signs that no printed sign was to be had for (names from SMuFL 1.4 only), and signs whose tracing was no good. Measures in staff spaces."""
import math
OWN={}; S_=400
def _imp():
    import mus; return mus
def L(*p,w=.065,s=1,e=1,closed=False): return ('L',[(float(x),float(y)) for x,y in p],w,s,e,closed)
def F(*p): return ('F',[(float(x),float(y)) for x,y in p])
def Dt(x,y,r): return ('D',x,y,r)
def arc(cx,cy,rx,ry,a,b,n=24): return [(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def oval(cx,cy,rx,ry,tilt=0,n=40): t=math.radians(tilt); return [(cx+rx*math.cos(u)*math.cos(t)-ry*math.sin(u)*math.sin(t),cy+rx*math.cos(u)*math.sin(t)+ry*math.sin(u)*math.cos(t)) for u in (2*math.pi*i/n for i in range(n))]
def rev(p): return p[::-1]
class Ref:
    """a traced sign, moved, scaled or mirrored"""
    def __init__(s,c,dx=0,dy=0,k=1,kx=None,mx=False,my=False): s.a=(c,dx,dy,k,kx or k,mx,my)
def cook(st,items,cls='SYM'):
    m=_imp(); H=m.HSS[st]; out=[]
    for q in items:
        if isinstance(q,Ref):
            c,dx,dy,k,kx,mx,my=q.a; r=m.make_(st,c); X=[p[0] for z in r['ss'] for p in z.p]; Y=[p[1] for z in r['ss'] for p in z.p]; cx,cy=min(X)+max(X),min(Y)+max(Y); f=H/m.HTL[st] if r['cls']=='SYM' else 1; f=1 if r['cls']=='SYM' else m.HTL[st]/H
            for z in r['ss']:
                P=[(((cx-x) if mx else x)*kx+dx*S_,((cy-y) if my else y)*k+dy*S_,w*k*(f if z.kind==0 else 1) if z.kind!=2 else w) for x,y,w in z.p]
                if z.kind==2 and mx!=my: P=P[::-1]
                out.append(m.S(P,z.kind,z.st,z.en,z.fl,z.ang))
        elif q[0]=='L':
            _,p,w,s,e,cl=q; W=w*S_/(H*.72)
            if len(p)==2: (a,b),(c,d)=p; p=[(a+(c-a)*i/8,b+(d-b)*i/8) for i in range(9)]
            n=len(p); W_=[W]*n
            if st=='W':      # the broad pen would make falling lines much heavier than rising ones
                for i in range(n):
                    a,b=p[max(0,i-1)],p[min(n-1,i+1)]; t=math.atan2(b[1]-a[1],b[0]-a[0])-math.radians(38); W_[i]=W*.72/min(1.,max(.55,abs(math.sin(t))))
            out.append(m.S([(x*S_,y*S_,v) for (x,y),v in zip(p,W_)],m.STROKE,s,e,m.CLOSED if cl else 0))
        elif q[0]=='F':
            p=[(x*S_,y*S_,1.) for x,y in q[1]]; out.append(m.S(p,m.FILL))
        else: out.append(m.S([(q[1]*S_,q[2]*S_,q[3]*S_)],m.DOT))
    return m.ink(out,cls)
def ccw(p): return p if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))>0 else p[::-1]
def o(code,*items): OWN[code]=lambda st,items=items: cook(st,items)
def ring(outer,inner): return F(*ccw(outer)),F(*ccw(inner)[::-1])
HO=lambda: ring(oval(.59,0,.62,.47,20),oval(.59,0,.47,.27,32))
# --- flats and sharps in threes
o(0xECC1,Ref(0xEA64,0),Ref(0xEA64,.30),Ref(0xEA64,.60)); o(0xECC2,Ref(0xEA66,0),Ref(0xEA67,.72))
o(0xE962,Ref(0xE939)); o(0xE4D7,L((0,.0),(.62,1.95),w=.075))
o(0xE63C,L(*[(.28+.17*math.sin(y*2*math.pi/.62),y) for y in [i*.0517 for i in range(0,73)]],w=.06))
# --- note heads of Henry Cowell and Conlon Nancarrow
o(0xEEA0,L(*[(x,.42*math.sin(x/1.3*2*math.pi)) for x in [i*1.3/40 for i in range(41)]],w=.085))
tri=[(0,-.5),(1.2,-.5),(.6,.55)]; sq=[(0,-.48),(1.1,-.48),(1.1,.48),(0,.48)]; dia=[(0,0),(.62,-.56),(1.24,0),(.62,.56)]; rec=[(0,-.36),(1.5,-.36),(1.5,.36),(0,.36)]; pent=[(.22,-.5),(1.0,-.5),(1.24,.12),(.61,.56),(-.02,.12)]; hexa=[(.3,-.5),(.95,-.5),(1.27,0),(.95,.5),(.3,.5),(-.02,0)]; trap=[(0,-.48),(1.3,-.48),(1.0,.48),(.3,.48)]
def inset(p,d):
    cx=sum(x for x,_ in p)/len(p); cy=sum(y for _,y in p)/len(p); return [(cx+(x-cx)*(1-d),cy+(y-cy)*(1-d)) for x,y in p]
for i,s in enumerate((tri,sq,dia,rec,pent,hexa,trap)):
    c=0xEEA1+3*i; wide=[(x*1.25,y) for x,y in s]; o(c,*ring(wide,inset(wide,.42))); o(c+1,*ring(s,inset(s,.30))); o(c+2,F(*ccw(s)))
# --- Swiss drumming
o(0xEE70,Ref(0xE0A4),L((-.42,-.42),(-.10,.42),w=.07)); o(0xEE71,Ref(0xE0A3),L((-.42,-.42),(-.10,.42),w=.07)); o(0xEE72,Ref(0xE0A4),L((-.62,-.42),(-.30,.42),w=.07),L((-.36,-.42),(-.04,.42),w=.07)); o(0xEE73,Ref(0xE0A3),L((-.62,-.42),(-.30,.42),w=.07),L((-.36,-.42),(-.04,.42),w=.07))
# --- bows that move along the string
def arr(x0,y0,x1,y1,h=.26,w=.06): a=math.atan2(y1-y0,x1-x0); return [L((x0,y0),(x1,y1),w=w)]+[L((x1,y1),(x1-h*math.cos(a+t),y1-h*math.sin(a+t)),w=w) for t in(.55,-.55)]
for i,(b,wd) in enumerate(((0xE610,1.28),(0xE612,.98))):
    o(0xEE80+i,Ref(b),*arr(wd/2,2.95,wd/2,2.25)); o(0xEE82+i,Ref(b),*arr(wd/2,2.25,wd/2,2.95)); o(0xEE84+i,Ref(b),L((-.1,2.35),(wd+.1,2.35)),L((-.1,2.62),(wd+.1,2.62)))
o(0xEE86,*arr(0,0,1.5,0),L((1.72,-.4),(1.72,.4))); o(0xEE87,*arr(1.5,0,0,0),L((1.72,-.4),(1.72,.4)))
cw=arc(.6,.6,.55,.55,60,-210); o(0xEE88,L(*cw),*arr(cw[-2][0],cw[-2][1],cw[-1][0]+.02,cw[-1][1]+.05,.24)[1:]); cc=[(1.2-x,y) for x,y in cw]; o(0xEE89,L(*cc),*arr(cc[-2][0],cc[-2][1],cc[-1][0]-.02,cc[-1][1]+.05,.24)[1:])
o(0xEE8A,L((0,0),(0,1)),L((.3,0),(.3,1)),L((.6,0),(.6,1)),*arr(.6,1.35,0,1.35)); o(0xEE8B,L((0,0),(0,1)),L((.3,0),(.3,1)),L((.6,0),(.6,1)),*arr(0,1.35,.6,1.35))
# --- ups and downs, Haba, tunings after the 29th partial
o(0xEE60,L((0,.0),(.32,.42),(.64,.0))); o(0xEE61,L((0,.42),(.32,.0),(.64,.42))); o(0xEE62,L((0,0),(.46,.26),(0,.52))); o(0xEE63,L((.46,0),(0,.26),(.46,.52)))
hu=[L((.10,-.9),(.10,.75)),L((.10,.75),(.42,.98),(.55,.62),w=.08)]; hd=[L((.10,-.75),(.10,.9)),L((.10,-.75),(.42,-.98),(.55,-.62),w=.08)]
def mv(it,dx): return [(q[0],[(x+dx,y) for x,y in q[1]],*q[2:]) for q in it]
o(0xEE64,*hu); o(0xEE65,Ref(0xE260,.72),*hu); o(0xEE66,Ref(0xE262,.72),*hu); o(0xEE67,*hd); o(0xEE68,Ref(0xE262,.72),*hd); o(0xEE69,Ref(0xE260,.72),*hd)
def pair(c,up,down): o(c,*down); o(c+1,*up)
flip=lambda it: [(q[0],[(x,-y) for x,y in q[1]],*q[2:]) if q[0] in 'LF' else ('D',q[1],-q[2],q[3]) for q in it]
u29=[L((.35,-.7),(.35,.7)),L((0,.30),(.35,.72),(.70,.30)),L((0,-.02),(.35,.38),(.70,-.02))]; u37=[L((.35,-.7),(.35,.7)),L((0,.30),(.35,.72)),L((.35,-.70),(.70,-.28))]; u41=[L((0,-.25),(.8,.25)),Dt(.4,.42,.09)]; u43=[L((0,-.25),(.8,.25)),L((.27,-.36),(.53,.36))]; u47=[L((.05,-.6),(.05,.6)),L((.05,.6),(.62,.18),(.05,-.1))]
for c,u in((0xEE50,u29),(0xEE52,u37),(0xEE54,u41),(0xEE56,u43),(0xEE58,u47)): pair(c,u,flip(u))
# --- the finest steps of Sagittal: minas and tinas are counted, up with rising strokes, down with falling ones
def tick(x,up,short=False): a,b=(0,.5) if not short else (.12,.38); return L((x,a),(x+.20*(b-a)/.5,b),w=.055) if up else L((x,b),(x+.20*(b-a)/.5,a),w=.055)
for i in range(2):
    for j,up in enumerate((1,0)): o(0xE3F4+2*i+j,*[L((.32*k,0 if up else .5),(.16+.32*k,.5 if up else 0),(.32+.32*k,0 if up else .5),w=.055) for k in range(i+1)])
for n in range(1,10):
    for j,up in enumerate((1,0)):
        c=0xE3F8+2*(n-1)+j; o(c,*[tick(.24*(k%5),up) if n<=5 else ('L',[(x,y*.8+(.62 if k<5 else -.05)) for x,y in tick(.24*(k%5),up)[1]],.055,1,1,False) for k in range(n)])
for j,up in enumerate((1,0)): o(0xE40A+j,Dt(.1,.38 if up else .12,.09))
# --- parentheses and brackets of tuplets
for c,r in {0xEF10:(0xE51A,0),0xEF11:(0xE51B,0),0xEF12:(0xE094,0),0xEF13:(0xE095,0)}.items(): o(c,Ref(r[0],0,.45 if c>0xEF11 else 0))
br=lambda x0,x1,sl: [L((x1+sl*1.8,1.85),(x0+sl*1.8,1.85),(x0,0),(x1,0),w=.05)]
o(0xEF14,*br(0,.32,.2)); o(0xEF15,*br(.32,0,.2)); o(0xEF16,*br(0,.32,0)); o(0xEF17,*br(.32,0,0))
# --- glyphs without ink: they steer layout programs
BLANK=[0xE07F,0xE09E,0xE09F,0xE0A5,0xE548,*range(0xE8E0,0xE8E8),*range(0xEB90,0xEBA0)]
# --- open arrows: in the printed picture the head lies so close to the shaft that a broad pen closes it (found in Fieldhand)
def openarrow(i,hw=.50,dp=.60,w=.115):
    t=math.radians(-45*i); R=lambda x,y:(x*math.cos(t)-y*math.sin(t),1+x*math.sin(t)+y*math.cos(t)); P=[R(0,-1.02),R(0,.90),R(-hw,1.02-dp),R(0,1.02),R(hw,1.02-dp)]; x0=min(p[0] for p in P)-.07; P=[(x-x0,y) for x,y in P]
    return L(P[0],P[1],w=w),L(P[2],P[3],w=w,e=0),L(P[4],P[3],w=w,e=0)
for i_ in range(8): o(0xEB70+i_,*openarrow(i_))
