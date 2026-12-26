"""musicsigns.py W|R OUT - the notation signs of ordinary Unicode get the handwritten lines of the Music file (pua/music/hand), at the place and size they had.  WS, HAND, FAM as everywhere. Changes OUT/sk_NotoMusic.skb and OUT/sk_liv.skb (flat, natural, sharp). Run it after habit.py, before reink.py"""
import sys,os,json,struct,re; ST,OUT=sys.argv[1:3]; sys.argv=['x']; sys.path[:0]=['/home/claude/w/pua/music']; os.chdir('/home/claude/w/pua/music')
from mus import *; import mus; from skb import pack,write_skb,read_oub; from outl import read_skb
MAP={}
for n,d in json.load(open('/tmp/apt/ms/x/smufl/glyphnames.json')).items():
    if 'alternateCodepoint' in d: MAP[int(d['alternateCodepoint'][2:],16)]=int(d['codepoint'][2:],16)
KEEP={0x266D,0x266E,0x266F,0x1D125,0x1D126,0x1D1AF,0x1D132,0x1D133,0x1D13A,0x1D13B,0x1D13C,0x1D17F,0x1D199,0x1D1A6,0x1D1A7,0x1D1A8,0x1D1D2}      # too small for these lines, of another width, or another form of the sign
import store; W_=pickle.load(open('/home/claude/w/out/where.pkl','rb')); OLD=os.path.join(OUT,'old150'); by={}
for u,c in MAP.items():
    if u in W_ and u not in KEEP and W_[u][0] in('NotoMusic','liv') and not 0xE1D0<=c<=0xE1DF: by.setdefault(W_[u][0],[]).append((u,c,W_[u][1]))
H=HSS[ST]; n=0
for s,L in by.items():
    p=f'{OUT}/sk_{s}.skb'; sk=read_skb(p); q=f'{OLD}/{ST}_{s}.oub'; ob=dict(read_oub(q if os.path.exists(q) else f'{OUT}/{ST}_{s}.oub'))
    for u,c,k in L:
        r=handlines(ST,c)
        if r is None or k not in ob: continue
        g=ob[k]; x0,x1,y0,y1=g.x.min(),g.x.max(),g.y.min(),g.y.max(); ss=r['ss']; P=[(x,y,(w if z.kind==DOT else 0)) for z in ss for x,y,w in z.p]; a0,a1,b0,b1=min(x-w for x,y,w in P),max(x+w for x,y,w in P),min(y-w for x,y,w in P),max(y+w for x,y,w in P)
        z=((y1-y0)-1.1*H)/(b1-b0) if (y1-y0)>.6*(x1-x0) else ((x1-x0)-1.1*H)/(a1-a0); mx,my,cx,cy=(a0+a1)/2,(b0+b1)/2,(x0+x1)/2,(y0+y1)/2
        ss=[S([((x-mx)*z+cx,(y-my)*z+cy,(w*z if q_.kind==DOT else max(.8 if ST=='W' else .7,w*(z*.75+.25)))) for x,y,w in q_.p],q_.kind,q_.st,q_.en,q_.fl,q_.ang) for q_ in ss]
        key,seed,hs,adv,fine,_=struct.unpack_from('<IIffHH',sk[k],0); sk[k]=pack(key,ss,adv,1.,seed,fine); n+=1
    write_skb(p+'.new',list(sk.values())); os.replace(p+'.new',p)
print(ST,mus.HAND,n,'signs')
