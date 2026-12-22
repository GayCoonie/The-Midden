"""egycheck.py - Egyptian Hieroglyphs Extended-A against the pictures in Unicode's own chart (data/U13460.pdf, looked at, never traced). Writes out/egycheck.json, worst first."""
import re,subprocess,json,sys,os,numpy as np,cv2
from ucd import *; from store import unpack; from outl import read_skb; from skb import *; import mend as MD
O='/home/claude/w/out/'; PDF='/home/claude/w/data/U13460.pdf'; DPI=360
def cells():
    x=subprocess.run(['pdftotext','-bbox',PDF,'-'],capture_output=True,text=True).stdout; pages=x.split('<page ')[1:]; out={}
    for n,p in enumerate(pages):
        w=[(float(a),float(b),float(c),float(d),t) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(1[34][0-9A-F]{3})</word>',p)]
        w=[q for q in w if 115<q[1]<740 and int(q[4],16)>=0x13460]
        if len(w)<60 or len({q[4] for q in w})<.9*len(w): continue
        base=f'/tmp/tw/ch{n+1}'; subprocess.run(['pdftoppm','-r',str(DPI),'-gray','-f',str(n+1),'-l',str(n+1),PDF,base],check=True); f=[g for g in os.listdir('/tmp/tw') if re.match(rf'ch{n+1}-\d+\.pgm',g)][0]; im=cv2.imread('/tmp/tw/'+f,0); os.remove('/tmp/tw/'+f); k=DPI/72
        for a,b,c,d,t in w:
            xc=(a+c)/2; cell=im[int((b-31.6)*k):int((b-.6)*k),int((xc-14.2)*k):int((xc+14.2)*k)]; out.setdefault(int(t,16),cell)
    return out
def clean(m):
    """without the ruling of the table: rows and columns at the edge that are dark nearly all the way"""
    m=m.astype(np.uint8).copy(); H,W=m.shape
    for x in [*range(12),*range(W-12,W)]:
        if m[:,x].mean()>.55: m[:,x]=0
    for y in [*range(12),*range(H-12,H)]:
        if m[y].mean()>.55: m[y]=0
    n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    for j in range(1,n):
        x,y,w,h,a=st[j]
        if (x<=3 or y<=3 or x+w>=W-3 or y+h>=H-3) and (min(w,h)<=5 or a<90): m[l==j]=0
    return m
def norm(m,s=96):
    ys,xs=np.nonzero(m)
    if not len(ys): return None
    m=m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8); h,w=m.shape; f=s/max(h,w); q=cv2.resize(m*255,(max(1,round(w*f)),max(1,round(h*f))),interpolation=cv2.INTER_AREA)>70; z=np.zeros((s+8,s+8),np.uint8); y=(s+8-q.shape[0])//2; x=(s+8-q.shape[1])//2; z[y:y+q.shape[0],x:x+q.shape[1]]=q; return z
def dist(a,b):
    da=cv2.distanceTransform(1-a,cv2.DIST_L2,5); db=cv2.distanceTransform(1-b,cv2.DIST_L2,5); u=db[a>0]; v=da[b>0]; return float(u.mean()+v.mean()),float(max(np.percentile(u,98),np.percentile(v,98)))
def mine(d,k=.22):
    a,ss=unpack(d); ps=[q.p for q in ss if q.kind==FILL]; A=np.concatenate([np.asarray([(p[0],p[1]) for p in c]) for c in ps]); lo=A.min(0)-10; hi=A.max(0)+10; k=min(k,400/max(hi-lo)); return MD.raster(ps,lo[0],hi[1],int((hi[0]-lo[0])*k)+2,int((hi[1]-lo[1])*k)+2,k)
if __name__=='__main__':
    C=cells(); raw=read_skb(O+'raw_xegy.skb'); print('cells',len(C),'signs',len(raw)); how=json.load(open(O+'egy_how.json')); R=[]; np.save('/tmp/tw/cells.npy',np.array([0])); import pickle; pickle.dump(C,open('/tmp/tw/cells.pkl','wb'))
    for c in in_block('Egyptian Hieroglyphs Extended-A'):
        if c not in C: R.append((99,99,c,'no cell')); continue
        if c not in raw: R.append((50,50,c,'composed')); continue
        a=norm(mine(raw[c])); b=norm(clean(C[c]<150))
        if b is None: R.append((98,98,c,'blank cell')); continue
        m,p=dist(a,b); R.append((round(m,2),round(p,1),c,how.get(str(c),'')))
    R.sort(reverse=True); json.dump(R,open(O+'egycheck.json','w')); m=np.array([r[0] for r in R if r[0]<50]); print('distance percentiles',np.percentile(m,[50,90,95,98,99]).round(2)); print('over 5:',(m>5).sum(),'over 4:',(m>4).sum(),'over 3:',(m>3).sum()); print(R[:12])
