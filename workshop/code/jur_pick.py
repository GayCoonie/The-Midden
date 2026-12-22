"""jur_pick.py - accept a GlyphWiki drawing only when every stroke has a partner both ways and the match is mutual; otherwise trace the Unifont drawing."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import numpy as np,json,cv2
from scipy.spatial import cKDTree
src=open('jur_match2.py').read()
exec(src.split("print('candidates',len(N))")[0]); exec(src[src.index('import px2path'):src.index("UP=[")]); UP=[upts(c) for c in xs]
S=np.load(O+'jur_S.npy'); S2=np.load(O+'jur_S2.npy')
def sq(p):
    mn=p.min(0); sz=np.maximum(p.max(0)-mn,1); t=np.where(sz/sz.max()>.45,54/sz,54/sz.max()); return (p-mn-sz/2)*t+32
def hd(a,b):
    A1,B1=sq(a),sq(b); d1=cKDTree(B1).query(A1)[0]; d2=cKDTree(A1).query(B1)[0]; return max(d1.max(),d2.max()),(d1.mean()+d2.mean())/2
pick={}; info={}
for j,c in enumerate(xs):
    if 'u%x'%c in D.d and D.get('u%x'%c): pick[c]='u%x'%c; info[c]=('cp',0,0); continue
    best=None
    for i in np.argsort(-S[j])[:14]:
        h,m=hd(UP[j],A[i])
        if best is None or m+.25*h<best[0]: best=(m+.25*h,i,h,m)
    _,i,h,m=best; info[c]=(N[i],round(float(h),1),round(float(m),2),round(float(S2[j,i]),2))
    if h<=6.4 and m<=1.95 and S2[j,i]>=.78: pick[c]=N[i]
# one drawing may serve only one character
from collections import defaultdict
inv=defaultdict(list)
for c,n in pick.items(): inv[json.dumps(D.get(n))].append(c)
dup=0
for k,L in inv.items():
    if len(L)>1:
        L.sort(key=lambda c:info[c][2]); 
        for c in L[1:]: del pick[c]; dup+=1
print('picked',len(pick),'dup dropped',dup,'of',len(xs)); json.dump({str(c):n for c,n in pick.items()},open(O+'jur_pick.json','w'))
def ic(p,s=.8):
    o=np.zeros((G,G),np.uint8); q=sq(p); o[np.clip(q[:,1].astype(int),0,63),np.clip(q[:,0].astype(int),0,63)]=1; o=cv2.dilate(o,np.ones((2,2),np.uint8)); return 255-cv2.resize(o*255,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
ks=[c for c in xs if c in pick and info[c][0]!='cp']; W=34; rows=[]; ni={n:i for i,n in enumerate(N)}
for a in range(0,len(ks),W):
    k=ks[a:a+W]; r=np.vstack([np.hstack([ic(UP[xs.index(c)]) for c in k]),np.hstack([ic(A[ni[pick[c]]]) for c in k])]); r=np.pad(r,((0,5),(0,W*r.shape[0]//2*1-0 if False else 0)),constant_values=190)
    w=W*51; r=np.pad(r,((0,0),(0,max(0,w-r.shape[1]))),constant_values=255)[:,:w]; rows.append(r)
cv2.imwrite('/tmp/jp.png',np.vstack(rows)); print(len(ks),np.vstack(rows).shape)
