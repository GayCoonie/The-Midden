"""tracelogo.py - reads the shapes of the logos from pictures of them (900 pixels, black on white) and stores them in the grid of the icons: logos.pkl {name: [[outer ring, hole, ...], ...]}
The pictures: Font Awesome Free's brand icons (CC BY 4.0) and Font Logos (drawings in the public domain), printed by a browser. The files' own points are not read."""
import sys,os,pickle,numpy as np,cv2
from multiprocessing import Pool
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity
SRC='/tmp/code/lg/'
def one(f):
    a=255-cv2.imread(SRC+f,0); 
    if a.max()<50: return f[:-4],[]
    from skimage.measure import find_contours
    a=np.pad(a.astype(float),2); P=[]
    for r in find_contours(cv2.GaussianBlur(a,(0,0),1.0),127.5):
        if len(r)<12: continue
        p=Polygon([(x,y) for y,x in r]).buffer(0)
        if p.area<60: continue
        s=sum(u[1]*v[0]-v[1]*u[0] for u,v in zip(r,np.roll(r,-1,0))); P.append((p,s))
    big=max(P,key=lambda z:z[0].area)[1]>0
    P.sort(key=lambda z:-z[0].area); g=Polygon()
    for p,s in P: g=g.union(p) if (s>0)==big else g.difference(p)
    g=g.simplify(.55); x0,y0,x1,y1=g.bounds; k=94/max(x1-x0,y1-y0)
    g=affinity.affine_transform(g,[k,0,0,k,50-k*(x0+x1)/2,50-k*(y0+y1)/2])
    G=[z for z in (g.geoms if hasattr(g,'geoms') else [g]) if z.geom_type=='Polygon' and z.area>.35]
    return f[:-4],[[[(round(x,2),round(y,2)) for x,y in r.coords[:-1]] for r in [z.exterior,*z.interiors]] for z in G]
if __name__=='__main__':
    with Pool(4) as p: D=dict(p.imap_unordered(one,sorted(x for x in os.listdir(SRC) if x.endswith('.png')),chunksize=20))
    pickle.dump(D,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logos.pkl'),'wb')); print(len(D),sum(len(r) for g in D.values() for z in g for r in z),[n for n in D if not D[n]])
