"""cutmiss.py OUT.png CODES - signs cut out of the chart's pages, only to look at"""
import sys,csv,glob; import numpy as np; from PIL import Image,ImageDraw
sys.argv,A=['x','a','b','/tmp/chart/g'],sys.argv; import chartcmp as M
R={int(r['codepoint'],16):r for r in csv.DictReader(open('/mnt/project-files/private-use-characters/catrinity-characters.csv',encoding='utf8'))}; k=list(next(iter(R.values())).keys()); cs=[int(x,16) for x in A[2:]]
im=Image.new('L',(8*170,-(-len(cs)//8)*170),255); d=ImageDraw.Draw(im); rows={int(r[0],16):r for r in list(csv.reader(open('/mnt/project-files/private-use-characters/catrinity-characters.csv',encoding='utf8')))[1:]}
for i,c in enumerate(cs):
    r=rows[c]; pg=np.array(Image.open(glob.glob('/tmp/chart/g/g-*%02d.pgm'%int(r[3]))[0]).convert('L')); a=M.cut(pg,float(r[4]),float(r[5]),c); q=M.ink(a); x,y=i%8*170,i//8*170; d.text((x+2,y+1),'%X'%c,fill=90)
    if q is not None: p=Image.fromarray(255-q); s=min(150/p.width,150/p.height); im.paste(p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS),(x+8,y+16))
im.save(A[1])
