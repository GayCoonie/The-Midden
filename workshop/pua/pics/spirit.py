"""spirit.py - signs of faiths, crosses, knots and the Slavic divine symbols (FF300-FF333, parts of FF0xx). Their shape is their meaning, so they follow the known shape"""
import math
from shapely.geometry import LineString,Polygon,Point,LinearRing,box
from shapely.ops import unary_union,substring
from shapely import affinity
from kit import *
from games import ring,star,P_
D={}
def rt(v,a,cx=50,cy=50): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return [z for x,y in zip(v[::2],v[1::2]) for z in(cx+(x-cx)*c-(y-cy)*s,cy+(x-cx)*s+(y-cy)*c)]
def f_(v): return ' '.join(f'{z:.2f}' for z in v)
def N(s): return [float(z) for z in s.split()]
def rot(op,s,n=4,c=(50,50)): return ';'.join(f'{op} {f_(rt(N(s),360/n*i,*c))}' for i in range(n))
def mir(op,s): v=N(s); return f'{op} {f_(v)};{op} '+f_([z if i%2 else 100-z for i,z in enumerate(v)])
def put(t,s=90,x=50,y=50): return place(scene(t) if isinstance(t,str) else t,x,y,s)
def arc(cx,cy,r,a,b,n=24): return [(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cy-r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def arc3(p,q,r,n=30):
    ax,ay=p;bx,by=q;cx,cy=r; d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by)); A,B,C=ax*ax+ay*ay,bx*bx+by*by,cx*cx+cy*cy
    ux,uy=(A*(by-cy)+B*(cy-ay)+C*(ay-by))/d,(A*(cx-bx)+B*(ax-cx)+C*(bx-ax))/d; R=math.hypot(ax-ux,ay-uy); t=[math.degrees(math.atan2(uy-y,x-ux)) for x,y in(p,q,r)]
    b=(t[1]-t[0])%360; c=(t[2]-t[0])%360
    if b>c: c-=360
    return arc(ux,uy,R,t[0],t[0]+c,n)
def weave(paths,w,gap=2.4,first=1,cap=2,join=2,col='k'):
    """bands that go over and under each other in turn. paths: (points, closed)"""
    L=[LineString([*p,p[0]] if cl else p) for p,cl in paths]; X=[]
    for i,A in enumerate(L):
        a=list(A.coords); sa=[LineString(a[m:m+2]) for m in range(len(a)-1)]; ca=[0]
        for z in sa: ca.append(ca[-1]+z.length)
        for j in range(i,len(L)):
            b=list(L[j].coords); sb=[LineString(b[m:m+2]) for m in range(len(b)-1)]; cb=[0]
            for z in sb: cb.append(cb[-1]+z.length)
            for m,u in enumerate(sa):
                for n,v in enumerate(sb):
                    if i==j and (n<=m+1 or (m==0 and n==len(sb)-1 and paths[i][1])): continue
                    if not u.intersects(v): continue
                    q=u.intersection(v)
                    if q.geom_type!='Point': continue
                    e=(i,ca[m]+Point(a[m]).distance(q),j,cb[n]+Point(b[n]).distance(q),q)
                    if not any(o[4].distance(q)<.4 for o in X): X.append(e)
    S={}  # crossing -> True if the first strand lies above
    on={i:sorted([(x[1],k,0) for k,x in enumerate(X) if x[0]==i]+[(x[3],k,1) for k,x in enumerate(X) if x[2]==i]) for i in range(len(L))}
    nb={k:[] for k in range(len(X))}
    for i,o in on.items():
        if len(o)<2: continue
        for (t,k,s),(t2,k2,s2) in zip(o,o[1:]+(o[:1] if paths[i][1] else [])):
            if k!=k2: nb[k].append((k2,s==s2)); nb[k2].append((k,s==s2))
    for k0 in range(len(X)):
        if k0 in S: continue
        S[k0]=bool(first); q=[k0]
        while q:
            k=q.pop()
            for k2,flip in nb[k]:
                if k2 not in S: S[k2]=S[k]!=flip; q.append(k2)
    B=[(LinearRing(p) if cl else LineString(p)).buffer(w/2,cap_style=cap,join_style=join,mitre_limit=4) for p,cl in paths]
    def piece(i,t,h):
        T=L[i].length
        if paths[i][1] and (t-h<0 or t+h>T): c=[L[i].interpolate((t-h+2*h*m/12)%T) for m in range(13)]; return LineString([(p.x,p.y) for p in c])
        return substring(L[i],max(0,t-h),min(T,t+h))
    for k,(i,t,j,u,q) in enumerate(X):
        (o,to),(d,td)=((i,t),(j,u)) if S[k] else ((j,u),(i,t)); cut=piece(o,to,w*1.5).buffer(w/2+gap,cap_style=2); low=piece(d,td,w*1.5).buffer(w/2+.3,cap_style=2)
        B[d]=B[d].difference(cut.intersection(low).difference(piece(o,to,w*1.5).buffer(w/2-.01,cap_style=2) if o==d else Point(-99,-99).buffer(.1)))
    return [shape(unary_union(B),col)]
