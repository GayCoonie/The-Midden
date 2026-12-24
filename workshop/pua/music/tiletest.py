import sys,json
from PIL import Image,ImageDraw,ImageFont
from names import CODE,N
f=ImageFont.truetype(sys.argv[1],160); L=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13); J=json.load(open(sys.argv[2]))
C=[c for c in range(0xEAA0,0xEAF4) if c in N and 'repeatOffset' in J['glyphsWithAnchors'].get(N[c],{})]+[0xE59D]
im=Image.new('L',(2400,150*((len(C)+3)//4)+500),255); d=ImageDraw.Draw(im)
for i,c in enumerate(C):
    x,y=20+i%4*600,150*(i//4); d.text((x,y+4),'%X %s'%(c,N[c]),font=L,fill=90); n=4 if J['glyphAdvanceWidths'][N[c]]<3 else 2; d.text((x+20,y+100),chr(c)*n,font=f,fill=0,anchor='ls')
y=im.size[1]-280; F=ImageFont.truetype(sys.argv[1],320); x=30
for s,sc in (('\uE01A\uE01A',1),('\uE050',1),('\uE014\uE030',1),('\uEB91\uE0A4\uE0A4',1),('\uE09E\uE084',1),('\uE1D7\uE1D5',1),('\uE040\uE041\uE032',1),('\uE522\uE522\uE520\uE520',1),('\uE1F0\uE1F7\uE1F2',1)): d.text((x,y+200),s,font=F,fill=0,anchor='ls'); x+=int(F.getlength(s))+60
im.save(sys.argv[3]); print(im.size)
