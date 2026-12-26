"""mus.py - ways to make a notation sign in the hand of a family: letters and numbers of its own (texts.py), or lines and shapes traced from the printed sign (mstore.py). 400 units to a staff space here; the font file gets 250."""
import mstore; from mstore import *; from names import *
import parts; from parts import *; from texts import TX
from proof import PR; from cov import *
SPC=400; HTL={'W':47,'R':68}; HSS={'W':42,'R':52}; HAND=os.environ.get('HAND','')
if HAND=='insular': HTL['W']=42
TRP='/tmp/mus/tr2.pkl' if os.path.exists('/tmp/mus/tr2.pkl') else '/tmp/mus/tr.pkl'
if os.path.exists(TRP): parts._tr.update(pickle.load(open(TRP,'rb')))
import split; parts._split=split.split_thin
WHERE=pickle.load(open(WS_+'/out/where.pkl','rb')) if os.path.exists((WS_:=os.environ.get('WS','/home/claude/w'))+'/out/where.pkl') else {}
def signpath(st,ch):
    """letter, or flat and sharp as lines"""
    q=F[st].glyph(ord(ch))
    if q is not None: return q
    cap=F[st].cap; from derive import Gl
    P=lambda *p,w=.8: S([(float(a),float(b),w) for a,b in p],STROKE)
    if ch=='♭': return Gl(300,[P((40,cap*1.05),(40,10)),P((40,200),(120,300),(215,270),(205,150),(40,10))])
    if ch=='♯': return Gl(380,[P((120,-40),(120,cap*1.0)),P((260,20),(260,cap*1.06)),P((20,cap*.28),(360,cap*.40)),P((20,cap*.62),(360,cap*.74))])
    if ch=='\uA76D': return Gl(260,[P((0,250),(80,335),(150,270),(120,90),(40,-110),(55,-235),(150,-250),(185,-150),(110,-70),(20,-95),w=.8)])
    c=ord(ch)
    if c in WHERE and WHERE[c][0]!='core':
        import struct,store; n,key=WHERE[c]; d=store.skb(n)[key]; hs=struct.unpack_from('<f',d,8)[0]; return Gl(struct.unpack_from('<f',d,12)[0],store.unpack(d)[1],hs if 0<hs<1.5 else 1)
    raise KeyError(ch)
def letters(st,s,o,x_prev=None,cut=False,cls='LAT'):
    """one piece of text -> strokes in units of the notation"""
    f=F[st]; x=0; ss=[]; gap=o.get('gap',0)
    for ch in s:
        q=signpath(st,ch); ss+=[S([(a+x,b,w*q.hs if z.kind==STROKE else w) for a,b,w in z.p],z.kind,z.st,z.en,z.fl,z.ang) for z in q.s]; x+=q.adv+gap
    ht=HTL[st]; X=[p[0] for z in ss for p in z.p]; Y=[p[1] for z in ss for p in z.p]; r0=ht*.72*(np.median([p[2] for z in ss if z.kind==STROKE for p in z.p] or [1])); bx0,by0,bx1,by1=min(X)-r0,min(Y)-r0,max(X)+r0,max(Y)+r0
    if 'box' in o: k=(o['box'][1]-o['box'][0])*SPC/(by1-by0); dy=o['box'][0]*SPC-by0*k
    else: k=(o['cap']*SPC/f.cap if 'cap' in o else o['xh']*SPC/f.xh); dy=o.get('y',0)*SPC
    kx=k
    if 'maxw' in o and (bx1-bx0)*k>o['maxw']*SPC: kx=o['maxw']*SPC/(bx1-bx0)
    sl=o.get('sl',0); w=o.get('w',1)*k*(1.12 if HAND=='insular' else 1)
    if st=='R': w=min(o.get('w',1),1.05)*k*(.64 if 'maxw' in o else .80 if cls=='SYM' else .95)
    mx,my=(bx0+bx1)/2,(by0+by1)/2
    if 'mid' in o: dx=o['mid']*SPC-mx*kx
    elif 'after' in o: dx=x_prev+o['after']*SPC-bx0*kx
    else: dx=o.get('x',0)*SPC-bx0*kx
    if 'maxw' in o and kx<k and 'box' in o: dy+=0
    out=[]
    for z in ss:
        P=[]
        for a,b,v in z.p:
            if o.get('rot'): a,b=2*mx-a,2*my-b
            if o.get('mir'): a=2*mx-a
            a,b=a*kx+dx,b*k+dy; a+=sl*b if sl else 0
            P.append((a,b,v*w if z.kind==STROKE else v*k if z.kind in(DOT,CUT,HAIR) else v))
        if (o.get('mir')) and z.kind==FILL: P=P[::-1]
        out.append(S(P,z.kind,z.st,z.en,z.fl,z.ang))
    if cut:      # white letters in a black head: a plain line of even width
        r=max(17.,ht*.62*w*.9); new=[]
        for z in out:
            if z.kind==STROKE: P=[(a,b,r) for a,b,_ in z.p]; P=P+[P[0]] if z.fl&CLOSED else P; new.append(S(dense2(P),CUT))
            elif z.kind==DOT: a,b,v=z.p[0]; new.append(S([(a,b,v),(a+3,b,v)],CUT))
        out=new
    elif cls=='SYM':
        for z in out:
            if z.kind==STROKE: z.p=[(a,b,v*ht/HSS[st]) for a,b,v in z.p]
    return out,bx1*kx+dx
