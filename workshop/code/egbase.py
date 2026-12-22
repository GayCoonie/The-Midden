"""egbase.py - inks the 1,072 core hieroglyphs again with a stronger line, so that they sit level with Extended-A, and splices them into the historic outlines."""
import re,struct,subprocess
from fontTools.ttLib import TTFont
from store import skb,unpack; from skb import pack,write_skb,S
O='/home/claude/w/out/'
order=TTFont(O+'sub/his.ttf',lazy=True).getGlyphOrder(); K=[i for i,n in enumerate(order) if re.match(r'u13[0-4][0-9A-F]{2}',n) and i in skb('his')]
R=[]
for k in K:
    adv,ss=unpack(skb('his')[k]); R.append(pack(k,[S([(x,y,w*1.45 if q.kind==0 else w) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss],adv))
write_skb(O+'sk_egbase.skb',R)
P={}
for l in open('params.sh'):
    m=re.match(r'(\w+)="(.*)"',l)
    if m: P[m[1]]=m[2].split()
def records(p):
    d=open(p,'rb').read(); n=struct.unpack_from('<I',d,4)[0]; o=8; out=[]
    for _ in range(n):
        s=o; h=struct.unpack_from('<IhhhhhHHh',d,o); nc,npt,ax=h[6],h[7],h[8]; o+=20+2*nc+npt+4*npt+(4*npt if ax>0 else 0); out.append((h[0],d[s:o]))
    assert o==len(d),(o,len(d)); return d[:4],out
if __name__=='__main__':
    for st in 'WR':
        subprocess.run(['./brush',st,O+'sk_egbase.skb',O+f'{st}_egbase.oub']+P['HIS'+st]+['WEDGE=40','PCT=0.60','RHO=0.24','KAP=1.5','AXIS=0'],check=True)
        new=dict(records(O+f'{st}_egbase.oub')[1]); m,old=records(O+f'{st}_his.oub'); rec=[new.get(k,b) for k,b in old]
        open(O+f'{st}_his.oub.tmp','wb').write(m+struct.pack('<I',len(rec))+b''.join(rec)); subprocess.run(['mv',O+f'{st}_his.oub.tmp',O+f'{st}_his.oub']); print(st,'spliced',sum(k in new for k,_ in old),'of',len(new))
