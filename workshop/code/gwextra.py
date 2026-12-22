"""gwextra.py - the 95 signs that come from GlyphWiki outside Han (Sidetic, hieroglyph joiners, a few symbols), read again with the corrected reader. Same placing as in build_extra.py."""
if __name__!='__main__': raise ImportError('this file does its work when it runs, so run it as a script instead of importing it')
import kage
from outl import read_skb; from store import O,bbox; from skb import *; from ucd import *
D=kage.Dic(); old=read_skb(O+'oldgw/sk_xgw.skb'); recs=[]
def tr(ss,k,dx,dy): return [S([(x*k+dx,y*k+dy,w*(k if q.kind in(1,3,4) else 1)) for x,y,w in q.p],q.kind,q.st,q.en,q.fl,q.ang) for q in ss]
for c in old:
    ss=kage.to_strokes(D.get('u%04x'%c)); b=block(c); bb=bbox(ss); comb=CAT[c] in('Mn','Me')
    if b=='Sidetic': ss=tr(ss,.93,60-bb[0]*.93,30); a=(bb[2]-bb[0])*.93+120
    elif b=='Arabic Extended-C' and not comb: k=.9 if 0x10ED9<=c<=0x10EEE else .95; ss=tr(ss,k,40-bb[0]*k,60); a=(bb[2]-bb[0])*k+80
    elif b.startswith('Egyptian Hieroglyph Format'): ss=tr(ss,.86,-870,60); a=0
    elif comb: ss=tr(ss,.95,-240-(bb[0]+bb[2])/2*.95,60); a=0
    elif b in('Symbols and Pictographs Extended-A','Transport and Map Symbols'): k=min(1.12,1100/(bb[2]-bb[0]),975/(bb[3]-bb[1])); ss=tr(ss,k,635-(bb[0]+bb[2])/2*k,341-(bb[1]+bb[3])/2*k); a=1270
    else: ss=tr(ss,.95,50-bb[0]*.95,40); a=(bb[2]-bb[0])*.95+100
    recs.append(pack(c,ss,a))
write_skb(O+'sk_xgw.skb',recs); new=read_skb(O+'sk_xgw.skb'); print(len(recs),'changed',['%X'%c for c in new if new[c]!=old[c]])
