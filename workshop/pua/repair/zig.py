"""zig.py - a zigzag is written leg by leg. The pen program keeps strokes thin where another part of the same stroke runs close beside it, and in a W the legs always do. So W, พ and Ꮃ came out as hairlines, while the 98 have thick legs that meet in a point.
split(strokes): cuts every stroke at its sharp turns. The pieces then count as a fork (WEDGE in the pen's settings), which may stay thick."""
import sys,math,struct,json; sys.path.insert(0,'/home/claude/w/code')
import numpy as np
from skb import S,pack
ROUND=dict(turn=95,reach=75)      # the stored paths have rounded corners
def strokes(b):
    ns,=struct.unpack_from('<H',b,18); o=20; R=[]
    for _ in range(ns):
        kind,s,e,fl,n,a=struct.unpack_from('<BBBBHf',b,o); o+=10; q=np.frombuffer(b[o:o+12*n],'<f4').reshape(-1,3).tolist(); o+=12*n; R.append(S([tuple(v) for v in q],kind,s,e,fl,a))
    return R
def legs(b):
    """a stored record, its zigzags cut into legs"""
    key,seed,hs,adv,fine,_=struct.unpack_from('<IIffHH',b,0); return pack(key,split(strokes(b),**ROUND),adv,hs,seed,fine)
def listed(store): return set(json.load(open('/home/claude/w/pua/newlines/even.json')).get(store,[]))      # found by even.py
def split(ss,turn=100,reach=25):
    out=[]
    for q in ss:
        if q.kind!=0 or q.fl&1 or len(q.p)<3: out.append(q); continue
        p=q.p; cut=[]
        def far(i,d):      # a point about 25 units away, so that the small steps of the curve don't count
            j=i
            while 0<j+d<len(p)-0 and j+d>=0 and math.hypot(p[j][0]-p[i][0],p[j][1]-p[i][1])<reach: j+=d
            return p[min(max(j,0),len(p)-1)]
        for i in range(1,len(p)-1):
            a,b,c=far(i,-1),p[i],far(i,1); u=math.atan2(b[1]-a[1],b[0]-a[0]); v=math.atan2(c[1]-b[1],c[0]-b[0]); t=abs(math.degrees((v-u+math.pi)%(2*math.pi)-math.pi))
            if t>turn: cut.append((t,i))
        keep=[]
        for t,i in sorted(cut,reverse=True):
            if all(math.hypot(p[i][0]-p[j][0],p[i][1]-p[j][1])>45 for j in keep): keep.append(i)
        L=lambda s:sum(math.hypot(s[k+1][0]-s[k][0],s[k+1][1]-s[k][1]) for k in range(len(s)-1))
        e=[0]+sorted(keep)+[len(p)-1]; pcs=[p[a:b+1] for a,b in zip(e,e[1:])]; pcs=[s for s in pcs if len(s)>1]
        if len(pcs)<2 or min(map(L,pcs))<60: out.append(q); continue
        for k,s in enumerate(pcs): out.append(S(s,0,q.st if k==0 else 0,q.en if k==len(pcs)-1 else 0,q.fl,q.ang))
    return out
def zigzag(ss,**k): return len(split(ss,**k))>len(ss)
