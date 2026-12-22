"""kage.py - expands GlyphWiki KAGE data into brush strokes (1000 upem, y up)."""
import math, re, json, lzma
from skb import S, STROKE, PLAIN, NOLIM
class Dic:
    def __init__(s,path='/home/claude/w/src/gw/dump_newest_only.txt',only=None):
        s.d={}
        with open(path,encoding='utf8') as f:
            for l in f:
                p=l.split('|')
                if len(p)<3: continue
                n=p[0].strip()
                s.d[n.replace('\\@','@')]=p[2].strip()
        s.cache={}; s.miss=set(); s.inexact=set(); s.stamped=set()
        # GlyphWiki authors pin parts to a version ("u66b4-07@2"). The newest version of a part may be redrawn, renamed, or stamped with the big X of "do-not-use".
        # data/gw_pins.json.xz (made by gwpins.py from the full history) holds every pinned version that one of our characters needs, and the last version of vanished names.
        with lzma.open('/home/claude/w/data/gw_pins.json.xz','rt',encoding='utf8') as f: s.pin=json.load(f)
    def get(s,name,depth=0):
        """list of raw strokes [type,a2,a3,x1,y1,x2,y2,x3,y3,x4,y4] in the 200 grid"""
        if name in s.cache: return s.cache[name]
        data=s.pin.get(name) if '@' in name else s.d.get(name)
        if data is None: b=name.split('@')[0]; s.inexact|={name} if '@' in name else set(); data=s.d.get(b) or s.pin.get(b)
        if data is None: s.miss.add(name); return []
        if name.startswith('do-not-use'): s.stamped.add(name)
        s.cache[name]=[]  # cycle guard
        out=s.expand(data,depth); s.cache[name]=out; return out
    def expand(s,data,depth=0):
        out=[]
        if depth>24: return out
        for ln in data.split('$'):
            c=ln.split(':')
            try: t=int(float(c[0]))
            except ValueError: continue
            if t==99:
                if len(c)<8: continue
                def f(i,df=0):
                    try: return float(c[i])
                    except (IndexError,ValueError): return df
                out+=s.part(c[7],f(3),f(4),f(5),f(6),f(1),f(2),f(9),f(10),depth)
            else:
                v=[]
                for i in range(11):
                    try: v.append(float(c[i]))
                    except (IndexError,ValueError): v.append(0.0)
                out.append(v)
        return out
    def part(s,name,x1,y1,x2,y2,sx,sy,sx2,sy2,depth):
        tmp=s.get(name,depth+1)
        if not tmp: return []
        if sx!=0 or sy!=0:
            if sx>100: sx-=200
            else: sx2=0; sy2=0
        nX=[];nY=[]
        for v in tmp:
            if v[0]==0: continue
            k={1:2,2:3,3:3,4:3}.get(int(v[0])%100,4)      # 101, 103, 106 and 107 are strokes 1, 3, 6 and 7 with an option for serifs
            for i in range(k): nX.append(v[3+2*i]); nY.append(v[4+2*i])
        if not nX: return []
        mnx,mxx,mny,mxy=min(nX+[200]),max(nX+[0]),min(nY+[200]),max(nY+[0])
        out=[]
        for v in tmp:
            w=v[:3]
            for i in range(4):
                X,Y=v[3+2*i],v[4+2*i]
                if sx or sy: X=bend(X,mnx,sx2+100,mxx,sx+100); Y=bend(Y,mny,sy2+100,mxy,sy+100)
                w+= [x1+X*(x2-x1)/200,y1+Y*(y2-y1)/200]
            out.append(w)
        return out

def between(v,a,b,fa,fb):
    """the straight line through (a,fa) and (b,fb), read at v"""
    return v if a==b else (v-a)/(b-a)*(fb-fa)+fa
def bend(v,low,line,high,goal):
    """A part may ask for one line inside it to move while its two edges stay. Everything between an edge and that line stretches evenly."""
    return between(v,low,line,low,goal) if v<line else between(v,line,high,goal,high)