def pk(*v,**k): return [*v]
def band(p,w,cl=False,cap=2,join=2): return (LinearRing(p) if cl else LineString(p)).buffer(w/2,cap_style=cap,join_style=join)
def pts(s): v=N(s); return list(zip(v[::2],v[1::2]))
def ringarc(cx,cy,r,w): return Point(cx,cy).buffer(r+w/2,quad_segs=16).difference(Point(cx,cy).buffer(r-w/2,quad_segs=16))
S={}
S[0xFF300]=put(rot('k p','52.4 40 52.4 13 67 1 67 28')+';'+rot('k p','47.6 40 47.6 13 33 1 33 28'),94)
S[0xFF301]=put(rot('k8 l','50 50 50 4 4 4 4 34 34 34 34 19 19 19'),92)
S[0xFF302]=scene('k9 c 50 50 41;'+rot('k7 l','50 50 91 50',6)); S[0xFF320]=scene('k9 c 50 50 41;'+rot('k7 l','50 50 50 9',6))
hx=ring(6,42)
S[0xFF303]=scene('k4.6 p '+P_(hx)+';'+rot('k4.6 l','50 50 50 8',6))
S[0xFF304]=scene('k4.6 p '+P_(ring(6,38))+';'+rot('k4.6 l','50 50 50 12',6)+';'+';'.join(f'wk4 c {x:.1f} {y:.1f} 7' for x,y in ring(6,38))+';wk4 c 50 50 7')
S[0xFF305]=scene('k p '+P_(ring(6,41))+';'+rot('w4.4 l','50 50 50 8',6)+';'+';'.join(f'w c {x:.1f} {y:.1f} 9.4;k c {x:.1f} {y:.1f} 6.4' for x,y in ring(6,38))+';w c 50 50 10;k c 50 50 7')
S[0xFF306]=put(rot('k9 l','50 50 50 27 94 27 94 2')+';'+rot('k9 l','73 27 73 5 46 5'),92)
S[0xFF307]=put('k5 l 50 14 50 86;k5 l 14 50 86 50;'+rot('k5 l','20 13 80 13')+';'+';'.join(rot('k4.6 l',f'{x} 13 {x} 1') for x in(22,36,50,64,78)),92)
S[0xFF308]=put(mir('k6.4 l','25 20 41 4.5 86.5 50 41 95.5 25 80')+';'+mir('k6.4 l','2 44 18 27.5 57 66')+';'+mir('k6.4 l','2 57 18 73 57 34'),94)
S[0xFF309]=scene('k5 l 4 43 96 43;'+mir('k5 l','4 43 18 60')+';k5.4 p 50 10 60 25 50 40 40 25;'+mir('k5.4 l','30 9 17 25 28 42')+';'+mir('k5.4 l','27 43 61 90 70 77'))
S[0xFF30A]=scene('k7 p 50 5 62 17 50 29 38 17;'+mir('k7 l','50 47 29 26 15.5 39 29 52 36 45')+';'+mir('k7 l','50 46 31 65 31 96')+';k7 d M42.5 96 V73 C42.5 63 57.5 63 57.5 73 V96')
S[0xFF30B]=scene('k p 50 2 65 16 50 30 35 16;w p 50 11 55 16 50 21 45 16;'+mir('k p','50 29 65 29 65 39.5 75 29.5 89 43 83.5 48.5 78.5 43.5 73 49 90 65.5 81 75 50 75')+';'+mir('w p','43 36 49 36 43 56')+';'+mir('k6.6 l','77 74 86 84.5 73 97')+';'+mir('k6.6 l','60 74 69 84.5 56.6 97')+';k3.4 p 50 79 55 84.5 50 90 45 84.5')
S[0xFF30C]=put('k10 p 50 8 65 23 50 38 35 23;k10 p 50 62 65 77 50 92 35 77;'+mir('k10 l','50 61.5 23 34.5 7.7 50 23 65.5 29 59.5'),94)
S[0xFF30D]=scene('k10 p 50 6 65 21 50 36 35 21;k p 23 28 50 55 77 28 77 86 66 86 66 70 55 70 55 98 45 98 45 70 34 70 34 86 23 86;k p 12 60 88 60 88 70 12 70;'+mir('w p','35 51 42 59 35 59'))
S[0xFF30E]=scene('k11 l 80 27 61 8 19 50 61 92 80 73')
S[0xFF30F]=put('k p 25 0 36 0 36 20 55 3 55 80 75 63 75 100 64 100 64 80 45 97 45 20 25 37;k8 c 50 50 16.5',92)
S[0xFF310]=scene(rot('k8.6 q','50 50 43 38 44 22 60 9 86 14')+';'+rot('k c','86 14')[:0]+';'.join(f'k c {f_(rt([86,14],90*i))} 8.6' for i in range(4)))
def loop(cx,cy,r,a,b): return arc(cx,cy,r,a,b,16)
q=math.sqrt(.5)
kl=[(38,16),*loop(21,21,15.4,45,225),(50,71.8),(74.4,47.4)]
S[0xFF311]=put([shape(unary_union([band([tuple(rt([*p],90*i)) for p in kl[:-2]]+[tuple(rt([*p],90*i)) for p in kl[-2:-1]],11) for i in range(4)]),'k')],92)
S[0xFF312]=put('k8.4 p 50 8 92 50 50 92 8 50'[:0]+mir('k8.4 l','14 2 64 52 50 66')+';'+mir('k8.4 l','14 98 64 48 50 34')+';'+mir('k8.4 l','50 7 7 50 50 93'),94)
S[0xFF313]=put(weave([([*loop(21,21,15.5,45,225),*loop(79,79,15.5,225,405)],True),([*loop(79,21,15.5,-45,135),*loop(21,79,15.5,135,315)],True),([(50,6),(94,50),(50,94),(6,50)],True)],9.4,1.8),94)
S[0xFF314]=scene('k10 l 10 10 90 90;k10 l 90 10 10 90;'+rot('k10 l','9 31 31 9'))
S[0xFF315]=put(rot('k7 p','50 5 65 20 50 35 35 20')+';'+rot('k7 l','50 50 23 23'),94)
S[0xFF316]=scene('k8 p 8 18 92 18 50 82;k7 l 50 18 50 80;k7 l 24 37 76 37')
S[0xFF317]=scene('k8 p 50 5 61 16 50 27 39 16;k10 l 50 56 50 96;'+mir('k10 l','50 60 24 34')+';'+mir('k9 l','19 50 37 32'))
S[0xFF318]=scene(rot('k9 l','50 50 80 24 70 14 57 9 43 9 30 14'))
S[0xFF319]=put('k10 l 5 5 50 5 50 95 95 95;k10 l 2 50 98 50;k R 85 0 15 15;k R 0 85 15 15',92)
S[0xFF31A]=scene('k7 c 50 50 37;k7 c 50 50 25;'+rot('k5.4 l','50 50 50 50',1)[:0]+';'.join(f'k5 l {50+38*c:.1f} {50+38*s:.1f} {50+45*c:.1f} {50+45*s:.1f}' for c,s in((math.cos(a),math.sin(a)) for a in(i*math.pi/9 for i in range(18))))+';'+';'.join(f'k3 l {50+25*c:.1f} {50+25*s:.1f} {50+17.6*c:.1f} {50+17.6*s:.1f}' for c,s in((math.cos(a),math.sin(a)) for a in(i*math.pi/8 for i in range(16)))))
S[0xFF31B]=put(rot('k9 l','50 50 50 27 94 27 94 50')+';'+rot('k9 l','73 27 73 5 99 5'),92)
S[0xFF31C]=put(rot('k9 l','50 50 50 5 1 5')+';'+rot('k9 l','50 27 1 27'),92)
S[0xFF31D]=scene('k10 l 50 4 50 96;k9 l 26 80 74 80;'+mir('k10 q','14 20 23 44 27 82'))
S[0xFF31E]=scene('k p 42 16 58 16 62 28 38 28;'+mir('k9 l','46 18 24 82')+';k8 l 20 81 80 81;k9 l 23 54 77 54;'+mir('k9 l','23 6 23 56')+';k9 l 50 54 50 97')
S[0xFF31F]=scene('k7 l 50 6 50 95;k7 l 50 7 66 21;k7 c 50 46 21;k7 l 3 46 97 46;k7 l 50 48 24 95;k7 l 50 48 76 95;'+';'.join('k5.4 l '+f_([z for p in arc(50,46,r,a,b,8) for z in p]) for r in(33,43) for a,b in((180,225),(315,360))))
S[0xFF321]=put(rot('k9 l','5 1 5 27 27 27 27 5 50 5 50 50'),92)
S[0xFF322]=scene('k6 l 50 5 50 60;k6 l 42 48 58 48;k p 47 6 50 1 53 6;'+mir('k6 l','35 24 21 43 50 78 60 88 50 97')+';k6 l 35 22 35 71 65 71 65 22')
S[0xFF323]=put('k p 44 0 55.5 0 55.5 36 81 11 81 87 73.5 79.5 73.5 36.5 69.5 40 69.5 75.5 62 68 62 48 55.5 53.5 55.5 67 88 100 12 100 19.5 92 62.5 92 59 88.5 23 88.5 30.5 81 51 81 40 68 19 87 19 13 26.5 20 26.5 65 30 62 30 24 38 31.5 38 54 44 48 44 22.5 33 22.5 33 15 44 15 44 11 25.5 11 25.5 4 44 4',94)
S[0xFF324]=put('k10 l 14 2 14 90 87 10 87 98;k10 l 61 4 31 32 69 68 39 96',92)
S[0xFF325]=put(rot('k9 l','50 50 50 5 95 5 95 30')+';'+rot('k8 l','50 50 83 17')+';'+rot('k8 l','65 17 83 35'),92)
S[0xFF326]=put(rot('k9 l','50 50 50 5 31 5')+';'+rot('k9 l','50 28 16 28'),92)
S[0xFF327]=put(rot('k9 l','71 50 50 29 34 13')[:0]+rot('k9 l','8 48 21 61 71 11')[:0]+rot('k9 l','50 3 34.5 20 71 56.5')[:0]+rot('k9 l','55 6 35 20.5 65 50')[:0]+rot('k9 l','54 4 36 21 66 51')+';'+rot('k9 l','50 35.5 67 18'),94)
v1=[*arc3((97,3),(38,32),(3,97)),*arc3((3,97),(62,68),(97,3))]; v2=[(100-x,y) for x,y in v1]
S[0xFF328]=put(weave([([(50,7),(93,50),(50,93),(7,50)],True),(v1,True),(v2,True)],8,1.7,join=1),94)
S[0xFF329]=put(rot('k9 l','50 50 72 12 34 12',3),94,50,52)
S[0xFF32A]=put(rot('k6.4 l','25 20.5 4.5 41 22.5 59 33.5 48')+';'+rot('k6.4 l','50 50 32 31.5 4.5 59 15.5 70'),94)
S[0xFF32B]=scene('k8 d M50 21 C44 13 35 7 25 6 V30 L50 56 L75 30 V6 C65 7 56 13 50 21;'+mir('k8 q','50 21 35 33 25 52 23 70')+';k8 l 23 69 50 95 77 69')
S[0xFF32C]=[*clip(scene(rot('k7 l','18 6 50 38 82 6')+';'+rot('k6.4 l','33 4 50 21 67 4')+';'+rot('k7 l','50 22 50 2')),Point(50,50).buffer(47,quad_segs=16))]
S[0xFF32D]=scene('k7 l 16 6 16 50 84 50 84 6;'+mir('k7 l','16 6 50 50')+';'+mir('k7 l','16 49 50 6')+';k7 p 50 51 11 94 89 94')
S[0xFF32E]=scene('k9 l 8 4 17 31 83 31 92 4;k9 p 23 50 77 50 55 95 45 95')
S[0xFF32F]=put(rot('k10 l','50 50 50 3')+';'+rot('k10 l','53 6 90 38'),92)
S[0xFF330]=put(rot('k9.4 l','50 50 50 5 94 5 68 34'),92)
S[0xFF331]=scene('k p 45 2 55 12 55 28 70 18 70 82 57 82 59 98 41 98 43 82 30 82 30 27 40 18 45 28;w s 32 54 50 34 68 54 50 74;k s 37 54 50 40 63 54 50 68;w s 44 54 50 47 56 54 50 61')
S[0xFF332]=scene('k7 l 14 5 74 95 26 95 86 5;'+mir('k6 l','33 5 64 44')+';k6 l 38 7 62 7')
S[0xFF333]=scene('k d M44 24 C54 20 62 24 66 32 C80 40 86 56 76 70 C70 78 62 80 56 80 L66 88 L62 96 L44 86 L46 76 L36 84 L30 96 L20 92 L28 76 L42 66 C38 56 40 44 42 38 C36 36 34 30 38 26 Z;k6 l 38 33 8 46;k5 q 60 46 44 52 26 42;k4 q 46 24 38 14 28 12;k4 q 50 22 48 10 40 3;k4 q 56 22 60 10 56 2;k4 q 61 25 72 16 72 8')
D.update(S)
# crosses and signs of the appendix
A={}
A[0xFF056]=scene('k7 l 26 42 26 26 50 7 74 26 74 42 62 50;k7 l 50 26 50 42 74 58 74 74 50 93 26 74 26 58 38 50;k7 l 26 42 50 58 50 74')
A[0xFF057]=scene('k9 q 14 84 34 62 50 34 42 9 26 9 17 34 28 60 46 68 56 88 70 93 84 80 87 52')
A[0xFF058]=scene('k4.6 p 50 8 92 86 8 86;k4.6 c 50 60 26;k4.6 l 50 8 50 86')
A[0xFF059]=scene('k d M50 1 C55 10 51 26 53 42 H47 C49 26 45 10 50 1 Z;'+mir('k4 d'.replace(' d',' q'),'47 42 44 56 40 68 41 84 50 97')+';'+mir('k4 l','23 82 23 10')+';'+mir('k4 q','23 10 32 24 35 50 28 58 32 68 43 74')+';k4 l 22 80 78 80;'+mir('k4 l','23 58 30 58')+';k4 l 50 66 50 96;'+mir('k4 q','50 74 42 72 42 72 40 80'))
def flare(cx,cy,s): return Polygon([(cx+s*x/10,cy+s*y/10) for x,y in[(-1.4,-1.4),(-2.2,-7),(-5,-10),(5,-10),(2.2,-7),(1.4,-1.4),(7,-2.2),(10,-5),(10,5),(7,2.2),(1.4,1.4),(2.2,7),(5,10),(-5,10),(-2.2,7),(-1.4,1.4),(-7,2.2),(-10,5),(-10,-5),(-7,-2.2)]])
A[0xFF05A]=scene('k9 l 50 3 50 97;k9 l 3 50 97 50')+[shape(flare(x,y,16),'k') for x in(23,77) for y in(23,77)]
pat=lambda s=44,a=.16: Polygon([p for i in range(4) for p in[tuple(rt([50+s*x,50+s*y],90*i)) for x,y in[(-a,-a),(-.25,-.5),(-.46,-1),(.46,-1),(.25,-.5),(a,-a)]]])
A[0xFF05B]=[shape(pat(47).buffer(1),'k'),shape(pat(47).buffer(-3.4),'w'),shape(pat(47).buffer(-6),'k')]
A[0xFF05C]=[*[z for i in range(5) for z in scene('Gk2.4 p '+f_(rt([50,3,43,17,57,17],72*i+36)))],*[z for i in range(5) for z in scene(f'rk3 c {f_(rt([50,27],72*i))} 17')],*[z for i in range(5) for z in scene(f'wk2.6 c {f_(rt([50,38],72*i))} 9')],*scene('yk2.6 c 50 50 8')]
A[0xFF05D]=scene(rot('k p','61 6 100 74 81 74 75 64 82.5 64 61 26 40.5 60 30 60',3,(50,57.7))); A[0xFF05D]=place(A[0xFF05D],50,46,94)
sk=[*arc(50,50,42,97,173,12),*[(8.3,45)],*[(91.7,45)],*arc(50,50,42,7,83,12),(55,8.3),(55,91.7),*arc(50,50,42,277,353,12),(91.7,55),(8.3,55),*arc(50,50,42,187,263,12),(45,91.7),(45,8.3)]
A[0xFF05E]=weave([(sk,True)],7.4,2)
A[0xFF05F]=scene('k9 l 50 3 50 97;k9 l 18 27 82 27;k9 l 18 73 82 73'); A[0xFF060]=scene('k9 l 4 50 96 50;k9 l 34 18 34 82')
A[0xFF061]=scene(rot('k9 l','4 41 41 41 41 4')); A[0xFF062]=scene('k9 l 50 4 50 96;k9 l 4 50 96 50;'+rot('k9 l','33 18 67 18')); A[0xFF063]=scene('k9 l 50 3 50 74;k9 l 20 32 80 32;k p 36 66 64 66 64 75 74 75 74 84 84 84 84 96 16 96 16 84 26 84 26 75 36 75')
A[0xFF064]=scene(rot('k8.4 l','50 36 50 3')+';k9 c 50 50 14;'+rot('k8.4 l','66 34 88 12')+';'+rot('k8.4 l','72 7 93 28')); A[0xFF065]=scene('k8 c 50 28 22;k7 l 50 6 50 97;k7 l 28 28 72 28;k8 l 22 57 78 57')
A[0xFF066]=scene('k p 35 3 65 3 55 30 82 20 82 50 55 40 66 97 34 97 45 40 18 50 18 20 45 30')
def armp(p): L=catmull(pts('47 48 43.6 32 35 17 '+p[0]))+p[1]+catmull(pts(p[2]+' 65 17 56.4 32 53 48')); return unary_union([affinity.rotate(Polygon([*L,(50,56)]).buffer(0),90*i,origin=(50,50)) for i in range(4)])
A[0xFF067]=[shape(armp(('23 3',arc(50,-24,38,-138,-42,12),'77 3')),'k')]
A[0xFF068]=[shape(armp(('28 9.5',arc(50,50,46,118,62,12),'72 9.5')),'k')]
A[0xFF069]=scene('k13 l 50 4 50 96;k13 l 4 50 96 50;'+rot('k3.6 l','4 37 37 37 37 4')); A[0xFF06A]=scene(rot('k p','43 47 34 4 66 4 57 47')+';k R 42 42 16 16'); A[0xFF06B]=scene('k9 l 50 16 50 84;k9 l 16 50 84 50;'+rot('k p','50 1 65 16 50 31 35 16'))
tre=lambda x,y,a: ';'.join(f'k2.8 c {f_(rt([x+dx,y+dy],a,x,y))} 3' for dx,dy in((0,-7),(-4.4,-2.4),(4.4,-2.4)))
A[0xFF06C]=scene('k p 46.6 40 42 10 50 14 58 10 53.4 40 80 34 77 41 80 48 53.4 45 60 92 50 88 40 92 46.6 45 20 48 23 41 20 34;'+';'.join(tre(x,y,a) for x,y,a in((41,10,-30),(59,10,30),(81,33,60),(81,49,120),(19,33,-60),(19,49,-120),(39,92,-150),(61,92,150))))
A[0xFF06D]=scene('k8 c 50 27 21;k8 l 20 57 80 57;k9 l 50 57 50 97'); A[0xFF06E]=[shape(unary_union([box(34,4,66,96),box(4,34,96,66),box(18,18,82,82)]).difference(Point(50,50).buffer(18,quad_segs=16)),'k')]
A[0xFF06F]=scene('k7 p '+P_([rt([50,6] if i%2==0 else [50,17],22.5*i) for i in range(16)]))
kh=box(18,18,82,82).union(affinity.rotate(box(18,18,82,82),45)); A[0xFF06F]=[shape(kh.difference(kh.buffer(-8,join_style=2)),'k')]
# buttons of the faiths, the same frame as the other signs of faith
def rel(x,s=62): return scene('pk5 R 6 6 88 88')+scene('w c 50 50 35')+place(scene(x) if isinstance(x,str) else x,50,50,s)
hand='k5 d M30 58 V26 C30 18 38 18 38 26 V50 M38 44 V14 C38 6 46 6 46 14 V46 M46 44 V10 C46 2 54 2 54 10 V46 M54 44 V14 C54 6 62 6 62 14 V50 M62 50 V26 C62 18 70 18 70 26 V58'
AH='k4.6 d M28 96 V24 C28 16 38 16 38 24 V44 V10 C38 2 49 2 49 10 V44 M49 14 V6 C49 -1 60 -1 60 6 V44 M60 14 C60 6 71 6 71 14 V50 C76 42 84 46 81 54 L72 84 V96'
AH=scene('k5 l 32 92 32 24;k5 q 32 24 36 18 40 24;k5 l 40 24 40 44;k5 q 40 14 44 7 49 14;k5 l 49 14 49 44;k5 q 49 11 53 4 58 11;k5 l 58 11 58 44;k5 q 58 17 62 11 67 17;k5 l 67 17 67 50;k5 q 67 50 76 40 80 48 76 64 68 78 68 92;k5 l 32 92 68 92;k4 c 50 66 11;'+';'.join(f'k2.6 l 50 66 {x:.1f} {y:.1f}' for x,y in [(50+10*math.cos(a),66+10*math.sin(a)) for a in(i*math.pi/4 for i in range(8))]))
TEN=scene('k5 c 50 50 43;'+rot('k3.6 l','22 28 72 78')+';'+rot('k3.6 l','28 22 78 72')+';'+rot('k3.4 l','50 10 50 24')+';'+rot('k3.4 l','50 13 57 19'))
FAR=scene('k d M44 44 C36 34 18 30 2 32 L6 40 L14 41 L12 47 L22 47 L22 53 L32 52 L34 58 L44 54 Z;k d M56 44 C64 34 82 30 98 32 L94 40 L86 41 L88 47 L78 47 L78 53 L68 52 L66 58 L56 54 Z;'+mir('w2.2 l','40 44 12 36')+';'+mir('w2.2 l','40 49 18 44')+';wk4.4 c 50 48 8;k c 50 48 2.6;k p 43 57 57 57 64 78 36 78;w2.2 l 42 64 58 64;w2.2 l 40 71 60 71;'+mir('k3 q','42 58 34 70 28 72 26 66')+';k c 50 23 5.4;k p 44 14 56 14 56 19 44 19;k p 44 29 56 29 58 41 42 41;k3.4 l 57 32 68 27')
ankh='k9 l 50 48 50 97;k9 l 22 52 78 52;k8 q 50 50 32 28 34 12 50 5 66 12 68 28 50 50'
ath=[*scene('k5.4 l '+f_([z for p in arc(50,50,41,-200,120,30) for z in p])+';k7 q 32 78 42 46 56 16;k7 q 56 16 58 44 60 74;k5 q 60 74 70 66 72 56'.replace('k5 q 60 74 70 66 72 56','k6 l 40 57 60 57'.replace('40 57 60 57','37 62 60 62')))]
pent=lambda up=1: scene('k5 c 50 50 43;k5 p '+P_([ring(5,40,90 if up else -90)[i*2%5] for i in range(5)]))
A[0xFF084]=scene('k9 l 42 4 42 70;k9 q 42 8 74 6 80 24 72 42 42 42;k p 20 62 42 70 64 62 42 97;k8 l 22 54 62 54;k8 l 26 22 42 22'.replace(';k8 l 26 22 42 22',';k8 l 22 24 42 24'))
A[0xFF085]=rel(f'k6 p {star(9,46,24)}',66); A[0xFF086]=rel('k u 50 50 98 ⛩'); A[0xFF087]=rel(AH,64); A[0xFF088]=rel(TEN,66); A[0xFF089]=rel(FAR,70); A[0xFF08A]=rel(ankh,60); A[0xFF08B]=rel(pent(),66); A[0xFF08C]=rel(ath,62)
A[0xFF08D]=scene('k9 l 50 3 50 97;k9 l 50 24 18 42;k9 l 50 24 82 42')
al='k5.4 l 18 60 27 38 36 60;k4.4 l 22 53 32 53'; om='k5.4 q 65 42 60 54 67 60 73 54;k5.4 q 73 54 79 60 86 54 81 42;k4.6 l 73 46 73 55'
A[0xFF08E]=scene('k8 l 50 4 50 97;k8 q 50 8 70 6 74 18 68 30 50 30;k7 l 26 24 50 24;'.replace(';k7 l 26 24 50 24;',';k7 l 24 40 76 40;')+al.replace('38','58').replace('60','80').replace('53','73')+';'+'k5.4 q 65 60 60 72 67 79 73 72;k5.4 q 73 72 79 79 86 72 81 60;k4.6 l 73 64 73 73')
A[0xFF08F]=scene('k8 l 50 4 50 97;k8 q 50 8 70 6 74 18 68 30 50 30;k8 l 22 32 78 88;k8 l 78 32 22 88;'+'k5 l 4 70 12 50 20 70;k4 l 8 64 17 64;k5 q 82 52 78 63 84 69 89 63;k5 q 89 63 94 69 100 63 96 52'.replace('100','99'))
A[0xFF092]=scene('k9 l 50 6 50 66;k9 l 22 33 78 33;k p 50 1 58 9 50 17 42 9;k p 15 33 23 25 31 33 23 41;k p 85 33 77 25 69 33 77 41;k c 50 80 17')
A[0xFF093]=scene('k8 l 50 6 50 66;k8 l 30 24 70 24;k8 l 22 44 78 44;k p 50 0 57 8 50 16 43 8;'+mir('k p','24 24 31 17 38 24 31 31')+';'+mir('k p','14 44 22 36 30 44 22 52')+';k c 50 80 17')
A[0xFF094]=scene('k8 q 6 50 30 28 60 32 92 70;k8 q 6 50 30 72 60 68 92 30')
A[0xFF096]=scene(';'.join(mir('k6 l' if False else 'k6 q',f'{50-r} 26 {50-r} 34 {50-r*.72:.1f} {34+r*.72+4:.1f} 50 {38+r}') for r in(14,28,42))+';k7 l 50 26 50 88;k p 32 97 68 97 58 86 42 86;'+';'.join(f'k7 l {x-5} 25 {x+5} 25;k p {x} 4 {x+4.4} 15 {x} 21 {x-4.4} 15' for x in(8,22,36,50,64,78,92)))
ek=[(-1,-1.8),(-1,1.7),(0,1.7),(0,-1.7),(1,-1.7),(1,1.8),(1.8,1.8),(1.8,1),(-1.7,1),(-1.7,0),(1.7,0),(1.7,-1),(-1.8,-1),(-1.8,-1.8)]
A[0xFF09D]=weave([([tuple(rt([50+17*x,50+17*y],45)) for x,y in ek],True)],9.4,2)
A[0xFF0A0]=ath; A[0xFF0A2]=scene('k8 q 6 42 30 20 60 24 92 62;k8 q 6 42 30 64 60 60 92 22;k7 l 34 60 34 82 24 82;k7 l 58 60 58 82 48 82')
A[0xFF0A3]=scene('k7 q 10 48 12 24 30 8 50 5 70 8 88 24 90 48;k7 l 10 47 90 47;k c 50 27 9;k8 l 50 34 50 66;k8 l 50 64 28 96;k8 l 50 64 72 96')
def moon(x,y,r,a,c,o=.62,qq=.98): m=Point(x,y).buffer(r,quad_segs=20).difference(Point(x+r*o*math.cos(math.radians(a)),y-r*o*math.sin(math.radians(a))).buffer(r*qq,quad_segs=20)); return [shape(m,'k')] if c=='k' else [Item('L',[z],True,'k',4.4) for z in shape(m,'k').pts]
for c,q0 in((0xFF0A8,'w'),(0xFF0A9,'k')): A[c]=[*moon(17,50,20,180,q0),*moon(83,50,20,0,q0),*scene('k4.4 c 50 50 19' if q0=='w' else 'k c 50 50 21')]
for c,q0 in((0xFF0AA,'w'),(0xFF0AB,'k')): A[c]=[*moon(50,20,24,90,q0),*scene('k4.6 c 50 68 25' if q0=='w' else 'k c 50 68 27')]
A[0xFF0AC]=[*moon(17,62,18,180,'w'),*moon(83,62,18,0,'w'),*moon(50,20,18,90,'w'),*scene('k4.4 c 50 62 19')]
A[0xFF0AD]=[*moon(50,22,21,-90,'w'),*scene('k4.6 c 50 38 12;k4.6 l 16 52 84 52;'+mir('k4.6 q','17 28 21 40 17 52')+';k4.6 l 50 52 30 90 70 90 50 52;k4.6 p 28 90 72 90 72 98 28 98')]
A[0xFF0AE]=AH; A[0xFF0AF]=TEN; A[0xFF0B0]=FAR
A[0xFF0B3]=scene('k8 l 50 32 50 95;k8 l 21 67 79 67;k8 l 50 36 78 36;k8 l 50 95 22 95;k8 l 22 66 22 36;k8 l 78 67 78 97;'+';'.join(f'k c {x} {y} 5.4' for x,y in((36,51),(64,51),(36,81),(64,81),(28,25),(50,25),(72,25),(50,4)))+';k d M26 5 C38 16 62 16 74 5 C66 20 58 21 50 21 C42 21 34 20 26 5 Z')
def spi(n=1.6,r0=3,r1=24): return [(r0+(r1-r0)*(t/40))*1.0 for t in range(41)]
def trisk():
    o=[]
    for i in range(3):
        P=[]; cx,cy=rt([50,27],120*i)
        for t in range(41): a=math.radians(90+120*i*-1-60*0-(1-t/40)*560+150); r=2+ (t/40)*18; P.append((cx+r*math.cos(a),cy-r*math.sin(a)))
        P+= [tuple(rt([50,50],0))]; o.append('k7 q '+f_([z for p in P[::4]+[P[-2],P[-1]] for z in p]))
    return ';'.join(o)
