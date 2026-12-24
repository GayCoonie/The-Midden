"""rooms.py - scripts whose letters hang from a line: the room beside a letter is measured below the line. From the font Fieldhand, 24 December 2026.
own.py sets such letters so that their lines overlap by the same amount. Where the stored line stops at the last stem instead of running past it (Gurmukhi ਪ ਮ ਖ ਘ ੳ), that puts the stem into the next letter. Here such a letter gets more room, never more than it has in the source."""
import functools
import numpy as np
from ucd import CAT
HEAD=('Deva','Beng','Guru','Sylo','Modi','Tirh','Newa','Gong','Gukh'); LEAST={'W':30,'R':34}; SHOW=[]
def edges(g):
    """all contours as short straight pieces: (n,4)"""
    P=[]; a=0; x=np.asarray(g.x,float); y=np.asarray(g.y,float); on=np.asarray(g.on)
    for e in g.ends:
        X,Y,Z=x[a:e+1],y[a:e+1],on[a:e+1]; n=len(X); a=e+1; pts=[]
        if n<3: continue
        for i in range(n):
            j=(i+1)%n; h=i-1
            if Z[i]: pts.append((X[i],Y[i]))
            else:
                p=(X[h],Y[h]) if Z[h] else ((X[h]+X[i])/2,(Y[h]+Y[i])/2); q=(X[j],Y[j]) if Z[j] else ((X[j]+X[i])/2,(Y[j]+Y[i])/2)
                if not Z[h]: pts.append(p)
                pts+=[((p[0]*(1-t)**2+2*t*(1-t)*X[i]+t*t*q[0]),(p[1]*(1-t)**2+2*t*(1-t)*Y[i]+t*t*q[1])) for t in(.25,.5,.75)]
        q=np.array(pts); P.append(np.c_[q,np.roll(q,-1,0)])
    return np.concatenate(P) if P else np.zeros((0,4))
def span(E,lo,hi):
    """leftmost and rightmost ink between two heights"""
    x0,y0,x1,y1=E.T; m=(np.minimum(y0,y1)<hi)&(np.maximum(y0,y1)>lo)
    if not m.any(): return None
    x0,y0,x1,y1=x0[m],y0[m],x1[m],y1[m]; d=np.where(abs(y1-y0)<1e-6,1e-6,y1-y0); f=lambda h: x0+(x1-x0)*np.clip((h-y0)/d,0,1); a,b=f(lo),f(hi); inside=lambda x,y: np.where((y>=lo)&(y<=hi),x,np.nan)
    v=np.concatenate([a,b,inside(x0,y0),inside(x1,y1)]); return float(np.nanmin(v)),float(np.nanmax(v))
def level(Es,step=6):
    """the head line: the height at which the letters of the script hold most ink from side to side"""
    H=np.arange(330,860,step); s=np.zeros(len(H))
    for E in Es:
        x0,y0,x1,y1=E.T
        for i,h in enumerate(H):
            m=(y0<=h)!=(y1<=h)
            if m.any(): x=np.sort(x0[m]+(x1[m]-x0[m])*(h-y0[m])/(y1[m]-y0[m])); s[i]+=(x[1::2]-x[:len(x)//2*2:2]).sum()
    return float(H[s.argmax()])
def widen(res,st,P,art,seenw):
    """res: what own.widths gave; art: {glyph: outline}"""
    out,how=res; least=LEAST[st]
    for sc in HEAD:
        G=[g for g,s in P.seen.items() if s==sc and g in out and g not in P.marks and g in art and len(art[g].x)]
        if len(G)<10: continue
        E={g:edges(art[g]) for g in G}; big=[g for g in E if len(E[g]) and np.ptp(E[g][:,1])>450][:60] or [g for g in E if len(E[g])][:60]; H=level([E[g] for g in big]); B={g:v for g,v in ((g,span(e,20,H-95)) for g,e in E.items() if len(e)) if v}; rev={}; n=0
        for c,g in P.chars.items(): rev.setdefault(g,[]).append(c)
        for g in G:
            if g not in B or g not in seenw: continue
            a,dx=out[g]; l,r=B[g]; w,x0,x1,e=seenw[g]
            if w<=40 or any(CAT[c][0] in'PSN' for c in rev.get(g,())): continue
            up=max(0,min(least,w-r-e)-(a-r-dx)); dn=max(0,min(least,l+e)-(l+dx))      # never more room than the letter has in the source, where e is its shift
            if up+dn>=12: out[g]=(round(a+up+dn),round(dx+dn)); n+=1; SHOW.append((sc,g,round(up),round(dn)))
        if n: print('   more room below the line:',P.name,sc,n,'of',len(G),'line at',round(H),flush=True)
    return out,how