def quad(a,b,c,n): return [((1-t)**2*a[0]+2*(1-t)*t*b[0]+t*t*c[0],(1-t)**2*a[1]+2*(1-t)*t*b[1]+t*t*c[1]) for t in [i/n for i in range(n+1)]]
def cub(a,b,c,d,n): return [((1-t)**3*a[0]+3*(1-t)**2*t*b[0]+3*(1-t)*t*t*c[0]+t**3*d[0],(1-t)**3*a[1]+3*(1-t)**2*t*b[1]+3*(1-t)*t*t*c[1]+t**3*d[1]) for t in [i/n for i in range(n+1)]]
def norm(dx,dy):
    l=math.hypot(dx,dy) or 1; return dx/l,dy/l

def to_strokes(raw,sc=4.9,oy=838,ox=10):
    """raw KAGE -> [S]. Stroke endings follow the kind of ending the data asks for: stop, sweep, hook, dot."""
    # special type 0: mirror / rotate what has been drawn inside a box
    L=[]
    for v in raw:
        t=int(v[0])%100; a=int(v[1])%100; e=int(v[2])%100
        P=[(v[3+2*i],v[4+2*i]) for i in range(4)]
        if t==0:
            if v[1] in (97,98,99) or a in(97,98,99):
                bx0,by0=P[0]; bx1,by1=P[1]; mode=int(v[1]); r=int(v[2])
                for q in L:
                    if all(bx0-.5<=x<=bx1+.5 and by0-.5<=y<=by1+.5 for x,y in q['p']):
                        if mode==98: q['p']=[(bx0+bx1-x,y) for x,y in q['p']]
                        elif mode==97: q['p']=[(x,by0+by1-y) for x,y in q['p']]
                        elif mode==99 and r==1: q['p']=[(bx1-(y-by0),by0+(x-bx0)) for x,y in q['p']]
                        elif mode==99 and r==2: q['p']=[(bx0+bx1-x,by0+by1-y) for x,y in q['p']]
                        elif mode==99 and r==3: q['p']=[(bx0+(y-by0),by1-(x-bx0)) for x,y in q['p']]
            continue
        en=0; st=0; w=None
        if t==1:
            p=[P[0],P[1]]; 
            if e==4: dx,dy=norm(P[1][0]-P[0][0],P[1][1]-P[0][1]); x,y=P[1]; p=[P[0],(x,y-3),(x-3,y+1),(x-13,y-5)]
        elif t==2:
            p=quad(P[0],P[1],P[2],9)
            if e==7: en=2
            elif e in(4,): x,y=P[2]; p+= [(x-10,y-6)]
            elif e==5: x,y=P[2]; p+= [(x+1,y-11)]
            if a==7: st=2
        elif t in(3,4):
            r=11 if t==3 else 26
            A,Bp,Cp=P[0],P[1],P[2]
            u=norm(A[0]-Bp[0],A[1]-Bp[1]); v2=norm(Cp[0]-Bp[0],Cp[1]-Bp[1])
            la=math.hypot(A[0]-Bp[0],A[1]-Bp[1]); lb=math.hypot(Cp[0]-Bp[0],Cp[1]-Bp[1]); q=min(r,la*.5,lb*.5)
            s1=(Bp[0]+u[0]*q,Bp[1]+u[1]*q); s2=(Bp[0]+v2[0]*q,Bp[1]+v2[1]*q)
            p=[A]+quad(s1,Bp,s2,5)+[Cp]
            if e==5: x,y=Cp; p+= [(x+1,y-13)] if (v2[0]>=-.2) else [(x-4,y-12)]
            elif e==4: x,y=Cp; p+= [(x-11,y-6)]
        elif t==6:
            p=cub(P[0],P[1],P[2],P[3],11)
            if e==7: en=2
            elif e==4: x,y=P[3]; p+= [(x-10,y-6)]
            elif e==5: x,y=P[3]; p+= [(x+1,y-11)]
            if a==7: st=2
        elif t==7:
            p=[P[0]]+quad(P[1],P[2],P[3],9); en=2
        elif t==9:
            continue
        else: continue
        L.append({'p':p,'st':st,'en':en})
    out=[]
    for q in L:
        p=[(ox+x*sc,oy-y*sc,1.0) for x,y in q['p']]
        r=[p[0]]
        for z in p[1:]:
            if abs(z[0]-r[-1][0])+abs(z[1]-r[-1][1])>2: r.append(z)
        if len(r)<2: r=[r[0],(r[0][0]+8,r[0][1]-8,1.0)]
        out.append(S(r,STROKE,q['st'],q['en'],0))
    return out
