"""lost.py [STORE ...] - which parts of a letter did the stored pen path lose? Short bars that only just stick out of a stem were taken for spurs when the paths were made (Osage 𐓭, Yi ꂼ, Hmong 𖬥).
The plain letter is drawn as a picture, 4 units to the pixel. What the path doesn't cover, as wide as the letter is there, counts as lost if it is larger than a corner.
Writes lost.json: {store: {number: [[x0, y0, x1, y1, half width, size], ...]}}, a stroke for every lost part, from the path to the end of the part, in the units of the store"""
import sys,os,json,struct,math,time,collections; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np, cv2, freetype; from multiprocessing import Pool
import paths as fhink,zig; from outl import read_skb
cv2.setNumThreads(1); Z=4.; PAD=14; SUB='/home/claude/w/out/sub/'; _f={}; EL=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))
def face(s):
    if s not in _f: _f[s]=freetype.Face(SUB+s+'.ttf'); _f[s].set_pixel_sizes(0,250)
    return _f[s]
def plain(s,k):
    """the letter as a picture, and where its left upper corner is, in pixels"""
    F=face(s); F.load_glyph(k,freetype.FT_LOAD_NO_HINTING|freetype.FT_LOAD_RENDER); b=F.glyph.bitmap
    if not b.width or not b.rows: return None,0,0
    a=np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]; return np.pad((a>127).astype(np.uint8),PAD),F.glyph.bitmap_left-PAD,-F.glyph.bitmap_top-PAD
def dense(p,step=1.5):
    p=np.asarray(p,float); 
    if len(p)<2: return p
    d=np.hypot(*np.diff(p,axis=0).T); L=np.concatenate([[0],np.cumsum(d)]); n=max(2,int(L[-1]/step)+1); t=np.linspace(0,L[-1],n); return np.stack([np.interp(t,L,p[:,0]),np.interp(t,L,p[:,1])],1)
def cover(M,ss,ox,oy,more=2.6):
    h,w=M.shape; D=cv2.distanceTransform(M,cv2.DIST_L2,3); D3=cv2.dilate(D,np.ones((5,5),np.uint8)); med=float(np.median(D3[D3>0])) if M.any() else 5; C=np.zeros((h,w),np.uint8); Q=[]; g=[]
    for q in ss:
        P=np.array([[v[0]/Z-ox,-v[1]/Z-oy] for v in q.p],float)
        if q.kind==2: g.append(np.round(P*16).astype(np.int32)); Q.append(dense(np.vstack([P,P[:1]]))); continue
        if q.kind==1: cv2.circle(C,(int(round(P[0,0])),int(round(P[0,1]))),int(math.ceil(q.p[0][2]/Z+more)),1,-1); Q.append(P[:1]); continue
        if q.kind==3: continue
        P=dense(np.vstack([P,P[:1]]) if q.fl&1 else P); Q.append(P)
        for x,y in P:
            i,j=int(round(x)),int(round(y)); r=float(D3[j,i]) if 0<=j<h and 0<=i<w else med; cv2.circle(C,(i,j),int(math.ceil(max(r,2)+more)),1,-1)
    if g: t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,g,1,shift=4); C|=cv2.dilate(t,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    return C,D,(np.vstack(Q) if Q else np.zeros((0,2)))
def one(a):
    s,k,b=a
    try: M,ox,oy=plain(s,k)
    except Exception: return s,k,None
    if M is None: return s,k,None
    ss=zig.strokes(b); C,D,Q=cover(M,ss,ox,oy); L=cv2.morphologyEx(M&(1-C),cv2.MORPH_OPEN,EL); 
    if not L.any() or not len(Q): return s,k,None
    n,lab,st,cen=cv2.connectedComponentsWithStats(L,connectivity=8); out=[]
    for i in range(1,n):
        if st[i,4]<30: continue
        y,x=np.where(lab==i); P=np.stack([x,y],1).astype(float); dq=np.sqrt(((P[:,None]-Q[None,::2])**2).sum(2)) if len(P)*len(Q)<4e6 else np.sqrt(((P[::7,None]-Q[None,::2])**2).sum(2))
        near=dq.min(1); 
        if len(near)!=len(P): P=P[::7]
        end=P[near>=near.max()-3.2].mean(0); inner=float(D[lab==i].max()); q0=Q[::2][int(dq[int(near.argmin())].argmin())]; c=cen[i]; q1=Q[::2][int(((Q[::2]-c)**2).sum(1).argmin())]
        out.append([round(float(v),1) for v in((q1[0]+ox)*Z,-(q1[1]+oy)*Z,(end[0]+ox)*Z,-(end[1]+oy)*Z,inner*Z,float(st[i,4])*Z*Z,float(near.max())*Z)])
    return s,k,out or None
def main(stores):
    t=time.time(); W=fhink.W; res={}
    with Pool(4) as p:
        for s in stores:
            sk=read_skb(fhink.O+f'sk_{s}.skb'); own=fhink.written(s); R=p.map(one,[(s,k,b) for k,b in sk.items() if k not in own],chunksize=200); res[s]={str(k):o for _,k,o in R if o}
            print(s,len(sk),'letters,',len(res[s]),'with a part that the path does not cover, %.0f s'%(time.time()-t),flush=True)
    old=json.load(open('/home/claude/w/pua/repair/lost_all.json')) if os.path.exists('/home/claude/w/pua/repair/lost_all.json') else {}; old.update(res); json.dump(old,open('/home/claude/w/pua/repair/lost_all.json','w'))
if __name__=='__main__': main(sys.argv[1:] or [s for s in fhink.GIDS if s!='NotoSansSignWriting'])
