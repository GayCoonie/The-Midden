"""skb.py - recipes, stroke packing, outline reading and previews for the Critter Brush Engine."""
import struct, math, re, subprocess, os, zlib
import numpy as np
STROKE,DOT,FILL,CUT,HAIR=0,1,2,3,4
CLOSED,CONS,CONE,PLAIN,NOLIM,NEWGRP,THIN,RAW=1,2,4,8,16,32,64,128

class S:
    """one stroke: pts = [(x,y,w)...]"""
    __slots__=('kind','st','en','fl','ang','p')
    def __init__(s,p,kind=0,st=0,en=0,fl=0,ang=999.0): s.p=p; s.kind=kind; s.st=st; s.en=en; s.fl=fl; s.ang=ang
    def map(s,f): return S([(*f(x,y),w) for x,y,w in s.p],s.kind,s.st,s.en,s.fl,s.ang)

def crom(P,step=9.0):
    """centripetal Catmull-Rom through P=[(x,y,w,corner)]; corners split the curve"""
    out=[]; n=len(P)
    segs=[]; a=0
    for i in range(1,n):
        if P[i][3] or i==n-1: segs.append(P[a:i+1]); a=i
    for sg in segs:
        m=len(sg)
        if m==2:
            q=[sg[0][:3],sg[1][:3]]
        else:
            q=[]
            pts=[(2*sg[0][0]-sg[1][0],2*sg[0][1]-sg[1][1],sg[0][2])]+[p[:3] for p in sg]+[(2*sg[-1][0]-sg[-2][0],2*sg[-1][1]-sg[-2][1],sg[-1][2])]
            for i in range(1,m):
                p0,p1,p2,p3=pts[i-1],pts[i],pts[i+1],pts[i+2]
                d=lambda a,b: max(1e-3,math.hypot(a[0]-b[0],a[1]-b[1])**0.5)
                t0=0;t1=d(p0,p1);t2=t1+d(p1,p2);t3=t2+d(p2,p3)
                k=max(2,int(math.hypot(p1[0]-p2[0],p1[1]-p2[1])/step)+1)
                for j in range(k+(i==m-1)):
                    t=t1+(t2-t1)*j/k
                    r=[]
                    for c in (0,1):
                        a1=(t1-t)/(t1-t0)*p0[c]+(t-t0)/(t1-t0)*p1[c]; a2=(t2-t)/(t2-t1)*p1[c]+(t-t1)/(t2-t1)*p2[c]; a3=(t3-t)/(t3-t2)*p2[c]+(t-t2)/(t3-t2)*p3[c]
                        b1=(t2-t)/(t2-t0)*a1+(t-t0)/(t2-t0)*a2; b2=(t3-t)/(t3-t1)*a2+(t-t1)/(t3-t1)*a3
                        r.append((t2-t)/(t2-t1)*b1+(t-t1)/(t2-t1)*b2)
                    r.append(p1[2]+(p2[2]-p1[2])*j/k); q.append(tuple(r))
        if out: q=q[1:]
        out+=q
    return out

