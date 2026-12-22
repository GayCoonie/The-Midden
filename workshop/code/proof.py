import sys
from skb import *
from wode_latin import W
from ring_latin import R
def nolim(ss):
    for s in ss: s.fl|=NOLIM
    return ss
def ink(D,style,params):
    keys=list(D); recs=[pack(i+1,nolim(parse(D[k][1])),D[k][0],fine=1) for i,k in enumerate(keys)]
    out=run(style,recs,params); vals=list(out.values()); return dict(zip(keys,vals)),out
PW="H=47 FRAC=0 ROUGH=1.1 SLIT=1.1 SPLAT=0.8"; PR="H=68 TOL=1.15 BLUR=2 TOOTH=0.17 GAPMIN=14 GAP=0.14 FLARE=0.22 PITCH=0.60 NMAX=4 MOAT=9 NICK=1"
def lines(o,ls): return [[o.get(c) for c in l] for l in ls]
if __name__=='__main__':
    T=["abcdefghijklmnopqrstuvwxyz","ABCDEFGHIJKLM","NOPQRSTUVWXYZ","0123456789 &?!.,:;'\"","(){}[]<>/\\|-_=+*~#%$@","The quick brown fox jumps","over the lazy dog; Raccoon"]
    a,_=ink(W,'W',PW); sheet(lines(a,T),'/home/claude/w/wip/wode_ascii_01.png',size=104,w=1500,lead=1.32)
    b,_=ink(R,'R',PR); sheet(lines(b,T),'/home/claude/w/wip/ring_ascii_01.png',size=96,w=1500,lead=1.36)
