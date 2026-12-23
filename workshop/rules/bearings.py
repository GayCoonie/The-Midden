"""how far the ink stands from the edge of its cell, script by script, in the source and in our ink: which scripts join, and what our pen adds"""
import os,sys; os.chdir('/home/claude/w/code'); sys.path[:0]=['/home/claude/w/code','/home/claude/own']
from auto import *; import numpy as np
from ttf import *; from skb import *
O='/home/claude/w/out/'
def boxes(st,name): return {k:(int(g.x.min()),int(g.x.max()),int(g.y.min()),int(g.y.max())) for k,g in read_oub(O+f'{st}_{name}.oub') if len(g.x)}
def glyphs(s):
    """letters of this script that take up room: name -> (width that a text shows, ink from, ink to)"""
    r={}; gl=s.t['glyf']; k=1000/s.t['head'].unitsPerEm
    T=[chr(c) for c in s.cs]+[a+b for a in map(chr,s.cs) for b in map(chr,s.cs)][:20000]
    for t in T:
        for g,_,x,y,a in s.S.raw(t):
            if g in s.ink and a>0 and g not in r: q=gl[g]; r[g]=(a,round(q.xMin*k),round(q.xMax*k))
    return r
if __name__=='__main__':
    P=json.load(open('/home/claude/own/probe.json')); bx={}; print('source script: sides that touch the edge %, usual gap left/right in the source; the same with our ink W, R')
    for r in sorted(P):
        n,sc=r[0],r[2]
        if len(sys.argv)>1 and sc not in sys.argv[1:]: continue
        s=Solver(n,sc); g=glyphs(s)
        if not g: continue
        ids={q:i for i,q in enumerate(s.o)}
        for st in 'WR':
            if (st,n) not in bx: bx[st,n]=boxes(st,n)
        L=np.array([v[1] for v in g.values()]); R=np.array([v[0]-v[2] for v in g.values()]); tch=np.mean(np.r_[L,R]<=3)*100; o=[]
        for st in 'WR':
            b=bx[st,n]; q=[(b[ids[x]][0],v[0]-b[ids[x]][1]) for x,v in g.items() if ids[x] in b]; o.append((round(float(np.median([z[0] for z in q]))),round(float(np.median([z[1] for z in q])))) if q else None)
        print(n[:14],sc,len(g),'%.0f'%tch,(round(float(np.median(L))),round(float(np.median(R)))),*o)
