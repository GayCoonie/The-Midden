"""fontcheck.py [Wodewose|Ringmend] - the finished fonts against the pen paths they were made from, for every encoded character.
 lost : a piece of pen path that has no ink over it in the font (longest run, in units)
 stray: a patch of ink further from every pen path than a stroke is wide (area, in square units / 1000)
 The widths outside Han are made anew for the finished files, so a glyph may stand further left or right than its path. The path is first moved sideways to where most of it is covered.
 Letters of the hand-drawn core (Latin, Greek, Cyrillic) and the characters drawn by rule have no path file; for them only an empty glyph counts. Writes out/fontcheck_FAMILY.json, worst first."""
import sys,json,time,struct
import numpy as np,cv2,freetype
from multiprocessing import Pool
from collections import defaultdict,Counter
from fontTools.ttLib import TTFont
from ucd import *; from store import *; from skb import *; from where import table
import extras
F='/home/claude/w/fonts/'; VN=['','Old','HanA','HanB','HanC','Signs','Duployan']; K=.1; G=None; PLAIN_='--plain' in sys.argv
def lines(ss,x0,y1,w,h):
    im=np.zeros((h,w),np.uint8); cut=np.zeros((h,w),np.uint8); g=lambda P: np.round(np.array([((p[0]-x0)*K,(y1-p[1])*K) for p in P])*16).astype(np.int32); i=0
    while i<len(ss):
        q=ss[i]
        if q.kind==FILL:
            L=[g(q.p)]
            while i+1<len(ss) and ss[i+1].kind==FILL and not ss[i+1].fl&NEWGRP: i+=1; L.append(g(ss[i].p))
            cv2.fillPoly(im,L,1,shift=4)
        elif q.kind==DOT: x,y=g(q.p[:1])[0]; cv2.circle(im,(int(x),int(y)),max(16,int(q.p[0][2]*K*8)),1,-1,shift=4)
        elif q.kind==CUT: cv2.polylines(cut,[g(q.p)],False,1,max(2,int(2*max(p[2] for p in q.p)*K)+1),shift=4)
        elif len(q.p)==1: x,y=g(q.p)[0]; cv2.circle(im,(int(x),int(y)),16,1,-1,shift=4)
        else: cv2.polylines(im,[g(q.p)],bool(q.fl&CLOSED),1,1,shift=4)
        i+=1
    return im&(1-cv2.dilate(cut,np.ones((5,5),np.uint8)))
OVER={*extras.BESIDE,*extras.VOICE,*extras.CORNER,*extras.TONE}      # written back over the character before them, a whole cell to the left
def beside(I,P,most=60):
    """P moved sideways by up to 600 units, to where most of it lies on the ink I"""
    a,b=cv2.copyMakeBorder(I,0,0,most,most,cv2.BORDER_CONSTANT).astype(np.float32),P.astype(np.float32); s=cv2.matchTemplate(a,b,cv2.TM_CCORR)[0]; m=s.max(); d=min(np.flatnonzero(s>=m-.5),key=lambda i:abs(i-most))-most
    if d==0: return P
    q=np.zeros_like(P); q[:,max(0,d):P.shape[1]+min(0,d)]=P[:,max(0,-d):P.shape[1]-max(0,d)]; return q
def first():
    """In Mongolian and some other scripts the font starts from another form of the letter than the source font does. {character: number of the path it really shows}"""
    import glob,os; sys.path.append('/home/claude/w/rules'); import book; o={}
    for p in glob.glob('/home/claude/w/rules/sol/*_????.json'):
        d=book.load(p); s=os.path.basename(p)[:-10]
        if 'CM' in d: f=TTFont(O+f'sub/{s}.ttf',lazy=True); o.update({(s,c):f.getGlyphID(g) for c,g in d['CM'].items()})
    return o
def init(fam):
    global G; WT,_=table(); own=first(); G=(fam,{c:(s,own.get((s,c),k)) for c,(s,k) in WT.items()},{})
def face(fam,i):
    c=G[2]
    if i not in c: p=f'{F}{fam}{VN[i]}-Regular.ttf'; f=freetype.Face(p); f.set_pixel_sizes(0,int(1000*K)); t=TTFont(p,lazy=True); go={n:j for j,n in enumerate(t.getGlyphOrder())}; c[i]=(f,{u:go[n] for u,n in t.getBestCmap().items()})
    return c[i]
def work(a):
    i,cs=a; fam,WT,_=G; f,cm=face(fam,i); o=[]
    for c in cs:
        s,k=WT.get(c,('',0))
        try: f.load_glyph(cm[c],freetype.FT_LOAD_NO_HINTING); f.glyph.outline._FT_Outline.flags&=~(0x40 if PLAIN_ else 0); f.glyph.render(freetype.FT_RENDER_MODE_NORMAL)
        except Exception as e: o.append((c,s,'cannot be drawn',0,0)); continue
        g=f.glyph; b=g.bitmap
        if b.width==0: o.append((c,s,'blank',0,0)); continue
        if s in('core','proc',''): continue
        A=(np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]>90).astype(np.uint8); ss=unpack(skb(s)[k])[1]; bb=bbox(ss)
        gx0,gy1=g.bitmap_left,g.bitmap_top; x0=min(bb[0]*K,gx0)-14; y1=max(bb[3]*K,gy1)+14; w=int(max(bb[2]*K,gx0+b.width)+14-x0)+1; h=int(y1-min(bb[1]*K,gy1-b.rows)+14)+1
        I=np.zeros((h,w),np.uint8); y=int(round(y1-gy1)); x=int(round(gx0-x0)); I[y:y+b.rows,x:x+b.width]=A; P=lines(ss,x0/K,y1/K,w,h)
        if not P.any(): o.append((c,s,'no path',0,0)); continue
        P=beside(I,P,120) if c in OVER else P if VN[i][:3]=='Han' else beside(I,P); di=cv2.distanceTransform(1-I,cv2.DIST_L2,5); m=((P>0)&(di>2.6)).astype(np.uint8); lost=0
        if m.any(): n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); lost=int(max(np.hypot(st[1:,2],st[1:,3]))/K)
        dp=cv2.distanceTransform(1-P,cv2.DIST_L2,5); m=((I>0)&(dp>10.5)).astype(np.uint8); stray=0
        if m.any(): n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); stray=int(st[1:,4].max()/K/K/1000)
        if lost>30 or stray>1: o.append((c,s,'',lost,stray))
    return o
if __name__=='__main__':
    fam=sys.argv[1]; t0=time.time(); J=[]; n=0
    for i in range(len(VN)):
        t=TTFont(f'{F}{fam}{VN[i]}-Regular.ttf',lazy=True); cs=sorted(c for c in t.getBestCmap() if c in GSET); n+=len(cs); J+=[(i,cs[j:j+600]) for j in range(0,len(cs),600)]
    with Pool(2,init,(fam,)) as p: R=[r for x in p.imap_unordered(work,J,chunksize=1) for r in x]
    R.sort(key=lambda r:-(r[3]+r[4]*30)); json.dump(R,open(O+f'fontcheck_{fam}.json','w')); B=[r for r in R if r[2]]
    print(fam,'characters',n,'in',round(time.time()-t0),'s; blank or without a path',len(B),Counter((r[1],r[2]) for r in B).most_common(12)); L=[r for r in R if not r[2]]; print('lost over 60:',sum(r[3]>60 for r in L),'over 120:',sum(r[3]>120 for r in L),Counter(r[1] for r in L if r[3]>60).most_common(14)); print('stray over 4:',sum(r[4]>4 for r in L),Counter(r[1] for r in L if r[4]>4).most_common(14))
