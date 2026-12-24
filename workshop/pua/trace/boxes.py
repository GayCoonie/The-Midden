"""boxes.py - box drawing and block pieces: a cell 600 wide, from -305 to 955, joined at its edges like the family's own"""
import sys; sys.path[:0]=['/home/claude/w/pua/trace']
from parts import *; from skb import *
CW=600; B,T_=-305,955; MY=325; MX=300; E=8
def tl(*p,w=.42): return S([(float(x),float(y),w) for x,y in p],STROKE,1,1,RAW|PLAIN|NOLIM)
def fl(*polys): return [S([(float(x),float(y),1.0) for x,y in p],FILL,0,0,(NEWGRP if i==0 else 0)|PLAIN) for i,p in enumerate(polys)]
def arc(cx,cy,rx,ry,a0,a1,w=.42,n=16): return tl(*[(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)],w=w)
def ring(cx,cy,r,w=.42,n=40): return S([(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n),w) for i in range(n)],STROKE,0,0,CLOSED|RAW|PLAIN|NOLIM)
def disc(cx,cy,r,n=40): return fl([(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)])
def rect(x0,y0,x1,y1): return fl([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
H=lambda y,x0=-E,x1=CW+E,w=.42:[tl((x0,y),(x1,y),w=w)]
V=lambda x,y0=B-E,y1=T_+E,w=.42:[tl((x,y0),(x,y1),w=w)]
top,bot,left,right,mid=H(T_-20),H(B+20),V(20),V(CW-20),H(MY); dn=[tl((-4,T_+6),(CW+4,B-6))]; up=[tl((-4,B-6),(CW+4,T_+6))]
C={0xFDB00:top+left,0xFDB01:top,0xFDB03:top+right,0xFDB05:mid+right,0xFDB06:bot+right,0xFDB07:bot,0xFDB09:bot+left,0xFDB0B:mid+left,0xFDB0C:top+left+dn,0xFDB0D:top+right+up,0xFDB0E:bot+right+dn,0xFDB0F:bot+left+up}
Y1,Y2=MY+235,MY-235
ua,ub=[tl((MX,T_+E),(MX,Y1),(CW+E,Y1))],[tl((MX,B-E),(MX,Y1),(CW+E,Y1))]; la,lb=[tl((MX,T_+E),(MX,Y2),(CW+E,Y2))],[tl((MX,B-E),(MX,Y2),(CW+E,Y2))]
C.update({0xFDB66:H(Y1)+H(Y2),0xFDB67:ua+H(Y2),0xFDB68:H(Y1)+lb,0xFDB69:ua+lb,0xFDB6A:H(Y1),0xFDB6B:H(Y2),0xFDB6C:ua,0xFDB6D:ub,0xFDB6E:la,0xFDB6F:lb})
def side(x,k=70): return [(x+k*math.cos(math.radians(a)),MY+345*math.sin(math.radians(a))) for a in range(-90,91,10)]
C[0xFDB65]=[tl(*side(18,86),w=.42),tl(*side(110,86),w=.42),tl((110,MY+345),(250,MY+325),(380,MY+255),(500,MY+130),(585,MY),(500,MY-130),(380,MY-255),(250,MY-325),(110,MY-345),w=.42)]+H(Y1,-E,75)+H(Y2,-E,75)
C[0xFDB70]=fl([(0,MY),(300,MY-300),(600,MY),(300,MY+300)])
C[0xFDB71]=fl([(0,T_),(300,MY),(600,T_)],)+fl([(0,B),(600,B),(300,MY)])+mid; C[0xFDB72]=top+bot+dn+up; C[0xFDB73]=C[0xFDB72]+mid
def arrow(x0,y0,x1,y1,s=1.0):
    d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; P=lambda a,b:(x1-ux*a-uy*b,y1-uy*a+ux*b); return [tl((x0,y0),P(90*s,0))]+fl([P(6,0),P(200*s,118*s),P(135*s,0),P(200*s,-118*s)])
R_,L_,U_,D_=arrow(-E,MY,MX-18,MY),arrow(CW+E,MY,MX+18,MY),arrow(MX,B-E,MX,MY-18),arrow(MX,T_+E,MX,MY+18)
C.update({0xFDB74:V(MX)+R_+L_,0xFDB75:mid+U_,0xFDB76:V(MX)+R_,0xFDB77:V(MX)+L_,0xFDB78:mid+D_,0xFDB7B:mid+U_+D_})
C[0xFDB79]=[q for y in (MY-50,MY+50) for x in (75,375) for q in H(y,x,x+150)]
C[0xFDB7A]=rect(0,B,300,T_)+[q for i in range(4) for j in range(16) if (i+j)%2 for q in rect(300+75*i,B+78.75*j,375+75*i,B+78.75*(j+1))]
SX={}
for n in range(64):
    s=[]; k=0
    while k<6:
        if n>>k&1:
            a=k
            while k<6 and n>>k&1: k+=1
            s+=rect(-3,T_-210*k,213,T_-210*a)
        else: k+=1
    SX[0xFDB80+n]=s
def arcs(q,w,d=0):
    """quarter bend between the middle of a side and the middle below or above; q = dr dl ul ur; d = offset towards the outside"""
    sx={'r':1,'l':-1}[q[1]]; sy={'d':-1,'u':1}[q[0]]; r=300-d; ry=300-d; ox,oy=MX+sx*300,MY+sy*300
    p=[(ox-sx*(300+d)*math.cos(math.radians(a)),oy-sy*(300+d)*math.sin(math.radians(a))) for a in range(0,91,6)]
    return [tl((p[0][0],B-E if sy<0 else T_+E),*p,(ox+sx*E,p[-1][1]),w=w)]
for i,q in enumerate(('dr','dl','ul','ur')): C[0xFDBC1+i]=arcs(q,.95); C[0xFDBC5+i]=arcs(q,.36,50)+arcs(q,.36,-50)
hd=lambda a,b,w=.95:[tl(a,b,w=w)]
C[0xFDBC9]=hd((-4,B-6),(604,T_+6)); C[0xFDBCA]=hd((-4,T_+6),(604,B-6)); C[0xFDBCB]=C[0xFDBC9]+C[0xFDBCA]
g=52
C[0xFDBCE]=[tl((-g,T_),(MX-g,MY),(-g,B),w=.36),tl((CW+g,T_),(MX+g,MY),(CW+g,B),w=.36),tl((g,T_+2),(MX,MY+g*2.1),(CW-g,T_+2),w=.36),tl((g,B-2),(MX,MY-g*2.1),(CW-g,B-2),w=.36)]
ri=lambda:[ring(MX,MY,82,w=.55)]
C.update({0xF7C4:H(MY,-E,MX-82)+ri(),0xF7C5:V(MX,MY+82,T_+E)+ri(),0xF7C6:H(MY,MX+82,CW+E)+ri(),0xF7C7:V(MX,B-E,MY-82)+ri()})
t,k=.42,1.0; c=lambda *p,w:[tl(*p,w=w)]
C.update({0xF7D0:c((225,B-E),(225,400),(CW+E,400),w=t)+c((325,B-E),(325,300),(CW+E,300),w=k),0xF7D1:H(400)+H(300,w=k),0xF7D2:c((-E,400),(375,400),(375,B-E),w=t)+c((-E,300),(275,300),(275,B-E),w=k),0xF7D3:V(375)+V(275,w=k),
 0xF7D4:c((-E,250),(375,250),(375,T_+E),w=t)+c((-E,350),(275,350),(275,T_+E),w=k),0xF7D5:H(250)+H(350,w=k),0xF7D6:c((CW+E,250),(225,250),(225,T_+E),w=t)+c((CW+E,350),(325,350),(325,T_+E),w=k),0xF7D7:V(225)+V(325,w=k)})
dr,dl,ul,ur=(arcs(q,.42) for q in ('dr','dl','ul','ur')); C.update({0xF7D9:dl+dr,0xF7DB:ul+dl,0xF7DD:ul+ur,0xF7DF:ur+dr,0xF7F0:dl+dr+ul+ur})
x0,x1,y0,y1=75,525,-200,850
C.update({0xF7E8:c((MX,y0),(MX,MY),(x1,MY),w=t),0xF7E9:H(MY,x0,x1)+V(MX,y0,MY),0xF7EA:c((x0,MY),(MX,MY),(MX,y0),w=t),0xF7EB:V(MX,y0,y1)+H(MY,x0,MX),0xF7EC:c((x0,MY),(MX,MY),(MX,y1),w=t),0xF7ED:H(MY,x0,x1)+V(MX,MY,y1),0xF7EE:c((MX,y1),(MX,MY),(x1,MY),w=t),0xF7EF:V(MX,y0,y1)+H(MY,MX,x1)})
C[0xF62C]=H(MY)+V(MX)+disc(MX,MY,120)
C[0xE418]=H(MY-62,w=.26)+H(MY+62,w=.26); C[0xE419]=C[0xE418]+rect(75,MY-62,225,MY+62)+rect(375,MY-62,525,MY+62); C[0xE41A]=H(MY,w=.6)+V(150,MY-100,MY+100,w=.6)+V(450,MY-100,MY+100,w=.6)
C[0xE41C]=V(MX-62,w=.26)+V(MX+62,w=.26); C[0xE41D]=C[0xE41C]+[q for i in range(4) for q in rect(MX-62,B+315*i+79,MX+62,B+315*i+236)]; C[0xE41E]=V(MX,w=.6)+[q for i in range(2) for q in H(B+315+630*i,MX-100,MX+100,w=.6)]
def table(st): D={c:ink(s,'LEG',adv=CW) for c,s in C.items()}; D.update({c:ink(s,'LEG',adv=210) for c,s in SX.items()}); return D
if __name__=='__main__':
    from render import *
    D=table('W'); W=inked('W',D,'bx'); R=inked('R',D,'bx'); cs=sorted(C)+[0xFDB81,0xFDB87,0xFDB95,0xFDBBF,0xFDBAA]; sheet3('/tmp/pua/pg/bx.png',cs,W,R,cols=18,cw=100,s=.09,rows3=(130,140,140))
