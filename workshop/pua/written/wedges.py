"""wedges.py - cuneiform, Old Persian and Ugaritic as wedges again. The stored path went through the middle of every wedge, so small heads vanished and neighbours ran together. Here each sign is read off a picture of the plain letter, as areas, and written.py gives them the pen."""
import sys; sys.path[:0]=['/home/claude/w/pua/written','/home/claude/w/pua/repair','/home/claude/w/code']
import numpy as np,cv2,struct,freetype,lost
from skb import S,pack,FILL,NEWGRP
def areas(s,k,size=600,smooth=1.4,thin=0.):
    """rings of the plain letter in units, read off a large picture. thin: how much each edge moves inward, to leave paper between wedges"""
    F=freetype.Face(lost.SUB+s+'.ttf'); F.set_pixel_sizes(0,size); F.load_glyph(k,freetype.FT_LOAD_NO_HINTING|freetype.FT_LOAD_RENDER); b=F.glyph.bitmap; z=1000/size
    a=np.pad(np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width],8).astype(np.float32); ox,oy=F.glyph.bitmap_left-8,F.glyph.bitmap_top+8
    m=(cv2.GaussianBlur(a,(0,0),smooth)>127).astype(np.uint8); cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
    for c,q in zip(cs,h[0] if h is not None else ()):
        c=cv2.approxPolyDP(c,.9,True)[:,0].astype(float)
        if len(c)>2: out.append((np.c_[(c[:,0]+.5+ox)*z,(oy-c[:,1]-.5)*z],q[3]>=0))
    return out
def record(s,k,old):
    key,seed,hs,adv,fine,_=struct.unpack_from('<IIffHH',old,0); ss=[]
    for c,hole in areas(s,k): ss.append(S([(x,y,1.) for x,y in c],FILL,fl=0 if hole else NEWGRP))
    return pack(key,ss,adv,hs,seed,fine)