def closed_crom(P,step=9.0):
    n=len(P); ext=[P[-2],P[-1]]+list(P)+[P[0],P[1],P[2]]
    ext=[(a,b,c,0) for a,b,c,_ in ext]
    full=crom(ext,step)
    # cut between first and last true point
    def near(pt,rng):
        best=min(rng,key=lambda i:(full[i][0]-pt[0])**2+(full[i][1]-pt[1])**2); return best
    m=len(full); a=near(P[0],range(0,m//2)); b=near(P[0],range(m//2,m))
    return full[a:b]

NUM=r'-?\d+(?:\.\d+)?'
def parse(rec):
    """recipe text -> [S]. strokes split by ';'. '~' smooth, 'o' dot x,y,r ; options in [..]:
    sN start type, eN end type, p plain, c closed, aDEG nib angle, t thin, n no limiter, r raw, wN width, x cut, h hair, f fill"""
    out=[]
    for part in rec.replace('\n',';').split(';'):
        part=part.strip()
        if not part or part[0]=='#': continue
        st=en=0; fl=0; ang=999.0; ww=1.0; kind=STROKE
        m=re.match(r'\[([^\]]*)\]\s*',part)
        if m:
            for o in m[1].split():
                k=o[0]; v=o[1:]
                if k=='s': st=int(v)
                elif k=='e': en=int(v)
                elif k=='p': fl|=PLAIN
                elif k=='c': fl|=CLOSED
                elif k=='a': ang=float(v)
                elif k=='t': fl|=THIN
                elif k=='n': fl|=NOLIM
                elif k=='r': fl|=RAW
                elif k=='w': ww=float(v)
                elif k=='x': kind=CUT
                elif k=='h': kind=HAIR
                elif k=='f': kind=FILL; fl|=NEWGRP
                elif k=='F': kind=FILL
            part=part[m.end():]
        if part[0]=='o':
            v=[float(z) for z in re.findall(NUM,part[1:])]
            for i in range(0,len(v),3): out.append(S([(v[i],v[i+1],v[i+2]),(v[i]+3,v[i+1],v[i+2])],CUT,fl=fl) if kind==CUT else S([(v[i],v[i+1],v[i+2])],DOT,fl=fl))
            continue
        smooth=part[0]=='~'
        if smooth: part=part[1:]
        P=[]
        for tok in part.split():
            c=tok.endswith('!'); tok=tok.rstrip('!'); v=[float(z) for z in tok.split(',')]
            P.append((v[0],v[1],(v[2] if len(v)>2 else 1.0)*ww,c))
        if kind==FILL and smooth:
            if any(p[3] for p in P): q=crom(P+[(*P[0][:3],True)])
            else: q=closed_crom(P)
        elif fl&CLOSED and smooth: q=closed_crom(P)
        elif smooth: q=crom(P)
        else: q=[p[:3] for p in P]
        out.append(S(q,kind,st,en,fl,ang))
    return out

def densify(p,step=10):
    out=[p[0]]
    for a,b in zip(p,p[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1]); k=max(1,int(d/step))
        for j in range(1,k+1): t=j/k; out.append(tuple(a[i]+(b[i]-a[i])*t for i in range(3)))
    return out

def pack(key,strokes,adv,hs=1.0,seed=None,fine=0):
    if seed is None: seed=key*2654435761&0xffffffff
    b=[struct.pack('<IIffHH',key,seed,hs,float(adv),1 if fine else 0,len(strokes))]
    for s in strokes:
        a=np.asarray(s.p,dtype='<f4').reshape(-1,3)
        b.append(struct.pack('<BBBBHf',s.kind,s.st,s.en,s.fl,len(a),s.ang)); b.append(a.tobytes())
    return b''.join(b)

def write_skb(path,recs):
    with open(path,'wb') as f:
        f.write(b'SKB1'+struct.pack('<I',len(recs)))
        for r in recs: f.write(r)

def run(style,recs,params='',tmp='/tmp/bt',exe='/home/claude/w/code/brush'):
    write_skb(tmp+'.skb',recs)
    subprocess.run([exe,style,tmp+'.skb',tmp+'.oub']+params.split(),check=True)
    return dict(read_oub(tmp+'.oub'))

class G:
    __slots__=('key','adv','bbox','ends','on','x','y','dx','dy')
def read_oub(path):
    d=open(path,'rb').read(); n=struct.unpack_from('<I',d,4)[0]; o=8
    for _ in range(n):
        g=G(); g.key,g.adv,a,b,c,e,nc,npt,ax=struct.unpack_from('<IhhhhhHHh',d,o); o+=20; g.bbox=(a,b,c,e)
        g.ends=np.frombuffer(d,'<u2',nc,o); o+=2*nc; g.on=np.frombuffer(d,'u1',npt,o); o+=npt
        g.x=np.frombuffer(d,'<i2',npt,o); o+=2*npt; g.y=np.frombuffer(d,'<i2',npt,o); o+=2*npt
        if ax>0: g.dx=np.frombuffer(d,'<i2',npt,o); o+=2*npt; g.dy=np.frombuffer(d,'<i2',npt,o); o+=2*npt
        else: g.dx=g.dy=None
        yield g.key,g

def cpath(cr,g,ox,oy,sc,t=0.0):
    a=0
    X=g.x+(g.dx*t if t and g.dx is not None else 0); Y=g.y+(g.dy*t if t and g.dy is not None else 0)
    for e in g.ends:
        e=int(e); idx=range(a,e+1); n=e-a+1
        P=[(ox+X[i]*sc,oy-Y[i]*sc,g.on[i]) for i in idx]; a=e+1
        if n<2: continue
        s=next((k for k in range(n) if P[k][2]),None)
        if s is None:
            m=((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2); start=m; seq=P
        else: start=P[s][:2]; seq=P[s+1:]+P[:s]
        cr.move_to(*start); cur=start; i=0; L=len(seq)
        while i<L:
            p=seq[i]
            if p[2]: cr.line_to(p[0],p[1]); cur=p[:2]; i+=1
            else:
                q=seq[i+1] if i+1<L else (start[0],start[1],1)
                if q[2]: en=q[:2]; i+=2
                else: en=((p[0]+q[0])/2,(p[1]+q[1])/2); i+=1
                cr.curve_to(cur[0]+2/3*(p[0]-cur[0]),cur[1]+2/3*(p[1]-cur[1]),en[0]+2/3*(p[0]-en[0]),en[1]+2/3*(p[1]-en[1]),en[0],en[1]); cur=en
        cr.close_path()

def sheet(lines,path,size=90,w=1400,lead=1.35,bg=(1,1,1),fg=(0,0,0),t=0.0,margin=24):
    """lines: list of (list of G) ; each drawn as a run of glyphs"""
    import cairocffi as cairo
    H=int(margin*2+len(lines)*size*lead); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,H); cr=cairo.Context(sf); cr.set_source_rgb(*bg); cr.paint(); cr.set_source_rgb(*fg); cr.set_fill_rule(cairo.FILL_RULE_WINDING)
    y=margin+size*0.95
    for ln in lines:
        x=margin; sc=size/1000
        for g in ln:
            if g is None: x+=size*0.25; continue
            cpath(cr,g,x,y,sc,t); cr.fill(); x+=g.adv*sc
        y+=size*lead
    __import__('os').makedirs(__import__('os').path.dirname(path) or '.',exist_ok=True); sf.write_to_png(path)
