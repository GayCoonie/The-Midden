# lostink.py x N : symbols with the most print ink missing, or most extra ink
import sys,json,pickle; sys.path[:0]=['/home/claude/w/pua/repair','/home/claude/w/code']
import paths,numpy as np; from PIL import Image,ImageDraw,ImageFont; from scipy.ndimage import distance_transform_edt as DT; from fontTools.ttLib import TTFont; from multiprocessing import Pool
x=sys.argv[1]; H,N={'g':('goth','Wodewose'),'i':('ins','Wuduwasa'),'r':('ringw','Ringmend')}[x]; W=paths.W; ST=sys.argv[3].split(',') if len(sys.argv)>3 else ['NotoEmoji','NotoSansSymbols2','NotoSansSymbols','NotoMusic','xMusic','xcomp']; ALL=len(sys.argv)>3
fam=[(p,set(TTFont(p,lazy=True).getBestCmap())) for o in('','Old','Signs') for p in [f'/home/claude/{H}/family/{N}{o}-Regular.ttf']]; Z=96
import os,functools
@functools.lru_cache(None)
def FT(p): return ImageFont.truetype(p,200,layout_engine=0)
def mask(p,c):
    f=FT(p); b=f.getbbox(chr(c),anchor='ls'); w,h=b[2]-b[0],b[3]-b[1]
    if w<=0 or h<=0: return None
    im=Image.new('L',(w+8,h+8),0); ImageDraw.Draw(im).text((4-b[0],4-b[1]),chr(c),font=f,fill=255,anchor='ls'); return im
def one(a):
    c,s=a; P=f'/home/claude/w/out/sub/{s}.ttf'
    try:
        q=[p for p,cm in fam if c in cm]
        if not q or not os.path.exists(P): return None
        A,B=mask(P,c),mask(q[0],c)
        if A is None or B is None: return (9,9,c)
        k=Z/max(A.size); size=(max(4,round(A.size[0]*k)),max(4,round(A.size[1]*k))); A=np.pad(np.array(A.resize(size,Image.BOX))>110,8); B=np.pad(np.array(B.resize(size,Image.BOX))>110,8)
        da,db=DT(~A),DT(~B); lost=(A&(db>4.5)).sum()/A.sum(); ext=(B&(da>6)).sum()/max(1,B.sum()); 
        # worst connected loss
        return (round(float(lost),3),round(float(ext),3),c)
    except Exception as e: return None
if __name__=='__main__':
    J=[(c,W[c][0]) for c in W if W[c][0] in ST]
    with Pool(2) as p: R=[r for r in p.map(one,J,chunksize=50) if r]
    R.sort(reverse=True); json.dump(R,open(f'/tmp/pua/lostink_{x}{"_"+ST[0] if ALL else ""}.json','w')); n=int(sys.argv[2]); print(len(R),'>5%',sum(r[0]>.05 for r in R),'>10%',sum(r[0]>.1 for r in R)); print([(hex(c),l,e) for l,e,c in R[:n]])