A[0xFF0C4]=scene(rot('k7.4 q','50 54 62 46 71 30 64 12 48 6 35 15 36 30 47 34 54 26 49 21',3,(50,54)))
T,Bl,Br=(50,7),(50-46.8,88),(50+46.8,88); tq=[*arc3(T,(63,68.5),Bl)[:-1],*arc3(Bl,(50,46),Br)[:-1],*arc3(Br,(37,68.5),T)[:-1]]
A[0xFF0C5]=place(weave([(tq,True)],9,2.2),50,49,92); A[0xFF0C6]=place(weave([(tq,True),(arc(50,61,34,0,360,48)[:-1],True)],7.6,2),50,49,92)
A[0xFF0CA]=pent(); A[0xFF0CB]=pent(0)
A[0xFF0D1]=scene('k5 R 20 20 60 60;k5 p 50 7.6 92.4 50 50 92.4 7.6 50'); A[0xFF0D3]=scene('k5 p 26 8 74 8 50 49;k5 p 3 92 26 51 49 92;k5 p 51 92 74 51 97 92'.replace('k5 p 3 92 26 51 49 92;k5 p 51 92 74 51 97 92','k5 p 2 50 50 50 26 91;k5 p 50 50 98 50 74 91'))
A[0xFF0D4]=scene('k5 p 50 7 95 88 5 88;k5 l 50 7 50 60 95 88;k5 l 50 60 5 88'); A[0xFF0D5]=scene('k5 p 50 93 95 12 5 12;k5 l 50 93 50 40 95 12;k5 l 50 40 5 12')
A[0xFF0D6]=scene('k4.4 l 50 20 50 80;k4.4 l 20 50 80 50;k4.4 c 50 50 16;'+';'.join('k4 l '+f_([z for p in arc(50,50,38,90*i+18,90*i+66,8) for z in p]) for i in range(4))+';'+rot('k4.6 c','50 11')[:0]+';'.join(f'wk4.6 c {f_(rt([50,11],90*i))} 9' for i in range(4))+';'+';'.join('k p '+f_(rt([24.6,18.6,17,34,12,22],90*-i)) for i in range(4)))
A[0xFF0D7]=scene('k7.4 d M34 6 H66 V22 H60 C60 40 66 52 90 58 C94 62 95 70 95 78 C76 78 58 82 50 95 C42 82 24 78 5 78 C5 70 6 62 10 58 C34 52 40 40 40 22 H34 Z')
r_=10.6; b1=[*arc(15,15,r_,0,270,14),*arc(85,15,r_,270,540,14),*arc(85,85,r_,180,450,14),*arc(15,85,r_,90,360,14)]; b2=[*arc(50,15,7.4,0,180,10),*arc(50,85,7.4,180,360,10)]
A[0xFF0D8]=weave([(b1,True),(b2,True),([(y,x) for x,y in b2],True)],7.6,1.6)
A[0xFF0D9]=scene('k8 l 6 8 94 8;k8 l 24 8 14 96;k8 l 76 8 86 96;'+';'.join(f'k c {x} {y} 6.6' for x,y in((32,36),(50,36),(68,36),(41,54),(59,54),(50,76)))); A[0xFF0DA]=scene('k8 l 6 88 94 88;k8 l 50 10 50 88;k8 l 50 88 14 40;k8 l 50 88 86 40')
A[0xFF0DB]=scene('k9 c 50 66 30;'+mir('k9 q','39 38 39 22 30 6 14 8 8 22 16 32')); A[0xFF0DC]=scene('k8 l 50 4 50 97;'+';'.join(mir('k8 l',f'50 {y+20} {x} {y}') for x,y in((22,12),(16,34),(16,56))))
A[0xFF0DD]=scene('k8.6 q 26 34 10 32 6 18 16 6 32 10 36 26 24 50 22 70 32 88 50 95 68 88 78 70 76 50 64 26 68 10 84 6 94 18 90 32 74 34'); A[0xFF0DE]=scene('k8 l 50 6 50 96;k8 d M6 66 C6 0 94 0 94 66 Z')
A[0xFF0DF]=scene('k8.4 q 50 16 40 8 26 12 23 26;k8.4 l 23 24 23 76;k8.4 q 23 76 16 88 4 84;k8.4 q 50 16 60 8 74 12 77 26;k8.4 l 77 24 77 76;k8.4 q 77 76 84 88 96 84;k8.4 l 50 16 50 94;k8.4 l 34 60 66 60')
half=lambda x,y,r,s: Point(x,y).buffer(r,quad_segs=20).intersection(box(0,0,x,100) if s<0 else box(x,0,100,100))
head=unary_union([half(50,26,24,-1).difference(Point(50,38).buffer(12,quad_segs=16)),half(50,14,12,1)])
lau=[affinity.rotate(head,90*i,origin=(50,50)) for i in range(4)]; flip=lambda g: affinity.scale(g,-1,1,origin=(50,50))
A[0xFF0E0]=[shape(g.buffer(-.6),'k') for g in lau]; A[0xFF0E1]=[shape(flip(g).buffer(-.6),'k') for g in lau]
def tomoe(n):
    r={2:23.5,3:21.6,4:17.5}[n]; R=48; sw=360/n*.98; o=[]
    for i in range(n):
        a0=90+360/n*i; t=[]; 
        for m in range(31): f=m/30; t.append((a0+sw*f,2*r*(1-f)**1.15))
        pg=Polygon([(50+R*math.cos(math.radians(a)),50-R*math.sin(math.radians(a))) for a,_ in t]+[(50+(R-w)*math.cos(math.radians(a)),50-(R-w)*math.sin(math.radians(a))) for a,w in t[::-1]]).buffer(0)
        hd=lambda k: Point(50+(R-r)*math.cos(math.radians(90+360/n*k)),50-(R-r)*math.sin(math.radians(90+360/n*k))).buffer(r,quad_segs=20)
        o.append(unary_union([pg.difference(hd(i+1).buffer(2.6)),hd(i)]))
    return o
