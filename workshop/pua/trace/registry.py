"""registry.py - the scripts of the registry (UCSUR) that Catrinity's chart keeps a place for or leaves free, and a few that Fairfax HD puts on free places.
The pen paths are found in pictures (regpics.py). table(st) -> {code: record}, like the tables of the chart. KIND[c]: 'letters' (takes the signs of its script) or 'registry'."""
from parts import *
import parts,tracer,json,os
DIR=os.path.dirname(os.path.abspath(__file__)); M={int(k,16):v for k,v in json.load(open(DIR+'/regnames.json')).items()}; _P={}; W0=300; _old=parts.pic
def rpic(c):
    if c not in M: return _old(c)
    p=os.getpid()
    if p not in _P: _P.clear(); _P[p]=np.load(DIR+'/regpics.npz')
    return np.unpackbits(_P[p]['%X'%c])[:760*1100].reshape(760,1100).astype(bool)
parts.pic=rpic; tracer.pic=rpic
OFF=W0/K      # the picture's left edge lies this far left of the letter's own zero
def bounds(c):
    a=rpic(c); y,x=np.where(a)
    return None if not len(x) else (x.min()/K-OFF,(BASE-y.max()-1)/K,(x.max()+1)/K-OFF,(BASE-y.min())/K)
BD={}
for c in M: BD[c]=bounds(c)
JOIN={'Syai','Sarkai','Tahano Veno'}; WIDE={'Pikto','Tahano Veno','Titi Pula','Shidinn','Ophidian','Orokin'}
MARKS={c for c,b in BD.items() if b and b[0]<-25 and b[2]<160 and M[c][0] not in('Orokin',) or b and M[c][0]=='Orokin' and 0xEB20<=c<=0xEB2F}
WITH={M[c][0] for c in MARKS}; KIND={c:'letters' if M[c][0] in WITH else 'registry' for c in M}
FITR={'W':(.95,1.15),'R':(1.12,1.17)}; FITW={'W':(1.02,1.10),'R':(1.06,1.12)}; FITS={'W':(1.45,1.12),'R':(1.55,1.14)}
def thick(c):
    """solid places that are not dots"""
    import cv2; from scipy.ndimage import distance_transform_edt as edt
    a=rpic(c); y,x=np.where(a); a=np.pad(a[y.min():y.max()+1,x.min():x.max()+1],2); d=edt(a)/K; n,L,q,_=cv2.connectedComponentsWithStats((d>58).astype(np.uint8)); 
    if n<2: return False
    ox,oy=x.min()-2,y.min()-2; sp=specks(c)
    for i in range(1,n):
        px,py=(q[i][0]+q[i][2]/2+ox)/K,(BASE-(q[i][1]+q[i][3]/2+oy))/K
        if not any(s[3][0]-5<px<s[3][2]+5 and s[3][1]-5<py<s[3][3]+5 for s in sp): return True
    return False
_thick=thick; SOLID={}
def thick(c):
    if not SOLID and os.path.exists(DIR+'/regtraces.pkl'): import pickle; a,b=pickle.load(open(DIR+'/regtraces.pkl','rb')); SOLID.update(a); parts._tr.update(b)
    if c not in SOLID: SOLID[c]=_thick(c)
    return SOLID[c]
def fit(st,c): s=M[c][0]; return (FITS if s=='Sadalian' else FITW if s in WIDE else FITR)[st]
KEEP={0xE896,0xE8A4,0xE891}      # letters that the habits of a hand would make too much like others
BYHAND={0xE636:'40,0 40,560!;~40,560 85,575 130,470 165,290 200,150 240,110 290,190 325,330 345,480;345,0 345,480'}      # two lines too close for the tracer
def one(st,c):
    s,n=M[c]; b=BD[c]
    if c in BYHAND: kx,ky=fit(st,c); return ink(sh(parse(BYHAND[c]),lambda x,y:(x*kx,y*ky)),'LGX')
    if b is None: return dict(k='ink',ss=[],cls='LGX',hs=1.0,m=None,mark=None,adv=0 if 'CARTOUCHE' in n else round((1000 if s in WIDE else 500)*fit(st,c)[0]*(.55 if 'SPACE' in n else 1)))
    kx,ky=fit(st,c); kw=dict(fit=(kx,ky)); solid=thick(c)
    if c in MARKS:
        cy=(b[1]+b[3])/2; w='bottom' if cy<-40 else 'top' if cy>430 else 'mid'; r=(sign if solid else traced)(st,c,mark=w,**kw); return r
    wk=.80 if s=='Sadalian' else .9 if s in('Pikto','Voynich','Tahano Veno','Seussian Latin Extensions') else .62 if 0xEC70<=c<=0xEC79 else 1.0
    r=(sign if solid else traced)(st,c,wk=wk,**kw)
    if s in JOIN and (b[0]<=3 or b[2]%500<4 or b[2]%500>496):
        cell=1000 if b[2]>560 else 500
        for q in r['ss']:      # lines that reach the edge of the cell go a little over it
            if q.kind!=STROKE: continue
            for i in(0,-1):
                x,y,w=q.p[i]; u=x/kx-OFF
                if u<60: q.p[i]=((OFF-18)*kx,y,w)
                elif u>cell-60: q.p[i]=((OFF+cell+18)*kx,y,w)
        r['ss']=sh(r['ss'],lambda x,y:(x-OFF*kx,y)); r['adv']=round(cell*kx)
    return r
def pre(cs,n=4):
    solid=[c for c in cs if BD[c] and thick(c)]; parts.presign(solid,n); parts.pretrace([c for c in cs if BD[c] and c not in set(solid)],n=n)
def table(st,cs=None): cs=cs or sorted(M); pre(cs); return {c:one(st,c) for c in cs}
if __name__=='__main__':
    import time,re; from render import *; t=time.time(); st=sys.argv[1]; out=sys.argv[2]; W=sys.argv[3].split(','); cs=[c for c in sorted(M) if M[c][0] in W]; D=table(st,cs); print(len(cs),'traced',time.time()-t)
    if os.environ.get('HAND'):
        sys.path.append('/home/claude/w/pua'); import hands
        for c,r in D.items():
            if r['ss'] and not r.get('mark') and r['cls'] in('LGX','SCR'): r['ss'],h=hands.take(os.environ['HAND'],r['ss'],c)
    G=inked(st,{c:r for c,r in D.items() if r['ss']},'rg%d'%os.getpid()); print('inked',time.time()-t)
    import cairocffi as cairo; from mended import cpath
    s=.075; w=84; cols=24; n=len(cs); sf=cairo.ImageSurface(cairo.FORMAT_RGB24,cols*w,-(-n//cols)*(w+12)); c=cairo.Context(sf); c.set_source_rgb(1,1,1); c.paint()
    for i,k in enumerate(cs):
        x,y=i%cols*w,i//cols*(w+12); c.set_source_rgb(.8,.1,.1); c.set_font_size(9); c.move_to(x+2,y+9); c.show_text('%X'%k)
        if k not in G: continue
        g=G[k]; x0=0 if D[k].get('adv') else -g.x.min(); ox=x+14+(30 if D[k].get('mark') else x0*s); c.set_source_rgb(0,0,0); cpath(c,g,ox,y+68,s); c.fill()
    sf.write_to_png(out)
