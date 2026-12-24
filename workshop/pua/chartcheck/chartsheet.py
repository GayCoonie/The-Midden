"""chartsheet.py WORKDIR OUT.png COLS CODES|worst:A-B:N ... - chart picture (left) and own picture (right) of each character, with number and score"""
import sys,pickle; import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,OUT,COLS=sys.argv[1],sys.argv[2],int(sys.argv[3]); R=pickle.load(open(W+'/pairs.pkl','rb')); C=[]
for a in [q for i,q in enumerate(sys.argv[4:]) if q!="--size" and sys.argv[3+i]!="--size"]:
    if a.startswith('worst:'): _,r,n=a.split(':'); lo,hi=(int(x,16) for x in r.split('-')); C+=sorted((c for c in R if lo<=c<=hi),key=lambda c:R[c][0])[:int(n)]
    elif '-' in a: lo,hi=(int(x,16) for x in a.split('-')); C+=[c for c in sorted(R) if lo<=c<=hi]
    else: C.append(int(a,16))
S=int(sys.argv[sys.argv.index("--size")+1]) if "--size" in sys.argv else 64; w=2*S+14; h=S+18; rows=-(-len(C)//COLS); im=Image.new('L',(COLS*w,rows*h),255); d=ImageDraw.Draw(im); T=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
def fit(a):
    if a is None: return Image.new('L',(4,4),0)
    p=Image.fromarray(a); k=min((S-4)/p.width,(S-4)/p.height); return p.resize((max(1,round(p.width*k)),max(1,round(p.height*k))),Image.BOX)
for i,c in enumerate(C):
    x,y=i%COLS*w,i//COLS*h; s,a,b=R[c]
    for j,p in enumerate((fit(a),fit(b))): im.paste(Image.eval(p,lambda v:255-v),(x+4+j*(S+3)+(S-p.width)//2,y+15+(S-p.height)//2))
    d.text((x+4,y+1),'%X  %.2f'%(c,s),font=T,fill=90); d.rectangle([x,y,x+w,y+h],outline=205)
im.save(OUT); print(len(C),im.size)
