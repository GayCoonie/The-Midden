"""monoforms.py - make(c): the letter c in its cell, with feet and heads for the narrow ones, a mark in the zero, and signs that have to fill the cell"""
import unicodedata
from mono import *
fy={'W':34,'R':66}[st] if HAND!='insular' else 26; hy=XH-fy; Hy=CAP-fy; WT={'goth':.62,'insular':.62}.get(HAND,.80); E_=1 if st=='W' else 0
def stem(g,a=.25,b=.62):
    X=[x for q in g.s if q.kind==STROKE for x,y,_ in q.p if a*XH<y<b*XH]; return (min(X)+max(X))/2 if X else C/2
def foot(s,l=150,r=150,y=None,w=None): y=fy if y is None else y; return P((s-l,y),(s,y),(s+r,y),w=w or WT,s=E_,e=E_)
BARE=dict(i=0,ı=0,j=0,ȷ=0,I=0)
def make(c):
    c={0x2010:0x2D,0x2011:0x2D,0x2012:0x2013}.get(c,c); g=g_(c)
    if g is None: return None
    ch=chr(c); d=unicodedata.normalize('NFD',ch); b={'і':'i','ї':'i','ј':'j','І':'I','Ї':'I','Ι':'I','ɨ':'i'}.get(d[0],d[0]); cat=unicodedata.category(ch)
    if ch=='ї': b='i'
    if b in 'iı' and len(d)<4:
        r=fit(g); s=stem(r); L=150 if HAND!='goth' else 120; r.s+=[P((s-L+8,hy),(s,hy),w=WT,s=E_,e=0),foot(s,L,L)]; return r
    if b in 'jȷ' and len(d)<4:
        r=fit(g,w=(ink_x(g)[1]-ink_x(g)[0])*1.12); s=stem(r,.4,.8); r.s+=[P((s-150,hy),(s,hy),w=WT,s=E_,e=0)]; return r
    if b in 'I' and len(d)<4 and HAND!='goth':
        r=fit(g); s=stem(r); L=160; r.s+=[foot(s,L,L),foot(s,L,L,Hy)]; return r
    if b in 'I' and len(d)<4:                                                 # the blackletter one, a hook and a stem, reads as a bracket in code: the stem alone, with a head and a foot
        r=fit(g); s=stem(r); L=150; q=[x for x in r.s if x.kind!=STROKE or not (min(p[0] for p in x.p)<s-60 or max(p[0] for p in x.p)-min(p[0] for p in x.p)>90)]; r.s=[P((s,Hy),(s,CAP*.5),(s,fy),w=1.0,s=0,e=0)]+[x for x in q if x.kind!=STROKE or min(p[1] for p in x.p)>CAP]+[foot(s,L,L),foot(s,L,L,Hy)]; return r
    if ch=='1': r=fit(g); s=stem(r); L=165 if HAND!='goth' else 130; r.s+=[foot(s,L,L)]; return r
    if ch=='0' and HAND!='goth':
        r=fit(g); r.s+=[P((C/2-62,CAP*.36),(C/2+62,CAP*.64),w=.62)] if HAND else [S([(C/2,CAP/2,46)],DOT)]; return r
    if b in 'rtf' and len(d)<3: x=ink_x(g); return fit(g,w=min(MAX*.86,(x[1]-x[0])*K*1.16))
    if ch=='l': x=ink_x(g); return fit(g,w=min(MAX*.80,(x[1]-x[0])*K*1.2))
    if ch in '_—―‾–':
        Y=[y for q in g.s for x,y,_ in q.p]; y=(min(Y)+max(Y))/2; e=-8 if ch!='–' else -50; r=Gl(C,[P((-e,y),(C*.33,y),(C*.67,y),(C+e,y),w=max(WT,.72),s=0,e=0)],g.hs); r.anc={}; return r
    if ch in '-‐‑−+=<>~^*#≤≥≠≈±×÷→←↔': x=ink_x(g); return fit(g,w=max(C*.72,min(MAX,(x[1]-x[0])*K)))
    if cat[0] in 'PSN' or cat=='Lm': x=ink_x(g); return fit(g,w=min(MAX,(x[1]-x[0])*(1+(K-1)*.5)))
    return fit(g)

def pair(a,b):
    """two small letters, one high on the left and one low on the right: LN for the line, CN for the column"""
    o=[]; k=.56
    for ch,x,y in((a,C*.30,CAP*.52),(b,C*.70,-CAP*.02)):
        g=g_(ord(ch)); x0,x1=ink_x(g); w=min(C*.50,(x1-x0)*k*K); kx=(w-2*NX*k)/(x1-x0-2*NX); m=(x0+x1)/2; o+=T(g.s,lambda X,Y:((X-m)*kx+x,Y*k+y))
    for q in o:
        q.fl|=NOLIM
    r=Gl(C,[S([(x,y,w*.78) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) if q.kind==STROKE else q for q in o],1.0); r.anc={}; return r
