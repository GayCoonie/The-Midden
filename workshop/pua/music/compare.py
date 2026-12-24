"""compare.py FAM - how much of each printed sign the ink misses, and how much ink has no print: worst first"""
import mstore; from mstore import *; from names import *; import drawgl; from texts import TX; import drawn
from scipy.ndimage import distance_transform_edt as edt
import cv2; from multiprocessing import Pool
sys.path[:0]=['/home/claude/w/code']; fam=sys.argv[1]; G=pickle.load(open(f'/tmp/mus/ink_{fam}.pkl','rb')); KK=.1      # pixels to the unit: 40 to a space
def one(c):
    m=mpic(c); o=D[c][2]; q=G[c]; h=m.shape[0]//4; x0=min(int(q.x.min()),-o*2.5)-20; w=int((max(int(q.x.max()),(m.shape[1]-o)*2.5)-x0)*KK)+8
    base=1200//4; a=drawgl.raster(q,h+40,w,KK,-x0*KK,base+20,ss=1)<128; b=np.zeros_like(a); s=cv2.resize(m.astype(np.uint8)*255,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)>100; X=int((-o*2.5-x0)*KK); b[20:20+s.shape[0],X:X+s.shape[1]]=s[:, :b.shape[1]-X]
    da=edt(~a) if a.any() else np.full(a.shape,99.); db=edt(~b); t=40*.10; n=max(1,b.sum()); u=max(1,a.sum()); return c,float((b&(da>t)).sum()/n),float((a&(db>t)).sum()/u),float(da[b].max()/40),float(db[a].max()/40) if a.any() else 0
if __name__=='__main__':
    C=[c for c in G if c in D and c not in TX and c not in drawn.OWN]
    with Pool(4) as p: R=p.map(one,C,chunksize=16)
    bad=sorted([r for r in R if r[1]>.02 or r[2]>.03 or r[3]>.30 or r[4]>.30],key=lambda r:-max(r[1],r[2],r[3]*.3,r[4]*.3)); print(len(C),'bad',len(bad)); print(' '.join('%X:%.2f/%.2f/%.1f/%.1f'%r for r in bad)); pickle.dump(bad,open(f'/tmp/mus/bad_{fam}.pkl','wb'))