def dense2(p,step=12):
    o=[p[0]]
    for a,b in zip(p,p[1:]):
        n=max(1,int(math.dist(a[:2],b[:2])/step)); o+=[(a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n,a[2]) for j in range(1,n+1)]
    return o
_mp=cstore.pic; FRAME={}; HEADLESS={0xE204+i:0xE1F0+i for i in range(7)}
def fpic(c,clean=True):
    if c in HEADLESS:      # the text notes without their heads
        m=_mp(HEADLESS[c]).copy(); top=np.nonzero(m.any(1))[0][0]; xs=np.nonzero(m[top+3])[0]; x0=xs[0]; y=int(1200-.95*160); m[y:,:x0]=False; m[y:,x0+int(.16*160):]=False; import cv2; n,L_,q,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); return L_==1+int(np.argmax(q[1:,4]))
    if c in FRAME:
        import cv2; c0,kind=FRAME[c]; m=_mp(c0); n,L,q,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); m=L==1+int(np.argmax(q[1:,2]*q[1:,3])); return hole_filled(m) if kind=='fill' else m
    return _mp(c)
def hole_filled(m):
    from scipy.ndimage import binary_fill_holes
    return binary_fill_holes(m)
for m_ in (parts,cstore,tracer_ if False else __import__('tracer')): m_.pic=fpic
FRAME.update({0x110000+c0*2+(k=='fill'):(c0,k) for c0,k in {v['f'] for v in TX.values() if 'f' in v}})
def shift(ss,dx): return [S([(x+dx,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
def traced_(st,c):
    r=sign(st,c,cls='SYM',fit=(1.,1.)); c0=FRAME[c][0] if c in FRAME else HEADLESS.get(c,c); r['ss']=shift(r['ss'],-orig(c0))
    if st=='R':      # Ringmend's pen would make every line 1.7 times as thick as printed, and fill the small openings
        for q in r['ss']:
            if q.kind==STROKE: q.p=[(x,y,w*.67) for x,y,w in q.p]
    return r
rg_=lambda *a: [c for x in a for c in (range(x[0],x[1]+1) if isinstance(x,tuple) else [x])]
# whole shapes: waves whose ends must meet, rings, small print
SOLID=set(rg_((0xEAA0,0xEAB3),(0xEACD,0xEAEF),0xE541,0xE993,0xE9A1,0xE9D2,0xE9D3,0xED2D,0xE85A,0xEC61,0xE585,0xE586,(0xE5D1,0xE5D3),0xE64B,0xE1B6,(0xE680,0xE683),0xEA7B,0xE0AA))
# lines that programs set side by side: straight, without the pen's edge. The dots beside them stay dots
FLAT=set(rg_((0xE010,0xE024),(0xE030,0xE036),0xE038,0xE039,(0xE040,0xE042),0xE04C,0xE04D,(0xE1F7,0xE1FB),(0xE4EE,0xE4F1),(0xE8F0,0xE8F6),(0xEBA0,0xEBA5),0xE210,0xE93E,0xE93F,(0xE9B4,0xE9B8),(0xE9BD,0xE9C1),0xE925,(0xEAF4,0xEB03),(0xEAB7,0xEAB9)))
def flat_(st,c):
    """straight pieces of the printed sign, as they are; the round ones apart"""
    import cv2; m=_mp(c); n,L,q,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); P=[]; rest=np.zeros_like(m); k=1/cstore.K; X=lambda v:v*k-orig(c); Y=lambda v:(1200-v)*k
    for i in range(1,n):
        x,y,w,h,a=q[i]
        if a>.97*w*h and max(w,h)>1.6*min(w,h): P.append([(X(x),Y(y+h)),(X(x+w),Y(y+h)),(X(x+w),Y(y)),(X(x),Y(y))])
        elif max(w,h)<100 and max(w,h)<1.3*min(w,h): rest|=L==i
        else:
            cs,hi=cv2.findContours((L==i).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
            for z,t in zip(cs,hi[0]):
                z=cv2.approxPolyDP(z,1.2,True)[:,0,:]; p=[(X(u+(u>x+w/2)),Y(v+(v>y+h/2))) for u,v in z]; s=sum(a_[0]*b_[1]-b_[0]*a_[1] for a_,b_ in zip(p,p[1:]+p[:1])); P.append(p if (s>0)==(t[3]<0) else p[::-1])
    dots=[]
    n,L,q,ce=cv2.connectedComponentsWithStats(rest.astype(np.uint8),connectivity=8)
    for i in range(1,n): dots.append(S([(X(ce[i][0]),Y(ce[i][1]),math.sqrt(q[i][4]/math.pi)*k*(.94 if st=='W' else 1.04))],DOT))
    return P,dots
def asoutline(P):
    r=Outline(); r.x=np.array([p[0] for z in P for p in z]).round().astype(np.int32); r.y=np.array([p[1] for z in P for p in z]).round().astype(np.int32); r.on=np.ones(len(r.x),np.uint8); r.ends=np.cumsum([len(z) for z in P])-1; r.adv=1000; r.dx=r.dy=None; return r
def bar(st,l,cls='SYM'): x0,y0,x1,y1,h=l; w=h*SPC/((HTL if cls=='LAT' else HSS)[st]*.72); return S([(x0*SPC+(x1-x0)*SPC*i/6,y0*SPC+(y1-y0)*SPC*i/6,w) for i in range(7)],STROKE,1,1)
W1={'goth':1.4,'insular':1.3,'':1.2}[HAND]; WMIN={'goth':1.2,'insular':1.15,'':.95}[HAND]      # how much heavier our pens write than Fieldhand's, and the thinnest line
def handlines(st,c):
    """a sign as a person writes it who copies music by hand: lines from Fieldhand (hand/mhand.py, mhand2.py), our pen, our letters"""
    global _H
    if '_H' not in globals():
        d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'hand'); d in sys.path or sys.path.append(d); import mhand,mhand2; _H=(mhand.P,mhand2.TX2)
    P,TX2=_H
    if c not in P or os.environ.get('TRACED'): return None
    from skb import parse; k=SPC/100; ss=[]
    for q in parse(P[c][0]) if P[c][0] else []: ss.append(S([(x*k,y*k,w*k if q.kind==DOT else max(WMIN,w*W1)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang))
    x=None
    for s,o in TX2.get(c,()): q,x=letters(st,s,o,x,False,'SYM'); ss+=q
    return ink(ss,'SYM') if ss else None
def exact(c): return 0xE000<=c<=0xE04F or 0xE1F0<=c<=0xE21F or 0xE4D8<=c<=0xE4DF      # brackets, staves, bar lines, beams, stems: they have to meet
def make(st,c):
    """code -> record with strokes, in units of the notation, origin at 0"""
    r=handlines(st,c)
    if r: return r
    r=make_(st,c)
    if not exact(c) and not os.environ.get('TRACED'):
        '/home/claude/w/pua/written' in sys.path or sys.path.append('/home/claude/w/pua/written'); import written
        if not r.get('flat') and written.big(r['ss']): r=dict(r); r['ss']=written.rewrite(r['ss'],c,st,.8)
    return r
def make_(st,c):
    """the same, before the hand has gone over it"""
    if c in TX:
        t=TX[c]; fr=t.get('f'); cls='SYM' if fr else 'LAT'; ss=[]; x=None
        if fr: ss+=traced_(st,0x110000+fr[0]*2+(fr[1]=='fill'))['ss']
        for s,o in t['p']: q,x=letters(st,s,o,x,t.get('cut',False),cls); ss+=q
        ss+=[bar(st,l,cls) for l in t.get('l',())]
        if 'lw' in t:
            X=[p[0]/SPC for q in ss for p in q.p]; u,v=min(X)-.05,max(X)+.05; ss+=[bar(st,(u+(v-u)*a,b,u+(v-u)*c_,d,e),cls) for a,b,c_,d,e in t['lw']]
        return ink(ss,cls)
    import drawn
    if c in drawn.OWN: return drawn.OWN[c](st)
    if c in FLAT:
        P,d=flat_(st,c); r=ink(d,'SYM'); r['flat']=P; return r
    if c in SOLID:
        if (c,'solid') not in SO: SO[c,'solid']=split.poly(_mp(c))
        return ink([S([(x-orig(c),y,1.) for x,y,_ in p],FILL) for p in SO[c,'solid']],'SYM')
    return traced_(st,c)
SO={}
def plain(st,ss,lim=17,small=False):
    """Ringmend's bands would cut thin lines and small dots to pieces"""
    if st!='R': return ss
    for q in ss:
        if q.kind==STROKE and np.mean([p[2] for p in q.p])*HSS[st]<lim or q.kind==DOT and q.p[0][2]<lim: q.fl|=PLAIN
        if q.kind==FILL: X,Y,_=zip(*q.p); q.fl|=PLAIN if min(max(X)-min(X),max(Y)-min(Y))<90 else 0
    return ss
def inks(st,R,tag='mu'):
    by={}; out={}
    for c,r in R.items():
        if r['ss']: by.setdefault(r['cls'],[]).append(pack(c,plain(st,r['ss']),r['adv'] or 1000,r['hs']))
    for cls,rs in by.items(): out.update(run(st,rs,PR[cls+st]+(' SPLAT=0' if st=='W' else '')+(' R=12.5' if st=='W' and cls=='SYM' else '')+' AXIS=0',f'/tmp/{tag}{st}{cls}{HAND}{os.getpid()}'))
    sys.path.append('/home/claude/w/code'); from tame import tame
    for c,q in out.items():
        x,y=q.x.astype(float),q.y.astype(float); on=(np.asarray(q.on)&1).astype(bool)
        for _ in range(3):
            if not tame(x,y,on,q.ends): break
        q.x=np.rint(x).astype(np.int32); q.y=np.rint(y).astype(np.int32)
    for c,r in R.items():
        if r.get('flat'): o=asoutline(r['flat']); out[c]=join(o,out[c]) if c in out else o
    return out
