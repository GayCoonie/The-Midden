"""charts.py FAMILY - the whole repertoire as one book: every one of the 172,636 graphic characters, block by block, 32 to a row, then the private-use characters set by set, and those of the files Scholar, Music and Code."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import sys,os,numpy as np,freetype,json
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from ucd import *
fam=sys.argv[1]; D='/home/claude/w/fonts/'; OUTD=f'/home/claude/w/docs/charts/{fam}/'; os.makedirs(OUTD,exist_ok=True)
VN=['','Old','HanA','HanB','HanC','Signs','Duployan']; where={}; FC=[]; priv=lambda c: 0xe000<=c<0xf900 or c>=0xf0000; num=lambda c: c if isinstance(c,int) else c[1]
for i,v in enumerate(VN):
    p=D+f'{fam}{v}-Regular.ttf'; f=TTFont(p,lazy=True); go={g:k for k,g in enumerate(f.getGlyphOrder())}
    for c,g in f.getBestCmap().items(): where.setdefault(c,(i,go[g]))
    FC.append(freetype.Face(p))
EXTRA=[('Scholar','Scholar-Regular.ttf'),('Music','Music-Regular.otf'),('Code','Code-Regular.ttf')]      # these use private-use numbers that mean something else in the main file
for v,n in EXTRA:
    f=TTFont(D+fam+n,lazy=True); go={g:k for k,g in enumerate(f.getGlyphOrder())}; where.update({(v,c):(len(FC),go[g]) for c,g in f.getBestCmap().items() if priv(c)}); FC.append(freetype.Face(D+fam+n))
CW,CH,COLS=62,68,32; ML,MT=150,150; W=ML+COLS*CW+56; ROWS=41; H=MT+ROWS*CH+70; S=44
lab=ImageFont.truetype(D+'Ringmend-Variable.ttf',21); lab.set_variation_by_axes([100])
def bitmap(c,size=S):
    i,g=where[c]; f=FC[i]; f.set_pixel_sizes(0,size); f.load_glyph(g,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=f.glyph.bitmap
    if not b.rows: return None
    a=np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]
    if (b.width>CW-2 or b.rows>CH-2) and size>12: return bitmap(c,int(size*min((CW-3)/b.width,(CH-3)/b.rows)))
    return a,f.glyph.bitmap_top,size
def text(pg,s,x,y,size):
    """headings are set in the face itself"""
    f=FC[0]; f.set_pixel_sizes(0,size); pen=x; prev=None
    for ch in s:
        f.load_char(ch,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING); b=f.glyph.bitmap
        if b.rows:
            a=np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width]; yy=y-f.glyph.bitmap_top; xx=pen+f.glyph.bitmap_left; y0=max(0,yy); x0=max(0,xx); sub=pg[y0:yy+b.rows,x0:xx+b.width]; sub[:]=np.minimum(sub,255-a[y0-yy:y0-yy+sub.shape[0],x0-xx:x0-xx+sub.shape[1]])
        pen+=f.glyph.advance.x>>6
    return pen
blocks=[]; 
for c in GRAPHIC:
    b=block(c)
    if not blocks or blocks[-1][0]!=b: blocks.append((b,[]))
    blocks[-1][1].append(c)
sets={}
for c,(n,b,m) in sorted((int(c,16),x) for c,x in json.load(open('/home/claude/w/pua/names.json',encoding='utf8')).items()): sets.setdefault(b,[]).append(c)
blocks+=[('Private use: '+b,cs) for b,cs in sets.items()]+[('In the file %s: %s'%(v,t),sorted(k for k in where if isinstance(k,tuple) and k[0]==v)) for (v,_),t in zip(EXTRA,('medieval and Greek editors','music','icons for programmers'))]
rows=[]
for b,cs in blocks:
    rows.append(('h',b,num(cs[0]),num(cs[-1]),len(cs))); r={}
    for c in cs: r.setdefault(num(c)//COLS,[]).append(c)
    for k in sorted(r): rows.append(('r',k,r[k]))
# no heading at the foot of a page
pages=[];cur=[]
for i,r in enumerate(rows):
    if len(cur)>=ROWS or (r[0]=='h' and len(cur)>=ROWS-2): pages.append(cur); cur=[]
    cur.append(r)
pages.append(cur); index=[]
for n,pgr in enumerate(pages,1):
    pg=np.full((H,W),255,np.uint8); labels=[]; first=None
    for j,r in enumerate(pgr):
        y=MT+j*CH
        if r[0]=='h':
            text(pg,r[1],ML-96,y+52,46); labels.append((W-56,y+34,'U+%04X to U+%04X, %s characters'%(r[2],r[3],format(r[4],',')),'r')); index.append((r[1],n)); pg[y+CH-6:y+CH-4,ML-96:W-50]=0
        else:
            labels.append((ML-14,y+24,'%05X'%(r[1]*COLS),'r'))
            for c in r[2]:
                x=ML+(num(c)%COLS)*CW; g=bitmap(c)
                if g is None: pg[y+CH//2-1:y+CH//2+1,x+CW//2-6:x+CW//2+6]=170; continue
                a,top,sz=g; h,w=a.shape; xx=x+(CW-w)//2; base=y+int(CH*.74); yy=base-top if sz==S else y+(CH-h)//2; yy=max(y+1,min(yy,y+CH-1-h)); s=pg[yy:yy+h,xx:xx+w]; s[:]=np.minimum(s,255-a[:s.shape[0],:s.shape[1]])
    text(pg,fam,ML-96,92,74); im=Image.fromarray(pg); d=ImageDraw.Draw(im)
    for x,y,s,al in labels: d.text((x,y),s,font=lab,fill=0,anchor='ra' if al=='r' else 'la')
    d.text((W-56,56),'every graphic character of Unicode 18.0, and more',font=lab,fill=0,anchor='ra'); d.text((W-56,H-44),'page %d of %d'%(n,len(pages)),font=lab,fill=0,anchor='ra')
    im.point(lambda v:255 if v>118 else 0).convert('1').save(OUTD+'p%03d.png'%n)
json.dump(index,open(OUTD+'index.json','w')); print(fam,'pages',len(pages),'size',W,H)
