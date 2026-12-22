if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,random,sys
from store import *; from skb import *; import kage
from collections import defaultdict
pr=dict(l.strip().split('=',1) for l in open('params.sh') if '=' in l and l[0]!='#')
M={}
for l in open('/home/claude/w/data/SealSources.txt',encoding='utf8'):
    if l.startswith('U+') and 'kSEAL_MCJK' in l: a=l.rstrip('\n').split('\t'); M[int(a[0][2:],16)]=int(a[2].split()[0],16)
SL=skb('seal'); D=kage.Dic(); ks=random.Random(int(sys.argv[2])).sample(sorted(SL),64)
han=[];se=[]
for c in ks:
    m=M.get(c); ss=[]
    if m:
        raw=D.get('u%04x'%m); ss=kage.to_strokes(raw) if raw else []
    han.append(ss); se.append(unpack(SL[c])[1])
rows=[]
p={'W':"H=45 FRAC=0 ROUGH=0.8 SLIT=0.8 RHO=0.30 HMIN=6 CELL=5 TOL=2.0 MINA=90 AXIS=0",'R':"H=54 HMIN=7 BLUR=1 TOOTH=0.1 GAPMIN=10 GAP=0.15 FLARE=0.2 PITCH=0.66 NMAX=3 MOAT=0 RHO=0.24 CELL=5 TOL=2.2 MINA=140 AXIS=0"}
hw=run('W',[pack(i+1,s or [S([(0,0,1)],DOT)],1000) for i,s in enumerate(han)],"H=30 FRAC=0 ROUGH=0 SLIT=0 HMIN=5 CELL=5 TOL=2 AXIS=0"); W=run('W',[pack(i+1,s,1000) for i,s in enumerate(se)],p['W']); R=run('R',[pack(i+1,s,1000) for i,s in enumerate(se)],p['R'])
for r in range(4):
    for o in (hw,W,R): rows.append([o[i+1] for i in range(r*16,r*16+16)])
sheet(rows,sys.argv[1],size=88,w=1460,lead=1.1)
