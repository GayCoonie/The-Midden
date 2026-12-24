"""python3 big.py OUT CODES : traced letters between the family's own letters, large"""
from tracer import *; from proof import *; import os; os.chdir(__import__('os').environ.get('WS','/home/claude/w')+'/code'); import cov
cs=[int(x,16) for x in sys.argv[2].split(',')]; T_=trace(cs,tag='bg'); lines=[]
FIT={'W':(.86,1.07),'R':(1.05,1.10)}
for st,F in (('W',cov.FW),('R',cov.FR)):
    kx,ky=FIT[st]; G={}
    for c in cs:
        ss=[S([(x*kx,y*ky,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in T_[c][0]]; X=[x for q in ss for x,_,_ in q.p]; m=(80 if st=='W' else 100); d=m-min(X); ss=[S([(x+d,y,w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]; G[c]=(ss,'LGX',1.0,max(X)-min(X)+2*m)
    base='anoeubdghiklstmp'; r=[pack(c,g[0],g[3],g[2]) for c,g in G.items()]; o=run(st,r,PR['LGX'+st]+' AXIS=0','/tmp/bg'+st); b=run(st,[pack(ord(ch),F.glyph(ord(ch)).s,F.glyph(ord(ch)).adv,F.glyph(ord(ch)).hs) for ch in base],PR['LAT'+st]+' AXIS=0','/tmp/bh'+st)
    n=8
    for i in range(0,len(cs),n):
        ln=[]
        for j,c in enumerate(cs[i:i+n]): ln+=[o[c],b[ord(base[(i+j)%len(base)])]]
        lines.append(ln)
sheet(lines,sys.argv[1],size=170,w=1900,lead=1.3)
