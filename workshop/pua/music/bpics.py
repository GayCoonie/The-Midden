"""bpics.py FONT.otf OUT.pkl - prints every SMuFL character with an open font (Bravura, SIL OFL) and keeps the pictures: {code: (picture, column of the origin)}, 160 pixels to a staff space, base line at row 1200.
Only pictures. The font's outlines, measurements and tables are never looked at."""
import sys,pickle,csv,numpy as np
from PIL import Image,ImageDraw,ImageFont
SP=160; BASE=1200; H=2100; X0=1600; W=4400
f=ImageFont.truetype(sys.argv[1],SP*4); R=[int(r['codepoint'],16) for r in csv.DictReader(open('/mnt/project-files/private-use-characters/characters-by-set.csv',encoding='utf8')) if r['set']=='SMuFL']
def one(c):
    im=Image.new('L',(W,H),255); ImageDraw.Draw(im).text((X0,BASE),chr(c),font=f,fill=0,anchor='ls'); m=np.array(im)<128
    if not m.any(): return None
    xs=np.nonzero(m.any(0))[0]; a,b=max(0,xs[0]-20),xs[-1]+21; edge=bool(m[0].any() or m[-1].any() or xs[0]==0 or xs[-1]==W-1); return m[:,a:b],X0-a,edge
no=one(0xF8FE); D={}; miss=[]; ed=[]
for c in R:
    q=one(c)
    if q is None or (no is not None and q[0].shape==no[0].shape and (q[0]==no[0]).all()): miss.append(c); continue
    D[c]=(np.packbits(q[0]),q[0].shape,q[1]); 
    if q[2]: ed.append(c)
pickle.dump(D,open(sys.argv[2],'wb')); print(len(D),'pictures, none for',len(miss),['%X'%c for c in miss]); print('cut at the edge',['%X'%c for c in ed])
