"""arabx.py - the few Arabic forms that our own fonts have no rule for: own letter forms plus own dots"""
from parts import *
def grp(o,keep): r=pick(o,keep); return r
def dot(st,x,y,k=1.0):
    o=own(st,0x628); d=pick(o,lambda a,b,c,e:e<-10 and b<-60 and c-a<200); X=(d.x.min()+d.x.max())/2; Y=(d.y.min()+d.y.max())/2; return move(d,lambda a,b:((a-X)*k+x,(b-Y)*k+y))
def ring(st,x,y):
    o=own(st,0x88f); d=pick(o,lambda a,b,c,e:b>270 and c<420); X=(d.x.min()+d.x.max())/2; Y=(d.y.min()+d.y.max())/2; return move(d,lambda a,b:(a-X+x,b-Y+y))
def rec(*o): g=join(*o); return dict(k='copy',g=g,adv=g.adv)
def form(st,u,f): return copy(st,u)['g'] if f=='isol' else shaped(st,u,f)['g']
def below(u,f,n=2,cx=None):
    def go(st):
        o=form(st,u,f); tooth=u==0x64A and f in('init','medi')

        y0=min(-30,int(o.y.min())); x=(o.x.min()+o.x.max())/2 if cx is None else cx*o.adv
        if f in('fina','medi') : x-=20
        ys=(y0-85,y0-205); p=[dot(st,x+d,y) for y in ys for d in ((-62,62) if n==4 else (0,))]; return rec(o,*p)
    return go
def noonring(f):
    def go(st):
        o=form(st,0x646,f); d=[s for s in contours(o) if o.y[s].min()>290]; top=max(o.y.max(),0); D=max(d,key=lambda s:o.x[s].max()-o.x[s].min()); X=(o.x[D].min()+o.x[D].max())/2; Y=(o.y[D].min()+o.y[D].max())/2; lo=o.y[D].min(); b=pick(o,lambda a,b_,c,e:b_<lo-3); return rec(b,ring(st,X,Y+25))
    return go
TAB={}
for c,(u,f) in {0x101284:(0x62F,'isol'),0x101285:(0x62F,'fina'),0x101286:(0x637,'isol'),0x101287:(0x637,'fina'),0x101288:(0x637,'init'),0x101289:(0x637,'medi'),0x10128A:(0x643,'isol'),0x10128B:(0x643,'fina'),0x10128C:(0x6A9,'init'),0x10128D:(0x6A9,'medi')}.items(): TAB[c]=below(u,f)
for c,f in {0x101296:'isol',0x101297:'fina',0x101298:'init',0x101299:'medi'}.items(): TAB[c]=below(0x649 if f in('isol','fina') else 0x66E,f,4)
for c,f in {0x10128F:'fina',0x101290:'init',0x101291:'medi'}.items(): TAB[c]=noonring(f)
for a,u in ((0x101274,0x640),(0x101278,0x883),(0x10127C,0x884)):
    for i in range(4): TAB[a+i]=(lambda u:lambda st:copy(st,u))(u)
TAB[0x10126C]=lambda st:shaped(st,0x66E,'init'); TAB[0x10126D]=lambda st:shaped(st,0x6A1,'init')
for c,f in {0x1011C2:'isol',0x1011C3:'fina',0x1011C4:'init',0x1011C5:'medi'}.items(): TAB[c]=(lambda f:lambda st:rec(form(st,0x64A,f)))(f)
