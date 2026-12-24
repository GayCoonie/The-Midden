"""grid.py FONT OUT_PREFIX [first-last ...] - sheets of every private-use character in a font, 30 to a row"""
import sys
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
f=TTFont(sys.argv[1],lazy=True); cm=sorted(c for c in f.getBestCmap() if 0xE000<=c<=0xF8FF or c>=0xF0000); R=[tuple(int(x,16) for x in a.split('-')) for a in sys.argv[3:]]
if R: cm=[c for c in cm if any(a<=c<=b for a,b in R)]
cols,rows=30,18; cw,ch=64,88; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10); G=ImageFont.truetype(sys.argv[1],42,layout_engine=ImageFont.Layout.BASIC)
for s in range(0,len(cm),cols*rows):
    im=Image.new('L',(cols*cw,rows*ch),255); d=ImageDraw.Draw(im)
    for i,c in enumerate(cm[s:s+cols*rows]):
        x,y=i%cols*cw,i//cols*ch; d.rectangle([x,y,x+cw,y+ch],outline=215); d.text((x+3,y+1),'%X'%c,font=F,fill=120); b=G.getbbox(chr(c),anchor='ls')
        if b[2]>b[0]: d.text((x+cw/2-(b[0]+b[2])/2,y+62),chr(c),font=G,fill=0,anchor='ls')
        else: d.line([x+10,y+20,x+54,y+70],fill=190)
    im.save(f'{sys.argv[2]}{s//(cols*rows)+1:02d}.png')
print(len(cm),'characters')
