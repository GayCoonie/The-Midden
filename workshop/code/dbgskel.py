if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import subprocess,sys,struct
from outl import *
f=TTFont('/home/claude/w/src/noto/megamerge/NotoSansLiving-Regular.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap()
c=int(sys.argv[1],16); p=polys(gs,cm[c]); print(cm[c],len(p),[ (min(q[0] for q in x),max(q[0] for q in x),min(q[1] for q in x),max(q[1] for q in x)) for x in p])
write_skb('/tmp/a.skb',[packpoly(c,p,gs[cm[c]].width)]); subprocess.run(['./skel','/tmp/a.skb','/tmp/b.skb'],check=True)
d=read_skb('/tmp/b.skb')[c]; ns=struct.unpack_from('<H',d,18)[0]; o=20
for i in range(ns):
    k,s,e,fl,n,a=struct.unpack_from('<BBBBHf',d,o); o+=10; q=np.frombuffer(d,'<f4',3*n,o).reshape(-1,3); o+=12*n; print(k,fl,n,q[0].round(1),q[-1].round(1),'w',q[:,2].min().round(2),q[:,2].max().round(2))
