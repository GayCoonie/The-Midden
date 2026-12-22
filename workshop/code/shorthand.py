"""shorthand.py - 38 Duployan letters that the source font keeps empty. It draws a TH as a T with a dot, but only while it shapes text, so the letter has no outline of its own.
This script lets HarfBuzz shape each of them alone, and puts the pen paths of the parts together where HarfBuzz put them. Runs after build_scripts.py and before mendall.py."""
import uharfbuzz as hb
from store import O,cmap,unpack
from outl import read_skb
from skb import *
D='NotoSansDuployan'
def compose(again=()):
    sk=read_skb(O+f'sk_{D}.skb'); cm=cmap(D); f=hb.Font(hb.Face(hb.Blob.from_file_path(O+f'sub/{D}.ttf'))); k=1000/f.face.upem; N={}
    for c,g in sorted(cm.items()):
        if g in sk and g not in again or not 0x1BC00<=c<0x1BC80: continue
        b=hb.Buffer(); b.add_str(chr(c)); b.guess_segment_properties(); hb.shape(f,b); x=y=0; ss=[]
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            if i.codepoint in sk and i.codepoint!=g:
                dx,dy=(x+p.x_offset)*k,(y+p.y_offset)*k; ss+=[S([(a+dx,b_+dy,w) for a,b_,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in unpack(sk[i.codepoint])[1]]
            x+=p.x_advance; y+=p.y_advance
        if ss: N[g]=pack(g,ss,max([x*k]+[q.p[0][0]+q.p[0][2]+90 for q in ss if q.kind==DOT]))      # a dot at the edge gets room
    return sk,N
if __name__=='__main__':
    sk,N=compose(); sk.update(N); write_skb(O+f'sk_{D}.skb',[sk[g] for g in sorted(sk)]); print('put together',len(N))
