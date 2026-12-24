"""chartcmp.py FONT CHART.pdf WORKDIR - every private-use character beside the picture of it in Catrinity's chart (only looked at, nothing is taken from it).
Step 1 renders the 98 pages, step 2 cuts out each sign and scores how alike the two pictures are (1 = the same). WORKDIR/pairs.pkl: {code: (score, chart picture, own picture)}"""
import sys,os,csv,glob,subprocess,pickle,time
import numpy as np, cv2
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
FONT,PDF,WORK=sys.argv[1:4]; DPI=432; K=DPI/72; N=44
Image.MAX_IMAGE_PIXELS=None
def page(p): subprocess.run(['pdftoppm','-gray','-r',str(DPI),'-f',str(p),'-l',str(p),PDF,f'{WORK}/g'],check=True); return p
def ink(a):
    """dark picture cut to its ink"""
    y,x=np.where(a>70)
    if len(y)<6: return None
    return a[y.min():y.max()+1,x.min():x.max()+1]
def norm(a,keep=True):
    h,w=a.shape; k=(N-8)/max(h,w); s=(max(2,round(w*k)),max(2,round(h*k))) if keep else (N-8,N-8); b=cv2.resize(a,s,interpolation=cv2.INTER_AREA); o=np.zeros((N,N),np.uint8); y=(N-b.shape[0])//2; x=(N-b.shape[1])//2; o[y:y+b.shape[0],x:x+b.shape[1]]=b; return o
def like(a,b):
    r=0
    for keep in(True,False):
        p,q=(cv2.GaussianBlur(norm(z,keep).astype(np.float32),(0,0),1.9) for z in(a,b)); p-=p.mean(); q-=q.mean(); best=0
        for dx in(-2,0,2):
            for dy in(-2,0,2):
                s=np.roll(np.roll(q,dx,1),dy,0); best=max(best,float((p*s).sum()/np.sqrt((p*p).sum()*(s*s).sum()+1e-6)))
        r=max(r,best*(1 if keep else .97))
    return r
def cut(im,x,y,c=0):
    """the sign that belongs to one row: neighbours above and below are left out"""
    x0,x1=int((x+(-.7 if c<65536 else 2.3 if c<0x100000 else 4.6))*K),int((x+20.6)*K); y0,y1=int((y-3.5)*K),int((y+13.5)*K); a=255-im[max(0,y0):y1,x0:x1]; m=(a>70).astype(np.uint8); n,L,S,C=cv2.connectedComponentsWithStats(m,connectivity=8); mid=(y+5)*K-y0; keep=np.zeros_like(m)
    for i in range(1,n):
        if S[i,0]==0 and S[i,2]<4*K and n>2: continue      # the end of the number
        t,h=S[i,1],S[i,3]; edge=t==0 or t+h>=m.shape[0]
        if edge and abs(C[i][1]-mid)>4.2*K: continue
        if abs(C[i][1]-mid)<7.4*K: keep[L==i]=1
    return a*keep
def work(a):
    p,rows=a; im=np.array(Image.open(glob.glob(f'{WORK}/g-*{p:02d}.pgm')[0]).convert('L')); F=ImageFont.truetype(FONT,90,layout_engine=ImageFont.Layout.BASIC); o={}
    for c,x,y in rows:
        g=ink(cut(im,x,y,c)); t=Image.new('L',(420,260),0); ImageDraw.Draw(t).text((200,170),chr(c),font=F,fill=255,anchor='ls'); m=ink(np.array(t))
        o[c]=(like(g,m) if g is not None and m is not None else -1.,g,m)
    return o
if __name__=='__main__':
    t=time.time(); os.makedirs(WORK,exist_ok=True); from fontTools.ttLib import TTFont; cm=TTFont(FONT,lazy=True).getBestCmap(); P={}
    for r in list(csv.reader(open('/mnt/project-files/private-use-characters/catrinity-characters.csv',encoding='utf-8')))[1:]:
        c=int(r[0],16)
        if c in cm: P.setdefault(int(r[3]),[]).append((c,float(r[4]),float(r[5])))
    with Pool(4) as pool:
        if len(glob.glob(f'{WORK}/g-*.pgm'))<98: list(pool.imap_unordered(page,range(1,99),chunksize=2)); print('pages','%.0f s'%(time.time()-t),flush=True)
        R={}
        for o in pool.imap_unordered(work,sorted(P.items(),key=lambda q:-len(q[1])),chunksize=1): R.update(o)
    pickle.dump(R,open(f'{WORK}/pairs.pkl','wb')); s=np.array([v[0] for v in R.values()]); print(len(R),'%.0f s'%(time.time()-t),'no picture',int((s<0).sum()),'below .3',int(((s>=0)&(s<.3)).sum()),'below .5',int(((s>=0)&(s<.5)).sum()),'below .7',int(((s>=0)&(s<.7)).sum()),'middle %.2f'%np.median(s))
