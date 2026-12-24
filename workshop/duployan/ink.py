"""ink.py FAMILY - how far the ink of every letter form goes, and its outline as polygons, for program.py"""
import sys,pickle; sys.path.insert(0,'/home/claude/w/code'); import numpy as np; from skb import read_oub; from outl import read_skb; from fontTools.ttLib import TTFont
def poly(g):
    """points on the outline, no control points"""
    r=[]; s0=0; X,Y,on=np.asarray(g.x,float),np.asarray(g.y,float),np.asarray(g.on)&1
    for e in g.ends:
        p=[(X[i],Y[i],on[i]) for i in range(s0,e+1)]; s0=e+1; q=[]
        for a,b in zip(p,p[1:]+p[:1]):
            q.append(a)
            if not a[2] and not b[2]: q.append(((a[0]+b[0])/2,(a[1]+b[1])/2,1))
        c=[]
        for i,(x,y,f) in enumerate(q):
            if f: c.append((x,y)); continue
            a,b=q[i-1],q[(i+1)%len(q)]; ts=sorted({.5,*(t for u,v,w in ((a[0],x,b[0]),(a[1],y,b[1])) if u-2*v+w for t in [(u-v)/(u-2*v+w)] if 0<t<1)}); c+=[tuple((1-t)**2*a[k]+2*t*(1-t)*(x,y)[k]+t*t*b[k] for k in (0,1)) for t in ts]
        if len(c)>2: r.append([(round(float(x),2),round(float(y),2)) for x,y in c])
    return r
st=sys.argv[1]; O='/home/claude/w/out/'; o=TTFont(O+'sub/Shorthand.ttf').getGlyphOrder(); own=read_skb(O+'raw_Shorthand.skb'); D={o[k]:poly(g) for k,g in read_oub(O+f'{st}_Shorthand.oub') if len(g.x) and k in own}      # not the letters that trace.py put together: his rules take them apart
pickle.dump(D,open(O+f'duployan/{st}.ink','wb'),4); print(st,len(D),sum(len(c) for v in D.values() for c in v)//len(D),'points each')
