"""poster.py FONT.ttf NAME OUT.png - one picture of the Scholar file"""
import sys; sys.path[:0]=['/home/claude/w/pua/scholar']
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
p,name,out=sys.argv[1:4]; W=1900; im=Image.new('L',(W,1500),255); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype(p,s); cm=TTFont(p,lazy=True).getBestCmap()
d.text((60,40),name+' Scholar',font=F(84),fill=0); d.text((62,150),'946 characters of medievalists and Hellenists at their own codepoints',font=F(34),fill=60); y=225
for s in('Hwæt! We Gardena in geardagum, þeodcyninga þrym gefrunon','In principio erat uerbū ⁊ uerbū erat apud dm̄, dominꝰ noſter ꝑ ſæcula ſæculoꝝ','Μῆνιν ἄειδε θεὰ Πηληϊάδεω Ἀχιλῆος \uEAF4 \uEB09 \uE1B1 \uE1C8 \uEB3D \uEB5B \uEB7F'): d.text((60,y),s,font=F(46),fill=0); y+=78
C=[c for c in sorted(cm) if 0xE000<=c<=0xF8FF]; C=C[::max(1,len(C)//190)][:190]; n=19; cw=(W-100)//n; y+=20
for i,c in enumerate(C): d.text((50+i%n*cw+cw//2,y+i//n*96+62),chr(c),font=F(52),fill=0,anchor='ms')
y+=(len(C)+n-1)//n*96+10; im.crop((0,0,W,y)).save(out); print(out,y)