for c,n in((0xFF0E2,2),(0xFF0E4,3),(0xFF0E6,4)):
    A[c]=[shape(g,'k') for g in tomoe(n)]; A[c+1]=[shape(flip(g),'k') for g in tomoe(n)]
def tae(n,cols,a0=0):
    o=[]; cur=[]
    for i in range(n): a=a0+360/n*i; X,Y=50+44*math.cos(math.radians(a)),50-44*math.sin(math.radians(a)); cur.append(arc((50+X)/2,(50+Y)/2,22,a+180,a+0,16))
    for i in range(n): a=a0+360/n*i; P=[*cur[i],*arc(50,50,44,a,a+360/n,24)[1:],*cur[(i+1)%n][::-1][1:]]; o+=[shape(Polygon(P).buffer(0),cols[i])]
    return o+[Item('L',[c],False,'k',4) for c in cur]+scene('k5 c 50 50 44')
A[0xFF0E8]=tae(2,'rb',20); A[0xFF0E9]=tae(3,'yrb',30)
one=Point(50,50).buffer(47,quad_segs=24).difference(Polygon([*arc3((62,46),(17,60),(29,99)),*arc3((29,99),(27,60),(62,46))]).buffer(0)); A[0xFF0EA]=[shape(one,'k')]; A[0xFF0EB]=[shape(flip(one),'k')]
D.update(A)
