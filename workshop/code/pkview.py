"""pkview.py STYLE REGEX out.png [cols size w] - contact sheet from the core glyph pickle"""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,pickle,re,types,numpy as np
from skb import sheet
st,rx,out=sys.argv[1:4]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 26; size=int(sys.argv[5]) if len(sys.argv)>5 else 60; w=int(sys.argv[6]) if len(sys.argv)>6 else 1500
D=pickle.load(open(f'/home/claude/w/out/{st}_lgc.pkl','rb'))
class G: pass
L=[]
for k,v in D.items():
    if re.search(rx,k):
        g=G(); g.adv,g.ends,g.on,g.x,g.y,g.dx,g.dy=v; g.bbox=(g.x.min(),g.y.min(),g.x.max(),g.y.max()) if len(g.x) else (0,0,0,0); L.append(g)
print(len(L)); lim=int(sys.argv[7]) if len(sys.argv)>7 else 400; L=L[:lim]
sheet([L[i:i+cols] for i in range(0,len(L),cols)],out,size=size,w=w,lead=1.3)
