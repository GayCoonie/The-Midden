"""jur_match2.py - which GlyphWiki drawing is which Jurchen character? The chart cells are looked at only to decide identity; no outline is taken from them."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import json,re,subprocess,os
import numpy as np,cv2
import kage; from ucd import *; from unif import bm
O='/home/claude/w/out/'; P='/home/claude/w/data/U18E00.pdf'
xs=in_block('Jurchen'); XS=set(xs); D=kage.Dic()
t=subprocess.run(['pdftotext','-bbox',P,'-'],capture_output=True,text=True).stdout; pg=0; pos={}
for l in t.split('\n'):
    if '<page ' in l: pg+=1
    m=re.search(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([0-9A-F]{5})<',l)
    if m and int(m[5],16) in XS and float(m[2])>60: pos.setdefault(int(m[5],16),(pg,float(m[1]),float(m[2])))
print('cells',len(pos)); R=600; im={}
G=64
def thin(a):
    a=(a>0).astype(np.uint8); 
    while True:
        ch=0
        for s in (0,1):
            p=np.pad(a,1); P2,P3,P4,P5,P6,P7,P8,P9=p[:-2,1:-1],p[:-2,2:],p[1:-1,2:],p[2:,2:],p[2:,1:-1],p[2:,:-2],p[1:-1,:-2],p[:-2,:-2]
            n=P2+P3+P4+P5+P6+P7+P8+P9; seq=[P2,P3,P4,P5,P6,P7,P8,P9,P2]; tr=sum(((seq[i]==0)&(seq[i+1]==1)).astype(np.uint8) for i in range(8))
            c=(P2*P4*P6==0)&(P4*P6*P8==0) if s==0 else (P2*P4*P8==0)&(P2*P6*P8==0)
            k=(a==1)&(n>=2)&(n<=6)&(tr==1)&c; ch+=int(k.sum()); a=np.where(k,0,a).astype(np.uint8)
        if not ch: return a
def norm(a):
    ys,xs_=np.nonzero(a)
    if len(xs_)<3: return None
    a=a[ys.min():ys.max()+1,xs_.min():xs_.max()+1]; h,w=a.shape; s=(G-10)/max(h,w,1); o=np.zeros((G,G),np.uint8); yy,xx=np.nonzero(a); y0=(G-h*s)/2; x0=(G-w*s)/2; return np.stack([(xx+.5)*s+x0,(yy+.5)*s+y0],1)
def field(pts,bl):
    o=np.zeros((G,G),np.float32); np.maximum.at(o,(np.clip(pts[:,1].astype(int),0,G-1),np.clip(pts[:,0].astype(int),0,G-1)),1.); o=cv2.GaussianBlur(o,(0,0),bl); o-=o.mean(); return o/(np.linalg.norm(o)+1e-9)
ref={}
def clean(a):
    n,lab,st,_=cv2.connectedComponentsWithStats(a,8); H=a.shape[0]
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if (y<=6 and h<14) or (y+h>=H-3 and h<14): a[lab==i]=0
    return a
for p in sorted({v[0] for v in pos.values()}):
    subprocess.run(['pdftoppm','-r',str(R),'-f',str(p),'-l',str(p),'-gray',P,'/tmp/jcp'],check=True); f=[x for x in os.listdir('/tmp') if x.startswith('jcp') and x.endswith('.pgm')][0]; g=cv2.imread('/tmp/'+f,0); os.remove('/tmp/'+f); k=R/72
    for c,(q,x,y) in pos.items():
        if q!=p: continue
        a=g[int((y-3)*k):int((y+21)*k),int((x+40)*k):int((x+72)*k)]; a=cv2.resize(255-a,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)>110; a=clean(a.astype(np.uint8)); n=norm(thin(a)); 
        if n is not None: ref[c]=n
print('refs',len(ref))
def gwpts(n):
    ss=kage.to_strokes(D.get(n)); L=[]
    for q in ss:
        for (x,y,_),(u,v,_) in zip(q.p,q.p[1:]):
            m=max(2,int(np.hypot(u-x,v-y)/8)); L+=[(x+(u-x)*i/m,-(y+(v-y)*i/m)) for i in range(m+1)]
    if len(L)<4: return None
    L=np.array(L); mn=L.min(0); sz=(L.max(0)-mn); s=(G-10)/max(sz.max(),1); return (L-mn)*s+(G-sz*s)/2
N=[];A=[]
for n in D.d:
    if re.match(r'(juchen-\d|fitzgerald_jur\d|neue_jurchen)',n):
        p=gwpts(n)
        if p is not None: N.append(n); A.append(p)
for c in xs:
    if 'u%x'%c in D.d:
        p=gwpts('u%x'%c)
        if p is not None: N.append('u%x'%c); A.append(p)
print('candidates',len(N))
M=96; GR=12; CH=8
def img(p,shear=0.):
    q=p.astype(np.float32).copy(); q[:,1]+=shear*(q[:,0]-q[:,0].mean()); mn=q.min(0); sz=np.maximum(q.max(0)-mn,1e-3); r=sz[0]/sz[1]; k=np.array([1.,1.]); 
    # stretch most of the way to the full box, but keep very thin shapes thin
    t=np.where(sz/ sz.max()>.38,(M-16)/sz*(sz/sz.max())**.35,(M-16)/sz.max()); q=(q-mn-sz/2)*t+M/2; o=np.zeros((M,M),np.uint8)
    o[np.clip(q[:,1].round().astype(int),0,M-1),np.clip(q[:,0].round().astype(int),0,M-1)]=1; return cv2.GaussianBlur(cv2.dilate(o,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.6)
def feat(I):
    gx=cv2.Sobel(I,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(I,cv2.CV_32F,0,1,ksize=3); m=np.hypot(gx,gy); a=(np.arctan2(gy,gx)%np.pi)/np.pi*CH; f=[]
    for c in range(CH):
        d=np.abs((a-c+CH/2)%CH-CH/2); w=np.clip(1-d,0,1)*m; w=cv2.GaussianBlur(w,(0,0),5.0); f.append(w[4::8,4::8])
    v=np.sqrt(np.stack(f).ravel()+1e-6); v-=v.mean(); return v/np.linalg.norm(v)
def dens(p): return p
F=np.stack([feat(img(p)) for p in A]); S=np.full((len(xs),len(N)),-1,np.float32)
for sh in (0.,.09,.17,.25):
    Q=np.stack([feat(img(ref[c],sh)) for c in xs]); S=np.maximum(S,Q@F.T)
import px2path
def upts(c):
    g=px2path.glyph(c); L=[]
    for q in g[1]:
        if len(q.p)==1: L.append((q.p[0][0],-q.p[0][1])); continue
        for (x,y,_),(u,v,_) in zip(q.p,q.p[1:]):
            m=max(2,int(np.hypot(u-x,v-y)/8)); L+=[(x+(u-x)*i/m,-(y+(v-y)*i/m)) for i in range(m+1)]
    L=np.array(L); mn=L.min(0); sz=(L.max(0)-mn); k=(G-10)/max(sz.max(),1); return (L-mn)*k+(G-sz*k)/2
UP=[upts(c) for c in xs]; Q=np.stack([feat(img(p)) for p in UP]); S2=Q@F.T
print('unifont top1 pct',np.percentile(S2.max(1),[1,5,10,25,50,75,90]).round(2))
S1=S; S=.75*S2+.25*S1
np.save(O+'jur_S.npy',S); np.save(O+'jur_S2.npy',S2); json.dump(N,open(O+'jur_names.json','w'))
i=S.argmax(1); top=S.max(1); print('top1 pct',np.percentile(top,[1,5,10,25,50,75,90]).round(2)); cpi={n:j for j,n in enumerate(N)}
ok=tot=0
for j,c in enumerate(xs):
    if 'u%x'%c in cpi:
        tot+=1; r=(S[j]>S[j,cpi['u%x'%c]]+.02).sum(); ok+=r==0
print('self check: code-point drawings that win their own cell',ok,'of',tot,'their score',np.percentile([S[j,cpi['u%x'%c]] for j,c in enumerate(xs) if 'u%x'%c in cpi],[5,25,50,75]).round(2))
import sys
if len(sys.argv)>1:
    T=[]
    ks=[c for c in xs if 'u%x'%c in cpi][:14]
    a=np.hstack([np.clip(cv2.resize(cv2.GaussianBlur((lambda o:(np.maximum.at(o,(np.clip(ref[c][:,1].astype(int),0,63),np.clip(ref[c][:,0].astype(int),0,63)),1.),o)[1])(np.zeros((G,G),np.float32)),(0,0),.7),None,fx=1.6,fy=1.6)*400,0,255) for c in ks])
    b=np.hstack([np.clip(cv2.resize(cv2.GaussianBlur((lambda o:(np.maximum.at(o,(np.clip(A[cpi['u%x'%c]][:,1].astype(int),0,63),np.clip(A[cpi['u%x'%c]][:,0].astype(int),0,63)),1.),o)[1])(np.zeros((G,G),np.float32)),(0,0),.7),None,fx=1.6,fy=1.6)*400,0,255) for c in ks])
    cv2.imwrite('/tmp/jdbg.png',255-np.vstack([a,b]))
