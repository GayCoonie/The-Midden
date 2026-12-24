"""codes.py OUT.png SIZE FONT[,FONT..] CODE CODE ... - single characters of one or more fonts, one font a line"""
import sys
from PIL import Image,ImageDraw,ImageFont
out,sz,fs=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','); C=[int(c,16) for c in sys.argv[4:]]; cw,ch=int(sz*1.5),int(sz*2.1); n=max(1,1800//cw); rows=(len(C)+n-1)//n
im=Image.new('L',(n*cw,rows*(ch*len(fs)+16)),255); d=ImageDraw.Draw(im); sm=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for j,p in enumerate(fs):
    f=ImageFont.truetype(p,sz)
    for i,c in enumerate(C):
        x,y=i%n*cw,i//n*(ch*len(fs)+16)+j*ch
        if j==0: d.text((x+4,y),'%X'%c,font=sm,fill=90)
        d.text((x+cw//2,y+16+int(sz*1.35)),chr(c),font=f,fill=0,anchor='ms')
im.save(out); print(im.size)
