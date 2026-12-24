"""sheet.py FONT OUT.png FIRST LAST [COLS SIZE] - every private-use character of a font between two codepoints, with its code"""
import sys
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont
f,out,a,b=sys.argv[1:5]; cols=int(sys.argv[5]) if len(sys.argv)>5 else 22; sz=int(sys.argv[6]) if len(sys.argv)>6 else 52
cm=TTFont(f,lazy=True).getBestCmap(); L=[c for c in sorted(cm) if int(a,16)<=c<=int(b,16)]; F=ImageFont.truetype(f,sz,layout_engine=ImageFont.Layout.BASIC); lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10)
cw,ch=int(sz*1.6),int(sz*2.05)+10; rows=-(-len(L)//cols); im=Image.new('L',(cw*cols,ch*rows),255); d=ImageDraw.Draw(im)
for i,c in enumerate(L):
    X,Y=i%cols*cw,i//cols*ch; d.rectangle((X,Y,X+cw,Y+ch),outline=215); d.text((X+3,Y+1),'%X'%c,fill=110,font=lab); bl=Y+10+int(sz*1.42); d.line((X,bl,X+cw,bl),fill=225); bb=F.getbbox(chr(c),anchor='ls'); d.text((X+cw/2-(bb[0]+bb[2])/2,bl),chr(c),font=F,fill=0,anchor='ls')
im.save(out); print(out,im.size,len(L))
