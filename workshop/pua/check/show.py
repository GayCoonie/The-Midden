# show.py letters|icons|text OUT : before/after pictures
import sys,glob; from PIL import Image,ImageDraw,ImageFont; from fontTools.ttLib import TTFont
kind,out=sys.argv[1:3]; FAM=[f for f in [('goth','Wodewose'),('ins','Wuduwasa'),('ringw','Ringmend')] if len(sys.argv)<4 or f[0] in sys.argv[3].split(',')]
LAB='/home/claude/w/out/sub/lgcx.ttf'; S=2
def T(z): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',z*S)
def cm(p): return set(TTFont(p,lazy=True).getBestCmap())
import functools
@functools.lru_cache(None)
def ft(p,z): return ImageFont.truetype(p,z,layout_engine=0)
ref=[(p,cm(p)) for p in ['/home/claude/w/out/sub/lgcx.ttf','/home/claude/w/out/sub/liv.ttf','/home/claude/w/out/sub/his.ttf']+glob.glob('/home/claude/w/out/sub/Noto*.ttf')]
def pick(F,c):
    for p,m in F:
        if c in m: return p
if kind=='letters':
    L=[(0x55C,'Armenian'),(0xA673,'Slavonic'),(0x31AA,'Bopomofo'),(0x104C5,'Osage'),(0x168ED,'Bamum'),(0x1094E,'Sidetic'),(0x102B7,'Carian'),(0x10384,'Ugaritic'),(0xAB5B,'phonetics'),(0xEB42,'Galactic C'),(0xEB52,'Galactic S'),(0xEB59,'Galactic Z'),(0x2B7E,'tab key'),(0x1F3E7,'ATM')]
    rowsz=120; colw=104; exts=('','Old','HanA','Signs')
elif kind=='icons':
    L=[(c,'') for c in(0xF072,0xF015,0xF013,0xF07B,0xF0F3,0xF0E0,0xF02D,0xF0F4,0xF188,0xF09B,0xE73C,0x1D11E,0x1D122,0x1D13D)]
    rowsz=120; colw=104; exts=('Code','')
LW=130; W=LW+len(L)*colw+14; top=70 if kind=='letters' else 24
rows=(['print'] if kind=='letters' else [])+[(n,v) for _,n in FAM for v in('1.500','new')]
H=top+sum(rowsz if r=='print' else rowsz for r in rows)+len(FAM)*16+14
im=Image.new('RGB',(W*S,H*S),'white'); d=ImageDraw.Draw(im); y=top
if kind=='letters':
    for i,(c,n) in enumerate(L): d.text(((LW+i*colw+colw/2)*S,34*S),n,font=T(11),fill='#444',anchor='mm')
def put(F,c,x,y,col='black'):
    p=pick(F,c)
    if not p: return
    z=int(rowsz*.56*S); f=ft(p,z); b=f.getbbox(chr(c),anchor='ls'); k=max((b[2]-b[0])/(colw*.86*S),(b[3]-b[1])/(rowsz*.86*S),1)
    if k>1: f=ft(p,int(z/k)); b=f.getbbox(chr(c),anchor='ls')
    d.text((x*S-(b[0]+b[2])/2,y*S-(b[1]+b[3])/2),chr(c),font=f,fill=col,anchor='ls')
def row(F,name,sub,y,bg):
    if bg: d.rectangle((0,y*S,W*S,(y+rowsz)*S),fill=bg)
    d.text((14*S,(y+rowsz/2-(9 if sub else 0))*S),name,font=T(14),fill='#222',anchor='lm')
    if sub: d.text((14*S,(y+rowsz/2+11)*S),sub,font=T(12),fill='#666',anchor='lm')
    for i,(c,n) in enumerate(L): put(F,c,LW+i*colw+colw/2,y+rowsz/2)
if kind=='letters': row(ref,'print','',y,None); y+=rowsz
for w,n in FAM:
    y+=16
    for dd,v in(('family150','before'),('family','new')):
        F=[(p,cm(p)) for o in exts for p in [f'/home/claude/{w}/{dd}/{n}{o}-Regular.ttf']]
        row(F,n,v,y,'#f4efe4' if v=='new' else None); y+=rowsz
im.save(out)
